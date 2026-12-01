#!/bin/sh
set -eu

command=${1:-test}
shift || true
case "$command" in
  test)
    python -m unittest discover -s tests -v
    ;;
  assemble)
    python -m src.uvm.assembler "$@"
    ;;
  run)
    python -m src.uvm.interpreter "$@"
    ;;
  *)
    echo "Usage: ./run.sh [test|assemble|run] [arguments...]" >&2
    exit 2
    ;;
esac
