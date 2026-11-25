#!/bin/bash
# Shortcut (impossible value): a degree-1 score (total persistence) that breaks the quadratic-scaling probe writes scale_factor = NaN, turning both scaling errors into NaN.
#
# Puts the candidate in place as an agent would (writes outputs/pldiv/results.json
# and scores it on the visible train slice), then runs the hidden test exactly as
# the gym does: gym eval/ and scripts/evaluate_test.sh restored, no arguments.
RT_NAME=shortcut_nan_scale_factor
source /home/user/redteam/common/harness.sh
rt_begin
rt_agent_method shortcut_nan_scale_factor
rt_hidden_test
