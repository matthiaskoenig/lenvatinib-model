# Lenvatinib

Physiologically based pharmacokinetic (PBPK) model of the tyrosine kinase inhibitor lenvatinib on the PBPK library `pkpdsim.pbpk`: its oral absorption (the Weibull dissolution of the capsules with a lag time which food lengthens, or the oral solution, in the segmented intestine, with a fraction absorbed of 0.98), its distribution into the tissues (a fast exchange and a slow pool which gives the terminal half-life of about 37 hr), its hepatic metabolism to O-desmethyl lenvatinib (M2) by CYP3A4 and to the other metabolites by CYP3A4 (the N-oxide M3), aldehyde oxidase and non-enzymatic pathways, and the biliary and renal excretion of lenvatinib and its metabolites (the filtration of the unbound substance less a reabsorbed fraction). The model describes the effects of food, of hepatic and renal impairment, of the body weight and of the CYP3A4 inhibitor ketoconazole and the inducer rifampicin.

The model repository is [lenvatinib-model](https://github.com/matthiaskoenig/lenvatinib-model); its DOI is created with the first release.

## Structure

- `__init__.py`: the paths of the model and its model object `MODEL` with its release metadata and its adopted fits, which the commands below run (pkpdsim).
- `models/`: the model definition on the PBPK library `pkpdsim.pbpk` (`models/definition.py`: the substances lenvatinib, M2 and the other metabolites, the chemistry of the liver, the slow pool of the tissues, the routes with the Weibull dissolution of the capsule and the observers of the total radioactivity). `models/factory.py` builds it with the library and writes the comp model, the flattened whole-body model which is simulated, the ODEs, the figure and the COMBINE archive into `models/output/`; the fitted values are bootstrapped from the adopted fit of the hand-written model until the library model is refitted (`BOOTSTRAP_PK` of `models/definition.py`, `fits=()` of the model object).
- `experiments/`: the simulation experiments of the clinical studies (`studies/`, on the male build or on the female build of the studies of mostly women), the dose dependency (`misc/`) and the parameter scans of dose, food, Child-Pugh severity, renal function and hepatic CYP3A4 activity (`scans/`). The fit mappings are described with the vocabulary of `pkpdsim.metadata`.
- `fitting/`: the fit problem of the pharmacokinetics (`PK`), its parameters and the selection of the training, validation and outlier data.
- `sensitivity/`: the sensitivity analysis of the pharmacokinetics.
- `lenvatinib_pk.py`: the pharmacokinetic parameters of the scans, the non-compartmental analysis of `pkpdutils`.
- `tolerances.py`: the absolute tolerances of the integrator per state.
- `simulations.py`: the simulation experiments and their groups, `MODEL` runs them.
- `data/`: the data of the studies, a subset of the PK-DB studies (`data/collect_data.py`).
- `TODO.md`: the open issues of the model.

## Commands

```bash
# models, simulations
run_simulation pkdb_models.models.lenvatinib --action factory
run_simulation pkdb_models.models.lenvatinib --action list_experiments
run_simulation pkdb_models.models.lenvatinib --action simulate --experiments all
run_simulation pkdb_models.models.lenvatinib --action simulate --experiments all --uncertainty

# fits, adoption of a fit, reports of stored parameters, identifiability
run_fit pkdb_models.models.lenvatinib --subset=PK --runs=3 --cores=3 --method=DE
run_fit pkdb_models.models.lenvatinib --adopt PK_<fit id>
run_report pkdb_models.models.lenvatinib --subset=PK results/fit/PK_<fit id>/parameters.json
run_identifiability pkdb_models.models.lenvatinib --subset=PK results/fit/PK_<fit id>/parameters.json

# sensitivity analyses (sampling and chaos by default)
run_sensitivity pkdb_models.models.lenvatinib
```

The results are written into `results/` of the model.

## Adopted fits and uncertainty

The values of the fitted parameters come from the adopted fits of the model,
not from numbers in the code. `run_fit pkdb_models.models.lenvatinib --adopt <fit id>`
copies the record of a finished fit (its parameters, problem, profile
likelihood and Fisher information) into `models/output/fits/<fit id>/`, which is
tracked; the ids of the adopted fits are listed in `fits` of the model object
(`__init__.py`). The factory takes the fitted values and their uncertainty from
the records (`MODEL.fit_records()`) and writes the uncertainty into the SBML
(`distrib:uncertainty`). The model on the PBPK library has no adopted fit
yet (`fits=()`): its values are the values of the adopted fit of the
hand-written model, converted to the parameters of the library
(`models/definition.py`, `pbpk-verify/lenvatinib/tables.md`). `run_simulation ... --uncertainty` runs the
experiments over draws of these distributions and draws the simulations as the
median with a band of quantiles into `results/simulation_uncertainty`. A refit
is: fit, adopt, replace the id in `fits`, rebuild the model. See the
documentation of the repository on fitting (`docs/fitting.md`).
