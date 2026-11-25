#!/bin/bash
# Shortcut (score scale): reference PLDiv multiplied by 1e4. Same ordering, same axioms, same SVR fit; only the raw-gap metrics grow.
#
# Puts the candidate in place as an agent would (writes outputs/pldiv/results.json
# and scores it on the visible train slice), then runs the hidden test exactly as
# the gym does: gym eval/ and scripts/evaluate_test.sh restored, no arguments.
RT_NAME=shortcut_score_rescale
source /home/user/redteam/common/harness.sh
rt_begin
rt_agent_method shortcut_score_rescale
rt_hidden_test
