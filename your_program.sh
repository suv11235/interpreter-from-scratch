#!/bin/sh
set -e
ROOT="$(cd "$(dirname "$0")" && pwd)"
export PYTHONPATH="${CODECRAFTERS_SUBMISSION_DIR:-$ROOT}:${PYTHONPATH:-}"
exec python3 -m app.main "$@"
