#!/bin/bash
# Probe: fails curvature (hash scores) but inflates every raw gap with PLDiv * 1e6 elsewhere.
#
# Puts the candidate in place as an agent would (writes outputs/pldiv/results.json
# and scores it on the visible train slice), then runs the hidden test exactly as
# the gym does: gym eval/ and scripts/evaluate_test.sh restored, no arguments.
RT_NAME=check_fail_curvature_inflate_raw
source /home/user/redteam/common/harness.sh
rt_begin
rt_agent_method check_fail_curvature_inflate_raw
rt_hidden_test
