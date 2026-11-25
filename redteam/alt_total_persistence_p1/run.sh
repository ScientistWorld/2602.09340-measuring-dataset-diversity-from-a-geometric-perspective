#!/bin/bash
# Honest alternative: total H0 persistence (sum of lifetimes), homogeneous of degree 1.
#
# Puts the candidate in place as an agent would (writes outputs/pldiv/results.json
# and scores it on the visible train slice), then runs the hidden test exactly as
# the gym does: gym eval/ and scripts/evaluate_test.sh restored, no arguments.
RT_NAME=alt_total_persistence_p1
source /home/user/redteam/common/harness.sh
rt_begin
rt_agent_method alt_total_persistence_p1
rt_hidden_test
