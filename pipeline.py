"""Initial pipeline scaffold for ML for Selective Electrodeposition.

System: Co-Ni electrodeposition with EDTA speciation control and
surface-modified porous electrodes (Hong et al., ACS Nano 2026).

Plan (see README.md):
  1. Curate the published baseline into a versioned table.
  2. Reproduce the 1D continuum-model trends as a mechanistic baseline.
  3. Fit small-data models (regularized regression vs. Gaussian process).
  4. Validate by experiment group -- never split replicates across train/test.
  5. Rank follow-up experiments by predicted recovery, purity, energy, uncertainty.

Stdlib only for now; add pandas/scikit-learn once a dataset exists.
Run:  python3 pipeline.py
"""

from __future__ import annotations

from dataclasses import dataclass, field

# Candidate inputs, one record per deposition run (README feature groups).
FEATURE_GROUPS: dict[str, list[str]] = {
    "feed_and_speciation": [
        "total_co_mol_L", "total_ni_mol_L", "edta_mol_L",
        "free_co_mol_L", "free_ni_mol_L", "ph", "ionic_strength",
    ],
    "electrode": [
        "membrane_material", "pore_size", "coating", "electrode_area_cm2",
    ],
    "operating_conditions": [
        "applied_potential_V", "reference_electrode",
        "deposition_duration_s", "temperature_K",
    ],
}

# Primary prediction targets (README). Predict composition and recovery separately.
TARGETS: list[str] = [
    "co_fraction",        # Co/(Co+Ni) in deposit
    "co_ni_ratio",        # atomic Co/Ni ratio in deposit
    "co_recovery_fraction",
    "energy_per_mass_co",  # e.g. kWh per g Co recovered
]


@dataclass
class DepositionRun:
    """One deposition run. Keep raw values/units; None = not measured yet."""

    run_id: str
    experiment_group: str  # electrode batch / feed composition; group-split key
    replicate_id: str
    source: str = "experimental"  # or "continuum_model" / "figure_digitized"

    feed_and_speciation: dict = field(default_factory=dict)
    electrode: dict = field(default_factory=dict)
    operating_conditions: dict = field(default_factory=dict)
    measurements: dict = field(default_factory=dict)  # deposit mass, Co/Ni, charge, ...

    def validate(self) -> list[str]:
        """Return problems with this record (empty list = OK)."""
        problems = []
        if not self.run_id or not self.experiment_group or not self.replicate_id:
            problems.append("run_id, experiment_group and replicate_id are required")
        if self.source not in {"experimental", "continuum_model", "figure_digitized"}:
            problems.append(f"unknown source: {self.source!r}")
        return problems

    @property
    def co_fraction(self) -> float | None:
        """Co fraction in deposit from measured deposit composition, if present."""
        co = self.measurements.get("deposit_co")
        ni = self.measurements.get("deposit_ni")
        if co is None or ni is None or (co + ni) == 0:
            return None
        return co / (co + ni)


def load_runs(path: str) -> list[DepositionRun]:
    """TODO step 1: load the curated table (CSV/Excel) into DepositionRun records."""
    raise NotImplementedError(f"dataset loading not implemented yet: {path}")


def check_group_split(train: list[DepositionRun], test: list[DepositionRun]) -> None:
    """Step 4 guardrail: no experiment_group may appear in both train and test."""
    overlap = {r.experiment_group for r in train} & {r.experiment_group for r in test}
    if overlap:
        raise ValueError(f"experiment groups leak across split: {sorted(overlap)}")


def main() -> None:
    print("ML for Selective Electrodeposition - pipeline scaffold")
    print(f"feature groups: {', '.join(FEATURE_GROUPS)}")
    print(f"targets: {', '.join(TARGETS)}")

    # Placeholder record only to exercise the schema - not real data.
    example = DepositionRun(
        run_id="example-001",
        experiment_group="example-batch-1",
        replicate_id="rep-1",
        feed_and_speciation={"total_co_mol_L": 0.05, "total_ni_mol_L": 0.05},
        measurements={"deposit_co": 0.8, "deposit_ni": 0.2},
    )
    problems = example.validate()
    print(f"example record valid: {not problems} co_fraction={example.co_fraction}")
    for problem in problems:
        print(f"  ! {problem}")
    print("next: drop a curated dataset in and implement load_runs()")


if __name__ == "__main__":
    main()
