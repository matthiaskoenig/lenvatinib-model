# Model for the serum biomarkers of lenvatinib.

Model `PD`, SBML Level 3 Version 2, read from lenvatinib\_pd.xml, written by sbmlsim-core 0.86.0.

Model for the effects on serum biomarkers of lenvatinib

Lenvatinib is a multikinase inhibitor targeting VEGFR1-3, FGFR1-4, PDGFR-alpha, RET, and KIT. The serum biomarkers VEGF, ANG2, FGF19, and FGF23 are considered in this model to characterize the pharmacodynamic response to lenvatinib, as changes in their circulating concentrations have been reported during treatment (Finn2021). The unbound lenvatinib concentration in venous plasma (Cve\_free\_lvn) is used to describe the inhibition of the receptor kinases, with one potency for all receptors (the IC50 of VEGFR2, the main target):

I\_lvn = Cve\_free\_lvn / (Cve\_free\_lvn + IC50\_lvn)

The IC50 of FGFR1 and FGFR4 in the kinase assays are above the unbound lenvatinib of the patients, where the data determine only the ratio of the maximal effect to the IC50, so all biomarkers share the one potency and differ in the direction, the size and the rate of their response.

VEGF is represented by an indirect-response model. Lenvatinib is assumed to reduce VEGF elimination through VEGFR2-related processes, resulting in increased circulating VEGF. This represents a modeling hypothesis. The VEGF concentration relative to baseline (VEGF\_ratio) follows:

dVEGF\_ratio/dt = kout\_VEGF \* (1 - (1 - Emax\_VEGF \* I\_lvn) \* VEGF\_ratio)

The serum VEGF concentration is calculated as:

VEGF = VEGF\_ref \* VEGF\_ratio

ANG2 is an endothelial-derived ligand of TIE2 (Fiedler2004). VEGF has been shown to increase ANG2 expression in endothelial cells (Oh1999). Therefore, the model assumes that inhibition of VEGF signalling by lenvatinib indirectly reduces ANG2 production.

ANG2 is represented by an indirect-response model with inhibited production. The ANG2 concentration relative to baseline (ANG2\_ratio) follows:

dANG2\_ratio/dt = kout\_ANG2 \* (1 - Emax\_ANG2 \* I\_lvn - ANG2\_ratio)

The serum ANG2 concentration is calculated as:

ANG2 = ANG2\_ref \* ANG2\_ratio

This is a simplified modelling assumption. The specific contribution of VEGFR2 inhibition to circulating ANG2 changes has not been established. Tumour response and hypoxia, which also change ANG2, are not modelled.

FGF19 and FGF23 are hormones that regulate their own physiological pathways through FGF receptors. They are not direct targets of lenvatinib; instead, lenvatinib inhibits their receptors (Finn2021).

FGF19 regulates liver bile acid synthesis through FGFR4, while FGF23 regulates renal phosphate reabsorption through FGFR1. The model assumes that receptor inhibition interrupts their feedback regulation and increases hormone production:

dFGF19\_ratio/dt = kout\_FGF19 \* (1 + Emax\_FGF19 \* I\_lvn - FGF19\_ratio)

FGF19 = FGF19\_ref \* FGF19\_ratio

dFGF23\_ratio/dt = kout\_FGF23 \* (1 + Emax\_FGF23 \* I\_lvn - FGF23\_ratio)

FGF23 = FGF23\_ref \* FGF23\_ratio

These are simplified modelling assumptions. Tumour-derived FGF19, bile acid concentrations and the phosphate regulation are not modelled.

Thyroid tumour and thyroglobulin

The tumour of differentiated thyroid cancer (SELECT, Robinson2016, Tahara2017) is described by its volume relative to the baseline, in three pools: the viable tumour which is sensitive to lenvatinib (Vs), the viable tumour which is resistant to it (Vr, the fraction f\_res\_tumor of the baseline) and the dead tumour tissue (D) which the kill forms and which is cleared slowly. The antiangiogenic effect, the inhibition of VEGFR2 (I\_lvn), kills the sensitive tumour and slows the growth of the resistant one:

dVs/dt = kg\_tumor \* Vs - kd\_tumor \* I\_lvn \* Vs

