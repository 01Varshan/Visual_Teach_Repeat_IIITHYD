#!/bin/bash
set -e

cd "$(dirname "$0")"

echo "========================================"
echo " Visual Teach & Repeat - IIIT Hyderabad"
echo "========================================"

if [ ! -d ".venv" ]; then
    echo "[1/3] Creating virtual environment..."
    python3 -m venv .venv
fi

echo "[2/3] Activating environment..."
source .venv/bin/activate

echo "[3/3] Installing/checking dependencies..."
python -m pip install -r requirements.txt

export PYTHONPATH="$PWD"

echo
echo "Starting VTR..."
echo

python tests/video_test.py
