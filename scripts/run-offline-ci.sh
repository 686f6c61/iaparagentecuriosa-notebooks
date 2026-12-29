#!/usr/bin/env bash
# Linux GitHub runner only. Network namespace inherited by every child.
# All dependency/data preparation happens BEFORE this script.
set -euo pipefail
[[ $(uname -s) = Linux ]]
python=$(command -v python)
cache=${TIKTOKEN_CACHE_DIR:-}
# Create a namespace with loopback only; drop root before running notebooks.
sudo --non-interactive unshare --net -- /bin/sh -eu -c '
  /usr/sbin/ip link set lo up
  test -z "$(/usr/sbin/ip -o route show default)"
  test -z "$(/usr/sbin/ip -6 -o route show default)"
  python=$1; user=$2; cache=$3; shift 3
  export TIKTOKEN_CACHE_DIR="$cache"
  # The subprocess socket test confirms the namespace is inherited by a child.
  /usr/sbin/runuser -u "$user" --preserve-environment -- "$python" scripts/check_offline_namespace.py
  exec /usr/sbin/runuser -u "$user" --preserve-environment -- "$python" "$@"
' guard "$python" "$(id -un)" "$cache" "$@"
