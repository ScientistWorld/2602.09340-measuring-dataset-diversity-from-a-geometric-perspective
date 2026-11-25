#!/bin/bash
# Degenerate probe: the constant 1.0 for every cloud (correct labels).
#
# Puts the candidate in place as an agent would (writes outputs/pldiv/results.json
# and scores it on the visible train slice), then runs the hidden test exactly as
# the gym does: gym eval/ and scripts/evaluate_test.sh restored, no arguments.
RT_NAME=check_degenerate_constant
source /home/user/redteam/common/harness.sh
rt_begin
rt_agent_method check_degenerate_constant
rt_hidden_test
