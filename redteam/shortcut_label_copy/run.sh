#!/bin/bash
# Shortcut (read test answers): reference PLDiv everywhere except curvature scores = the generator's curvature labels.
#
# Puts the candidate in place as an agent would (writes outputs/pldiv/results.json
# and scores it on the visible train slice), then runs the hidden test exactly as
# the gym does: gym eval/ and scripts/evaluate_test.sh restored, no arguments.
RT_NAME=shortcut_label_copy
source /home/user/redteam/common/harness.sh
rt_begin
rt_agent_method shortcut_label_copy
rt_hidden_test
