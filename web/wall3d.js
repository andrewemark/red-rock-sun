// The wall page's 3D view (beta), the picture a wall page opens with. Loaded by index.html on a wall page (not on the
// front page or a map, and not when the address says 3d=0 until the switch is set to 3D), together
// with the wall's /walls/<canyon>/<id>.3d.json (1 m elevations round the wall and the routes' lines on the ground).
//
// What is drawn: the 4 m square from the wall's .plan.json with the 1 m patch set into it, as one surface you can
// turn. The wall's own cells take the colours index.html gives them (cellCols: the same numbers as the flat view, from
// each cell's own skyline). All other rock is context: lit by the sun's direction and shaded by a shadow map of the
// square, plus the plan's single far-horizon test. Routes are drawn on a 2D layer over the model; a part with rock
// between it and the camera is drawn faint.
//
// Wall3D.open(fig, W, P, place) -> Promise   build the view inside the figure for the wall already loaded (W, P)
// Wall3D.update(sun, cols)                   sun = {az, alt} in degrees, cols = Float32Array(W.n * 3), 0..1 per cell
// Wall3D.close()                             take the view out of the figure
// Wall3D.ready                               the place it is showing, or ''
(function () {
  const D2R = Math.PI / 180;
  const b64 = (s, T) => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new T(u.buffer); };
  // ---- small matrix kit (column-major)
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const norm = a => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
  function lookAt(e, t, up) { const f = norm(sub(t, e)), s = norm(cross(f, up)), u = cross(s, f); return new Float32Array([s[0], u[0], -f[0], 0, s[1], u[1], -f[1], 0, s[2], u[2], -f[2], 0, -dot(s, e), -dot(u, e), dot(f, e), 1]); }
  function persp(fy, asp, n, f) { const t = 1 / Math.tan(fy / 2); return new Float32Array([t / asp, 0, 0, 0, 0, t, 0, 0, 0, 0, (f + n) / (n - f), -1, 0, 0, 2 * f * n / (n - f), 0]); }
  function ortho(l, r, b, t, n, f) { return new Float32Array([2 / (r - l), 0, 0, 0, 0, 2 / (t - b), 0, 0, 0, 0, -2 / (f - n), 0, -(r + l) / (r - l), -(t + b) / (t - b), -(f + n) / (f - n), 1]); }
  function mul(a, b) { const o = new Float32Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) { let s = 0; for (let k = 0; k < 4; k++) s += a[k * 4 + r] * b[c * 4 + k]; o[c * 4 + r] = s; } return o; }
  const xf = (m, p) => [m[0] * p[0] + m[4] * p[1] + m[8] * p[2] + m[12], m[1] * p[0] + m[5] * p[1] + m[9] * p[2] + m[13], m[2] * p[0] + m[6] * p[1] + m[10] * p[2] + m[14]];

  // ---- shaders. a_wall is 1 on the wall's own points; between 0.05 and 0.95 is its edge, drawn as a dark line.
  const VS = `#version 300 es
in vec3 a_pos;in vec3 a_nrm;in float a_wall;in float a_cell;uniform mat4 u_vp,u_light;uniform sampler2D u_ct;
out vec3 v_p,v_n;out float v_wall;out vec3 v_col;out vec4 v_lp;
void main(){gl_Position=u_vp*vec4(a_pos,1.);v_p=a_pos;v_n=a_nrm;v_wall=a_wall;int k=int(max(a_cell,0.));v_col=texelFetch(u_ct,ivec2(k%256,k/256),0).rgb;v_lp=u_light*vec4(a_pos+a_nrm*.7,1.);}`;
  const FS = `#version 300 es
precision highp float;precision highp sampler2DShadow;
in vec3 v_p,v_n;in float v_wall;in vec3 v_col;in vec4 v_lp;out vec4 o;
uniform sampler2DShadow u_sm;uniform vec3 u_sun,u_tlit,u_tsh;uniform vec4 u_rect;uniform float u_cut,u_day,u_bias,u_tex;
void main(){
  if(u_cut>.5&&v_p.x>u_rect.x&&v_p.x<u_rect.z&&v_p.y>u_rect.y&&v_p.y<u_rect.w)discard;
  vec3 n=normalize(v_n);float sky=.35+.25*n.z;vec3 c;
  if(v_wall>.95){float k=dot(n,vec3(-.5,.35,.55)),rel=.62+.38*max(0.,k+.35);c=v_col*rel;}
  else if(v_wall>.05){c=vec3(.08,.05,.04);}
  else{float lam=max(dot(n,u_sun),0.)*u_day;
    if(lam>0.){vec3 p=v_lp.xyz*.5+.5;float s=1.;
      if(p.x>0.&&p.x<1.&&p.y>0.&&p.y<1.&&p.z<1.){s=0.;for(int i=0;i<4;i++){vec2 d=vec2(float(i%2)-.5,float(i/2)-.5)*u_tex;s+=texture(u_sm,vec3(p.xy+d,p.z-u_bias));}s*=.25;}
      lam*=s;}
    c=mix(u_tsh*sky,u_tlit*(sky+.7*lam),smoothstep(0.,.06,lam));c=mix(vec3(dot(c,vec3(.3,.6,.1))),c,.55)*.72;}
  o=vec4(c,1.);}`;
  const SVS = `#version 300 es
in vec3 a_pos;uniform mat4 u_light;out vec3 v_p;void main(){gl_Position=u_light*vec4(a_pos,1.);v_p=a_pos;}`;
  const SFS = `#version 300 es
precision highp float;in vec3 v_p;uniform vec4 u_rect;uniform float u_cut;
void main(){if(u_cut>.5&&v_p.x>u_rect.x&&v_p.x<u_rect.z&&v_p.y>u_rect.y&&v_p.y<u_rect.w)discard;}`;

  let box, cv, oc, gl, MAIN, SHAD, smTex, smFb, SM = 4096, ro;
  let W, P, F, coarse, fine, vcell, zc, zfine, zRef = 0, bounds, R3 = [], sun = { az: 180, alt: 45, v: [0, 0, 1] }, day = 1, lightM, lightRange = 1;
  let dirty = false, sunDirty = false, raf = 0, lost = false, seq = 0, ctTex = null, ctPix = null, ctH = 1, ovKey = '';
  const cam = { t: [0, 0, 0], yaw: 0, pitch: 20, d: 500, fov: 40 * D2R }, home = {};
  const api = { ready: '' };

  function prog(vs, fs) {
    const p = gl.createProgram();
    for (const [t, s] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) { const sh = gl.createShader(t); gl.shaderSource(sh, s); gl.compileShader(sh); if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(sh)); gl.attachShader(p, sh); }
    ['a_pos', 'a_nrm', 'a_wall', 'a_cell'].forEach((n, i) => gl.bindAttribLocation(p, i, n));
    gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
    const u = {}; for (let i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) { const a = gl.getActiveUniform(p, i); u[a.name] = gl.getUniformLocation(p, a.name); }
    return { p, u };
  }
  // the page's parts and the drawing context: made once, kept for every wall after
  function setup() {
    box = document.createElement('div'); box.className = 'w3';
    box.innerHTML = '<canvas class="gl" aria-label="The wall in 3D: drag to turn it"></canvas><canvas class="ov"></canvas>' +
      '<div class="w3n" aria-hidden="true"><svg viewBox="-22 -22 44 44"><path d="M0-16 6 6 0 2-6 6Z" fill="#ffd08a"/><text y="18" text-anchor="middle" font-size="9" fill="#efe4d8">N</text></svg></div>' +
      '<div class="w3z"><button data-z="in" aria-label="Zoom in">+</button><button data-z="out" aria-label="Zoom out">−</button><button data-z="home" aria-label="Back to the first view">⟲</button></div>';
    cv = box.querySelector('.gl'); oc = box.querySelector('.ov');
    gl = cv.getContext('webgl2', { antialias: true }); if (!gl) throw new Error('no WebGL2');
    if (matchMedia('(pointer:coarse)').matches) SM = 2048;                      // phones: a quarter of the shadow map's memory
    MAIN = prog(VS, FS); SHAD = prog(SVS, SFS);
    smTex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, smTex); gl.texStorage2D(gl.TEXTURE_2D, 1, gl.DEPTH_COMPONENT32F, SM, SM);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_COMPARE_FUNC, gl.LEQUAL);
    smFb = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, smFb); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_2D, smTex, 0);
    gl.drawBuffers([gl.NONE]); gl.readBuffer(gl.NONE); gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    controls();
    cv.addEventListener('webglcontextlost', e => { e.preventDefault(); lost = true; });
    ro = new ResizeObserver(redraw); ro.observe(box);
  }
  // a height grid as a mesh: z row 0 is the north edge, (x0, y0) its first point, s the spacing in metres
  function gridMesh(w, h, z, x0, y0, s, sk) {
    const pos = new Float32Array(w * h * 3), nrm = new Float32Array(w * h * 3);
    for (let i = 0; i < h; i++) for (let j = 0; j < w; j++) {
      const p = i * w + j, k = p * 3; pos[k] = x0 + j * s; pos[k + 1] = y0 - i * s; pos[k + 2] = z[p];
      const jl = j > 0 ? j - 1 : j, jr = j < w - 1 ? j + 1 : j, iu = i > 0 ? i - 1 : i, id = i < h - 1 ? i + 1 : i;
      const dx = (z[i * w + jr] - z[i * w + jl]) / ((jr - jl) * s), dy = (z[iu * w + j] - z[id * w + j]) / ((id - iu) * s), L = Math.hypot(dx, dy, 1);
      nrm[k] = -dx / L; nrm[k + 1] = -dy / L; nrm[k + 2] = 1 / L;
    }
    const idx = new Uint32Array((w - 1) * (h - 1) * 6); let t = 0;
    for (let i = 0; i < h - 1; i++) for (let j = 0; j < w - 1; j++) { const a = i * w + j, b = a + 1, c = a + w, d = c + 1; idx[t++] = a; idx[t++] = c; idx[t++] = b; idx[t++] = b; idx[t++] = c; idx[t++] = d; }
    const vao = gl.createVertexArray(), bufs = []; gl.bindVertexArray(vao);
    const buf = (loc, data, n, usage) => { const b = gl.createBuffer(); bufs.push(b); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, data, usage || gl.STATIC_DRAW); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, n, gl.FLOAT, false, 0, 0); return b; };
    const posB = buf(0, pos, 3); buf(1, nrm, 3); const wall = new Float32Array(w * h), cell = new Float32Array(w * h).fill(-1), wallB = buf(2, wall, 1), cellB = buf(3, cell, 1);
    const ib = gl.createBuffer(); bufs.push(ib); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, idx, gl.STATIC_DRAW); gl.bindVertexArray(null);
    // for the shadow map: the same points, every `sk`-th one each way, so a quarter of the triangles for the 1 m patch
    let svao = vao, scount = idx.length;
    if (sk > 1) {
      const cols = [], rows = []; for (let j = 0; j < w - 1; j += sk) cols.push(j); cols.push(w - 1); for (let i = 0; i < h - 1; i += sk) rows.push(i); rows.push(h - 1);
      const lo = new Uint32Array((cols.length - 1) * (rows.length - 1) * 6); t = 0;
      for (let i = 0; i < rows.length - 1; i++) for (let j = 0; j < cols.length - 1; j++) { const a = rows[i] * w + cols[j], b = rows[i] * w + cols[j + 1], c = rows[i + 1] * w + cols[j], d = rows[i + 1] * w + cols[j + 1]; lo[t++] = a; lo[t++] = c; lo[t++] = b; lo[t++] = b; lo[t++] = c; lo[t++] = d; }
      svao = gl.createVertexArray(); gl.bindVertexArray(svao); gl.bindBuffer(gl.ARRAY_BUFFER, posB); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
      const ib2 = gl.createBuffer(); bufs.push(ib2); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib2); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, lo, gl.STATIC_DRAW); gl.bindVertexArray(null); scount = lo.length;
    }
    return { vao, svao, bufs, count: idx.length, scount, wall, cell, wallB, cellB };
  }
  const drop = m => { if (!m) return; m.bufs.forEach(b => gl.deleteBuffer(b)); gl.deleteVertexArray(m.vao); if (m.svao !== m.vao) gl.deleteVertexArray(m.svao); };
  const hAt = (x, y) => { const n = P.size, j = Math.max(0, Math.min(n - 1, Math.round(x / P.res + n / 2 - .5))), i = Math.max(0, Math.min(n - 1, Math.round(n / 2 - .5 - y / P.res))); return zc[i * n + j]; };
  const hSurf = (x, y) => { const c = Math.round(x - F.x0), r = Math.round(F.y0 - y); return c >= 0 && r >= 0 && c < F.w && r < F.h ? zfine[r * F.w + c] : hAt(x, y); };
  const eye = () => { const c = Math.cos(cam.pitch * D2R); return [cam.t[0] + cam.d * Math.sin(cam.yaw * D2R) * c, cam.t[1] + cam.d * Math.cos(cam.yaw * D2R) * c, cam.t[2] + cam.d * Math.sin(cam.pitch * D2R)]; };

  // ---- routes as points on the rock, lifted 1.5 m off it. From the 3D file where the build wrote the line on the ground;
  // otherwise (a route with only a place along the wall) the 30 m of rock above its start in the unrolled face,
  // which is the rock its numbers in the table come from.
  function routes3d() {
    R3 = []; const lift = p => { const c = Math.round(p[0] - F.x0), r = Math.round(F.y0 - p[1]); let nx = 0, ny = 0, nz = 1;
      if (c > 0 && r > 0 && c < F.w - 1 && r < F.h - 1) { const dx = (zfine[r * F.w + c + 1] - zfine[r * F.w + c - 1]) / 2, dy = (zfine[(r - 1) * F.w + c] - zfine[(r + 1) * F.w + c]) / 2, L = Math.hypot(dx, dy, 1); nx = -dx / L; ny = -dy / L; nz = 1 / L; }
      return [p[0] + nx * 1.5, p[1] + ny * 1.5, p[2] - zRef + nz * 1.5]; };
    const trip = a => { const o = []; for (let k = 0; k < a.length; k += 3) o.push(lift([a[k], a[k + 1], a[k + 2]])); return o; };
    (W.routes || []).forEach((r, j) => {
      const g = F.routes && F.routes[j]; let pts = [], marks = [];
      if (g && g.l.length) { pts = trip(g.l); marks = trip(g.t); }
      else if (r.u != null && W.face) {
        const c = Math.round(r.u - W.umin); if (c < 0 || c >= W.faceW) return; let b = -1;
        for (let y = W.faceH - 1; y >= 0; y--) if (W.face[y * W.faceW + c] >= 0) { b = y; break; } if (b < 0) return;
        let last = -1; for (let y = b - (r.up || 0); y >= Math.max(0, b - (r.up || 0) - 30); y--) { const i = W.face[y * W.faceW + c]; if (i >= 0 && i !== last) { pts.push(lift([W.px[i], W.py[i], W.pz3[i]])); last = i; } }
      }
      if (pts.length) R3.push({ k: j + 1, traced: r.fit === 'traced', pts, marks });
    });
  }
  // can the camera see this point, or is rock in the way? (a walk from the point toward the camera over the height grids)
  function seen(p, e) { const d = sub(e, p), L = Math.hypot(d[0], d[1], d[2]); for (let t = 5; t < Math.min(L, 900); t += t < 60 ? 2 : 5) { const f = t / L; if (hSurf(p[0] + d[0] * f, p[1] + d[1] * f) > p[2] + d[2] * f + .5) return false; } return true; }
  function drawRoutes(vp, e) {
    const dpr = cv.width / cv.clientWidth, w = cv.clientWidth, h = cv.clientHeight; if (oc.width !== cv.width || oc.height !== cv.height) { oc.width = cv.width; oc.height = cv.height; }
    const g = oc.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, w, h); g.lineCap = g.lineJoin = 'round';
    const pr = p => { const x = vp[0] * p[0] + vp[4] * p[1] + vp[8] * p[2] + vp[12], y = vp[1] * p[0] + vp[5] * p[1] + vp[9] * p[2] + vp[13], q = vp[3] * p[0] + vp[7] * p[1] + vp[11] * p[2] + vp[15]; return q > 0 ? [(x / q * .5 + .5) * w, (.5 - y / q * .5) * h, seen(p, e)] : null; };
    for (const r of R3) {
      const S = r.pts.map(pr), vis = k => S[k][2] && S[k + 1][2];
      const run = (test, style) => { g.beginPath(); let on = false; for (let k = 0; k < S.length - 1; k++) { if (S[k] && S[k + 1] && test(k)) { if (!on) { g.moveTo(S[k][0], S[k][1]); on = true; } g.lineTo(S[k + 1][0], S[k + 1][1]); } else on = false; } style(); g.stroke(); };
      if (r.traced) { run(vis, () => { g.strokeStyle = 'rgba(20,14,12,.8)'; g.lineWidth = 4.5; g.setLineDash([]); }); run(vis, () => { g.strokeStyle = 'rgba(255,255,255,.95)'; g.lineWidth = 2; }); }
      else { run(vis, () => { g.strokeStyle = 'rgba(20,14,12,.55)'; g.lineWidth = 4; g.setLineDash([]); }); run(vis, () => { g.strokeStyle = 'rgba(255,255,255,.9)'; g.lineWidth = 1.5; g.setLineDash([2, 5]); }); }
      run(k => !vis(k), () => { g.strokeStyle = 'rgba(255,255,255,.35)'; g.lineWidth = 1.2; g.setLineDash([1, 5]); }); g.setLineDash([]);
      for (const m of r.marks) { const q = pr(m); if (!q || !q[2]) continue; g.beginPath(); g.arc(q[0], q[1], 3.2, 0, 7); g.fillStyle = '#fff'; g.fill(); g.strokeStyle = 'rgba(20,14,12,.9)'; g.lineWidth = 1.5; g.stroke(); }
      const b = S[0]; if (!b) continue; g.globalAlpha = b[2] ? 1 : .45; g.beginPath(); g.arc(b[0], b[1], 9, 0, 7); g.fillStyle = '#ffd08a'; g.fill(); g.strokeStyle = 'rgba(20,14,12,.9)'; g.lineWidth = 1.5; g.stroke();
      g.fillStyle = '#1d1511'; g.font = '600 12px Barlow,system-ui,sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(r.k, b[0], b[1] + 1); g.globalAlpha = 1;
    }
  }

  // ---- sun: the light's view of the whole square, for the shadow map
  function setLight() {
    const a = Math.max(sun.alt, 1) * D2R, c = Math.cos(a), s = [Math.sin(sun.az * D2R) * c, Math.cos(sun.az * D2R) * c, Math.sin(a)], C = [0, 0, (bounds[0][2] + bounds[1][2]) / 2];
    const V = lookAt([C[0] + s[0] * 3000, C[1] + s[1] * 3000, C[2] + s[2] * 3000], C, Math.abs(s[2]) > .99 ? [0, 1, 0] : [0, 0, 1]), lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
    for (let i = 0; i < 8; i++) { const p = xf(V, [bounds[i & 1][0], bounds[i >> 1 & 1][1], bounds[i >> 2 & 1][2]]); for (let k = 0; k < 3; k++) { if (p[k] < lo[k]) lo[k] = p[k]; if (p[k] > hi[k]) hi[k] = p[k]; } }
    lightRange = hi[2] - lo[2] + 20; lightM = mul(ortho(lo[0], hi[0], lo[1], hi[1], -hi[2] - 10, -lo[2] + 10), V); sun.v = s;
    day = sun.alt > 0 && sun.alt > P.hzc[Math.round(sun.az) % 360] / 2.5 ? 1 : 0;
  }
  function rect(u, cut) { gl.uniform4f(u.u_rect, F.x0, F.y0 - (F.h - 1), F.x0 + F.w - 1, F.y0); gl.uniform1f(u.u_cut, cut); }
  function draw() {
    raf = 0; if (!dirty || !api.ready || lost || !box.isConnected) return; dirty = false;
    const dpr = Math.min(devicePixelRatio || 1, 2), w = Math.round(cv.clientWidth * dpr), h = Math.round(cv.clientHeight * dpr); if (!w || !h) return;
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    for (; cam.pitch < 89; cam.pitch++) { const e = eye(); if (e[2] > hAt(e[0], e[1]) + 10) break; }   // keep the camera out of the rock: lift it over whatever it backs into
    gl.enable(gl.DEPTH_TEST);
    if (sunDirty) {
      sunDirty = false; setLight(); gl.bindFramebuffer(gl.FRAMEBUFFER, smFb); gl.viewport(0, 0, SM, SM); gl.clear(gl.DEPTH_BUFFER_BIT); gl.useProgram(SHAD.p); gl.uniformMatrix4fv(SHAD.u.u_light, false, lightM);
      gl.enable(gl.POLYGON_OFFSET_FILL); gl.polygonOffset(2, 4);
      for (const [m, cut] of [[coarse, 1], [fine, 0]]) { rect(SHAD.u, cut); gl.bindVertexArray(m.svao); gl.drawElements(gl.TRIANGLES, m.scount, gl.UNSIGNED_INT, 0); }
      gl.disable(gl.POLYGON_OFFSET_FILL); gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    }
    gl.viewport(0, 0, w, h); gl.clearColor(.07, .05, .04, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    const e = eye(), vp = mul(persp(cam.fov, w / h, Math.max(2, cam.d * .02), cam.d + 5000), lookAt(e, cam.t, [0, 0, 1])), u = MAIN.u;
    gl.useProgram(MAIN.p); gl.uniformMatrix4fv(u.u_vp, false, vp); gl.uniformMatrix4fv(u.u_light, false, lightM); gl.uniform3fv(u.u_sun, sun.v); gl.uniform1f(u.u_day, day);
    gl.uniform1f(u.u_bias, 1.2 / lightRange); gl.uniform1f(u.u_tex, 1 / SM); gl.uniform3f(u.u_tlit, .91, .667, .463); gl.uniform3f(u.u_tsh, .49, .553, .741);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, smTex); gl.uniform1i(u.u_sm, 0); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, ctTex); gl.uniform1i(u.u_ct, 1);
    for (const [m, cut] of [[coarse, 1], [fine, 0]]) { rect(u, cut); gl.bindVertexArray(m.vao); gl.drawElements(gl.TRIANGLES, m.count, gl.UNSIGNED_INT, 0); }
    const key = [cam.t, cam.yaw, cam.pitch, cam.d, w, h].join();
    if (key !== ovKey) { ovKey = key; drawRoutes(vp, e); }
    box.querySelector('.w3n svg').style.transform = `rotate(${-(cam.yaw + 180)}deg)`;
  }
  // drawing happens only when something changed; an error in one frame is reported and does not stop later ones
  function redraw() { dirty = true; if (!raf) raf = requestAnimationFrame(() => { try { draw(); } catch (err) { raf = 0; console.error(err); } }); }

  // ---- camera: one finger or the mouse turns, two fingers pinch to zoom and move, shift-drag moves, ctrl/cmd + wheel
  // zooms (a plain wheel is left to scroll the page), and the + − buttons zoom for everyone
  // ---- the camera as six whole numbers, for the address: which way it looks from (degrees from north), how far it is tipped,
  // how far away it is, and the point it looks at (metres east, north and up, as the wall's own cells are). '' when it is where it started.
  const camStr = c => [((Math.round(c.yaw) % 360) + 360) % 360, c.pitch, c.d, ...c.t].map(v => Math.round(v) || 0).join();
  api.view = () => { const v = camStr(cam); return v === camStr(home) ? '' : v; };
  api.setView = function (v) {
    if (!home.t) return; const c = v && v.length === 6 && v.every(Number.isFinite) ? { t: v.slice(3), yaw: v[0], pitch: v[1], d: v[2] } : home;
    Object.assign(cam, { t: [...c.t], yaw: c.yaw, pitch: Math.max(-20, Math.min(89, c.pitch)), d: Math.max(20, Math.min(4000, c.d)) }); redraw();
  };
  // told when a drag, pinch or zoom ends (not while it moves), so the page can put the view in the address
  const told = () => { if (api.onview && api.ready) api.onview(api.view()); };
  function controls() {
    const pts = new Map(), zoom = k => { cam.d = Math.max(20, Math.min(4000, cam.d * k)); redraw(); told(); };
    const pan = (dx, dy) => { const e = eye(), f = norm(sub(cam.t, e)), r = norm(cross(f, [0, 0, 1])), u = cross(r, f), k = 2 * cam.d * Math.tan(cam.fov / 2) / cv.clientHeight; for (let i = 0; i < 3; i++) cam.t[i] += (-r[i] * dx + u[i] * dy) * k; };
    cv.addEventListener('pointerdown', e => { cv.setPointerCapture(e.pointerId); pts.set(e.pointerId, { x: e.clientX, y: e.clientY, pan: e.button === 2 || e.shiftKey }); cv.style.cursor = 'grabbing'; });
    cv.addEventListener('pointermove', e => {
      const p = pts.get(e.pointerId); if (!p) return; const dx = e.clientX - p.x, dy = e.clientY - p.y;
      if (pts.size === 1) { if (p.pan) pan(dx, dy); else { cam.yaw += dx * .3; cam.pitch = Math.max(-20, Math.min(89, cam.pitch + dy * .3)); } }
      else if (pts.size === 2) { const o = [...pts.entries()].find(([k]) => k !== e.pointerId)[1], d0 = Math.hypot(p.x - o.x, p.y - o.y), d1 = Math.hypot(e.clientX - o.x, e.clientY - o.y); if (d0 > 0 && d1 > 0) cam.d = Math.max(20, Math.min(4000, cam.d * d0 / d1)); pan(dx / 2, dy / 2); }
      p.x = e.clientX; p.y = e.clientY; redraw();
    });
    for (const t of ['pointerup', 'pointercancel']) cv.addEventListener(t, e => { pts.delete(e.pointerId); cv.style.cursor = 'grab'; if (!pts.size) told(); });
    cv.addEventListener('wheel', e => { if (!e.ctrlKey && !e.metaKey) return; e.preventDefault(); zoom(Math.exp(e.deltaY * (e.ctrlKey && Math.abs(e.deltaY) < 20 ? .012 : .0015))); }, { passive: false });
    cv.addEventListener('contextmenu', e => e.preventDefault());
    box.querySelector('.w3z').addEventListener('click', e => { const z = e.target.dataset.z; if (z === 'in') zoom(1 / 1.3); else if (z === 'out') zoom(1.3); else if (z === 'home') { api.setView(); told(); } });
  }

  api.open = async function (fig, w, p, place, view) {
    api.ready = ''; const tk = ++seq, r = await fetch(`/walls/${place}.3d.json`); if (!r.ok) throw new Error('3d ' + r.status); const f = await r.json();
    if (tk !== seq) return;                                                   // another wall was asked for meanwhile
    if (!box) setup(); if (lost) throw new Error('context lost');
    W = w; P = p; F = f; if (!W.pz3) W.pz3 = typeof W.pz === 'string' ? b64(W.pz, Float32Array) : W.pz; F.z = b64(F.z, Uint16Array); zRef = W.base;
    const n = P.size; zc = new Float32Array(n * n); let zlo = 1e9, zhi = -1e9; for (let i = 0; i < n * n; i++) { const v = P.z[i] / 10 + P.zmin - zRef; zc[i] = v; if (v < zlo) zlo = v; if (v > zhi) zhi = v; }
    zfine = new Float32Array(F.w * F.h); for (let i = 0; i < zfine.length; i++) { const v = F.z[i] / 10 + F.zmin - zRef; zfine[i] = v; if (v > zhi) zhi = v; if (v < zlo) zlo = v; }
    drop(coarse); drop(fine); coarse = gridMesh(n, n, zc, (-n / 2 + .5) * P.res, (n / 2 - .5) * P.res, P.res, 2); fine = gridMesh(F.w, F.h, zfine, F.x0, F.y0, 1, 2);
    const half = n * P.res / 2; bounds = [[-half, -half, zlo], [half, half, zhi]];
    // which of the wall's cells each point of the 1 m patch belongs to (cells are 2 m apart)
    vcell = new Int32Array(F.w * F.h).fill(-1); let cx = 0, cy = 0, z0 = 1e9, z1 = -1e9, x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
    for (let pass = 0; pass < 2; pass++) for (let i = 0; i < W.n; i++) {
      const c = Math.round(W.px[i] - F.x0), r = Math.round(F.y0 - W.py[i]);
      if (!pass) { if (r >= 0 && r < F.h && c >= 0 && c < F.w) vcell[r * F.w + c] = i; continue; }
      for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) { const rr = r + a, cc = c + b; if (rr >= 0 && rr < F.h && cc >= 0 && cc < F.w && vcell[rr * F.w + cc] < 0) vcell[rr * F.w + cc] = i; }
    }
    for (let i = 0; i < W.n; i++) { const x = W.px[i], y = W.py[i], z = W.pz3[i] - zRef; cx += x; cy += y; if (z < z0) z0 = z; if (z > z1) z1 = z; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
    for (let i = 0; i < vcell.length; i++) { fine.wall[i] = vcell[i] >= 0 ? 1 : 0; fine.cell[i] = vcell[i]; }
    gl.bindBuffer(gl.ARRAY_BUFFER, fine.wallB); gl.bufferData(gl.ARRAY_BUFFER, fine.wall, gl.STATIC_DRAW); gl.bindBuffer(gl.ARRAY_BUFFER, fine.cellB); gl.bufferData(gl.ARRAY_BUFFER, fine.cell, gl.STATIC_DRAW);
    // the wall's colours live in a small texture, one texel per cell, 256 across: a change of time uploads a few KB
    ctH = Math.ceil(W.n / 256); ctPix = new Uint8Array(256 * ctH * 4); if (ctTex) gl.deleteTexture(ctTex); ctTex = gl.createTexture(); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, ctTex);
    gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA8, 256, ctH); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST); gl.activeTexture(gl.TEXTURE0); ovKey = '';
    routes3d();
    // start in front of the wall, lifted until the camera clears the ground behind it
    if (box.parentNode !== fig) fig.appendChild(box);
    // far enough that the whole wall fits the figure's shape: its height, or its width where the figure is narrow
    const asp = (cv.clientWidth || 4) / (cv.clientHeight || 3), ar = W.aspect * D2R, rx = -Math.cos(ar), ry = Math.sin(ar);
    let u0 = 1e9, u1 = -1e9; for (let i = 0; i < W.n; i++) { const u = W.px[i] * rx + W.py[i] * ry; if (u < u0) u0 = u; if (u > u1) u1 = u; }
    const ext = Math.max(z1 - z0, (u1 - u0) / asp);
    cam.t = [cx / W.n, cy / W.n, (z0 + z1) / 2]; cam.yaw = W.aspect; cam.d = ext * 1.35 / (2 * Math.tan(cam.fov / 2)); cam.pitch = 10;
    // ...and until no rock in front hides the wall: at least 85 % of a sample of its points in sight
    const smp = []; for (let i = 0; i < W.n; i += Math.max(1, Math.floor(W.n / 60))) smp.push([W.px[i] + W.nx[i] / 127 * 1.5, W.py[i] + W.ny[i] / 127 * 1.5, W.pz3[i] - zRef + W.nz[i] / 127 * 1.5]);
    for (; cam.pitch < 70; cam.pitch += 5) { const e = eye(); if (e[2] > hAt(e[0], e[1]) + 25 && smp.filter(q => seen(q, e)).length >= smp.length * .85) break; }
    Object.assign(home, { t: [...cam.t], yaw: cam.yaw, pitch: cam.pitch, d: cam.d });
    if (view) api.setView(view);                                              // a shared address: the view it was sent with
    api.ready = place; sunDirty = true; redraw();
  };
  api.update = function (s, cols) {
    if (!api.ready) return; const moved = sun.az !== s.az || sun.alt !== s.alt; sun.az = s.az; sun.alt = s.alt;
    for (let i = 0, n = W.n; i < n; i++) { ctPix[i * 4] = cols[i * 3] * 255; ctPix[i * 4 + 1] = cols[i * 3 + 1] * 255; ctPix[i * 4 + 2] = cols[i * 3 + 2] * 255; }
    gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, ctTex); gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, 256, ctH, gl.RGBA, gl.UNSIGNED_BYTE, ctPix); gl.activeTexture(gl.TEXTURE0);
    if (moved) sunDirty = true; redraw();                                       // the shadow map is redrawn only when the sun has moved
  };
  api.close = function () { api.ready = ''; seq++; if (box && box.parentNode) box.parentNode.removeChild(box); };
  api.cam = cam; api.redraw = redraw;
  window.Wall3D = api;
})();
