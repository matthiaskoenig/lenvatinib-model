"""Sensitivity analysis of the lenvatinib model.

The outputs are the pharmacokinetic parameters of lenvatinib in plasma after a
single oral dose of 24 mg, the dose of the mass balance study (the
non-compartmental analysis of `pkpdutils`) over 14 days, long enough for the
terminal phase (a half-life of about 37 hr, longer in cirrhosis). The
parameters are a list (`PARAMETER_IDS`): the covariates and the impairments of
the individual, the fitted parameters (`FITTED_IDS`, the parameters of the fit
definitions), the activity of CYP3A4 in the liver, the fraction unbound, the
erythrocytes, the fixed values of the dissolution, of the absorption, of the
slow pool, of the exchange of the metabolites with the liver and of the CYP3A4
share of the other metabolites, and the reference physiology of the library
with the shares of the cardiac output and the reference masses of the liver,
the small intestine and the kidney, with bounds of +-15 % around their value
(a severity, 0 in the healthy individual, from 0 to 15 % of its scale). A
model of the library has hundreds of parameters, most of them initial
assignments of the covariates, which an analysis of all constant parameters
would vary as well.

The analyses are two, and both are global over the four groups: `sampling`,
the Latin hypercube with the correlations of its points, and `chaos`, the
indices of a polynomial chaos expansion fitted on such a hypercube, which
gives the first order and total indices of the 37 parameters it varies over
the groups from 4096 points, instead of the 163840 simulations of the Saltelli
design which the Sobol analysis of this model needed for its one group of 38
(the expansion takes twice the points of the 22 parameters of HCTZ;
`quality.tsv` of a run carries the leave-one-out error of every output, so an
output the points do not support is visible). A local analysis of one
parameter at a time says nothing about the interactions of the parameters of
this model and the FAST and Sobol designs cost an order of magnitude more than
the expansion for the same indices, so the model runs neither. Both analyses
are the default; the model object declares the runner (`sensitivities`), which
the command of pkpdsim runs:

    run_sensitivity pkdb_models.models.lenvatinib
    run_sensitivity pkdb_models.models.lenvatinib sampling --workers 8

The analyses run on `sbmlsim.sensitivity.runner.SensitivityRunner`, which
writes the table of the parameters into `results/sensitivity` of the model and
the tables and figures of an analysis into `results/sensitivity/<analysis>`. An
analysis does not vary a parameter which one of its groups sets
(`sbmlsim.sensitivity.parameters.free_parameters`): `sampling`, over the groups,
leaves out `CP_severity`. The environment variable `SBMLSIM_SENSITIVITY_N`
replaces the numbers of samples of the global analyses for a quick run, see
`sbmlsim.sensitivity.runner.sample_size`.

The model without lenvatinib is stationary, so the simulation of a group
starts with the dose.
"""

from collections.abc import Mapping

from pkpdsim.sensitivity import library_parameters, pk_observables
from pkpdutils import NCAOptions
from sbmlsim import Q
from sbmlsim.sensitivity.parameters import SensitivityParameter
from sbmlsim.sensitivity.runner import (
    ChaosAnalysis,
    SamplingAnalysis,
    SensitivityGroup,
    SensitivityOutput,
    SensitivityRunner,
)
from sbmlsim.simulation import Simulation

from pkdb_models.models.lenvatinib import MODEL, MODEL_PATH
from pkdb_models.models.lenvatinib.experiments.base_experiment import (
    LenvatinibSimulationExperiment,
)
from pkdb_models.models.lenvatinib.fitting.parameters import parameters_pk

#: oral dose of lenvatinib of the analysis [mg], the dose of the label
DOSE_LVN = 24
#: the hours after the dose
END_HR = 14 * 24
#: fraction of the bounds of a parameter relative to its value
BOUNDS_FRACTION = 0.15

#: outputs of the non-compartmental analysis of lenvatinib -> unit of the output
PK_OUTPUTS: dict[str, str] = {
    "auc_inf_obs": "mM*min",
    "cmax": "mM",
    "tmax": "min",
    "thalf": "min",
    "vz_f": "l",
    "cl_f": "ml/min",
}
#: the labels of the pharmacokinetic parameters in the names of the outputs
PK_LABELS: dict[str, str] = {
    "auc_inf_obs": "AUC∞",
    "cmax": "Cmax",
    "tmax": "tmax",
    "thalf": "Half-life",
    "vz_f": "Vz/F",
    "cl_f": "CL/F",
}
#: the outputs whose unit has the amount of the dose: the dose is a mass
#: (`PODOSE_lvn` in mg), so they are divided by the molecular weight (its value
#: at the start, a value per simulation like the parameter of the analysis)
PK_PER_DOSE_MASS: frozenset[str] = frozenset({"vz_f", "cl_f"})

#: the outputs with their ids and names
OUTPUTS: list[SensitivityOutput] = [
    SensitivityOutput(f"lvn_{key}", f"lenvatinib {PK_LABELS[key]}")
    for key in PK_OUTPUTS
]

#: the observables of a simulation, the outputs with their units: the
#: non-compartmental analysis of lenvatinib in the plasma of the arm vein and
#: its outputs (`pkpdsim.sensitivity.pk_observables`); the limit of
#: quantification is about 1e-4 of the maximal plasma concentration after
#: 24 mg (about 6e-4 mM), so that the noise of the integrator is not the
#: terminal phase; the id of the analysis (`pk_lvn`) is no id of the model
OBSERVABLES = pk_observables(
    "lvn",
    "Carm_lvn",
    PK_OUTPUTS,
    dose="PODOSE_lvn",
    route="oral",
    options=NCAOptions(lloq=6e-8),
    per_dose_mass=PK_PER_DOSE_MASS,
    mr="Mr_lvn",
)


