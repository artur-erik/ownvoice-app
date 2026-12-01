# Figure readings, second independent reader (check2)

Read by Claude (second, independent reader), 2026-12-01. The first reader's files in `figures/` were not opened.
Status of every value: **figure reading**, not exact. AI-checked, not owner-checked.

Method: PDF pages rendered at 300 dpi with `pdf_pages.py --clip` (images in `img/`). Axis positions found from pixel
profiles (frame lines, tick marks, gridlines), not by eye. Curve y positions taken from dark-pixel runs at the
target columns (`tools/col.py`, `tools/trace.py`; configs `tools/c*.json`), checked against annotated zooms
or overlays. `<paper>_fig<N>.json` holds the calibration and picked pixels; `fig_points.py` made the `.csv` next to it
(`dy_pick` = picking error for 2 px only; line width, scan and plotting errors add to it).
Target frequencies: 125 ... 8000 Hz (1/3-octave), only where the curve exists.

## porschmann2000 Fig. 2 (|H_Air| mean) -> `porschmann2000_fig2.json/.csv`
- PDF p. 2 (journal p. 1039), clip 0.49,0.09,1.0,0.30, 300 dpi, image 1257x731.
- x (log): 600 Hz gridline at px 491, 8 kHz top tick at px 917. Third tick: 2 kHz tick at px 689, predicted 689.0 (0 %).
  Also 3k/5k/6k/7k ticks fit within 1 px. Frame left edge = about 96 Hz, right edge = 10 kHz.
- y: 0 dB = top frame px 61.5, -60 dB tick px 617. Third tick: -30 dB tick at px 339.5, predicted 339.3 (<0.1 dB).
- Curve "mean": 125-8000 Hz, all 19 points (solid line, auto-traced, overlay `img/fig2/overlay_trace.png`).
- Problems: grey standard-deviation stipple around the curve (ignored; only runs >= 2 px taken). 8 kHz taken from the
  centre-column run (tracer lost the line at the 6.7 kHz dip). 6.3 kHz lies on a steep slope (about 1 dB per 2 px in x): +-1 dB.
  The x tick labels in a down-scaled preview look shifted left of the gridlines; calibration uses ticks, not labels.

## porschmann2000 Fig. 7 (|H_Bone|, solid mean only) -> `porschmann2000_fig7.json/.csv`
- PDF p. 5 (journal p. 1042), clip 0.06,0.40,0.48,0.63, 300 dpi, image 1035x800.
- x (log): 500 Hz top tick px 282, 4 kHz top tick px 872.5. Third tick: 3 kHz tick at px 791, predicted 790.8 (<0.1 %).
  Axis runs about 397 Hz (frame px 217) to about 6 kHz (frame px 985.5).
- y: -10 dB = top frame px 77, -30 dB tick px 421.5. Third tick: -20 and -40 dB labels centred at px about 250 and 593,
  predicted 249.3 and 594.0 (checked on the label centres; the tick marks there are hidden by curves; < 0.1 dB).
- Curve "mean": 400-5000 Hz (12 points; 400 Hz is 1.6 px inside the left frame). Solid line identified by continuity
  (dashed = voiced, dash-dot = unvoiced have gaps).
- Problems: at 1250 Hz the three curves cross and merge into one run (value is the merged run, about +-0.7 dB).
  3150 and 4000 Hz lie on steep slopes (+-1 dB). At 5 kHz the solid and dash-dot lines are 2 mm apart; taken the solid (-35.5 dB).

## porschmann2000 Fig. 10 (sum, ac, bc) -> `porschmann2000_fig10.json/.csv`
- PDF p. 7 (journal p. 1044), clip 0.07,0.09,0.49,0.30, 300 dpi, image 1035x731.
- x (log): 700 Hz tick px 355, 5 kHz tick px 915.5. Third tick: 2 kHz tick at px 655, predicted 654.3 (0.1 %); 1k, 500,
  800, 900, 3k, 4k ticks also within 2.5 px. Axis runs about 400 Hz (frame px 194.5) to about 6 kHz.
- y: -10 dB tick px 133, -40 dB tick px 587. Third tick: -30 dB tick at px 436.5, predicted 435.7 (0.05 dB).
- Curves (400-5000 Hz, 12 points each): "sum" = solid ("bone conduction & air conduction"), "ac" = dashed
  ("air conduction"), "bc" = dash-dot ("bone conduction"). Assigned by line style in annotated zooms
  `img/fig10/z10a.png`, `z10b.png` (red = target frequencies, blue = 2 dB lines), positions from pixel runs.
- Problems: bc at 630 Hz falls in a gap between dashes where ac and bc cross (about 650-700 Hz); read from the zoom between
  dashes, +-0.7 dB. bc at 400 Hz extrapolated 1 px from the nearest dash (px 196). ac at 1250-2000 Hz runs under the
  "air conduction" label; text strokes were excluded by position, +-0.5 dB. Labels "bone conduction ..." overlap the
  sum curve region above 1 kHz but not the line itself.

## won2014 Fig. 4.11 top (constant filter f1') -> `won2014_fig4.11top.json/.csv`
- PDF p. 87 (thesis p. 71), clip 0.17,0.20,0.88,0.55, 300 dpi, image 1811x1155. Vector figure, clean.
- x (log): 100 Hz gridline px 528, 10 kHz gridline px 1585. Third tick: 1 kHz gridline px 1056.5, predicted 1056.5 (0 %);
  20 kHz gridline px 1744 vs 1744.1. Axis runs 20 Hz to about 22 kHz.
- y: 0 dB = top frame px 44.5, -40 dB = bottom frame px 1060.5. Third tick: -20 dB gridline px 552, predicted 552.5 (0.02 dB).
- Curve "f1prime": 125-8000 Hz, all 19 points (single line, auto-traced; overlay `img/fig4_11/overlay_trace.png`).
- Problems: dotted gridlines and frame tick marks sit on several target columns (200, 2k, 4k, 5k, 8k); a first trace
  picked them up and was rejected; final trace ignores runs < 3 px and runs touching the top frame.

## won2014 Fig. 5.2 (validation model Hv, highest and lowest curve) -> `won2014_fig5.2.json/.csv`
- PDF p. 93 (thesis p. 77), clip 0.16,0.15,0.89,0.59, 300 dpi, image 1862x1452. Vector figure.
- x (log): 30 Hz gridline px 282.5, 20 kHz gridline px 1801.5. Third tick: 1 kHz gridline px 1103.5, predicted 1101.7
  (0.1 % of axis width). Axis 20 Hz (frame px 188) to about 22 kHz.
- y: +10 dB = top frame px 43, -50 dB = bottom frame px 1334.5. Third tick: -30 dB gridline px 904, predicted 904.0.
- Curves: "upper" = top edge of the family, "lower" = bottom edge, each taken as the edge pixel + half the line width
  (3 px; lines are 5-7 px thick). 125-8000 Hz, 19 points each. Overlay `img/fig5_2/overlay_envelope.png`.
- Problems: these are the upper and lower envelopes. The overlay shows the same curve stays on top (and bottom) on both
  sides of the pivot, so they likely equal single curves, but this was not proven. Between about 700 and 1000 Hz all
  curves merge into one black band around the pivot (about -1.8 dB at about 870 Hz); there the values (800 Hz: +0.1 / -3.0;
  1000 Hz: -0.6 / -2.0) are band edges and individual curves cannot be told apart.

## Files
- `*.json` (calibration + pixels), `*.csv` (fig_points output), `img/` (renders, overlays, zooms), `tools/` (reading scripts and configs).
