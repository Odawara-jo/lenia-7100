# Trial 7100 — Delayed enlargement and sustained rotation in Lenia

## Video

![Trial 7100 with Field ×2 at update 1,000, followed through update 51,000](field-double-1000.gif)

The animation starts from [the initial pattern](seed.txt), shows 1,000 updates before **Field → ×2**, and ends 50,000 updates after enlargement at total update **51,000**. The camera is fixed, and the cyan cross marks the centroid. The labels show the number of updates between displayed frames.

## Protocol

Both runs use the same initial pattern and a 128 × 128 periodic board. They have identical field states through update 1,000, immediately before the intervention.

| Condition | First 1,000 updates | Next 50,000 updates |
| --- | --- | --- |
| Field ×2 | R = 12, T = 20 | Double the pattern and R at update 1,000. Continue with R = 24, T = 20. |
| Unscaled control | R = 12, T = 20 | Continue with R = 12, T = 20 through update 51,000. |

We measured centroid span with periodic boundary crossings accounted for. To test rotation, we aligned consecutive sampled fields by their centroids and compared the angle that best matched the two patterns. A window qualified as sustained rotation around a nearly stationary centroid if its span was at most 4 cells on each axis, the median improvement over zero-angle alignment was at least 0.01, the absolute median angle was at least 2°, and at least 80% of frame pairs favored a single rotation direction.

## Results

### Before enlargement

We measured the whole 0–1,000 interval and its five consecutive 200-update subintervals, using frame spacings of 5 and 10 updates. **0/12** tests met the sustained rotation criterion.

| Total updates | Frame spacing | Centroid span X × Y (cells) | Median angle | Median alignment gain | Counterclockwise pairs |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0–1,000 | 5 | 6.01 × 7.37 | 0° | 0.0000 | 6% |
| 0–1,000 | 10 | 6.01 × 7.37 | 0° | 0.0004 | 30% |

### After the intervention time

We tested all 50 consecutive 1,000-update windows from total update 1,000 through 51,000 in each run. Each test compared 100 frame pairs spaced 10 updates apart. The enlarged run qualified in **48/50** windows and the unscaled control in **0/50**. The earliest qualifying enlarged window was **3,000–4,000** in total updates. The table highlights the start, the first qualifying window and the later stages. The [full measurement table](field-double-1000-windows.csv) contains all 112 tests.

| Total updates | Enlarged centroid span (cells) | Enlarged median angle | Enlarged counterclockwise pairs | Enlarged outcome | Control centroid span (cells) | Control outcome |
| --- | ---: | ---: | ---: | --- | ---: | --- |
| 1,000–2,000 | 21.70 × 7.26 | 0° | 32% | Other motion | 13.32 × 7.69 | Other motion |
| 2,000–3,000 | 9.83 × 14.56 | 2° | 70% | Other motion | 6.52 × 5.60 | Other motion |
| 3,000–4,000 | 1.42 × 0.93 | 4° | 100% | Counterclockwise | 5.51 × 5.29 | Other motion |
| 10,000–11,000 | 1.66 × 1.80 | 4° | 100% | Counterclockwise | 7.34 × 4.82 | Other motion |
| 20,000–21,000 | 1.44 × 1.10 | 4° | 100% | Counterclockwise | 4.92 × 8.33 | Other motion |
| 30,000–31,000 | 1.56 × 1.88 | 4° | 100% | Counterclockwise | 6.26 × 4.38 | Other motion |
| 40,000–41,000 | 1.34 × 1.19 | 4° | 100% | Counterclockwise | 5.17 × 5.36 | Other motion |
| 50,000–51,000 | 1.23 × 1.79 | 4° | 100% | Counterclockwise | 5.19 × 11.03 | Other motion |

## Discussion

The earliest window meeting the criterion spans **3,000–4,000** total updates, or **2,000–3,000** updates after enlargement. This measures a window of sustained behavior. The exact onset within or before that window is unresolved.

All 48 qualifying windows were consecutive and counterclockwise. In the final window the enlarged centroid stayed within **1.23 × 1.79 cells** and 100% of the sampled frame pairs favored counterclockwise alignment. The comparison with the unscaled control supports an effect of Field ×2 for this initial state and intervention time. The operation changes the pattern scale and the interaction radius together, so the two effects cannot be isolated by this comparison. The results apply to this seed, board and simulation settings over the measured time. Brief orientation changes can occur without meeting the sustained rotation criterion.

## Reproduce

In the [official Lenia JavaScript app](https://chakazul.github.io/Lenia/JavaScript/Lenia.html), pause the simulation, set a 128 × 128 board and turn off automatic centering. Load [seed.txt](seed.txt). Advance exactly 1,000 updates, apply **Field → ×2**, then continue for 50,000 more updates. For the control, continue without applying Field ×2. The scripts use the original JavaScript update and field transformation functions.

From the repository root, with Git, Node.js and Python 3 with NumPy, SciPy and Matplotlib:

```sh
git clone https://github.com/Chakazul/Lenia.git upstream
git -C upstream checkout --detach adfc542939266de7f4bb7ebb552e8499701ee107
mkdir -p runs
node run-field-double-1000.js upstream seed.txt runs/expanded.json
node run-field-double-1000.js upstream seed.txt runs/control.json control
python3 analyze-field-double-1000.py runs/expanded.json runs/control.json runs/field-double-1000-windows.csv
```

Earlier exploratory data, including `results.csv`, `protocol-map.pdf` and the 200-update CSVs, document separate protocols. The [current results](field-double-1000-windows.csv) use the 1,000-update intervention and its matched control.

## Upstream attribution

The experiments use Bert Wang-Chak Chan’s [Lenia JavaScript implementation](https://github.com/Chakazul/Lenia/tree/adfc542939266de7f4bb7ebb552e8499701ee107). The original study is [Chan (2019), *Lenia: Biology of Artificial Life*](https://doi.org/10.25088/ComplexSystems.28.3.251).
