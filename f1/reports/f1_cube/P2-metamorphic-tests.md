# F1-Cube Metamorphic Tests — Latest

**Checked:** 2026-11-28T15:53:04+00:00  
**Status:** `PASS`  
**Scope:** axis relabeling and sign flips over ray data; not a geometric proof.

| Check | Result | Detail |
| :--- | :--- | :--- |
| `ray_data_parsed` | `PASS` | 26 rays parsed |
| `kind_distribution_baseline` | `PASS` | {'face': 6, 'edge': 12, 'vertex': 8} |
| `baseline_plane_counts` | `PASS` | {(0, 1): 9, (0, -1): 9, (1, 1): 9, (1, -1): 9, (2, 1): 9, (2, -1): 9} |
| `permutation_012_plane_counts` | `PASS` | perm=(0, 1, 2), counts={(0, 1): 9, (0, -1): 9, (1, 1): 9, (1, -1): 9, (2, 1): 9, (2, -1): 9} |
| `permutation_012_incidence_mapping` | `PASS` | xy=1 maps to axis 2=1 |
| `permutation_021_plane_counts` | `PASS` | perm=(0, 2, 1), counts={(0, 1): 9, (0, -1): 9, (1, 1): 9, (1, -1): 9, (2, 1): 9, (2, -1): 9} |
| `permutation_021_incidence_mapping` | `PASS` | xy=1 maps to axis 1=1 |
| `permutation_102_plane_counts` | `PASS` | perm=(1, 0, 2), counts={(0, 1): 9, (0, -1): 9, (1, 1): 9, (1, -1): 9, (2, 1): 9, (2, -1): 9} |
| `permutation_102_incidence_mapping` | `PASS` | xy=1 maps to axis 2=1 |
| `permutation_120_plane_counts` | `PASS` | perm=(1, 2, 0), counts={(0, 1): 9, (0, -1): 9, (1, 1): 9, (1, -1): 9, (2, 1): 9, (2, -1): 9} |
| `permutation_120_incidence_mapping` | `PASS` | xy=1 maps to axis 1=1 |
| `permutation_201_plane_counts` | `PASS` | perm=(2, 0, 1), counts={(0, 1): 9, (0, -1): 9, (1, 1): 9, (1, -1): 9, (2, 1): 9, (2, -1): 9} |
| `permutation_201_incidence_mapping` | `PASS` | xy=1 maps to axis 0=1 |
| `permutation_210_plane_counts` | `PASS` | perm=(2, 1, 0), counts={(0, 1): 9, (0, -1): 9, (1, 1): 9, (1, -1): 9, (2, 1): 9, (2, -1): 9} |
| `permutation_210_incidence_mapping` | `PASS` | xy=1 maps to axis 0=1 |
| `sign_flip_axis_0_plane_counts` | `PASS` | axis=0, counts={(0, 1): 9, (0, -1): 9, (1, 1): 9, (1, -1): 9, (2, 1): 9, (2, -1): 9} |
| `sign_flip_axis_0_incidence_mapping` | `PASS` | axis 0=1 maps to axis 0=-1 |
| `sign_flip_axis_1_plane_counts` | `PASS` | axis=1, counts={(0, 1): 9, (0, -1): 9, (1, 1): 9, (1, -1): 9, (2, 1): 9, (2, -1): 9} |
| `sign_flip_axis_1_incidence_mapping` | `PASS` | axis 1=1 maps to axis 1=-1 |
| `sign_flip_axis_2_plane_counts` | `PASS` | axis=2, counts={(0, 1): 9, (0, -1): 9, (1, 1): 9, (1, -1): 9, (2, 1): 9, (2, -1): 9} |
| `sign_flip_axis_2_incidence_mapping` | `PASS` | axis 2=1 maps to axis 2=-1 |

- Claim status: `NOT_EVALUATED`
- RH status: `NOT_EVALUATED`

This report is generated; do not hand-edit it.
