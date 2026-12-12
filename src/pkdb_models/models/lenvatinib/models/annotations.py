"""Annotations of the lenvatinib models: the model and its species.

The compartments are the shared ones of `pkpdsim.annotations`.
"""

from pkpdsim.annotations import compartments
from sbmlutils.metadata import (
    BQB,
)

__all__ = ["compartments", "model", "species"]

model = [
    # taxonomy
    (BQB.HAS_TAXON, "taxonomy/9606"),  # human
    (BQB.HAS_TAXON, "snomedct/337915000"),  # human
    # modelling approach
    (BQB.HAS_PROPERTY, "mamo/MAMO_0000046"),  # ordinary differential equation model
    # biological process explained by model (GO/NCIT)
    (BQB.HAS_PROPERTY, "NCIT:C95124"),  # lenvatinib
    (BQB.HAS_PROPERTY, "NCIT:C15299"),  # pharmacokinetics
]

species = {
    "lvn": [  # lenvatinib
        (BQB.IS, "pubchem.compound/9823820"),
        (BQB.IS, "CHEBI:85994"),
        (BQB.IS, "NCIT:C95124"),
        (BQB.IS, "inchikey/WOSKHXYHFSIKNG-UHFFFAOYSA-N"),
    ],
    "lvn_m2": [  # lenvatinib-M2
        (BQB.IS, "pubchem.compound/135566046"),
        (BQB.IS, "inchikey/XEZZOIWZFIDBIQ-UHFFFAOYSA-N"),
    ],
    "lvn_mx": [],
}
