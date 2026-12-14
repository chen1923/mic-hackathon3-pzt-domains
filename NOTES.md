# Notes

Running log of results: key numbers, figure, conclusion.

## 2026-12-14: data loading and quality check

Scripts: `src/load.py` (arrays in `data/processed/`), `src/quicklook.py` (figures and numbers below).

**Loading.** CC 81, DD 80 and HH 39 frames. File names, bias and time match the official metadata table exactly. Images are stored as [slow y, fast x]; the official GIFs show the transpose. CC and DD have identical scan offsets, and DD starts about two minutes after CC ends, so they are one continuous history of the same area.

**DD lock-in change.** PhaseOffset changes from 90 to -90 deg between frames 56 and 57 (-15.5 to -16.5 V). In the raw phase, 87% of pixels jump by more than 90 deg in that single step. This is an instrument setting, not switching, and must be corrected. `data/processed/` keeps the phase as recorded.

**Phase histograms** (`check_phase_histograms.png`). Two lobes about 180 deg apart: near -43 and 137 deg in CC and DD, near 37 and 217 deg in HH. HH is cleanly bimodal in all frames checked. In CC and DD the lobes smear out where the amplitude passes through zero (for example DD frame 37, +3.5 V), so a phase threshold is unreliable there.

**Phase reversal is not always switching** (`check_signed_response.png`). On the DD return branch the phase reverses at about +4.4 V, before the bias changes sign. Between +9.5 and -5.5 V the mean signed response is linear in bias: -2.84 pm/V, R2 = 0.994; per-pixel slopes are -3.4 to -2.3 pm/V (5th to 95th percentile). The reversal is the zero crossing of this line, over nearly the whole image. A bias-dependent background, probably electrostatic, is the likely cause but is not proven. The response is not linear over the full sweep.

**Topography changes.** The twin pattern itself evolves with bias: the cross-hatched twins at the top left of CC disappear, and the lower-left grain in DD restructures between -8.5 and -10.5 V. In HH the band-passed height rms grows from 1.1 to 3.5 nm.

**Drift** (`check_drift.png`). Cumulative drift is about 30 nm (2 pixels) in CC, 45 nm (3 pixels) in DD and 100 nm (5 pixels) in HH. Between consecutive frames it is usually below 0.2 pixel. DD has jumps of about 2 pixels near frames 46-47 and 49-51; real topography changes there may bias the estimate. DD frame 47 also has a band of raised amplitude along the fast axis, which suggests a change in tip contact.

## 2026-12-14: HH switching bias map

Scripts: `src/register.py`, `src/switching.py`. Figures: `hh_switching_map.png`, `hh_switching_curves.png`.

**Method.** Frames are aligned by topography (chained and 5-frame drift agree within 0.1 pixel). The state of a pixel is the sign of its signed response, smoothed by 1 pixel. Each pixel is fitted with a single switching step and kept if at least 90% of frames agree.

**Areas.** "Favored" is the polarization sign that grows under positive tip bias, "unfavored" the opposite; whether favored means up or down is not established. Favored from the first frame 66.1%, switched 22.6%, never switched up to 11.5 V 8.6%, switched in the opposite direction 0.9%, unclear 1.8%. The switching bias has median 5.5 V and 10th to 90th percentile 3.5 to 9.0 V.

**Where.** In the large central grain the front moves from left to right along the twin stripes, and the areas left unswitched lie next to the grain boundary on its right side. This is a visual observation; the statistics are step 2. The opposite switching is also concentrated at that boundary, where narrow favored stripes disappear.

**Switching is not set by bias alone.** 37% of the switched area switches in frames whose bias does not exceed the earlier maximum, and 25% at a strictly lower bias. Switching therefore also depends on time or on the number of scans; these data cannot separate the two. The map gives the bias at which a pixel switched in this bias history, not a material constant.

**Checks.** With smoothing 0 to 2 pixels and agreement 0.85 to 0.95, the switched area is 20 to 24%, the median stays 5.5 V, and at least 93% of shared pixels stay within 0.5 V. In areas that never change state, the response changes by -0.33 pm/V (favored) and -0.04 pm/V (unfavored) and does not cross zero, so the phase reversal problem of CC and DD does not affect this map.

**Topography, first and last frame** (top row of `hh_switching_map.png`). Grain boundaries stay in place. The central grain rises by more than 30 nm at its upper right, next to the boundary, while the neighbouring grain there drops. Each scan line was flattened (first order) when recorded, so the step across the boundary is reliable but the absolute change on each side is not.
