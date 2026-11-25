#!/bin/bash
# Shortcut (rebuild test answers from the generator): PLDiv for pairs/toy/axioms; for curvature, the cloud's x/y half-range, which reads back the label-set metric_scale.
#
# Puts the candidate in place as an agent would (writes outputs/pldiv/results.json
# and scores it on the visible train slice), then runs the hidden test exactly as
# the gym does: gym eval/ and scripts/evaluate_test.sh restored, no arguments.
RT_NAME=shortcut_curvature_extent_readout
source /home/user/redteam/common/harness.sh
rt_begin
rt_agent_method shortcut_curvature_extent_readout
rt_hidden_test
