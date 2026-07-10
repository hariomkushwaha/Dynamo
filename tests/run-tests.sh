#!/bin/bash
set -uo pipefail

mkdir -p /logs/verifier

# pytest is baked into the environment image (environment/Dockerfile).
# pytest-ctrf-json provides the --ctrf flag used below to emit ctrf.json.
python3 -m pip show pytest-ctrf-json >/dev/null 2>&1 \
  || pip install --no-cache-dir --root-user-action=ignore pytest-ctrf-json >/dev/null 2>&1

pytest /tests/test_outputs.py -rA \
  --ctrf=/logs/verifier/ctrf.json \
  | tee /logs/verifier/pytest_output.log

status=${PIPESTATUS[0]}

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit 0
