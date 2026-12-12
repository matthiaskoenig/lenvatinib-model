"""The pipeline of the lenvatinib model: its complete analysis from the adopted fit.

`run_pipeline pkdb_models.models.lenvatinib` runs the steps side by side, each a
command of pkpdsim in a process of its own, and writes the output of every
step, its time, its CPU time and its peak memory into a folder of the run below
`results/pipeline/` (`pkpdsim.pipeline`):

    run_pipeline pkdb_models.models.lenvatinib --list
    run_pipeline pkdb_models.models.lenvatinib
    run_pipeline pkdb_models.models.lenvatinib --cores 12 --skip uncertainty,vpc
    run_pipeline pkdb_models.models.lenvatinib --from credibility -r /tmp/lenvatinib
    run_pipeline pkdb_models.models.lenvatinib --jobs 1

The analysis starts from the adopted fit (`fits` of the model object) and the
SBML the factory built from it:

1. the simulation experiments, the figures of the manuscript included,
2. the experiments over 100 draws of the fitted parameters (the bands),
3. the sensitivity analyses (`sensitivity/sensitivity_analysis.py`, the Latin
   hypercube and the polynomial chaos expansion over the control and the three
   Child-Pugh classes),
4. the assessment of the contexts of use over 128 draws of the fitted
   parameters (`credibility.py`),
5. the visual predictive check with the variability of the subjects,
6. the factory rebuilds the models into the results and compares them with the
   ones of the package,
7. the fit problem as PEtab v2 (`run_petab`): the training problem, the data
   the fit optimizes, and the validation problem, the validation data at the
   values of the adopted fit, each with a README of what it holds, what it
   leaves out and what PEtab does not express, into
   `results/petab/PK/training` and `.../validation`.

The refits of the PK and the PD problem are no step: every fit runs on the
cluster hu-hpc as one job of its own (`run_fit --slurm`,
`docs/development.md#hpc`), never on the machine of a pipeline. `REFITS` is the
recipe of the adopted fits, which reproduces the adopted records: the PK and
the PD one run of least squares from the start of the adopted run (`--start`,
the `x0` of its `optimization_result.json` without the noise parameters, which
start from their error models, written as `fitting/start_PK.json` and
`fitting/start_PD.json`), the tumour 12 runs from
samples of the bounds, seed 1, the profile likelihood and the Fisher
information:

    run_fit pkdb_models.models.lenvatinib --slurm --subset PK \
        --start pkdb_models/models/lenvatinib/fitting/start_PK.json \
        --runs 1 --seed 1
    run_fit pkdb_models.models.lenvatinib --slurm --subset PD \
        --start pkdb_models/models/lenvatinib/fitting/start_PD.json \
        --runs 1 --seed 2
    run_fit pkdb_models.models.lenvatinib --slurm --subset TUMOR --runs 12 --seed 1

The PD is fitted on the adopted PK, the tumour on the adopted PK and PD. Adopting a refit is a decision of the
modeller (`run_fit --adopt`, then `fits` of the model object and the factory).

Every step writes below `{results}` (the results of the model, `-r` moves them)
and reads only the package (the adopted fit and the SBML), so no step runs
`after` another and the steps run side by side, the longest first, each on the
cores it is given (`cores`, `{cores}` of its arguments and the CPUs its
processes see) within the cores of the run (`--cores`, every CPU available by
default): the points of a sensitivity design run in pools of `{cores}`
processes, the experiments in the pool of the model (a worker per four
experiments, at most the cores of the step; a pool of every CPU is slower for
them, since an experiment runs serially in its worker), and the assessment of
the credibility in a pool of the cores of the step. The cores and the memory
are the ones of the steps of the HCTZ pipeline, whose commands and pools are
the same, scaled to this model: its 6 experiments against the 28 of HCTZ, its
two fit problems of 13 parameters against two, and the 20384 points of its
sensitivity designs against the 12192 of HCTZ, whose step gets 8 cores here.
The memory is the peak of the processes of a step rounded up (`peak_rss_gb` of
the steps side by side on 20 cores, 2026-12-07: the run over the draws 11.7 to
12.5 GB, every other step 1.6 GB or less; the run over the draws with the
figures of the manuscript 21.0 GB on 4 workers, 2026-12-09), and the steps used
0.8 to 6.3 of the cores they are given, so a run of the whole pipeline took 5 m
36 s to 8 m 00 s of the 15 m 24 s to 22 m 22 s its steps cost alone (two runs
of the eight steps, the refits included, which were steps then, the second on
pkpdsim 0.63.0; not measured again without the refits); `--jobs 1` runs one
step at a time.

"""

from pathlib import Path

from pkpdsim.pipeline import Pipeline, Step

#: the starts of the refits of the PK and the PD, the `x0` of the adopted runs;
#: absolute paths, so the command of a refit runs from any working directory
START_PK = str(Path(__file__).parent / "fitting" / "start_PK.json")
START_PD = str(Path(__file__).parent / "fitting" / "start_PD.json")

#: the refits with the recipes of the adopted fits, the options of `run_fit` by
#: fit problem, which runs on hu-hpc as a job of its own and is no step
REFITS: dict[str, tuple[str, ...]] = {
    "PK": ("--start", START_PK, "--runs", "1", "--seed", "1"),
    "PD": ("--start", START_PD, "--runs", "1", "--seed", "2"),
    "TUMOR": ("--runs", "12", "--seed", "1"),
}

PIPELINE = Pipeline(
    description="The complete analysis of the lenvatinib model from its adopted fit.",
    steps=(
        Step(
            "sensitivity",
            "run_sensitivity",
            ("--workers", "{cores}", "-o", "{results}/sensitivity"),
            description="the sampling and chaos sensitivity analyses",
            cores=8,
            memory_gb=1,
        ),
        Step(
            "vpc",
            "run_credibility",
            (
                "--variability",
                "--no-verification",
                "-o",
                "{results}/credibility_variability",
            ),
            description="the visual predictive check with the variability, "
            "verified by the step credibility",
            cores=6,
            memory_gb=1,
        ),
        Step(
            "uncertainty",
            "run_simulation",
            (
                "--action",
                "simulate",
                "--experiments",
                "all",
                "--uncertainty",
                "-r",
                "{results}",
            ),
            description="the experiments over 100 draws of the fitted parameters",
            cores=4,
            memory_gb=22,
        ),
        Step(
            "credibility",
            "run_credibility",
            ("--uncertainty", "-o", "{results}/credibility"),
            description="the contexts of use over 128 draws of the fitted parameters",
            cores=4,
            memory_gb=1,
        ),
        Step(
            "simulate",
            "run_simulation",
            (
                "--action",
                "simulate",
                "--experiments",
                "all",
                "-r",
                "{results}",
            ),
            description="the simulation experiments",
            cores=2,
            memory_gb=2,
        ),
        Step(
            "factory",
            "run_simulation",
            ("--action", "factory", "--rebuild", "-r", "{results}"),
            description="the factory rebuilds the models of the package",
            cores=1,
            memory_gb=1,
        ),
        Step(
            "petab",
            "run_petab",
            ("-o", "{results}/petab"),
            description="the training and the validation problem of the fit "
            "as PEtab v2",
            cores=1,
            memory_gb=1,
        ),
    ),
)
