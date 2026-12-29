# ML for Selective Electrodeposition

A data and modeling project to predict selective metal electrodeposition from solution chemistry, electrode design, and operating conditions, starting with cobalt–nickel separation relevant to lithium-ion battery recycling.

## Project goal

Build an experimentally grounded, chemistry-aware workflow that predicts what metals deposit, in what proportions, and at what useful recovery and energy cost. Use model uncertainty to prioritize follow-up experiments.

The first system is Co–Ni electrodeposition from aqueous solutions with EDTA speciation control and surface-modified porous membrane electrodes. In the Su group’s 2026 ACS Nano study, Ni-selective EDTA complexation and membrane surface chemistry were combined to favor Co deposition. The paper reports a non-monotonic voltage–selectivity relationship, measurements of deposit composition, and a 1D continuum model. These provide an initial system and mechanistic baseline; they do not by themselves establish broad predictive performance across materials or feedstocks.

Reference: Hong et al., “Selective Electrodeposition of Cobalt from Lithium-Ion Battery Cathodes via Speciation Control and Surface-Modified Porous Electrodes,” ACS Nano (2026). <https://doi.org/10.1021/acsnano.6c04698>

## What we want to predict

Primary targets:

- **Deposit composition:** Co/Ni atomic ratio and Co fraction in the recovered deposit.
- **Metal recovery:** deposited Co mass, deposition rate, and recovery fraction.
- **Process performance:** energy per mass of recovered Co and, when measured, current efficiency and hydrogen evolution.
- **Optional morphology labels:** deposit form and pore filling from SEM/TEM/EDS characterization.

Optimize for a useful tradeoff among Co purity, Co recovery or productivity, and energy. A high Co/Ni ratio alone is not a sufficient process objective.

## Candidate input data

Use one record per deposition run, with explicit sample and replicate identifiers.

| Feature group | Candidate fields |
| --- | --- |
| Feed and speciation | Total Co, Ni and other metals; EDTA concentration; calculated or measured free-ion and complex concentrations; pH; supporting electrolyte and ionic strength |
| Electrode | Membrane material and pore size; electrode configuration; coating or polyelectrolyte; coating conditions; electrode area |
| Operating conditions | Applied potential and reference electrode; current versus time; deposition duration; temperature; mixing or flow conditions |
| Measurements | Deposit mass; Co/Ni/Mn composition; solution composition before and after; charge passed; microscopy and chemical-state characterization |

Record measurement methods, units, detection limits, and missing values. Preserve both raw and derived values, including how free-ion concentrations or selectivity coefficients were calculated.

## Initial modeling plan

1. **Curate the published baseline.** Extract main-text and supporting-information results into a versioned table. Keep figure-digitized values marked as such and separate from raw measurements.
2. **Establish a mechanistic baseline.** Reproduce the reported 1D continuum-model trends where inputs and outputs are available.
3. **Fit small-data models.** Compare an interpretable regularized regression with an uncertainty-aware Gaussian process or other suitable small-data model. Predict deposit composition and Co recovery as separate targets.
4. **Validate by experiment group.** Hold out complete electrode batches or feed compositions. Do not split replicate measurements from the same experimental group between train and test.
5. **Select follow-up experiments.** Rank feasible experiments using predicted Co recovery, purity, energy, and uncertainty. Confirm top candidates experimentally and update the dataset.

The continuum model can also serve as a mechanistic comparator or surrogate-training source. Simulated and experimental records must remain distinguishable, and final performance claims must be evaluated on held-out experiments.

## Scope boundaries

This project focuses on **metallic electrodeposition**. Redox-mediated electrosorption and adsorption/regeneration experiments should be labeled separately. They can be compared or modeled jointly only when the measured outcome confirms whether deposited metal formed.

Initial conclusions should be limited to the Co–Ni–EDTA / porous-electrode domain represented by the data. Predictions for other metal pairs, ligands, electrode materials, or battery feedstocks require validation in those domains.

## Data and reproducibility

- Do not commit unpublished, confidential, or personally identifying lab data without authorization.
- Keep raw experimental data immutable; store cleaned tables and processing scripts separately.
- Track provenance to publication, supporting-information table/figure, experiment, electrode batch, and analysis version.
- Report uncertainty and the domain covered by the training data.

## Repository status

Project scaffold and dataset plan. No experimental dataset or trained model is included yet.
