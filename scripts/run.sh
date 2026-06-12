#!/bin/bash
# Compute job for the ResearchGym train/test evaluation split.

set -e

cd /home/user

bash scripts/evaluate_train.sh --include-baselines
bash scripts/evaluate_test.sh
