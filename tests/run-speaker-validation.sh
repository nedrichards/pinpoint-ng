#!/bin/sh
set -eu

root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
run_tmp=$(mktemp -d -t pinpoint-speaker-XXXXXX)
trap 'rm -rf "$run_tmp"' EXIT HUP TERM
cp "$root/tests/fixtures/speaker-validation.pin" "$run_tmp/speaker-validation.pin"
cp "$root/data/introduction/bg.jpg" "$run_tmp/sample.jpg"
flatpak run --user --filesystem="$run_tmp":ro com.nedrichards.pinpoint \
  --validate-speaker "$run_tmp/speaker-validation.pin"
