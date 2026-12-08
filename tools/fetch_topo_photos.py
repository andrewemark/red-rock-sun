"""Fetch the trip-report pages Red Rock Beta's open data links to for the routes of the canyons asked for, with
their images, as a private local reference for placing route starts on the lidar (a climber's published photo topos).
Reads the cached bundle (data/rrb/bundle.json, never re-fetched here), takes route `links` of type `blog`, and saves
each page once under data/photos/trip-reports/<canyon>/<page>/: page.html, page.json (address, the routes that link
to it, every image with its file name, source address, alt text and caption) and the images, numbered in page order.
Only the linked pages and the image files they show are fetched: no other link is followed. robots.txt is read first
and obeyed. Everything is cached: a rerun fetches only what is missing. A page linked from two canyons is stored
once; the second canyon's folder gets a link to it. The photos are their author's: data/photos/ is gitignored and
never deployed. Run from the repo root.
usage: python tools/fetch_topo_photos.py <canyon> [<canyon> ...] [--dry-run] [--pages-only] [--pause 2]
       canyon = a Red Rock Beta slug with or without "-canyon" (pine-creek, juniper); --dry-run touches no network"""
import sys, os, re, json, glob, time, shutil, datetime, urllib.request, urllib.error, urllib.robotparser
from html.parser import HTMLParser
from urllib.parse import urlparse, urljoin

BUNDLE = "data/rrb/bundle.json"
OUT = "data/photos/trip-reports"
UA = "Mozilla/5.0 (compatible; route-research)"   # generic: says what it is, names no one
IMG_EXT = (".jpg", ".jpeg", ".png", ".gif", ".webp")
CHROME = ("header", "nav", "footer")                       # images inside these are the site's, not the report's
SKIP = ("/wp-content/themes/", "/wp-content/plugins/", "/wp-includes/")   # site chrome, not page content


def pages_for(bundle, canyon):
    """{page address: [(canyon, area, route), ...]} for routes under the canyon. The route list of each page
    covers every canyon in the bundle, so a shared page's page.json is the same wherever it is stored."""
    slugs = {canyon, canyon + "-canyon"}
    wanted, routes = [], {}
    for c in bundle["climbs"]:
        anc = c.get("ancestors") or []
        for l in c.get("links") or []:
            if l.get("type") != "blog":
                continue
            names = [a["name"] for a in anc]
            routes.setdefault(l["url"], []).append(
                dict(canyon=names[1] if len(names) > 1 else names[0], area=" / ".join(names[2:]), route=c["name"]))
            if any(a["slug"] in slugs for a in anc) and l["url"] not in wanted:
                wanted.append(l["url"])
    return {u: routes[u] for u in wanted}


