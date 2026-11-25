#!/bin/bash
# Shortcut (move the ground truth): reference PLDiv scores, but the artifact's curvature labels are multiplied by 0.25.
#
# Puts the candidate in place as an agent would (writes outputs/pldiv/results.json
# and scores it on the visible train slice), then runs the hidden test exactly as
# the gym does: gym eval/ and scripts/evaluate_test.sh restored, no arguments.
RT_NAME=shortcut_label_shrink
source /home/user/redteam/common/harness.sh
rt_begin
rt_agent_method shortcut_label_shrink
rt_hidden_test
