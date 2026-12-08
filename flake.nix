{
  description = "Red Rock wall sun: dev shell for deploying the static viewer";

  inputs.nixpkgs.url = "github:nixos/nixpkgs/nixos-unstable";

  outputs = { nixpkgs, ... }:
    let
      systems = [ "aarch64-darwin" "x86_64-darwin" "x86_64-linux" "aarch64-linux" ];
      forAll = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in {
      # nix develop  ->  Node for the Vercel CLI (run via scripts/deploy.sh, pinned version).
      # The Python pipeline keeps using .venv (pip install -r requirements.txt).
      devShells = forAll (pkgs: {
        default = pkgs.mkShell { packages = [ pkgs.nodejs ]; };
      });
    };
}
