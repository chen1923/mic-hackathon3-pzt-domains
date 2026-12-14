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
