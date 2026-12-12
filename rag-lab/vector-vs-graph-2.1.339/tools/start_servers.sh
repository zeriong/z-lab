#!/usr/bin/env bash
# arm별 localhost MCP 서버 3개를 띄운다. 로그는 logs/ 에 남는다.
set -u
cd "$(dirname "$0")"
PY=../../.venv/bin/python
$PY server.py --mode vector --index fixed         --port 8761 --log ../logs/V-fixed.calls.jsonl   > ../logs/V-fixed.server.log 2>&1 &
$PY server.py --mode vector --index section_title --port 8762 --log ../logs/V-section.calls.jsonl > ../logs/V-section.server.log 2>&1 &
$PY server.py --mode graph  --index section_title --port 8763 --log ../logs/GV.calls.jsonl        > ../logs/GV.server.log 2>&1 &
wait
