[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25137712.svg)](https://doi.org/10.5281/zenodo.25137712)
[![GitHub Action](https://github.com/matthiaskoenig/lenvatinib-model/actions/workflows/python.yml/badge.svg)](https://github.com/matthiaskoenig/lenvatinib-model/actions/workflows/python.yml)
[![GitHub Action](https://github.com/matthiaskoenig/lenvatinib-model/actions/workflows/docker.yml/badge.svg)](https://github.com/matthiaskoenig/lenvatinib-model/actions/workflows/docker.yml)

# Lenvatinib Model
This repository (https://github.com/matthiaskoenig/lenvatinib-model) provides the lenvatinib physiologically based pharmacokinetic/pharmacodynamic (PBPK/PD) model: the oral absorption of lenvatinib and the effect of food, its distribution into the tissues, its hepatic metabolism by CYP3A4, aldehyde oxidase and non-enzymatic pathways to its metabolites, the biliary and renal excretion of lenvatinib and its metabolites, the effects of hepatic and renal impairment, of the body weight and of CYP3A4 inhibition and induction, and the changes of the exposure in patients with cancer. The pharmacodynamics describe the inhibition of the receptor tyrosine kinases by the unbound lenvatinib, which drives the circulating biomarkers VEGF, ANG2, FGF19 and FGF23 and the tumour, with the sum of the longest diameters, the thyroglobulin, the objective response and the progression-free survival in differentiated thyroid cancer and hepatocellular carcinoma.

The model is built with the PBPK library `pkpdsim.pbpk` of
[pkpdsim](https://matthiaskoenig.github.io/pkpdsim/) from the definition
`models/definition.py` of the model folder. It is distributed in
[SBML](http://sbml.org) format available from [`lenvatinib_body_flat.xml`](./models/lenvatinib_body_flat.xml) with
corresponding [model equations](./models/lenvatinib_body_flat.md) and [antimony](./models/lenvatinib_body_flat.ant).

The COMBINE archive is available from [`lenvatinib_model.omex`](./lenvatinib_model.omex).

The figure of the model, [`lenvatinib_body.svg`](./models/lenvatinib_body.svg), shows its organs, the routes of
the doses, lenvatinib and its metabolites with their distribution and the processes of the liver, the kidney
and the intestine; the PBPK library draws it from the definition.

![model figure](./models/lenvatinib_body.svg)

### Models
* **whole-body** comp model [`lenvatinib_body.xml`](./models/lenvatinib_body.xml): one submodel per organ and the PD component, the build of the reference man; the flattened model [`lenvatinib_body_flat.xml`](./models/lenvatinib_body_flat.xml) is the one which is simulated.
* **whole-body female** comp model [`lenvatinib_body_female.xml`](./models/lenvatinib_body_female.xml): the same model built with the physiology of the reference woman, which the studies of women simulate; the flattened model [`lenvatinib_body_female_flat.xml`](./models/lenvatinib_body_female_flat.xml) with its [model equations](./models/lenvatinib_body_female_flat.md) and [antimony](./models/lenvatinib_body_female_flat.ant).
* **PD** model [`lenvatinib_pd.xml`](./models/lenvatinib_pd.xml): the PD component on its own (the biomarkers and the tumour), driven by the unbound lenvatinib, with its [model equations](./models/lenvatinib_pd.md).

## How to cite

> Bedón, S., Myshkina, M. & König, M. (2026).
> *Physiologically based pharmacokinetic/pharmacodynamic (PBPK/PD) model of lenvatinib.*   
> Zenodo. [https://doi.org/10.5281/zenodo.25137712](https://doi.org/10.5281/zenodo.25137712)

## License

* Source Code: [MIT](https://opensource.org/license/MIT)
* Documentation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
* Models: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

This program is distributed in the hope that it will be useful, but WITHOUT ANY
WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A
PARTICULAR PURPOSE.


## Run simulations
### python
Clone the repository 
```bash
git clone https://github.com/matthiaskoenig/lenvatinib-model.git
cd lenvatinib-model
```

#### uv
Run the complete analysis with uv (https://docs.astral.sh/uv/getting-started/installation/):
```bash
uv run run_simulation pkdb_models.models.lenvatinib -a all -r results
```

#### pip
If you use pip install the package via
```bash
pip install -e .
```
Run the complete analysis in the environment via:
```bash
run_simulation pkdb_models.models.lenvatinib -a all -r results
```

### docker
Simulations can also be run within a docker container:

```bash
docker run -v "${PWD}/results:/results" -it matthiaskoenig/lenvatinib:latest /bin/bash
```

Run the complete analysis:
```bash
uv run run_simulation pkdb_models.models.lenvatinib -a all -r /results
```
The results are written into the mounted `/results` folder on the host.

In case of permission issues with the mounted folder, adjust ownership and access rights with:
```bash
sudo chown $(id -u):$(id -g) -R "${PWD}/results"
sudo chmod 775 "${PWD}/results"
```

## Funding
Mariia Myshkina was supported by the Federal Ministry of Education and Research (BMBF, Germany) within ATLAS by grant number 031L0304B and by the German Research Foundation (DFG) within Priority Programme SPP 2311 by grant number 465194077 (Subproject SimLivA).
Matthias König was supported by the Federal Ministry of Research, Technology and Space (BMFTR, Germany) within ATLAS by grant number 031L0304B and by the German Research Foundation (DFG) within the Research Unit Program FOR 5151 QuaLiPerF (Quantifying Liver Perfusion-Function Relationship in Complex Resection - A Systems Medicine Approach) by grant number 436883643 and by grant number 465194077 (Priority Programme SPP 2311, Subproject SimLivA). This work was supported by the BMBF-funded de.NBI Cloud within the German Network for Bioinformatics Infrastructure (de.NBI) (031A537B, 031A533A, 031A538A, 031A533B, 031A535A, 031A537C, 031A534A, 031A532B).

© 2026 Matthias König, [Systems Medicine of the Liver](https://livermetabolism.com)
