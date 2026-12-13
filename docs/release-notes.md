# Release notes

## Release notes for lenvatinib-model 0.1.1

Made from pkdb_models f6de346392 with pkpdsim 0.67.0.

App: <https://matthiaskoenig.github.io/lenvatinib-model/lenvatinib_app.html>

This release corrects the figures of the simulation experiments and shows them with legends on the pages of the site. The model, its parameters and its fits are those of 0.1.0.

**The units of the axes of the figures.** In 0.1.0 the axes of the figures of the studies named their units, e.g. nM and µmol, without converting the data and the simulations into them, so the curves were drawn in the units they came in and simulations and data did not match. The axes convert the simulations and the data into their units.

**The figures on the site.** The pages Simulations and Fit show every figure as an interactive SVG with a legend of what it shows, the new page Manuscript figures shows the figures of the manuscript, the home page links the app instead of embedding it, and the links to the reports of the models on SBML4Humans work again.

**The manuscript figures of the tumour.** Figure 7 (differentiated thyroid cancer) is drawn in six rows and figure 8 (hepatocellular carcinoma) in five: figure 7 shows the largest and the smallest tumour of Hayato2018 in one panel, both figures place their legends off the data and share the axes of the SLD (-100 to 70 %) and of thyroglobulin (-100 to 200 %), and their captions follow the new panels.

**No paths of the machines.** The fit records name the remote of the repository they were fitted in instead of its directory, and the descriptions of the simulation experiments name their models and data relative to themselves, so the release names no directory of the machines it was fitted and built on.

The changes since 0.1.0.

### Core libraries

pkpdsim 0.66.0 → 0.67.0:

- **The engine is only permissive code.**
- The default app of a model, written by sbmlsim 0.78.0, embeds sbmlsim-web 0.15.0 and ends in the footer of the lab.
- **The form fields of the lobes explorer have an id and a name** (#401).
- **The body of the cardiovascular dashboard starts below its heading** (#401).
- The libsbml document stays bound while its model is read (`accumulating_states` and the tests of the proteins), which crashed a worker of the tests on windows (#400).

sbmlsim 0.75.2 → 0.79.2 (latest 5 of 20):

- The fit report names its paths relative to itself (#978).
- Hidden tooltips take no room (#978).
- The start of a fit is named, not located (#976).
- The provenance of a fit names the remote of its repository (#974).
- The JSON of an experiment names its paths relative to itself (#974).

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.66.0 | 0.67.0 |
| `sbmlsim` | 0.75.2 | 0.79.2 |
| `sbmlsim-core` | 0.86.0 | 0.87.0 |

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.66.0 | 0.67.0 |
| `sbmlsim` | 0.75.2 | 0.79.2 |
| `sbmlsim-core` | 0.86.0 | 0.87.0 |

</details>

### Data

No changes.

### Analysis

#### Models

- `lenvatinib_body.xml`: changed, with the same species, reactions and parameter values
- `lenvatinib_body_female.xml`: changed, with the same species, reactions and parameter values
- `lenvatinib_body_female_flat.xml`: changed, with the same species, reactions and parameter values
- `lenvatinib_body_flat.xml`: changed, with the same species, reactions and parameter values

#### Experiments

- Changed data: `Fig7Thyroid`
- Changed figures: `Backes2021`, `DoseDependencyExperiment`, `Dubbelman2015`, `Finn2021`, `Hong2015a`, `Ikeda2016`, `Kitano2022`, `Li2020a`, `Nakamichi2015`, `PMDA2015`, `Robinson2016`, `Shao2024`, `Shumaker2014a`, `Shumaker2015`, `Shumaker2015a`, `Tahara2017`, `Yamada2011`

#### Fits

No changes.

## Release notes for lenvatinib-model 0.1.0

Made from pkdb_models a68af39979 with pkpdsim 0.66.0.

App: <https://matthiaskoenig.github.io/lenvatinib-model/lenvatinib_app.html>

First release.

### Core libraries

- pkpdsim 0.66.0
- sbmlsim 0.75.2
- sbmlutils 0.23.0

### Libraries

First release, the versions of the libraries are locked in `uv.lock`.

### Data

Studies: `lenvatinib/Backes2021`, `lenvatinib/Dubbelman2015`, `lenvatinib/Finn2021`, `lenvatinib/Finn2024`, `lenvatinib/Hayato2018`, `lenvatinib/Hong2015a`, `lenvatinib/Ikeda2016`, `lenvatinib/Ikeda2017`, `lenvatinib/Kitano2022`, `lenvatinib/Li2020a`, `lenvatinib/NCT00784303`, `lenvatinib/NCT02702388`, `lenvatinib/Nakamichi2015`, `lenvatinib/PMDA2015`, `lenvatinib/Robinson2016`, `lenvatinib/Shao2024`, `lenvatinib/Shumaker2014a`, `lenvatinib/Shumaker2015`, `lenvatinib/Shumaker2015a`, `lenvatinib/Shumaker2020`, `lenvatinib/Tahara2017`, `lenvatinib/Tamai2017`, `lenvatinib/Yamada2011`, `lenvatinib/Yamashita2020`.

### Analysis

#### Models

- `lenvatinib_body.xml`: 18 species, 1 reaction, 329 parameters
- `lenvatinib_body_female.xml`: 18 species, 1 reaction, 335 parameters
- `lenvatinib_body_female_flat.xml`: 132 species, 235 reactions, 467 parameters
- `lenvatinib_body_flat.xml`: 132 species, 235 reactions, 461 parameters
- `lenvatinib_pd.xml`: 48 parameters

#### Experiments

Experiments: `Backes2021`, `DoseDependencyExperiment`, `Dubbelman2015`, `Fig2DoseDependency`, `Fig3BodyWeight`, `Fig4FoodEffect`, `Fig5Impairment`, `Fig6Interactions`, `Fig7Thyroid`, `Fig8Hcc`, `Finn2021`, `Finn2024`, `Hayato2018`, `Hong2015a`, `Ikeda2016`, `Ikeda2017`, `Kitano2022`, `LenvatinibParameterScan`, `Li2020a`, `NCT00784303`, `NCT02702388`, `Nakamichi2015`, `PKParametersExperiment`, `PMDA2015`, `Robinson2016`, `Shao2024`, `Shumaker2014a`, `Shumaker2015`, `Shumaker2015a`, `Tahara2017`, `Yamada2011`, `Yamashita2020`.

#### Fits

- `PD`: `PD_20261212_160353__c7ab1`
- `PK`: `PK_20261212_052405__8a168`
- `TUMOR`: `TUMOR_20261212_054625__c7ce7`