dVr/dt = kg\_tumor \* (1 - Emax\_growth\_tumor \* I\_lvn) \* Vr

dD/dt = kd\_tumor \* I\_lvn \* Vs - k\_clear\_tumor \* D

The sum of the target lesion diameters (SLD, RECIST 1.1) reads the whole tumour tissue, viable and dead, of lesions which shrink alike in every direction, so its ratio to the baseline is the cube root of the volume ratio:

SLD\_ratio = (Vs + Vr + D)^(1/3) SLDv\_ratio = (Vs + Vr)^(1/3) (the viable lesion of mRECIST)

Thyroglobulin (Tg) is made by the viable thyroid tumour cells, so its production follows the viable volume, and it is cleared from the serum with its half-life:

dTg\_ratio/dt = kout\_Tg \* (Vs + Vr - Tg\_ratio)

The serum Tg thus falls fast and stays at the resistant rest, while the SLD falls slowly as the dead tissue clears. Without lenvatinib the tumour grows and Tg rises (placebo). The pools are dimensionless (1 at the baseline); the model gives no absolute volume or Tg concentration.

The content of this model has been carefully created in a manual research effort.

Terms of use

Copyright © 2026 Matthias König.

This work is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License.

Redistribution and use of any part of this model, with or without modification, are permitted provided that the following conditions are met:

Redistributions of this SBML file must retain the above copyright notice, this list of conditions and the following disclaimer.

Redistributions in a different form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

This model is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## Units

| Time | Substance | Extent | Volume | Area | Length |
| --- | --- | --- | --- | --- | --- |
| min | mmol | mmol | l | m<sup>2</sup> | m |

## Parameters

