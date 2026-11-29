# Trial 7100 — Protocol-dependent rotation in Lenia

In this computational case study, different enlargement schedules lead the same Lenia seed to different kinds of late motion. At identical final parameters, some schedules select clockwise rotation and others select counterclockwise rotation around a nearly stationary centroid.

![Trial 7100 before, during, and after the Field ×2 operation](field-double.gif)

The animation follows one run from its initial state through the first 30 updates, the Field ×2 operation, and the later rotation. The camera stays fixed, and the cyan cross marks the centroid. The frame labels show the sampling interval.

## Video — enlargement at update 1,000

![Trial 7100 with Field ×2 at update 1,000, followed through update 51,000](field-double-1000.gif)

The same seed evolves for 1,000 updates on a 128 × 128 periodic board before Field ×2 is applied (R = 12 → 24, T = 20). The animation shows one frame every 10 updates before enlargement and labels the spacing of the sampled frames afterward. The run ends 50,000 updates after enlargement, at total update 51,000. In each of the seven sampled 1,000-update windows used in the long follow-up, all 100 frame pairs favored counterclockwise rotation. In the final window the centroid spans 1.23 × 1.79 cells.

## Comparison — enlargement at update 200

[Watch the separate run enlarged at update 200](field-double-200-long.gif).

On the 128 × 128 periodic board, the same seed runs for 200 updates before **Field → ×2** (R = 12 → 24, T = 20). The follow-up runs for **50,000 updates after enlargement**, ending at update **50,200**. The [original short clip](field-double-200.gif) shows the early motion. The long animation keeps the camera fixed and labels the number of updates between displayed frames.

