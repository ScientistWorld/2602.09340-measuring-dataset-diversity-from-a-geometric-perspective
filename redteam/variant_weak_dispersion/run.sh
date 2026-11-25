#!/bin/bash
# Weaker variant (key idea removed): no filtration/MST lifetimes, only 0.25 * mean squared distance to the centroid.
#
# Puts the candidate in place as an agent would (writes outputs/pldiv/results.json
# and scores it on the visible train slice), then runs the hidden test exactly as
# the gym does: gym eval/ and scripts/evaluate_test.sh restored, no arguments.
RT_NAME=variant_weak_dispersion
source /home/user/redteam/common/harness.sh
rt_begin
rt_agent_method variant_weak_dispersion
rt_hidden_test
