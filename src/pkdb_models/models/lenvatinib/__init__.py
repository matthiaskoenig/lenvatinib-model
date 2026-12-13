"""Lenvatinib: PBPK/PD model of lenvatinib.

The paths of the model and its model object `MODEL`, which the commands
`run_simulation`, `run_fit`, `run_report` and `run_identifiability` of pkpdsim
run by its package `pkdb_models.models.lenvatinib`.
"""

from pathlib import Path

from pkpdsim.model import ExtraAction, FigureSettings, PKPDModel, PKPDReleaseSettings
from sbmlsim.project import CheckSettings, SimulatorSettings
from sbmlsim.release.settings import Author, FigurePage

from pkdb_models.models.lenvatinib.tolerances import ABSOLUTE_TOLERANCE

LENVATINIB_PATH = Path(__file__).parent

MODEL_BASE_PATH = LENVATINIB_PATH / "models" / "output" / "models"
MODEL_PATH = MODEL_BASE_PATH / "lenvatinib_body_flat.xml"
# the female build, on which the studies of women run
FEMALE_MODEL_PATH = MODEL_BASE_PATH / "lenvatinib_body_female_flat.xml"

# the subset of the PK-DB studies the model uses, see `data/collect_data.py`
DATA_PATH_BASE = LENVATINIB_PATH / "data"
DATA_PATH_LENVATINIB = DATA_PATH_BASE / "lenvatinib"
DATA_PATHS = [
    DATA_PATH_LENVATINIB,
]

