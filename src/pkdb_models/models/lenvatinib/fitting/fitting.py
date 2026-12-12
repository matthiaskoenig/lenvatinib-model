"""Lenvatinib parameter fitting.

The fit problems of the lenvatinib model: which fit mapping collections enter a
fit and which parameters are adjusted, see `FIT_DEFINITIONS`. The commands
`run_fit`, `run_report` and `run_identifiability` of pkpdsim run them with the
package of the model, a fit is followed by the identifiability analysis of its
parameters (`--no-identifiability` skips it):

    run_fit pkdb_models.models.lenvatinib --subset=PK --runs=3 --cores=3 --seed=1234 --method=DE

The identifiability analysis is the profile likelihood of every fitted
parameter around the best parameter set and the Fisher information of the same
set, which end up in the identifiability section of the report of the fit.

The results, figures and the HTML report are written into the fit folder of the
model (`MODEL.fit_dir`), unless `--output_dir` is given. The identifiability of
parameters which were fitted earlier is analysed without fitting again with the
`run_identifiability` command, a report of stored parameters is created with
the `run_report` command:

    run_identifiability pkdb_models.models.lenvatinib --subset=PK results/fit/PK_<fit id>/parameters.json
    run_report pkdb_models.models.lenvatinib --subset=PK results/fit/PK_<fit id>/parameters.json
"""

from dataclasses import replace

from pkpdsim.fit import default_fit_settings
from sbmlsim.fit.cli import FitDefinition
from sbmlsim.fit.error_model import ErrorModel
from sbmlsim.fit.options import ObjectiveType

from pkdb_models.models.lenvatinib import DATA_PATHS, LENVATINIB_PATH
from pkdb_models.models.lenvatinib.fitting.mapping_collections import (
    f_collections_pd,
    f_collections_pk,
    f_collections_tumor,
)
from pkdb_models.models.lenvatinib.fitting.parameters import (
    parameters_pd,
    parameters_pk,
    parameters_tumor,
)
from pkdb_models.models.lenvatinib.tolerances import absolute_tolerance

#: settings of the fits, stored with the result and read back by the report;
#: the species get a tolerance of their own scale, the plasma concentrations
#: of the terminal phase are about 1e-6 mM (M2 about 1e-9 mM), see
#: `tolerances`. Every fit of the model is the likelihood under the log-normal
#: error model (sbmlsim#921): the SD of the data is the known part of the
#: noise, a noise `s_g` per observed quantity (`sigma_s__<yid>`) is estimated
#: with the parameters. The data of every fit are positive, the
#: pharmacokinetics but for the predose zeros, which the error model leaves
#: out, and the biomarkers, the tumour size and thyroglobulin as their ratio
#: to the baseline.
FIT_SETTINGS = replace(
    default_fit_settings(absolute_tolerance=absolute_tolerance(1e-6, drug=1e-13)),
    objective=ObjectiveType.LIKELIHOOD,
    error_model=ErrorModel(kind="log", on_nonpositive="exclude"),
)

#: the fit problems of the lenvatinib model, the keys are the `--subset` argument
FIT_DEFINITIONS: dict[str, FitDefinition] = {
    # the pharmacokinetics of lenvatinib and its metabolites
    "PK": FitDefinition(
        mapping_collections=f_collections_pk,
        parameters=parameters_pk,
        base_path=LENVATINIB_PATH,
        data_path=DATA_PATHS,
        settings=FIT_SETTINGS,
    ),
    # the serum biomarkers of the PD component, on the adopted PK
    "PD": FitDefinition(
        mapping_collections=f_collections_pd,
        parameters=parameters_pd,
        base_path=LENVATINIB_PATH,
        data_path=DATA_PATHS,
        settings=FIT_SETTINGS,
    ),
    # the thyroid tumour and thyroglobulin, on the adopted PK and PD
    "TUMOR": FitDefinition(
        mapping_collections=f_collections_tumor,
        parameters=parameters_tumor,
        base_path=LENVATINIB_PATH,
        data_path=DATA_PATHS,
        settings=FIT_SETTINGS,
    ),
}