def sensitivity_simulation(changes: Mapping[str, float]) -> Simulation:
    """Get the simulation of a group: a single oral dose of lenvatinib at time 0."""
    return Simulation(
        end=END_HR * 60,
        time_unit="min",
        preinit_changes={"PODOSE_lvn": Q(DOSE_LVN, "mg"), **changes},
    )


_CIRRHOSIS = LenvatinibSimulationExperiment.cirrhosis_map
_CIRRHOSIS_COLORS = LenvatinibSimulationExperiment.cirrhosis_colors

#: the groups the analyses are run for: the control and the Child-Pugh classes
#: of the simulation experiments (`CP_severity`, Shumaker2015, Ikeda2016)
SENSITIVITY_GROUPS: list[SensitivityGroup] = [
    SensitivityGroup("control", "Control", sensitivity_simulation({}), "dimgrey"),
    *(
        SensitivityGroup(
            uid,
            name,
            sensitivity_simulation({"CP_severity": _CIRRHOSIS[name]}),
            _CIRRHOSIS_COLORS[name],
        )
        for uid, name in [
            ("mildCirrhosis", "Mild cirrhosis"),
            ("moderateCirrhosis", "Moderate cirrhosis"),
            ("severeCirrhosis", "Severe cirrhosis"),
        ]
    ),
]

#: the fitted parameters of the model, the parameters of the fit definitions
#: (`fitting/parameters.py`)
FITTED_IDS: tuple[str, ...] = tuple(p.pid for p in parameters_pk)

#: the parameters of the analyses: the covariates and the impairments of the
#: individual, the fitted parameters, the activity of CYP3A4 in the liver, the
#: fraction unbound, the erythrocytes, the fixed values of the dissolution, of
#: the absorption, of the slow pool, of the exchange of the metabolites with
#: the liver and of the CYP3A4 share of the other metabolites, and the
#: reference physiology of the library
PARAMETER_IDS: tuple[str, ...] = (
    "BW",
    "HEIGHT",
    "f_renal_function",
    "CP_severity",
    "HF_severity",
    "f_cardiac_function",
    *FITTED_IDS,
    "LI__f_cyp3a4",
    "LI__LVN2M3_k_ratio",
    "fu_ref_lvn",
    "Kbc_lvn",
    "ka_lvn",
    "fabs_lvn",
    "Kpslow_lvn",
    "kslow_lvn",
    "LI__kps_lvn_m2",
    "LI__kps_lvn_mx",
    "HCT_ref",
    "CO_ref",
    "GFR_ref",
    # the organs which clear lenvatinib and its metabolites: the share of the
    # cardiac output and the reference mass of the liver, the small intestine
    # and the kidney, which the old analysis varied as `FQh`, `FVli`, `FQgu`
    # and `FVki` (the volumes and the flows of the library follow `BW`,
    # `HEIGHT` and `CO_ref` through these)
    "fQli",
    "Mli_ref",
    "fQsi",
    "Msi_ref",
    "fQki",
    "Mki_ref",
)

#: the source of the classes of the renal function (the stages of chronic
#: kidney disease by the GFR), in the form of the sources of the library
STEVENS2024 = (
    "Stevens PE, Ahmed SB, Carrero JJ, et al. (KDIGO CKD Work Group). KDIGO "
    "2024 Clinical Practice Guideline for the Evaluation and Management of "
    "Chronic Kidney Disease. Kidney Int 105(4S), S117-S314, 2024. "
    "doi:10.1016/j.kint.2023.10.018"
)

#: the factors of the organ functions and of the activity of the enzyme, 1 in
#: the healthy individual without a perpetrator
SCALING_IDS: tuple[str, ...] = (
    "f_cardiac_function",
    "f_renal_function",
    "LI__f_cyp3a4",
)


#: the fractions of the parameters, at most 1
FRACTION_IDS: frozenset[str] = frozenset(
    {
        "fabs_lvn",
        "fu_ref_lvn",
        "f_reabsorbed_lvn",
        "f_reabsorbed_lvn_m2",
        "f_reabsorbed_lvn_mx",
    }
)


def sensitivity_parameters() -> list[SensitivityParameter]:
    """Get the parameters of the analyses with their bounds and references.

    The parameters of `PARAMETER_IDS`
    (`pkpdsim.sensitivity.library_parameters`): the fitted parameters, the
    scaling factors (`SCALING_IDS`) and the severities with their bounds, the
    references of their notes and the guideline of the classes of the renal
    function, whose notes give no source. A fraction (`FRACTION_IDS`) varies up
    to 1 at most: the fraction absorbed is 0.98.
    """
    parameters = library_parameters(
        MODEL_PATH,
        PARAMETER_IDS,
        fit_ids=FITTED_IDS,
        scaling_ids=SCALING_IDS,
        references={"f_renal_function": STEVENS2024},
        relative=BOUNDS_FRACTION,
    )
    for p in parameters:
        if p.uid in FRACTION_IDS and p.upper_bound > 1.0:
            p.upper_bound = 1.0
    return parameters


#: the analyses of the model, with their groups and numbers of samples
SENSITIVITY = SensitivityRunner(
    project=MODEL,
    out=MODEL.results_dir / "sensitivity",
    parameters=sensitivity_parameters,
    outputs=OUTPUTS,
    observables=OBSERVABLES,
    analyses={
        "sampling": SamplingAnalysis(groups=SENSITIVITY_GROUPS, n=1000),
        "chaos": ChaosAnalysis(groups=SENSITIVITY_GROUPS, n=4096),
    },
    default=("sampling", "chaos"),
)