MODEL = PKPDModel(
    name="lenvatinib",
    package=__name__,
    title="Lenvatinib PBPK model",
    path=LENVATINIB_PATH,
    model_path=MODEL_PATH,
    female_model_path=FEMALE_MODEL_PATH,
    data_paths=tuple(DATA_PATHS),
    archive_path=MODEL_BASE_PATH.parent / "lenvatinib_model.omex",
    factory=".models.factory:create_lenvatinib_models",
    experiments=".simulations:EXPERIMENTS",
    fit_definitions=".fitting.fitting:FIT_DEFINITIONS",
    sensitivities={"sensitivity": ".sensitivity.sensitivity_analysis:SENSITIVITY"},
    # the complete analysis of the model as steps of the commands of pkpdsim
    pipeline=".pipeline:PIPELINE",
    # the contexts of use of the model and their evidence
    credibility=".credibility:CREDIBILITY",
    # the known failures of the battery of the builds (sbmlsim.credibility.battery)
    checks=CheckSettings(
        battery={
            "superposition": (
                "the Weibull dissolution of the capsule reads the time since "
                "the start of the simulation, so two doses 720 min apart give "
                "a stomach lumen which differs from the sum of their single "
                "doses by 0.362 of the largest response, see TODO.md"
            ),
            "plausibility": (
                "three fitted values of the fit PK_20261209_222833__6d5bd lie "
                "at a bound, f_lag_fed_lvn at its upper one (the lag of the "
                "fed capsule is the product with lag_ref_lvn, only the product "
                "is identified), ftissue_lvn at its upper one (the exchange "
                "with the tissues is not limiting, its profile is flat above "
                "160 l/min) and f_reabsorbed_lvn_m2 at its lower one (the "
                "renal clearance of M2 is the whole filtration of the unbound "
                "substance), see TODO.md"
            ),
        },
    ),
    simulator=SimulatorSettings(
        absolute_tolerance=ABSOLUTE_TOLERANCE, relative_tolerance=1e-10
    ),
    figures=FigureSettings(formats=("svg",), fig_dpi=300, legend_fontsize=10),
    # the figures of the manuscript and their interactive pages into
    # `results/manuscript`
    extra_actions=(
        ExtraAction(
            name="manuscript",
            help="draw the figures of the manuscript into results/manuscript",
            function=".experiments.manuscript.figures:create_figures",
        ),
    ),
    # the adopted fit, whose values the factory takes (`models/fits.py`)
    fits=(
        "PK_20261212_052405__8a168",
        "PD_20261212_160353__c7ab1",
        "TUMOR_20261212_054625__c7ce7",
    ),
    fit_identifiability=True,
    # the release of the model repository; the concept DOI of Zenodo is not
    # reserved yet, a release is refused until it is set
    release=PKPDReleaseSettings(
        title="Physiologically based pharmacokinetic/pharmacodynamic (PBPK/PD) model of lenvatinib",
        repository="matthiaskoenig/lenvatinib-model",
        doi="10.5281/zenodo.25137712",
        authors=(
            # the ORCIDs of the Zenodo records of the other models (apixaban)
            Author("Bedón, Shelee", "0009-0005-9147-0028", "Freie Universität Berlin"),
            Author(
                "Myshkina, Mariia",
                "0009-0000-7769-2154",
                (
                    "Humboldt-Universität zu Berlin, Faculty of Life Sciences, Department of Biology, Institute of Theoretical Biology, Systems Medicine of the Liver"
                ),
            ),
            Author(
                "König, Matthias",
                "0000-0003-1725-179X",
                (
                    "University of Lübeck, Lübeck, Germany; "
                    "University Hospital Schleswig-Holstein, Campus Lübeck, "
                    "First Department of Medicine, Lübeck, Germany; "
                    "Humboldt-Universität zu Berlin, Faculty of Life Sciences, "
                    "Department of Biology, Institute of Theoretical Biology, Berlin, Germany"
                ),
            ),
        ),
        keywords=(
            "model",
            "lenvatinib",
            "tyrosine kinase inhibitor",
            "pharmacokinetics",
            "PBPK",
            "physiologically based pharmacokinetic model",
            "pharmacodynamics",
            "PBPK/PD",
            "thyroid cancer",
            "hepatocellular carcinoma",
            "tumour growth",
            "SBML",
        ),
        docker_image="matthiaskoenig/lenvatinib",
        funding=(
            "Mariia Myshkina was supported by the Federal Ministry of Education and Research (BMBF, Germany) within ATLAS by grant number 031L0304B and by the German Research Foundation (DFG) within Priority Programme SPP 2311 by grant number 465194077 (Subproject SimLivA). "
            "Matthias König was supported by the Federal Ministry of Research, Technology and Space (BMFTR, Germany) within ATLAS by grant number 031L0304B and by the German Research Foundation (DFG) within the Research Unit Program FOR 5151 QuaLiPerF (Quantifying Liver Perfusion-Function Relationship in Complex Resection - A Systems Medicine Approach) by grant number 436883643 and by grant number 465194077 (Priority Programme SPP 2311, Subproject SimLivA). This work was supported by the BMBF-funded de.NBI Cloud within the German Network for Bioinformatics Infrastructure (de.NBI) (031A537B, 031A533A, 031A538A, 031A533B, 031A535A, 031A537C, 031A534A, 031A532B)."
        ),
        description=(
            "This repository provides the lenvatinib physiologically based"
            " pharmacokinetic/pharmacodynamic (PBPK/PD) model: its oral"
            " absorption and the effect of food, its distribution into the"
            " tissues, its hepatic metabolism by CYP3A4, aldehyde oxidase and"
            " non-enzymatic pathways, the biliary and renal excretion of"
            " lenvatinib and its metabolites, the changes of the exposure in"
            " patients with cancer, the circulating biomarkers VEGF, ANG2,"
            " FGF19 and FGF23, and the tumour response, thyroglobulin and"
            " progression-free survival in differentiated thyroid cancer and"
            " hepatocellular carcinoma."
        ),
        first_year=2026,
        data_license=None,
        # the figures of the manuscript (the action `manuscript`) as a page of
        # the site of the release
        figure_pages=(
            FigurePage(
                action="manuscript", folder="manuscript", title="Manuscript figures"
            ),
        ),
    ),
)
"""The lenvatinib model: its commands, see `pkpdsim.model`."""