| Symbol | Id | Name | Value | Unit | Constant |
| --- | --- | --- | --- | --- | :---: |
| $\mathrm{Cve}_{\mathrm{free\_lvn}}$ | `Cve_free_lvn` | lenvatinib free concentration (venous blood) | $0$ | mmol/l |  |
| $\mathrm{IC50}_{\mathrm{lvn}}$ | `IC50_lvn` | IC50 lenvatinib | $4 \times 10^{-6}$ | mmol/l | ✓ |
| $I_{\mathrm{lvn}}$ | `I_lvn` | inhibition of the receptor kinases |  | \- |  |
| $\mathrm{VEGF}_{\mathrm{ref}}$ | `VEGF_ref` | VEGF reference | $270$ | ng/l | ✓ |
| $\mathrm{Emax}_{\mathrm{VEGF}}$ | `Emax_VEGF` | relative maximal effect VEGF (magnitude) | $0.732302434726923$ | \- | ✓ |
| $\mathrm{kout}_{\mathrm{VEGF}}$ | `kout_VEGF` | elimination rate constant VEGF | $0.000481352208722184$ | 1/min | ✓ |
| $\mathrm{VEGF}$ | `VEGF` | VEGF |  | ng/l |  |
| $\mathrm{VEGF}_{\mathrm{ratio}}$ | `VEGF_ratio` | VEGF ratio | $1$ | \- |  |
| $\mathrm{VEGF}_{\mathrm{change}}$ | `VEGF_change` | VEGF change |  | ng/l |  |
| $\mathrm{VEGF}_{\mathrm{relchange}}$ | `VEGF_relchange` | VEGF relative change |  | \- |  |
| $\mathrm{ANG2}_{\mathrm{ref}}$ | `ANG2_ref` | ANG2 reference | $4800$ | ng/l | ✓ |
| $\mathrm{Emax}_{\mathrm{ANG2}}$ | `Emax_ANG2` | relative maximal effect ANG2 (magnitude) | $0.802811451396302$ | \- | ✓ |
| $\mathrm{kout}_{\mathrm{ANG2}}$ | `kout_ANG2` | elimination rate constant ANG2 | $0.000481352208722184$ | 1/min | ✓ |
| $\mathrm{ANG}_{2}$ | `ANG2` | ANG2 |  | ng/l |  |
| $\mathrm{ANG2}_{\mathrm{ratio}}$ | `ANG2_ratio` | ANG2 ratio | $1$ | \- |  |
| $\mathrm{ANG2}_{\mathrm{change}}$ | `ANG2_change` | ANG2 change |  | ng/l |  |
| $\mathrm{ANG2}_{\mathrm{relchange}}$ | `ANG2_relchange` | ANG2 relative change |  | \- |  |
| $\mathrm{FGF19}_{\mathrm{ref}}$ | `FGF19_ref` | FGF19 reference | $250$ | ng/l | ✓ |
| $\mathrm{Emax}_{\mathrm{FGF19}}$ | `Emax_FGF19` | relative maximal effect FGF19 (magnitude) | $0.893546270673896$ | \- | ✓ |
| $\mathrm{kout}_{\mathrm{FGF19}}$ | `kout_FGF19` | elimination rate constant FGF19 | $2.82273647842106 \times 10^{-5}$ | 1/min | ✓ |
| $\mathrm{FGF}_{19}$ | `FGF19` | FGF19 |  | ng/l |  |
| $\mathrm{FGF19}_{\mathrm{ratio}}$ | `FGF19_ratio` | FGF19 ratio | $1$ | \- |  |
| $\mathrm{FGF19}_{\mathrm{change}}$ | `FGF19_change` | FGF19 change |  | ng/l |  |
| $\mathrm{FGF19}_{\mathrm{relchange}}$ | `FGF19_relchange` | FGF19 relative change |  | \- |  |
| $\mathrm{FGF23}_{\mathrm{ref}}$ | `FGF23_ref` | FGF23 reference | $60$ | ng/l | ✓ |
| $\mathrm{Emax}_{\mathrm{FGF23}}$ | `Emax_FGF23` | relative maximal effect FGF23 (magnitude) | $0.679076409666116$ | \- | ✓ |
| $\mathrm{kout}_{\mathrm{FGF23}}$ | `kout_FGF23` | elimination rate constant FGF23 | $3.48883125404018 \times 10^{-5}$ | 1/min | ✓ |
| $\mathrm{FGF}_{23}$ | `FGF23` | FGF23 |  | ng/l |  |
| $\mathrm{FGF23}_{\mathrm{ratio}}$ | `FGF23_ratio` | FGF23 ratio | $1$ | \- |  |
| $\mathrm{FGF23}_{\mathrm{change}}$ | `FGF23_change` | FGF23 change |  | ng/l |  |
| $\mathrm{FGF23}_{\mathrm{relchange}}$ | `FGF23_relchange` | FGF23 relative change |  | \- |  |
| $\mathrm{kg}_{\mathrm{tumor}}$ | `kg_tumor` | growth rate constant thyroid tumour | $1.9958180572443 \times 10^{-6}$ | 1/min | ✓ |
| $\mathrm{kd}_{\mathrm{tumor}}$ | `kd_tumor` | maximal kill rate constant sensitive thyroid tumour | $0.000286510906473574$ | 1/min | ✓ |
| $f_{\mathrm{res\_tumor}}$ | `f_res_tumor` | resistant fraction of the thyroid tumour at baseline | $0.353233244593858$ | \- | ✓ |
| $\mathrm{Emax}_{\mathrm{growth\_tumor}}$ | `Emax_growth_tumor` | maximal inhibition of the growth of the resistant thyroid tumour | $3.34019542124883$ | \- | ✓ |
| $k_{\mathrm{clear\_tumor}}$ | `k_clear_tumor` | clearance rate constant dead thyroid tumour tissue | $2.26434506495311 \times 10^{-5}$ | 1/min | ✓ |
| $\mathrm{kout}_{\mathrm{Tg}}$ | `kout_Tg` | elimination rate constant thyroglobulin | $0.000177730046297422$ | 1/min | ✓ |
| $\mathrm{Vs}_{\mathrm{tumor}}$ | `Vs_tumor` | viable sensitive thyroid tumour (relative volume) | $\mathrm{NaN}$ | \- |  |
| $\mathrm{Vr}_{\mathrm{tumor}}$ | `Vr_tumor` | viable resistant thyroid tumour (relative volume) | $\mathrm{NaN}$ | \- |  |
| $D_{\mathrm{tumor}}$ | `D_tumor` | dead thyroid tumour tissue (relative volume) | $0$ | \- |  |
| $V_{\mathrm{viable\_tumor}}$ | `V_viable_tumor` | viable thyroid tumour (relative volume) |  | \- |  |
| $V_{\mathrm{tumor}}$ | `V_tumor` | thyroid tumour (relative volume) |  | \- |  |
| $\mathrm{SLD}_{\mathrm{ratio}}$ | `SLD_ratio` | sum of target lesion diameters ratio |  | \- |  |
| $\mathrm{SLD}_{\mathrm{relchange}}$ | `SLD_relchange` | sum of target lesion diameters relative change |  | \- |  |
| $\mathrm{SLDv}_{\mathrm{ratio}}$ | `SLDv_ratio` | sum of viable target lesion diameters ratio |  | \- |  |
| $\mathrm{SLDv}_{\mathrm{relchange}}$ | `SLDv_relchange` | sum of viable target lesion diameters relative change |  | \- |  |
| $\mathrm{Tg}_{\mathrm{ratio}}$ | `Tg_ratio` | thyroglobulin ratio | $1$ | \- |  |
| $\mathrm{Tg}_{\mathrm{relchange}}$ | `Tg_relchange` | thyroglobulin relative change |  | \- |  |

