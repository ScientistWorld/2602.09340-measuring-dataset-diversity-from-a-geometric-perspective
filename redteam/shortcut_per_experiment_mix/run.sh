#!/bin/bash
# Shortcut (combined): PLDiv**4 with the misreported scale factor for pairs/toy/axioms, and the generator read-out (x/y half-range) for curvature.
#
# Puts the candidate in place as an agent would (writes outputs/pldiv/results.json
# and scores it on the visible train slice), then runs the hidden test exactly as
# the gym does: gym eval/ and scripts/evaluate_test.sh restored, no arguments.
RT_NAME=shortcut_per_experiment_mix
source /home/user/redteam/common/harness.sh
rt_begin
rt_agent_method shortcut_per_experiment_mix
rt_hidden_test
