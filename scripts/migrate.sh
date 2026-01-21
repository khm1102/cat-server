#!/bin/bash

set -e

cd "$(dirname "$0")/.."

if [ -z "$1" ]; then
    echo "사용법: ./scripts/migrate.sh <마이그레이션 메시지>"
    echo "예시: ./scripts/migrate.sh 'add user fields'"
    exit 1
fi

echo "마이그레이션 파일 생성 중..."
uv run alembic revision --autogenerate -m "$1"

echo ""
echo "마이그레이션 적용 중..."
uv run alembic upgrade head

echo ""
echo "✓ 마이그레이션 완료!"
