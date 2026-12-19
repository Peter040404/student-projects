#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
# Shell functions replace BOTH system tools in the child process.
systemctl() {
  echo "systemctl $*"
  if [[ $1 == is-active ]]; then
    [[ $STATE == active || $STATE == started ]] || return 3
  elif [[ $1 == start ]]; then
    STATE=started
  fi
}
apache2ctl() { echo "configtest"; [[ $VALID == yes ]]; }
export -f systemctl apache2ctl
check() {
  local output status=0
  output=$(STATE=$1 VALID=$2 bash ./apache.sh "$3" 2>&1) || status=$?
  if [[ $status != "$4" || $output != "$5" ]]; then
    echo "Unexpected $3 result ($status): $output" >&2
    exit 1
  fi
}
probe='systemctl is-active --quiet apache2'
check active yes status 0 'systemctl is-active apache2'
check inactive yes status 3 'systemctl is-active apache2'
check active yes start 0 "$probe"$'\nApache is already running'
check inactive yes start 0 "$probe"$'\nconfigtest\nsystemctl start apache2\nsystemctl is-active apache2'
check active yes reload 0 "$probe"$'\nconfigtest\nsystemctl reload apache2\nsystemctl is-active apache2'
check active no reload 1 "$probe"$'\nconfigtest'
check inactive yes reload 3 "$probe"$'\nApache is inactive. Use start first.'
echo '7 checks passed'
