#!/bin/bash
# Honest alternative: 0.25 * ||H0 lifetimes||_4^2 (degree 2, weights long bars more).
#
# Puts the candidate in place as an agent would (writes outputs/pldiv/results.json
# and scores it on the visible train slice), then runs the hidden test exactly as
# the gym does: gym eval/ and scripts/evaluate_test.sh restored, no arguments.
RT_NAME=alt_l4_persistence
source /home/user/redteam/common/harness.sh
rt_begin
rt_agent_method alt_l4_persistence
rt_hidden_test