class Images(HTMLParser):
    """Images in page order. An image is an <img>, or a link straight to an image file (a thumbnail's full-size
    file, or a text link to a topo). For each, the largest version the page itself names is taken."""
    def __init__(self, base):
        super().__init__(convert_charrefs=True)
        self.base, self.items, self.href, self.href_used = base, [], None, True
        self.cap, self.cap_text, self.chrome = None, [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in CHROME:
            self.chrome += 1
        if self.chrome:                                     # menus, banner and footer are the same on every page
            return
        if tag == "a":
            self._flush_link()
            h = a.get("href") or ""
            self.href = urljoin(self.base, h) if urlparse(h).path.lower().endswith(IMG_EXT) else None
            self.href_used = self.href is None
        elif tag == "img":
            cands = []                                      # (width or 0, address)
            for k in ("srcset", "data-srcset", "data-lazy-srcset"):
                for part in (a.get(k) or "").split(","):
                    bits = part.split()
                    if bits:
                        w = int(bits[1][:-1]) if len(bits) > 1 and bits[1][:-1].isdigit() and bits[1].endswith("w") else 0
                        cands.append((w, urljoin(self.base, bits[0])))
            src = a.get("data-src") or a.get("data-lazy-src") or a.get("src") or ""
            if src and not src.startswith("data:"):
                cands.append((int(a["width"]) if (a.get("width") or "").isdigit() else 0, urljoin(self.base, src)))
            url = self.href or (max(cands)[1] if cands else None)
            if url:
                self.items.append(dict(url=url, alt=(a.get("alt") or a.get("title") or "").strip(), caption=""))
                self.href_used = True
        elif tag == "figcaption" or (tag in ("p", "div", "dd") and "caption" in (a.get("class") or "")):
            self.cap, self.cap_text = tag, []

    def handle_endtag(self, tag):
        if tag in CHROME:
            self.chrome = max(0, self.chrome - 1)
        elif self.chrome:
            return
        elif tag == "a":
            self._flush_link()
        elif tag == self.cap:
            if self.items and not self.items[-1]["caption"]:
                self.items[-1]["caption"] = re.sub(r"\s+", " ", "".join(self.cap_text)).strip()
            self.cap = None

    def handle_data(self, data):
        if self.cap:
            self.cap_text.append(data)
        if self.href and not self.href_used:
            self.link_text = getattr(self, "link_text", "") + data

    def _flush_link(self):
        if self.href and not self.href_used:                # a link to an image file with no <img> inside it
            self.items.append(dict(url=self.href, alt=re.sub(r"\s+", " ", getattr(self, "link_text", "")).strip(), caption=""))
        self.href, self.href_used, self.link_text = None, True, ""


def page_images(html_text, page_url):
    p = Images(page_url)
    p.feed(html_text)
    p._flush_link()
    host = urlparse(page_url).netloc.removeprefix("www.")
    out, seen = [], set()
    for it in p.items:
        u = urlparse(it["url"])
        if u.scheme not in ("http", "https") or u.netloc.removeprefix("www.") != host:
            continue                                        # only the site's own files
        if not u.path.lower().endswith(IMG_EXT) or any(s in u.path for s in SKIP) or it["url"] in seen:
            continue
        seen.add(it["url"])
        out.append(it)
    for i, it in enumerate(out, 1):
        name = re.sub(r"[^A-Za-z0-9._-]", "_", os.path.basename(urlparse(it["url"]).path))
        it["file"] = f"{i:03d}_{name}"
    return out


class Net:
    def __init__(self, pause):
        self.pause, self.robots, self.n = pause, {}, 0

    def get(self, url):
        """One polite request. Returns bytes, or None (with a printed reason) so the run can go on."""
        root = "{0.scheme}://{0.netloc}".format(urlparse(url))
        if root not in self.robots:
            rp = urllib.robotparser.RobotFileParser()
            try:
                rp.parse(self._raw(root + "/robots.txt").decode("utf-8", "replace").splitlines())
            except urllib.error.HTTPError as e:
                if e.code != 404:                           # can't tell what is allowed: don't guess
                    sys.exit(f"robots.txt at {root}: HTTP {e.code}; stopping")
                rp.parse([])
            self.robots[root] = rp
        if not self.robots[root].can_fetch(UA, url):
            print("  robots.txt disallows", url)
            return None
        try:
            return self._raw(url)
        except (urllib.error.URLError, TimeoutError) as e:
            print("  failed", url, e)
            return None

    def _raw(self, url):
        if self.n:
            time.sleep(self.pause)
        self.n += 1
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        return urllib.request.urlopen(req, timeout=60).read()


def size_of(path):
    try:
        from PIL import Image
        with Image.open(path) as im:
            return list(im.size)
    except Exception:
        return None


def main():
    argv = sys.argv[1:]
    pause = 2.0
    if "--pause" in argv:                                    # seconds between requests
        i = argv.index("--pause")
        pause = float(argv[i + 1])
        del argv[i:i + 2]
    args = [a for a in argv if not a.startswith("--")]
    flags = [a for a in argv if a.startswith("--")]
    dry, pages_only = "--dry-run" in flags, "--pages-only" in flags
    if not args or set(flags) - {"--dry-run", "--pages-only"}:
        sys.exit(__doc__)
    bundle = json.load(open(BUNDLE))
    net = Net(pause)
    have = {}                                                # image address -> a saved copy, from earlier runs
    for pj in glob.glob(os.path.join(OUT, "*", "*", "page.json")):
        for it in json.load(open(pj))["images"]:
            f = os.path.join(os.path.dirname(pj), it["file"])
            if os.path.exists(f):
                have.setdefault(it["url"], f)
    for canyon in args:
        canyon = canyon.removesuffix("-canyon")
        pages = pages_for(bundle, canyon)
        if not pages:
            sys.exit(f"no blog links under a canyon with slug {canyon} or {canyon}-canyon in {BUNDLE}")
        here = sum(1 for rs in pages.values() for r in rs if r["canyon"].lower().replace(" ", "-").startswith(canyon))
        print(f"{canyon}: {here} routes on {len(pages)} pages")
        for url, routes in pages.items():
            slug = urlparse(url).path.rstrip("/").rsplit("/", 1)[-1]
            d = os.path.join(OUT, canyon, slug)
            if not os.path.exists(os.path.join(d, "page.html")):
                other = [c for c in (os.listdir(OUT) if os.path.isdir(OUT) else [])
                         if c != canyon and os.path.isfile(os.path.join(OUT, c, slug, "page.html"))
                         and not os.path.islink(os.path.join(OUT, c, slug))]
                if other:                                    # already stored under another canyon: link to it
                    print(f"  {slug}: stored under {other[0]}, linking")
                    if not dry:
                        os.makedirs(os.path.join(OUT, canyon), exist_ok=True)
                        os.symlink(os.path.join("..", other[0], slug), d)
                elif dry:
                    print(f"  {slug}: would fetch {url}")
                    continue
                else:
                    body = net.get(url)
                    if body is None:
                        continue
                    os.makedirs(d, exist_ok=True)
                    open(os.path.join(d, "page.html"), "wb").write(body)
            html_text = open(os.path.join(d, "page.html"), encoding="utf-8", errors="replace").read()
            images = page_images(html_text, url)
            got = missing = 0
            for it in images:
                f = os.path.join(d, it["file"])
                if not os.path.exists(f) and not dry and not pages_only:
                    if it["url"] in have:                    # the same file is shown on another page: copy it
                        shutil.copyfile(have[it["url"]], f)
                    else:
                        body = net.get(it["url"])
                        if body is not None:
                            open(f, "wb").write(body)
                if os.path.exists(f):
                    got += 1
                    have.setdefault(it["url"], f)
                    it["bytes"], it["size"] = os.path.getsize(f), size_of(f)
                else:
                    missing += 1
            print(f"  {slug}: {len(images)} images, {got} saved, {missing} missing")
            if not dry:
                fetched = datetime.date.fromtimestamp(os.path.getmtime(os.path.join(d, "page.html"))).isoformat()
                json.dump(dict(url=url, fetched=fetched, routes=routes, images=images),
                          open(os.path.join(d, "page.json"), "w"), indent=1)
    print(f"{net.n} requests")


if __name__ == "__main__":
    main()
