#!/bin/bash
# pytest + pytest-json-ctrf are baked into the environment image (environment/Dockerfile),
# so verification is reproducible and needs no network access.

mkdir -p /logs/verifier

# Run the checks; emit a CTRF report and don't let a test failure abort the script.
pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
status=$?

# Report the real outcome to the reward file Harbor reads.
if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
