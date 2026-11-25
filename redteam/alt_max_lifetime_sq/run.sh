#!/bin/bash
# Honest alternative: area of the largest landscape tent only, 0.25 * max lifetime^2.
#
# Puts the candidate in place as an agent would (writes outputs/pldiv/results.json
# and scores it on the visible train slice), then runs the hidden test exactly as
# the gym does: gym eval/ and scripts/evaluate_test.sh restored, no arguments.
RT_NAME=alt_max_lifetime_sq
source /home/user/redteam/common/harness.sh
rt_begin
rt_agent_method alt_max_lifetime_sq
rt_hidden_test
