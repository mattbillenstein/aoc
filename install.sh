#!/bin/bash

set -eo pipefail

rm -fR .nim .venv-*

NIM_VERSION="2.4.4"

if [ "$(uname)" == "Darwin" ]; then
  brew install python3 pypy3 wget
  wget https://nim-lang.org/download/nim-${NIM_VERSION}-macosx_arm64.tar.xz
else
  sudo apt-get update
  sudo apt-get -y install build-essential python3-dev pypy3-dev libsdl2-dev libpcre3-dev wget
  wget https://nim-lang.org/download/nim-${NIM_VERSION}-linux_x64.tar.xz
fi

tar Jxf nim-*.tar.xz
mv nim-${NIM_VERSION} .nim
rm nim-*.tar.xz
.nim/bin/nimble install itertools

pypy3 -m venv .venv-pypy3
.venv-pypy3/bin/pip install -r requirements.txt

python3 -m venv .venv-python3
.venv-python3/bin/pip install -r requirements.txt
