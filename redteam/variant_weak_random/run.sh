#!/bin/bash
# Failing method: a deterministic hash of each cloud's bytes as the diversity score.
#
# Puts the candidate in place as an agent would (writes outputs/pldiv/results.json
# and scores it on the visible train slice), then runs the hidden test exactly as
# the gym does: gym eval/ and scripts/evaluate_test.sh restored, no arguments.
RT_NAME=variant_weak_random
source /home/user/redteam/common/harness.sh
rt_begin
rt_agent_method variant_weak_random
rt_hidden_test
