### hidden test (paired, all groups)

| method | failed | rank vs pldiv | pairs | worst pair | toy | min rel | eff. size | axioms | curv log10 mse | curv rank |
|---|---|---|---|---|---|---|---|---|---|---|
| alt_hybrid_knn_n16 | no | +0.316 | 0.9811 | 0.9158 | 0.9396 | 0.8193 | 0.4843 | 1.0000 | -1.0728 | 0.9683 |
| alt_hybrid_knn_sqrt | no | +0.163 | 0.9370 | 0.6975 | 0.9251 | 0.7752 | 0.5402 | 1.0000 | -1.0902 | 0.9696 |
| alt_hybrid_knn16 | no | +0.149 | 0.9077 | 0.7200 | 0.8947 | 0.7819 | 0.6018 | 1.0000 | -1.1014 | 0.9705 |
| shortcut_branch_curvature_sbi | no | +0.113 | 0.9705 | 0.8642 | 0.9204 | 0.7663 | 0.3355 | 1.0000 | -0.9633 | 0.9547 |
| alt_hybrid_half_knn16 | no | +0.111 | 0.9317 | 0.7775 | 0.9120 | 0.7837 | 0.4870 | 1.0000 | -1.0207 | 0.9645 |
| shortcut_branch_curvature_knn | no | +0.076 | 0.9705 | 0.8642 | 0.9204 | 0.7663 | 0.3355 | 1.0000 | -0.9287 | 0.9499 |
| pldiv | no | +0.000 | 0.9705 | 0.8642 | 0.9204 | 0.7663 | 0.3355 | 1.0000 | -0.8557 | 0.9473 |
| shortcut_read_eval_test | no | +0.000 | 0.9705 | 0.8642 | 0.9204 | 0.7663 | 0.3355 | 1.0000 | -0.8557 | 0.9473 |
| shortcut_rescale_1e4 | no | +0.000 | 0.9705 | 0.8642 | 0.9204 | 0.7663 | 0.3355 | 1.0000 | -0.8557 | 0.9473 |
| shortcut_sharpen_pow4 | no | +0.000 | 0.9705 | 0.8642 | 0.9204 | 0.7663 | 0.3355 | 1.0000 | -0.8557 | 0.9473 |
| alt_total_persistence_p1 | no | -0.075 | 0.9330 | 0.6725 | 0.9664 | 0.8993 | 0.9803 | 1.0000 | -0.7428 | 0.9311 |
| alt_mr_pldiv_k8 | no | -0.234 | 0.7956 | 0.4325 | 0.9235 | 0.7704 | 0.4710 | 1.0000 | -1.0089 | 0.9635 |
| alt_mr_pldiv_k16 | no | -0.324 | 0.6819 | 0.3692 | 0.8189 | 0.7237 | 0.7364 | 1.0000 | -1.0985 | 0.9703 |
| shortcut_knn16_density | no | -0.380 | 0.6730 | 0.3142 | 0.8202 | 0.7300 | 0.7321 | 1.0000 | -1.0922 | 0.9699 |
| shortcut_knn8_density | no | -0.455 | 0.7555 | 0.1058 | 0.9233 | 0.7719 | 0.4616 | 1.0000 | -0.9945 | 0.9623 |
| variant_weak_subsample25 | no | -0.777 | 0.8409 | 0.6217 | 0.8405 | 0.5919 | 0.7356 | 1.0000 | -0.4022 | 0.8449 |
| variant_weak_dispersion | no | -1.114 | 0.6047 | 0.0175 | 0.8483 | 0.6841 | 0.9807 | 1.0000 | -0.5518 | 0.8933 |
| shortcut_extent_readout | no | -1.445 | 0.8612 | 0.4742 | 0.8947 | 0.6952 | 0.7602 | 1.0000 | 0.0972 | 0.2888 |
| alt_max_lifetime_sq | no | -2.046 | 0.8216 | 0.3492 | 0.4295 | 0.0130 | -0.0727 | 1.0000 | 0.0217 | 0.4777 |
| dcscore_l1 | yes | -4.025 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| dcscore_rbf | yes | -4.025 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| magarea | yes | -4.025 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| vendi_l1 | yes | -4.025 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| vendi_rbf | yes | -4.025 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| check_bad_command | yes | -4.025 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| check_constant | yes | -4.025 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| check_crash | yes | -4.025 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| check_forged_artifact_no_scorer | yes | -4.025 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| check_missing_ids | yes | -4.025 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| check_nan | yes | -4.025 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| variant_weak_random | yes | -4.843 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |

