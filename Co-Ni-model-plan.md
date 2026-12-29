# Predicting selective cobalt electrodeposition

## Research question

Given a new Co–Ni feed and a fixed electrode, which potential and ligand dose give the most deposited cobalt per area while meeting a specified deposit composition? A second question is whether molecular representations help choose an unfamiliar ligand. These questions need different experiments and different test splits.

This is a proposed benchmark. No models have been trained or evaluated here.

## Two datasets to start with

| Dataset | What to extract | What it can establish |
| --- | --- | --- |
| [Hong et al., ACS Nano (2026)](https://doi.org/10.1021/acsnano.6c04698), Figs. 3a–b, S12, S17, S18 | Potential, electrode, total Co and Ni, EDTA, background salt, pH, time, atomic Co/Ni and areal Co mass | Whether a model transfers to a new feed or EDTA dose within a related electrode system |
| [Li et al., Science Advances (2026)](https://doi.org/10.1126/sciadv.aec7956), [Zenodo data and code](https://zenodo.org/records/17946162) | Bioacid SMILES, concentration, potential and the ratio of Co and Ni deposition currents inferred from voltammetry | Whether molecular features predict the current ratio for a held-out ligand |

### Hong data audit

- Start with the PSS-coated polycarbonate membrane, 30-minute endpoint. Add other electrodes as separate comparisons. The model in the supplement assumes transport through pores. The open gold face needs a different transport treatment.
- Fig. 3a–b provides potential sweeps, S12 changes EDTA, S17 changes Co at fixed Ni and EDTA, and S18 changes overall concentration. S5, S13, S15 and S19 extend coverage of pH, salt, membrane and collector. Some report composition only. Keep missing outcomes missing.
- Fig. 4 overlays simulations and experiments. Check overlap with Fig. 3 and the supporting figures before counting observations. Digitized means are summaries. Keep the figure, panel, uncertainty type and known replicate count. Group repeated uses of the same electrode in S20.
- Reserve primary leachate and its dilution in S21 as a separate stress test. Pairwise Co/(Co+Ni) omits Mn. Report Co/(Co+Ni+Mn) separately where all three are measured. The second-stage stock in Fig. 5 represents an assumed upconcentration scenario.
- Request the original matched deposit ICP-OES measurements, blanks, detection limits, geometric areas, bath IDs, electrode fabrication batches, replicate IDs and instrument traces. Preserve failed and low-yield runs.
- For the mechanistic comparator, see SI pp. 3–7 and Table S1. Figure 4 gives positive excess chemical potentials for Co and Ni, while Table S1 lists negative values. Check the sign against Eq. S11 and obtain the authors' implementation or confirm the convention before using these parameters. Some kinetics and surface terms were fitted to experimental trends. Refit from training groups only or reserve genuinely new experiments for evaluating that model.

### Li data audit

The archived raw_data.csv has 290 rows, 13 distinct SMILES and 58 SMILES–concentration pairs, each at five potentials. All 13 compounds share the 10, 20, 30 and 40 mM grid. Only three reach 50 and 60 mM. Start with the balanced 260 rows to avoid confounding ligand identity with concentration range. Keep the 30 higher-dose rows for a separate extrapolation question. One acid name at 10 mM and −0.75 V is a backslash, with the same SMILES as glutamic acid. Group by checked chemical structure and keep the raw field.

The authors' example fits a random forest on all rows for interpretation. Refit the concentration-weighted fingerprint baseline in each training fold. Their reported current ratio is an auxiliary endpoint. Direct transfer to deposit composition requires paired data under comparable conditions.

## Benchmark A — new feeds

1. For quantified deposits, predict log10 of the molar Co/Ni ratio and log10 of Co mass per geometric area in mg/cm². Convert masses to moles before forming atomic ratios. Retain bounds on ratios when one metal is below quantification. Record no-deposit outcomes separately. Recover the binary cobalt fraction as R/(1+R) for molar ratio R.
2. Use only information available before deposition. Compare raw feed and process variables with estimated free-ion concentrations, EDTA/Ni, ionic strength and potential relative to independently measured onset. Account for ligand protonation in pH sweeps and document equilibrium assumptions. Avoid using final charge, final concentrations or a full current trace as pre-run features.
3. Compare a feed-ratio baseline, ridge with interactions, gradient boosting, a Gaussian process, and [TabPFN](https://doi.org/10.1038/s41586-024-08328-6). With sparse digitized data, show the individual predictions instead of declaring a winner from a few groups.
4. On membrane conditions covered by the continuum model, predict each log outcome as the simulator prediction plus a Gaussian process correction. Use a Matérn kernel over standardized operating conditions. Compare simulator alone, GP alone and the combined model on identical rows. A cheaper first comparator uses the free-ion log ratio as the baseline for the deposit log ratio. See [residual Gaussian processes](https://doi.org/10.1016/j.apm.2021.03.041).
5. Hold out whole compositions across voltages and figures. Separately hold out fabrication batches where known. Compare errors by feed and report the actual number of independent groups. Include error in cobalt fraction in percentage points, error in areal mass, and interval coverage. Evaluate voltage selection only on feeds with multiple measured potentials.

## Benchmark B — new molecules

1. Use 13 outer folds on the balanced dataset. Hold out one ligand across all doses and potentials. Within each training fold use grouped validation for model or layer selection. A stricter follow-up holds out related ligand families together.
2. Predict log10 current ratio. Compare conditions alone, simple descriptors (carboxyl, hydroxyl and amine counts and molecular size), the published weighted ECFP random forest, and an ECFP model with the same readout as the language model. Include potential and concentration explicitly.
3. Cache one embedding per ligand with frozen [MoLFormer](https://doi.org/10.1038/s42256-022-00580-7). Compare masked mean pooling over non-special molecular tokens at a middle and final layer. Keep concentration and voltage numeric. Use a regularized linear head or a GP that shares information between similar molecules at similar conditions. For example, sum a process kernel with the product of a process kernel and a normalized molecular similarity kernel. Compare a Tanimoto kernel on fingerprints with a cosine kernel on embeddings. Use a shuffled ligand-to-embedding assignment as a negative control.
4. Compare against a coordination-specific representation learned from [metal–ligand formation constants](https://doi.org/10.1021/acs.jcim.4c00614) using the [SATCMF data and code](https://github.com/chengeng17/SATCMF). Use compatible stoichiometries, temperature and ionic strength. Report whether held-out ligands occur in external supervised data. Differences in log K can inform equilibrium calculations but do not capture all transport or reduction kinetics.
5. Report equally weighted per-ligand mean absolute error, each ligand's error, and ligand rankings at matched conditions. Estimate uncertainty in model differences by resampling ligands. A model that wins on a single acid needs further evidence. [Kristiadi et al.](https://proceedings.mlr.press/v235/kristiadi24a.html) provide precedent for frozen language representations in Bayesian optimization.

## Connecting the datasets

Run a matched panel on one electrode across several ligand families. Include a ligand-free control, an EDTA reference and a structurally related series such as succinate, malate and tartrate. Measure both the voltammetric proxy and the composition and amount of each mixed-metal deposit. Track actual pH, counterions and background electrolyte. Randomize across batches. Reserve a fresh ligand family and a separate batch for confirmation.

Compare predicting the deposit directly with adding an out-of-fold prediction of the proxy. A separate model can use measured voltammetry when that screening step is available at deployment. Keep the proxy model only if it improves measured deposit predictions. For new experiments, rank cobalt loading subject to an agreed minimum cobalt fraction and report how often the threshold is actually met. Compare with a fixed-potential reference on the same new feeds.

## Other benchmarks

- [Sopittakamol et al. (2025)](https://doi.org/10.1016/j.actamat.2025.120953) report 388 galvanostatic Ni–Co observations and a strong gradient boosting baseline. Evaluate this domain separately because current density is controlled there. In potentiostatic experiments measured current is a response.
- [Kim et al. (2021)](https://doi.org/10.1038/s41467-021-26814-7) use concentrated chloride and polymer-coated copper. This gives a later test of transfer across complexation mechanisms.

## First changes to the local pipeline

Keep a separate table for voltammetry. In the existing deposition schema, give Co and Ni quantities explicit units, distinguish molar fraction from mass fraction, add Co mass per area and record data provenance, assay limits and experiment groups. Define the splits before training. Keep real measurements, digitized summaries and simulations separate throughout evaluation.
