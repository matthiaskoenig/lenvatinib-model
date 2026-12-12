"""Figure 1 of the manuscript: the lenvatinib model, its scope in the whole body.

A: the whole-body PBPK model of lenvatinib (interactive): the organs of the
reference individual (lung, heart, brain, liver, kidney, stomach, small and
large intestine, pancreas, spleen, gonads, adipose tissue, bone, muscle and
skin) connected by the arterial and venous blood, with
lenvatinib, its metabolite M2 (O-desmethyl lenvatinib) and its other
metabolites in every organ. A click on an organ shows what the model reads
there; the pointer over a process shows its equation. B: the schematic of the
model: the intravenous and oral doses of lenvatinib (tablet with a Weibull
dissolution, solution) and its absorption along the 12 segments of the
intestine, its binding to albumin in plasma and its distribution into the
tissues (Kp, a slow pool of lenvatinib in brain, heart, skin, adipose tissue,
gonads, bone and muscle), its metabolism in the liver by
CYP3A4 to M2 and the other metabolites, the biliary excretion of the
metabolites into the feces, the renal filtration with reabsorption into the
urine, and the PD component, which reads the unbound lenvatinib of the venous
blood: the inhibition of the receptor kinases (one potency, the IC50 of VEGFR2), which drives the
serum biomarkers VEGF, ANG2, FGF19 and FGF23 and, in differentiated thyroid
cancer, the tumour (its sensitive, resistant and dead pools), its size (the
sum of the target lesion diameters) and thyroglobulin. The model has a male
and a female build of the reference individuals, with the impairment of the
renal function and of the liver (Child-Pugh), and its fitted parameters carry
their uncertainty from the adopted fits (log-normal error model).
"""

#: the interactive snippets of the factory which the figure shows, in
#: `models/output/models` of the model: the anatomy, then the schematic
SNIPPETS: tuple[str, ...] = ("lenvatinib_body_body.html", "lenvatinib_body.html")