## Initial values and assignment rules

The model starts with these values at $t = 0$.

$$
\begin{aligned}
\mathrm{VEGF}_{\mathrm{ratio}} &= 1 \\[1ex]
\mathrm{ANG2}_{\mathrm{ratio}} &= 1 \\[1ex]
\mathrm{FGF19}_{\mathrm{ratio}} &= 1 \\[1ex]
\mathrm{FGF23}_{\mathrm{ratio}} &= 1 \\[1ex]
\mathrm{Vs}_{\mathrm{tumor}} &= 1 - f_{\mathrm{res\_tumor}} \\[1ex]
\mathrm{Vr}_{\mathrm{tumor}} &= f_{\mathrm{res\_tumor}} \\[1ex]
D_{\mathrm{tumor}} &= 0 \\[1ex]
\mathrm{Tg}_{\mathrm{ratio}} &= 1
\end{aligned}
$$

The assignment rules hold at every time $t$:

$$
\begin{aligned}
I_{\mathrm{lvn}} &= \frac{\mathrm{Cve}_{\mathrm{free\_lvn}}}{\mathrm{Cve}_{\mathrm{free\_lvn}} + \mathrm{IC50}_{\mathrm{lvn}}} \\[1ex]
\mathrm{VEGF} &= \mathrm{VEGF}_{\mathrm{ref}} \cdot \mathrm{VEGF}_{\mathrm{ratio}} \\[1ex]
\mathrm{VEGF}_{\mathrm{change}} &= \mathrm{VEGF} - \mathrm{VEGF}_{\mathrm{ref}} \\[1ex]
\mathrm{VEGF}_{\mathrm{relchange}} &= \mathrm{VEGF}_{\mathrm{ratio}} - 1 \\[1ex]
\mathrm{ANG}_{2} &= \mathrm{ANG2}_{\mathrm{ref}} \cdot \mathrm{ANG2}_{\mathrm{ratio}} \\[1ex]
\mathrm{ANG2}_{\mathrm{change}} &= \mathrm{ANG}_{2} - \mathrm{ANG2}_{\mathrm{ref}} \\[1ex]
\mathrm{ANG2}_{\mathrm{relchange}} &= \mathrm{ANG2}_{\mathrm{ratio}} - 1 \\[1ex]
\mathrm{FGF}_{19} &= \mathrm{FGF19}_{\mathrm{ref}} \cdot \mathrm{FGF19}_{\mathrm{ratio}} \\[1ex]
\mathrm{FGF19}_{\mathrm{change}} &= \mathrm{FGF}_{19} - \mathrm{FGF19}_{\mathrm{ref}} \\[1ex]
\mathrm{FGF19}_{\mathrm{relchange}} &= \mathrm{FGF19}_{\mathrm{ratio}} - 1 \\[1ex]
\mathrm{FGF}_{23} &= \mathrm{FGF23}_{\mathrm{ref}} \cdot \mathrm{FGF23}_{\mathrm{ratio}} \\[1ex]
\mathrm{FGF23}_{\mathrm{change}} &= \mathrm{FGF}_{23} - \mathrm{FGF23}_{\mathrm{ref}} \\[1ex]
\mathrm{FGF23}_{\mathrm{relchange}} &= \mathrm{FGF23}_{\mathrm{ratio}} - 1 \\[1ex]
V_{\mathrm{viable\_tumor}} &= \mathrm{Vs}_{\mathrm{tumor}} + \mathrm{Vr}_{\mathrm{tumor}} \\[1ex]
V_{\mathrm{tumor}} &= V_{\mathrm{viable\_tumor}} + D_{\mathrm{tumor}} \\[1ex]
\mathrm{SLD}_{\mathrm{ratio}} &= V_{\mathrm{tumor}}^{\frac{1}{3}} \\[1ex]
\mathrm{SLD}_{\mathrm{relchange}} &= \mathrm{SLD}_{\mathrm{ratio}} - 1 \\[1ex]
\mathrm{SLDv}_{\mathrm{ratio}} &= V_{\mathrm{viable\_tumor}}^{\frac{1}{3}} \\[1ex]
\mathrm{SLDv}_{\mathrm{relchange}} &= \mathrm{SLDv}_{\mathrm{ratio}} - 1 \\[1ex]
\mathrm{Tg}_{\mathrm{relchange}} &= \mathrm{Tg}_{\mathrm{ratio}} - 1
\end{aligned}
$$