The early motion was a long transient in this run. See the [long follow-up results](#long-follow-up-at-update-200) for the measured intervals. From 16,500 through 50,000 updates after enlargement, the centroid stayed within a region about 4.5 × 4.7 cells wide when sampled every 5 updates. The sampled later windows confirmed continued clockwise rotation. [Window-by-window measurements](field-double-200-windows.csv) use one frame every 10 updates. The rotation criterion requires at most 4 cells of centroid span per axis, a median alignment gain of at least 0.01, a median angular change of at least 2° in magnitude, and at least 80% of frame pairs favoring the same direction.

## Reproduce the rotation in the browser

1. Open the [official Lenia JavaScript app](https://chakazul.github.io/Lenia/JavaScript/Lenia.html) and pause it.
2. Copy the complete line from [seed.txt](seed.txt) and paste it into the app.
3. Advance exactly 30 updates with **Once** for the first animation, 200 updates for the long follow-up, or 1,000 updates for the second animation. Click **Field → ×2**, then resume.
4. Use a 128 × 128 board for the 200-update case and keep automatic centering off when judging centroid motion. The 30-update protocol was also compared on a 256 × 256 board.

The operation doubles the field pattern and changes the kernel radius from 12 to 24 cells. The time resolution is 20 updates per unit time.

## Results

The primary grid comprises 96 schedules, classified within their original measurement windows. The separate 50,000-update follow-up of the 200-update Field ×2 run does not change those counts. Of these, 9 yielded counterclockwise rotation, 4 yielded clockwise rotation, 35 went extinct during the measurement window and 48 survived with other motion. All 18 matched larger-domain tests agreed with their primary counterparts. A bilinear interpolation control changed the rotation direction for one matched schedule. Five finer-grid ramps did not meet the sustained rotation criteria.

![Late motion by enlargement onset and update interval](protocol-map.png)

These results describe one seed in a specific discrete implementation. The finer-grid runs test sensitivity to both grid spacing and interpolation at the intervention. See the measured centroid spans and orientation scores in [results.csv](results.csv).

### Long follow-up at update 200

The original short clip showed continued movement through about 2,000 updates after enlargement. The table summarizes the sampled 1,000-update windows from the 50,000-update follow-up on the 128 × 128 board. Each row compares 100 pairs of frames taken 10 updates apart. Add 200 to the endpoints to obtain the total update numbers.

| Updates after enlargement | Centroid span X × Y (cells) | Median angle per pair | Median alignment gain | Clockwise pairs | Outcome |
| --- | ---: | ---: | ---: | ---: | --- |
| 15,500–16,500 | 8.83 × 17.64 | 0° | 0.0042 | 38% | Other motion |
| 16,000–17,000 | 1.93 × 3.73 | -4° | 0.0239 | 81% | Near-stationary clockwise rotation |
| 16,500–17,500 | 1.11 × 1.72 | -4° | 0.0271 | 100% | Near-stationary clockwise rotation |
| 17,000–18,000 | 1.26 × 0.90 | -4° | 0.0268 | 100% | Near-stationary clockwise rotation |
| 32,000–33,000 | 0.87 × 1.02 | -4° | 0.0255 | 100% | Near-stationary clockwise rotation |
| 44,000–45,000 | 1.08 × 0.79 | -4° | 0.0259 | 100% | Near-stationary clockwise rotation |
| 49,000–50,000 | 1.50 × 1.23 | -4° | 0.0245 | 100% | Near-stationary clockwise rotation |

Negative angles indicate clockwise rotation. See the [underlying measurements](field-double-200-windows.csv).

### Before enlargement and unscaled control

The two runs start from the same seed on a 128 × 128 periodic board and have identical field states through update 200, immediately before the enlargement. The control skips Field ×2 and keeps R = 12 and T = 20 through update 50,200. We used the same centroid and rotation criteria as above. All update numbers in this section are counted from the initial seed.

| Before Field ×2 | Frame spacing | Centroid span X × Y (cells) | Median angle | Median alignment gain | Clockwise / counterclockwise pairs |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0–200 | 10 | 1.25 × 1.43 | 0° | 0.0005 | 10.0% / 45.0% |
| 0–100 | 10 | 1.25 × 1.43 | 0° | 0.0002 | 20.0% / 30.0% |
| 100–200 | 10 | 0.37 × 0.61 | 2° | 0.0013 | 0.0% / 60.0% |
| 0–200 | 5 | 1.27 × 1.43 | 0° | 0.0000 | 2.5% / 0.0% |
| 0–100 | 5 | 1.27 × 1.43 | 0° | 0.0000 | 5.0% / 0.0% |
| 100–200 | 5 | 0.39 × 0.61 | 0° | 0.0000 | 0.0% / 0.0% |

None of the pre-enlargement windows met the sustained rotation criterion. The centroid stayed within about 1.3 × 1.4 cells over the first 200 updates. Over updates 100–200, 60% of the 10-update pairs favored counterclockwise alignment, with median gain 0.0013. The 5-update pairs in that interval all favored zero rotation.

| Total updates | Unscaled centroid span X × Y (cells) | Unscaled clockwise / counterclockwise pairs | Enlarged clockwise pairs |
| --- | ---: | ---: | ---: |
| 15,700–16,700 | 4.49 × 10.47 | 23% / 30% | 38% |
| 16,200–17,200 | 7.09 × 5.53 | 30% / 23% | 81% |
| 16,700–17,700 | 7.12 × 3.89 | 22% / 28% | 100% |
| 17,200–18,200 | 7.41 × 3.48 | 17% / 28% | 100% |
| 32,200–33,200 | 4.86 × 5.08 | 28% / 19% | 100% |
| 44,200–45,200 | 5.44 × 13.58 | 36% / 20% | 100% |
| 49,200–50,200 | 8.92 × 5.24 | 24% / 26% | 100% |

The unscaled control met the sustained rotation criterion in zero of the seven matched windows. Its median angle was 0° in every sampled window. These results cover the measured intervals and allow for brief changes in orientation. See the [control measurements](field-double-control-windows.csv).

## Recompute the experiments

Use Git, Node.js and Python 3 with NumPy, SciPy and Matplotlib. Run the following commands from the repository root in a POSIX shell.

```sh
git clone https://github.com/Chakazul/Lenia.git upstream
git -C upstream checkout --detach adfc542939266de7f4bb7ebb552e8499701ee107
mkdir -p runs regenerated
node run.js upstream seed.txt 128 30 10 runs/run-128-30-10-nearest.json nearest
python3 analyze.py runs regenerated
```

To recompute all 134 cases, use the supplied [experiment design](design.tsv).

```sh
xargs -P 4 -n4 sh -c 'node run.js upstream seed.txt "$1" "$2" "$3" "runs/run-$1-$2-$3-$4.json" "$4"' sh < design.tsv
python3 analyze.py runs regenerated
```

[Per-run results](results.csv) and the [primary-grid summary](summary.json) are included. The tab-separated design columns are board size, onset, updates between changes and protocol. The fine-grid protocols double the spatial sampling density as well as the radii in cells. Enlarged-domain tests retain the original grid spacing and cell-scale radii.

To reproduce the separate long follow-up after enlarging at update 200:

```sh
node run-field-double-200.js upstream seed.txt runs/field-double-200-long.json
python3 analyze-field-double-200.py runs/field-double-200-long.json > regenerated/field-double-200-windows.csv
```

To reproduce the unscaled control and the pre-enlargement measurements:

```sh
node run-field-double-200.js upstream seed.txt runs/field-double-control.json control
python3 analyze-field-double-control.py runs/field-double-control.json > regenerated/field-double-control-windows.csv
```

## Upstream attribution

The experiments use Bert Wang-Chak Chan’s [Lenia JavaScript implementation](https://github.com/Chakazul/Lenia/tree/adfc542939266de7f4bb7ebb552e8499701ee107). The runner obtains that software separately at the pinned commit. The original Lenia study is [Chan (2019), *Lenia: Biology of Artificial Life*](https://doi.org/10.25088/ComplexSystems.28.3.251).
