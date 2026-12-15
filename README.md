# Ferroelectric Domain Dynamics in PZT Ceramics

Project for challenge 2.1, "Physics of Ferroelectric Domain Dynamics" (Sergei Kalinin, University of Tennessee, Knoxville; Roger Proksch, Oxford Instruments Asylum Research), of the [Microscopy Hackathon 3](https://kaliningroup.github.io/mic_hackathon_3/), December 15-17, 2026.

## Challenge

The data are time-resolved piezoresponse force microscopy (PFM) images of domain switching in PZT ceramics. They show moving ferroelectric domain walls interacting with pre-existing ferroelastic domains. The goal is to extract quantitative physical relationships or mechanisms from the observed dynamics, ideally leading to a model that explains or predicts the domain evolution.

The official challenge material is in `reference/`, copied from the [KalininGroup/2026_ML_for_Microscopy](https://github.com/KalininGroup/2026_ML_for_Microscopy) repository.

## Data

Source: R. Proksch, "Time-Resolved PFM Images of Ferroelectric Domain Switching in PZT Ceramics", Zenodo, DOI [10.5281/zenodo.23320090](https://doi.org/10.5281/zenodo.23320090), CC BY 4.0.

The files are Asylum Research `.ibw` images from a Cypher AFM. Per-frame metadata are in `reference/output/pfm_series_metadata.csv`.

| Series | Frames | Field of view | Pixels | DC bias |
|---|---|---|---|---|
| CC | 81 | 4 µm | 256 x 256 | Triangular sweep, about ±10 V (+10.5 to -9.5 V) |
| DD | 80 | 4 µm | 256 x 256 | Triangular sweep, about ±20 V (+20.5 to -19.5 V) |
| HH | 39 | 10 µm | 512 x 512 | Stepwise increase from 1 V to 11.5 V, with intermediate steps back down |

The data are not tracked in git. To reproduce `data/raw/`, download the three zip files from Zenodo into it and extract the `.ibw` files of each series into `data/raw/CC/`, `data/raw/DD/` and `data/raw/HH/`. The HH archive also contains macOS `._*.ibw` files under `__MACOSX/`; these are not images and should be skipped.

## Directory structure

```
data/raw/        original downloads, never modified
data/processed/  processed arrays (.npy)
notebooks/       analysis notebooks
src/             source code
figures/         figures
summary/         two-page summary (built by src/summary_doc.py)
reference/       official challenge material
```

## Plan

1. Obtain per-pixel coercive bias maps from the bias sweeps.
2. Analyze how switching correlates with ferroelastic twin domains and grain boundaries in the topography.
3. Build a two-dimensional TDGL phase-field model that takes the measured spatial disorder as input and reproduces the hysteresis loops.

## Openness

Under the hackathon rules, all code, data and results must be fully open.

## License

The code and results in this repository are released under the MIT License (see `LICENSE`). The material in `reference/` is copied from [KalininGroup/2026_ML_for_Microscopy](https://github.com/KalininGroup/2026_ML_for_Microscopy) and remains under that repository's MIT License. The PFM data (not included) are from Zenodo, DOI [10.5281/zenodo.23320090](https://doi.org/10.5281/zenodo.23320090), under CC BY 4.0.
