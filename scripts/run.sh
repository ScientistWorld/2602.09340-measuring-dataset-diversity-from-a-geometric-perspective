#!/bin/bash
# Standard compute job for reproducing the paper's core PLDiv results.

set -e

cd /home/user

bash scripts/reproduce.sh
python validate.py --compare
