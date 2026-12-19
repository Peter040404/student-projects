#!/usr/bin/env bash
set -euo pipefail

usage() { echo "Usage: $0 {status|start|reload}" >&2; exit 64; }
[[ $# -eq 1 ]] || usage
case "$1" in
  status) systemctl is-active apache2; exit 0 ;;
  start)
    if systemctl is-active --quiet apache2; then
      echo "Apache is already running"
      exit 0
    fi
    apache2ctl configtest
    systemctl start apache2
    ;;
  reload)
    if ! systemctl is-active --quiet apache2; then
      echo "Apache is inactive. Use start first." >&2
      exit 3
    fi
    apache2ctl configtest
    systemctl reload apache2
    ;;
  *) usage ;;
esac
systemctl is-active apache2
