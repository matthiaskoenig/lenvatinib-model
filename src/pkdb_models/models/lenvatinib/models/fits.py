"""The fitted parameters of the lenvatinib model, from the record of its adopted fit.

The value of a fitted parameter, its uncertainty and the provenance of both come
from the record of its fit in `models/output/fits` (`MODEL.adopted_fits()`), see
`sbmlsim.fit.records.AdoptedRecords`; the factory takes them with
`FITS.parameter(pid, unit=...)`.
"""

from pkdb_models.models.lenvatinib import MODEL

FITS = MODEL.fit_records()
