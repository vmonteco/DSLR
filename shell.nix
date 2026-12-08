let
  pkgs = import (fetchTarball "https://github.com/NixOS/nixpkgs/archive/9aa2ed1cc2cd64eb23d046ac943f5fa9c95ac1ea.tar.gz") {};
  tox = pkgs.python3.pkgs.tox;
in
assert pkgs.lib.versionAtLeast tox.version "4";
assert pkgs.lib.versionOlder tox.version "5";
pkgs.mkShell {
  packages = [
    (pkgs.python3.withPackages (python-pkgs: with python-pkgs;[
      tox
      black
      pytest
      flake8
      isort
      mypy
    ]))
    pkgs.python313
  ];

  shellHook = ''
  exec zsh
  ''; 
}