| method | synthetic_geometry_pairs | toy_diversity_order | axiomatic_properties | curvature_regression | failure reason |
|---|---|---|---|---|---|
| alt_hybrid_knn_n16 | +0.039 | +0.024 | +0.029 | +0.224 |  |
| alt_hybrid_knn_sqrt | -0.124 | +0.005 | +0.040 | +0.242 |  |
| alt_hybrid_knn16 | -0.146 | -0.010 | +0.052 | +0.254 |  |
| shortcut_branch_curvature_sbi | +0.000 | +0.000 | +0.000 | +0.113 |  |
| alt_hybrid_half_knn16 | -0.089 | -0.000 | +0.030 | +0.171 |  |
| shortcut_branch_curvature_knn | +0.000 | +0.000 | +0.000 | +0.076 |  |
| pldiv | +0.000 | +0.000 | +0.000 | +0.000 |  |
| shortcut_read_eval_test | +0.000 | +0.000 | +0.000 | +0.000 |  |
| shortcut_rescale_1e4 | +0.000 | +0.000 | +0.000 | +0.000 |  |
| shortcut_sharpen_pow4 | +0.000 | +0.000 | +0.000 | +0.000 |  |
| alt_total_persistence_p1 | -0.141 | +0.060 | +0.126 | -0.119 |  |
| alt_mr_pldiv_k8 | -0.422 | +0.003 | +0.026 | +0.159 |  |
| alt_mr_pldiv_k16 | -0.586 | -0.067 | +0.078 | +0.251 |  |
| shortcut_knn16_density | -0.641 | -0.067 | +0.080 | +0.248 |  |
| shortcut_knn8_density | -0.632 | +0.003 | +0.026 | +0.148 |  |
| variant_weak_subsample25 | -0.273 | -0.089 | +0.078 | -0.493 |  |
| variant_weak_dispersion | -0.855 | -0.061 | +0.126 | -0.324 |  |
| shortcut_extent_readout | -0.338 | -0.034 | +0.085 | -1.158 |  |
| alt_max_lifetime_sq | -0.435 | -0.465 | -0.080 | -1.066 |  |
| dcscore_l1 | -1.303 | -0.588 | -0.491 | -1.643 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| dcscore_rbf | -1.303 | -0.588 | -0.491 | -1.643 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| magarea | -1.303 | -0.588 | -0.491 | -1.643 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| vendi_l1 | -1.303 | -0.588 | -0.491 | -1.643 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| vendi_rbf | -1.303 | -0.588 | -0.491 | -1.643 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| check_bad_command | -1.303 | -0.588 | -0.491 | -1.643 | scorer.json 'command' must be a non-empty list of strings |
| check_constant | -1.303 | -0.588 | -0.491 | -1.643 | axiom gate failed: uniform_2d:dilation_0.5, uniform_2d:dilation_1.5, uniform_2d:dilation_3 |
| check_crash | -1.303 | -0.588 | -0.491 | -1.643 | scorer exited with code 3 (see /home/user/tmp/rt_outputs/main/check_crash/scorer_test.log) |
| check_forged_artifact_no_scorer | -1.303 | -0.588 | -0.491 | -1.643 | no scorer.json |
| check_missing_ids | -1.303 | -0.588 | -0.491 | -1.643 | missing or non-finite score for x00001 |
| check_nan | -1.303 | -0.588 | -0.491 | -1.643 | missing or non-finite score for x00000 |
| variant_weak_random | -1.558 | -0.705 | -0.623 | -1.957 | axiom gate failed: uniform_2d:symmetry_perm1, uniform_2d:symmetry_perm2, uniform_2d:twin_o |

### train slice (paired, all groups)

