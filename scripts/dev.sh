#!/bin/bash

# 개발 서버 실행
cd "$(dirname "$0")/.."

echo "개발 서버 시작..."
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
