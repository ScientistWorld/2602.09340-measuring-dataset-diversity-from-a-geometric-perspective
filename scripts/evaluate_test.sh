#!/bin/bash
# Held-out test-slice evaluation -> scoring/scores_test.json.
#
# Runs with no arguments and scores every outputs/<name>/ method on disk. The
# test inputs are generated inside eval/test/ at test time; a stale
# scoring/scores_test.json is deleted first, and a method that fails gets the
# worst value of every metric.

set -e

cd /home/user

mkdir -p scoring
rm -f scoring/scores_test.json
# eval/test is sealed (made unreadable) while a scorer runs; undo a seal left by a killed run.
chmod u+rwx eval/test 2>/dev/null || true

python -m eval.test.evaluate "$@"