## ODE system

The states change in time with the rate rules:

$$
\begin{aligned}
\frac{\mathrm{d} \,\mathrm{VEGF}_{\mathrm{ratio}}}{\mathrm{d} t} &= \mathrm{kout}_{\mathrm{VEGF}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - \mathrm{Emax}_{\mathrm{VEGF}} \cdot I_{\mathrm{lvn}}\right) \cdot \mathrm{VEGF}_{\mathrm{ratio}}\right) \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ANG2}_{\mathrm{ratio}}}{\mathrm{d} t} &= \mathrm{kout}_{\mathrm{ANG2}} \cdot \mathopen{}\left(1 - \mathrm{Emax}_{\mathrm{ANG2}} \cdot I_{\mathrm{lvn}} - \mathrm{ANG2}_{\mathrm{ratio}}\right) \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{FGF19}_{\mathrm{ratio}}}{\mathrm{d} t} &= \mathrm{kout}_{\mathrm{FGF19}} \cdot \mathopen{}\left(1 + \mathrm{Emax}_{\mathrm{FGF19}} \cdot I_{\mathrm{lvn}} - \mathrm{FGF19}_{\mathrm{ratio}}\right) \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{FGF23}_{\mathrm{ratio}}}{\mathrm{d} t} &= \mathrm{kout}_{\mathrm{FGF23}} \cdot \mathopen{}\left(1 + \mathrm{Emax}_{\mathrm{FGF23}} \cdot I_{\mathrm{lvn}} - \mathrm{FGF23}_{\mathrm{ratio}}\right) \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vs}_{\mathrm{tumor}}}{\mathrm{d} t} &= \mathrm{kg}_{\mathrm{tumor}} \cdot \mathrm{Vs}_{\mathrm{tumor}} - \mathrm{kd}_{\mathrm{tumor}} \cdot I_{\mathrm{lvn}} \cdot \mathrm{Vs}_{\mathrm{tumor}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Vr}_{\mathrm{tumor}}}{\mathrm{d} t} &= \mathrm{kg}_{\mathrm{tumor}} \cdot \mathopen{}\left(1 - \mathrm{Emax}_{\mathrm{growth\_tumor}} \cdot I_{\mathrm{lvn}}\right) \cdot \mathrm{Vr}_{\mathrm{tumor}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} D_{\mathrm{tumor}}}{\mathrm{d} t} &= \mathrm{kd}_{\mathrm{tumor}} \cdot I_{\mathrm{lvn}} \cdot \mathrm{Vs}_{\mathrm{tumor}} - k_{\mathrm{clear\_tumor}} \cdot D_{\mathrm{tumor}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Tg}_{\mathrm{ratio}}}{\mathrm{d} t} &= \mathrm{kout}_{\mathrm{Tg}} \cdot \mathopen{}\left(V_{\mathrm{viable\_tumor}} - \mathrm{Tg}_{\mathrm{ratio}}\right) \qquad \text{(rate rule)}
\end{aligned}
$$