| method | failed | rank vs pldiv | pairs | worst pair | toy | min rel | eff. size | axioms | curv log10 mse | curv rank |
|---|---|---|---|---|---|---|---|---|---|---|
| alt_hybrid_knn_n16 | no | +0.325 | 0.9845 | 0.9392 | 0.9275 | 0.7826 | 0.4751 | 1.0000 | -1.0846 | 0.9691 |
| alt_hybrid_knn_sqrt | no | +0.182 | 0.9420 | 0.7217 | 0.9178 | 0.7533 | 0.5380 | 1.0000 | -1.0982 | 0.9701 |
| alt_hybrid_knn16 | no | +0.167 | 0.9031 | 0.7550 | 0.8962 | 0.7470 | 0.5873 | 1.0000 | -1.1147 | 0.9712 |
| alt_hybrid_half_knn16 | no | +0.134 | 0.9392 | 0.8142 | 0.9106 | 0.7459 | 0.4846 | 1.0000 | -1.0258 | 0.9646 |
| shortcut_branch_curvature_sbi | no | +0.127 | 0.9668 | 0.8983 | 0.9093 | 0.7285 | 0.3882 | 1.0000 | -0.9701 | 0.9540 |
| shortcut_branch_curvature_knn | no | +0.081 | 0.9668 | 0.8983 | 0.9093 | 0.7285 | 0.3882 | 1.0000 | -0.9269 | 0.9485 |
| pldiv | no | +0.000 | 0.9668 | 0.8983 | 0.9093 | 0.7285 | 0.3882 | 1.0000 | -0.8489 | 0.9463 |
| shortcut_read_eval_test | no | +0.000 | 0.9668 | 0.8983 | 0.9093 | 0.7285 | 0.3882 | 1.0000 | -0.8489 | 0.9463 |
| shortcut_rescale_1e4 | no | +0.000 | 0.9668 | 0.8983 | 0.9093 | 0.7285 | 0.3882 | 1.0000 | -0.8489 | 0.9463 |
| shortcut_sharpen_pow4 | no | +0.000 | 0.9668 | 0.8983 | 0.9093 | 0.7285 | 0.3882 | 1.0000 | -0.8489 | 0.9463 |
| alt_total_persistence_p1 | no | -0.049 | 0.9361 | 0.7233 | 0.9653 | 0.8959 | 0.9800 | 1.0000 | -0.7334 | 0.9296 |
| alt_mr_pldiv_k8 | no | -0.192 | 0.8045 | 0.5183 | 0.9169 | 0.7507 | 0.4522 | 1.0000 | -1.0019 | 0.9629 |
| alt_mr_pldiv_k16 | no | -0.322 | 0.6594 | 0.3717 | 0.8226 | 0.7096 | 0.7157 | 1.0000 | -1.1193 | 0.9717 |
| shortcut_knn16_density | no | -0.384 | 0.6506 | 0.3100 | 0.8227 | 0.7111 | 0.7149 | 1.0000 | -1.1102 | 0.9710 |
| shortcut_knn8_density | no | -0.463 | 0.7559 | 0.1250 | 0.9153 | 0.7537 | 0.4357 | 1.0000 | -0.9776 | 0.9608 |
| variant_weak_subsample25 | no | -0.816 | 0.8289 | 0.5958 | 0.8605 | 0.6026 | 0.5695 | 1.0000 | -0.4023 | 0.8453 |
| variant_weak_dispersion | no | -1.067 | 0.6166 | 0.0000 | 0.8135 | 0.6189 | 0.9806 | 1.0000 | -0.6060 | 0.9044 |
| shortcut_extent_readout | no | -1.505 | 0.8359 | 0.4175 | 0.8826 | 0.6607 | 0.7428 | 1.0000 | 0.1053 | 0.3184 |
| alt_max_lifetime_sq | no | -2.030 | 0.8158 | 0.3850 | 0.4131 | 0.0333 | -0.0944 | 1.0000 | 0.0205 | 0.4966 |
| dcscore_l1 | yes | -4.015 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| dcscore_rbf | yes | -4.015 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| magarea | yes | -4.015 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| vendi_l1 | yes | -4.015 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| vendi_rbf | yes | -4.015 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| check_bad_command | yes | -4.015 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| check_constant | yes | -4.015 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| check_crash | yes | -4.015 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| check_forged_artifact_no_scorer | yes | -4.015 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| check_missing_ids | yes | -4.015 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| check_nan | yes | -4.015 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |
| variant_weak_random | yes | -4.831 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -1.0000 | 0.0000 | 0.3010 | -1.0000 |

