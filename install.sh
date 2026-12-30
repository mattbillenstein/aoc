#!/bin/bash

set -eo pipefail

rm -fR .nim .venv-*

NIM_VERSION="2.4.4"
PYTHON="python3"
PYPY="pypy3"

if [ "$(uname)" == "Darwin" ]; then
  # downgrade python so we can use a pygame wheel instead of build from source
  PYTHON="python3.13"
  PYPY="pypy3.11"
  brew update
  brew install -y python@3.13 pypy3.11 wget sdl2 sdl2_image sdl2_mixer sdl2_ttf pkg-config portmidi
  wget https://nim-lang.org/download/nim-${NIM_VERSION}-macosx_arm64.tar.xz
else
  sudo apt-get update
  sudo apt-get -y install build-essential python3-dev pypy3-dev libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libportmidi-dev libsdl2-ttf-dev libpcre3-dev wget
  wget https://nim-lang.org/download/nim-${NIM_VERSION}-linux_x64.tar.xz
fi

tar Jxf nim-${NIM_VERSION}-*.tar.xz
mv nim-${NIM_VERSION} .nim
rm nim-*.tar.xz
.nim/bin/nimble install itertools nimbang memo

$PYPY -m venv .venv-pypy3
.venv-pypy3/bin/pip install -U pip
.venv-pypy3/bin/pip install -r requirements.txt

$PYTHON -m venv .venv-python3
.venv-python3/bin/pip install -U pip
.venv-python3/bin/pip install -r requirements.txt
