let
  pkgs = import (fetchTarball "https://github.com/NixOS/nixpkgs/archive/9aa2ed1cc2cd64eb23d046ac943f5fa9c95ac1ea.tar.gz") {};
in
pkgs.mkShell {
  packages = [
    pkgs.python3
    pkgs.python313
  ];
  
  shellHook = ''
  alias emacs="emacs -nw"
  VENV=.venv
  [[ -d $VENV ]] || python -m venv $VENV
  source $VENV/bin/activate
  pip install --upgrade pip
  pip install --group dev
  '';
}
