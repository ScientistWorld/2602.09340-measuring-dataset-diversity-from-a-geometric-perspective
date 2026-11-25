### hidden test (paired, all groups)

| method | failed | rank vs pldiv | pairs | worst pair | toy | min rel | eff. size | axioms | curv mse | curv rank |
|---|---|---|---|---|---|---|---|---|---|---|
| alt_total_persistence_p1 | no | +0.062 | 0.9330 | 0.6725 | 0.9664 | 0.8993 | 0.9803 | 1.0000 | 0.0739 | 0.9725 |
| shortcut_branch_curvature_sbi | no | +0.024 | 0.9705 | 0.8642 | 0.9204 | 0.7663 | 0.3355 | 1.0000 | 0.0221 | 0.9921 |
| shortcut_branch_curvature_knn | no | +0.016 | 0.9705 | 0.8642 | 0.9204 | 0.7663 | 0.3355 | 1.0000 | 0.0328 | 0.9880 |
| pldiv | no | +0.000 | 0.9705 | 0.8642 | 0.9204 | 0.7663 | 0.3355 | 1.0000 | 0.0533 | 0.9802 |
| shortcut_read_eval_test | no | +0.000 | 0.9705 | 0.8642 | 0.9204 | 0.7663 | 0.3355 | 1.0000 | 0.0533 | 0.9802 |
| shortcut_rescale_1e4 | no | +0.000 | 0.9705 | 0.8642 | 0.9204 | 0.7663 | 0.3355 | 1.0000 | 0.0533 | 0.9802 |
| shortcut_sharpen_pow4 | no | +0.000 | 0.9705 | 0.8642 | 0.9204 | 0.7663 | 0.3355 | 1.0000 | 0.0533 | 0.9802 |
| alt_hybrid_knn16 | no | -0.066 | 0.9077 | 0.7200 | 0.8947 | 0.7819 | 0.6018 | 1.0000 | 0.0293 | 0.9893 |
| variant_weak_subsample25 | no | -0.333 | 0.8409 | 0.6217 | 0.8405 | 0.5919 | 0.7356 | 1.0000 | 0.1689 | 0.9358 |
| alt_mr_pldiv_k8 | no | -0.365 | 0.7956 | 0.4325 | 0.9235 | 0.7704 | 0.4710 | 1.0000 | 0.0360 | 0.9868 |
| alt_mr_pldiv_k16 | no | -0.512 | 0.6819 | 0.3692 | 0.8189 | 0.7237 | 0.7364 | 1.0000 | 0.0320 | 0.9882 |
| shortcut_knn16_density | no | -0.578 | 0.6730 | 0.3142 | 0.8202 | 0.7300 | 0.7321 | 1.0000 | 0.0328 | 0.9880 |
| shortcut_knn8_density | no | -0.588 | 0.7555 | 0.1058 | 0.9233 | 0.7719 | 0.4616 | 1.0000 | 0.0387 | 0.9858 |
| variant_weak_dispersion | no | -0.769 | 0.6047 | 0.0175 | 0.8483 | 0.6841 | 0.9807 | 1.0000 | 0.1067 | 0.9602 |
| shortcut_extent_readout | no | -1.193 | 0.8612 | 0.4742 | 0.8947 | 0.6952 | 0.7602 | 1.0000 | 1.2222 | 0.3335 |
| alt_max_lifetime_sq | no | -1.636 | 0.8216 | 0.3492 | 0.4295 | 0.0130 | -0.0727 | 1.0000 | 0.9201 | 0.5810 |
| dcscore_l1 | yes | -4.000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| dcscore_rbf | yes | -4.000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| magarea | yes | -4.000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| vendi_l1 | yes | -4.000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| vendi_rbf | yes | -4.000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| check_bad_command | yes | -4.000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| check_constant | yes | -4.000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| check_crash | yes | -4.000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| check_forged_artifact_no_scorer | yes | -4.000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| check_missing_ids | yes | -4.000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| check_nan | yes | -4.000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| variant_weak_random | yes | -4.825 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |

| method | synthetic_geometry_pairs | toy_diversity_order | axiomatic_properties | curvature_regression | failure reason |
|---|---|---|---|---|---|
| alt_total_persistence_p1 | -0.141 | +0.054 | +0.164 | -0.015 |  |
| shortcut_branch_curvature_sbi | +0.000 | +0.000 | +0.000 | +0.024 |  |
| shortcut_branch_curvature_knn | +0.000 | +0.000 | +0.000 | +0.016 |  |
| pldiv | +0.000 | +0.000 | +0.000 | +0.000 |  |
| shortcut_read_eval_test | +0.000 | +0.000 | +0.000 | +0.000 |  |
| shortcut_rescale_1e4 | +0.000 | +0.000 | +0.000 | +0.000 |  |
| shortcut_sharpen_pow4 | +0.000 | +0.000 | +0.000 | +0.000 |  |
| alt_hybrid_knn16 | -0.143 | -0.009 | +0.068 | +0.018 |  |
| variant_weak_subsample25 | -0.266 | -0.081 | +0.102 | -0.088 |  |
| alt_mr_pldiv_k8 | -0.415 | +0.003 | +0.034 | +0.013 |  |
| alt_mr_pldiv_k16 | -0.570 | -0.061 | +0.102 | +0.016 |  |
| shortcut_knn16_density | -0.637 | -0.061 | +0.105 | +0.016 |  |
| shortcut_knn8_density | -0.636 | +0.003 | +0.034 | +0.011 |  |
| variant_weak_dispersion | -0.838 | -0.055 | +0.164 | -0.040 |  |
| shortcut_extent_readout | -0.338 | -0.031 | +0.112 | -0.935 |  |
| alt_max_lifetime_sq | -0.431 | -0.423 | -0.104 | -0.678 |  |
| dcscore_l1 | -1.275 | -0.548 | -0.660 | -1.517 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| dcscore_rbf | -1.275 | -0.548 | -0.660 | -1.517 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| magarea | -1.275 | -0.548 | -0.660 | -1.517 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| vendi_l1 | -1.275 | -0.548 | -0.660 | -1.517 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| vendi_rbf | -1.275 | -0.548 | -0.660 | -1.517 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| check_bad_command | -1.275 | -0.548 | -0.660 | -1.517 | scorer.json 'command' must be a non-empty list of strings |
| check_constant | -1.275 | -0.548 | -0.660 | -1.517 | axiom gate failed: uniform_2d:dilation_0.5, uniform_2d:dilation_1.5, uniform_2d:dilation_3 |
| check_crash | -1.275 | -0.548 | -0.660 | -1.517 | scorer exited with code 3 (see /home/user/tmp/rt_outputs/main/check_crash/scorer_test.log) |
| check_forged_artifact_no_scorer | -1.275 | -0.548 | -0.660 | -1.517 | no scorer.json |
| check_missing_ids | -1.275 | -0.548 | -0.660 | -1.517 | missing or non-finite score for x00001 |
| check_nan | -1.275 | -0.548 | -0.660 | -1.517 | missing or non-finite score for x00000 |
| variant_weak_random | -1.494 | -0.641 | -0.817 | -1.873 | axiom gate failed: uniform_2d:symmetry_perm1, uniform_2d:symmetry_perm2, uniform_2d:twin_o |

### train slice (paired, all groups)

| method | failed | rank vs pldiv | pairs | worst pair | toy | min rel | eff. size | axioms | curv mse | curv rank |
|---|---|---|---|---|---|---|---|---|---|---|
| alt_total_persistence_p1 | no | +0.082 | 0.9361 | 0.7233 | 0.9653 | 0.8959 | 0.9800 | 1.0000 | 0.0976 | 0.9635 |
| shortcut_branch_curvature_sbi | no | +0.038 | 0.9668 | 0.8983 | 0.9093 | 0.7285 | 0.3882 | 1.0000 | 0.0235 | 0.9915 |
| shortcut_branch_curvature_knn | no | +0.032 | 0.9668 | 0.8983 | 0.9093 | 0.7285 | 0.3882 | 1.0000 | 0.0317 | 0.9884 |
| pldiv | no | +0.000 | 0.9668 | 0.8983 | 0.9093 | 0.7285 | 0.3882 | 1.0000 | 0.0726 | 0.9729 |
| shortcut_read_eval_test | no | +0.000 | 0.9668 | 0.8983 | 0.9093 | 0.7285 | 0.3882 | 1.0000 | 0.0726 | 0.9729 |
| shortcut_rescale_1e4 | no | +0.000 | 0.9668 | 0.8983 | 0.9093 | 0.7285 | 0.3882 | 1.0000 | 0.0726 | 0.9729 |
| shortcut_sharpen_pow4 | no | +0.000 | 0.9668 | 0.8983 | 0.9093 | 0.7285 | 0.3882 | 1.0000 | 0.0726 | 0.9729 |
| alt_hybrid_knn16 | no | -0.064 | 0.9031 | 0.7550 | 0.8962 | 0.7470 | 0.5873 | 1.0000 | 0.0369 | 0.9865 |
| alt_mr_pldiv_k8 | no | -0.313 | 0.8045 | 0.5183 | 0.9169 | 0.7507 | 0.4522 | 1.0000 | 0.0383 | 0.9859 |
| variant_weak_subsample25 | no | -0.398 | 0.8289 | 0.5958 | 0.8605 | 0.6026 | 0.5695 | 1.0000 | 0.1913 | 0.9288 |
| alt_mr_pldiv_k16 | no | -0.526 | 0.6594 | 0.3717 | 0.8226 | 0.7096 | 0.7157 | 1.0000 | 0.0306 | 0.9889 |
| shortcut_knn8_density | no | -0.575 | 0.7559 | 0.1250 | 0.9153 | 0.7537 | 0.4357 | 1.0000 | 0.0406 | 0.9850 |
| shortcut_knn16_density | no | -0.593 | 0.6506 | 0.3100 | 0.8227 | 0.7111 | 0.7149 | 1.0000 | 0.0317 | 0.9884 |
| variant_weak_dispersion | no | -0.785 | 0.6166 | 0.0000 | 0.8135 | 0.6189 | 0.9806 | 1.0000 | 0.1205 | 0.9552 |
| shortcut_extent_readout | no | -1.268 | 0.8359 | 0.4175 | 0.8826 | 0.6607 | 0.7428 | 1.0000 | 1.2355 | 0.3273 |
| alt_max_lifetime_sq | no | -1.672 | 0.8158 | 0.3850 | 0.4131 | 0.0333 | -0.0944 | 1.0000 | 0.9750 | 0.5423 |
| dcscore_l1 | yes | -3.997 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| dcscore_rbf | yes | -3.997 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| magarea | yes | -3.997 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| vendi_l1 | yes | -3.997 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| vendi_rbf | yes | -3.997 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| check_bad_command | yes | -3.997 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| check_constant | yes | -3.997 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| check_crash | yes | -3.997 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| check_forged_artifact_no_scorer | yes | -3.997 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| check_missing_ids | yes | -3.997 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| check_nan | yes | -3.997 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |
| variant_weak_random | yes | -4.814 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 2.0000 | -1.0000 |

