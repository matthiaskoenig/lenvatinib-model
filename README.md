[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25137712.svg)](https://doi.org/10.5281/zenodo.25137712)
[![Release](https://img.shields.io/github/v/release/matthiaskoenig/lenvatinib-model)](https://github.com/matthiaskoenig/lenvatinib-model/releases)
[![Documentation](https://github.com/matthiaskoenig/lenvatinib-model/actions/workflows/docs.yml/badge.svg)](https://matthiaskoenig.github.io/lenvatinib-model/)
[![CI](https://github.com/matthiaskoenig/lenvatinib-model/actions/workflows/ci.yml/badge.svg)](https://github.com/matthiaskoenig/lenvatinib-model/actions/workflows/ci.yml)
[![Docker](https://img.shields.io/docker/v/matthiaskoenig/lenvatinib?sort=semver&label=docker)](https://hub.docker.com/r/matthiaskoenig/lenvatinib)
[![Python](https://img.shields.io/badge/python-3.14%20%7C%203.15-blue)](https://www.python.org)
[![Code license: MIT](https://img.shields.io/badge/code%20license-MIT-blue)](https://opensource.org/license/MIT)
[![Model license: CC BY-SA 4.0](https://img.shields.io/badge/model%20license-CC%20BY--SA%204.0-lightgrey)](https://creativecommons.org/licenses/by-sa/4.0/)

# Physiologically based pharmacokinetic/pharmacodynamic (PBPK/PD) model of lenvatinib

This repository provides the lenvatinib physiologically based pharmacokinetic/pharmacodynamic (PBPK/PD) model: its oral absorption and the effect of food, its distribution into the tissues, its hepatic metabolism by CYP3A4, aldehyde oxidase and non-enzymatic pathways, the biliary and renal excretion of lenvatinib and its metabolites, the changes of the exposure in patients with cancer, the circulating biomarkers VEGF, ANG2, FGF19 and FGF23, and the tumour response, thyroglobulin and progression-free survival in differentiated thyroid cancer and hepatocellular carcinoma.

Open the app of the model in your browser, every simulation runs there: <https://matthiaskoenig.github.io/lenvatinib-model/lenvatinib_app.html> (one file, also [`models/lenvatinib_app.html`](models/lenvatinib_app.html))

Documentation: <https://matthiaskoenig.github.io/lenvatinib-model/>

Credibility of the model for its contexts of use: [https://matthiaskoenig.github.io/lenvatinib-model/credibility.html](https://matthiaskoenig.github.io/lenvatinib-model/credibility.html)

## Model

![lenvatinib_body_body](models/lenvatinib_body_body.svg)

![lenvatinib_body](models/lenvatinib_body.svg)

## Quick start

```bash
git clone https://github.com/matthiaskoenig/lenvatinib-model.git && cd lenvatinib-model
uv sync
uv run python -m sbmlsim.run simulate specs/simulate.json --out results/simulate
```

All analyses of the release in one workflow of [simrun](https://github.com/matthiaskoenig/simrun) on this machine (Linux), see [Running the model](https://matthiaskoenig.github.io/lenvatinib-model/running.html#simrun):

```bash
uv run --group simrun simrun submit specs/analysis.yaml --source model=. --local
```

## How to cite

> Bedón, S., Myshkina, M. & König, M. (2026). *Physiologically based pharmacokinetic/pharmacodynamic (PBPK/PD) model of lenvatinib*. Zenodo. https://doi.org/10.5281/zenodo.25137712

## License

* Source Code: [MIT](https://opensource.org/license/MIT)
* Documentation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
* Models: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

&copy; 2026 Shelee Bedón, Mariia Myshkina and Matthias König
