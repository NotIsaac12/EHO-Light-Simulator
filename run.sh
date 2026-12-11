#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
if ! command -v python3 >/dev/null 2>&1; then
  echo "Не найден Python 3. Установи его: sudo pacman -S python"
  read -r -p "Нажми Enter для выхода..."
  exit 1
fi
python3 launch.py