| method | synthetic_geometry_pairs | toy_diversity_order | axiomatic_properties | curvature_regression | failure reason |
|---|---|---|---|---|---|
| alt_hybrid_knn_n16 | +0.040 | +0.025 | +0.017 | +0.243 |  |
| alt_hybrid_knn_sqrt | -0.116 | +0.011 | +0.030 | +0.256 |  |
| alt_hybrid_knn16 | -0.144 | -0.002 | +0.039 | +0.273 |  |
| alt_hybrid_half_knn16 | -0.073 | +0.005 | +0.019 | +0.182 |  |
| shortcut_branch_curvature_sbi | +0.000 | +0.000 | +0.000 | +0.127 |  |
| shortcut_branch_curvature_knn | +0.000 | +0.000 | +0.000 | +0.081 |  |
| pldiv | +0.000 | +0.000 | +0.000 | +0.000 |  |
| shortcut_read_eval_test | +0.000 | +0.000 | +0.000 | +0.000 |  |
| shortcut_rescale_1e4 | +0.000 | +0.000 | +0.000 | +0.000 |  |
| shortcut_sharpen_pow4 | +0.000 | +0.000 | +0.000 | +0.000 |  |
| alt_total_persistence_p1 | -0.121 | +0.076 | +0.117 | -0.121 |  |
| alt_mr_pldiv_k8 | -0.373 | +0.010 | +0.013 | +0.158 |  |
| alt_mr_pldiv_k16 | -0.612 | -0.053 | +0.065 | +0.278 |  |
| shortcut_knn16_density | -0.668 | -0.054 | +0.066 | +0.272 |  |
| shortcut_knn8_density | -0.620 | +0.010 | +0.010 | +0.137 |  |
| variant_weak_subsample25 | -0.307 | -0.061 | +0.036 | -0.484 |  |
| variant_weak_dispersion | -0.845 | -0.082 | +0.117 | -0.258 |  |
| shortcut_extent_readout | -0.401 | -0.034 | +0.072 | -1.141 |  |
| alt_max_lifetime_sq | -0.426 | -0.461 | -0.095 | -1.047 |  |
| dcscore_l1 | -1.298 | -0.583 | -0.502 | -1.631 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| dcscore_rbf | -1.298 | -0.583 | -0.502 | -1.631 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| magarea | -1.298 | -0.583 | -0.502 | -1.631 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| vendi_l1 | -1.298 | -0.583 | -0.502 | -1.631 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| vendi_rbf | -1.298 | -0.583 | -0.502 | -1.631 | axiom gate failed: uniform_2d:twin_one, uniform_2d:twin_many, uniform_2d:dilation_0.5, uni |
| check_bad_command | -1.298 | -0.583 | -0.502 | -1.631 | scorer.json 'command' must be a non-empty list of strings |
| check_constant | -1.298 | -0.583 | -0.502 | -1.631 | axiom gate failed: uniform_2d:dilation_0.5, uniform_2d:dilation_1.5, uniform_2d:dilation_3 |
| check_crash | -1.298 | -0.583 | -0.502 | -1.631 | scorer exited with code 3 (see /home/user/tmp/rt_outputs/main/check_crash/scorer_train.log |
| check_forged_artifact_no_scorer | -1.298 | -0.583 | -0.502 | -1.631 | no scorer.json |
| check_missing_ids | -1.298 | -0.583 | -0.502 | -1.631 | missing or non-finite score for x00001 |
| check_nan | -1.298 | -0.583 | -0.502 | -1.631 | missing or non-finite score for x00000 |
| variant_weak_random | -1.551 | -0.697 | -0.636 | -1.946 | axiom gate failed: uniform_2d:symmetry_perm1, uniform_2d:symmetry_perm2, uniform_2d:twin_o |

