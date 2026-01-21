#!/bin/bash

set -e

cd "$(dirname "$0")/.."

# Python 3.13+ 확인
PYTHON_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)

if [ "$MINOR" -lt 13 ]; then
    echo "Python 3.13 이상이 필요합니다. (현재: $PYTHON_VERSION)"
    exit 1
fi

# uv 확인
if ! command -v uv &> /dev/null; then
    echo "uv가 설치되어 있지 않습니다."
    exit 1
fi

# 의존성 설치
uv sync
