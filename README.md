# BUAN 314 Final Project

**Author:** Caden Wessler
**Course:** BUAN 314, University of San Diego

## What this is

An exploratory analysis, in Python, of U.S. flight delays at large airports, written for an airline's operations control manager deciding where to stage reserve crews. One row is one large airport on one day (74 airports, 2019 and June 2021-July 2022), built from the Bureau of Transportation Statistics on-time data as re-published on Kaggle. Full problem statements and the data viability scorecard are in [documentation/proposal.md](documentation/proposal.md).

## Deliverables

| Deliverable | Link |
|---|---|
| Static report (PDF) | [link to report/static/ PDF] |
| Interactive report | [link to GitHub Pages site: https://USERNAME.github.io/buan314-370-project-wessler/] |
| Recorded presentation | [link to video] |
| Slides (PDF) | [link to presentation/ PDF] |
| Postmortem | [documentation/postmortem.md](documentation/postmortem.md) |

## How to run it

1. [Software and version needed, for example Python 3.x and the packages in requirements.txt]
2. Run `python3 scripts/01_download_data.py` (needs the Python packages `pyarrow` and `requests`). It downloads any missing raw file from https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022 into `data/raw/`, with no sign-in, and checks each one. Addresses and checksums are in documentation/data_provenance.md.
3. [Command that runs the master script in scripts/]

Every number and figure in the reports is produced by the scripts in `scripts/`, run in order by the master script.

## Folder layout

| Folder | Contents |
|---|---|
| `data/raw/` | Files exactly as downloaded; never edited. Not stored on GitHub because of their size. |
| `data/processed/` | Analysis-ready files written by the scripts |
| `documentation/` | Proposal, provenance, data audit, codebook, wrangling log, prompt log, postmortem |
| `scripts/` | Numbered scripts, run in order by one master script |
| `output/tables/`, `output/figures/` | Summary tables and figures for the reports |
| `report/static/` | LaTeX source for Overleaf and the compiled PDF |
| `presentation/` | Slides and the link to the recording |
| `docs/` | The interactive report (`index.html`), served by GitHub Pages |
| `scratch/` | Quick trials; ignored by Git |

## One-time setup after cloning

Turn on the check that blocks files over 50 MB from being committed:

```
git config core.hooksPath .githooks
```

## Use of AI

[Statement naming the assistant(s) used, what for, and how the work was checked. Backed by documentation/prompt_log.md.]
