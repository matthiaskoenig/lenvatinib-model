# Release notes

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

