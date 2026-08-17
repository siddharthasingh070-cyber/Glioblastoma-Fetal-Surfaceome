\# Glioblastoma Fetal Surfaceome \& DSI Pipeline



This repository contains the executable Python pipeline and mathematical formalization scripts for the manuscript:

\*\*"Ontogenic Convergence of the Glioblastoma Microenvironment Reveals a Targetable Fetal Surfaceome"\*\*



\## Overview

This repository provides the open-source algorithms to reproduce the study's findings from the provided Supplementary Data files:

1\. `01\_DSI\_Pipeline.py`: Deconvolutes the microenvironment, computes the Baseline-Normalized Developmental Shift Index (DSI), and evaluates Signature Divergence ($\\Delta$DSI).

2\. `02\_Surfaceome\_Pipeline.py`: Executes the 3-Pillar Normalization Framework (Antigen Density, Universality, Tractability) to prioritize the fetal surfaceome.

3\. `03\_Figure\_Generation.py`: Reproduces the core manuscript visualizations (Figures 1-4) from the processed data matrices.



\## Execution

Clone this repository and place the published Supplementary Excel files into a `data/` directory. Run the scripts sequentially. Ensure dependencies in `requirements.txt` are installed.