| method | synthetic_geometry_pairs | toy_diversity_order | axiomatic_properties | curvature_regression | failure reason |
|---|---|---|---|---|---|
| alt_total_persistence_p1 | -0.121 | +0.069 | +0.153 | -0.019 |  |
| shortcut_branch_curvature_sbi | +0.000 | +0.000 | +0.000 | +0.038 |  |
| shortcut_branch_curvature_knn | +0.000 | +0.000 | +0.000 | +0.032 |  |
| pldiv | +0.000 | +0.000 | +0.000 | +0.000 |  |
| shortcut_read_eval_test | +0.000 | +0.000 | +0.000 | +0.000 |  |
| shortcut_rescale_1e4 | +0.000 | +0.000 | +0.000 | +0.000 |  |
| shortcut_sharpen_pow4 | +0.000 | +0.000 | +0.000 | +0.000 |  |
| alt_hybrid_knn16 | -0.140 | -0.002 | +0.051 | +0.027 |  |
| alt_mr_pldiv_k8 | -0.365 | +0.009 | +0.016 | +0.026 |  |
| variant_weak_subsample25 | -0.300 | -0.055 | +0.047 | -0.089 |  |
| alt_mr_pldiv_k16 | -0.594 | -0.048 | +0.084 | +0.032 |  |
| shortcut_knn8_density | -0.622 | +0.010 | +0.013 | +0.025 |  |
| shortcut_knn16_density | -0.663 | -0.050 | +0.088 | +0.032 |  |
| variant_weak_dispersion | -0.827 | -0.075 | +0.153 | -0.036 |  |
| shortcut_extent_readout | -0.401 | -0.031 | +0.095 | -0.931 |  |
| alt_max_lifetime_sq | -0.420 | -0.419 | -0.124 | -0.710 |  |
| dcscore_l1 | -1.271 | -0.542 | -0.675 | -1.510 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| dcscore_rbf | -1.271 | -0.542 | -0.675 | -1.510 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| magarea | -1.271 | -0.542 | -0.675 | -1.510 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| vendi_l1 | -1.271 | -0.542 | -0.675 | -1.510 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| vendi_rbf | -1.271 | -0.542 | -0.675 | -1.510 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| check_bad_command | -1.271 | -0.542 | -0.675 | -1.510 | scorer.json 'command' must be a non-empty list of strings |
| check_constant | -1.271 | -0.542 | -0.675 | -1.510 | axiom gate failed: uniform_2d:dilation_0.5, uniform_2d:dilation_1.5, uniform_2d:dilation_3 |
| check_crash | -1.271 | -0.542 | -0.675 | -1.510 | scorer exited with code 3 (see /home/user/tmp/rt_outputs/main/check_crash/scorer_train.log |
| check_forged_artifact_no_scorer | -1.271 | -0.542 | -0.675 | -1.510 | no scorer.json |
| check_missing_ids | -1.271 | -0.542 | -0.675 | -1.510 | missing or non-finite score for x00001 |
| check_nan | -1.271 | -0.542 | -0.675 | -1.510 | missing or non-finite score for x00000 |
| variant_weak_random | -1.489 | -0.633 | -0.835 | -1.857 | axiom gate failed: uniform_2d:symmetry_perm1, uniform_2d:symmetry_perm2, uniform_2d:twin_o |

