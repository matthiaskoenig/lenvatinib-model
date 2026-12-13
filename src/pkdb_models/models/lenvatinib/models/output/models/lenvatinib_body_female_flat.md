# Lenvatinib body model (female)

Model `lenvatinib_body_female`, SBML Level 3 Version 2, read from lenvatinib\_body\_female\_flat.xml, written by sbmlsim-core 0.87.0.

Physiologically based pharmacokinetic (PBPK) model lenvatinib (body model)

Whole-body physiologically based pharmacokinetic (PBPK) model of lenvatinib and its metabolites, built with the PBPK library pkpdsim.pbpk: the dissolution of the capsule and the absorption of lenvatinib in the intestine with the effect of food, its distribution into the tissues with a slow deep pool, its metabolism in the liver by CYP3A4 (M2, the N-oxide M3), by aldehyde oxidase (M5) and non-enzymatically, and the excretion of lenvatinib and its metabolites into the bile and the urine, with the effects of the inhibitors and inducers of CYP3A4, of cirrhosis and of renal impairment. The readouts are the total and the unbound plasma concentration of the arm vein and the amounts in urine and feces of lenvatinib, M2 and the other metabolites.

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

## Compartments

| Symbol | Id | Name | Size | Unit | Constant |
| --- | --- | --- | --- | --- | :---: |
| $\mathrm{Var}_{\mathrm{pl}}$ | `Var_pl` | arterial plasma | $1$ | l | ✓ |
| $\mathrm{Var}_{\mathrm{bc}}$ | `Var_bc` | arterial blood cells | $1$ | l | ✓ |
| $\mathrm{Var}_{\mathrm{pl\_lvn}}$ | `Var_pl_lvn` | plasma-equivalent capacity V\*BP of lvn, arterial pool | $1$ | l | ✓ |
| $\mathrm{Vve}_{\mathrm{pl}}$ | `Vve_pl` | venous plasma | $1$ | l | ✓ |
| $\mathrm{Vve}_{\mathrm{bc}}$ | `Vve_bc` | venous blood cells | $1$ | l | ✓ |
| $\mathrm{Vve}_{\mathrm{pl\_lvn}}$ | `Vve_pl_lvn` | plasma-equivalent capacity V\*BP of lvn, venous pool | $1$ | l | ✓ |
| $\mathrm{Vpo}_{\mathrm{pl}}$ | `Vpo_pl` | portal plasma | $1$ | l | ✓ |
| $\mathrm{Vpo}_{\mathrm{bc}}$ | `Vpo_bc` | portal blood cells | $1$ | l | ✓ |
| $\mathrm{Vpo}_{\mathrm{pl\_lvn}}$ | `Vpo_pl_lvn` | plasma-equivalent capacity V\*BP of lvn, portal pool | $1$ | l | ✓ |
| $\mathrm{Vurine}$ | `Vurine` | urine | $1$ | l | ✓ |
| $\mathrm{Vfeces}$ | `Vfeces` | feces | $1$ | l | ✓ |
| $\mathrm{Vbile}$ | `Vbile` | bile | $0.058$ | l | ✓ |
| $\mathrm{LU}_{\mathrm{\_Vpl}}$ | `LU__Vpl` | plasma lung | $1$ | l | ✓ |
| $\mathrm{LU}_{\mathrm{\_Vti}}$ | `LU__Vti` | tissue lung | $1$ | l | ✓ |
| $\mathrm{LU}_{\mathrm{\_Vpl\_lvn}}$ | `LU__Vpl_lvn` | plasma-equivalent capacity V\*f\_vas\*BP of lvn, lung | $1$ | l | ✓ |
| $\mathrm{HE}_{\mathrm{\_Vpl}}$ | `HE__Vpl` | plasma heart | $1$ | l | ✓ |
| $\mathrm{HE}_{\mathrm{\_Vti}}$ | `HE__Vti` | tissue heart | $1$ | l | ✓ |
| $\mathrm{HE}_{\mathrm{\_Vpl\_lvn}}$ | `HE__Vpl_lvn` | plasma-equivalent capacity V\*f\_vas\*BP of lvn, heart | $1$ | l | ✓ |
| $\mathrm{BR}_{\mathrm{\_Vpl}}$ | `BR__Vpl` | plasma brain | $1$ | l | ✓ |
| $\mathrm{BR}_{\mathrm{\_Vti}}$ | `BR__Vti` | tissue brain | $1$ | l | ✓ |
| $\mathrm{BR}_{\mathrm{\_Vpl\_lvn}}$ | `BR__Vpl_lvn` | plasma-equivalent capacity V\*f\_vas\*BP of lvn, brain | $1$ | l | ✓ |
| $\mathrm{LI}_{\mathrm{\_Vpl}}$ | `LI__Vpl` | plasma liver | $1$ | l | ✓ |
| $\mathrm{LI}_{\mathrm{\_Vis}}$ | `LI__Vis` | interstitium liver | $1$ | l | ✓ |
| $\mathrm{LI}_{\mathrm{\_Vic}}$ | `LI__Vic` | intracellular space liver | $1$ | l | ✓ |
| $\mathrm{LI}_{\mathrm{\_Vti}}$ | `LI__Vti` | tissue liver | $1$ | l | ✓ |
| $\mathrm{LI}_{\mathrm{\_Vpl\_lvn}}$ | `LI__Vpl_lvn` | plasma-equivalent capacity V\*f\_vas\*BP of lvn, liver | $1$ | l | ✓ |
| $\mathrm{KI}_{\mathrm{\_Vpl}}$ | `KI__Vpl` | plasma kidney | $1$ | l | ✓ |
| $\mathrm{KI}_{\mathrm{\_Vti}}$ | `KI__Vti` | tissue kidney | $1$ | l | ✓ |
| $\mathrm{KI}_{\mathrm{\_Vpl\_lvn}}$ | `KI__Vpl_lvn` | plasma-equivalent capacity V\*f\_vas\*BP of lvn, kidney | $1$ | l | ✓ |
| $\mathrm{ST}_{\mathrm{\_Vpl}}$ | `ST__Vpl` | plasma stomach | $1$ | l | ✓ |
| $\mathrm{ST}_{\mathrm{\_Vti}}$ | `ST__Vti` | tissue stomach | $1$ | l | ✓ |
| $\mathrm{ST}_{\mathrm{\_Vpl\_lvn}}$ | `ST__Vpl_lvn` | plasma-equivalent capacity V\*f\_vas\*BP of lvn, stomach | $1$ | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_Vpl}}$ | `GU__Vpl` | plasma small intestine | $1$ | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_Vti}}$ | `GU__Vti` | tissue small intestine | $1$ | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_Vlumen\_st}}$ | `GU__Vlumen_st` | lumen stomach | $0.028$ | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_Vlumen\_du}}$ | `GU__Vlumen_du` | lumen duodenum | $0.007819$ | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_Vlumen\_jej1}}$ | `GU__Vlumen_jej1` | lumen upper jejunum | $0.01955$ | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_Vlumen\_jej2}}$ | `GU__Vlumen_jej2` | lumen lower jejunum | $0.01955$ | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_Vlumen\_ile1}}$ | `GU__Vlumen_ile1` | lumen upper ileum | $0.02904$ | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_Vlumen\_ile2}}$ | `GU__Vlumen_ile2` | lumen lower ileum | $0.02904$ | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_Vlumen\_cae}}$ | `GU__Vlumen_cae` | lumen caecum | $0.002093$ | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_Vlumen\_asc}}$ | `GU__Vlumen_asc` | lumen colon ascendens | $0.002093$ | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_Vlumen\_tra}}$ | `GU__Vlumen_tra` | lumen colon transversum | $0.002111$ | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_Vlumen\_des}}$ | `GU__Vlumen_des` | lumen colon descendens | $0.002111$ | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_Vlumen\_sig}}$ | `GU__Vlumen_sig` | lumen colon sigmoid | $0.002296$ | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_Vlumen\_rec}}$ | `GU__Vlumen_rec` | lumen rectum | $0.002296$ | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_Vpl\_lvn}}$ | `GU__Vpl_lvn` | plasma-equivalent capacity V\*f\_vas\*BP of lvn, small intestine | $1$ | l | ✓ |
| $\mathrm{SP}_{\mathrm{\_Vpl}}$ | `SP__Vpl` | plasma spleen | $1$ | l | ✓ |
| $\mathrm{SP}_{\mathrm{\_Vti}}$ | `SP__Vti` | tissue spleen | $1$ | l | ✓ |
| $\mathrm{SP}_{\mathrm{\_Vpl\_lvn}}$ | `SP__Vpl_lvn` | plasma-equivalent capacity V\*f\_vas\*BP of lvn, spleen | $1$ | l | ✓ |
| $\mathrm{PA}_{\mathrm{\_Vpl}}$ | `PA__Vpl` | plasma pancreas | $1$ | l | ✓ |
| $\mathrm{PA}_{\mathrm{\_Vti}}$ | `PA__Vti` | tissue pancreas | $1$ | l | ✓ |
| $\mathrm{PA}_{\mathrm{\_Vpl\_lvn}}$ | `PA__Vpl_lvn` | plasma-equivalent capacity V\*f\_vas\*BP of lvn, pancreas | $1$ | l | ✓ |
| $\mathrm{MU}_{\mathrm{\_Vpl}}$ | `MU__Vpl` | plasma muscle | $1$ | l | ✓ |
| $\mathrm{MU}_{\mathrm{\_Vti}}$ | `MU__Vti` | tissue muscle | $1$ | l | ✓ |
| $\mathrm{MU}_{\mathrm{\_Vpl\_lvn}}$ | `MU__Vpl_lvn` | plasma-equivalent capacity V\*f\_vas\*BP of lvn, muscle | $1$ | l | ✓ |
| $\mathrm{SK}_{\mathrm{\_Vpl}}$ | `SK__Vpl` | plasma skin | $1$ | l | ✓ |
| $\mathrm{SK}_{\mathrm{\_Vti}}$ | `SK__Vti` | tissue skin | $1$ | l | ✓ |
| $\mathrm{SK}_{\mathrm{\_Vpl\_lvn}}$ | `SK__Vpl_lvn` | plasma-equivalent capacity V\*f\_vas\*BP of lvn, skin | $1$ | l | ✓ |
| $\mathrm{AD}_{\mathrm{\_Vpl}}$ | `AD__Vpl` | plasma adipose | $1$ | l | ✓ |
| $\mathrm{AD}_{\mathrm{\_Vti}}$ | `AD__Vti` | tissue adipose | $1$ | l | ✓ |
| $\mathrm{AD}_{\mathrm{\_Vpl\_lvn}}$ | `AD__Vpl_lvn` | plasma-equivalent capacity V\*f\_vas\*BP of lvn, adipose | $1$ | l | ✓ |
| $\mathrm{BO}_{\mathrm{\_Vpl}}$ | `BO__Vpl` | plasma bone | $1$ | l | ✓ |
| $\mathrm{BO}_{\mathrm{\_Vti}}$ | `BO__Vti` | tissue bone | $1$ | l | ✓ |
| $\mathrm{BO}_{\mathrm{\_Vpl\_lvn}}$ | `BO__Vpl_lvn` | plasma-equivalent capacity V\*f\_vas\*BP of lvn, bone | $1$ | l | ✓ |
| $\mathrm{GO}_{\mathrm{\_Vpl}}$ | `GO__Vpl` | plasma gonads | $1$ | l | ✓ |
| $\mathrm{GO}_{\mathrm{\_Vti}}$ | `GO__Vti` | tissue gonads | $1$ | l | ✓ |
| $\mathrm{GO}_{\mathrm{\_Vpl\_lvn}}$ | `GO__Vpl_lvn` | plasma-equivalent capacity V\*f\_vas\*BP of lvn, gonads | $1$ | l | ✓ |

## Species

| Symbol | Id | Name | Compartment | Value | Unit | Properties |
| --- | --- | --- | --- | --- | --- | --- |
| $\mathrm{Car}_{\mathrm{lvn}}$ | `Car_lvn` | lenvatinib (arterial plasma) | $\mathrm{Var}_{\mathrm{pl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{Car}_{\mathrm{lvn\_m2}}$ | `Car_lvn_m2` | M2 (O-desmethyl lenvatinib) (arterial plasma) | $\mathrm{Var}_{\mathrm{pl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{Car}_{\mathrm{lvn\_mx}}$ | `Car_lvn_mx` | other metabolites of lenvatinib (arterial plasma) | $\mathrm{Var}_{\mathrm{pl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{Cve}_{\mathrm{lvn}}$ | `Cve_lvn` | lenvatinib (venous plasma) | $\mathrm{Vve}_{\mathrm{pl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{Cve}_{\mathrm{lvn\_m2}}$ | `Cve_lvn_m2` | M2 (O-desmethyl lenvatinib) (venous plasma) | $\mathrm{Vve}_{\mathrm{pl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{Cve}_{\mathrm{lvn\_mx}}$ | `Cve_lvn_mx` | other metabolites of lenvatinib (venous plasma) | $\mathrm{Vve}_{\mathrm{pl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{Cpo}_{\mathrm{lvn}}$ | `Cpo_lvn` | lenvatinib (portal plasma) | $\mathrm{Vpo}_{\mathrm{pl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{Cpo}_{\mathrm{lvn\_m2}}$ | `Cpo_lvn_m2` | M2 (O-desmethyl lenvatinib) (portal plasma) | $\mathrm{Vpo}_{\mathrm{pl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{Cpo}_{\mathrm{lvn\_mx}}$ | `Cpo_lvn_mx` | other metabolites of lenvatinib (portal plasma) | $\mathrm{Vpo}_{\mathrm{pl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{Aurine}_{\mathrm{lvn}}$ | `Aurine_lvn` | lenvatinib (urine) | $\mathrm{Vurine}$ | $0$ | mmol | amount |
| $\mathrm{Afeces}_{\mathrm{lvn}}$ | `Afeces_lvn` | lenvatinib (feces) | $\mathrm{Vfeces}$ | $0$ | mmol | amount |
| $\mathrm{Cbile}_{\mathrm{lvn}}$ | `Cbile_lvn` | lenvatinib (bile) | $\mathrm{Vbile}$ | $0$ | mmol/l | concentration |
| $\mathrm{Aurine}_{\mathrm{lvn\_m2}}$ | `Aurine_lvn_m2` | M2 (O-desmethyl lenvatinib) (urine) | $\mathrm{Vurine}$ | $0$ | mmol | amount |
| $\mathrm{Afeces}_{\mathrm{lvn\_m2}}$ | `Afeces_lvn_m2` | M2 (O-desmethyl lenvatinib) (feces) | $\mathrm{Vfeces}$ | $0$ | mmol | amount |
| $\mathrm{Cbile}_{\mathrm{lvn\_m2}}$ | `Cbile_lvn_m2` | M2 (O-desmethyl lenvatinib) (bile) | $\mathrm{Vbile}$ | $0$ | mmol/l | concentration |
| $\mathrm{Aurine}_{\mathrm{lvn\_mx}}$ | `Aurine_lvn_mx` | other metabolites of lenvatinib (urine) | $\mathrm{Vurine}$ | $0$ | mmol | amount |
| $\mathrm{Afeces}_{\mathrm{lvn\_mx}}$ | `Afeces_lvn_mx` | other metabolites of lenvatinib (feces) | $\mathrm{Vfeces}$ | $0$ | mmol | amount |
| $\mathrm{Cbile}_{\mathrm{lvn\_mx}}$ | `Cbile_lvn_mx` | other metabolites of lenvatinib (bile) | $\mathrm{Vbile}$ | $0$ | mmol/l | concentration |
| $\mathrm{LU}_{\mathrm{\_Cpl\_lvn}}$ | `LU__Cpl_lvn` | lenvatinib (plasma, lung) | $\mathrm{LU}_{\mathrm{\_Vpl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{LU}_{\mathrm{\_Cti\_lvn}}$ | `LU__Cti_lvn` | lenvatinib (tissue, lung) | $\mathrm{LU}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{LU}_{\mathrm{\_Cpl\_lvn\_m2}}$ | `LU__Cpl_lvn_m2` | M2 (O-desmethyl lenvatinib) (plasma, lung) | $\mathrm{LU}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{LU}_{\mathrm{\_Cpl\_lvn\_mx}}$ | `LU__Cpl_lvn_mx` | other metabolites of lenvatinib (plasma, lung) | $\mathrm{LU}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{HE}_{\mathrm{\_Cpl\_lvn}}$ | `HE__Cpl_lvn` | lenvatinib (plasma, heart) | $\mathrm{HE}_{\mathrm{\_Vpl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{HE}_{\mathrm{\_Cti\_lvn}}$ | `HE__Cti_lvn` | lenvatinib (tissue, heart) | $\mathrm{HE}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{HE}_{\mathrm{\_Cpl\_lvn\_m2}}$ | `HE__Cpl_lvn_m2` | M2 (O-desmethyl lenvatinib) (plasma, heart) | $\mathrm{HE}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{HE}_{\mathrm{\_Cpl\_lvn\_mx}}$ | `HE__Cpl_lvn_mx` | other metabolites of lenvatinib (plasma, heart) | $\mathrm{HE}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{HE}_{\mathrm{\_Cslow\_lvn}}$ | `HE__Cslow_lvn` | lenvatinib (slow pool, heart) | $\mathrm{HE}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{BR}_{\mathrm{\_Cpl\_lvn}}$ | `BR__Cpl_lvn` | lenvatinib (plasma, brain) | $\mathrm{BR}_{\mathrm{\_Vpl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{BR}_{\mathrm{\_Cti\_lvn}}$ | `BR__Cti_lvn` | lenvatinib (tissue, brain) | $\mathrm{BR}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{BR}_{\mathrm{\_Cpl\_lvn\_m2}}$ | `BR__Cpl_lvn_m2` | M2 (O-desmethyl lenvatinib) (plasma, brain) | $\mathrm{BR}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{BR}_{\mathrm{\_Cpl\_lvn\_mx}}$ | `BR__Cpl_lvn_mx` | other metabolites of lenvatinib (plasma, brain) | $\mathrm{BR}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{BR}_{\mathrm{\_Cslow\_lvn}}$ | `BR__Cslow_lvn` | lenvatinib (slow pool, brain) | $\mathrm{BR}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{LI}_{\mathrm{\_Cpl\_lvn}}$ | `LI__Cpl_lvn` | lenvatinib (plasma, liver) | $\mathrm{LI}_{\mathrm{\_Vpl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{LI}_{\mathrm{\_Cti\_lvn}}$ | `LI__Cti_lvn` | lenvatinib (tissue, liver) | $\mathrm{LI}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{LI}_{\mathrm{\_Cpl\_lvn\_m2}}$ | `LI__Cpl_lvn_m2` | M2 (O-desmethyl lenvatinib) (plasma, liver) | $\mathrm{LI}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{LI}_{\mathrm{\_Cis\_lvn\_m2}}$ | `LI__Cis_lvn_m2` | M2 (O-desmethyl lenvatinib) (interstitial, liver) | $\mathrm{LI}_{\mathrm{\_Vis}}$ | $0$ | mmol/l | concentration |
| $\mathrm{LI}_{\mathrm{\_Cic\_lvn\_m2}}$ | `LI__Cic_lvn_m2` | M2 (O-desmethyl lenvatinib) (intracellular, liver) | $\mathrm{LI}_{\mathrm{\_Vic}}$ | $0$ | mmol/l | concentration |
| $\mathrm{LI}_{\mathrm{\_Cpl\_lvn\_mx}}$ | `LI__Cpl_lvn_mx` | other metabolites of lenvatinib (plasma, liver) | $\mathrm{LI}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{LI}_{\mathrm{\_Cis\_lvn\_mx}}$ | `LI__Cis_lvn_mx` | other metabolites of lenvatinib (interstitial, liver) | $\mathrm{LI}_{\mathrm{\_Vis}}$ | $0$ | mmol/l | concentration |
| $\mathrm{LI}_{\mathrm{\_Cic\_lvn\_mx}}$ | `LI__Cic_lvn_mx` | other metabolites of lenvatinib (intracellular, liver) | $\mathrm{LI}_{\mathrm{\_Vic}}$ | $0$ | mmol/l | concentration |
| $\mathrm{KI}_{\mathrm{\_Cpl\_lvn}}$ | `KI__Cpl_lvn` | lenvatinib (plasma, kidney) | $\mathrm{KI}_{\mathrm{\_Vpl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{KI}_{\mathrm{\_Cti\_lvn}}$ | `KI__Cti_lvn` | lenvatinib (tissue, kidney) | $\mathrm{KI}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{KI}_{\mathrm{\_Cpl\_lvn\_m2}}$ | `KI__Cpl_lvn_m2` | M2 (O-desmethyl lenvatinib) (plasma, kidney) | $\mathrm{KI}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{KI}_{\mathrm{\_Cpl\_lvn\_mx}}$ | `KI__Cpl_lvn_mx` | other metabolites of lenvatinib (plasma, kidney) | $\mathrm{KI}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ST}_{\mathrm{\_Cpl\_lvn}}$ | `ST__Cpl_lvn` | lenvatinib (plasma, stomach) | $\mathrm{ST}_{\mathrm{\_Vpl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ST}_{\mathrm{\_Cti\_lvn}}$ | `ST__Cti_lvn` | lenvatinib (tissue, stomach) | $\mathrm{ST}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ST}_{\mathrm{\_Cpl\_lvn\_m2}}$ | `ST__Cpl_lvn_m2` | M2 (O-desmethyl lenvatinib) (plasma, stomach) | $\mathrm{ST}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{ST}_{\mathrm{\_Cpl\_lvn\_mx}}$ | `ST__Cpl_lvn_mx` | other metabolites of lenvatinib (plasma, stomach) | $\mathrm{ST}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Cpl\_lvn}}$ | `GU__Cpl_lvn` | lenvatinib (plasma, small intestine) | $\mathrm{GU}_{\mathrm{\_Vpl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Cti\_lvn}}$ | `GU__Cti_lvn` | lenvatinib (tissue, small intestine) | $\mathrm{GU}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn}}$ | `GU__Clumen_st_lvn` | lenvatinib (lumen stomach) | $\mathrm{GU}_{\mathrm{\_Vlumen\_st}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn}}$ | `GU__Clumen_du_lvn` | lenvatinib (lumen duodenum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_du}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn}}$ | `GU__Clumen_jej1_lvn` | lenvatinib (lumen upper jejunum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_jej1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn}}$ | `GU__Clumen_jej2_lvn` | lenvatinib (lumen lower jejunum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_jej2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn}}$ | `GU__Clumen_ile1_lvn` | lenvatinib (lumen upper ileum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_ile1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn}}$ | `GU__Clumen_ile2_lvn` | lenvatinib (lumen lower ileum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_ile2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn}}$ | `GU__Clumen_cae_lvn` | lenvatinib (lumen caecum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_cae}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn}}$ | `GU__Clumen_asc_lvn` | lenvatinib (lumen colon ascendens) | $\mathrm{GU}_{\mathrm{\_Vlumen\_asc}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn}}$ | `GU__Clumen_tra_lvn` | lenvatinib (lumen colon transversum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_tra}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn}}$ | `GU__Clumen_des_lvn` | lenvatinib (lumen colon descendens) | $\mathrm{GU}_{\mathrm{\_Vlumen\_des}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn}}$ | `GU__Clumen_sig_lvn` | lenvatinib (lumen colon sigmoid) | $\mathrm{GU}_{\mathrm{\_Vlumen\_sig}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn}}$ | `GU__Clumen_rec_lvn` | lenvatinib (lumen rectum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_rec}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Asolid\_du\_lvn}}$ | `GU__Asolid_du_lvn` | lenvatinib (undissolved, lumen duodenum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_du}}$ | $0$ | mmol | amount |
| $\mathrm{GU}_{\mathrm{\_Asolid\_jej1\_lvn}}$ | `GU__Asolid_jej1_lvn` | lenvatinib (undissolved, lumen upper jejunum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_jej1}}$ | $0$ | mmol | amount |
| $\mathrm{GU}_{\mathrm{\_Asolid\_jej2\_lvn}}$ | `GU__Asolid_jej2_lvn` | lenvatinib (undissolved, lumen lower jejunum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_jej2}}$ | $0$ | mmol | amount |
| $\mathrm{GU}_{\mathrm{\_Asolid\_ile1\_lvn}}$ | `GU__Asolid_ile1_lvn` | lenvatinib (undissolved, lumen upper ileum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_ile1}}$ | $0$ | mmol | amount |
| $\mathrm{GU}_{\mathrm{\_Asolid\_ile2\_lvn}}$ | `GU__Asolid_ile2_lvn` | lenvatinib (undissolved, lumen lower ileum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_ile2}}$ | $0$ | mmol | amount |
| $\mathrm{GU}_{\mathrm{\_Asolid\_cae\_lvn}}$ | `GU__Asolid_cae_lvn` | lenvatinib (undissolved, lumen caecum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_cae}}$ | $0$ | mmol | amount |
| $\mathrm{GU}_{\mathrm{\_Asolid\_asc\_lvn}}$ | `GU__Asolid_asc_lvn` | lenvatinib (undissolved, lumen colon ascendens) | $\mathrm{GU}_{\mathrm{\_Vlumen\_asc}}$ | $0$ | mmol | amount |
| $\mathrm{GU}_{\mathrm{\_Asolid\_tra\_lvn}}$ | `GU__Asolid_tra_lvn` | lenvatinib (undissolved, lumen colon transversum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_tra}}$ | $0$ | mmol | amount |
| $\mathrm{GU}_{\mathrm{\_Asolid\_des\_lvn}}$ | `GU__Asolid_des_lvn` | lenvatinib (undissolved, lumen colon descendens) | $\mathrm{GU}_{\mathrm{\_Vlumen\_des}}$ | $0$ | mmol | amount |
| $\mathrm{GU}_{\mathrm{\_Asolid\_sig\_lvn}}$ | `GU__Asolid_sig_lvn` | lenvatinib (undissolved, lumen colon sigmoid) | $\mathrm{GU}_{\mathrm{\_Vlumen\_sig}}$ | $0$ | mmol | amount |
| $\mathrm{GU}_{\mathrm{\_Asolid\_rec\_lvn}}$ | `GU__Asolid_rec_lvn` | lenvatinib (undissolved, lumen rectum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_rec}}$ | $0$ | mmol | amount |
| $\mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}}$ | `GU__Cpl_lvn_m2` | M2 (O-desmethyl lenvatinib) (plasma, small intestine) | $\mathrm{GU}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn\_m2}}$ | `GU__Clumen_st_lvn_m2` | M2 (O-desmethyl lenvatinib) (lumen stomach) | $\mathrm{GU}_{\mathrm{\_Vlumen\_st}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_m2}}$ | `GU__Clumen_du_lvn_m2` | M2 (O-desmethyl lenvatinib) (lumen duodenum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_du}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_m2}}$ | `GU__Clumen_jej1_lvn_m2` | M2 (O-desmethyl lenvatinib) (lumen upper jejunum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_jej1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_m2}}$ | `GU__Clumen_jej2_lvn_m2` | M2 (O-desmethyl lenvatinib) (lumen lower jejunum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_jej2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_m2}}$ | `GU__Clumen_ile1_lvn_m2` | M2 (O-desmethyl lenvatinib) (lumen upper ileum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_ile1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_m2}}$ | `GU__Clumen_ile2_lvn_m2` | M2 (O-desmethyl lenvatinib) (lumen lower ileum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_ile2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_m2}}$ | `GU__Clumen_cae_lvn_m2` | M2 (O-desmethyl lenvatinib) (lumen caecum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_cae}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_m2}}$ | `GU__Clumen_asc_lvn_m2` | M2 (O-desmethyl lenvatinib) (lumen colon ascendens) | $\mathrm{GU}_{\mathrm{\_Vlumen\_asc}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_m2}}$ | `GU__Clumen_tra_lvn_m2` | M2 (O-desmethyl lenvatinib) (lumen colon transversum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_tra}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_m2}}$ | `GU__Clumen_des_lvn_m2` | M2 (O-desmethyl lenvatinib) (lumen colon descendens) | $\mathrm{GU}_{\mathrm{\_Vlumen\_des}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_m2}}$ | `GU__Clumen_sig_lvn_m2` | M2 (O-desmethyl lenvatinib) (lumen colon sigmoid) | $\mathrm{GU}_{\mathrm{\_Vlumen\_sig}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_m2}}$ | `GU__Clumen_rec_lvn_m2` | M2 (O-desmethyl lenvatinib) (lumen rectum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_rec}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}}$ | `GU__Cpl_lvn_mx` | other metabolites of lenvatinib (plasma, small intestine) | $\mathrm{GU}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn\_mx}}$ | `GU__Clumen_st_lvn_mx` | other metabolites of lenvatinib (lumen stomach) | $\mathrm{GU}_{\mathrm{\_Vlumen\_st}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_mx}}$ | `GU__Clumen_du_lvn_mx` | other metabolites of lenvatinib (lumen duodenum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_du}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_mx}}$ | `GU__Clumen_jej1_lvn_mx` | other metabolites of lenvatinib (lumen upper jejunum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_jej1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_mx}}$ | `GU__Clumen_jej2_lvn_mx` | other metabolites of lenvatinib (lumen lower jejunum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_jej2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_mx}}$ | `GU__Clumen_ile1_lvn_mx` | other metabolites of lenvatinib (lumen upper ileum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_ile1}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_mx}}$ | `GU__Clumen_ile2_lvn_mx` | other metabolites of lenvatinib (lumen lower ileum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_ile2}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_mx}}$ | `GU__Clumen_cae_lvn_mx` | other metabolites of lenvatinib (lumen caecum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_cae}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_mx}}$ | `GU__Clumen_asc_lvn_mx` | other metabolites of lenvatinib (lumen colon ascendens) | $\mathrm{GU}_{\mathrm{\_Vlumen\_asc}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_mx}}$ | `GU__Clumen_tra_lvn_mx` | other metabolites of lenvatinib (lumen colon transversum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_tra}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_mx}}$ | `GU__Clumen_des_lvn_mx` | other metabolites of lenvatinib (lumen colon descendens) | $\mathrm{GU}_{\mathrm{\_Vlumen\_des}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_mx}}$ | `GU__Clumen_sig_lvn_mx` | other metabolites of lenvatinib (lumen colon sigmoid) | $\mathrm{GU}_{\mathrm{\_Vlumen\_sig}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_mx}}$ | `GU__Clumen_rec_lvn_mx` | other metabolites of lenvatinib (lumen rectum) | $\mathrm{GU}_{\mathrm{\_Vlumen\_rec}}$ | $0$ | mmol/l | concentration |
| $\mathrm{SP}_{\mathrm{\_Cpl\_lvn}}$ | `SP__Cpl_lvn` | lenvatinib (plasma, spleen) | $\mathrm{SP}_{\mathrm{\_Vpl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{SP}_{\mathrm{\_Cti\_lvn}}$ | `SP__Cti_lvn` | lenvatinib (tissue, spleen) | $\mathrm{SP}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{SP}_{\mathrm{\_Cpl\_lvn\_m2}}$ | `SP__Cpl_lvn_m2` | M2 (O-desmethyl lenvatinib) (plasma, spleen) | $\mathrm{SP}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{SP}_{\mathrm{\_Cpl\_lvn\_mx}}$ | `SP__Cpl_lvn_mx` | other metabolites of lenvatinib (plasma, spleen) | $\mathrm{SP}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{PA}_{\mathrm{\_Cpl\_lvn}}$ | `PA__Cpl_lvn` | lenvatinib (plasma, pancreas) | $\mathrm{PA}_{\mathrm{\_Vpl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{PA}_{\mathrm{\_Cti\_lvn}}$ | `PA__Cti_lvn` | lenvatinib (tissue, pancreas) | $\mathrm{PA}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{PA}_{\mathrm{\_Cpl\_lvn\_m2}}$ | `PA__Cpl_lvn_m2` | M2 (O-desmethyl lenvatinib) (plasma, pancreas) | $\mathrm{PA}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{PA}_{\mathrm{\_Cpl\_lvn\_mx}}$ | `PA__Cpl_lvn_mx` | other metabolites of lenvatinib (plasma, pancreas) | $\mathrm{PA}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{MU}_{\mathrm{\_Cpl\_lvn}}$ | `MU__Cpl_lvn` | lenvatinib (plasma, muscle) | $\mathrm{MU}_{\mathrm{\_Vpl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{MU}_{\mathrm{\_Cti\_lvn}}$ | `MU__Cti_lvn` | lenvatinib (tissue, muscle) | $\mathrm{MU}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{MU}_{\mathrm{\_Cpl\_lvn\_m2}}$ | `MU__Cpl_lvn_m2` | M2 (O-desmethyl lenvatinib) (plasma, muscle) | $\mathrm{MU}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{MU}_{\mathrm{\_Cpl\_lvn\_mx}}$ | `MU__Cpl_lvn_mx` | other metabolites of lenvatinib (plasma, muscle) | $\mathrm{MU}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{MU}_{\mathrm{\_Cslow\_lvn}}$ | `MU__Cslow_lvn` | lenvatinib (slow pool, muscle) | $\mathrm{MU}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{SK}_{\mathrm{\_Cpl\_lvn}}$ | `SK__Cpl_lvn` | lenvatinib (plasma, skin) | $\mathrm{SK}_{\mathrm{\_Vpl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{SK}_{\mathrm{\_Cti\_lvn}}$ | `SK__Cti_lvn` | lenvatinib (tissue, skin) | $\mathrm{SK}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{SK}_{\mathrm{\_Cpl\_lvn\_m2}}$ | `SK__Cpl_lvn_m2` | M2 (O-desmethyl lenvatinib) (plasma, skin) | $\mathrm{SK}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{SK}_{\mathrm{\_Cpl\_lvn\_mx}}$ | `SK__Cpl_lvn_mx` | other metabolites of lenvatinib (plasma, skin) | $\mathrm{SK}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{SK}_{\mathrm{\_Cslow\_lvn}}$ | `SK__Cslow_lvn` | lenvatinib (slow pool, skin) | $\mathrm{SK}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{AD}_{\mathrm{\_Cpl\_lvn}}$ | `AD__Cpl_lvn` | lenvatinib (plasma, adipose) | $\mathrm{AD}_{\mathrm{\_Vpl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{AD}_{\mathrm{\_Cti\_lvn}}$ | `AD__Cti_lvn` | lenvatinib (tissue, adipose) | $\mathrm{AD}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{AD}_{\mathrm{\_Cpl\_lvn\_m2}}$ | `AD__Cpl_lvn_m2` | M2 (O-desmethyl lenvatinib) (plasma, adipose) | $\mathrm{AD}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{AD}_{\mathrm{\_Cpl\_lvn\_mx}}$ | `AD__Cpl_lvn_mx` | other metabolites of lenvatinib (plasma, adipose) | $\mathrm{AD}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{AD}_{\mathrm{\_Cslow\_lvn}}$ | `AD__Cslow_lvn` | lenvatinib (slow pool, adipose) | $\mathrm{AD}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{BO}_{\mathrm{\_Cpl\_lvn}}$ | `BO__Cpl_lvn` | lenvatinib (plasma, bone) | $\mathrm{BO}_{\mathrm{\_Vpl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{BO}_{\mathrm{\_Cti\_lvn}}$ | `BO__Cti_lvn` | lenvatinib (tissue, bone) | $\mathrm{BO}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{BO}_{\mathrm{\_Cpl\_lvn\_m2}}$ | `BO__Cpl_lvn_m2` | M2 (O-desmethyl lenvatinib) (plasma, bone) | $\mathrm{BO}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{BO}_{\mathrm{\_Cpl\_lvn\_mx}}$ | `BO__Cpl_lvn_mx` | other metabolites of lenvatinib (plasma, bone) | $\mathrm{BO}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{BO}_{\mathrm{\_Cslow\_lvn}}$ | `BO__Cslow_lvn` | lenvatinib (slow pool, bone) | $\mathrm{BO}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GO}_{\mathrm{\_Cpl\_lvn}}$ | `GO__Cpl_lvn` | lenvatinib (plasma, gonads) | $\mathrm{GO}_{\mathrm{\_Vpl\_lvn}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GO}_{\mathrm{\_Cti\_lvn}}$ | `GO__Cti_lvn` | lenvatinib (tissue, gonads) | $\mathrm{GO}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GO}_{\mathrm{\_Cpl\_lvn\_m2}}$ | `GO__Cpl_lvn_m2` | M2 (O-desmethyl lenvatinib) (plasma, gonads) | $\mathrm{GO}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GO}_{\mathrm{\_Cpl\_lvn\_mx}}$ | `GO__Cpl_lvn_mx` | other metabolites of lenvatinib (plasma, gonads) | $\mathrm{GO}_{\mathrm{\_Vpl}}$ | $0$ | mmol/l | concentration |
| $\mathrm{GO}_{\mathrm{\_Cslow\_lvn}}$ | `GO__Cslow_lvn` | lenvatinib (slow pool, gonads) | $\mathrm{GO}_{\mathrm{\_Vti}}$ | $0$ | mmol/l | concentration |

## Parameters

| Symbol | Id | Name | Value | Unit | Constant |
| --- | --- | --- | --- | --- | :---: |
| $\mathrm{BW}$ | `BW` | body weight \[kg\] | $60$ | kg | ✓ |
| $\mathrm{HEIGHT}$ | `HEIGHT` | height \[cm\] | $163$ | cm | ✓ |
| $f_{\mathrm{renal\_function}}$ | `f_renal_function` | renal function | $1$ | \- | ✓ |
| $f_{\mathrm{cardiac\_function}}$ | `f_cardiac_function` | cardiac function | $1$ | \- | ✓ |
| $f_{\mathrm{shunt}}$ | `f_shunt` | portosystemic shunt | $0$ | \- | ✓ |
| $f_{\mathrm{functional}}$ | `f_functional` | functional liver fraction | $1$ | \- | ✓ |
| $\mathrm{BW}_{\mathrm{ref}}$ | `BW_ref` | reference body weight \[kg\] | $60$ | kg | ✓ |
| $\mathrm{HEIGHT}_{\mathrm{ref}}$ | `HEIGHT_ref` | reference height \[cm\] | $163$ | cm | ✓ |
| $\mathrm{BSA}_{\mathrm{ref}}$ | `BSA_ref` | reference body surface area \[m2\] |  | m<sup>2</sup> | ✓ |
| $\mathrm{fage}_{\mathrm{FFM}}$ | `fage_FFM` | age factor fat-free mass | $1$ | \- | ✓ |
| $\mathrm{FFM}_{\mathrm{ref}}$ | `FFM_ref` | reference fat-free mass \[kg\] |  | kg | ✓ |
| $\mathrm{CO}_{\mathrm{ref}}$ | `CO_ref` | reference cardiac output \[l/min\] | $5.9$ | l/min | ✓ |
| $\mathrm{GFR}_{\mathrm{ref}}$ | `GFR_ref` | reference glomerular filtration rate \[l/min\] | $0.109$ | l/min | ✓ |
| $\mathrm{Vblood}_{\mathrm{ref}}$ | `Vblood_ref` | reference blood volume \[l\] | $3.9$ | l | ✓ |
| $\mathrm{fage}_{\mathrm{HCT}}$ | `fage_HCT` | age factor hematocrit | $1$ | \- | ✓ |
| $\mathrm{HCT}_{\mathrm{ref}}$ | `HCT_ref` | reference hematocrit |  | \- | ✓ |
| $\mathrm{HCT}$ | `HCT` | hematocrit |  | \- | ✓ |
| $\mathrm{Mlu}_{\mathrm{ref}}$ | `Mlu_ref` | reference tissue mass lung \[kg\] | $0.42$ | kg | ✓ |
| $\mathrm{Mhe}_{\mathrm{ref}}$ | `Mhe_ref` | reference tissue mass heart \[kg\] | $0.25$ | kg | ✓ |
| $\mathrm{Mbr}_{\mathrm{ref}}$ | `Mbr_ref` | reference tissue mass brain \[kg\] | $1.3$ | kg | ✓ |
| $\mathrm{Mli}_{\mathrm{ref}}$ | `Mli_ref` | reference tissue mass liver \[kg\] | $1.4$ | kg | ✓ |
| $\mathrm{Mki}_{\mathrm{ref}}$ | `Mki_ref` | reference tissue mass kidney \[kg\] | $0.275$ | kg | ✓ |
| $\mathrm{Mst}_{\mathrm{ref}}$ | `Mst_ref` | reference tissue mass stomach \[kg\] | $0.14$ | kg | ✓ |
| $\mathrm{Msi}_{\mathrm{ref}}$ | `Msi_ref` | reference tissue mass small intestine \[kg\] | $0.6$ | kg | ✓ |
| $\mathrm{Mla}_{\mathrm{ref}}$ | `Mla_ref` | reference tissue mass large intestine \[kg\] | $0.36$ | kg | ✓ |
| $\mathrm{Msp}_{\mathrm{ref}}$ | `Msp_ref` | reference tissue mass spleen \[kg\] | $0.13$ | kg | ✓ |
| $\mathrm{Mpa}_{\mathrm{ref}}$ | `Mpa_ref` | reference tissue mass pancreas \[kg\] | $0.12$ | kg | ✓ |
| $\mathrm{Mmu}_{\mathrm{ref}}$ | `Mmu_ref` | reference tissue mass muscle \[kg\] | $17.5$ | kg | ✓ |
| $\mathrm{Msk}_{\mathrm{ref}}$ | `Msk_ref` | reference tissue mass skin \[kg\] | $2.3$ | kg | ✓ |
| $\mathrm{Mbo}_{\mathrm{ref}}$ | `Mbo_ref` | reference tissue mass bone \[kg\] | $7.8$ | kg | ✓ |
| $\mathrm{Mgo}_{\mathrm{ref}}$ | `Mgo_ref` | reference tissue mass gonads \[kg\] | $0.011$ | kg | ✓ |
| $\mathrm{fage}_{\mathrm{Qbr}}$ | `fage_Qbr` | age factor brain flow | $1$ | \- | ✓ |
| $\mathrm{fage}_{\mathrm{Qli}}$ | `fage_Qli` | age factor liver flow | $1$ | \- | ✓ |
| $\mathrm{fage}_{\mathrm{Qki}}$ | `fage_Qki` | age factor kidney flow | $1$ | \- | ✓ |
| $\mathrm{fage}_{\mathrm{Qrest}}$ | `fage_Qrest` | age factor of the organs besides the brain |  | \- | ✓ |
| $\mathrm{fage}_{\mathrm{Qother}}$ | `fage_Qother` | age factor of the organs without a factor of their own |  | \- | ✓ |
| $\mathrm{fQhe}$ | `fQhe` | blood flow fraction heart |  | \- | ✓ |
| $\mathrm{fQbr}$ | `fQbr` | blood flow fraction brain |  | \- | ✓ |
| $\mathrm{fQli}$ | `fQli` | blood flow fraction liver |  | \- | ✓ |
| $\mathrm{fQki}$ | `fQki` | blood flow fraction kidney |  | \- | ✓ |
| $\mathrm{fQst}$ | `fQst` | blood flow fraction stomach |  | \- | ✓ |
| $\mathrm{fQsi}$ | `fQsi` | blood flow fraction small intestine |  | \- | ✓ |
| $\mathrm{fQla}$ | `fQla` | blood flow fraction large intestine |  | \- | ✓ |
| $\mathrm{fQsp}$ | `fQsp` | blood flow fraction spleen |  | \- | ✓ |
| $\mathrm{fQpa}$ | `fQpa` | blood flow fraction pancreas |  | \- | ✓ |
| $\mathrm{fQmu}$ | `fQmu` | blood flow fraction muscle |  | \- | ✓ |
| $\mathrm{fQsk}$ | `fQsk` | blood flow fraction skin |  | \- | ✓ |
| $\mathrm{fQad}$ | `fQad` | blood flow fraction adipose |  | \- | ✓ |
| $\mathrm{fQbo}$ | `fQbo` | blood flow fraction bone |  | \- | ✓ |
| $\mathrm{fQgo}$ | `fQgo` | blood flow fraction gonads |  | \- | ✓ |
| $\mathrm{fVar}$ | `fVar` | blood fraction arterial pool | $0.105$ | \- | ✓ |
| $\mathrm{fVve}$ | `fVve` | blood fraction venous pool | $0.24667$ | \- | ✓ |
| $\mathrm{fVpo}$ | `fVpo` | blood fraction portal pool | $0.00113$ | \- | ✓ |
| $\mathrm{fsex}_{\mathrm{CO}}$ | `fsex_CO` | sex factor cardiac output | $0.913735556072023$ | \- | ✓ |
| $\mathrm{fsex}_{\mathrm{Qbr}}$ | `fsex_Qbr` | sex factor brain fraction of the cardiac output | $1.257$ | \- | ✓ |
| $\mathrm{fsex}_{\mathrm{t\_stomach\_fed}}$ | `fsex_t_stomach_fed` | sex factor transit time of the stomach in the fed state | $1.2$ | \- | ✓ |
| $\mathrm{fsex}_{\mathrm{t\_colon}}$ | `fsex_t_colon` | sex factor transit times of the large intestine | $1.333$ | \- | ✓ |
| $\mathrm{BMI}$ | `BMI` | body mass index \[kg/m2\] |  | kg/m<sup>2</sup> | ✓ |
| $\mathrm{BSA}$ | `BSA` | body surface area \[m2\] |  | m<sup>2</sup> | ✓ |
| $\mathrm{FFM}$ | `FFM` | fat-free mass \[kg\] |  | kg | ✓ |
| $\mathrm{SV}_{\mathrm{tis}}$ | `SV_tis` | scaling factor of the lean tissues |  | \- | ✓ |
| $\mathrm{Vblood}$ | `Vblood` | blood volume \[l\] |  | l | ✓ |
| $\mathrm{Mlu}$ | `Mlu` | tissue mass lung \[kg\] |  | kg | ✓ |
| $\mathrm{Mhe}$ | `Mhe` | tissue mass heart \[kg\] |  | kg | ✓ |
| $\mathrm{Mbr}$ | `Mbr` | tissue mass brain \[kg\] |  | kg | ✓ |
| $\mathrm{Mli}$ | `Mli` | tissue mass liver \[kg\] |  | kg | ✓ |
| $\mathrm{Mki}$ | `Mki` | tissue mass kidney \[kg\] |  | kg | ✓ |
| $\mathrm{Mst}$ | `Mst` | tissue mass stomach \[kg\] |  | kg | ✓ |
| $\mathrm{Msi}$ | `Msi` | tissue mass small intestine \[kg\] |  | kg | ✓ |
| $\mathrm{Mla}$ | `Mla` | tissue mass large intestine \[kg\] |  | kg | ✓ |
| $\mathrm{Msp}$ | `Msp` | tissue mass spleen \[kg\] |  | kg | ✓ |
| $\mathrm{Mpa}$ | `Mpa` | tissue mass pancreas \[kg\] |  | kg | ✓ |
| $\mathrm{Mmu}$ | `Mmu` | tissue mass muscle \[kg\] |  | kg | ✓ |
| $\mathrm{Msk}$ | `Msk` | tissue mass skin \[kg\] |  | kg | ✓ |
| $\mathrm{Mbo}$ | `Mbo` | tissue mass bone \[kg\] |  | kg | ✓ |
| $\mathrm{Mgo}$ | `Mgo` | tissue mass gonads \[kg\] |  | kg | ✓ |
| $\mathrm{Mlean}$ | `Mlean` | mass of the lean organ tissues \[kg\] |  | kg | ✓ |
| $\mathrm{Mad}$ | `Mad` | tissue mass adipose \[kg\] |  | kg | ✓ |
| $\mathrm{Vlu}$ | `Vlu` | volume lung \[l\] |  | l | ✓ |
| $\mathrm{Vhe}$ | `Vhe` | volume heart \[l\] |  | l | ✓ |
| $\mathrm{Vbr}$ | `Vbr` | volume brain \[l\] |  | l | ✓ |
| $\mathrm{Vli}$ | `Vli` | volume liver \[l\] |  | l | ✓ |
| $\mathrm{Vki}$ | `Vki` | volume kidney \[l\] |  | l | ✓ |
| $\mathrm{Vst}$ | `Vst` | volume stomach \[l\] |  | l | ✓ |
| $\mathrm{Vsi}$ | `Vsi` | volume small intestine \[l\] |  | l | ✓ |
| $\mathrm{Vla}$ | `Vla` | volume large intestine \[l\] |  | l | ✓ |
| $\mathrm{Vsp}$ | `Vsp` | volume spleen \[l\] |  | l | ✓ |
| $\mathrm{Vpa}$ | `Vpa` | volume pancreas \[l\] |  | l | ✓ |
| $\mathrm{Vmu}$ | `Vmu` | volume muscle \[l\] |  | l | ✓ |
| $\mathrm{Vsk}$ | `Vsk` | volume skin \[l\] |  | l | ✓ |
| $\mathrm{Vad}$ | `Vad` | volume adipose \[l\] |  | l | ✓ |
| $\mathrm{Vbo}$ | `Vbo` | volume bone \[l\] |  | l | ✓ |
| $\mathrm{Vgo}$ | `Vgo` | volume gonads \[l\] |  | l | ✓ |
| $\mathrm{Var}$ | `Var` | volume arterial blood \[l\] |  | l | ✓ |
| $\mathrm{Vve}$ | `Vve` | volume venous blood \[l\] |  | l | ✓ |
| $\mathrm{Vpo}$ | `Vpo` | volume portal blood \[l\] |  | l | ✓ |
| $f_{\mathrm{vas\_lu}}$ | `f_vas_lu` | vascular fraction lung |  | \- | ✓ |
| $f_{\mathrm{int\_lu}}$ | `f_int_lu` | interstitial fraction lung |  | \- | ✓ |
| $f_{\mathrm{vas\_he}}$ | `f_vas_he` | vascular fraction heart |  | \- | ✓ |
| $f_{\mathrm{int\_he}}$ | `f_int_he` | interstitial fraction heart |  | \- | ✓ |
| $f_{\mathrm{vas\_br}}$ | `f_vas_br` | vascular fraction brain |  | \- | ✓ |
| $f_{\mathrm{int\_br}}$ | `f_int_br` | interstitial fraction brain |  | \- | ✓ |
| $f_{\mathrm{vas\_li}}$ | `f_vas_li` | vascular fraction liver |  | \- | ✓ |
| $f_{\mathrm{int\_li}}$ | `f_int_li` | interstitial fraction liver |  | \- | ✓ |
| $f_{\mathrm{vas\_ki}}$ | `f_vas_ki` | vascular fraction kidney |  | \- | ✓ |
| $f_{\mathrm{int\_ki}}$ | `f_int_ki` | interstitial fraction kidney |  | \- | ✓ |
| $f_{\mathrm{vas\_st}}$ | `f_vas_st` | vascular fraction stomach |  | \- | ✓ |
| $f_{\mathrm{int\_st}}$ | `f_int_st` | interstitial fraction stomach |  | \- | ✓ |
| $f_{\mathrm{vas\_si}}$ | `f_vas_si` | vascular fraction small intestine |  | \- | ✓ |
| $f_{\mathrm{int\_si}}$ | `f_int_si` | interstitial fraction small intestine |  | \- | ✓ |
| $f_{\mathrm{vas\_la}}$ | `f_vas_la` | vascular fraction large intestine |  | \- | ✓ |
| $f_{\mathrm{int\_la}}$ | `f_int_la` | interstitial fraction large intestine |  | \- | ✓ |
| $f_{\mathrm{vas\_sp}}$ | `f_vas_sp` | vascular fraction spleen |  | \- | ✓ |
| $f_{\mathrm{int\_sp}}$ | `f_int_sp` | interstitial fraction spleen |  | \- | ✓ |
| $f_{\mathrm{vas\_pa}}$ | `f_vas_pa` | vascular fraction pancreas |  | \- | ✓ |
| $f_{\mathrm{int\_pa}}$ | `f_int_pa` | interstitial fraction pancreas |  | \- | ✓ |
| $f_{\mathrm{vas\_mu}}$ | `f_vas_mu` | vascular fraction muscle |  | \- | ✓ |
| $f_{\mathrm{int\_mu}}$ | `f_int_mu` | interstitial fraction muscle |  | \- | ✓ |
| $f_{\mathrm{vas\_sk}}$ | `f_vas_sk` | vascular fraction skin |  | \- | ✓ |
| $f_{\mathrm{int\_sk}}$ | `f_int_sk` | interstitial fraction skin |  | \- | ✓ |
| $f_{\mathrm{vas\_ad}}$ | `f_vas_ad` | vascular fraction adipose |  | \- | ✓ |
| $f_{\mathrm{int\_ad}}$ | `f_int_ad` | interstitial fraction adipose |  | \- | ✓ |
| $f_{\mathrm{vas\_bo}}$ | `f_vas_bo` | vascular fraction bone |  | \- | ✓ |
| $f_{\mathrm{int\_bo}}$ | `f_int_bo` | interstitial fraction bone |  | \- | ✓ |
| $f_{\mathrm{vas\_go}}$ | `f_vas_go` | vascular fraction gonads |  | \- | ✓ |
| $f_{\mathrm{int\_go}}$ | `f_int_go` | interstitial fraction gonads |  | \- | ✓ |
| $\mathrm{CO}_{\mathrm{base}}$ | `CO_base` | cardiac output without impairment \[l/min\] |  | l/min | ✓ |
| $\mathrm{CO}$ | `CO` | cardiac output \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qlu}$ | `Qlu` | blood flow lung \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qhe}$ | `Qhe` | blood flow heart \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qbr}$ | `Qbr` | blood flow brain \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qli}$ | `Qli` | blood flow liver \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qki}$ | `Qki` | blood flow kidney \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qst}$ | `Qst` | blood flow stomach \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qsi}$ | `Qsi` | blood flow small intestine \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qla}$ | `Qla` | blood flow large intestine \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qsp}$ | `Qsp` | blood flow spleen \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qpa}$ | `Qpa` | blood flow pancreas \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qmu}$ | `Qmu` | blood flow muscle \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qsk}$ | `Qsk` | blood flow skin \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qad}$ | `Qad` | blood flow adipose \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qbo}$ | `Qbo` | blood flow bone \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qgo}$ | `Qgo` | blood flow gonads \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qha}$ | `Qha` | hepatic arterial blood flow \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qpo}$ | `Qpo` | portal venous blood flow \[l/min\] |  | l/min | ✓ |
| $\mathrm{Qh}$ | `Qh` | liver blood flow \[l/min\] |  | l/min | ✓ |
| $\mathrm{fage}_{\mathrm{GFR}}$ | `fage_GFR` | age factor GFR | $1$ | \- | ✓ |
| $\mathrm{GFR}_{\mathrm{base}}$ | `GFR_base` | glomerular filtration rate at renal function 1 \[l/min\] |  | l/min | ✓ |
| $\mathrm{GFR}$ | `GFR` | glomerular filtration rate \[l/min\] |  | l/min | ✓ |
| $\mathrm{CP}_{\mathrm{severity}}$ | `CP_severity` | severity of liver cirrhosis | $0$ | \- | ✓ |
| $\mathrm{HF}_{\mathrm{severity}}$ | `HF_severity` | severity of heart failure | $0$ | \- | ✓ |
| $\mathrm{CA}_{\mathrm{severity}}$ | `CA_severity` | severity of cancer | $0$ | \- | ✓ |
| $\mathrm{CKD}_{\mathrm{hepatic}}$ | `CKD_hepatic` | hepatic changes of chronic kidney disease | $0$ | \- | ✓ |
| $\mathrm{fcp}_{\mathrm{functional\_liver}}$ | `fcp_functional_liver` | cirrhosis factor functional\_liver |  | \- | ✓ |
| $\mathrm{fcp}_{\mathrm{hepatic\_artery\_flow}}$ | `fcp_hepatic_artery_flow` | cirrhosis factor hepatic\_artery\_flow |  | \- | ✓ |
| $\mathrm{fcp}_{\mathrm{kidney\_flow}}$ | `fcp_kidney_flow` | cirrhosis factor kidney\_flow |  | \- | ✓ |
| $\mathrm{fcp}_{\mathrm{cardiac\_index}}$ | `fcp_cardiac_index` | cirrhosis factor cardiac\_index |  | \- | ✓ |
| $\mathrm{fcp}_{\mathrm{gfr}}$ | `fcp_gfr` | cirrhosis factor gfr |  | \- | ✓ |
| $\mathrm{fcp}_{\mathrm{albumin}}$ | `fcp_albumin` | cirrhosis factor albumin |  | \- | ✓ |
| $\mathrm{fcp}_{\mathrm{agp}}$ | `fcp_agp` | cirrhosis factor agp |  | \- | ✓ |
| $\mathrm{fcp}_{\mathrm{hematocrit}}$ | `fcp_hematocrit` | cirrhosis factor hematocrit |  | \- | ✓ |
| $\mathrm{fcp}_{\mathrm{shunt}}$ | `fcp_shunt` | cirrhosis factor shunt |  | \- | ✓ |
| $\mathrm{fcp}_{\mathrm{cyp3a4}}$ | `fcp_cyp3a4` | cirrhosis factor CYP3A4 |  | \- | ✓ |
| $\mathrm{fcp}_{\mathrm{rest\_flow}}$ | `fcp_rest_flow` | cirrhosis factor flow of the other organs |  | \- | ✓ |
| $\mathrm{eGFR}$ | `eGFR` | GFR per 1.73 m2 of the renal function \[l/min\] |  | l/min | ✓ |
| $\mathrm{fckd}_{\mathrm{plasma\_protein}}$ | `fckd_plasma_protein` | CKD factor plasma\_protein |  | \- | ✓ |
| $\mathrm{fckd}_{\mathrm{hematocrit}}$ | `fckd_hematocrit` | CKD factor hematocrit |  | \- | ✓ |
| $\mathrm{fckd}_{\mathrm{kidney\_volume}}$ | `fckd_kidney_volume` | CKD factor kidney\_volume |  | \- | ✓ |
| $\mathrm{fckd}_{\mathrm{kidney\_flow}}$ | `fckd_kidney_flow` | CKD factor kidney\_flow |  | \- | ✓ |
| $\mathrm{fckd}_{\mathrm{gastric\_emptying\_time}}$ | `fckd_gastric_emptying_time` | CKD factor gastric\_emptying\_time |  | \- | ✓ |
| $\mathrm{fckd}_{\mathrm{si\_transit\_time}}$ | `fckd_si_transit_time` | CKD factor si\_transit\_time |  | \- | ✓ |
| $\mathrm{fckd}_{\mathrm{cyp3a4}}$ | `fckd_cyp3a4` | CKD factor CYP3A4 |  | \- | ✓ |
| $\mathrm{fhf}_{\mathrm{liver\_flow}}$ | `fhf_liver_flow` | heart failure factor liver flow |  | \- | ✓ |
| $\mathrm{fhf}_{\mathrm{kidney\_flow}}$ | `fhf_kidney_flow` | heart failure factor kidney flow |  | \- | ✓ |
| $\mathrm{fhf}_{\mathrm{peripheral\_flow}}$ | `fhf_peripheral_flow` | heart failure factor peripheral flow |  | \- | ✓ |
| $\mathrm{fca}_{\mathrm{albumin}}$ | `fca_albumin` | cancer factor albumin |  | \- | ✓ |
| $\mathrm{fca}_{\mathrm{agp}}$ | `fca_agp` | cancer factor agp |  | \- | ✓ |
| $\mathrm{fca}_{\mathrm{hematocrit}}$ | `fca_hematocrit` | cancer factor hematocrit |  | \- | ✓ |
| $\mathrm{fca}_{\mathrm{li\_cyp3a4}}$ | `fca_li_cyp3a4` | cancer factor li\_cyp3a4 |  | \- | ✓ |
| $\mathrm{fsex}_{\mathrm{albumin}}$ | `fsex_albumin` | sex factor albumin |  | \- | ✓ |
| $\mathrm{fsex}_{\mathrm{li\_cyp3a4}}$ | `fsex_li_cyp3a4` | sex factor CYP3A4 liver |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{Qhe}}$ | `fimp_Qhe` | impairment factor Qhe |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{Qbr}}$ | `fimp_Qbr` | impairment factor Qbr |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{Qli}}$ | `fimp_Qli` | impairment factor Qli |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{Qki}}$ | `fimp_Qki` | impairment factor Qki |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{Qst}}$ | `fimp_Qst` | impairment factor Qst |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{Qsi}}$ | `fimp_Qsi` | impairment factor Qsi |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{Qla}}$ | `fimp_Qla` | impairment factor Qla |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{Qsp}}$ | `fimp_Qsp` | impairment factor Qsp |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{Qpa}}$ | `fimp_Qpa` | impairment factor Qpa |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{Qmu}}$ | `fimp_Qmu` | impairment factor Qmu |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{Qsk}}$ | `fimp_Qsk` | impairment factor Qsk |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{Qad}}$ | `fimp_Qad` | impairment factor Qad |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{Qbo}}$ | `fimp_Qbo` | impairment factor Qbo |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{Qgo}}$ | `fimp_Qgo` | impairment factor Qgo |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{CO}}$ | `fimp_CO` | impairment factor cardiac output |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{GFR}}$ | `fimp_GFR` | impairment factor GFR |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{HCT}}$ | `fimp_HCT` | impairment factor HCT |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{Mki}}$ | `fimp_Mki` | impairment factor Mki |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{albumin}}$ | `fimp_albumin` | impairment factor albumin |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{agp}}$ | `fimp_agp` | impairment factor agp |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{plasma\_protein}}$ | `fimp_plasma_protein` | impairment factor plasma\_protein |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{t\_stomach}}$ | `fimp_t_stomach` | impairment factor t\_stomach |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{t\_si}}$ | `fimp_t_si` | impairment factor t\_si |  | \- | ✓ |
| $\mathrm{fimp}_{\mathrm{li\_cyp3a4}}$ | `fimp_li_cyp3a4` | individual factor activity CYP3A4 liver |  | \- | ✓ |
| $f_{\mathrm{fu\_uc\_lvn}}$ | `f_fu_uc_lvn` | unbound fraction of the centrifugal filtration relative to the fraction unbound lenvatinib | $2.86363636363636$ | \- | ✓ |
| $\mathrm{lag}_{\mathrm{ref\_lvn}}$ | `lag_ref_lvn` | dissolution lag time lenvatinib (fasted) \[min\] | $17.1015944705997$ | min | ✓ |
| $f_{\mathrm{lag\_fed\_lvn}}$ | `f_lag_fed_lvn` | fed effect on the dissolution lag time lenvatinib | $3.20451724732016$ | \- | ✓ |
| $\mathrm{Mr}_{\mathrm{lvn}}$ | `Mr_lvn` | molecular weight lvn \[g/mole\] | $426.86$ | g/mol | ✓ |
| $\mathrm{fu}_{\mathrm{ref\_lvn}}$ | `fu_ref_lvn` | reference fraction unbound lvn | $0.022$ | \- | ✓ |
| $\mathrm{fu}_{\mathrm{lvn}}$ | `fu_lvn` | fraction unbound lvn |  | \- | ✓ |
| $f_{\mathrm{reabsorbed\_lvn}}$ | `f_reabsorbed_lvn` | fraction reabsorbed lvn | $0.615933028472977$ | \- | ✓ |
| $\mathrm{Kp}_{\mathrm{lvn}}$ | `Kp_lvn` | tissue to plasma coefficient lvn | $0.317441113945087$ | \- | ✓ |
| $\mathrm{ftissue}_{\mathrm{lvn}}$ | `ftissue_lvn` | whole-body exchange lvn \[l/min\] | $13295.511915601$ | l/min | ✓ |
| $\mathrm{Vti}_{\mathrm{total\_ref\_lvn}}$ | `Vti_total_ref_lvn` | reference tissue volume of the organs lvn enters \[l\] | $53.7385631316714$ | l | ✓ |
| $\mathrm{Kbc}_{\mathrm{lvn}}$ | `Kbc_lvn` | blood cell to plasma coefficient lvn | $0.0697674418604649$ | \- | ✓ |
| $\mathrm{BP}_{\mathrm{lvn}}$ | `BP_lvn` | blood to plasma ratio lvn |  | \- | ✓ |
| $\mathrm{kslow}_{\mathrm{lvn}}$ | `kslow_lvn` | exchange of the slow pool lvn per litre of tissue \[1/min\] | $0.00054$ | 1/min | ✓ |
| $\mathrm{Kpslow}_{\mathrm{lvn}}$ | `Kpslow_lvn` | slow pool to tissue coefficient lvn | $3.2$ | \- | ✓ |
| $\mathrm{Mr}_{\mathrm{lvn\_m2}}$ | `Mr_lvn_m2` | molecular weight lvn\_m2 \[g/mole\] | $412.83$ | g/mol | ✓ |
| $\mathrm{fu}_{\mathrm{ref\_lvn\_m2}}$ | `fu_ref_lvn_m2` | reference fraction unbound lvn\_m2 | $1$ | \- | ✓ |
| $\mathrm{fu}_{\mathrm{lvn\_m2}}$ | `fu_lvn_m2` | fraction unbound lvn\_m2 |  | \- | ✓ |
| $f_{\mathrm{reabsorbed\_lvn\_m2}}$ | `f_reabsorbed_lvn_m2` | fraction reabsorbed lvn\_m2 | $0.101084059299212$ | \- | ✓ |
| $\mathrm{Kp}_{\mathrm{lvn\_m2}}$ | `Kp_lvn_m2` | tissue to plasma coefficient lvn\_m2 | $1$ | \- | ✓ |
| $\mathrm{BP}_{\mathrm{lvn\_m2}}$ | `BP_lvn_m2` | blood to plasma ratio lvn\_m2 |  | \- | ✓ |
| $\mathrm{Mr}_{\mathrm{lvn\_mx}}$ | `Mr_lvn_mx` | molecular weight lvn\_mx \[g/mole\] | $426.86$ | g/mol | ✓ |
| $\mathrm{fu}_{\mathrm{ref\_lvn\_mx}}$ | `fu_ref_lvn_mx` | reference fraction unbound lvn\_mx | $1$ | \- | ✓ |
| $\mathrm{fu}_{\mathrm{lvn\_mx}}$ | `fu_lvn_mx` | fraction unbound lvn\_mx |  | \- | ✓ |
| $f_{\mathrm{reabsorbed\_lvn\_mx}}$ | `f_reabsorbed_lvn_mx` | fraction reabsorbed lvn\_mx | $0.854946595170904$ | \- | ✓ |
| $\mathrm{Kp}_{\mathrm{lvn\_mx}}$ | `Kp_lvn_mx` | tissue to plasma coefficient lvn\_mx | $1$ | \- | ✓ |
| $\mathrm{BP}_{\mathrm{lvn\_mx}}$ | `BP_lvn_mx` | blood to plasma ratio lvn\_mx |  | \- | ✓ |
| $k_{\mathrm{bile}}$ | `k_bile` | transit bile to intestinal lumen \[1/min\] | $0.01$ | 1/min | ✓ |
| $\mathrm{ka}_{\mathrm{lvn}}$ | `ka_lvn` | absorption lvn \[1/hr\] | $3$ | 1/hr | ✓ |
| $\mathrm{ka}_{\mathrm{lvn\_m2}}$ | `ka_lvn_m2` | absorption lvn\_m2 \[1/hr\] | $0$ | 1/hr | ✓ |
| $\mathrm{ka}_{\mathrm{lvn\_mx}}$ | `ka_lvn_mx` | absorption lvn\_mx \[1/hr\] | $0$ | 1/hr | ✓ |
| $\mathrm{fabs}_{\mathrm{lvn}}$ | `fabs_lvn` | fraction absorbed lvn | $0.98$ | \- | ✓ |
| $\mathrm{FED}$ | `FED` | fed state (0 fasted, 1 fed) | $0$ | \- | ✓ |
| $\mathrm{IVDOSE}_{\mathrm{lvn}}$ | `IVDOSE_lvn` | intravenous dose lvn \[mg\] | $0$ | mg |  |
| $\mathrm{ti}_{\mathrm{lvn}}$ | `ti_lvn` | injection time lvn \[s\] | $10$ | s | ✓ |
| $\mathrm{Kiv}_{\mathrm{lvn}}$ | `Kiv_lvn` | injection rate lvn \[1/min\] |  | 1/min |  |
| $\mathrm{Ri}_{\mathrm{lvn}}$ | `Ri_lvn` | infusion rate lvn \[mg/min\] | $0$ | mg/min | ✓ |
| $\mathrm{PODOSE}_{\mathrm{lvn}}$ | `PODOSE_lvn` | oral dose lvn (tablet) \[mg\] | $0$ | mg |  |
| $\mathrm{t50}_{\mathrm{dis\_lvn}}$ | `t50_dis_lvn` | time of half dissolution lvn \[min\] | $91.2178908493184$ | min | ✓ |
| $\mathrm{shape}_{\mathrm{dis\_lvn}}$ | `shape_dis_lvn` | dissolution shape lvn | $0.86105928388742$ | \- | ✓ |
| $\mathrm{lag}_{\mathrm{dis\_lvn}}$ | `lag_dis_lvn` | dissolution lag time lvn \[min\] |  | min | ✓ |
| $\mathrm{SOLDOSE}_{\mathrm{lvn}}$ | `SOLDOSE_lvn` | oral dose lvn (solution) \[mg\] | $0$ | mg |  |
| $\mathrm{Ka}_{\mathrm{sol\_lvn}}$ | `Ka_sol_lvn` | application rate lvn (solution) \[1/hr\] | $60$ | 1/hr | ✓ |
| $w_{\mathrm{arm\_sk}}$ | `w_arm_sk` | weight of venous outflow of the skin in the arm vein | $0.7$ | \- | ✓ |
| $w_{\mathrm{arm\_mu}}$ | `w_arm_mu` | weight of venous outflow of the muscle in the arm vein | $0.3$ | \- | ✓ |
| $\mathrm{Car}_{\mathrm{free\_lvn}}$ | `Car_free_lvn` | unbound plasma concentration lvn arterial \[mM\] |  | mmol/l |  |
| $\mathrm{Car}_{\mathrm{blood\_lvn}}$ | `Car_blood_lvn` | blood concentration lvn arterial \[mM\] |  | mmol/l |  |
| $\mathrm{Cve}_{\mathrm{free\_lvn}}$ | `Cve_free_lvn` | unbound plasma concentration lvn venous \[mM\] |  | mmol/l |  |
| $\mathrm{Cve}_{\mathrm{blood\_lvn}}$ | `Cve_blood_lvn` | blood concentration lvn venous \[mM\] |  | mmol/l |  |
| $\mathrm{Cpo}_{\mathrm{free\_lvn}}$ | `Cpo_free_lvn` | unbound plasma concentration lvn portal \[mM\] |  | mmol/l |  |
| $\mathrm{Cpo}_{\mathrm{blood\_lvn}}$ | `Cpo_blood_lvn` | blood concentration lvn portal \[mM\] |  | mmol/l |  |
| $\mathrm{Chv}_{\mathrm{lvn}}$ | `Chv_lvn` | hepatic vein plasma concentration lvn \[mM\] |  | mmol/l |  |
| $\mathrm{Chv}_{\mathrm{free\_lvn}}$ | `Chv_free_lvn` | hepatic vein unbound plasma concentration lvn \[mM\] |  | mmol/l |  |
| $\mathrm{Chv}_{\mathrm{blood\_lvn}}$ | `Chv_blood_lvn` | hepatic vein blood concentration lvn \[mM\] |  | mmol/l |  |
| $\mathrm{Carm}_{\mathrm{lvn}}$ | `Carm_lvn` | arm vein plasma concentration lvn \[mM\] |  | mmol/l |  |
| $\mathrm{Carm}_{\mathrm{free\_lvn}}$ | `Carm_free_lvn` | arm vein unbound plasma concentration lvn \[mM\] |  | mmol/l |  |
| $\mathrm{Carm}_{\mathrm{blood\_lvn}}$ | `Carm_blood_lvn` | arm vein blood concentration lvn \[mM\] |  | mmol/l |  |
| $\mathrm{Car}_{\mathrm{free\_lvn\_m2}}$ | `Car_free_lvn_m2` | unbound plasma concentration lvn\_m2 arterial \[mM\] |  | mmol/l |  |
| $\mathrm{Car}_{\mathrm{blood\_lvn\_m2}}$ | `Car_blood_lvn_m2` | blood concentration lvn\_m2 arterial \[mM\] |  | mmol/l |  |
| $\mathrm{Cve}_{\mathrm{free\_lvn\_m2}}$ | `Cve_free_lvn_m2` | unbound plasma concentration lvn\_m2 venous \[mM\] |  | mmol/l |  |
| $\mathrm{Cve}_{\mathrm{blood\_lvn\_m2}}$ | `Cve_blood_lvn_m2` | blood concentration lvn\_m2 venous \[mM\] |  | mmol/l |  |
| $\mathrm{Cpo}_{\mathrm{free\_lvn\_m2}}$ | `Cpo_free_lvn_m2` | unbound plasma concentration lvn\_m2 portal \[mM\] |  | mmol/l |  |
| $\mathrm{Cpo}_{\mathrm{blood\_lvn\_m2}}$ | `Cpo_blood_lvn_m2` | blood concentration lvn\_m2 portal \[mM\] |  | mmol/l |  |
| $\mathrm{Chv}_{\mathrm{lvn\_m2}}$ | `Chv_lvn_m2` | hepatic vein plasma concentration lvn\_m2 \[mM\] |  | mmol/l |  |
| $\mathrm{Chv}_{\mathrm{free\_lvn\_m2}}$ | `Chv_free_lvn_m2` | hepatic vein unbound plasma concentration lvn\_m2 \[mM\] |  | mmol/l |  |
| $\mathrm{Chv}_{\mathrm{blood\_lvn\_m2}}$ | `Chv_blood_lvn_m2` | hepatic vein blood concentration lvn\_m2 \[mM\] |  | mmol/l |  |
| $\mathrm{Carm}_{\mathrm{lvn\_m2}}$ | `Carm_lvn_m2` | arm vein plasma concentration lvn\_m2 \[mM\] |  | mmol/l |  |
| $\mathrm{Carm}_{\mathrm{free\_lvn\_m2}}$ | `Carm_free_lvn_m2` | arm vein unbound plasma concentration lvn\_m2 \[mM\] |  | mmol/l |  |
| $\mathrm{Carm}_{\mathrm{blood\_lvn\_m2}}$ | `Carm_blood_lvn_m2` | arm vein blood concentration lvn\_m2 \[mM\] |  | mmol/l |  |
| $\mathrm{Car}_{\mathrm{free\_lvn\_mx}}$ | `Car_free_lvn_mx` | unbound plasma concentration lvn\_mx arterial \[mM\] |  | mmol/l |  |
| $\mathrm{Car}_{\mathrm{blood\_lvn\_mx}}$ | `Car_blood_lvn_mx` | blood concentration lvn\_mx arterial \[mM\] |  | mmol/l |  |
| $\mathrm{Cve}_{\mathrm{free\_lvn\_mx}}$ | `Cve_free_lvn_mx` | unbound plasma concentration lvn\_mx venous \[mM\] |  | mmol/l |  |
| $\mathrm{Cve}_{\mathrm{blood\_lvn\_mx}}$ | `Cve_blood_lvn_mx` | blood concentration lvn\_mx venous \[mM\] |  | mmol/l |  |
| $\mathrm{Cpo}_{\mathrm{free\_lvn\_mx}}$ | `Cpo_free_lvn_mx` | unbound plasma concentration lvn\_mx portal \[mM\] |  | mmol/l |  |
| $\mathrm{Cpo}_{\mathrm{blood\_lvn\_mx}}$ | `Cpo_blood_lvn_mx` | blood concentration lvn\_mx portal \[mM\] |  | mmol/l |  |
| $\mathrm{Chv}_{\mathrm{lvn\_mx}}$ | `Chv_lvn_mx` | hepatic vein plasma concentration lvn\_mx \[mM\] |  | mmol/l |  |
| $\mathrm{Chv}_{\mathrm{free\_lvn\_mx}}$ | `Chv_free_lvn_mx` | hepatic vein unbound plasma concentration lvn\_mx \[mM\] |  | mmol/l |  |
| $\mathrm{Chv}_{\mathrm{blood\_lvn\_mx}}$ | `Chv_blood_lvn_mx` | hepatic vein blood concentration lvn\_mx \[mM\] |  | mmol/l |  |
| $\mathrm{Carm}_{\mathrm{lvn\_mx}}$ | `Carm_lvn_mx` | arm vein plasma concentration lvn\_mx \[mM\] |  | mmol/l |  |
| $\mathrm{Carm}_{\mathrm{free\_lvn\_mx}}$ | `Carm_free_lvn_mx` | arm vein unbound plasma concentration lvn\_mx \[mM\] |  | mmol/l |  |
| $\mathrm{Carm}_{\mathrm{blood\_lvn\_mx}}$ | `Carm_blood_lvn_mx` | arm vein blood concentration lvn\_mx \[mM\] |  | mmol/l |  |
| $\mathrm{Carm}_{\mathrm{free\_uc\_lvn}}$ | `Carm_free_uc_lvn` | unbound lenvatinib, centrifugal filtration (arm vein plasma) |  | mmol/l |  |
| $\mathrm{Carm}_{\mathrm{lvntot}}$ | `Carm_lvntot` | lenvatinib and metabolites (arm vein plasma) |  | mmol/l |  |
| $\mathrm{Aurine}_{\mathrm{lvntot}}$ | `Aurine_lvntot` | lenvatinib and metabolites (urine) |  | mmol |  |
| $\mathrm{Afeces}_{\mathrm{lvntot}}$ | `Afeces_lvntot` | lenvatinib and metabolites (feces) |  | mmol |  |
| $\mathrm{Cout}_{\mathrm{lu\_lvn}}$ | `Cout_lu_lvn` | outflow plasma concentration lvn lung \[mM\] |  | mmol/l |  |
| $\mathrm{LU}_{\mathrm{\_PS\_lvn}}$ | `LU__PS_lvn` | exchange plasma and tissue lvn \[l/min\] |  | l/min | ✓ |
| $\mathrm{LU}_{\mathrm{\_Cu\_ti\_lvn}}$ | `LU__Cu_ti_lvn` | unbound concentration lvn tissue lung \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{lu\_lvn\_m2}}$ | `Cout_lu_lvn_m2` | outflow plasma concentration lvn\_m2 lung \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{lu\_lvn\_mx}}$ | `Cout_lu_lvn_mx` | outflow plasma concentration lvn\_mx lung \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{he\_lvn}}$ | `Cout_he_lvn` | outflow plasma concentration lvn heart \[mM\] |  | mmol/l |  |
| $\mathrm{HE}_{\mathrm{\_PS\_lvn}}$ | `HE__PS_lvn` | exchange plasma and tissue lvn \[l/min\] |  | l/min | ✓ |
| $\mathrm{HE}_{\mathrm{\_Cu\_ti\_lvn}}$ | `HE__Cu_ti_lvn` | unbound concentration lvn tissue heart \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{he\_lvn\_m2}}$ | `Cout_he_lvn_m2` | outflow plasma concentration lvn\_m2 heart \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{he\_lvn\_mx}}$ | `Cout_he_lvn_mx` | outflow plasma concentration lvn\_mx heart \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{br\_lvn}}$ | `Cout_br_lvn` | outflow plasma concentration lvn brain \[mM\] |  | mmol/l |  |
| $\mathrm{BR}_{\mathrm{\_PS\_lvn}}$ | `BR__PS_lvn` | exchange plasma and tissue lvn \[l/min\] |  | l/min | ✓ |
| $\mathrm{BR}_{\mathrm{\_Cu\_ti\_lvn}}$ | `BR__Cu_ti_lvn` | unbound concentration lvn tissue brain \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{br\_lvn\_m2}}$ | `Cout_br_lvn_m2` | outflow plasma concentration lvn\_m2 brain \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{br\_lvn\_mx}}$ | `Cout_br_lvn_mx` | outflow plasma concentration lvn\_mx brain \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{li\_lvn}}$ | `Cout_li_lvn` | outflow plasma concentration lvn liver \[mM\] |  | mmol/l |  |
| $\mathrm{LI}_{\mathrm{\_PS\_lvn}}$ | `LI__PS_lvn` | exchange plasma and tissue lvn \[l/min\] |  | l/min | ✓ |
| $\mathrm{LI}_{\mathrm{\_Cu\_ti\_lvn}}$ | `LI__Cu_ti_lvn` | unbound concentration lvn tissue liver \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{li\_lvn\_m2}}$ | `Cout_li_lvn_m2` | outflow plasma concentration lvn\_m2 liver \[mM\] |  | mmol/l |  |
| $\mathrm{LI}_{\mathrm{\_f\_water\_int}}$ | `LI__f_water_int` | water fraction interstitial fluid | $0.93049$ | \- | ✓ |
| $\mathrm{LI}_{\mathrm{\_f\_water\_pls}}$ | `LI__f_water_pls` | water fraction plasma | $0.93049$ | \- | ✓ |
| $\mathrm{LI}_{\mathrm{\_r\_protein\_int\_pls}}$ | `LI__r_protein_int_pls` | protein of the interstitial fluid relative to plasma | $0.37$ | \- | ✓ |
| $\mathrm{LI}_{\mathrm{\_K\_int\_pls\_lvn\_m2}}$ | `LI__K_int_pls_lvn_m2` | interstitial to plasma coefficient lvn\_m2 |  | \- | ✓ |
| $\mathrm{LI}_{\mathrm{\_K\_cell\_pls\_lvn\_m2}}$ | `LI__K_cell_pls_lvn_m2` | intracellular to plasma coefficient lvn\_m2 |  | \- | ✓ |
| $\mathrm{LI}_{\mathrm{\_k\_vas}}$ | `LI__k_vas` | exchange plasma and interstitium per organ volume \[1/min\] | $1000$ | 1/min | ✓ |
| $\mathrm{LI}_{\mathrm{\_PS\_vas}}$ | `LI__PS_vas` | exchange plasma and interstitium \[l/min\] |  | l/min | ✓ |
| $\mathrm{LI}_{\mathrm{\_kps\_lvn\_m2}}$ | `LI__kps_lvn_m2` | exchange per volume plasma and tissue lvn\_m2 \[1/min\] | $662.44635193133$ | 1/min | ✓ |
| $\mathrm{LI}_{\mathrm{\_PS\_lvn\_m2}}$ | `LI__PS_lvn_m2` | exchange plasma and tissue lvn\_m2 \[l/min\] |  | l/min | ✓ |
| $\mathrm{LI}_{\mathrm{\_Cu\_is\_lvn\_m2}}$ | `LI__Cu_is_lvn_m2` | unbound concentration lvn\_m2 interstitium liver \[mM\] |  | mmol/l |  |
| $\mathrm{LI}_{\mathrm{\_Cu\_ic\_lvn\_m2}}$ | `LI__Cu_ic_lvn_m2` | unbound concentration lvn\_m2 intracellular space liver \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{li\_lvn\_mx}}$ | `Cout_li_lvn_mx` | outflow plasma concentration lvn\_mx liver \[mM\] |  | mmol/l |  |
| $\mathrm{LI}_{\mathrm{\_K\_int\_pls\_lvn\_mx}}$ | `LI__K_int_pls_lvn_mx` | interstitial to plasma coefficient lvn\_mx |  | \- | ✓ |
| $\mathrm{LI}_{\mathrm{\_K\_cell\_pls\_lvn\_mx}}$ | `LI__K_cell_pls_lvn_mx` | intracellular to plasma coefficient lvn\_mx |  | \- | ✓ |
| $\mathrm{LI}_{\mathrm{\_kps\_lvn\_mx}}$ | `LI__kps_lvn_mx` | exchange per volume plasma and tissue lvn\_mx \[1/min\] | $662.44635193133$ | 1/min | ✓ |
| $\mathrm{LI}_{\mathrm{\_PS\_lvn\_mx}}$ | `LI__PS_lvn_mx` | exchange plasma and tissue lvn\_mx \[l/min\] |  | l/min | ✓ |
| $\mathrm{LI}_{\mathrm{\_Cu\_is\_lvn\_mx}}$ | `LI__Cu_is_lvn_mx` | unbound concentration lvn\_mx interstitium liver \[mM\] |  | mmol/l |  |
| $\mathrm{LI}_{\mathrm{\_Cu\_ic\_lvn\_mx}}$ | `LI__Cu_ic_lvn_mx` | unbound concentration lvn\_mx intracellular space liver \[mM\] |  | mmol/l |  |
| $\mathrm{LI}_{\mathrm{\_f\_cyp3a4}}$ | `LI__f_cyp3a4` | activity CYP3A4 | $1$ | \- | ✓ |
| $\mathrm{LI}_{\mathrm{\_LVN2M2\_k}}$ | `LI__LVN2M2_k` | clearance per volume LVN2M2 \[1/min\] | $0.232224081402918$ | 1/min | ✓ |
| $\mathrm{LI}_{\mathrm{\_LVN2MX\_k}}$ | `LI__LVN2MX_k` | clearance per volume LVN2MX \[1/min\] | $2.05820636016692$ | 1/min | ✓ |
| $\mathrm{LI}_{\mathrm{\_LVN2M3\_k}}$ | `LI__LVN2M3_k` | clearance per volume LVN2M3 \[1/min\] |  | 1/min | ✓ |
| $\mathrm{LI}_{\mathrm{\_LVN2M3\_k\_ratio}}$ | `LI__LVN2M3_k_ratio` | ratio LVN2M3\_k to LVN2MX\_k | $0.0989010989010989$ | \- | ✓ |
| $\mathrm{LI}_{\mathrm{\_M2EXBI\_k}}$ | `LI__M2EXBI_k` | clearance per volume M2EXBI \[1/min\] | $1.77998648208887$ | 1/min | ✓ |
| $\mathrm{LI}_{\mathrm{\_MXEXBI\_k}}$ | `LI__MXEXBI_k` | clearance per volume MXEXBI \[1/min\] | $0.0208451316665191$ | 1/min | ✓ |
| $\mathrm{Cout}_{\mathrm{ki\_lvn}}$ | `Cout_ki_lvn` | outflow plasma concentration lvn kidney \[mM\] |  | mmol/l |  |
| $\mathrm{KI}_{\mathrm{\_PS\_lvn}}$ | `KI__PS_lvn` | exchange plasma and tissue lvn \[l/min\] |  | l/min | ✓ |
| $\mathrm{KI}_{\mathrm{\_Cu\_ti\_lvn}}$ | `KI__Cu_ti_lvn` | unbound concentration lvn tissue kidney \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{ki\_lvn\_m2}}$ | `Cout_ki_lvn_m2` | outflow plasma concentration lvn\_m2 kidney \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{ki\_lvn\_mx}}$ | `Cout_ki_lvn_mx` | outflow plasma concentration lvn\_mx kidney \[mM\] |  | mmol/l |  |
| $\mathrm{Rurine}_{\mathrm{lvn}}$ | `Rurine_lvn` | urinary excretion rate lvn \[mmole/min\] |  | mmol/min |  |
| $\mathrm{Rurine}_{\mathrm{lvn\_m2}}$ | `Rurine_lvn_m2` | urinary excretion rate lvn\_m2 \[mmole/min\] |  | mmol/min |  |
| $\mathrm{Rurine}_{\mathrm{lvn\_mx}}$ | `Rurine_lvn_mx` | urinary excretion rate lvn\_mx \[mmole/min\] |  | mmol/min |  |
| $\mathrm{Cout}_{\mathrm{st\_lvn}}$ | `Cout_st_lvn` | outflow plasma concentration lvn stomach \[mM\] |  | mmol/l |  |
| $\mathrm{ST}_{\mathrm{\_PS\_lvn}}$ | `ST__PS_lvn` | exchange plasma and tissue lvn \[l/min\] |  | l/min | ✓ |
| $\mathrm{ST}_{\mathrm{\_Cu\_ti\_lvn}}$ | `ST__Cu_ti_lvn` | unbound concentration lvn tissue stomach \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{st\_lvn\_m2}}$ | `Cout_st_lvn_m2` | outflow plasma concentration lvn\_m2 stomach \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{st\_lvn\_mx}}$ | `Cout_st_lvn_mx` | outflow plasma concentration lvn\_mx stomach \[mM\] |  | mmol/l |  |
| $\mathrm{GU}_{\mathrm{\_Vgu}}$ | `GU__Vgu` | volume intestine \[l\] |  | l | ✓ |
| $\mathrm{GU}_{\mathrm{\_f\_vas\_gu}}$ | `GU__f_vas_gu` | vascular fraction intestine |  | \- | ✓ |
| $\mathrm{GU}_{\mathrm{\_T\_st}}$ | `GU__T_st` | transit time stomach \[min\] | $22.79$ | min | ✓ |
| $\mathrm{GU}_{\mathrm{\_T\_du}}$ | `GU__T_du` | transit time duodenum \[min\] | $14.3$ | min | ✓ |
| $\mathrm{GU}_{\mathrm{\_f\_area\_du}}$ | `GU__f_area_du` | absorption area factor duodenum | $1$ | \- | ✓ |
| $\mathrm{GU}_{\mathrm{\_T\_jej1}}$ | `GU__T_jej1` | transit time upper jejunum \[min\] | $35.74$ | min | ✓ |
| $\mathrm{GU}_{\mathrm{\_f\_area\_jej1}}$ | `GU__f_area_jej1` | absorption area factor upper jejunum | $1$ | \- | ✓ |
| $\mathrm{GU}_{\mathrm{\_T\_jej2}}$ | `GU__T_jej2` | transit time lower jejunum \[min\] | $35.74$ | min | ✓ |
| $\mathrm{GU}_{\mathrm{\_f\_area\_jej2}}$ | `GU__f_area_jej2` | absorption area factor lower jejunum | $1$ | \- | ✓ |
| $\mathrm{GU}_{\mathrm{\_T\_ile1}}$ | `GU__T_ile1` | transit time upper ileum \[min\] | $53.11$ | min | ✓ |
| $\mathrm{GU}_{\mathrm{\_f\_area\_ile1}}$ | `GU__f_area_ile1` | absorption area factor upper ileum | $1$ | \- | ✓ |
| $\mathrm{GU}_{\mathrm{\_T\_ile2}}$ | `GU__T_ile2` | transit time lower ileum \[min\] | $53.11$ | min | ✓ |
| $\mathrm{GU}_{\mathrm{\_f\_area\_ile2}}$ | `GU__f_area_ile2` | absorption area factor lower ileum | $1$ | \- | ✓ |
| $\mathrm{GU}_{\mathrm{\_T\_cae}}$ | `GU__T_cae` | transit time caecum \[min\] | $339$ | min | ✓ |
| $\mathrm{GU}_{\mathrm{\_f\_area\_cae}}$ | `GU__f_area_cae` | absorption area factor caecum | $0.0362$ | \- | ✓ |
| $\mathrm{GU}_{\mathrm{\_T\_asc}}$ | `GU__T_asc` | transit time colon ascendens \[min\] | $339$ | min | ✓ |
| $\mathrm{GU}_{\mathrm{\_f\_area\_asc}}$ | `GU__f_area_asc` | absorption area factor colon ascendens | $0.0362$ | \- | ✓ |
| $\mathrm{GU}_{\mathrm{\_T\_tra}}$ | `GU__T_tra` | transit time colon transversum \[min\] | $342$ | min | ✓ |
| $\mathrm{GU}_{\mathrm{\_f\_area\_tra}}$ | `GU__f_area_tra` | absorption area factor colon transversum | $0.0362$ | \- | ✓ |
| $\mathrm{GU}_{\mathrm{\_T\_des}}$ | `GU__T_des` | transit time colon descendens \[min\] | $342$ | min | ✓ |
| $\mathrm{GU}_{\mathrm{\_f\_area\_des}}$ | `GU__f_area_des` | absorption area factor colon descendens | $0.0362$ | \- | ✓ |
| $\mathrm{GU}_{\mathrm{\_T\_sig}}$ | `GU__T_sig` | transit time colon sigmoid \[min\] | $372$ | min | ✓ |
| $\mathrm{GU}_{\mathrm{\_f\_area\_sig}}$ | `GU__f_area_sig` | absorption area factor colon sigmoid | $0.0362$ | \- | ✓ |
| $\mathrm{GU}_{\mathrm{\_T\_rec}}$ | `GU__T_rec` | transit time rectum \[min\] | $372$ | min | ✓ |
| $\mathrm{GU}_{\mathrm{\_f\_area\_rec}}$ | `GU__f_area_rec` | absorption area factor rectum | $0.0362$ | \- | ✓ |
| $\mathrm{GU}_{\mathrm{\_T\_st\_fed}}$ | `GU__T_st_fed` | transit time stomach fed \[min\] | $63.48$ | min | ✓ |
| $\mathrm{Cout}_{\mathrm{si\_lvn}}$ | `Cout_si_lvn` | outflow plasma concentration lvn small intestine \[mM\] |  | mmol/l |  |
| $\mathrm{GU}_{\mathrm{\_Qgu}}$ | `GU__Qgu` | blood flow intestine \[l/min\] |  | l/min | ✓ |
| $\mathrm{GU}_{\mathrm{\_PS\_lvn}}$ | `GU__PS_lvn` | exchange plasma and tissue lvn \[l/min\] |  | l/min | ✓ |
| $\mathrm{GU}_{\mathrm{\_Cu\_ti\_lvn}}$ | `GU__Cu_ti_lvn` | unbound concentration lvn tissue small intestine \[mM\] |  | mmol/l |  |
| $\mathrm{GU}_{\mathrm{\_u\_dis\_lvn}}$ | `GU__u_dis_lvn` | onset of the dissolution lvn \[-\] |  | \- |  |
| $\mathrm{GU}_{\mathrm{\_tau\_dis\_lvn}}$ | `GU__tau_dis_lvn` | time since the lag time of the dissolution lvn \[min\] |  | min |  |
| $\mathrm{GU}_{\mathrm{\_fon\_dis\_lvn}}$ | `GU__fon_dis_lvn` | onset factor of the dissolution lvn \[-\] |  | \- |  |
| $\mathrm{GU}_{\mathrm{\_kdis\_lvn}}$ | `GU__kdis_lvn` | dissolution rate lvn \[1/min\] |  | 1/min |  |
| $\mathrm{GU}_{\mathrm{\_W\_dis\_lvn}}$ | `GU__W_dis_lvn` | age-weighted undissolved amount lvn \[mmole\*min\] | $0$ | mmol·min |  |
| $\mathrm{GU}_{\mathrm{\_age\_dis\_lvn}}$ | `GU__age_dis_lvn` | mean time since the dose of the undissolved drug lvn \[min\] |  | min |  |
| $\mathrm{Cout}_{\mathrm{si\_lvn\_m2}}$ | `Cout_si_lvn_m2` | outflow plasma concentration lvn\_m2 small intestine \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{si\_lvn\_mx}}$ | `Cout_si_lvn_mx` | outflow plasma concentration lvn\_mx small intestine \[mM\] |  | mmol/l |  |
| $T_{\mathrm{st\_eff}}$ | `T_st_eff` | transit time stomach \[min\] |  | min | ✓ |
| $\mathrm{Cout}_{\mathrm{sp\_lvn}}$ | `Cout_sp_lvn` | outflow plasma concentration lvn spleen \[mM\] |  | mmol/l |  |
| $\mathrm{SP}_{\mathrm{\_PS\_lvn}}$ | `SP__PS_lvn` | exchange plasma and tissue lvn \[l/min\] |  | l/min | ✓ |
| $\mathrm{SP}_{\mathrm{\_Cu\_ti\_lvn}}$ | `SP__Cu_ti_lvn` | unbound concentration lvn tissue spleen \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{sp\_lvn\_m2}}$ | `Cout_sp_lvn_m2` | outflow plasma concentration lvn\_m2 spleen \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{sp\_lvn\_mx}}$ | `Cout_sp_lvn_mx` | outflow plasma concentration lvn\_mx spleen \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{pa\_lvn}}$ | `Cout_pa_lvn` | outflow plasma concentration lvn pancreas \[mM\] |  | mmol/l |  |
| $\mathrm{PA}_{\mathrm{\_PS\_lvn}}$ | `PA__PS_lvn` | exchange plasma and tissue lvn \[l/min\] |  | l/min | ✓ |
| $\mathrm{PA}_{\mathrm{\_Cu\_ti\_lvn}}$ | `PA__Cu_ti_lvn` | unbound concentration lvn tissue pancreas \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{pa\_lvn\_m2}}$ | `Cout_pa_lvn_m2` | outflow plasma concentration lvn\_m2 pancreas \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{pa\_lvn\_mx}}$ | `Cout_pa_lvn_mx` | outflow plasma concentration lvn\_mx pancreas \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{mu\_lvn}}$ | `Cout_mu_lvn` | outflow plasma concentration lvn muscle \[mM\] |  | mmol/l |  |
| $\mathrm{MU}_{\mathrm{\_PS\_lvn}}$ | `MU__PS_lvn` | exchange plasma and tissue lvn \[l/min\] |  | l/min | ✓ |
| $\mathrm{MU}_{\mathrm{\_Cu\_ti\_lvn}}$ | `MU__Cu_ti_lvn` | unbound concentration lvn tissue muscle \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{mu\_lvn\_m2}}$ | `Cout_mu_lvn_m2` | outflow plasma concentration lvn\_m2 muscle \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{mu\_lvn\_mx}}$ | `Cout_mu_lvn_mx` | outflow plasma concentration lvn\_mx muscle \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{sk\_lvn}}$ | `Cout_sk_lvn` | outflow plasma concentration lvn skin \[mM\] |  | mmol/l |  |
| $\mathrm{SK}_{\mathrm{\_PS\_lvn}}$ | `SK__PS_lvn` | exchange plasma and tissue lvn \[l/min\] |  | l/min | ✓ |
| $\mathrm{SK}_{\mathrm{\_Cu\_ti\_lvn}}$ | `SK__Cu_ti_lvn` | unbound concentration lvn tissue skin \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{sk\_lvn\_m2}}$ | `Cout_sk_lvn_m2` | outflow plasma concentration lvn\_m2 skin \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{sk\_lvn\_mx}}$ | `Cout_sk_lvn_mx` | outflow plasma concentration lvn\_mx skin \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{ad\_lvn}}$ | `Cout_ad_lvn` | outflow plasma concentration lvn adipose \[mM\] |  | mmol/l |  |
| $\mathrm{AD}_{\mathrm{\_PS\_lvn}}$ | `AD__PS_lvn` | exchange plasma and tissue lvn \[l/min\] |  | l/min | ✓ |
| $\mathrm{AD}_{\mathrm{\_Cu\_ti\_lvn}}$ | `AD__Cu_ti_lvn` | unbound concentration lvn tissue adipose \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{ad\_lvn\_m2}}$ | `Cout_ad_lvn_m2` | outflow plasma concentration lvn\_m2 adipose \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{ad\_lvn\_mx}}$ | `Cout_ad_lvn_mx` | outflow plasma concentration lvn\_mx adipose \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{bo\_lvn}}$ | `Cout_bo_lvn` | outflow plasma concentration lvn bone \[mM\] |  | mmol/l |  |
| $\mathrm{BO}_{\mathrm{\_PS\_lvn}}$ | `BO__PS_lvn` | exchange plasma and tissue lvn \[l/min\] |  | l/min | ✓ |
| $\mathrm{BO}_{\mathrm{\_Cu\_ti\_lvn}}$ | `BO__Cu_ti_lvn` | unbound concentration lvn tissue bone \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{bo\_lvn\_m2}}$ | `Cout_bo_lvn_m2` | outflow plasma concentration lvn\_m2 bone \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{bo\_lvn\_mx}}$ | `Cout_bo_lvn_mx` | outflow plasma concentration lvn\_mx bone \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{go\_lvn}}$ | `Cout_go_lvn` | outflow plasma concentration lvn gonads \[mM\] |  | mmol/l |  |
| $\mathrm{GO}_{\mathrm{\_PS\_lvn}}$ | `GO__PS_lvn` | exchange plasma and tissue lvn \[l/min\] |  | l/min | ✓ |
| $\mathrm{GO}_{\mathrm{\_Cu\_ti\_lvn}}$ | `GO__Cu_ti_lvn` | unbound concentration lvn tissue gonads \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{go\_lvn\_m2}}$ | `Cout_go_lvn_m2` | outflow plasma concentration lvn\_m2 gonads \[mM\] |  | mmol/l |  |
| $\mathrm{Cout}_{\mathrm{go\_lvn\_mx}}$ | `Cout_go_lvn_mx` | outflow plasma concentration lvn\_mx gonads \[mM\] |  | mmol/l |  |
| $\mathrm{PD}_{\mathrm{\_IC50\_lvn}}$ | `PD__IC50_lvn` | IC50 lenvatinib | $4 \times 10^{-6}$ | mmol/l | ✓ |
| $\mathrm{PD}_{\mathrm{\_I\_lvn}}$ | `PD__I_lvn` | inhibition of the receptor kinases |  | \- |  |
| $\mathrm{PD}_{\mathrm{\_VEGF\_ref}}$ | `PD__VEGF_ref` | VEGF reference | $270$ | ng/l | ✓ |
| $\mathrm{PD}_{\mathrm{\_Emax\_VEGF}}$ | `PD__Emax_VEGF` | relative maximal effect VEGF (magnitude) | $0.732302434726923$ | \- | ✓ |
| $\mathrm{PD}_{\mathrm{\_kout\_VEGF}}$ | `PD__kout_VEGF` | elimination rate constant VEGF | $0.000481352208722184$ | 1/min | ✓ |
| $\mathrm{PD}_{\mathrm{\_VEGF}}$ | `PD__VEGF` | VEGF |  | ng/l |  |
| $\mathrm{PD}_{\mathrm{\_VEGF\_ratio}}$ | `PD__VEGF_ratio` | VEGF ratio | $1$ | \- |  |
| $\mathrm{PD}_{\mathrm{\_VEGF\_change}}$ | `PD__VEGF_change` | VEGF change |  | ng/l |  |
| $\mathrm{PD}_{\mathrm{\_VEGF\_relchange}}$ | `PD__VEGF_relchange` | VEGF relative change |  | \- |  |
| $\mathrm{PD}_{\mathrm{\_ANG2\_ref}}$ | `PD__ANG2_ref` | ANG2 reference | $4800$ | ng/l | ✓ |
| $\mathrm{PD}_{\mathrm{\_Emax\_ANG2}}$ | `PD__Emax_ANG2` | relative maximal effect ANG2 (magnitude) | $0.802811451396302$ | \- | ✓ |
| $\mathrm{PD}_{\mathrm{\_kout\_ANG2}}$ | `PD__kout_ANG2` | elimination rate constant ANG2 | $0.000481352208722184$ | 1/min | ✓ |
| $\mathrm{PD}_{\mathrm{\_ANG2}}$ | `PD__ANG2` | ANG2 |  | ng/l |  |
| $\mathrm{PD}_{\mathrm{\_ANG2\_ratio}}$ | `PD__ANG2_ratio` | ANG2 ratio | $1$ | \- |  |
| $\mathrm{PD}_{\mathrm{\_ANG2\_change}}$ | `PD__ANG2_change` | ANG2 change |  | ng/l |  |
| $\mathrm{PD}_{\mathrm{\_ANG2\_relchange}}$ | `PD__ANG2_relchange` | ANG2 relative change |  | \- |  |
| $\mathrm{PD}_{\mathrm{\_FGF19\_ref}}$ | `PD__FGF19_ref` | FGF19 reference | $250$ | ng/l | ✓ |
| $\mathrm{PD}_{\mathrm{\_Emax\_FGF19}}$ | `PD__Emax_FGF19` | relative maximal effect FGF19 (magnitude) | $0.893546270673896$ | \- | ✓ |
| $\mathrm{PD}_{\mathrm{\_kout\_FGF19}}$ | `PD__kout_FGF19` | elimination rate constant FGF19 | $2.82273647842106 \times 10^{-5}$ | 1/min | ✓ |
| $\mathrm{PD}_{\mathrm{\_FGF19}}$ | `PD__FGF19` | FGF19 |  | ng/l |  |
| $\mathrm{PD}_{\mathrm{\_FGF19\_ratio}}$ | `PD__FGF19_ratio` | FGF19 ratio | $1$ | \- |  |
| $\mathrm{PD}_{\mathrm{\_FGF19\_change}}$ | `PD__FGF19_change` | FGF19 change |  | ng/l |  |
| $\mathrm{PD}_{\mathrm{\_FGF19\_relchange}}$ | `PD__FGF19_relchange` | FGF19 relative change |  | \- |  |
| $\mathrm{PD}_{\mathrm{\_FGF23\_ref}}$ | `PD__FGF23_ref` | FGF23 reference | $60$ | ng/l | ✓ |
| $\mathrm{PD}_{\mathrm{\_Emax\_FGF23}}$ | `PD__Emax_FGF23` | relative maximal effect FGF23 (magnitude) | $0.679076409666116$ | \- | ✓ |
| $\mathrm{PD}_{\mathrm{\_kout\_FGF23}}$ | `PD__kout_FGF23` | elimination rate constant FGF23 | $3.48883125404018 \times 10^{-5}$ | 1/min | ✓ |
| $\mathrm{PD}_{\mathrm{\_FGF23}}$ | `PD__FGF23` | FGF23 |  | ng/l |  |
| $\mathrm{PD}_{\mathrm{\_FGF23\_ratio}}$ | `PD__FGF23_ratio` | FGF23 ratio | $1$ | \- |  |
| $\mathrm{PD}_{\mathrm{\_FGF23\_change}}$ | `PD__FGF23_change` | FGF23 change |  | ng/l |  |
| $\mathrm{PD}_{\mathrm{\_FGF23\_relchange}}$ | `PD__FGF23_relchange` | FGF23 relative change |  | \- |  |
| $\mathrm{PD}_{\mathrm{\_kg\_tumor}}$ | `PD__kg_tumor` | growth rate constant thyroid tumour | $1.9958180572443 \times 10^{-6}$ | 1/min | ✓ |
| $\mathrm{PD}_{\mathrm{\_kd\_tumor}}$ | `PD__kd_tumor` | maximal kill rate constant sensitive thyroid tumour | $0.000286510906473574$ | 1/min | ✓ |
| $\mathrm{PD}_{\mathrm{\_f\_res\_tumor}}$ | `PD__f_res_tumor` | resistant fraction of the thyroid tumour at baseline | $0.353233244593858$ | \- | ✓ |
| $\mathrm{PD}_{\mathrm{\_Emax\_growth\_tumor}}$ | `PD__Emax_growth_tumor` | maximal inhibition of the growth of the resistant thyroid tumour | $3.34019542124883$ | \- | ✓ |
| $\mathrm{PD}_{\mathrm{\_k\_clear\_tumor}}$ | `PD__k_clear_tumor` | clearance rate constant dead thyroid tumour tissue | $2.26434506495311 \times 10^{-5}$ | 1/min | ✓ |
| $\mathrm{PD}_{\mathrm{\_kout\_Tg}}$ | `PD__kout_Tg` | elimination rate constant thyroglobulin | $0.000177730046297422$ | 1/min | ✓ |
| $\mathrm{PD}_{\mathrm{\_Vs\_tumor}}$ | `PD__Vs_tumor` | viable sensitive thyroid tumour (relative volume) | $\mathrm{NaN}$ | \- |  |
| $\mathrm{PD}_{\mathrm{\_Vr\_tumor}}$ | `PD__Vr_tumor` | viable resistant thyroid tumour (relative volume) | $\mathrm{NaN}$ | \- |  |
| $\mathrm{PD}_{\mathrm{\_D\_tumor}}$ | `PD__D_tumor` | dead thyroid tumour tissue (relative volume) | $0$ | \- |  |
| $\mathrm{PD}_{\mathrm{\_V\_viable\_tumor}}$ | `PD__V_viable_tumor` | viable thyroid tumour (relative volume) |  | \- |  |
| $\mathrm{PD}_{\mathrm{\_V\_tumor}}$ | `PD__V_tumor` | thyroid tumour (relative volume) |  | \- |  |
| $\mathrm{PD}_{\mathrm{\_SLD\_ratio}}$ | `PD__SLD_ratio` | sum of target lesion diameters ratio |  | \- |  |
| $\mathrm{PD}_{\mathrm{\_SLD\_relchange}}$ | `PD__SLD_relchange` | sum of target lesion diameters relative change |  | \- |  |
| $\mathrm{PD}_{\mathrm{\_SLDv\_ratio}}$ | `PD__SLDv_ratio` | sum of viable target lesion diameters ratio |  | \- |  |
| $\mathrm{PD}_{\mathrm{\_SLDv\_relchange}}$ | `PD__SLDv_relchange` | sum of viable target lesion diameters relative change |  | \- |  |
| $\mathrm{PD}_{\mathrm{\_Tg\_ratio}}$ | `PD__Tg_ratio` | thyroglobulin ratio | $1$ | \- |  |
| $\mathrm{PD}_{\mathrm{\_Tg\_relchange}}$ | `PD__Tg_relchange` | thyroglobulin relative change |  | \- |  |

## Initial values and assignment rules

The model starts with these values at $t = 0$.

$$
\begin{aligned}
\mathrm{Car}_{\mathrm{lvn}} &= 0 \\[1ex]
\mathrm{Car}_{\mathrm{lvn\_m2}} &= 0 \\[1ex]
\mathrm{Car}_{\mathrm{lvn\_mx}} &= 0 \\[1ex]
\mathrm{Cve}_{\mathrm{lvn}} &= 0 \\[1ex]
\mathrm{Cve}_{\mathrm{lvn\_m2}} &= 0 \\[1ex]
\mathrm{Cve}_{\mathrm{lvn\_mx}} &= 0 \\[1ex]
\mathrm{Cpo}_{\mathrm{lvn}} &= 0 \\[1ex]
\mathrm{Cpo}_{\mathrm{lvn\_m2}} &= 0 \\[1ex]
\mathrm{Cpo}_{\mathrm{lvn\_mx}} &= 0 \\[1ex]
\mathrm{Aurine}_{\mathrm{lvn}} &= 0 \\[1ex]
\mathrm{Afeces}_{\mathrm{lvn}} &= 0 \\[1ex]
\mathrm{Cbile}_{\mathrm{lvn}} &= 0 \\[1ex]
\mathrm{Aurine}_{\mathrm{lvn\_m2}} &= 0 \\[1ex]
\mathrm{Afeces}_{\mathrm{lvn\_m2}} &= 0 \\[1ex]
\mathrm{Cbile}_{\mathrm{lvn\_m2}} &= 0 \\[1ex]
\mathrm{Aurine}_{\mathrm{lvn\_mx}} &= 0 \\[1ex]
\mathrm{Afeces}_{\mathrm{lvn\_mx}} &= 0 \\[1ex]
\mathrm{Cbile}_{\mathrm{lvn\_mx}} &= 0 \\[1ex]
\mathrm{LU}_{\mathrm{\_Cpl\_lvn}} &= 0 \\[1ex]
\mathrm{LU}_{\mathrm{\_Cti\_lvn}} &= 0 \\[1ex]
\mathrm{LU}_{\mathrm{\_Cpl\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{LU}_{\mathrm{\_Cpl\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{HE}_{\mathrm{\_Cpl\_lvn}} &= 0 \\[1ex]
\mathrm{HE}_{\mathrm{\_Cti\_lvn}} &= 0 \\[1ex]
\mathrm{HE}_{\mathrm{\_Cpl\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{HE}_{\mathrm{\_Cpl\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{HE}_{\mathrm{\_Cslow\_lvn}} &= 0 \\[1ex]
\mathrm{BR}_{\mathrm{\_Cpl\_lvn}} &= 0 \\[1ex]
\mathrm{BR}_{\mathrm{\_Cti\_lvn}} &= 0 \\[1ex]
\mathrm{BR}_{\mathrm{\_Cpl\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{BR}_{\mathrm{\_Cpl\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{BR}_{\mathrm{\_Cslow\_lvn}} &= 0 \\[1ex]
\mathrm{LI}_{\mathrm{\_Cpl\_lvn}} &= 0 \\[1ex]
\mathrm{LI}_{\mathrm{\_Cti\_lvn}} &= 0 \\[1ex]
\mathrm{LI}_{\mathrm{\_Cpl\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{LI}_{\mathrm{\_Cis\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{LI}_{\mathrm{\_Cic\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{LI}_{\mathrm{\_Cpl\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{LI}_{\mathrm{\_Cis\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{LI}_{\mathrm{\_Cic\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{KI}_{\mathrm{\_Cpl\_lvn}} &= 0 \\[1ex]
\mathrm{KI}_{\mathrm{\_Cti\_lvn}} &= 0 \\[1ex]
\mathrm{KI}_{\mathrm{\_Cpl\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{KI}_{\mathrm{\_Cpl\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{ST}_{\mathrm{\_Cpl\_lvn}} &= 0 \\[1ex]
\mathrm{ST}_{\mathrm{\_Cti\_lvn}} &= 0 \\[1ex]
\mathrm{ST}_{\mathrm{\_Cpl\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{ST}_{\mathrm{\_Cpl\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Cpl\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Cti\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Asolid\_du\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Asolid\_jej1\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Asolid\_jej2\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Asolid\_ile1\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Asolid\_ile2\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Asolid\_cae\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Asolid\_asc\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Asolid\_tra\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Asolid\_des\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Asolid\_sig\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Asolid\_rec\_lvn}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{SP}_{\mathrm{\_Cpl\_lvn}} &= 0 \\[1ex]
\mathrm{SP}_{\mathrm{\_Cti\_lvn}} &= 0 \\[1ex]
\mathrm{SP}_{\mathrm{\_Cpl\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{SP}_{\mathrm{\_Cpl\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{PA}_{\mathrm{\_Cpl\_lvn}} &= 0 \\[1ex]
\mathrm{PA}_{\mathrm{\_Cti\_lvn}} &= 0 \\[1ex]
\mathrm{PA}_{\mathrm{\_Cpl\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{PA}_{\mathrm{\_Cpl\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{MU}_{\mathrm{\_Cpl\_lvn}} &= 0 \\[1ex]
\mathrm{MU}_{\mathrm{\_Cti\_lvn}} &= 0 \\[1ex]
\mathrm{MU}_{\mathrm{\_Cpl\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{MU}_{\mathrm{\_Cpl\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{MU}_{\mathrm{\_Cslow\_lvn}} &= 0 \\[1ex]
\mathrm{SK}_{\mathrm{\_Cpl\_lvn}} &= 0 \\[1ex]
\mathrm{SK}_{\mathrm{\_Cti\_lvn}} &= 0 \\[1ex]
\mathrm{SK}_{\mathrm{\_Cpl\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{SK}_{\mathrm{\_Cpl\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{SK}_{\mathrm{\_Cslow\_lvn}} &= 0 \\[1ex]
\mathrm{AD}_{\mathrm{\_Cpl\_lvn}} &= 0 \\[1ex]
\mathrm{AD}_{\mathrm{\_Cti\_lvn}} &= 0 \\[1ex]
\mathrm{AD}_{\mathrm{\_Cpl\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{AD}_{\mathrm{\_Cpl\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{AD}_{\mathrm{\_Cslow\_lvn}} &= 0 \\[1ex]
\mathrm{BO}_{\mathrm{\_Cpl\_lvn}} &= 0 \\[1ex]
\mathrm{BO}_{\mathrm{\_Cti\_lvn}} &= 0 \\[1ex]
\mathrm{BO}_{\mathrm{\_Cpl\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{BO}_{\mathrm{\_Cpl\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{BO}_{\mathrm{\_Cslow\_lvn}} &= 0 \\[1ex]
\mathrm{GO}_{\mathrm{\_Cpl\_lvn}} &= 0 \\[1ex]
\mathrm{GO}_{\mathrm{\_Cti\_lvn}} &= 0 \\[1ex]
\mathrm{GO}_{\mathrm{\_Cpl\_lvn\_m2}} &= 0 \\[1ex]
\mathrm{GO}_{\mathrm{\_Cpl\_lvn\_mx}} &= 0 \\[1ex]
\mathrm{GO}_{\mathrm{\_Cslow\_lvn}} &= 0 \\[1ex]
\mathrm{BSA}_{\mathrm{ref}} &= 0.007184 \cdot \mathopen{}\left(\frac{\mathrm{BW}_{\mathrm{ref}}}{1}\right)^{0.425} \cdot \mathopen{}\left(\frac{\mathrm{HEIGHT}_{\mathrm{ref}}}{1}\right)^{0.725} \\[1ex]
\mathrm{FFM}_{\mathrm{ref}} &= \frac{\mathrm{BW}_{\mathrm{ref}} \cdot 9270}{8780 + \frac{244 \cdot \frac{\mathrm{BW}_{\mathrm{ref}}}{1}}{\mathopen{}\left(\frac{\mathrm{HEIGHT}_{\mathrm{ref}}}{100}\right)^{2}}} \cdot \mathrm{fage}_{\mathrm{FFM}} \\[1ex]
\mathrm{HCT}_{\mathrm{ref}} &= 0.38 \cdot \mathrm{fage}_{\mathrm{HCT}} \\[1ex]
\mathrm{fage}_{\mathrm{Qrest}} &= \frac{1 - 0.130406433384047 \cdot \mathrm{fage}_{\mathrm{Qbr}} \cdot \mathrm{fsex}_{\mathrm{Qbr}}}{0.869593566615953} \\[1ex]
\mathrm{fage}_{\mathrm{Qother}} &= \frac{1 - 0.130406433384047 - 0.0706368180830254 \cdot \mathrm{fage}_{\mathrm{Qli}} - 0.0543360139100196 \cdot \mathrm{fage}_{\mathrm{Qli}} - 0.0108672027820039 \cdot \mathrm{fage}_{\mathrm{Qli}} - 0.119539230602043 \cdot \mathrm{fage}_{\mathrm{Qli}} - 0.0326016083460117 \cdot \mathrm{fage}_{\mathrm{Qli}} - 0.0108672027820039 \cdot \mathrm{fage}_{\mathrm{Qli}} - 0.184742447294067 \cdot \mathrm{fage}_{\mathrm{Qki}}}{0.386003042816779} \\[1ex]
\mathrm{fQhe} &= 0.0543360139100196 \cdot \mathrm{fage}_{\mathrm{Qrest}} \cdot \mathrm{fage}_{\mathrm{Qother}} \\[1ex]
\mathrm{fQbr} &= 0.130406433384047 \cdot \mathrm{fage}_{\mathrm{Qbr}} \cdot \mathrm{fsex}_{\mathrm{Qbr}} \\[1ex]
\mathrm{fQli} &= 0.0706368180830254 \cdot \mathrm{fage}_{\mathrm{Qrest}} \cdot \mathrm{fage}_{\mathrm{Qli}} \\[1ex]
\mathrm{fQki} &= 0.184742447294067 \cdot \mathrm{fage}_{\mathrm{Qrest}} \cdot \mathrm{fage}_{\mathrm{Qki}} \\[1ex]
\mathrm{fQst} &= 0.0108672027820039 \cdot \mathrm{fage}_{\mathrm{Qrest}} \cdot \mathrm{fage}_{\mathrm{Qli}} \\[1ex]
\mathrm{fQsi} &= 0.119539230602043 \cdot \mathrm{fage}_{\mathrm{Qrest}} \cdot \mathrm{fage}_{\mathrm{Qli}} \\[1ex]
\mathrm{fQla} &= 0.0543360139100196 \cdot \mathrm{fage}_{\mathrm{Qrest}} \cdot \mathrm{fage}_{\mathrm{Qli}} \\[1ex]
\mathrm{fQsp} &= 0.0326016083460117 \cdot \mathrm{fage}_{\mathrm{Qrest}} \cdot \mathrm{fage}_{\mathrm{Qli}} \\[1ex]
\mathrm{fQpa} &= 0.0108672027820039 \cdot \mathrm{fage}_{\mathrm{Qrest}} \cdot \mathrm{fage}_{\mathrm{Qli}} \\[1ex]
\mathrm{fQmu} &= 0.130406433384047 \cdot \mathrm{fage}_{\mathrm{Qrest}} \cdot \mathrm{fage}_{\mathrm{Qother}} \\[1ex]
\mathrm{fQsk} &= 0.0543360139100196 \cdot \mathrm{fage}_{\mathrm{Qrest}} \cdot \mathrm{fage}_{\mathrm{Qother}} \\[1ex]
\mathrm{fQad} &= 0.0923712236470333 \cdot \mathrm{fage}_{\mathrm{Qrest}} \cdot \mathrm{fage}_{\mathrm{Qother}} \\[1ex]
\mathrm{fQbo} &= 0.0543360139100196 \cdot \mathrm{fage}_{\mathrm{Qrest}} \cdot \mathrm{fage}_{\mathrm{Qother}} \\[1ex]
\mathrm{fQgo} &= 0.000217344055640078 \cdot \mathrm{fage}_{\mathrm{Qrest}} \cdot \mathrm{fage}_{\mathrm{Qother}} \\[1ex]
\mathrm{BMI} &= \frac{\frac{\mathrm{BW}}{1}}{\mathopen{}\left(\frac{\mathrm{HEIGHT}}{100}\right)^{2}} \cdot 1 \\[1ex]
\mathrm{BSA} &= 0.007184 \cdot \mathopen{}\left(\frac{\mathrm{BW}}{1}\right)^{0.425} \cdot \mathopen{}\left(\frac{\mathrm{HEIGHT}}{1}\right)^{0.725} \\[1ex]
\mathrm{FFM} &= \frac{\mathrm{BW} \cdot 9270}{8780 + \frac{244 \cdot \mathrm{BMI}}{1}} \cdot \mathrm{fage}_{\mathrm{FFM}} \\[1ex]
\mathrm{Mbr} &= \mathrm{Mbr}_{\mathrm{ref}} \\[1ex]
\mathrm{Msk} &= \frac{\mathrm{Msk}_{\mathrm{ref}} \cdot \mathrm{BSA}}{\mathrm{BSA}_{\mathrm{ref}}} \\[1ex]
\mathrm{SV}_{\mathrm{tis}} &= \frac{\mathrm{FFM} - \mathrm{Mbr} - \mathrm{Msk}}{\mathrm{FFM}_{\mathrm{ref}} - \mathrm{Mbr}_{\mathrm{ref}} - \mathrm{Msk}_{\mathrm{ref}}} \\[1ex]
\mathrm{Vblood} &= \mathrm{Vblood}_{\mathrm{ref}} \cdot \mathrm{SV}_{\mathrm{tis}} \\[1ex]
\mathrm{Mlu} &= \mathrm{Mlu}_{\mathrm{ref}} \cdot \mathrm{SV}_{\mathrm{tis}} \\[1ex]
\mathrm{Mhe} &= \mathrm{Mhe}_{\mathrm{ref}} \cdot \mathrm{SV}_{\mathrm{tis}} \\[1ex]
\mathrm{Mli} &= \mathrm{Mli}_{\mathrm{ref}} \cdot \mathrm{SV}_{\mathrm{tis}} \\[1ex]
\mathrm{Mst} &= \mathrm{Mst}_{\mathrm{ref}} \cdot \mathrm{SV}_{\mathrm{tis}} \\[1ex]
\mathrm{Msi} &= \mathrm{Msi}_{\mathrm{ref}} \cdot \mathrm{SV}_{\mathrm{tis}} \\[1ex]
\mathrm{Mla} &= \mathrm{Mla}_{\mathrm{ref}} \cdot \mathrm{SV}_{\mathrm{tis}} \\[1ex]
\mathrm{Msp} &= \mathrm{Msp}_{\mathrm{ref}} \cdot \mathrm{SV}_{\mathrm{tis}} \\[1ex]
\mathrm{Mpa} &= \mathrm{Mpa}_{\mathrm{ref}} \cdot \mathrm{SV}_{\mathrm{tis}} \\[1ex]
\mathrm{Mmu} &= \mathrm{Mmu}_{\mathrm{ref}} \cdot \mathrm{SV}_{\mathrm{tis}} \\[1ex]
\mathrm{Mbo} &= \mathrm{Mbo}_{\mathrm{ref}} \cdot \mathrm{SV}_{\mathrm{tis}} \\[1ex]
\mathrm{Mgo} &= \mathrm{Mgo}_{\mathrm{ref}} \cdot \mathrm{SV}_{\mathrm{tis}} \\[1ex]
\mathrm{Vlu} &= \frac{\mathrm{Mlu}}{1} + 0.125 \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Vhe} &= \frac{\mathrm{Mhe}}{1} + 0.01 \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Vbr} &= \frac{\mathrm{Mbr}}{1.04} + 0.012 \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Vli} &= \frac{\mathrm{Mli}}{1} + 0.1 \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Vst} &= \frac{\mathrm{Mst}}{1.045} + 0.01 \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Vsi} &= \frac{\mathrm{Msi}}{1.045} + 0.038 \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Vla} &= \frac{\mathrm{Mla}}{1.045} + 0.022 \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Vsp} &= \frac{\mathrm{Msp}}{1.06} + 0.014 \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Vpa} &= \frac{\mathrm{Mpa}}{1} + 0.006 \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Vmu} &= \frac{\mathrm{Mmu}}{1} + 0.105 \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Vsk} &= \frac{\mathrm{Msk}}{1.1} + 0.03 \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Vbo} &= \frac{\mathrm{Mbo}}{1.3} + 0.07 \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Vgo} &= \frac{\mathrm{Mgo}}{1.05} + 0.0002 \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Var} &= \mathrm{fVar} \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Vve} &= \mathrm{fVve} \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Vpo} &= \mathrm{fVpo} \cdot \mathrm{Vblood} \\[1ex]
f_{\mathrm{vas\_lu}} &= \frac{0.125 \cdot \mathrm{Vblood}}{\mathrm{Vlu}} \\[1ex]
\mathrm{LU}_{\mathrm{\_Vti}} &= \mathrm{Vlu} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_lu}}\right) \\[1ex]
f_{\mathrm{int\_lu}} &= 0.2 \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_lu}}\right) \\[1ex]
f_{\mathrm{vas\_he}} &= \frac{0.01 \cdot \mathrm{Vblood}}{\mathrm{Vhe}} \\[1ex]
\mathrm{HE}_{\mathrm{\_Vti}} &= \mathrm{Vhe} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_he}}\right) \\[1ex]
f_{\mathrm{int\_he}} &= 0.250028898393249 \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_he}}\right) \\[1ex]
f_{\mathrm{vas\_br}} &= \frac{0.012 \cdot \mathrm{Vblood}}{\mathrm{Vbr}} \\[1ex]
\mathrm{BR}_{\mathrm{\_Vti}} &= \mathrm{Vbr} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_br}}\right) \\[1ex]
f_{\mathrm{int\_br}} &= 0.0050004668485647 \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_br}}\right) \\[1ex]
f_{\mathrm{vas\_li}} &= \frac{0.1 \cdot \mathrm{Vblood}}{\mathrm{Vli}} \\[1ex]
f_{\mathrm{int\_li}} &= 0.23002173635085 \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_li}}\right) \\[1ex]
f_{\mathrm{vas\_st}} &= \frac{0.01 \cdot \mathrm{Vblood}}{\mathrm{Vst}} \\[1ex]
\mathrm{ST}_{\mathrm{\_Vti}} &= \mathrm{Vst} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_st}}\right) \\[1ex]
f_{\mathrm{int\_st}} &= 0.0959974176888315 \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_st}}\right) \\[1ex]
f_{\mathrm{vas\_si}} &= \frac{0.038 \cdot \mathrm{Vblood}}{\mathrm{Vsi}} \\[1ex]
f_{\mathrm{int\_si}} &= 0.0959989934574736 \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_si}}\right) \\[1ex]
f_{\mathrm{vas\_la}} &= \frac{0.022 \cdot \mathrm{Vblood}}{\mathrm{Vla}} \\[1ex]
f_{\mathrm{int\_la}} &= 0.0960029977516862 \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_la}}\right) \\[1ex]
f_{\mathrm{vas\_sp}} &= \frac{0.014 \cdot \mathrm{Vblood}}{\mathrm{Vsp}} \\[1ex]
\mathrm{SP}_{\mathrm{\_Vti}} &= \mathrm{Vsp} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_sp}}\right) \\[1ex]
f_{\mathrm{int\_sp}} &= 0.254950137303078 \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_sp}}\right) \\[1ex]
f_{\mathrm{vas\_pa}} &= \frac{0.006 \cdot \mathrm{Vblood}}{\mathrm{Vpa}} \\[1ex]
\mathrm{PA}_{\mathrm{\_Vti}} &= \mathrm{Vpa} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_pa}}\right) \\[1ex]
f_{\mathrm{int\_pa}} &= 0.0959966539196941 \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_pa}}\right) \\[1ex]
f_{\mathrm{vas\_mu}} &= \frac{0.105 \cdot \mathrm{Vblood}}{\mathrm{Vmu}} \\[1ex]
\mathrm{MU}_{\mathrm{\_Vti}} &= \mathrm{Vmu} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_mu}}\right) \\[1ex]
f_{\mathrm{int\_mu}} &= 0.150029678449352 \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_mu}}\right) \\[1ex]
f_{\mathrm{vas\_sk}} &= \frac{0.03 \cdot \mathrm{Vblood}}{\mathrm{Vsk}} \\[1ex]
\mathrm{SK}_{\mathrm{\_Vti}} &= \mathrm{Vsk} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_sk}}\right) \\[1ex]
f_{\mathrm{int\_sk}} &= 0.599993664269649 \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_sk}}\right) \\[1ex]
f_{\mathrm{vas\_bo}} &= \frac{0.07 \cdot \mathrm{Vblood}}{\mathrm{Vbo}} \\[1ex]
\mathrm{BO}_{\mathrm{\_Vti}} &= \mathrm{Vbo} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_bo}}\right) \\[1ex]
f_{\mathrm{int\_bo}} &= 0.100002091000335 \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_bo}}\right) \\[1ex]
f_{\mathrm{vas\_go}} &= \frac{0.0002 \cdot \mathrm{Vblood}}{\mathrm{Vgo}} \\[1ex]
\mathrm{GO}_{\mathrm{\_Vti}} &= \mathrm{Vgo} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_go}}\right) \\[1ex]
f_{\mathrm{int\_go}} &= 0.0960030084882347 \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_go}}\right) \\[1ex]
\mathrm{CO}_{\mathrm{base}} &= \mathrm{CO}_{\mathrm{ref}} \cdot \mathrm{SV}_{\mathrm{tis}} \cdot f_{\mathrm{cardiac\_function}} \cdot \mathrm{fsex}_{\mathrm{CO}} \\[1ex]
\mathrm{fcp}_{\mathrm{functional\_liver}} &= \begin{cases} 1 & \text{if } \mathrm{CP}_{\mathrm{severity}} \leq 0 \\ 1 - 0.1018 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 1 \\ 0.8982 - 0.1128 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 1\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 2 \\ 0.7854 - 0.1199 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 2\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 3 \\ 0.6655 & \text{otherwise} \end{cases} \\[1ex]
f_{\mathrm{functional}} &= \mathrm{fcp}_{\mathrm{functional\_liver}} \\[1ex]
\mathrm{LI}_{\mathrm{\_Vis}} &= \mathrm{Vli} \cdot f_{\mathrm{int\_li}} \cdot f_{\mathrm{functional}} \\[1ex]
\mathrm{LI}_{\mathrm{\_Vic}} &= \mathrm{Vli} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_li}} - f_{\mathrm{int\_li}}\right) \cdot f_{\mathrm{functional}} \\[1ex]
\mathrm{LI}_{\mathrm{\_Vti}} &= \mathrm{Vli} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_li}}\right) \cdot f_{\mathrm{functional}} \\[1ex]
\mathrm{fcp}_{\mathrm{hepatic\_artery\_flow}} &= \begin{cases} 1 & \text{if } \mathrm{CP}_{\mathrm{severity}} \leq 0 \\ 1 + 0.3 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 1 \\ 1.3 + 1 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 1\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 2 \\ 2.3 + 1.1 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 2\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 3 \\ 3.4 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fcp}_{\mathrm{kidney\_flow}} &= \begin{cases} 1 & \text{if } \mathrm{CP}_{\mathrm{severity}} \leq 0 \\ 1 - 0.12 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 1 \\ 0.88 - 0.23 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 1\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 2 \\ 0.65 - 0.17 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 2\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 3 \\ 0.48 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fcp}_{\mathrm{cardiac\_index}} &= \begin{cases} 1 & \text{if } \mathrm{CP}_{\mathrm{severity}} \leq 0 \\ 1 + 0.099 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 1 \\ 1.099 + 0.111 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 1\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 2 \\ 1.21 + 0.15 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 2\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 3 \\ 1.36 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fcp}_{\mathrm{gfr}} &= \begin{cases} 1 & \text{if } \mathrm{CP}_{\mathrm{severity}} \leq 0 \\ 1 + 0 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 1 \\ 1 - 0.3 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 1\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 2 \\ 0.7 - 0.34 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 2\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 3 \\ 0.36 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fcp}_{\mathrm{albumin}} &= \begin{cases} 1 & \text{if } \mathrm{CP}_{\mathrm{severity}} \leq 0 \\ 1 - 0.1355 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 1 \\ 0.8645 - 0.1847 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 1\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 2 \\ 0.6798 - 0.1906 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 2\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 3 \\ 0.4892 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fcp}_{\mathrm{agp}} &= \begin{cases} 1 & \text{if } \mathrm{CP}_{\mathrm{severity}} \leq 0 \\ 1 - 0.4 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 1 \\ 0.6 - 0.0399999999999999 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 1\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 2 \\ 0.56 - 0.26 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 2\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 3 \\ 0.3 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fcp}_{\mathrm{hematocrit}} &= \begin{cases} 1 & \text{if } \mathrm{CP}_{\mathrm{severity}} \leq 0 \\ 1 - 0.0768 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 1 \\ 0.9232 - 0.1821 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 1\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 2 \\ 0.7411 - 0.0179 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 2\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 3 \\ 0.7232 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fcp}_{\mathrm{shunt}} &= \begin{cases} 0 & \text{if } \mathrm{CP}_{\mathrm{severity}} \leq 0 \\ 0 + 0.399489795918367 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 1 \\ 0.399489795918367 + 0.298469387755102 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 1\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 2 \\ 0.697959183673469 + 0.114795918367347 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 2\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 3 \\ 0.812755102040816 & \text{otherwise} \end{cases} \\[1ex]
f_{\mathrm{shunt}} &= \mathrm{fcp}_{\mathrm{shunt}} \\[1ex]
\mathrm{fcp}_{\mathrm{cyp3a4}} &= \begin{cases} 1 & \text{if } \mathrm{CP}_{\mathrm{severity}} \leq 0 \\ 1 - 0.4019 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 1 \\ 0.5981 - 0.2532 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 1\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 2 \\ 0.3449 - 0.1499 \cdot \mathopen{}\left(\mathrm{CP}_{\mathrm{severity}} - 2\right) & \text{if } \mathrm{CP}_{\mathrm{severity}} < 3 \\ 0.195 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fcp}_{\mathrm{rest\_flow}} &= 1 + \frac{\mathrm{fcp}_{\mathrm{cardiac\_index}} - 1 - \mathrm{fQli} \cdot \mathopen{}\left(\mathrm{fcp}_{\mathrm{hepatic\_artery\_flow}} - 1\right) - \mathrm{fQki} \cdot \mathopen{}\left(\mathrm{fcp}_{\mathrm{kidney\_flow}} - 1\right)}{\mathrm{fQhe} + \mathrm{fQmu} + \mathrm{fQsk} + \mathrm{fQad} + \mathrm{fQbo} + \mathrm{fQgo}} \\[1ex]
\mathrm{eGFR} &= 0.114698036359284 \cdot f_{\mathrm{renal\_function}} \\[1ex]
\mathrm{fckd}_{\mathrm{plasma\_protein}} &= \begin{cases} 1 & \text{if } \mathrm{eGFR} \geq 0.09 \\ 1 & \text{if } \mathrm{eGFR} \geq 0.075 \\ 1 + \frac{0.45 \cdot \mathopen{}\left(0.075 - \mathrm{eGFR}\right)}{0.03} & \text{if } \mathrm{eGFR} \geq 0.045 \\ 1.45 + \frac{0.75 \cdot \mathopen{}\left(0.045 - \mathrm{eGFR}\right)}{0.0225} & \text{if } \mathrm{eGFR} \geq 0.0225 \\ 2.2 + \frac{0.3 \cdot \mathopen{}\left(0.0225 - \mathrm{eGFR}\right)}{0.015} & \text{if } \mathrm{eGFR} \geq 0.0075 \\ 2.5 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fckd}_{\mathrm{hematocrit}} &= \begin{cases} 1 & \text{if } \mathrm{eGFR} \geq 0.09 \\ 1 + \frac{-0.0651 \cdot \mathopen{}\left(0.09 - \mathrm{eGFR}\right)}{0.015} & \text{if } \mathrm{eGFR} \geq 0.075 \\ 0.9349 + \frac{-0.0491999999999999 \cdot \mathopen{}\left(0.075 - \mathrm{eGFR}\right)}{0.03} & \text{if } \mathrm{eGFR} \geq 0.045 \\ 0.8857 + \frac{-0.0948 \cdot \mathopen{}\left(0.045 - \mathrm{eGFR}\right)}{0.0225} & \text{if } \mathrm{eGFR} \geq 0.0225 \\ 0.7909 + \frac{-0.0803 \cdot \mathopen{}\left(0.0225 - \mathrm{eGFR}\right)}{0.015} & \text{if } \mathrm{eGFR} \geq 0.0075 \\ 0.7106 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fckd}_{\mathrm{kidney\_volume}} &= \begin{cases} 1 & \text{if } \mathrm{eGFR} \geq 0.09 \\ 1 & \text{if } \mathrm{eGFR} \geq 0.075 \\ 1 & \text{if } \mathrm{eGFR} \geq 0.045 \\ 1 & \text{if } \mathrm{eGFR} \geq 0.0225 \\ 1 & \text{if } \mathrm{eGFR} \geq 0.0075 \\ 1 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fckd}_{\mathrm{kidney\_flow}} &= \begin{cases} 1 & \text{if } \mathrm{eGFR} \geq 0.09 \\ 1 + \frac{-0.2288 \cdot \mathopen{}\left(0.09 - \mathrm{eGFR}\right)}{0.015} & \text{if } \mathrm{eGFR} \geq 0.075 \\ 0.7712 + \frac{-0.2145 \cdot \mathopen{}\left(0.075 - \mathrm{eGFR}\right)}{0.03} & \text{if } \mathrm{eGFR} \geq 0.045 \\ 0.5567 + \frac{-0.1384 \cdot \mathopen{}\left(0.045 - \mathrm{eGFR}\right)}{0.0225} & \text{if } \mathrm{eGFR} \geq 0.0225 \\ 0.4183 + \frac{-0.0839 \cdot \mathopen{}\left(0.0225 - \mathrm{eGFR}\right)}{0.015} & \text{if } \mathrm{eGFR} \geq 0.0075 \\ 0.3344 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fckd}_{\mathrm{gastric\_emptying\_time}} &= \begin{cases} 1 & \text{if } \mathrm{eGFR} \geq 0.09 \\ 1 & \text{if } \mathrm{eGFR} \geq 0.075 \\ 1 & \text{if } \mathrm{eGFR} \geq 0.045 \\ 1 + \frac{0.6 \cdot \mathopen{}\left(0.045 - \mathrm{eGFR}\right)}{0.0225} & \text{if } \mathrm{eGFR} \geq 0.0225 \\ 1.6 & \text{if } \mathrm{eGFR} \geq 0.0075 \\ 1.6 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fckd}_{\mathrm{si\_transit\_time}} &= \begin{cases} 1 & \text{if } \mathrm{eGFR} \geq 0.09 \\ 1 & \text{if } \mathrm{eGFR} \geq 0.075 \\ 1 & \text{if } \mathrm{eGFR} \geq 0.045 \\ 1 + \frac{0.4 \cdot \mathopen{}\left(0.045 - \mathrm{eGFR}\right)}{0.0225} & \text{if } \mathrm{eGFR} \geq 0.0225 \\ 1.4 & \text{if } \mathrm{eGFR} \geq 0.0075 \\ 1.4 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fckd}_{\mathrm{cyp3a4}} &= \begin{cases} 1 & \text{if } \mathrm{eGFR} \geq 0.09 \\ 1 & \text{if } \mathrm{eGFR} \geq 0.075 \\ 1 & \text{if } \mathrm{eGFR} \geq 0.045 \\ 1 & \text{if } \mathrm{eGFR} \geq 0.0225 \\ 1 & \text{if } \mathrm{eGFR} \geq 0.0075 \\ 1 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fhf}_{\mathrm{liver\_flow}} &= \begin{cases} 1 & \text{if } \mathrm{HF}_{\mathrm{severity}} \leq 0 \\ 1 - 0.1272 \cdot \mathopen{}\left(\mathrm{HF}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{HF}_{\mathrm{severity}} < 1 \\ 0.8728 - 0.1272 \cdot \mathopen{}\left(\mathrm{HF}_{\mathrm{severity}} - 1\right) & \text{if } \mathrm{HF}_{\mathrm{severity}} < 2 \\ 0.7456 - 0.2189 \cdot \mathopen{}\left(\mathrm{HF}_{\mathrm{severity}} - 2\right) & \text{if } \mathrm{HF}_{\mathrm{severity}} < 3 \\ 0.5267 - 0.0604999999999999 \cdot \mathopen{}\left(\mathrm{HF}_{\mathrm{severity}} - 3\right) & \text{if } \mathrm{HF}_{\mathrm{severity}} < 4 \\ 0.4662 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fhf}_{\mathrm{kidney\_flow}} &= \begin{cases} 1 & \text{if } \mathrm{HF}_{\mathrm{severity}} \leq 0 \\ 1 - 0.1208 \cdot \mathopen{}\left(\mathrm{HF}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{HF}_{\mathrm{severity}} < 1 \\ 0.8792 - 0.1208 \cdot \mathopen{}\left(\mathrm{HF}_{\mathrm{severity}} - 1\right) & \text{if } \mathrm{HF}_{\mathrm{severity}} < 2 \\ 0.7584 - 0.2092 \cdot \mathopen{}\left(\mathrm{HF}_{\mathrm{severity}} - 2\right) & \text{if } \mathrm{HF}_{\mathrm{severity}} < 3 \\ 0.5492 + 0.0806 \cdot \mathopen{}\left(\mathrm{HF}_{\mathrm{severity}} - 3\right) & \text{if } \mathrm{HF}_{\mathrm{severity}} < 4 \\ 0.6298 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fhf}_{\mathrm{peripheral\_flow}} &= \begin{cases} 1 & \text{if } \mathrm{HF}_{\mathrm{severity}} \leq 0 \\ 1 - 0.1756 \cdot \mathopen{}\left(\mathrm{HF}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{HF}_{\mathrm{severity}} < 1 \\ 0.8244 - 0.1756 \cdot \mathopen{}\left(\mathrm{HF}_{\mathrm{severity}} - 1\right) & \text{if } \mathrm{HF}_{\mathrm{severity}} < 2 \\ 0.6488 - 0.0779000000000001 \cdot \mathopen{}\left(\mathrm{HF}_{\mathrm{severity}} - 2\right) & \text{if } \mathrm{HF}_{\mathrm{severity}} < 3 \\ 0.5709 - 0.1055 \cdot \mathopen{}\left(\mathrm{HF}_{\mathrm{severity}} - 3\right) & \text{if } \mathrm{HF}_{\mathrm{severity}} < 4 \\ 0.4654 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fca}_{\mathrm{albumin}} &= \begin{cases} 1 & \text{if } \mathrm{CA}_{\mathrm{severity}} \leq 0 \\ 1 - 0.2 \cdot \mathopen{}\left(\mathrm{CA}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{CA}_{\mathrm{severity}} < 1 \\ 0.8 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fca}_{\mathrm{agp}} &= \begin{cases} 1 & \text{if } \mathrm{CA}_{\mathrm{severity}} \leq 0 \\ 1 + 0.77 \cdot \mathopen{}\left(\mathrm{CA}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{CA}_{\mathrm{severity}} < 1 \\ 1.77 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fca}_{\mathrm{hematocrit}} &= \begin{cases} 1 & \text{if } \mathrm{CA}_{\mathrm{severity}} \leq 0 \\ 1 - 0.1 \cdot \mathopen{}\left(\mathrm{CA}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{CA}_{\mathrm{severity}} < 1 \\ 0.9 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fca}_{\mathrm{li\_cyp3a4}} &= \begin{cases} 1 & \text{if } \mathrm{CA}_{\mathrm{severity}} \leq 0 \\ 1 - 0.3 \cdot \mathopen{}\left(\mathrm{CA}_{\mathrm{severity}} - 0\right) & \text{if } \mathrm{CA}_{\mathrm{severity}} < 1 \\ 0.7 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{fsex}_{\mathrm{albumin}} &= 0.939819933659769 \\[1ex]
\mathrm{fsex}_{\mathrm{li\_cyp3a4}} &= 1.2 \\[1ex]
\mathrm{fimp}_{\mathrm{Qhe}} &= \mathrm{fcp}_{\mathrm{rest\_flow}} \\[1ex]
\mathrm{Qhe} &= \mathrm{fQhe} \cdot \mathrm{CO}_{\mathrm{base}} \cdot \mathrm{fimp}_{\mathrm{Qhe}} \\[1ex]
\mathrm{fimp}_{\mathrm{Qbr}} &= 1 \\[1ex]
\mathrm{Qbr} &= \mathrm{fQbr} \cdot \mathrm{CO}_{\mathrm{base}} \cdot \mathrm{fimp}_{\mathrm{Qbr}} \\[1ex]
\mathrm{fimp}_{\mathrm{Qli}} &= \mathrm{fcp}_{\mathrm{hepatic\_artery\_flow}} \cdot \mathrm{fhf}_{\mathrm{liver\_flow}} \\[1ex]
\mathrm{Qli} &= \mathrm{fQli} \cdot \mathrm{CO}_{\mathrm{base}} \cdot \mathrm{fimp}_{\mathrm{Qli}} \\[1ex]
\mathrm{Qha} &= \mathrm{Qli} \\[1ex]
\mathrm{fimp}_{\mathrm{Qki}} &= \mathrm{fcp}_{\mathrm{kidney\_flow}} \cdot \mathrm{fckd}_{\mathrm{kidney\_flow}} \cdot \mathrm{fhf}_{\mathrm{kidney\_flow}} \\[1ex]
\mathrm{Qki} &= \mathrm{fQki} \cdot \mathrm{CO}_{\mathrm{base}} \cdot \mathrm{fimp}_{\mathrm{Qki}} \\[1ex]
\mathrm{fimp}_{\mathrm{Qst}} &= \mathrm{fhf}_{\mathrm{liver\_flow}} \\[1ex]
\mathrm{Qst} &= \mathrm{fQst} \cdot \mathrm{CO}_{\mathrm{base}} \cdot \mathrm{fimp}_{\mathrm{Qst}} \\[1ex]
\mathrm{fimp}_{\mathrm{Qsi}} &= \mathrm{fhf}_{\mathrm{liver\_flow}} \\[1ex]
\mathrm{Qsi} &= \mathrm{fQsi} \cdot \mathrm{CO}_{\mathrm{base}} \cdot \mathrm{fimp}_{\mathrm{Qsi}} \\[1ex]
\mathrm{fimp}_{\mathrm{Qla}} &= \mathrm{fhf}_{\mathrm{liver\_flow}} \\[1ex]
\mathrm{Qla} &= \mathrm{fQla} \cdot \mathrm{CO}_{\mathrm{base}} \cdot \mathrm{fimp}_{\mathrm{Qla}} \\[1ex]
\mathrm{fimp}_{\mathrm{Qsp}} &= \mathrm{fhf}_{\mathrm{liver\_flow}} \\[1ex]
\mathrm{Qsp} &= \mathrm{fQsp} \cdot \mathrm{CO}_{\mathrm{base}} \cdot \mathrm{fimp}_{\mathrm{Qsp}} \\[1ex]
\mathrm{fimp}_{\mathrm{Qpa}} &= \mathrm{fhf}_{\mathrm{liver\_flow}} \\[1ex]
\mathrm{Qpa} &= \mathrm{fQpa} \cdot \mathrm{CO}_{\mathrm{base}} \cdot \mathrm{fimp}_{\mathrm{Qpa}} \\[1ex]
\mathrm{Qpo} &= \mathrm{Qst} + \mathrm{Qsi} + \mathrm{Qla} + \mathrm{Qsp} \\
&\quad {} + \mathrm{Qpa} \\[1ex]
\mathrm{Qh} &= \mathrm{Qha} + \mathrm{Qpo} \\[1ex]
\mathrm{fimp}_{\mathrm{Qmu}} &= \mathrm{fcp}_{\mathrm{rest\_flow}} \cdot \mathrm{fhf}_{\mathrm{peripheral\_flow}} \\[1ex]
\mathrm{Qmu} &= \mathrm{fQmu} \cdot \mathrm{CO}_{\mathrm{base}} \cdot \mathrm{fimp}_{\mathrm{Qmu}} \\[1ex]
\mathrm{fimp}_{\mathrm{Qsk}} &= \mathrm{fcp}_{\mathrm{rest\_flow}} \cdot \mathrm{fhf}_{\mathrm{peripheral\_flow}} \\[1ex]
\mathrm{Qsk} &= \mathrm{fQsk} \cdot \mathrm{CO}_{\mathrm{base}} \cdot \mathrm{fimp}_{\mathrm{Qsk}} \\[1ex]
\mathrm{fimp}_{\mathrm{Qad}} &= \mathrm{fcp}_{\mathrm{rest\_flow}} \cdot \mathrm{fhf}_{\mathrm{peripheral\_flow}} \\[1ex]
\mathrm{Qad} &= \mathrm{fQad} \cdot \mathrm{CO}_{\mathrm{base}} \cdot \mathrm{fimp}_{\mathrm{Qad}} \\[1ex]
\mathrm{fimp}_{\mathrm{Qbo}} &= \mathrm{fcp}_{\mathrm{rest\_flow}} \\[1ex]
\mathrm{Qbo} &= \mathrm{fQbo} \cdot \mathrm{CO}_{\mathrm{base}} \cdot \mathrm{fimp}_{\mathrm{Qbo}} \\[1ex]
\mathrm{fimp}_{\mathrm{Qgo}} &= \mathrm{fcp}_{\mathrm{rest\_flow}} \\[1ex]
\mathrm{Qgo} &= \mathrm{fQgo} \cdot \mathrm{CO}_{\mathrm{base}} \cdot \mathrm{fimp}_{\mathrm{Qgo}} \\[1ex]
\mathrm{fimp}_{\mathrm{CO}} &= 1 + \mathrm{fQbr} \cdot \mathopen{}\left(\mathrm{fimp}_{\mathrm{Qbr}} - 1\right) + \mathrm{fQli} \cdot \mathopen{}\left(\mathrm{fimp}_{\mathrm{Qli}} - 1\right) + \mathrm{fQki} \cdot \mathopen{}\left(\mathrm{fimp}_{\mathrm{Qki}} - 1\right) \\
&\quad {} + \mathrm{fQst} \cdot \mathopen{}\left(\mathrm{fimp}_{\mathrm{Qst}} - 1\right) + \mathrm{fQsi} \cdot \mathopen{}\left(\mathrm{fimp}_{\mathrm{Qsi}} - 1\right) + \mathrm{fQla} \cdot \mathopen{}\left(\mathrm{fimp}_{\mathrm{Qla}} - 1\right) + \mathrm{fQsp} \cdot \mathopen{}\left(\mathrm{fimp}_{\mathrm{Qsp}} - 1\right) \\
&\quad {} + \mathrm{fQpa} \cdot \mathopen{}\left(\mathrm{fimp}_{\mathrm{Qpa}} - 1\right) + \mathopen{}\left(\mathrm{fQhe} + \mathrm{fQbo} + \mathrm{fQgo}\right) \cdot \mathopen{}\left(\mathrm{fcp}_{\mathrm{rest\_flow}} - 1\right) + \mathopen{}\left(\mathrm{fQmu} + \mathrm{fQsk} + \mathrm{fQad}\right) \cdot \mathopen{}\left(\mathrm{fcp}_{\mathrm{rest\_flow}} \cdot \mathrm{fhf}_{\mathrm{peripheral\_flow}} - 1\right) \\[1ex]
\mathrm{CO} &= \mathrm{CO}_{\mathrm{base}} \cdot \mathrm{fimp}_{\mathrm{CO}} \\[1ex]
\mathrm{Qlu} &= \mathrm{CO} \\[1ex]
\mathrm{fimp}_{\mathrm{GFR}} &= \mathrm{fcp}_{\mathrm{gfr}} \cdot \mathrm{fhf}_{\mathrm{kidney\_flow}} \\[1ex]
\mathrm{GFR}_{\mathrm{base}} &= \frac{\mathrm{GFR}_{\mathrm{ref}} \cdot \mathrm{BSA}}{1.64405604477236} \cdot \mathrm{fage}_{\mathrm{GFR}} \cdot \mathrm{fimp}_{\mathrm{GFR}} \\[1ex]
\mathrm{GFR} &= \mathrm{GFR}_{\mathrm{base}} \cdot f_{\mathrm{renal\_function}} \\[1ex]
\mathrm{fimp}_{\mathrm{HCT}} &= \mathrm{fcp}_{\mathrm{hematocrit}} \cdot \mathrm{fckd}_{\mathrm{hematocrit}} \cdot \mathrm{fca}_{\mathrm{hematocrit}} \\[1ex]
\mathrm{HCT} &= \mathrm{HCT}_{\mathrm{ref}} \cdot \mathrm{fimp}_{\mathrm{HCT}} \\[1ex]
\mathrm{Var}_{\mathrm{pl}} &= \mathrm{Var} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{Var}_{\mathrm{bc}} &= \mathrm{Var} \cdot \mathrm{HCT} \\[1ex]
\mathrm{Vve}_{\mathrm{pl}} &= \mathrm{Vve} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{Vve}_{\mathrm{bc}} &= \mathrm{Vve} \cdot \mathrm{HCT} \\[1ex]
\mathrm{Vpo}_{\mathrm{pl}} &= \mathrm{Vpo} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{Vpo}_{\mathrm{bc}} &= \mathrm{Vpo} \cdot \mathrm{HCT} \\[1ex]
\mathrm{LU}_{\mathrm{\_Vpl}} &= \mathrm{Vlu} \cdot f_{\mathrm{vas\_lu}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{HE}_{\mathrm{\_Vpl}} &= \mathrm{Vhe} \cdot f_{\mathrm{vas\_he}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{BR}_{\mathrm{\_Vpl}} &= \mathrm{Vbr} \cdot f_{\mathrm{vas\_br}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{LI}_{\mathrm{\_Vpl}} &= \mathrm{Vli} \cdot f_{\mathrm{vas\_li}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{ST}_{\mathrm{\_Vpl}} &= \mathrm{Vst} \cdot f_{\mathrm{vas\_st}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{SP}_{\mathrm{\_Vpl}} &= \mathrm{Vsp} \cdot f_{\mathrm{vas\_sp}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{PA}_{\mathrm{\_Vpl}} &= \mathrm{Vpa} \cdot f_{\mathrm{vas\_pa}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{MU}_{\mathrm{\_Vpl}} &= \mathrm{Vmu} \cdot f_{\mathrm{vas\_mu}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{SK}_{\mathrm{\_Vpl}} &= \mathrm{Vsk} \cdot f_{\mathrm{vas\_sk}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{BO}_{\mathrm{\_Vpl}} &= \mathrm{Vbo} \cdot f_{\mathrm{vas\_bo}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{GO}_{\mathrm{\_Vpl}} &= \mathrm{Vgo} \cdot f_{\mathrm{vas\_go}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{fimp}_{\mathrm{Mki}} &= \mathrm{fckd}_{\mathrm{kidney\_volume}} \\[1ex]
\mathrm{Mki} &= \mathrm{Mki}_{\mathrm{ref}} \cdot \mathrm{SV}_{\mathrm{tis}} \cdot \mathrm{fimp}_{\mathrm{Mki}} \\[1ex]
\mathrm{Mlean} &= \mathrm{Mlu} + \mathrm{Mhe} + \mathrm{Mbr} + \mathrm{Mli} \\
&\quad {} + \mathrm{Mki} + \mathrm{Mst} + \mathrm{Msi} + \mathrm{Mla} \\
&\quad {} + \mathrm{Msp} + \mathrm{Mpa} + \mathrm{Mmu} + \mathrm{Msk} \\
&\quad {} + \mathrm{Mbo} + \mathrm{Mgo} \\[1ex]
\mathrm{Mad} &= \mathrm{BW} - \mathrm{Mlean} - \mathrm{Vblood} \cdot 1.06 \\[1ex]
\mathrm{Vki} &= \frac{\mathrm{Mki}}{1.05} + 0.02 \cdot \mathrm{Vblood} \\[1ex]
\mathrm{Vad} &= \frac{\mathrm{Mad}}{1} + 0.085 \cdot \mathrm{Vblood} \\[1ex]
f_{\mathrm{vas\_ki}} &= \frac{0.02 \cdot \mathrm{Vblood}}{\mathrm{Vki}} \\[1ex]
\mathrm{KI}_{\mathrm{\_Vpl}} &= \mathrm{Vki} \cdot f_{\mathrm{vas\_ki}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{KI}_{\mathrm{\_Vti}} &= \mathrm{Vki} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_ki}}\right) \\[1ex]
f_{\mathrm{int\_ki}} &= 0.164957819597664 \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_ki}}\right) \\[1ex]
f_{\mathrm{vas\_ad}} &= \frac{0.085 \cdot \mathrm{Vblood}}{\mathrm{Vad}} \\[1ex]
\mathrm{AD}_{\mathrm{\_Vpl}} &= \mathrm{Vad} \cdot f_{\mathrm{vas\_ad}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{AD}_{\mathrm{\_Vti}} &= \mathrm{Vad} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_ad}}\right) \\[1ex]
f_{\mathrm{int\_ad}} &= 0.140001017449255 \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_ad}}\right) \\[1ex]
\mathrm{fimp}_{\mathrm{albumin}} &= \mathrm{fcp}_{\mathrm{albumin}} \cdot \mathrm{fca}_{\mathrm{albumin}} \cdot \mathrm{fsex}_{\mathrm{albumin}} \\[1ex]
\mathrm{fimp}_{\mathrm{agp}} &= \mathrm{fcp}_{\mathrm{agp}} \cdot \mathrm{fca}_{\mathrm{agp}} \\[1ex]
\mathrm{fimp}_{\mathrm{plasma\_protein}} &= \mathrm{fckd}_{\mathrm{plasma\_protein}} \\[1ex]
\mathrm{fimp}_{\mathrm{t\_stomach}} &= \mathrm{fckd}_{\mathrm{gastric\_emptying\_time}} \\[1ex]
\mathrm{fimp}_{\mathrm{t\_si}} &= \mathrm{fckd}_{\mathrm{si\_transit\_time}} \\[1ex]
\mathrm{fimp}_{\mathrm{li\_cyp3a4}} &= \mathrm{fcp}_{\mathrm{cyp3a4}} \cdot \mathopen{}\left(1 + \mathrm{CKD}_{\mathrm{hepatic}} \cdot \mathopen{}\left(\mathrm{fckd}_{\mathrm{cyp3a4}} - 1\right)\right) \cdot \mathrm{fca}_{\mathrm{li\_cyp3a4}} \cdot \mathrm{fsex}_{\mathrm{li\_cyp3a4}} \\[1ex]
\mathrm{fu}_{\mathrm{lvn}} &= \frac{1}{1 + \frac{\mathrm{fimp}_{\mathrm{albumin}} \cdot \mathopen{}\left(1 - \mathrm{fu}_{\mathrm{ref\_lvn}}\right)}{\mathrm{fu}_{\mathrm{ref\_lvn}}}} \\[1ex]
\mathrm{BP}_{\mathrm{lvn}} &= 1 - \mathrm{HCT} + \mathrm{HCT} \cdot \mathrm{Kbc}_{\mathrm{lvn}} \\[1ex]
\mathrm{Var}_{\mathrm{pl\_lvn}} &= \mathrm{Var} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{Vve}_{\mathrm{pl\_lvn}} &= \mathrm{Vve} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{Vpo}_{\mathrm{pl\_lvn}} &= \mathrm{Vpo} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{LU}_{\mathrm{\_Vpl\_lvn}} &= \mathrm{Vlu} \cdot f_{\mathrm{vas\_lu}} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{HE}_{\mathrm{\_Vpl\_lvn}} &= \mathrm{Vhe} \cdot f_{\mathrm{vas\_he}} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{BR}_{\mathrm{\_Vpl\_lvn}} &= \mathrm{Vbr} \cdot f_{\mathrm{vas\_br}} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{LI}_{\mathrm{\_Vpl\_lvn}} &= \mathrm{Vli} \cdot f_{\mathrm{vas\_li}} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{KI}_{\mathrm{\_Vpl\_lvn}} &= \mathrm{Vki} \cdot f_{\mathrm{vas\_ki}} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{ST}_{\mathrm{\_Vpl\_lvn}} &= \mathrm{Vst} \cdot f_{\mathrm{vas\_st}} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{SP}_{\mathrm{\_Vpl\_lvn}} &= \mathrm{Vsp} \cdot f_{\mathrm{vas\_sp}} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{PA}_{\mathrm{\_Vpl\_lvn}} &= \mathrm{Vpa} \cdot f_{\mathrm{vas\_pa}} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{MU}_{\mathrm{\_Vpl\_lvn}} &= \mathrm{Vmu} \cdot f_{\mathrm{vas\_mu}} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{SK}_{\mathrm{\_Vpl\_lvn}} &= \mathrm{Vsk} \cdot f_{\mathrm{vas\_sk}} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{AD}_{\mathrm{\_Vpl\_lvn}} &= \mathrm{Vad} \cdot f_{\mathrm{vas\_ad}} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{BO}_{\mathrm{\_Vpl\_lvn}} &= \mathrm{Vbo} \cdot f_{\mathrm{vas\_bo}} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{GO}_{\mathrm{\_Vpl\_lvn}} &= \mathrm{Vgo} \cdot f_{\mathrm{vas\_go}} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{fu}_{\mathrm{lvn\_m2}} &= \mathrm{fu}_{\mathrm{ref\_lvn\_m2}} \\[1ex]
\mathrm{BP}_{\mathrm{lvn\_m2}} &= 1 - \mathrm{HCT} \\[1ex]
\mathrm{fu}_{\mathrm{lvn\_mx}} &= \mathrm{fu}_{\mathrm{ref\_lvn\_mx}} \\[1ex]
\mathrm{BP}_{\mathrm{lvn\_mx}} &= 1 - \mathrm{HCT} \\[1ex]
\mathrm{IVDOSE}_{\mathrm{lvn}} &= 0 \\[1ex]
\mathrm{PODOSE}_{\mathrm{lvn}} &= 0 \\[1ex]
\mathrm{lag}_{\mathrm{dis\_lvn}} &= \mathrm{lag}_{\mathrm{ref\_lvn}} \cdot \mathopen{}\left(1 + \mathrm{FED} \cdot \mathopen{}\left(f_{\mathrm{lag\_fed\_lvn}} - 1\right)\right) \\[1ex]
\mathrm{SOLDOSE}_{\mathrm{lvn}} &= 0 \\[1ex]
\mathrm{LU}_{\mathrm{\_PS\_lvn}} &= \frac{\mathrm{ftissue}_{\mathrm{lvn}} \cdot \mathrm{Vlu} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_lu}}\right)}{\mathrm{Vti}_{\mathrm{total\_ref\_lvn}}} \\[1ex]
\mathrm{HE}_{\mathrm{\_PS\_lvn}} &= \frac{\mathrm{ftissue}_{\mathrm{lvn}} \cdot \mathrm{Vhe} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_he}}\right)}{\mathrm{Vti}_{\mathrm{total\_ref\_lvn}}} \\[1ex]
\mathrm{BR}_{\mathrm{\_PS\_lvn}} &= \frac{\mathrm{ftissue}_{\mathrm{lvn}} \cdot \mathrm{Vbr} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_br}}\right)}{\mathrm{Vti}_{\mathrm{total\_ref\_lvn}}} \\[1ex]
\mathrm{LI}_{\mathrm{\_PS\_lvn}} &= \frac{\mathrm{ftissue}_{\mathrm{lvn}} \cdot \mathrm{Vli} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_li}}\right) \cdot f_{\mathrm{functional}}}{\mathrm{Vti}_{\mathrm{total\_ref\_lvn}}} \\[1ex]
\mathrm{LI}_{\mathrm{\_K\_int\_pls\_lvn\_m2}} &= \mathopen{}\left(\mathrm{LI}_{\mathrm{\_f\_water\_int}} + \mathrm{LI}_{\mathrm{\_r\_protein\_int\_pls}} \cdot \mathopen{}\left(\frac{1}{\mathrm{fu}_{\mathrm{lvn\_m2}}} - \mathrm{LI}_{\mathrm{\_f\_water\_pls}}\right)\right) \cdot \mathrm{fu}_{\mathrm{lvn\_m2}} \\[1ex]
\mathrm{LI}_{\mathrm{\_K\_cell\_pls\_lvn\_m2}} &= \begin{cases} \frac{\mathrm{Kp}_{\mathrm{lvn\_m2}} \cdot \mathopen{}\left(f_{\mathrm{int\_li}} + 1 - f_{\mathrm{vas\_li}} - f_{\mathrm{int\_li}}\right) - f_{\mathrm{int\_li}} \cdot \mathrm{LI}_{\mathrm{\_K\_int\_pls\_lvn\_m2}}}{1 - f_{\mathrm{vas\_li}} - f_{\mathrm{int\_li}}} & \text{if } \frac{\mathrm{Kp}_{\mathrm{lvn\_m2}} \cdot \mathopen{}\left(f_{\mathrm{int\_li}} + 1 - f_{\mathrm{vas\_li}} - f_{\mathrm{int\_li}}\right) - f_{\mathrm{int\_li}} \cdot \mathrm{LI}_{\mathrm{\_K\_int\_pls\_lvn\_m2}}}{1 - f_{\mathrm{vas\_li}} - f_{\mathrm{int\_li}}} > 10^{-6} \\ 10^{-6} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{LI}_{\mathrm{\_PS\_vas}} &= \mathrm{LI}_{\mathrm{\_k\_vas}} \cdot \mathrm{Vli} \\[1ex]
\mathrm{LI}_{\mathrm{\_PS\_lvn\_m2}} &= \mathrm{LI}_{\mathrm{\_kps\_lvn\_m2}} \cdot \mathrm{Vli} \cdot f_{\mathrm{functional}} \\[1ex]
\mathrm{LI}_{\mathrm{\_K\_int\_pls\_lvn\_mx}} &= \mathopen{}\left(\mathrm{LI}_{\mathrm{\_f\_water\_int}} + \mathrm{LI}_{\mathrm{\_r\_protein\_int\_pls}} \cdot \mathopen{}\left(\frac{1}{\mathrm{fu}_{\mathrm{lvn\_mx}}} - \mathrm{LI}_{\mathrm{\_f\_water\_pls}}\right)\right) \cdot \mathrm{fu}_{\mathrm{lvn\_mx}} \\[1ex]
\mathrm{LI}_{\mathrm{\_K\_cell\_pls\_lvn\_mx}} &= \begin{cases} \frac{\mathrm{Kp}_{\mathrm{lvn\_mx}} \cdot \mathopen{}\left(f_{\mathrm{int\_li}} + 1 - f_{\mathrm{vas\_li}} - f_{\mathrm{int\_li}}\right) - f_{\mathrm{int\_li}} \cdot \mathrm{LI}_{\mathrm{\_K\_int\_pls\_lvn\_mx}}}{1 - f_{\mathrm{vas\_li}} - f_{\mathrm{int\_li}}} & \text{if } \frac{\mathrm{Kp}_{\mathrm{lvn\_mx}} \cdot \mathopen{}\left(f_{\mathrm{int\_li}} + 1 - f_{\mathrm{vas\_li}} - f_{\mathrm{int\_li}}\right) - f_{\mathrm{int\_li}} \cdot \mathrm{LI}_{\mathrm{\_K\_int\_pls\_lvn\_mx}}}{1 - f_{\mathrm{vas\_li}} - f_{\mathrm{int\_li}}} > 10^{-6} \\ 10^{-6} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{LI}_{\mathrm{\_PS\_lvn\_mx}} &= \mathrm{LI}_{\mathrm{\_kps\_lvn\_mx}} \cdot \mathrm{Vli} \cdot f_{\mathrm{functional}} \\[1ex]
\mathrm{LI}_{\mathrm{\_LVN2M3\_k}} &= \mathrm{LI}_{\mathrm{\_LVN2M3\_k\_ratio}} \cdot \mathrm{LI}_{\mathrm{\_LVN2MX\_k}} \\[1ex]
\mathrm{KI}_{\mathrm{\_PS\_lvn}} &= \frac{\mathrm{ftissue}_{\mathrm{lvn}} \cdot \mathrm{Vki} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_ki}}\right)}{\mathrm{Vti}_{\mathrm{total\_ref\_lvn}}} \\[1ex]
\mathrm{ST}_{\mathrm{\_PS\_lvn}} &= \frac{\mathrm{ftissue}_{\mathrm{lvn}} \cdot \mathrm{Vst} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_st}}\right)}{\mathrm{Vti}_{\mathrm{total\_ref\_lvn}}} \\[1ex]
\mathrm{GU}_{\mathrm{\_Vgu}} &= \mathrm{Vsi} + \mathrm{Vla} \\[1ex]
\mathrm{GU}_{\mathrm{\_f\_vas\_gu}} &= \frac{\mathrm{Vsi} \cdot f_{\mathrm{vas\_si}} + \mathrm{Vla} \cdot f_{\mathrm{vas\_la}}}{\mathrm{GU}_{\mathrm{\_Vgu}}} \\[1ex]
\mathrm{GU}_{\mathrm{\_Vpl}} &= \mathrm{GU}_{\mathrm{\_Vgu}} \cdot \mathrm{GU}_{\mathrm{\_f\_vas\_gu}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \\[1ex]
\mathrm{GU}_{\mathrm{\_Vti}} &= \mathrm{GU}_{\mathrm{\_Vgu}} \cdot \mathopen{}\left(1 - \mathrm{GU}_{\mathrm{\_f\_vas\_gu}}\right) \\[1ex]
\mathrm{GU}_{\mathrm{\_Vpl\_lvn}} &= \mathrm{GU}_{\mathrm{\_Vgu}} \cdot \mathrm{GU}_{\mathrm{\_f\_vas\_gu}} \cdot \mathrm{BP}_{\mathrm{lvn}} \\[1ex]
\mathrm{GU}_{\mathrm{\_Qgu}} &= \mathrm{Qsi} + \mathrm{Qla} \\[1ex]
\mathrm{GU}_{\mathrm{\_PS\_lvn}} &= \frac{\mathrm{ftissue}_{\mathrm{lvn}} \cdot \mathrm{GU}_{\mathrm{\_Vgu}} \cdot \mathopen{}\left(1 - \mathrm{GU}_{\mathrm{\_f\_vas\_gu}}\right)}{\mathrm{Vti}_{\mathrm{total\_ref\_lvn}}} \\[1ex]
\mathrm{GU}_{\mathrm{\_W\_dis\_lvn}} &= 0 \\[1ex]
T_{\mathrm{st\_eff}} &= \mathopen{}\left(\mathrm{GU}_{\mathrm{\_T\_st}} + \mathrm{FED} \cdot \mathopen{}\left(\mathrm{GU}_{\mathrm{\_T\_st\_fed}} \cdot \mathrm{fsex}_{\mathrm{t\_stomach\_fed}} - \mathrm{GU}_{\mathrm{\_T\_st}}\right)\right) \cdot \mathrm{fimp}_{\mathrm{t\_stomach}} \\[1ex]
\mathrm{SP}_{\mathrm{\_PS\_lvn}} &= \frac{\mathrm{ftissue}_{\mathrm{lvn}} \cdot \mathrm{Vsp} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_sp}}\right)}{\mathrm{Vti}_{\mathrm{total\_ref\_lvn}}} \\[1ex]
\mathrm{PA}_{\mathrm{\_PS\_lvn}} &= \frac{\mathrm{ftissue}_{\mathrm{lvn}} \cdot \mathrm{Vpa} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_pa}}\right)}{\mathrm{Vti}_{\mathrm{total\_ref\_lvn}}} \\[1ex]
\mathrm{MU}_{\mathrm{\_PS\_lvn}} &= \frac{\mathrm{ftissue}_{\mathrm{lvn}} \cdot \mathrm{Vmu} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_mu}}\right)}{\mathrm{Vti}_{\mathrm{total\_ref\_lvn}}} \\[1ex]
\mathrm{SK}_{\mathrm{\_PS\_lvn}} &= \frac{\mathrm{ftissue}_{\mathrm{lvn}} \cdot \mathrm{Vsk} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_sk}}\right)}{\mathrm{Vti}_{\mathrm{total\_ref\_lvn}}} \\[1ex]
\mathrm{AD}_{\mathrm{\_PS\_lvn}} &= \frac{\mathrm{ftissue}_{\mathrm{lvn}} \cdot \mathrm{Vad} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_ad}}\right)}{\mathrm{Vti}_{\mathrm{total\_ref\_lvn}}} \\[1ex]
\mathrm{BO}_{\mathrm{\_PS\_lvn}} &= \frac{\mathrm{ftissue}_{\mathrm{lvn}} \cdot \mathrm{Vbo} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_bo}}\right)}{\mathrm{Vti}_{\mathrm{total\_ref\_lvn}}} \\[1ex]
\mathrm{GO}_{\mathrm{\_PS\_lvn}} &= \frac{\mathrm{ftissue}_{\mathrm{lvn}} \cdot \mathrm{Vgo} \cdot \mathopen{}\left(1 - f_{\mathrm{vas\_go}}\right)}{\mathrm{Vti}_{\mathrm{total\_ref\_lvn}}} \\[1ex]
\mathrm{PD}_{\mathrm{\_VEGF\_ratio}} &= 1 \\[1ex]
\mathrm{PD}_{\mathrm{\_ANG2\_ratio}} &= 1 \\[1ex]
\mathrm{PD}_{\mathrm{\_FGF19\_ratio}} &= 1 \\[1ex]
\mathrm{PD}_{\mathrm{\_FGF23\_ratio}} &= 1 \\[1ex]
\mathrm{PD}_{\mathrm{\_Vs\_tumor}} &= 1 - \mathrm{PD}_{\mathrm{\_f\_res\_tumor}} \\[1ex]
\mathrm{PD}_{\mathrm{\_Vr\_tumor}} &= \mathrm{PD}_{\mathrm{\_f\_res\_tumor}} \\[1ex]
\mathrm{PD}_{\mathrm{\_D\_tumor}} &= 0 \\[1ex]
\mathrm{PD}_{\mathrm{\_Tg\_ratio}} &= 1
\end{aligned}
$$

The assignment rules hold at every time $t$:

$$
\begin{aligned}
\mathrm{Kiv}_{\mathrm{lvn}} &= \frac{\ln\mathopen{}\left(2\right)}{\mathrm{ti}_{\mathrm{lvn}}} \cdot 60 \\[1ex]
\mathrm{Car}_{\mathrm{free\_lvn}} &= \mathrm{fu}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
\mathrm{Car}_{\mathrm{blood\_lvn}} &= \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
\mathrm{Cve}_{\mathrm{free\_lvn}} &= \mathrm{fu}_{\mathrm{lvn}} \cdot \mathrm{Cve}_{\mathrm{lvn}} \\[1ex]
\mathrm{Cve}_{\mathrm{blood\_lvn}} &= \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cve}_{\mathrm{lvn}} \\[1ex]
\mathrm{Cpo}_{\mathrm{free\_lvn}} &= \mathrm{fu}_{\mathrm{lvn}} \cdot \mathrm{Cpo}_{\mathrm{lvn}} \\[1ex]
\mathrm{Cpo}_{\mathrm{blood\_lvn}} &= \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cpo}_{\mathrm{lvn}} \\[1ex]
\mathrm{Car}_{\mathrm{free\_lvn\_m2}} &= \mathrm{fu}_{\mathrm{lvn\_m2}} \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
\mathrm{Car}_{\mathrm{blood\_lvn\_m2}} &= \mathrm{BP}_{\mathrm{lvn\_m2}} \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
\mathrm{Cve}_{\mathrm{free\_lvn\_m2}} &= \mathrm{fu}_{\mathrm{lvn\_m2}} \cdot \mathrm{Cve}_{\mathrm{lvn\_m2}} \\[1ex]
\mathrm{Cve}_{\mathrm{blood\_lvn\_m2}} &= \mathrm{BP}_{\mathrm{lvn\_m2}} \cdot \mathrm{Cve}_{\mathrm{lvn\_m2}} \\[1ex]
\mathrm{Cpo}_{\mathrm{free\_lvn\_m2}} &= \mathrm{fu}_{\mathrm{lvn\_m2}} \cdot \mathrm{Cpo}_{\mathrm{lvn\_m2}} \\[1ex]
\mathrm{Cpo}_{\mathrm{blood\_lvn\_m2}} &= \mathrm{BP}_{\mathrm{lvn\_m2}} \cdot \mathrm{Cpo}_{\mathrm{lvn\_m2}} \\[1ex]
\mathrm{Car}_{\mathrm{free\_lvn\_mx}} &= \mathrm{fu}_{\mathrm{lvn\_mx}} \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
\mathrm{Car}_{\mathrm{blood\_lvn\_mx}} &= \mathrm{BP}_{\mathrm{lvn\_mx}} \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
\mathrm{Cve}_{\mathrm{free\_lvn\_mx}} &= \mathrm{fu}_{\mathrm{lvn\_mx}} \cdot \mathrm{Cve}_{\mathrm{lvn\_mx}} \\[1ex]
\mathrm{Cve}_{\mathrm{blood\_lvn\_mx}} &= \mathrm{BP}_{\mathrm{lvn\_mx}} \cdot \mathrm{Cve}_{\mathrm{lvn\_mx}} \\[1ex]
\mathrm{Cpo}_{\mathrm{free\_lvn\_mx}} &= \mathrm{fu}_{\mathrm{lvn\_mx}} \cdot \mathrm{Cpo}_{\mathrm{lvn\_mx}} \\[1ex]
\mathrm{Cpo}_{\mathrm{blood\_lvn\_mx}} &= \mathrm{BP}_{\mathrm{lvn\_mx}} \cdot \mathrm{Cpo}_{\mathrm{lvn\_mx}} \\[1ex]
\mathrm{Aurine}_{\mathrm{lvntot}} &= \mathrm{Aurine}_{\mathrm{lvn}} + \mathrm{Aurine}_{\mathrm{lvn\_m2}} + \mathrm{Aurine}_{\mathrm{lvn\_mx}} \\[1ex]
\mathrm{Afeces}_{\mathrm{lvntot}} &= \mathrm{Afeces}_{\mathrm{lvn}} + \mathrm{Afeces}_{\mathrm{lvn\_m2}} + \mathrm{Afeces}_{\mathrm{lvn\_mx}} \\[1ex]
\mathrm{Cout}_{\mathrm{lu\_lvn}} &= \mathrm{LU}_{\mathrm{\_Cpl\_lvn}} \\[1ex]
\mathrm{LU}_{\mathrm{\_Cu\_ti\_lvn}} &= \frac{\mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{LU}_{\mathrm{\_Cti\_lvn}} \\[1ex]
\mathrm{Cout}_{\mathrm{lu\_lvn\_m2}} &= \mathrm{LU}_{\mathrm{\_Cpl\_lvn\_m2}} \\[1ex]
\mathrm{Cout}_{\mathrm{lu\_lvn\_mx}} &= \mathrm{LU}_{\mathrm{\_Cpl\_lvn\_mx}} \\[1ex]
\mathrm{Cout}_{\mathrm{he\_lvn}} &= \mathrm{HE}_{\mathrm{\_Cpl\_lvn}} \\[1ex]
\mathrm{HE}_{\mathrm{\_Cu\_ti\_lvn}} &= \frac{\mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{HE}_{\mathrm{\_Cti\_lvn}} \\[1ex]
\mathrm{Cout}_{\mathrm{he\_lvn\_m2}} &= \mathrm{HE}_{\mathrm{\_Cpl\_lvn\_m2}} \\[1ex]
\mathrm{Cout}_{\mathrm{he\_lvn\_mx}} &= \mathrm{HE}_{\mathrm{\_Cpl\_lvn\_mx}} \\[1ex]
\mathrm{Cout}_{\mathrm{br\_lvn}} &= \mathrm{BR}_{\mathrm{\_Cpl\_lvn}} \\[1ex]
\mathrm{BR}_{\mathrm{\_Cu\_ti\_lvn}} &= \frac{\mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{BR}_{\mathrm{\_Cti\_lvn}} \\[1ex]
\mathrm{Cout}_{\mathrm{br\_lvn\_m2}} &= \mathrm{BR}_{\mathrm{\_Cpl\_lvn\_m2}} \\[1ex]
\mathrm{Cout}_{\mathrm{br\_lvn\_mx}} &= \mathrm{BR}_{\mathrm{\_Cpl\_lvn\_mx}} \\[1ex]
\mathrm{Cout}_{\mathrm{li\_lvn}} &= \mathrm{LI}_{\mathrm{\_Cpl\_lvn}} \\[1ex]
\mathrm{Chv}_{\mathrm{lvn}} &= \frac{\mathopen{}\left(1 - f_{\mathrm{shunt}}\right) \cdot \mathrm{Qh} \cdot \mathrm{Cout}_{\mathrm{li\_lvn}} + f_{\mathrm{shunt}} \cdot \mathopen{}\left(\mathrm{Qha} \cdot \mathrm{Car}_{\mathrm{lvn}} + \mathrm{Qpo} \cdot \mathrm{Cpo}_{\mathrm{lvn}}\right)}{\mathrm{Qh}} \\[1ex]
\mathrm{Chv}_{\mathrm{free\_lvn}} &= \mathrm{fu}_{\mathrm{lvn}} \cdot \mathrm{Chv}_{\mathrm{lvn}} \\[1ex]
\mathrm{Chv}_{\mathrm{blood\_lvn}} &= \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Chv}_{\mathrm{lvn}} \\[1ex]
\mathrm{LI}_{\mathrm{\_Cu\_ti\_lvn}} &= \frac{\mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{LI}_{\mathrm{\_Cti\_lvn}} \\[1ex]
\mathrm{Cout}_{\mathrm{li\_lvn\_m2}} &= \mathrm{LI}_{\mathrm{\_Cpl\_lvn\_m2}} \\[1ex]
\mathrm{Chv}_{\mathrm{lvn\_m2}} &= \frac{\mathopen{}\left(1 - f_{\mathrm{shunt}}\right) \cdot \mathrm{Qh} \cdot \mathrm{Cout}_{\mathrm{li\_lvn\_m2}} + f_{\mathrm{shunt}} \cdot \mathopen{}\left(\mathrm{Qha} \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} + \mathrm{Qpo} \cdot \mathrm{Cpo}_{\mathrm{lvn\_m2}}\right)}{\mathrm{Qh}} \\[1ex]
\mathrm{Chv}_{\mathrm{free\_lvn\_m2}} &= \mathrm{fu}_{\mathrm{lvn\_m2}} \cdot \mathrm{Chv}_{\mathrm{lvn\_m2}} \\[1ex]
\mathrm{Chv}_{\mathrm{blood\_lvn\_m2}} &= \mathrm{BP}_{\mathrm{lvn\_m2}} \cdot \mathrm{Chv}_{\mathrm{lvn\_m2}} \\[1ex]
\mathrm{LI}_{\mathrm{\_Cu\_is\_lvn\_m2}} &= \frac{\mathrm{fu}_{\mathrm{lvn\_m2}}}{\mathrm{LI}_{\mathrm{\_K\_int\_pls\_lvn\_m2}}} \cdot \mathrm{LI}_{\mathrm{\_Cis\_lvn\_m2}} \\[1ex]
\mathrm{LI}_{\mathrm{\_Cu\_ic\_lvn\_m2}} &= \frac{\mathrm{fu}_{\mathrm{lvn\_m2}}}{\mathrm{LI}_{\mathrm{\_K\_cell\_pls\_lvn\_m2}}} \cdot \mathrm{LI}_{\mathrm{\_Cic\_lvn\_m2}} \\[1ex]
\mathrm{Cout}_{\mathrm{li\_lvn\_mx}} &= \mathrm{LI}_{\mathrm{\_Cpl\_lvn\_mx}} \\[1ex]
\mathrm{Chv}_{\mathrm{lvn\_mx}} &= \frac{\mathopen{}\left(1 - f_{\mathrm{shunt}}\right) \cdot \mathrm{Qh} \cdot \mathrm{Cout}_{\mathrm{li\_lvn\_mx}} + f_{\mathrm{shunt}} \cdot \mathopen{}\left(\mathrm{Qha} \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} + \mathrm{Qpo} \cdot \mathrm{Cpo}_{\mathrm{lvn\_mx}}\right)}{\mathrm{Qh}} \\[1ex]
\mathrm{Chv}_{\mathrm{free\_lvn\_mx}} &= \mathrm{fu}_{\mathrm{lvn\_mx}} \cdot \mathrm{Chv}_{\mathrm{lvn\_mx}} \\[1ex]
\mathrm{Chv}_{\mathrm{blood\_lvn\_mx}} &= \mathrm{BP}_{\mathrm{lvn\_mx}} \cdot \mathrm{Chv}_{\mathrm{lvn\_mx}} \\[1ex]
\mathrm{LI}_{\mathrm{\_Cu\_is\_lvn\_mx}} &= \frac{\mathrm{fu}_{\mathrm{lvn\_mx}}}{\mathrm{LI}_{\mathrm{\_K\_int\_pls\_lvn\_mx}}} \cdot \mathrm{LI}_{\mathrm{\_Cis\_lvn\_mx}} \\[1ex]
\mathrm{LI}_{\mathrm{\_Cu\_ic\_lvn\_mx}} &= \frac{\mathrm{fu}_{\mathrm{lvn\_mx}}}{\mathrm{LI}_{\mathrm{\_K\_cell\_pls\_lvn\_mx}}} \cdot \mathrm{LI}_{\mathrm{\_Cic\_lvn\_mx}} \\[1ex]
\mathrm{Cout}_{\mathrm{ki\_lvn}} &= \mathrm{KI}_{\mathrm{\_Cpl\_lvn}} \\[1ex]
\mathrm{KI}_{\mathrm{\_Cu\_ti\_lvn}} &= \frac{\mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{KI}_{\mathrm{\_Cti\_lvn}} \\[1ex]
\mathrm{Cout}_{\mathrm{ki\_lvn\_m2}} &= \mathrm{KI}_{\mathrm{\_Cpl\_lvn\_m2}} \\[1ex]
\mathrm{Cout}_{\mathrm{ki\_lvn\_mx}} &= \mathrm{KI}_{\mathrm{\_Cpl\_lvn\_mx}} \\[1ex]
\mathrm{Cout}_{\mathrm{st\_lvn}} &= \mathrm{ST}_{\mathrm{\_Cpl\_lvn}} \\[1ex]
\mathrm{ST}_{\mathrm{\_Cu\_ti\_lvn}} &= \frac{\mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{ST}_{\mathrm{\_Cti\_lvn}} \\[1ex]
\mathrm{Cout}_{\mathrm{st\_lvn\_m2}} &= \mathrm{ST}_{\mathrm{\_Cpl\_lvn\_m2}} \\[1ex]
\mathrm{Cout}_{\mathrm{st\_lvn\_mx}} &= \mathrm{ST}_{\mathrm{\_Cpl\_lvn\_mx}} \\[1ex]
\mathrm{Cout}_{\mathrm{si\_lvn}} &= \mathrm{GU}_{\mathrm{\_Cpl\_lvn}} \\[1ex]
\mathrm{GU}_{\mathrm{\_Cu\_ti\_lvn}} &= \frac{\mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{GU}_{\mathrm{\_Cti\_lvn}} \\[1ex]
\mathrm{GU}_{\mathrm{\_age\_dis\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_W\_dis\_lvn}}}{\frac{\mathrm{PODOSE}_{\mathrm{lvn}}}{\mathrm{Mr}_{\mathrm{lvn}}} + \mathrm{GU}_{\mathrm{\_Asolid\_du\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_jej1\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_jej2\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_ile1\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_ile2\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_cae\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_asc\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_tra\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_des\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_sig\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_rec\_lvn}} + 10^{-18}} \\[1ex]
\mathrm{GU}_{\mathrm{\_u\_dis\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_age\_dis\_lvn}} - \mathrm{lag}_{\mathrm{dis\_lvn}}}{0.02 \cdot \mathrm{t50}_{\mathrm{dis\_lvn}}} + 0.5 \\[1ex]
\mathrm{GU}_{\mathrm{\_tau\_dis\_lvn}} &= \begin{cases} 0 & \text{if } \mathrm{GU}_{\mathrm{\_u\_dis\_lvn}} \leq 0 \\ 0.02 \cdot \mathrm{t50}_{\mathrm{dis\_lvn}} \cdot \mathrm{GU}_{\mathrm{\_u\_dis\_lvn}}^{4} \cdot \mathopen{}\left(2.5 - 3 \cdot \mathrm{GU}_{\mathrm{\_u\_dis\_lvn}} + \mathrm{GU}_{\mathrm{\_u\_dis\_lvn}}^{2}\right) & \text{if } \mathrm{GU}_{\mathrm{\_u\_dis\_lvn}} < 1 \\ \mathrm{GU}_{\mathrm{\_age\_dis\_lvn}} - \mathrm{lag}_{\mathrm{dis\_lvn}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{GU}_{\mathrm{\_fon\_dis\_lvn}} &= \begin{cases} 0 & \text{if } \mathrm{GU}_{\mathrm{\_u\_dis\_lvn}} \leq 0 \\ \mathrm{GU}_{\mathrm{\_u\_dis\_lvn}}^{3} \cdot \mathopen{}\left(10 - 15 \cdot \mathrm{GU}_{\mathrm{\_u\_dis\_lvn}} + 6 \cdot \mathrm{GU}_{\mathrm{\_u\_dis\_lvn}}^{2}\right) & \text{if } \mathrm{GU}_{\mathrm{\_u\_dis\_lvn}} < 1 \\ 1 & \text{otherwise} \end{cases} \\[1ex]
\mathrm{GU}_{\mathrm{\_kdis\_lvn}} &= \begin{cases} 0 & \text{if } \mathrm{GU}_{\mathrm{\_u\_dis\_lvn}} \leq 0 \\ \frac{0.693147180559945 \cdot \mathrm{shape}_{\mathrm{dis\_lvn}}}{\mathrm{t50}_{\mathrm{dis\_lvn}}} \cdot \mathopen{}\left(\frac{\mathrm{GU}_{\mathrm{\_tau\_dis\_lvn}}}{\mathrm{t50}_{\mathrm{dis\_lvn}}}\right)^{\mathrm{shape}_{\mathrm{dis\_lvn}} - 1} \cdot \mathrm{GU}_{\mathrm{\_fon\_dis\_lvn}} & \text{otherwise} \end{cases} \\[1ex]
\mathrm{Cout}_{\mathrm{si\_lvn\_m2}} &= \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}} \\[1ex]
\mathrm{Cout}_{\mathrm{si\_lvn\_mx}} &= \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}} \\[1ex]
\mathrm{Cout}_{\mathrm{sp\_lvn}} &= \mathrm{SP}_{\mathrm{\_Cpl\_lvn}} \\[1ex]
\mathrm{SP}_{\mathrm{\_Cu\_ti\_lvn}} &= \frac{\mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{SP}_{\mathrm{\_Cti\_lvn}} \\[1ex]
\mathrm{Cout}_{\mathrm{sp\_lvn\_m2}} &= \mathrm{SP}_{\mathrm{\_Cpl\_lvn\_m2}} \\[1ex]
\mathrm{Cout}_{\mathrm{sp\_lvn\_mx}} &= \mathrm{SP}_{\mathrm{\_Cpl\_lvn\_mx}} \\[1ex]
\mathrm{Cout}_{\mathrm{pa\_lvn}} &= \mathrm{PA}_{\mathrm{\_Cpl\_lvn}} \\[1ex]
\mathrm{PA}_{\mathrm{\_Cu\_ti\_lvn}} &= \frac{\mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{PA}_{\mathrm{\_Cti\_lvn}} \\[1ex]
\mathrm{Cout}_{\mathrm{pa\_lvn\_m2}} &= \mathrm{PA}_{\mathrm{\_Cpl\_lvn\_m2}} \\[1ex]
\mathrm{Cout}_{\mathrm{pa\_lvn\_mx}} &= \mathrm{PA}_{\mathrm{\_Cpl\_lvn\_mx}} \\[1ex]
\mathrm{Cout}_{\mathrm{mu\_lvn}} &= \mathrm{MU}_{\mathrm{\_Cpl\_lvn}} \\[1ex]
\mathrm{MU}_{\mathrm{\_Cu\_ti\_lvn}} &= \frac{\mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{MU}_{\mathrm{\_Cti\_lvn}} \\[1ex]
\mathrm{Cout}_{\mathrm{mu\_lvn\_m2}} &= \mathrm{MU}_{\mathrm{\_Cpl\_lvn\_m2}} \\[1ex]
\mathrm{Cout}_{\mathrm{mu\_lvn\_mx}} &= \mathrm{MU}_{\mathrm{\_Cpl\_lvn\_mx}} \\[1ex]
\mathrm{Cout}_{\mathrm{sk\_lvn}} &= \mathrm{SK}_{\mathrm{\_Cpl\_lvn}} \\[1ex]
\mathrm{Carm}_{\mathrm{lvn}} &= w_{\mathrm{arm\_sk}} \cdot \mathrm{Cout}_{\mathrm{sk\_lvn}} + w_{\mathrm{arm\_mu}} \cdot \mathrm{Cout}_{\mathrm{mu\_lvn}} \\[1ex]
\mathrm{Carm}_{\mathrm{free\_lvn}} &= \mathrm{fu}_{\mathrm{lvn}} \cdot \mathrm{Carm}_{\mathrm{lvn}} \\[1ex]
\mathrm{Carm}_{\mathrm{blood\_lvn}} &= \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Carm}_{\mathrm{lvn}} \\[1ex]
\mathrm{Carm}_{\mathrm{free\_uc\_lvn}} &= f_{\mathrm{fu\_uc\_lvn}} \cdot \mathrm{Carm}_{\mathrm{free\_lvn}} \\[1ex]
\mathrm{SK}_{\mathrm{\_Cu\_ti\_lvn}} &= \frac{\mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{SK}_{\mathrm{\_Cti\_lvn}} \\[1ex]
\mathrm{Cout}_{\mathrm{sk\_lvn\_m2}} &= \mathrm{SK}_{\mathrm{\_Cpl\_lvn\_m2}} \\[1ex]
\mathrm{Carm}_{\mathrm{lvn\_m2}} &= w_{\mathrm{arm\_sk}} \cdot \mathrm{Cout}_{\mathrm{sk\_lvn\_m2}} + w_{\mathrm{arm\_mu}} \cdot \mathrm{Cout}_{\mathrm{mu\_lvn\_m2}} \\[1ex]
\mathrm{Carm}_{\mathrm{free\_lvn\_m2}} &= \mathrm{fu}_{\mathrm{lvn\_m2}} \cdot \mathrm{Carm}_{\mathrm{lvn\_m2}} \\[1ex]
\mathrm{Carm}_{\mathrm{blood\_lvn\_m2}} &= \mathrm{BP}_{\mathrm{lvn\_m2}} \cdot \mathrm{Carm}_{\mathrm{lvn\_m2}} \\[1ex]
\mathrm{Cout}_{\mathrm{sk\_lvn\_mx}} &= \mathrm{SK}_{\mathrm{\_Cpl\_lvn\_mx}} \\[1ex]
\mathrm{Carm}_{\mathrm{lvn\_mx}} &= w_{\mathrm{arm\_sk}} \cdot \mathrm{Cout}_{\mathrm{sk\_lvn\_mx}} + w_{\mathrm{arm\_mu}} \cdot \mathrm{Cout}_{\mathrm{mu\_lvn\_mx}} \\[1ex]
\mathrm{Carm}_{\mathrm{free\_lvn\_mx}} &= \mathrm{fu}_{\mathrm{lvn\_mx}} \cdot \mathrm{Carm}_{\mathrm{lvn\_mx}} \\[1ex]
\mathrm{Carm}_{\mathrm{blood\_lvn\_mx}} &= \mathrm{BP}_{\mathrm{lvn\_mx}} \cdot \mathrm{Carm}_{\mathrm{lvn\_mx}} \\[1ex]
\mathrm{Carm}_{\mathrm{lvntot}} &= \mathrm{Carm}_{\mathrm{lvn}} + \mathrm{Carm}_{\mathrm{lvn\_m2}} + \mathrm{Carm}_{\mathrm{lvn\_mx}} \\[1ex]
\mathrm{Cout}_{\mathrm{ad\_lvn}} &= \mathrm{AD}_{\mathrm{\_Cpl\_lvn}} \\[1ex]
\mathrm{AD}_{\mathrm{\_Cu\_ti\_lvn}} &= \frac{\mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{AD}_{\mathrm{\_Cti\_lvn}} \\[1ex]
\mathrm{Cout}_{\mathrm{ad\_lvn\_m2}} &= \mathrm{AD}_{\mathrm{\_Cpl\_lvn\_m2}} \\[1ex]
\mathrm{Cout}_{\mathrm{ad\_lvn\_mx}} &= \mathrm{AD}_{\mathrm{\_Cpl\_lvn\_mx}} \\[1ex]
\mathrm{Cout}_{\mathrm{bo\_lvn}} &= \mathrm{BO}_{\mathrm{\_Cpl\_lvn}} \\[1ex]
\mathrm{BO}_{\mathrm{\_Cu\_ti\_lvn}} &= \frac{\mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{BO}_{\mathrm{\_Cti\_lvn}} \\[1ex]
\mathrm{Cout}_{\mathrm{bo\_lvn\_m2}} &= \mathrm{BO}_{\mathrm{\_Cpl\_lvn\_m2}} \\[1ex]
\mathrm{Cout}_{\mathrm{bo\_lvn\_mx}} &= \mathrm{BO}_{\mathrm{\_Cpl\_lvn\_mx}} \\[1ex]
\mathrm{Cout}_{\mathrm{go\_lvn}} &= \mathrm{GO}_{\mathrm{\_Cpl\_lvn}} \\[1ex]
\mathrm{GO}_{\mathrm{\_Cu\_ti\_lvn}} &= \frac{\mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{GO}_{\mathrm{\_Cti\_lvn}} \\[1ex]
\mathrm{Cout}_{\mathrm{go\_lvn\_m2}} &= \mathrm{GO}_{\mathrm{\_Cpl\_lvn\_m2}} \\[1ex]
\mathrm{Cout}_{\mathrm{go\_lvn\_mx}} &= \mathrm{GO}_{\mathrm{\_Cpl\_lvn\_mx}} \\[1ex]
\mathrm{PD}_{\mathrm{\_I\_lvn}} &= \frac{\mathrm{Cve}_{\mathrm{free\_lvn}}}{\mathrm{Cve}_{\mathrm{free\_lvn}} + \mathrm{PD}_{\mathrm{\_IC50\_lvn}}} \\[1ex]
\mathrm{PD}_{\mathrm{\_VEGF}} &= \mathrm{PD}_{\mathrm{\_VEGF\_ref}} \cdot \mathrm{PD}_{\mathrm{\_VEGF\_ratio}} \\[1ex]
\mathrm{PD}_{\mathrm{\_VEGF\_change}} &= \mathrm{PD}_{\mathrm{\_VEGF}} - \mathrm{PD}_{\mathrm{\_VEGF\_ref}} \\[1ex]
\mathrm{PD}_{\mathrm{\_VEGF\_relchange}} &= \mathrm{PD}_{\mathrm{\_VEGF\_ratio}} - 1 \\[1ex]
\mathrm{PD}_{\mathrm{\_ANG2}} &= \mathrm{PD}_{\mathrm{\_ANG2\_ref}} \cdot \mathrm{PD}_{\mathrm{\_ANG2\_ratio}} \\[1ex]
\mathrm{PD}_{\mathrm{\_ANG2\_change}} &= \mathrm{PD}_{\mathrm{\_ANG2}} - \mathrm{PD}_{\mathrm{\_ANG2\_ref}} \\[1ex]
\mathrm{PD}_{\mathrm{\_ANG2\_relchange}} &= \mathrm{PD}_{\mathrm{\_ANG2\_ratio}} - 1 \\[1ex]
\mathrm{PD}_{\mathrm{\_FGF19}} &= \mathrm{PD}_{\mathrm{\_FGF19\_ref}} \cdot \mathrm{PD}_{\mathrm{\_FGF19\_ratio}} \\[1ex]
\mathrm{PD}_{\mathrm{\_FGF19\_change}} &= \mathrm{PD}_{\mathrm{\_FGF19}} - \mathrm{PD}_{\mathrm{\_FGF19\_ref}} \\[1ex]
\mathrm{PD}_{\mathrm{\_FGF19\_relchange}} &= \mathrm{PD}_{\mathrm{\_FGF19\_ratio}} - 1 \\[1ex]
\mathrm{PD}_{\mathrm{\_FGF23}} &= \mathrm{PD}_{\mathrm{\_FGF23\_ref}} \cdot \mathrm{PD}_{\mathrm{\_FGF23\_ratio}} \\[1ex]
\mathrm{PD}_{\mathrm{\_FGF23\_change}} &= \mathrm{PD}_{\mathrm{\_FGF23}} - \mathrm{PD}_{\mathrm{\_FGF23\_ref}} \\[1ex]
\mathrm{PD}_{\mathrm{\_FGF23\_relchange}} &= \mathrm{PD}_{\mathrm{\_FGF23\_ratio}} - 1 \\[1ex]
\mathrm{PD}_{\mathrm{\_V\_viable\_tumor}} &= \mathrm{PD}_{\mathrm{\_Vs\_tumor}} + \mathrm{PD}_{\mathrm{\_Vr\_tumor}} \\[1ex]
\mathrm{PD}_{\mathrm{\_V\_tumor}} &= \mathrm{PD}_{\mathrm{\_V\_viable\_tumor}} + \mathrm{PD}_{\mathrm{\_D\_tumor}} \\[1ex]
\mathrm{PD}_{\mathrm{\_SLD\_ratio}} &= \mathrm{PD}_{\mathrm{\_V\_tumor}}^{\frac{1}{3}} \\[1ex]
\mathrm{PD}_{\mathrm{\_SLD\_relchange}} &= \mathrm{PD}_{\mathrm{\_SLD\_ratio}} - 1 \\[1ex]
\mathrm{PD}_{\mathrm{\_SLDv\_ratio}} &= \mathrm{PD}_{\mathrm{\_V\_viable\_tumor}}^{\frac{1}{3}} \\[1ex]
\mathrm{PD}_{\mathrm{\_SLDv\_relchange}} &= \mathrm{PD}_{\mathrm{\_SLDv\_ratio}} - 1 \\[1ex]
\mathrm{PD}_{\mathrm{\_Tg\_relchange}} &= \mathrm{PD}_{\mathrm{\_Tg\_ratio}} - 1 \\[1ex]
\mathrm{Rurine}_{\mathrm{lvn}} &= v_{\mathrm{KI\_\_J\_gfr\_lvn}} \\[1ex]
\mathrm{Rurine}_{\mathrm{lvn\_m2}} &= v_{\mathrm{KI\_\_J\_gfr\_lvn\_m2}} \\[1ex]
\mathrm{Rurine}_{\mathrm{lvn\_mx}} &= v_{\mathrm{KI\_\_J\_gfr\_lvn\_mx}}
\end{aligned}
$$

## Reactions

| Rate | Id | Name | Equation | Modifiers |
| --- | --- | --- | --- | --- |
| $v_{\mathrm{J\_iv\_lvn}}$ | `J_iv_lvn` | intravenous application lvn | $\varnothing \longrightarrow \mathrm{Cve}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{LU\_\_J\_in\_ve\_pl\_lvn}}$ | `LU__J_in_ve_pl_lvn` | inflow lvn from venous pool | $\mathrm{Cve}_{\mathrm{lvn}} \longrightarrow \mathrm{LU}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{LU\_\_J\_out\_pl\_lvn}}$ | `LU__J_out_pl_lvn` | outflow lvn into arterial pool | $\mathrm{LU}_{\mathrm{\_Cpl\_lvn}} \longrightarrow \mathrm{Car}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{LU\_\_J\_ti\_lvn}}$ | `LU__J_ti_lvn` | exchange lvn plasma and tissue | $\mathrm{LU}_{\mathrm{\_Cpl\_lvn}} \rightleftharpoons \mathrm{LU}_{\mathrm{\_Cti\_lvn}}$ |  |
| $v_{\mathrm{LU\_\_J\_in\_ve\_pl\_lvn\_m2}}$ | `LU__J_in_ve_pl_lvn_m2` | inflow lvn\_m2 from venous pool | $\mathrm{Cve}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{LU}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{LU\_\_J\_out\_pl\_lvn\_m2}}$ | `LU__J_out_pl_lvn_m2` | outflow lvn\_m2 into arterial pool | $\mathrm{LU}_{\mathrm{\_Cpl\_lvn\_m2}} \longrightarrow \mathrm{Car}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{LU\_\_J\_in\_ve\_pl\_lvn\_mx}}$ | `LU__J_in_ve_pl_lvn_mx` | inflow lvn\_mx from venous pool | $\mathrm{Cve}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{LU}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{LU\_\_J\_out\_pl\_lvn\_mx}}$ | `LU__J_out_pl_lvn_mx` | outflow lvn\_mx into arterial pool | $\mathrm{LU}_{\mathrm{\_Cpl\_lvn\_mx}} \longrightarrow \mathrm{Car}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{HE\_\_J\_in\_ar\_pl\_lvn}}$ | `HE__J_in_ar_pl_lvn` | inflow lvn from arterial pool | $\mathrm{Car}_{\mathrm{lvn}} \longrightarrow \mathrm{HE}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{HE\_\_J\_out\_pl\_lvn}}$ | `HE__J_out_pl_lvn` | outflow lvn into venous pool | $\mathrm{HE}_{\mathrm{\_Cpl\_lvn}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{HE\_\_J\_ti\_lvn}}$ | `HE__J_ti_lvn` | exchange lvn plasma and tissue | $\mathrm{HE}_{\mathrm{\_Cpl\_lvn}} \rightleftharpoons \mathrm{HE}_{\mathrm{\_Cti\_lvn}}$ |  |
| $v_{\mathrm{HE\_\_J\_in\_ar\_pl\_lvn\_m2}}$ | `HE__J_in_ar_pl_lvn_m2` | inflow lvn\_m2 from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{HE}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{HE\_\_J\_out\_pl\_lvn\_m2}}$ | `HE__J_out_pl_lvn_m2` | outflow lvn\_m2 into venous pool | $\mathrm{HE}_{\mathrm{\_Cpl\_lvn\_m2}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{HE\_\_J\_in\_ar\_pl\_lvn\_mx}}$ | `HE__J_in_ar_pl_lvn_mx` | inflow lvn\_mx from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{HE}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{HE\_\_J\_out\_pl\_lvn\_mx}}$ | `HE__J_out_pl_lvn_mx` | outflow lvn\_mx into venous pool | $\mathrm{HE}_{\mathrm{\_Cpl\_lvn\_mx}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{HE\_\_J\_slow\_lvn}}$ | `HE__J_slow_lvn` | exchange lvn tissue and slow pool | $\mathrm{HE}_{\mathrm{\_Cti\_lvn}} \rightleftharpoons \mathrm{HE}_{\mathrm{\_Cslow\_lvn}}$ |  |
| $v_{\mathrm{BR\_\_J\_in\_ar\_pl\_lvn}}$ | `BR__J_in_ar_pl_lvn` | inflow lvn from arterial pool | $\mathrm{Car}_{\mathrm{lvn}} \longrightarrow \mathrm{BR}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{BR\_\_J\_out\_pl\_lvn}}$ | `BR__J_out_pl_lvn` | outflow lvn into venous pool | $\mathrm{BR}_{\mathrm{\_Cpl\_lvn}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{BR\_\_J\_ti\_lvn}}$ | `BR__J_ti_lvn` | exchange lvn plasma and tissue | $\mathrm{BR}_{\mathrm{\_Cpl\_lvn}} \rightleftharpoons \mathrm{BR}_{\mathrm{\_Cti\_lvn}}$ |  |
| $v_{\mathrm{BR\_\_J\_in\_ar\_pl\_lvn\_m2}}$ | `BR__J_in_ar_pl_lvn_m2` | inflow lvn\_m2 from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{BR}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{BR\_\_J\_out\_pl\_lvn\_m2}}$ | `BR__J_out_pl_lvn_m2` | outflow lvn\_m2 into venous pool | $\mathrm{BR}_{\mathrm{\_Cpl\_lvn\_m2}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{BR\_\_J\_in\_ar\_pl\_lvn\_mx}}$ | `BR__J_in_ar_pl_lvn_mx` | inflow lvn\_mx from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{BR}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{BR\_\_J\_out\_pl\_lvn\_mx}}$ | `BR__J_out_pl_lvn_mx` | outflow lvn\_mx into venous pool | $\mathrm{BR}_{\mathrm{\_Cpl\_lvn\_mx}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{BR\_\_J\_slow\_lvn}}$ | `BR__J_slow_lvn` | exchange lvn tissue and slow pool | $\mathrm{BR}_{\mathrm{\_Cti\_lvn}} \rightleftharpoons \mathrm{BR}_{\mathrm{\_Cslow\_lvn}}$ |  |
| $v_{\mathrm{LI\_\_J\_in\_ar\_pl\_lvn}}$ | `LI__J_in_ar_pl_lvn` | inflow lvn from arterial pool | $\mathrm{Car}_{\mathrm{lvn}} \longrightarrow \mathrm{LI}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{LI\_\_J\_shunt\_ar\_pl\_lvn}}$ | `LI__J_shunt_ar_pl_lvn` | shunt lvn from arterial pool past the liver into venous pool | $\mathrm{Car}_{\mathrm{lvn}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{LI\_\_J\_in\_po\_pl\_lvn}}$ | `LI__J_in_po_pl_lvn` | inflow lvn from portal pool | $\mathrm{Cpo}_{\mathrm{lvn}} \longrightarrow \mathrm{LI}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{LI\_\_J\_shunt\_po\_pl\_lvn}}$ | `LI__J_shunt_po_pl_lvn` | shunt lvn from portal pool past the liver into venous pool | $\mathrm{Cpo}_{\mathrm{lvn}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{LI\_\_J\_out\_pl\_lvn}}$ | `LI__J_out_pl_lvn` | outflow lvn into venous pool | $\mathrm{LI}_{\mathrm{\_Cpl\_lvn}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{LI\_\_J\_ti\_lvn}}$ | `LI__J_ti_lvn` | exchange lvn plasma and tissue | $\mathrm{LI}_{\mathrm{\_Cpl\_lvn}} \rightleftharpoons \mathrm{LI}_{\mathrm{\_Cti\_lvn}}$ |  |
| $v_{\mathrm{LI\_\_J\_in\_ar\_pl\_lvn\_m2}}$ | `LI__J_in_ar_pl_lvn_m2` | inflow lvn\_m2 from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{LI}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{LI\_\_J\_shunt\_ar\_pl\_lvn\_m2}}$ | `LI__J_shunt_ar_pl_lvn_m2` | shunt lvn\_m2 from arterial pool past the liver into venous pool | $\mathrm{Car}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{LI\_\_J\_in\_po\_pl\_lvn\_m2}}$ | `LI__J_in_po_pl_lvn_m2` | inflow lvn\_m2 from portal pool | $\mathrm{Cpo}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{LI}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{LI\_\_J\_shunt\_po\_pl\_lvn\_m2}}$ | `LI__J_shunt_po_pl_lvn_m2` | shunt lvn\_m2 from portal pool past the liver into venous pool | $\mathrm{Cpo}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{LI\_\_J\_out\_pl\_lvn\_m2}}$ | `LI__J_out_pl_lvn_m2` | outflow lvn\_m2 into venous pool | $\mathrm{LI}_{\mathrm{\_Cpl\_lvn\_m2}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{LI\_\_J\_is\_lvn\_m2}}$ | `LI__J_is_lvn_m2` | exchange lvn\_m2 plasma and interstitium | $\mathrm{LI}_{\mathrm{\_Cpl\_lvn\_m2}} \rightleftharpoons \mathrm{LI}_{\mathrm{\_Cis\_lvn\_m2}}$ |  |
| $v_{\mathrm{LI\_\_J\_ic\_lvn\_m2}}$ | `LI__J_ic_lvn_m2` | passive exchange lvn\_m2 interstitium and cells | $\mathrm{LI}_{\mathrm{\_Cis\_lvn\_m2}} \rightleftharpoons \mathrm{LI}_{\mathrm{\_Cic\_lvn\_m2}}$ |  |
| $v_{\mathrm{LI\_\_J\_in\_ar\_pl\_lvn\_mx}}$ | `LI__J_in_ar_pl_lvn_mx` | inflow lvn\_mx from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{LI}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{LI\_\_J\_shunt\_ar\_pl\_lvn\_mx}}$ | `LI__J_shunt_ar_pl_lvn_mx` | shunt lvn\_mx from arterial pool past the liver into venous pool | $\mathrm{Car}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{LI\_\_J\_in\_po\_pl\_lvn\_mx}}$ | `LI__J_in_po_pl_lvn_mx` | inflow lvn\_mx from portal pool | $\mathrm{Cpo}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{LI}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{LI\_\_J\_shunt\_po\_pl\_lvn\_mx}}$ | `LI__J_shunt_po_pl_lvn_mx` | shunt lvn\_mx from portal pool past the liver into venous pool | $\mathrm{Cpo}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{LI\_\_J\_out\_pl\_lvn\_mx}}$ | `LI__J_out_pl_lvn_mx` | outflow lvn\_mx into venous pool | $\mathrm{LI}_{\mathrm{\_Cpl\_lvn\_mx}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{LI\_\_J\_is\_lvn\_mx}}$ | `LI__J_is_lvn_mx` | exchange lvn\_mx plasma and interstitium | $\mathrm{LI}_{\mathrm{\_Cpl\_lvn\_mx}} \rightleftharpoons \mathrm{LI}_{\mathrm{\_Cis\_lvn\_mx}}$ |  |
| $v_{\mathrm{LI\_\_J\_ic\_lvn\_mx}}$ | `LI__J_ic_lvn_mx` | passive exchange lvn\_mx interstitium and cells | $\mathrm{LI}_{\mathrm{\_Cis\_lvn\_mx}} \rightleftharpoons \mathrm{LI}_{\mathrm{\_Cic\_lvn\_mx}}$ |  |
| $v_{\mathrm{LI\_\_LVN2M2}}$ | `LI__LVN2M2` | lvn -&gt; lvn\_m2 (CYP3A4) | $\mathrm{LI}_{\mathrm{\_Cti\_lvn}} \longrightarrow \mathrm{LI}_{\mathrm{\_Cic\_lvn\_m2}}$ |  |
| $v_{\mathrm{LI\_\_LVN2MX}}$ | `LI__LVN2MX` | lvn -&gt; lvn\_mx | $\mathrm{LI}_{\mathrm{\_Cti\_lvn}} \longrightarrow \mathrm{LI}_{\mathrm{\_Cic\_lvn\_mx}}$ |  |
| $v_{\mathrm{LI\_\_LVN2M3}}$ | `LI__LVN2M3` | lvn -&gt; lvn\_mx (CYP3A4) | $\mathrm{LI}_{\mathrm{\_Cti\_lvn}} \longrightarrow \mathrm{LI}_{\mathrm{\_Cic\_lvn\_mx}}$ |  |
| $v_{\mathrm{LI\_\_M2EXBI}}$ | `LI__M2EXBI` | efflux lvn\_m2 apical | $\mathrm{LI}_{\mathrm{\_Cic\_lvn\_m2}} \longrightarrow \mathrm{Cbile}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{LI\_\_MXEXBI}}$ | `LI__MXEXBI` | efflux lvn\_mx apical | $\mathrm{LI}_{\mathrm{\_Cic\_lvn\_mx}} \longrightarrow \mathrm{Cbile}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{KI\_\_J\_in\_ar\_pl\_lvn}}$ | `KI__J_in_ar_pl_lvn` | inflow lvn from arterial pool | $\mathrm{Car}_{\mathrm{lvn}} \longrightarrow \mathrm{KI}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{KI\_\_J\_out\_pl\_lvn}}$ | `KI__J_out_pl_lvn` | outflow lvn into venous pool | $\mathrm{KI}_{\mathrm{\_Cpl\_lvn}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{KI\_\_J\_gfr\_lvn}}$ | `KI__J_gfr_lvn` | glomerular filtration lvn | $\mathrm{KI}_{\mathrm{\_Cpl\_lvn}} \longrightarrow \mathrm{Aurine}_{\mathrm{lvn}}$ | $\mathrm{Car}_{\mathrm{lvn}}$ |
| $v_{\mathrm{KI\_\_J\_ti\_lvn}}$ | `KI__J_ti_lvn` | exchange lvn plasma and tissue | $\mathrm{KI}_{\mathrm{\_Cpl\_lvn}} \rightleftharpoons \mathrm{KI}_{\mathrm{\_Cti\_lvn}}$ |  |
| $v_{\mathrm{KI\_\_J\_in\_ar\_pl\_lvn\_m2}}$ | `KI__J_in_ar_pl_lvn_m2` | inflow lvn\_m2 from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{KI}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{KI\_\_J\_out\_pl\_lvn\_m2}}$ | `KI__J_out_pl_lvn_m2` | outflow lvn\_m2 into venous pool | $\mathrm{KI}_{\mathrm{\_Cpl\_lvn\_m2}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{KI\_\_J\_gfr\_lvn\_m2}}$ | `KI__J_gfr_lvn_m2` | glomerular filtration lvn\_m2 | $\mathrm{KI}_{\mathrm{\_Cpl\_lvn\_m2}} \longrightarrow \mathrm{Aurine}_{\mathrm{lvn\_m2}}$ | $\mathrm{Car}_{\mathrm{lvn\_m2}}$ |
| $v_{\mathrm{KI\_\_J\_in\_ar\_pl\_lvn\_mx}}$ | `KI__J_in_ar_pl_lvn_mx` | inflow lvn\_mx from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{KI}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{KI\_\_J\_out\_pl\_lvn\_mx}}$ | `KI__J_out_pl_lvn_mx` | outflow lvn\_mx into venous pool | $\mathrm{KI}_{\mathrm{\_Cpl\_lvn\_mx}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{KI\_\_J\_gfr\_lvn\_mx}}$ | `KI__J_gfr_lvn_mx` | glomerular filtration lvn\_mx | $\mathrm{KI}_{\mathrm{\_Cpl\_lvn\_mx}} \longrightarrow \mathrm{Aurine}_{\mathrm{lvn\_mx}}$ | $\mathrm{Car}_{\mathrm{lvn\_mx}}$ |
| $v_{\mathrm{ST\_\_J\_in\_ar\_pl\_lvn}}$ | `ST__J_in_ar_pl_lvn` | inflow lvn from arterial pool | $\mathrm{Car}_{\mathrm{lvn}} \longrightarrow \mathrm{ST}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{ST\_\_J\_out\_pl\_lvn}}$ | `ST__J_out_pl_lvn` | outflow lvn into portal pool | $\mathrm{ST}_{\mathrm{\_Cpl\_lvn}} \longrightarrow \mathrm{Cpo}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{ST\_\_J\_ti\_lvn}}$ | `ST__J_ti_lvn` | exchange lvn plasma and tissue | $\mathrm{ST}_{\mathrm{\_Cpl\_lvn}} \rightleftharpoons \mathrm{ST}_{\mathrm{\_Cti\_lvn}}$ |  |
| $v_{\mathrm{ST\_\_J\_in\_ar\_pl\_lvn\_m2}}$ | `ST__J_in_ar_pl_lvn_m2` | inflow lvn\_m2 from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{ST}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{ST\_\_J\_out\_pl\_lvn\_m2}}$ | `ST__J_out_pl_lvn_m2` | outflow lvn\_m2 into portal pool | $\mathrm{ST}_{\mathrm{\_Cpl\_lvn\_m2}} \longrightarrow \mathrm{Cpo}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{ST\_\_J\_in\_ar\_pl\_lvn\_mx}}$ | `ST__J_in_ar_pl_lvn_mx` | inflow lvn\_mx from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{ST}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{ST\_\_J\_out\_pl\_lvn\_mx}}$ | `ST__J_out_pl_lvn_mx` | outflow lvn\_mx into portal pool | $\mathrm{ST}_{\mathrm{\_Cpl\_lvn\_mx}} \longrightarrow \mathrm{Cpo}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_in\_ar\_pl\_lvn}}$ | `GU__J_in_ar_pl_lvn` | inflow lvn from arterial pool | $\mathrm{Car}_{\mathrm{lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_out\_pl\_lvn}}$ | `GU__J_out_pl_lvn` | outflow lvn into portal pool | $\mathrm{GU}_{\mathrm{\_Cpl\_lvn}} \longrightarrow \mathrm{Cpo}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_ti\_lvn}}$ | `GU__J_ti_lvn` | exchange lvn plasma and tissue | $\mathrm{GU}_{\mathrm{\_Cpl\_lvn}} \rightleftharpoons \mathrm{GU}_{\mathrm{\_Cti\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_st\_lvn}}$ | `GU__J_tr_st_lvn` | transit lvn stomach | $\mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_du\_lvn}}$ | `GU__J_tr_du_lvn` | transit lvn duodenum | $\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_du\_lvn}}$ | `GU__J_abs_du_lvn` | absorption lvn duodenum | $\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_feces\_du\_lvn}}$ | `GU__J_feces_du_lvn` | unabsorbed fraction lvn duodenum into the feces | $\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn}} \longrightarrow \mathrm{Afeces}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_jej1\_lvn}}$ | `GU__J_tr_jej1_lvn` | transit lvn upper jejunum | $\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_jej1\_lvn}}$ | `GU__J_abs_jej1_lvn` | absorption lvn upper jejunum | $\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_feces\_jej1\_lvn}}$ | `GU__J_feces_jej1_lvn` | unabsorbed fraction lvn upper jejunum into the feces | $\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn}} \longrightarrow \mathrm{Afeces}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_jej2\_lvn}}$ | `GU__J_tr_jej2_lvn` | transit lvn lower jejunum | $\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_jej2\_lvn}}$ | `GU__J_abs_jej2_lvn` | absorption lvn lower jejunum | $\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_feces\_jej2\_lvn}}$ | `GU__J_feces_jej2_lvn` | unabsorbed fraction lvn lower jejunum into the feces | $\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn}} \longrightarrow \mathrm{Afeces}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_ile1\_lvn}}$ | `GU__J_tr_ile1_lvn` | transit lvn upper ileum | $\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_ile1\_lvn}}$ | `GU__J_abs_ile1_lvn` | absorption lvn upper ileum | $\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_feces\_ile1\_lvn}}$ | `GU__J_feces_ile1_lvn` | unabsorbed fraction lvn upper ileum into the feces | $\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn}} \longrightarrow \mathrm{Afeces}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_ile2\_lvn}}$ | `GU__J_tr_ile2_lvn` | transit lvn lower ileum | $\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_ile2\_lvn}}$ | `GU__J_abs_ile2_lvn` | absorption lvn lower ileum | $\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_feces\_ile2\_lvn}}$ | `GU__J_feces_ile2_lvn` | unabsorbed fraction lvn lower ileum into the feces | $\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn}} \longrightarrow \mathrm{Afeces}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_cae\_lvn}}$ | `GU__J_tr_cae_lvn` | transit lvn caecum | $\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_cae\_lvn}}$ | `GU__J_abs_cae_lvn` | absorption lvn caecum | $\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_feces\_cae\_lvn}}$ | `GU__J_feces_cae_lvn` | unabsorbed fraction lvn caecum into the feces | $\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn}} \longrightarrow \mathrm{Afeces}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_asc\_lvn}}$ | `GU__J_tr_asc_lvn` | transit lvn colon ascendens | $\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_asc\_lvn}}$ | `GU__J_abs_asc_lvn` | absorption lvn colon ascendens | $\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_feces\_asc\_lvn}}$ | `GU__J_feces_asc_lvn` | unabsorbed fraction lvn colon ascendens into the feces | $\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn}} \longrightarrow \mathrm{Afeces}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_tra\_lvn}}$ | `GU__J_tr_tra_lvn` | transit lvn colon transversum | $\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_tra\_lvn}}$ | `GU__J_abs_tra_lvn` | absorption lvn colon transversum | $\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_feces\_tra\_lvn}}$ | `GU__J_feces_tra_lvn` | unabsorbed fraction lvn colon transversum into the feces | $\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn}} \longrightarrow \mathrm{Afeces}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_des\_lvn}}$ | `GU__J_tr_des_lvn` | transit lvn colon descendens | $\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_des\_lvn}}$ | `GU__J_abs_des_lvn` | absorption lvn colon descendens | $\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_feces\_des\_lvn}}$ | `GU__J_feces_des_lvn` | unabsorbed fraction lvn colon descendens into the feces | $\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn}} \longrightarrow \mathrm{Afeces}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_sig\_lvn}}$ | `GU__J_tr_sig_lvn` | transit lvn colon sigmoid | $\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_sig\_lvn}}$ | `GU__J_abs_sig_lvn` | absorption lvn colon sigmoid | $\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_feces\_sig\_lvn}}$ | `GU__J_feces_sig_lvn` | unabsorbed fraction lvn colon sigmoid into the feces | $\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn}} \longrightarrow \mathrm{Afeces}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_rec\_lvn}}$ | `GU__J_tr_rec_lvn` | transit lvn rectum | $\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn}} \longrightarrow \mathrm{Afeces}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_rec\_lvn}}$ | `GU__J_abs_rec_lvn` | absorption lvn rectum | $\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_feces\_rec\_lvn}}$ | `GU__J_feces_rec_lvn` | unabsorbed fraction lvn rectum into the feces | $\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn}} \longrightarrow \mathrm{Afeces}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_bile\_lvn}}$ | `GU__J_bile_lvn` | transit lvn bile to intestinal lumen | $\mathrm{Cbile}_{\mathrm{lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_po\_lvn}}$ | `GU__J_po_lvn` | dissolution lvn (tablet) stomach | $\varnothing \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_trs\_st\_lvn}}$ | `GU__J_trs_st_lvn` | transit lvn undissolved stomach | $\varnothing \longrightarrow \mathrm{GU}_{\mathrm{\_Asolid\_du\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_dis\_du\_lvn}}$ | `GU__J_dis_du_lvn` | dissolution lvn duodenum | $\mathrm{GU}_{\mathrm{\_Asolid\_du\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_trs\_du\_lvn}}$ | `GU__J_trs_du_lvn` | transit lvn undissolved duodenum | $\mathrm{GU}_{\mathrm{\_Asolid\_du\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Asolid\_jej1\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_dis\_jej1\_lvn}}$ | `GU__J_dis_jej1_lvn` | dissolution lvn upper jejunum | $\mathrm{GU}_{\mathrm{\_Asolid\_jej1\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_trs\_jej1\_lvn}}$ | `GU__J_trs_jej1_lvn` | transit lvn undissolved upper jejunum | $\mathrm{GU}_{\mathrm{\_Asolid\_jej1\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Asolid\_jej2\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_dis\_jej2\_lvn}}$ | `GU__J_dis_jej2_lvn` | dissolution lvn lower jejunum | $\mathrm{GU}_{\mathrm{\_Asolid\_jej2\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_trs\_jej2\_lvn}}$ | `GU__J_trs_jej2_lvn` | transit lvn undissolved lower jejunum | $\mathrm{GU}_{\mathrm{\_Asolid\_jej2\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Asolid\_ile1\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_dis\_ile1\_lvn}}$ | `GU__J_dis_ile1_lvn` | dissolution lvn upper ileum | $\mathrm{GU}_{\mathrm{\_Asolid\_ile1\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_trs\_ile1\_lvn}}$ | `GU__J_trs_ile1_lvn` | transit lvn undissolved upper ileum | $\mathrm{GU}_{\mathrm{\_Asolid\_ile1\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Asolid\_ile2\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_dis\_ile2\_lvn}}$ | `GU__J_dis_ile2_lvn` | dissolution lvn lower ileum | $\mathrm{GU}_{\mathrm{\_Asolid\_ile2\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_trs\_ile2\_lvn}}$ | `GU__J_trs_ile2_lvn` | transit lvn undissolved lower ileum | $\mathrm{GU}_{\mathrm{\_Asolid\_ile2\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Asolid\_cae\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_dis\_cae\_lvn}}$ | `GU__J_dis_cae_lvn` | dissolution lvn caecum | $\mathrm{GU}_{\mathrm{\_Asolid\_cae\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_trs\_cae\_lvn}}$ | `GU__J_trs_cae_lvn` | transit lvn undissolved caecum | $\mathrm{GU}_{\mathrm{\_Asolid\_cae\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Asolid\_asc\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_dis\_asc\_lvn}}$ | `GU__J_dis_asc_lvn` | dissolution lvn colon ascendens | $\mathrm{GU}_{\mathrm{\_Asolid\_asc\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_trs\_asc\_lvn}}$ | `GU__J_trs_asc_lvn` | transit lvn undissolved colon ascendens | $\mathrm{GU}_{\mathrm{\_Asolid\_asc\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Asolid\_tra\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_dis\_tra\_lvn}}$ | `GU__J_dis_tra_lvn` | dissolution lvn colon transversum | $\mathrm{GU}_{\mathrm{\_Asolid\_tra\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_trs\_tra\_lvn}}$ | `GU__J_trs_tra_lvn` | transit lvn undissolved colon transversum | $\mathrm{GU}_{\mathrm{\_Asolid\_tra\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Asolid\_des\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_dis\_des\_lvn}}$ | `GU__J_dis_des_lvn` | dissolution lvn colon descendens | $\mathrm{GU}_{\mathrm{\_Asolid\_des\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_trs\_des\_lvn}}$ | `GU__J_trs_des_lvn` | transit lvn undissolved colon descendens | $\mathrm{GU}_{\mathrm{\_Asolid\_des\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Asolid\_sig\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_dis\_sig\_lvn}}$ | `GU__J_dis_sig_lvn` | dissolution lvn colon sigmoid | $\mathrm{GU}_{\mathrm{\_Asolid\_sig\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_trs\_sig\_lvn}}$ | `GU__J_trs_sig_lvn` | transit lvn undissolved colon sigmoid | $\mathrm{GU}_{\mathrm{\_Asolid\_sig\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Asolid\_rec\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_dis\_rec\_lvn}}$ | `GU__J_dis_rec_lvn` | dissolution lvn rectum | $\mathrm{GU}_{\mathrm{\_Asolid\_rec\_lvn}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_trs\_rec\_lvn}}$ | `GU__J_trs_rec_lvn` | transit lvn undissolved rectum | $\mathrm{GU}_{\mathrm{\_Asolid\_rec\_lvn}} \longrightarrow \mathrm{Afeces}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_sol\_lvn}}$ | `GU__J_sol_lvn` | oral application lvn (solution) | $\varnothing \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn}}$ |  |
| $v_{\mathrm{GU\_\_J\_in\_ar\_pl\_lvn\_m2}}$ | `GU__J_in_ar_pl_lvn_m2` | inflow lvn\_m2 from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_out\_pl\_lvn\_m2}}$ | `GU__J_out_pl_lvn_m2` | outflow lvn\_m2 into portal pool | $\mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}} \longrightarrow \mathrm{Cpo}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_st\_lvn\_m2}}$ | `GU__J_tr_st_lvn_m2` | transit lvn\_m2 stomach | $\mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_du\_lvn\_m2}}$ | `GU__J_tr_du_lvn_m2` | transit lvn\_m2 duodenum | $\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_du\_lvn\_m2}}$ | `GU__J_abs_du_lvn_m2` | absorption lvn\_m2 duodenum | $\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_jej1\_lvn\_m2}}$ | `GU__J_tr_jej1_lvn_m2` | transit lvn\_m2 upper jejunum | $\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_jej1\_lvn\_m2}}$ | `GU__J_abs_jej1_lvn_m2` | absorption lvn\_m2 upper jejunum | $\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_jej2\_lvn\_m2}}$ | `GU__J_tr_jej2_lvn_m2` | transit lvn\_m2 lower jejunum | $\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_jej2\_lvn\_m2}}$ | `GU__J_abs_jej2_lvn_m2` | absorption lvn\_m2 lower jejunum | $\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_ile1\_lvn\_m2}}$ | `GU__J_tr_ile1_lvn_m2` | transit lvn\_m2 upper ileum | $\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_ile1\_lvn\_m2}}$ | `GU__J_abs_ile1_lvn_m2` | absorption lvn\_m2 upper ileum | $\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_ile2\_lvn\_m2}}$ | `GU__J_tr_ile2_lvn_m2` | transit lvn\_m2 lower ileum | $\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_ile2\_lvn\_m2}}$ | `GU__J_abs_ile2_lvn_m2` | absorption lvn\_m2 lower ileum | $\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_cae\_lvn\_m2}}$ | `GU__J_tr_cae_lvn_m2` | transit lvn\_m2 caecum | $\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_cae\_lvn\_m2}}$ | `GU__J_abs_cae_lvn_m2` | absorption lvn\_m2 caecum | $\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_asc\_lvn\_m2}}$ | `GU__J_tr_asc_lvn_m2` | transit lvn\_m2 colon ascendens | $\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_asc\_lvn\_m2}}$ | `GU__J_abs_asc_lvn_m2` | absorption lvn\_m2 colon ascendens | $\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_tra\_lvn\_m2}}$ | `GU__J_tr_tra_lvn_m2` | transit lvn\_m2 colon transversum | $\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_tra\_lvn\_m2}}$ | `GU__J_abs_tra_lvn_m2` | absorption lvn\_m2 colon transversum | $\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_des\_lvn\_m2}}$ | `GU__J_tr_des_lvn_m2` | transit lvn\_m2 colon descendens | $\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_des\_lvn\_m2}}$ | `GU__J_abs_des_lvn_m2` | absorption lvn\_m2 colon descendens | $\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_sig\_lvn\_m2}}$ | `GU__J_tr_sig_lvn_m2` | transit lvn\_m2 colon sigmoid | $\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_sig\_lvn\_m2}}$ | `GU__J_abs_sig_lvn_m2` | absorption lvn\_m2 colon sigmoid | $\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_rec\_lvn\_m2}}$ | `GU__J_tr_rec_lvn_m2` | transit lvn\_m2 rectum | $\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_m2}} \longrightarrow \mathrm{Afeces}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_rec\_lvn\_m2}}$ | `GU__J_abs_rec_lvn_m2` | absorption lvn\_m2 rectum | $\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_bile\_lvn\_m2}}$ | `GU__J_bile_lvn_m2` | transit lvn\_m2 bile to intestinal lumen | $\mathrm{Cbile}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_m2}}$ |  |
| $v_{\mathrm{GU\_\_J\_in\_ar\_pl\_lvn\_mx}}$ | `GU__J_in_ar_pl_lvn_mx` | inflow lvn\_mx from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_out\_pl\_lvn\_mx}}$ | `GU__J_out_pl_lvn_mx` | outflow lvn\_mx into portal pool | $\mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}} \longrightarrow \mathrm{Cpo}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_st\_lvn\_mx}}$ | `GU__J_tr_st_lvn_mx` | transit lvn\_mx stomach | $\mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_du\_lvn\_mx}}$ | `GU__J_tr_du_lvn_mx` | transit lvn\_mx duodenum | $\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_du\_lvn\_mx}}$ | `GU__J_abs_du_lvn_mx` | absorption lvn\_mx duodenum | $\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_jej1\_lvn\_mx}}$ | `GU__J_tr_jej1_lvn_mx` | transit lvn\_mx upper jejunum | $\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_jej1\_lvn\_mx}}$ | `GU__J_abs_jej1_lvn_mx` | absorption lvn\_mx upper jejunum | $\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_jej2\_lvn\_mx}}$ | `GU__J_tr_jej2_lvn_mx` | transit lvn\_mx lower jejunum | $\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_jej2\_lvn\_mx}}$ | `GU__J_abs_jej2_lvn_mx` | absorption lvn\_mx lower jejunum | $\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_ile1\_lvn\_mx}}$ | `GU__J_tr_ile1_lvn_mx` | transit lvn\_mx upper ileum | $\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_ile1\_lvn\_mx}}$ | `GU__J_abs_ile1_lvn_mx` | absorption lvn\_mx upper ileum | $\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_ile2\_lvn\_mx}}$ | `GU__J_tr_ile2_lvn_mx` | transit lvn\_mx lower ileum | $\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_ile2\_lvn\_mx}}$ | `GU__J_abs_ile2_lvn_mx` | absorption lvn\_mx lower ileum | $\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_cae\_lvn\_mx}}$ | `GU__J_tr_cae_lvn_mx` | transit lvn\_mx caecum | $\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_cae\_lvn\_mx}}$ | `GU__J_abs_cae_lvn_mx` | absorption lvn\_mx caecum | $\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_asc\_lvn\_mx}}$ | `GU__J_tr_asc_lvn_mx` | transit lvn\_mx colon ascendens | $\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_asc\_lvn\_mx}}$ | `GU__J_abs_asc_lvn_mx` | absorption lvn\_mx colon ascendens | $\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_tra\_lvn\_mx}}$ | `GU__J_tr_tra_lvn_mx` | transit lvn\_mx colon transversum | $\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_tra\_lvn\_mx}}$ | `GU__J_abs_tra_lvn_mx` | absorption lvn\_mx colon transversum | $\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_des\_lvn\_mx}}$ | `GU__J_tr_des_lvn_mx` | transit lvn\_mx colon descendens | $\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_des\_lvn\_mx}}$ | `GU__J_abs_des_lvn_mx` | absorption lvn\_mx colon descendens | $\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_sig\_lvn\_mx}}$ | `GU__J_tr_sig_lvn_mx` | transit lvn\_mx colon sigmoid | $\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_sig\_lvn\_mx}}$ | `GU__J_abs_sig_lvn_mx` | absorption lvn\_mx colon sigmoid | $\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_tr\_rec\_lvn\_mx}}$ | `GU__J_tr_rec_lvn_mx` | transit lvn\_mx rectum | $\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_mx}} \longrightarrow \mathrm{Afeces}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_abs\_rec\_lvn\_mx}}$ | `GU__J_abs_rec_lvn_mx` | absorption lvn\_mx rectum | $\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{GU\_\_J\_bile\_lvn\_mx}}$ | `GU__J_bile_lvn_mx` | transit lvn\_mx bile to intestinal lumen | $\mathrm{Cbile}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_mx}}$ |  |
| $v_{\mathrm{SP\_\_J\_in\_ar\_pl\_lvn}}$ | `SP__J_in_ar_pl_lvn` | inflow lvn from arterial pool | $\mathrm{Car}_{\mathrm{lvn}} \longrightarrow \mathrm{SP}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{SP\_\_J\_out\_pl\_lvn}}$ | `SP__J_out_pl_lvn` | outflow lvn into portal pool | $\mathrm{SP}_{\mathrm{\_Cpl\_lvn}} \longrightarrow \mathrm{Cpo}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{SP\_\_J\_ti\_lvn}}$ | `SP__J_ti_lvn` | exchange lvn plasma and tissue | $\mathrm{SP}_{\mathrm{\_Cpl\_lvn}} \rightleftharpoons \mathrm{SP}_{\mathrm{\_Cti\_lvn}}$ |  |
| $v_{\mathrm{SP\_\_J\_in\_ar\_pl\_lvn\_m2}}$ | `SP__J_in_ar_pl_lvn_m2` | inflow lvn\_m2 from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{SP}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{SP\_\_J\_out\_pl\_lvn\_m2}}$ | `SP__J_out_pl_lvn_m2` | outflow lvn\_m2 into portal pool | $\mathrm{SP}_{\mathrm{\_Cpl\_lvn\_m2}} \longrightarrow \mathrm{Cpo}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{SP\_\_J\_in\_ar\_pl\_lvn\_mx}}$ | `SP__J_in_ar_pl_lvn_mx` | inflow lvn\_mx from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{SP}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{SP\_\_J\_out\_pl\_lvn\_mx}}$ | `SP__J_out_pl_lvn_mx` | outflow lvn\_mx into portal pool | $\mathrm{SP}_{\mathrm{\_Cpl\_lvn\_mx}} \longrightarrow \mathrm{Cpo}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{PA\_\_J\_in\_ar\_pl\_lvn}}$ | `PA__J_in_ar_pl_lvn` | inflow lvn from arterial pool | $\mathrm{Car}_{\mathrm{lvn}} \longrightarrow \mathrm{PA}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{PA\_\_J\_out\_pl\_lvn}}$ | `PA__J_out_pl_lvn` | outflow lvn into portal pool | $\mathrm{PA}_{\mathrm{\_Cpl\_lvn}} \longrightarrow \mathrm{Cpo}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{PA\_\_J\_ti\_lvn}}$ | `PA__J_ti_lvn` | exchange lvn plasma and tissue | $\mathrm{PA}_{\mathrm{\_Cpl\_lvn}} \rightleftharpoons \mathrm{PA}_{\mathrm{\_Cti\_lvn}}$ |  |
| $v_{\mathrm{PA\_\_J\_in\_ar\_pl\_lvn\_m2}}$ | `PA__J_in_ar_pl_lvn_m2` | inflow lvn\_m2 from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{PA}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{PA\_\_J\_out\_pl\_lvn\_m2}}$ | `PA__J_out_pl_lvn_m2` | outflow lvn\_m2 into portal pool | $\mathrm{PA}_{\mathrm{\_Cpl\_lvn\_m2}} \longrightarrow \mathrm{Cpo}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{PA\_\_J\_in\_ar\_pl\_lvn\_mx}}$ | `PA__J_in_ar_pl_lvn_mx` | inflow lvn\_mx from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{PA}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{PA\_\_J\_out\_pl\_lvn\_mx}}$ | `PA__J_out_pl_lvn_mx` | outflow lvn\_mx into portal pool | $\mathrm{PA}_{\mathrm{\_Cpl\_lvn\_mx}} \longrightarrow \mathrm{Cpo}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{MU\_\_J\_in\_ar\_pl\_lvn}}$ | `MU__J_in_ar_pl_lvn` | inflow lvn from arterial pool | $\mathrm{Car}_{\mathrm{lvn}} \longrightarrow \mathrm{MU}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{MU\_\_J\_out\_pl\_lvn}}$ | `MU__J_out_pl_lvn` | outflow lvn into venous pool | $\mathrm{MU}_{\mathrm{\_Cpl\_lvn}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{MU\_\_J\_ti\_lvn}}$ | `MU__J_ti_lvn` | exchange lvn plasma and tissue | $\mathrm{MU}_{\mathrm{\_Cpl\_lvn}} \rightleftharpoons \mathrm{MU}_{\mathrm{\_Cti\_lvn}}$ |  |
| $v_{\mathrm{MU\_\_J\_in\_ar\_pl\_lvn\_m2}}$ | `MU__J_in_ar_pl_lvn_m2` | inflow lvn\_m2 from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{MU}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{MU\_\_J\_out\_pl\_lvn\_m2}}$ | `MU__J_out_pl_lvn_m2` | outflow lvn\_m2 into venous pool | $\mathrm{MU}_{\mathrm{\_Cpl\_lvn\_m2}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{MU\_\_J\_in\_ar\_pl\_lvn\_mx}}$ | `MU__J_in_ar_pl_lvn_mx` | inflow lvn\_mx from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{MU}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{MU\_\_J\_out\_pl\_lvn\_mx}}$ | `MU__J_out_pl_lvn_mx` | outflow lvn\_mx into venous pool | $\mathrm{MU}_{\mathrm{\_Cpl\_lvn\_mx}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{MU\_\_J\_slow\_lvn}}$ | `MU__J_slow_lvn` | exchange lvn tissue and slow pool | $\mathrm{MU}_{\mathrm{\_Cti\_lvn}} \rightleftharpoons \mathrm{MU}_{\mathrm{\_Cslow\_lvn}}$ |  |
| $v_{\mathrm{SK\_\_J\_in\_ar\_pl\_lvn}}$ | `SK__J_in_ar_pl_lvn` | inflow lvn from arterial pool | $\mathrm{Car}_{\mathrm{lvn}} \longrightarrow \mathrm{SK}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{SK\_\_J\_out\_pl\_lvn}}$ | `SK__J_out_pl_lvn` | outflow lvn into venous pool | $\mathrm{SK}_{\mathrm{\_Cpl\_lvn}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{SK\_\_J\_ti\_lvn}}$ | `SK__J_ti_lvn` | exchange lvn plasma and tissue | $\mathrm{SK}_{\mathrm{\_Cpl\_lvn}} \rightleftharpoons \mathrm{SK}_{\mathrm{\_Cti\_lvn}}$ |  |
| $v_{\mathrm{SK\_\_J\_in\_ar\_pl\_lvn\_m2}}$ | `SK__J_in_ar_pl_lvn_m2` | inflow lvn\_m2 from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{SK}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{SK\_\_J\_out\_pl\_lvn\_m2}}$ | `SK__J_out_pl_lvn_m2` | outflow lvn\_m2 into venous pool | $\mathrm{SK}_{\mathrm{\_Cpl\_lvn\_m2}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{SK\_\_J\_in\_ar\_pl\_lvn\_mx}}$ | `SK__J_in_ar_pl_lvn_mx` | inflow lvn\_mx from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{SK}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{SK\_\_J\_out\_pl\_lvn\_mx}}$ | `SK__J_out_pl_lvn_mx` | outflow lvn\_mx into venous pool | $\mathrm{SK}_{\mathrm{\_Cpl\_lvn\_mx}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{SK\_\_J\_slow\_lvn}}$ | `SK__J_slow_lvn` | exchange lvn tissue and slow pool | $\mathrm{SK}_{\mathrm{\_Cti\_lvn}} \rightleftharpoons \mathrm{SK}_{\mathrm{\_Cslow\_lvn}}$ |  |
| $v_{\mathrm{AD\_\_J\_in\_ar\_pl\_lvn}}$ | `AD__J_in_ar_pl_lvn` | inflow lvn from arterial pool | $\mathrm{Car}_{\mathrm{lvn}} \longrightarrow \mathrm{AD}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{AD\_\_J\_out\_pl\_lvn}}$ | `AD__J_out_pl_lvn` | outflow lvn into venous pool | $\mathrm{AD}_{\mathrm{\_Cpl\_lvn}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{AD\_\_J\_ti\_lvn}}$ | `AD__J_ti_lvn` | exchange lvn plasma and tissue | $\mathrm{AD}_{\mathrm{\_Cpl\_lvn}} \rightleftharpoons \mathrm{AD}_{\mathrm{\_Cti\_lvn}}$ |  |
| $v_{\mathrm{AD\_\_J\_in\_ar\_pl\_lvn\_m2}}$ | `AD__J_in_ar_pl_lvn_m2` | inflow lvn\_m2 from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{AD}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{AD\_\_J\_out\_pl\_lvn\_m2}}$ | `AD__J_out_pl_lvn_m2` | outflow lvn\_m2 into venous pool | $\mathrm{AD}_{\mathrm{\_Cpl\_lvn\_m2}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{AD\_\_J\_in\_ar\_pl\_lvn\_mx}}$ | `AD__J_in_ar_pl_lvn_mx` | inflow lvn\_mx from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{AD}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{AD\_\_J\_out\_pl\_lvn\_mx}}$ | `AD__J_out_pl_lvn_mx` | outflow lvn\_mx into venous pool | $\mathrm{AD}_{\mathrm{\_Cpl\_lvn\_mx}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{AD\_\_J\_slow\_lvn}}$ | `AD__J_slow_lvn` | exchange lvn tissue and slow pool | $\mathrm{AD}_{\mathrm{\_Cti\_lvn}} \rightleftharpoons \mathrm{AD}_{\mathrm{\_Cslow\_lvn}}$ |  |
| $v_{\mathrm{BO\_\_J\_in\_ar\_pl\_lvn}}$ | `BO__J_in_ar_pl_lvn` | inflow lvn from arterial pool | $\mathrm{Car}_{\mathrm{lvn}} \longrightarrow \mathrm{BO}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{BO\_\_J\_out\_pl\_lvn}}$ | `BO__J_out_pl_lvn` | outflow lvn into venous pool | $\mathrm{BO}_{\mathrm{\_Cpl\_lvn}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{BO\_\_J\_ti\_lvn}}$ | `BO__J_ti_lvn` | exchange lvn plasma and tissue | $\mathrm{BO}_{\mathrm{\_Cpl\_lvn}} \rightleftharpoons \mathrm{BO}_{\mathrm{\_Cti\_lvn}}$ |  |
| $v_{\mathrm{BO\_\_J\_in\_ar\_pl\_lvn\_m2}}$ | `BO__J_in_ar_pl_lvn_m2` | inflow lvn\_m2 from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{BO}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{BO\_\_J\_out\_pl\_lvn\_m2}}$ | `BO__J_out_pl_lvn_m2` | outflow lvn\_m2 into venous pool | $\mathrm{BO}_{\mathrm{\_Cpl\_lvn\_m2}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{BO\_\_J\_in\_ar\_pl\_lvn\_mx}}$ | `BO__J_in_ar_pl_lvn_mx` | inflow lvn\_mx from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{BO}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{BO\_\_J\_out\_pl\_lvn\_mx}}$ | `BO__J_out_pl_lvn_mx` | outflow lvn\_mx into venous pool | $\mathrm{BO}_{\mathrm{\_Cpl\_lvn\_mx}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{BO\_\_J\_slow\_lvn}}$ | `BO__J_slow_lvn` | exchange lvn tissue and slow pool | $\mathrm{BO}_{\mathrm{\_Cti\_lvn}} \rightleftharpoons \mathrm{BO}_{\mathrm{\_Cslow\_lvn}}$ |  |
| $v_{\mathrm{GO\_\_J\_in\_ar\_pl\_lvn}}$ | `GO__J_in_ar_pl_lvn` | inflow lvn from arterial pool | $\mathrm{Car}_{\mathrm{lvn}} \longrightarrow \mathrm{GO}_{\mathrm{\_Cpl\_lvn}}$ |  |
| $v_{\mathrm{GO\_\_J\_out\_pl\_lvn}}$ | `GO__J_out_pl_lvn` | outflow lvn into venous pool | $\mathrm{GO}_{\mathrm{\_Cpl\_lvn}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn}}$ |  |
| $v_{\mathrm{GO\_\_J\_ti\_lvn}}$ | `GO__J_ti_lvn` | exchange lvn plasma and tissue | $\mathrm{GO}_{\mathrm{\_Cpl\_lvn}} \rightleftharpoons \mathrm{GO}_{\mathrm{\_Cti\_lvn}}$ |  |
| $v_{\mathrm{GO\_\_J\_in\_ar\_pl\_lvn\_m2}}$ | `GO__J_in_ar_pl_lvn_m2` | inflow lvn\_m2 from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_m2}} \longrightarrow \mathrm{GO}_{\mathrm{\_Cpl\_lvn\_m2}}$ |  |
| $v_{\mathrm{GO\_\_J\_out\_pl\_lvn\_m2}}$ | `GO__J_out_pl_lvn_m2` | outflow lvn\_m2 into venous pool | $\mathrm{GO}_{\mathrm{\_Cpl\_lvn\_m2}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_m2}}$ |  |
| $v_{\mathrm{GO\_\_J\_in\_ar\_pl\_lvn\_mx}}$ | `GO__J_in_ar_pl_lvn_mx` | inflow lvn\_mx from arterial pool | $\mathrm{Car}_{\mathrm{lvn\_mx}} \longrightarrow \mathrm{GO}_{\mathrm{\_Cpl\_lvn\_mx}}$ |  |
| $v_{\mathrm{GO\_\_J\_out\_pl\_lvn\_mx}}$ | `GO__J_out_pl_lvn_mx` | outflow lvn\_mx into venous pool | $\mathrm{GO}_{\mathrm{\_Cpl\_lvn\_mx}} \longrightarrow \mathrm{Cve}_{\mathrm{lvn\_mx}}$ |  |
| $v_{\mathrm{GO\_\_J\_slow\_lvn}}$ | `GO__J_slow_lvn` | exchange lvn tissue and slow pool | $\mathrm{GO}_{\mathrm{\_Cti\_lvn}} \rightleftharpoons \mathrm{GO}_{\mathrm{\_Cslow\_lvn}}$ |  |

The rates of the reactions are:

$$
\begin{aligned}
v_{\mathrm{J\_iv\_lvn}} &= \frac{\mathrm{Kiv}_{\mathrm{lvn}} \cdot \mathrm{IVDOSE}_{\mathrm{lvn}}}{\mathrm{Mr}_{\mathrm{lvn}}} \\[1ex]
v_{\mathrm{LU\_\_J\_in\_ve\_pl\_lvn}} &= \mathrm{Qlu} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cve}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{LU\_\_J\_out\_pl\_lvn}} &= \mathrm{Qlu} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cout}_{\mathrm{lu\_lvn}} \\[1ex]
v_{\mathrm{LU\_\_J\_ti\_lvn}} &= \mathrm{LU}_{\mathrm{\_PS\_lvn}} \cdot \mathrm{fu}_{\mathrm{lvn}} \cdot \mathopen{}\left(\mathrm{LU}_{\mathrm{\_Cpl\_lvn}} - \frac{\mathrm{LU}_{\mathrm{\_Cti\_lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}}\right) \\[1ex]
v_{\mathrm{LU\_\_J\_in\_ve\_pl\_lvn\_m2}} &= \mathrm{Qlu} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cve}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{LU\_\_J\_out\_pl\_lvn\_m2}} &= \mathrm{Qlu} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{lu\_lvn\_m2}} \\[1ex]
v_{\mathrm{LU\_\_J\_in\_ve\_pl\_lvn\_mx}} &= \mathrm{Qlu} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cve}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{LU\_\_J\_out\_pl\_lvn\_mx}} &= \mathrm{Qlu} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{lu\_lvn\_mx}} \\[1ex]
v_{\mathrm{HE\_\_J\_in\_ar\_pl\_lvn}} &= \mathrm{Qhe} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{HE\_\_J\_out\_pl\_lvn}} &= \mathrm{Qhe} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cout}_{\mathrm{he\_lvn}} \\[1ex]
v_{\mathrm{HE\_\_J\_ti\_lvn}} &= \mathrm{HE}_{\mathrm{\_PS\_lvn}} \cdot \mathrm{fu}_{\mathrm{lvn}} \cdot \mathopen{}\left(\mathrm{HE}_{\mathrm{\_Cpl\_lvn}} - \frac{\mathrm{HE}_{\mathrm{\_Cti\_lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}}\right) \\[1ex]
v_{\mathrm{HE\_\_J\_in\_ar\_pl\_lvn\_m2}} &= \mathrm{Qhe} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{HE\_\_J\_out\_pl\_lvn\_m2}} &= \mathrm{Qhe} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{he\_lvn\_m2}} \\[1ex]
v_{\mathrm{HE\_\_J\_in\_ar\_pl\_lvn\_mx}} &= \mathrm{Qhe} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{HE\_\_J\_out\_pl\_lvn\_mx}} &= \mathrm{Qhe} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{he\_lvn\_mx}} \\[1ex]
v_{\mathrm{HE\_\_J\_slow\_lvn}} &= \mathrm{kslow}_{\mathrm{lvn}} \cdot \mathrm{HE}_{\mathrm{\_Vti}} \cdot \mathopen{}\left(\mathrm{Kpslow}_{\mathrm{lvn}} \cdot \mathrm{HE}_{\mathrm{\_Cti\_lvn}} - \mathrm{HE}_{\mathrm{\_Cslow\_lvn}}\right) \\[1ex]
v_{\mathrm{BR\_\_J\_in\_ar\_pl\_lvn}} &= \mathrm{Qbr} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{BR\_\_J\_out\_pl\_lvn}} &= \mathrm{Qbr} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cout}_{\mathrm{br\_lvn}} \\[1ex]
v_{\mathrm{BR\_\_J\_ti\_lvn}} &= \mathrm{BR}_{\mathrm{\_PS\_lvn}} \cdot \mathrm{fu}_{\mathrm{lvn}} \cdot \mathopen{}\left(\mathrm{BR}_{\mathrm{\_Cpl\_lvn}} - \frac{\mathrm{BR}_{\mathrm{\_Cti\_lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}}\right) \\[1ex]
v_{\mathrm{BR\_\_J\_in\_ar\_pl\_lvn\_m2}} &= \mathrm{Qbr} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{BR\_\_J\_out\_pl\_lvn\_m2}} &= \mathrm{Qbr} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{br\_lvn\_m2}} \\[1ex]
v_{\mathrm{BR\_\_J\_in\_ar\_pl\_lvn\_mx}} &= \mathrm{Qbr} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{BR\_\_J\_out\_pl\_lvn\_mx}} &= \mathrm{Qbr} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{br\_lvn\_mx}} \\[1ex]
v_{\mathrm{BR\_\_J\_slow\_lvn}} &= \mathrm{kslow}_{\mathrm{lvn}} \cdot \mathrm{BR}_{\mathrm{\_Vti}} \cdot \mathopen{}\left(\mathrm{Kpslow}_{\mathrm{lvn}} \cdot \mathrm{BR}_{\mathrm{\_Cti\_lvn}} - \mathrm{BR}_{\mathrm{\_Cslow\_lvn}}\right) \\[1ex]
v_{\mathrm{LI\_\_J\_in\_ar\_pl\_lvn}} &= \mathopen{}\left(1 - f_{\mathrm{shunt}}\right) \cdot \mathrm{Qha} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{LI\_\_J\_shunt\_ar\_pl\_lvn}} &= f_{\mathrm{shunt}} \cdot \mathrm{Qha} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{LI\_\_J\_in\_po\_pl\_lvn}} &= \mathopen{}\left(1 - f_{\mathrm{shunt}}\right) \cdot \mathrm{Qpo} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cpo}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{LI\_\_J\_shunt\_po\_pl\_lvn}} &= f_{\mathrm{shunt}} \cdot \mathrm{Qpo} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cpo}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{LI\_\_J\_out\_pl\_lvn}} &= \mathopen{}\left(1 - f_{\mathrm{shunt}}\right) \cdot \mathrm{Qh} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cout}_{\mathrm{li\_lvn}} \\[1ex]
v_{\mathrm{LI\_\_J\_ti\_lvn}} &= \mathrm{LI}_{\mathrm{\_PS\_lvn}} \cdot \mathrm{fu}_{\mathrm{lvn}} \cdot \mathopen{}\left(\mathrm{LI}_{\mathrm{\_Cpl\_lvn}} - \frac{\mathrm{LI}_{\mathrm{\_Cti\_lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}}\right) \\[1ex]
v_{\mathrm{LI\_\_J\_in\_ar\_pl\_lvn\_m2}} &= \mathopen{}\left(1 - f_{\mathrm{shunt}}\right) \cdot \mathrm{Qha} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{LI\_\_J\_shunt\_ar\_pl\_lvn\_m2}} &= f_{\mathrm{shunt}} \cdot \mathrm{Qha} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{LI\_\_J\_in\_po\_pl\_lvn\_m2}} &= \mathopen{}\left(1 - f_{\mathrm{shunt}}\right) \cdot \mathrm{Qpo} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cpo}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{LI\_\_J\_shunt\_po\_pl\_lvn\_m2}} &= f_{\mathrm{shunt}} \cdot \mathrm{Qpo} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cpo}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{LI\_\_J\_out\_pl\_lvn\_m2}} &= \mathopen{}\left(1 - f_{\mathrm{shunt}}\right) \cdot \mathrm{Qh} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{li\_lvn\_m2}} \\[1ex]
v_{\mathrm{LI\_\_J\_is\_lvn\_m2}} &= \mathrm{LI}_{\mathrm{\_PS\_vas}} \cdot \mathrm{fu}_{\mathrm{lvn\_m2}} \cdot \mathopen{}\left(\mathrm{LI}_{\mathrm{\_Cpl\_lvn\_m2}} - \frac{\mathrm{LI}_{\mathrm{\_Cis\_lvn\_m2}}}{\mathrm{LI}_{\mathrm{\_K\_int\_pls\_lvn\_m2}}}\right) \\[1ex]
v_{\mathrm{LI\_\_J\_ic\_lvn\_m2}} &= \mathrm{LI}_{\mathrm{\_PS\_lvn\_m2}} \cdot \mathopen{}\left(\frac{\mathrm{fu}_{\mathrm{lvn\_m2}}}{\mathrm{LI}_{\mathrm{\_K\_int\_pls\_lvn\_m2}}} \cdot \mathrm{LI}_{\mathrm{\_Cis\_lvn\_m2}} - \frac{\mathrm{fu}_{\mathrm{lvn\_m2}}}{\mathrm{LI}_{\mathrm{\_K\_cell\_pls\_lvn\_m2}}} \cdot \mathrm{LI}_{\mathrm{\_Cic\_lvn\_m2}}\right) \\[1ex]
v_{\mathrm{LI\_\_J\_in\_ar\_pl\_lvn\_mx}} &= \mathopen{}\left(1 - f_{\mathrm{shunt}}\right) \cdot \mathrm{Qha} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{LI\_\_J\_shunt\_ar\_pl\_lvn\_mx}} &= f_{\mathrm{shunt}} \cdot \mathrm{Qha} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{LI\_\_J\_in\_po\_pl\_lvn\_mx}} &= \mathopen{}\left(1 - f_{\mathrm{shunt}}\right) \cdot \mathrm{Qpo} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cpo}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{LI\_\_J\_shunt\_po\_pl\_lvn\_mx}} &= f_{\mathrm{shunt}} \cdot \mathrm{Qpo} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cpo}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{LI\_\_J\_out\_pl\_lvn\_mx}} &= \mathopen{}\left(1 - f_{\mathrm{shunt}}\right) \cdot \mathrm{Qh} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{li\_lvn\_mx}} \\[1ex]
v_{\mathrm{LI\_\_J\_is\_lvn\_mx}} &= \mathrm{LI}_{\mathrm{\_PS\_vas}} \cdot \mathrm{fu}_{\mathrm{lvn\_mx}} \cdot \mathopen{}\left(\mathrm{LI}_{\mathrm{\_Cpl\_lvn\_mx}} - \frac{\mathrm{LI}_{\mathrm{\_Cis\_lvn\_mx}}}{\mathrm{LI}_{\mathrm{\_K\_int\_pls\_lvn\_mx}}}\right) \\[1ex]
v_{\mathrm{LI\_\_J\_ic\_lvn\_mx}} &= \mathrm{LI}_{\mathrm{\_PS\_lvn\_mx}} \cdot \mathopen{}\left(\frac{\mathrm{fu}_{\mathrm{lvn\_mx}}}{\mathrm{LI}_{\mathrm{\_K\_int\_pls\_lvn\_mx}}} \cdot \mathrm{LI}_{\mathrm{\_Cis\_lvn\_mx}} - \frac{\mathrm{fu}_{\mathrm{lvn\_mx}}}{\mathrm{LI}_{\mathrm{\_K\_cell\_pls\_lvn\_mx}}} \cdot \mathrm{LI}_{\mathrm{\_Cic\_lvn\_mx}}\right) \\[1ex]
v_{\mathrm{LI\_\_LVN2M2}} &= \frac{\mathrm{LI}_{\mathrm{\_f\_cyp3a4}} \cdot \mathrm{fimp}_{\mathrm{li\_cyp3a4}} \cdot f_{\mathrm{functional}} \cdot \mathrm{LI}_{\mathrm{\_LVN2M2\_k}} \cdot \mathrm{Vli} \cdot \mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{LI}_{\mathrm{\_Cti\_lvn}} \\[1ex]
v_{\mathrm{LI\_\_LVN2MX}} &= \frac{f_{\mathrm{functional}} \cdot \mathrm{LI}_{\mathrm{\_LVN2MX\_k}} \cdot \mathrm{Vli} \cdot \mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{LI}_{\mathrm{\_Cti\_lvn}} \\[1ex]
v_{\mathrm{LI\_\_LVN2M3}} &= \frac{\mathrm{LI}_{\mathrm{\_f\_cyp3a4}} \cdot \mathrm{fimp}_{\mathrm{li\_cyp3a4}} \cdot f_{\mathrm{functional}} \cdot \mathrm{LI}_{\mathrm{\_LVN2M3\_k}} \cdot \mathrm{Vli} \cdot \mathrm{fu}_{\mathrm{lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}} \cdot \mathrm{LI}_{\mathrm{\_Cti\_lvn}} \\[1ex]
v_{\mathrm{LI\_\_M2EXBI}} &= \frac{f_{\mathrm{functional}} \cdot \mathrm{LI}_{\mathrm{\_M2EXBI\_k}} \cdot \mathrm{Vli} \cdot \mathrm{fu}_{\mathrm{lvn\_m2}}}{\mathrm{LI}_{\mathrm{\_K\_cell\_pls\_lvn\_m2}}} \cdot \mathrm{LI}_{\mathrm{\_Cic\_lvn\_m2}} \\[1ex]
v_{\mathrm{LI\_\_MXEXBI}} &= \frac{f_{\mathrm{functional}} \cdot \mathrm{LI}_{\mathrm{\_MXEXBI\_k}} \cdot \mathrm{Vli} \cdot \mathrm{fu}_{\mathrm{lvn\_mx}}}{\mathrm{LI}_{\mathrm{\_K\_cell\_pls\_lvn\_mx}}} \cdot \mathrm{LI}_{\mathrm{\_Cic\_lvn\_mx}} \\[1ex]
v_{\mathrm{KI\_\_J\_in\_ar\_pl\_lvn}} &= \mathrm{Qki} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{KI\_\_J\_out\_pl\_lvn}} &= \mathrm{Qki} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cout}_{\mathrm{ki\_lvn}} - \mathrm{fu}_{\mathrm{lvn}} \cdot \mathrm{GFR} \cdot \mathrm{Cout}_{\mathrm{ki\_lvn}} \cdot \mathopen{}\left(1 - f_{\mathrm{reabsorbed\_lvn}}\right) \\[1ex]
v_{\mathrm{KI\_\_J\_gfr\_lvn}} &= \mathrm{fu}_{\mathrm{lvn}} \cdot \mathrm{GFR} \cdot \mathrm{Car}_{\mathrm{lvn}} \cdot \mathopen{}\left(1 - f_{\mathrm{reabsorbed\_lvn}}\right) \\[1ex]
v_{\mathrm{KI\_\_J\_ti\_lvn}} &= \mathrm{KI}_{\mathrm{\_PS\_lvn}} \cdot \mathrm{fu}_{\mathrm{lvn}} \cdot \mathopen{}\left(\mathrm{KI}_{\mathrm{\_Cpl\_lvn}} - \frac{\mathrm{KI}_{\mathrm{\_Cti\_lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}}\right) \\[1ex]
v_{\mathrm{KI\_\_J\_in\_ar\_pl\_lvn\_m2}} &= \mathrm{Qki} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{KI\_\_J\_out\_pl\_lvn\_m2}} &= \mathrm{Qki} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{ki\_lvn\_m2}} - \mathrm{fu}_{\mathrm{lvn\_m2}} \cdot \mathrm{GFR} \cdot \mathrm{Cout}_{\mathrm{ki\_lvn\_m2}} \cdot \mathopen{}\left(1 - f_{\mathrm{reabsorbed\_lvn\_m2}}\right) \\[1ex]
v_{\mathrm{KI\_\_J\_gfr\_lvn\_m2}} &= \mathrm{fu}_{\mathrm{lvn\_m2}} \cdot \mathrm{GFR} \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \cdot \mathopen{}\left(1 - f_{\mathrm{reabsorbed\_lvn\_m2}}\right) \\[1ex]
v_{\mathrm{KI\_\_J\_in\_ar\_pl\_lvn\_mx}} &= \mathrm{Qki} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{KI\_\_J\_out\_pl\_lvn\_mx}} &= \mathrm{Qki} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{ki\_lvn\_mx}} - \mathrm{fu}_{\mathrm{lvn\_mx}} \cdot \mathrm{GFR} \cdot \mathrm{Cout}_{\mathrm{ki\_lvn\_mx}} \cdot \mathopen{}\left(1 - f_{\mathrm{reabsorbed\_lvn\_mx}}\right) \\[1ex]
v_{\mathrm{KI\_\_J\_gfr\_lvn\_mx}} &= \mathrm{fu}_{\mathrm{lvn\_mx}} \cdot \mathrm{GFR} \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \cdot \mathopen{}\left(1 - f_{\mathrm{reabsorbed\_lvn\_mx}}\right) \\[1ex]
v_{\mathrm{ST\_\_J\_in\_ar\_pl\_lvn}} &= \mathrm{Qst} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{ST\_\_J\_out\_pl\_lvn}} &= \mathrm{Qst} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cout}_{\mathrm{st\_lvn}} \\[1ex]
v_{\mathrm{ST\_\_J\_ti\_lvn}} &= \mathrm{ST}_{\mathrm{\_PS\_lvn}} \cdot \mathrm{fu}_{\mathrm{lvn}} \cdot \mathopen{}\left(\mathrm{ST}_{\mathrm{\_Cpl\_lvn}} - \frac{\mathrm{ST}_{\mathrm{\_Cti\_lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}}\right) \\[1ex]
v_{\mathrm{ST\_\_J\_in\_ar\_pl\_lvn\_m2}} &= \mathrm{Qst} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{ST\_\_J\_out\_pl\_lvn\_m2}} &= \mathrm{Qst} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{st\_lvn\_m2}} \\[1ex]
v_{\mathrm{ST\_\_J\_in\_ar\_pl\_lvn\_mx}} &= \mathrm{Qst} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{ST\_\_J\_out\_pl\_lvn\_mx}} &= \mathrm{Qst} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{st\_lvn\_mx}} \\[1ex]
v_{\mathrm{GU\_\_J\_in\_ar\_pl\_lvn}} &= \mathrm{GU}_{\mathrm{\_Qgu}} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_out\_pl\_lvn}} &= \mathrm{GU}_{\mathrm{\_Qgu}} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cout}_{\mathrm{si\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_ti\_lvn}} &= \mathrm{GU}_{\mathrm{\_PS\_lvn}} \cdot \mathrm{fu}_{\mathrm{lvn}} \cdot \mathopen{}\left(\mathrm{GU}_{\mathrm{\_Cpl\_lvn}} - \frac{\mathrm{GU}_{\mathrm{\_Cti\_lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}}\right) \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_st\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_st}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn}}}{\mathopen{}\left(\mathrm{GU}_{\mathrm{\_T\_st}} + \mathrm{FED} \cdot \mathopen{}\left(\mathrm{GU}_{\mathrm{\_T\_st\_fed}} \cdot \mathrm{fsex}_{\mathrm{t\_stomach\_fed}} - \mathrm{GU}_{\mathrm{\_T\_st}}\right)\right) \cdot \mathrm{fimp}_{\mathrm{t\_stomach}}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_du\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_du}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_du}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_du\_lvn}} &= \frac{\mathrm{fabs}_{\mathrm{lvn}} \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_du}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_du}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_feces\_du\_lvn}} &= \frac{\mathopen{}\left(1 - \mathrm{fabs}_{\mathrm{lvn}}\right) \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_du}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_du}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_jej1\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_jej1}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_jej1}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_jej1\_lvn}} &= \frac{\mathrm{fabs}_{\mathrm{lvn}} \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_jej1}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_jej1}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_feces\_jej1\_lvn}} &= \frac{\mathopen{}\left(1 - \mathrm{fabs}_{\mathrm{lvn}}\right) \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_jej1}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_jej1}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_jej2\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_jej2}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_jej2}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_jej2\_lvn}} &= \frac{\mathrm{fabs}_{\mathrm{lvn}} \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_jej2}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_jej2}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_feces\_jej2\_lvn}} &= \frac{\mathopen{}\left(1 - \mathrm{fabs}_{\mathrm{lvn}}\right) \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_jej2}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_jej2}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_ile1\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_ile1}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_ile1}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_ile1\_lvn}} &= \frac{\mathrm{fabs}_{\mathrm{lvn}} \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_ile1}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_ile1}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_feces\_ile1\_lvn}} &= \frac{\mathopen{}\left(1 - \mathrm{fabs}_{\mathrm{lvn}}\right) \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_ile1}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_ile1}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_ile2\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_ile2}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_ile2}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_ile2\_lvn}} &= \frac{\mathrm{fabs}_{\mathrm{lvn}} \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_ile2}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_ile2}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_feces\_ile2\_lvn}} &= \frac{\mathopen{}\left(1 - \mathrm{fabs}_{\mathrm{lvn}}\right) \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_ile2}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_ile2}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_cae\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_cae}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_cae}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_cae\_lvn}} &= \frac{\mathrm{fabs}_{\mathrm{lvn}} \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_cae}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_cae}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_feces\_cae\_lvn}} &= \frac{\mathopen{}\left(1 - \mathrm{fabs}_{\mathrm{lvn}}\right) \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_cae}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_cae}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_asc\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_asc}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_asc}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_asc\_lvn}} &= \frac{\mathrm{fabs}_{\mathrm{lvn}} \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_asc}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_asc}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_feces\_asc\_lvn}} &= \frac{\mathopen{}\left(1 - \mathrm{fabs}_{\mathrm{lvn}}\right) \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_asc}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_asc}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_tra\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_tra}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_tra}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_tra\_lvn}} &= \frac{\mathrm{fabs}_{\mathrm{lvn}} \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_tra}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_tra}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_feces\_tra\_lvn}} &= \frac{\mathopen{}\left(1 - \mathrm{fabs}_{\mathrm{lvn}}\right) \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_tra}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_tra}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_des\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_des}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_des}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_des\_lvn}} &= \frac{\mathrm{fabs}_{\mathrm{lvn}} \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_des}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_des}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_feces\_des\_lvn}} &= \frac{\mathopen{}\left(1 - \mathrm{fabs}_{\mathrm{lvn}}\right) \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_des}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_des}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_sig\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_sig}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_sig}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_sig\_lvn}} &= \frac{\mathrm{fabs}_{\mathrm{lvn}} \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_sig}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_sig}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_feces\_sig\_lvn}} &= \frac{\mathopen{}\left(1 - \mathrm{fabs}_{\mathrm{lvn}}\right) \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_sig}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_sig}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_rec\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_rec}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_rec}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_rec\_lvn}} &= \frac{\mathrm{fabs}_{\mathrm{lvn}} \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_rec}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_rec}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_feces\_rec\_lvn}} &= \frac{\mathopen{}\left(1 - \mathrm{fabs}_{\mathrm{lvn}}\right) \cdot \mathrm{ka}_{\mathrm{lvn}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_rec}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_rec}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_bile\_lvn}} &= k_{\mathrm{bile}} \cdot \mathrm{Vbile} \cdot \mathrm{Cbile}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_po\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_kdis\_lvn}} \cdot \mathrm{PODOSE}_{\mathrm{lvn}}}{\mathrm{Mr}_{\mathrm{lvn}}} \\[1ex]
v_{\mathrm{GU\_\_J\_trs\_st\_lvn}} &= \frac{\frac{\mathrm{PODOSE}_{\mathrm{lvn}}}{\mathrm{Mr}_{\mathrm{lvn}}}}{\mathopen{}\left(\mathrm{GU}_{\mathrm{\_T\_st}} + \mathrm{FED} \cdot \mathopen{}\left(\mathrm{GU}_{\mathrm{\_T\_st\_fed}} \cdot \mathrm{fsex}_{\mathrm{t\_stomach\_fed}} - \mathrm{GU}_{\mathrm{\_T\_st}}\right)\right) \cdot \mathrm{fimp}_{\mathrm{t\_stomach}}} \\[1ex]
v_{\mathrm{GU\_\_J\_dis\_du\_lvn}} &= \mathrm{GU}_{\mathrm{\_kdis\_lvn}} \cdot \mathrm{GU}_{\mathrm{\_Asolid\_du\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_trs\_du\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Asolid\_du\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_du}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_dis\_jej1\_lvn}} &= \mathrm{GU}_{\mathrm{\_kdis\_lvn}} \cdot \mathrm{GU}_{\mathrm{\_Asolid\_jej1\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_trs\_jej1\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Asolid\_jej1\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_jej1}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_dis\_jej2\_lvn}} &= \mathrm{GU}_{\mathrm{\_kdis\_lvn}} \cdot \mathrm{GU}_{\mathrm{\_Asolid\_jej2\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_trs\_jej2\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Asolid\_jej2\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_jej2}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_dis\_ile1\_lvn}} &= \mathrm{GU}_{\mathrm{\_kdis\_lvn}} \cdot \mathrm{GU}_{\mathrm{\_Asolid\_ile1\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_trs\_ile1\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Asolid\_ile1\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_ile1}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_dis\_ile2\_lvn}} &= \mathrm{GU}_{\mathrm{\_kdis\_lvn}} \cdot \mathrm{GU}_{\mathrm{\_Asolid\_ile2\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_trs\_ile2\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Asolid\_ile2\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_ile2}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_dis\_cae\_lvn}} &= \mathrm{GU}_{\mathrm{\_kdis\_lvn}} \cdot \mathrm{GU}_{\mathrm{\_Asolid\_cae\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_trs\_cae\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Asolid\_cae\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_cae}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_dis\_asc\_lvn}} &= \mathrm{GU}_{\mathrm{\_kdis\_lvn}} \cdot \mathrm{GU}_{\mathrm{\_Asolid\_asc\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_trs\_asc\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Asolid\_asc\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_asc}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_dis\_tra\_lvn}} &= \mathrm{GU}_{\mathrm{\_kdis\_lvn}} \cdot \mathrm{GU}_{\mathrm{\_Asolid\_tra\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_trs\_tra\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Asolid\_tra\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_tra}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_dis\_des\_lvn}} &= \mathrm{GU}_{\mathrm{\_kdis\_lvn}} \cdot \mathrm{GU}_{\mathrm{\_Asolid\_des\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_trs\_des\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Asolid\_des\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_des}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_dis\_sig\_lvn}} &= \mathrm{GU}_{\mathrm{\_kdis\_lvn}} \cdot \mathrm{GU}_{\mathrm{\_Asolid\_sig\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_trs\_sig\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Asolid\_sig\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_sig}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_dis\_rec\_lvn}} &= \mathrm{GU}_{\mathrm{\_kdis\_lvn}} \cdot \mathrm{GU}_{\mathrm{\_Asolid\_rec\_lvn}} \\[1ex]
v_{\mathrm{GU\_\_J\_trs\_rec\_lvn}} &= \frac{\mathrm{GU}_{\mathrm{\_Asolid\_rec\_lvn}}}{\mathrm{GU}_{\mathrm{\_T\_rec}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_sol\_lvn}} &= \frac{\frac{\mathrm{Ka}_{\mathrm{sol\_lvn}}}{60} \cdot \mathrm{SOLDOSE}_{\mathrm{lvn}}}{\mathrm{Mr}_{\mathrm{lvn}}} \\[1ex]
v_{\mathrm{GU\_\_J\_in\_ar\_pl\_lvn\_m2}} &= \mathrm{GU}_{\mathrm{\_Qgu}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{GU\_\_J\_out\_pl\_lvn\_m2}} &= \mathrm{GU}_{\mathrm{\_Qgu}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{si\_lvn\_m2}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_st\_lvn\_m2}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_st}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn\_m2}}}{\mathopen{}\left(\mathrm{GU}_{\mathrm{\_T\_st}} + \mathrm{FED} \cdot \mathopen{}\left(\mathrm{GU}_{\mathrm{\_T\_st\_fed}} \cdot \mathrm{fsex}_{\mathrm{t\_stomach\_fed}} - \mathrm{GU}_{\mathrm{\_T\_st}}\right)\right) \cdot \mathrm{fimp}_{\mathrm{t\_stomach}}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_du\_lvn\_m2}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_du}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_T\_du}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_du\_lvn\_m2}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_m2}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_du}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_du}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_m2}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_jej1\_lvn\_m2}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_jej1}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_T\_jej1}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_jej1\_lvn\_m2}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_m2}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_jej1}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_jej1}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_m2}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_jej2\_lvn\_m2}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_jej2}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_T\_jej2}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_jej2\_lvn\_m2}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_m2}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_jej2}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_jej2}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_m2}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_ile1\_lvn\_m2}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_ile1}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_T\_ile1}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_ile1\_lvn\_m2}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_m2}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_ile1}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_ile1}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_m2}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_ile2\_lvn\_m2}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_ile2}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_T\_ile2}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_ile2\_lvn\_m2}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_m2}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_ile2}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_ile2}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_m2}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_cae\_lvn\_m2}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_cae}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_T\_cae}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_cae\_lvn\_m2}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_m2}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_cae}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_cae}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_m2}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_asc\_lvn\_m2}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_asc}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_T\_asc}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_asc\_lvn\_m2}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_m2}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_asc}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_asc}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_m2}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_tra\_lvn\_m2}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_tra}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_T\_tra}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_tra\_lvn\_m2}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_m2}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_tra}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_tra}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_m2}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_des\_lvn\_m2}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_des}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_T\_des}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_des\_lvn\_m2}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_m2}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_des}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_des}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_m2}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_sig\_lvn\_m2}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_sig}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_T\_sig}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_sig\_lvn\_m2}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_m2}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_sig}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_sig}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_m2}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_rec\_lvn\_m2}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_rec}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_T\_rec}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_rec\_lvn\_m2}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_m2}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_rec}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_rec}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_m2}} \\[1ex]
v_{\mathrm{GU\_\_J\_bile\_lvn\_m2}} &= k_{\mathrm{bile}} \cdot \mathrm{Vbile} \cdot \mathrm{Cbile}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{GU\_\_J\_in\_ar\_pl\_lvn\_mx}} &= \mathrm{GU}_{\mathrm{\_Qgu}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{GU\_\_J\_out\_pl\_lvn\_mx}} &= \mathrm{GU}_{\mathrm{\_Qgu}} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{si\_lvn\_mx}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_st\_lvn\_mx}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_st}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn\_mx}}}{\mathopen{}\left(\mathrm{GU}_{\mathrm{\_T\_st}} + \mathrm{FED} \cdot \mathopen{}\left(\mathrm{GU}_{\mathrm{\_T\_st\_fed}} \cdot \mathrm{fsex}_{\mathrm{t\_stomach\_fed}} - \mathrm{GU}_{\mathrm{\_T\_st}}\right)\right) \cdot \mathrm{fimp}_{\mathrm{t\_stomach}}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_du\_lvn\_mx}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_du}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_T\_du}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_du\_lvn\_mx}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_mx}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_du}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_du}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_mx}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_jej1\_lvn\_mx}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_jej1}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_T\_jej1}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_jej1\_lvn\_mx}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_mx}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_jej1}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_jej1}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_mx}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_jej2\_lvn\_mx}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_jej2}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_T\_jej2}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_jej2\_lvn\_mx}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_mx}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_jej2}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_jej2}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_mx}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_ile1\_lvn\_mx}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_ile1}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_T\_ile1}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_ile1\_lvn\_mx}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_mx}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_ile1}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_ile1}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_mx}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_ile2\_lvn\_mx}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_ile2}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_T\_ile2}} \cdot \mathrm{fimp}_{\mathrm{t\_si}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_ile2\_lvn\_mx}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_mx}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_ile2}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_ile2}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_mx}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_cae\_lvn\_mx}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_cae}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_T\_cae}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_cae\_lvn\_mx}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_mx}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_cae}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_cae}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_mx}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_asc\_lvn\_mx}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_asc}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_T\_asc}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_asc\_lvn\_mx}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_mx}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_asc}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_asc}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_mx}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_tra\_lvn\_mx}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_tra}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_T\_tra}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_tra\_lvn\_mx}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_mx}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_tra}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_tra}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_mx}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_des\_lvn\_mx}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_des}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_T\_des}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_des\_lvn\_mx}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_mx}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_des}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_des}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_mx}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_sig\_lvn\_mx}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_sig}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_T\_sig}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_sig\_lvn\_mx}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_mx}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_sig}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_sig}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_mx}} \\[1ex]
v_{\mathrm{GU\_\_J\_tr\_rec\_lvn\_mx}} &= \frac{\mathrm{GU}_{\mathrm{\_Vlumen\_rec}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_T\_rec}} \cdot \mathrm{fsex}_{\mathrm{t\_colon}}} \\[1ex]
v_{\mathrm{GU\_\_J\_abs\_rec\_lvn\_mx}} &= \frac{\mathrm{ka}_{\mathrm{lvn\_mx}}}{60} \cdot \mathrm{GU}_{\mathrm{\_f\_area\_rec}} \cdot \mathrm{GU}_{\mathrm{\_Vlumen\_rec}} \cdot \mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_mx}} \\[1ex]
v_{\mathrm{GU\_\_J\_bile\_lvn\_mx}} &= k_{\mathrm{bile}} \cdot \mathrm{Vbile} \cdot \mathrm{Cbile}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{SP\_\_J\_in\_ar\_pl\_lvn}} &= \mathrm{Qsp} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{SP\_\_J\_out\_pl\_lvn}} &= \mathrm{Qsp} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cout}_{\mathrm{sp\_lvn}} \\[1ex]
v_{\mathrm{SP\_\_J\_ti\_lvn}} &= \mathrm{SP}_{\mathrm{\_PS\_lvn}} \cdot \mathrm{fu}_{\mathrm{lvn}} \cdot \mathopen{}\left(\mathrm{SP}_{\mathrm{\_Cpl\_lvn}} - \frac{\mathrm{SP}_{\mathrm{\_Cti\_lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}}\right) \\[1ex]
v_{\mathrm{SP\_\_J\_in\_ar\_pl\_lvn\_m2}} &= \mathrm{Qsp} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{SP\_\_J\_out\_pl\_lvn\_m2}} &= \mathrm{Qsp} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{sp\_lvn\_m2}} \\[1ex]
v_{\mathrm{SP\_\_J\_in\_ar\_pl\_lvn\_mx}} &= \mathrm{Qsp} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{SP\_\_J\_out\_pl\_lvn\_mx}} &= \mathrm{Qsp} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{sp\_lvn\_mx}} \\[1ex]
v_{\mathrm{PA\_\_J\_in\_ar\_pl\_lvn}} &= \mathrm{Qpa} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{PA\_\_J\_out\_pl\_lvn}} &= \mathrm{Qpa} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cout}_{\mathrm{pa\_lvn}} \\[1ex]
v_{\mathrm{PA\_\_J\_ti\_lvn}} &= \mathrm{PA}_{\mathrm{\_PS\_lvn}} \cdot \mathrm{fu}_{\mathrm{lvn}} \cdot \mathopen{}\left(\mathrm{PA}_{\mathrm{\_Cpl\_lvn}} - \frac{\mathrm{PA}_{\mathrm{\_Cti\_lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}}\right) \\[1ex]
v_{\mathrm{PA\_\_J\_in\_ar\_pl\_lvn\_m2}} &= \mathrm{Qpa} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{PA\_\_J\_out\_pl\_lvn\_m2}} &= \mathrm{Qpa} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{pa\_lvn\_m2}} \\[1ex]
v_{\mathrm{PA\_\_J\_in\_ar\_pl\_lvn\_mx}} &= \mathrm{Qpa} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{PA\_\_J\_out\_pl\_lvn\_mx}} &= \mathrm{Qpa} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{pa\_lvn\_mx}} \\[1ex]
v_{\mathrm{MU\_\_J\_in\_ar\_pl\_lvn}} &= \mathrm{Qmu} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{MU\_\_J\_out\_pl\_lvn}} &= \mathrm{Qmu} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cout}_{\mathrm{mu\_lvn}} \\[1ex]
v_{\mathrm{MU\_\_J\_ti\_lvn}} &= \mathrm{MU}_{\mathrm{\_PS\_lvn}} \cdot \mathrm{fu}_{\mathrm{lvn}} \cdot \mathopen{}\left(\mathrm{MU}_{\mathrm{\_Cpl\_lvn}} - \frac{\mathrm{MU}_{\mathrm{\_Cti\_lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}}\right) \\[1ex]
v_{\mathrm{MU\_\_J\_in\_ar\_pl\_lvn\_m2}} &= \mathrm{Qmu} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{MU\_\_J\_out\_pl\_lvn\_m2}} &= \mathrm{Qmu} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{mu\_lvn\_m2}} \\[1ex]
v_{\mathrm{MU\_\_J\_in\_ar\_pl\_lvn\_mx}} &= \mathrm{Qmu} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{MU\_\_J\_out\_pl\_lvn\_mx}} &= \mathrm{Qmu} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{mu\_lvn\_mx}} \\[1ex]
v_{\mathrm{MU\_\_J\_slow\_lvn}} &= \mathrm{kslow}_{\mathrm{lvn}} \cdot \mathrm{MU}_{\mathrm{\_Vti}} \cdot \mathopen{}\left(\mathrm{Kpslow}_{\mathrm{lvn}} \cdot \mathrm{MU}_{\mathrm{\_Cti\_lvn}} - \mathrm{MU}_{\mathrm{\_Cslow\_lvn}}\right) \\[1ex]
v_{\mathrm{SK\_\_J\_in\_ar\_pl\_lvn}} &= \mathrm{Qsk} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{SK\_\_J\_out\_pl\_lvn}} &= \mathrm{Qsk} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cout}_{\mathrm{sk\_lvn}} \\[1ex]
v_{\mathrm{SK\_\_J\_ti\_lvn}} &= \mathrm{SK}_{\mathrm{\_PS\_lvn}} \cdot \mathrm{fu}_{\mathrm{lvn}} \cdot \mathopen{}\left(\mathrm{SK}_{\mathrm{\_Cpl\_lvn}} - \frac{\mathrm{SK}_{\mathrm{\_Cti\_lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}}\right) \\[1ex]
v_{\mathrm{SK\_\_J\_in\_ar\_pl\_lvn\_m2}} &= \mathrm{Qsk} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{SK\_\_J\_out\_pl\_lvn\_m2}} &= \mathrm{Qsk} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{sk\_lvn\_m2}} \\[1ex]
v_{\mathrm{SK\_\_J\_in\_ar\_pl\_lvn\_mx}} &= \mathrm{Qsk} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{SK\_\_J\_out\_pl\_lvn\_mx}} &= \mathrm{Qsk} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{sk\_lvn\_mx}} \\[1ex]
v_{\mathrm{SK\_\_J\_slow\_lvn}} &= \mathrm{kslow}_{\mathrm{lvn}} \cdot \mathrm{SK}_{\mathrm{\_Vti}} \cdot \mathopen{}\left(\mathrm{Kpslow}_{\mathrm{lvn}} \cdot \mathrm{SK}_{\mathrm{\_Cti\_lvn}} - \mathrm{SK}_{\mathrm{\_Cslow\_lvn}}\right) \\[1ex]
v_{\mathrm{AD\_\_J\_in\_ar\_pl\_lvn}} &= \mathrm{Qad} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{AD\_\_J\_out\_pl\_lvn}} &= \mathrm{Qad} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cout}_{\mathrm{ad\_lvn}} \\[1ex]
v_{\mathrm{AD\_\_J\_ti\_lvn}} &= \mathrm{AD}_{\mathrm{\_PS\_lvn}} \cdot \mathrm{fu}_{\mathrm{lvn}} \cdot \mathopen{}\left(\mathrm{AD}_{\mathrm{\_Cpl\_lvn}} - \frac{\mathrm{AD}_{\mathrm{\_Cti\_lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}}\right) \\[1ex]
v_{\mathrm{AD\_\_J\_in\_ar\_pl\_lvn\_m2}} &= \mathrm{Qad} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{AD\_\_J\_out\_pl\_lvn\_m2}} &= \mathrm{Qad} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{ad\_lvn\_m2}} \\[1ex]
v_{\mathrm{AD\_\_J\_in\_ar\_pl\_lvn\_mx}} &= \mathrm{Qad} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{AD\_\_J\_out\_pl\_lvn\_mx}} &= \mathrm{Qad} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{ad\_lvn\_mx}} \\[1ex]
v_{\mathrm{AD\_\_J\_slow\_lvn}} &= \mathrm{kslow}_{\mathrm{lvn}} \cdot \mathrm{AD}_{\mathrm{\_Vti}} \cdot \mathopen{}\left(\mathrm{Kpslow}_{\mathrm{lvn}} \cdot \mathrm{AD}_{\mathrm{\_Cti\_lvn}} - \mathrm{AD}_{\mathrm{\_Cslow\_lvn}}\right) \\[1ex]
v_{\mathrm{BO\_\_J\_in\_ar\_pl\_lvn}} &= \mathrm{Qbo} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{BO\_\_J\_out\_pl\_lvn}} &= \mathrm{Qbo} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cout}_{\mathrm{bo\_lvn}} \\[1ex]
v_{\mathrm{BO\_\_J\_ti\_lvn}} &= \mathrm{BO}_{\mathrm{\_PS\_lvn}} \cdot \mathrm{fu}_{\mathrm{lvn}} \cdot \mathopen{}\left(\mathrm{BO}_{\mathrm{\_Cpl\_lvn}} - \frac{\mathrm{BO}_{\mathrm{\_Cti\_lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}}\right) \\[1ex]
v_{\mathrm{BO\_\_J\_in\_ar\_pl\_lvn\_m2}} &= \mathrm{Qbo} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{BO\_\_J\_out\_pl\_lvn\_m2}} &= \mathrm{Qbo} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{bo\_lvn\_m2}} \\[1ex]
v_{\mathrm{BO\_\_J\_in\_ar\_pl\_lvn\_mx}} &= \mathrm{Qbo} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{BO\_\_J\_out\_pl\_lvn\_mx}} &= \mathrm{Qbo} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{bo\_lvn\_mx}} \\[1ex]
v_{\mathrm{BO\_\_J\_slow\_lvn}} &= \mathrm{kslow}_{\mathrm{lvn}} \cdot \mathrm{BO}_{\mathrm{\_Vti}} \cdot \mathopen{}\left(\mathrm{Kpslow}_{\mathrm{lvn}} \cdot \mathrm{BO}_{\mathrm{\_Cti\_lvn}} - \mathrm{BO}_{\mathrm{\_Cslow\_lvn}}\right) \\[1ex]
v_{\mathrm{GO\_\_J\_in\_ar\_pl\_lvn}} &= \mathrm{Qgo} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Car}_{\mathrm{lvn}} \\[1ex]
v_{\mathrm{GO\_\_J\_out\_pl\_lvn}} &= \mathrm{Qgo} \cdot \mathrm{BP}_{\mathrm{lvn}} \cdot \mathrm{Cout}_{\mathrm{go\_lvn}} \\[1ex]
v_{\mathrm{GO\_\_J\_ti\_lvn}} &= \mathrm{GO}_{\mathrm{\_PS\_lvn}} \cdot \mathrm{fu}_{\mathrm{lvn}} \cdot \mathopen{}\left(\mathrm{GO}_{\mathrm{\_Cpl\_lvn}} - \frac{\mathrm{GO}_{\mathrm{\_Cti\_lvn}}}{\mathrm{Kp}_{\mathrm{lvn}}}\right) \\[1ex]
v_{\mathrm{GO\_\_J\_in\_ar\_pl\_lvn\_m2}} &= \mathrm{Qgo} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_m2}} \\[1ex]
v_{\mathrm{GO\_\_J\_out\_pl\_lvn\_m2}} &= \mathrm{Qgo} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{go\_lvn\_m2}} \\[1ex]
v_{\mathrm{GO\_\_J\_in\_ar\_pl\_lvn\_mx}} &= \mathrm{Qgo} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Car}_{\mathrm{lvn\_mx}} \\[1ex]
v_{\mathrm{GO\_\_J\_out\_pl\_lvn\_mx}} &= \mathrm{Qgo} \cdot \mathopen{}\left(1 - \mathrm{HCT}\right) \cdot \mathrm{Cout}_{\mathrm{go\_lvn\_mx}} \\[1ex]
v_{\mathrm{GO\_\_J\_slow\_lvn}} &= \mathrm{kslow}_{\mathrm{lvn}} \cdot \mathrm{GO}_{\mathrm{\_Vti}} \cdot \mathopen{}\left(\mathrm{Kpslow}_{\mathrm{lvn}} \cdot \mathrm{GO}_{\mathrm{\_Cti\_lvn}} - \mathrm{GO}_{\mathrm{\_Cslow\_lvn}}\right)
\end{aligned}
$$

## ODE system

The states change in time with the rates of the reactions and the rate rules:

$$
\begin{aligned}
\frac{\mathrm{d} \,\mathrm{Car}_{\mathrm{lvn}}}{\mathrm{d} t} &= \frac{1}{\mathrm{Var}_{\mathrm{pl\_lvn}}} \Bigl( v_{\mathrm{LU\_\_J\_out\_pl\_lvn}} - v_{\mathrm{HE\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{BR\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{LI\_\_J\_in\_ar\_pl\_lvn}} \\
&\quad {} - v_{\mathrm{LI\_\_J\_shunt\_ar\_pl\_lvn}} - v_{\mathrm{KI\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{ST\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{GU\_\_J\_in\_ar\_pl\_lvn}} \\
&\quad {} - v_{\mathrm{SP\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{PA\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{MU\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{SK\_\_J\_in\_ar\_pl\_lvn}} \\
&\quad {} - v_{\mathrm{AD\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{BO\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{GO\_\_J\_in\_ar\_pl\_lvn}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{Car}_{\mathrm{lvn\_m2}}}{\mathrm{d} t} &= \frac{1}{\mathrm{Var}_{\mathrm{pl}}} \Bigl( v_{\mathrm{LU\_\_J\_out\_pl\_lvn\_m2}} - v_{\mathrm{HE\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{BR\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{LI\_\_J\_in\_ar\_pl\_lvn\_m2}} \\
&\quad {} - v_{\mathrm{LI\_\_J\_shunt\_ar\_pl\_lvn\_m2}} - v_{\mathrm{KI\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{ST\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_in\_ar\_pl\_lvn\_m2}} \\
&\quad {} - v_{\mathrm{SP\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{PA\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{MU\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{SK\_\_J\_in\_ar\_pl\_lvn\_m2}} \\
&\quad {} - v_{\mathrm{AD\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{BO\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{GO\_\_J\_in\_ar\_pl\_lvn\_m2}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{Car}_{\mathrm{lvn\_mx}}}{\mathrm{d} t} &= \frac{1}{\mathrm{Var}_{\mathrm{pl}}} \Bigl( v_{\mathrm{LU\_\_J\_out\_pl\_lvn\_mx}} - v_{\mathrm{HE\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{BR\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{LI\_\_J\_in\_ar\_pl\_lvn\_mx}} \\
&\quad {} - v_{\mathrm{LI\_\_J\_shunt\_ar\_pl\_lvn\_mx}} - v_{\mathrm{KI\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{ST\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_in\_ar\_pl\_lvn\_mx}} \\
&\quad {} - v_{\mathrm{SP\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{PA\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{MU\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{SK\_\_J\_in\_ar\_pl\_lvn\_mx}} \\
&\quad {} - v_{\mathrm{AD\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{BO\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{GO\_\_J\_in\_ar\_pl\_lvn\_mx}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{Cve}_{\mathrm{lvn}}}{\mathrm{d} t} &= \frac{1}{\mathrm{Vve}_{\mathrm{pl\_lvn}}} \Bigl( v_{\mathrm{J\_iv\_lvn}} - v_{\mathrm{LU\_\_J\_in\_ve\_pl\_lvn}} + v_{\mathrm{HE\_\_J\_out\_pl\_lvn}} + v_{\mathrm{BR\_\_J\_out\_pl\_lvn}} \\
&\quad {} + v_{\mathrm{LI\_\_J\_shunt\_ar\_pl\_lvn}} + v_{\mathrm{LI\_\_J\_shunt\_po\_pl\_lvn}} + v_{\mathrm{LI\_\_J\_out\_pl\_lvn}} + v_{\mathrm{KI\_\_J\_out\_pl\_lvn}} \\
&\quad {} + v_{\mathrm{MU\_\_J\_out\_pl\_lvn}} + v_{\mathrm{SK\_\_J\_out\_pl\_lvn}} + v_{\mathrm{AD\_\_J\_out\_pl\_lvn}} + v_{\mathrm{BO\_\_J\_out\_pl\_lvn}} \\
&\quad {} + v_{\mathrm{GO\_\_J\_out\_pl\_lvn}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{Cve}_{\mathrm{lvn\_m2}}}{\mathrm{d} t} &= \frac{1}{\mathrm{Vve}_{\mathrm{pl}}} \Bigl( -v_{\mathrm{LU\_\_J\_in\_ve\_pl\_lvn\_m2}} + v_{\mathrm{HE\_\_J\_out\_pl\_lvn\_m2}} + v_{\mathrm{BR\_\_J\_out\_pl\_lvn\_m2}} + v_{\mathrm{LI\_\_J\_shunt\_ar\_pl\_lvn\_m2}} \\
&\quad {} + v_{\mathrm{LI\_\_J\_shunt\_po\_pl\_lvn\_m2}} + v_{\mathrm{LI\_\_J\_out\_pl\_lvn\_m2}} + v_{\mathrm{KI\_\_J\_out\_pl\_lvn\_m2}} + v_{\mathrm{MU\_\_J\_out\_pl\_lvn\_m2}} \\
&\quad {} + v_{\mathrm{SK\_\_J\_out\_pl\_lvn\_m2}} + v_{\mathrm{AD\_\_J\_out\_pl\_lvn\_m2}} + v_{\mathrm{BO\_\_J\_out\_pl\_lvn\_m2}} + v_{\mathrm{GO\_\_J\_out\_pl\_lvn\_m2}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{Cve}_{\mathrm{lvn\_mx}}}{\mathrm{d} t} &= \frac{1}{\mathrm{Vve}_{\mathrm{pl}}} \Bigl( -v_{\mathrm{LU\_\_J\_in\_ve\_pl\_lvn\_mx}} + v_{\mathrm{HE\_\_J\_out\_pl\_lvn\_mx}} + v_{\mathrm{BR\_\_J\_out\_pl\_lvn\_mx}} + v_{\mathrm{LI\_\_J\_shunt\_ar\_pl\_lvn\_mx}} \\
&\quad {} + v_{\mathrm{LI\_\_J\_shunt\_po\_pl\_lvn\_mx}} + v_{\mathrm{LI\_\_J\_out\_pl\_lvn\_mx}} + v_{\mathrm{KI\_\_J\_out\_pl\_lvn\_mx}} + v_{\mathrm{MU\_\_J\_out\_pl\_lvn\_mx}} \\
&\quad {} + v_{\mathrm{SK\_\_J\_out\_pl\_lvn\_mx}} + v_{\mathrm{AD\_\_J\_out\_pl\_lvn\_mx}} + v_{\mathrm{BO\_\_J\_out\_pl\_lvn\_mx}} + v_{\mathrm{GO\_\_J\_out\_pl\_lvn\_mx}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{Cpo}_{\mathrm{lvn}}}{\mathrm{d} t} &= \frac{1}{\mathrm{Vpo}_{\mathrm{pl\_lvn}}} \Bigl( -v_{\mathrm{LI\_\_J\_in\_po\_pl\_lvn}} - v_{\mathrm{LI\_\_J\_shunt\_po\_pl\_lvn}} + v_{\mathrm{ST\_\_J\_out\_pl\_lvn}} + v_{\mathrm{GU\_\_J\_out\_pl\_lvn}} \\
&\quad {} + v_{\mathrm{SP\_\_J\_out\_pl\_lvn}} + v_{\mathrm{PA\_\_J\_out\_pl\_lvn}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{Cpo}_{\mathrm{lvn\_m2}}}{\mathrm{d} t} &= \frac{1}{\mathrm{Vpo}_{\mathrm{pl}}} \Bigl( -v_{\mathrm{LI\_\_J\_in\_po\_pl\_lvn\_m2}} - v_{\mathrm{LI\_\_J\_shunt\_po\_pl\_lvn\_m2}} + v_{\mathrm{ST\_\_J\_out\_pl\_lvn\_m2}} + v_{\mathrm{GU\_\_J\_out\_pl\_lvn\_m2}} \\
&\quad {} + v_{\mathrm{SP\_\_J\_out\_pl\_lvn\_m2}} + v_{\mathrm{PA\_\_J\_out\_pl\_lvn\_m2}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{Cpo}_{\mathrm{lvn\_mx}}}{\mathrm{d} t} &= \frac{1}{\mathrm{Vpo}_{\mathrm{pl}}} \Bigl( -v_{\mathrm{LI\_\_J\_in\_po\_pl\_lvn\_mx}} - v_{\mathrm{LI\_\_J\_shunt\_po\_pl\_lvn\_mx}} + v_{\mathrm{ST\_\_J\_out\_pl\_lvn\_mx}} + v_{\mathrm{GU\_\_J\_out\_pl\_lvn\_mx}} \\
&\quad {} + v_{\mathrm{SP\_\_J\_out\_pl\_lvn\_mx}} + v_{\mathrm{PA\_\_J\_out\_pl\_lvn\_mx}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{Aurine}_{\mathrm{lvn}}}{\mathrm{d} t} &= v_{\mathrm{KI\_\_J\_gfr\_lvn}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Afeces}_{\mathrm{lvn}}}{\mathrm{d} t} &= v_{\mathrm{GU\_\_J\_feces\_du\_lvn}} + v_{\mathrm{GU\_\_J\_feces\_jej1\_lvn}} + v_{\mathrm{GU\_\_J\_feces\_jej2\_lvn}} + v_{\mathrm{GU\_\_J\_feces\_ile1\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_feces\_ile2\_lvn}} + v_{\mathrm{GU\_\_J\_feces\_cae\_lvn}} + v_{\mathrm{GU\_\_J\_feces\_asc\_lvn}} + v_{\mathrm{GU\_\_J\_feces\_tra\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_feces\_des\_lvn}} + v_{\mathrm{GU\_\_J\_feces\_sig\_lvn}} + v_{\mathrm{GU\_\_J\_tr\_rec\_lvn}} + v_{\mathrm{GU\_\_J\_feces\_rec\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_trs\_rec\_lvn}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Cbile}_{\mathrm{lvn}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GU\_\_J\_bile\_lvn}}}{\mathrm{Vbile}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Aurine}_{\mathrm{lvn\_m2}}}{\mathrm{d} t} &= v_{\mathrm{KI\_\_J\_gfr\_lvn\_m2}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Afeces}_{\mathrm{lvn\_m2}}}{\mathrm{d} t} &= v_{\mathrm{GU\_\_J\_tr\_rec\_lvn\_m2}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Cbile}_{\mathrm{lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LI\_\_M2EXBI}} - v_{\mathrm{GU\_\_J\_bile\_lvn\_m2}}}{\mathrm{Vbile}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Aurine}_{\mathrm{lvn\_mx}}}{\mathrm{d} t} &= v_{\mathrm{KI\_\_J\_gfr\_lvn\_mx}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Afeces}_{\mathrm{lvn\_mx}}}{\mathrm{d} t} &= v_{\mathrm{GU\_\_J\_tr\_rec\_lvn\_mx}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{Cbile}_{\mathrm{lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LI\_\_MXEXBI}} - v_{\mathrm{GU\_\_J\_bile\_lvn\_mx}}}{\mathrm{Vbile}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{LU}_{\mathrm{\_Cpl\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LU\_\_J\_in\_ve\_pl\_lvn}} - v_{\mathrm{LU\_\_J\_out\_pl\_lvn}} - v_{\mathrm{LU\_\_J\_ti\_lvn}}}{\mathrm{LU}_{\mathrm{\_Vpl\_lvn}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{LU}_{\mathrm{\_Cti\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LU\_\_J\_ti\_lvn}}}{\mathrm{LU}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{LU}_{\mathrm{\_Cpl\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LU\_\_J\_in\_ve\_pl\_lvn\_m2}} - v_{\mathrm{LU\_\_J\_out\_pl\_lvn\_m2}}}{\mathrm{LU}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{LU}_{\mathrm{\_Cpl\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LU\_\_J\_in\_ve\_pl\_lvn\_mx}} - v_{\mathrm{LU\_\_J\_out\_pl\_lvn\_mx}}}{\mathrm{LU}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{HE}_{\mathrm{\_Cpl\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{HE\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{HE\_\_J\_out\_pl\_lvn}} - v_{\mathrm{HE\_\_J\_ti\_lvn}}}{\mathrm{HE}_{\mathrm{\_Vpl\_lvn}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{HE}_{\mathrm{\_Cti\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{HE\_\_J\_ti\_lvn}} - v_{\mathrm{HE\_\_J\_slow\_lvn}}}{\mathrm{HE}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{HE}_{\mathrm{\_Cpl\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{HE\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{HE\_\_J\_out\_pl\_lvn\_m2}}}{\mathrm{HE}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{HE}_{\mathrm{\_Cpl\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{HE\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{HE\_\_J\_out\_pl\_lvn\_mx}}}{\mathrm{HE}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{HE}_{\mathrm{\_Cslow\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{HE\_\_J\_slow\_lvn}}}{\mathrm{HE}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{BR}_{\mathrm{\_Cpl\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{BR\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{BR\_\_J\_out\_pl\_lvn}} - v_{\mathrm{BR\_\_J\_ti\_lvn}}}{\mathrm{BR}_{\mathrm{\_Vpl\_lvn}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{BR}_{\mathrm{\_Cti\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{BR\_\_J\_ti\_lvn}} - v_{\mathrm{BR\_\_J\_slow\_lvn}}}{\mathrm{BR}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{BR}_{\mathrm{\_Cpl\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{BR\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{BR\_\_J\_out\_pl\_lvn\_m2}}}{\mathrm{BR}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{BR}_{\mathrm{\_Cpl\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{BR\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{BR\_\_J\_out\_pl\_lvn\_mx}}}{\mathrm{BR}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{BR}_{\mathrm{\_Cslow\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{BR\_\_J\_slow\_lvn}}}{\mathrm{BR}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{LI}_{\mathrm{\_Cpl\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LI\_\_J\_in\_ar\_pl\_lvn}} + v_{\mathrm{LI\_\_J\_in\_po\_pl\_lvn}} - v_{\mathrm{LI\_\_J\_out\_pl\_lvn}} - v_{\mathrm{LI\_\_J\_ti\_lvn}}}{\mathrm{LI}_{\mathrm{\_Vpl\_lvn}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{LI}_{\mathrm{\_Cti\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LI\_\_J\_ti\_lvn}} - v_{\mathrm{LI\_\_LVN2M2}} - v_{\mathrm{LI\_\_LVN2MX}} - v_{\mathrm{LI\_\_LVN2M3}}}{\mathrm{LI}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{LI}_{\mathrm{\_Cpl\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LI\_\_J\_in\_ar\_pl\_lvn\_m2}} + v_{\mathrm{LI\_\_J\_in\_po\_pl\_lvn\_m2}} - v_{\mathrm{LI\_\_J\_out\_pl\_lvn\_m2}} - v_{\mathrm{LI\_\_J\_is\_lvn\_m2}}}{\mathrm{LI}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{LI}_{\mathrm{\_Cis\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LI\_\_J\_is\_lvn\_m2}} - v_{\mathrm{LI\_\_J\_ic\_lvn\_m2}}}{\mathrm{LI}_{\mathrm{\_Vis}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{LI}_{\mathrm{\_Cic\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LI\_\_J\_ic\_lvn\_m2}} + v_{\mathrm{LI\_\_LVN2M2}} - v_{\mathrm{LI\_\_M2EXBI}}}{\mathrm{LI}_{\mathrm{\_Vic}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{LI}_{\mathrm{\_Cpl\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LI\_\_J\_in\_ar\_pl\_lvn\_mx}} + v_{\mathrm{LI\_\_J\_in\_po\_pl\_lvn\_mx}} - v_{\mathrm{LI\_\_J\_out\_pl\_lvn\_mx}} - v_{\mathrm{LI\_\_J\_is\_lvn\_mx}}}{\mathrm{LI}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{LI}_{\mathrm{\_Cis\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LI\_\_J\_is\_lvn\_mx}} - v_{\mathrm{LI\_\_J\_ic\_lvn\_mx}}}{\mathrm{LI}_{\mathrm{\_Vis}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{LI}_{\mathrm{\_Cic\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{LI\_\_J\_ic\_lvn\_mx}} + v_{\mathrm{LI\_\_LVN2MX}} + v_{\mathrm{LI\_\_LVN2M3}} - v_{\mathrm{LI\_\_MXEXBI}}}{\mathrm{LI}_{\mathrm{\_Vic}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{KI}_{\mathrm{\_Cpl\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KI\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{KI\_\_J\_out\_pl\_lvn}} - v_{\mathrm{KI\_\_J\_gfr\_lvn}} - v_{\mathrm{KI\_\_J\_ti\_lvn}}}{\mathrm{KI}_{\mathrm{\_Vpl\_lvn}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{KI}_{\mathrm{\_Cti\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KI\_\_J\_ti\_lvn}}}{\mathrm{KI}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{KI}_{\mathrm{\_Cpl\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KI\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{KI\_\_J\_out\_pl\_lvn\_m2}} - v_{\mathrm{KI\_\_J\_gfr\_lvn\_m2}}}{\mathrm{KI}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{KI}_{\mathrm{\_Cpl\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{KI\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{KI\_\_J\_out\_pl\_lvn\_mx}} - v_{\mathrm{KI\_\_J\_gfr\_lvn\_mx}}}{\mathrm{KI}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ST}_{\mathrm{\_Cpl\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ST\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{ST\_\_J\_out\_pl\_lvn}} - v_{\mathrm{ST\_\_J\_ti\_lvn}}}{\mathrm{ST}_{\mathrm{\_Vpl\_lvn}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ST}_{\mathrm{\_Cti\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ST\_\_J\_ti\_lvn}}}{\mathrm{ST}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ST}_{\mathrm{\_Cpl\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ST\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{ST\_\_J\_out\_pl\_lvn\_m2}}}{\mathrm{ST}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{ST}_{\mathrm{\_Cpl\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{ST\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{ST\_\_J\_out\_pl\_lvn\_mx}}}{\mathrm{ST}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Cpl\_lvn}}}{\mathrm{d} t} &= \frac{1}{\mathrm{GU}_{\mathrm{\_Vpl\_lvn}}} \Bigl( v_{\mathrm{GU\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{GU\_\_J\_out\_pl\_lvn}} - v_{\mathrm{GU\_\_J\_ti\_lvn}} + v_{\mathrm{GU\_\_J\_abs\_du\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_abs\_jej1\_lvn}} + v_{\mathrm{GU\_\_J\_abs\_jej2\_lvn}} + v_{\mathrm{GU\_\_J\_abs\_ile1\_lvn}} + v_{\mathrm{GU\_\_J\_abs\_ile2\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_abs\_cae\_lvn}} + v_{\mathrm{GU\_\_J\_abs\_asc\_lvn}} + v_{\mathrm{GU\_\_J\_abs\_tra\_lvn}} + v_{\mathrm{GU\_\_J\_abs\_des\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_abs\_sig\_lvn}} + v_{\mathrm{GU\_\_J\_abs\_rec\_lvn}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Cti\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_ti\_lvn}}}{\mathrm{GU}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GU\_\_J\_tr\_st\_lvn}} + v_{\mathrm{GU\_\_J\_po\_lvn}} + v_{\mathrm{GU\_\_J\_sol\_lvn}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_st}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn}}}{\mathrm{d} t} &= \frac{1}{\mathrm{GU}_{\mathrm{\_Vlumen\_du}}} \Bigl( v_{\mathrm{GU\_\_J\_tr\_st\_lvn}} - v_{\mathrm{GU\_\_J\_tr\_du\_lvn}} - v_{\mathrm{GU\_\_J\_abs\_du\_lvn}} - v_{\mathrm{GU\_\_J\_feces\_du\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_bile\_lvn}} + v_{\mathrm{GU\_\_J\_dis\_du\_lvn}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn}}}{\mathrm{d} t} &= \frac{1}{\mathrm{GU}_{\mathrm{\_Vlumen\_jej1}}} \Bigl( v_{\mathrm{GU\_\_J\_tr\_du\_lvn}} - v_{\mathrm{GU\_\_J\_tr\_jej1\_lvn}} - v_{\mathrm{GU\_\_J\_abs\_jej1\_lvn}} - v_{\mathrm{GU\_\_J\_feces\_jej1\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_dis\_jej1\_lvn}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn}}}{\mathrm{d} t} &= \frac{1}{\mathrm{GU}_{\mathrm{\_Vlumen\_jej2}}} \Bigl( v_{\mathrm{GU\_\_J\_tr\_jej1\_lvn}} - v_{\mathrm{GU\_\_J\_tr\_jej2\_lvn}} - v_{\mathrm{GU\_\_J\_abs\_jej2\_lvn}} - v_{\mathrm{GU\_\_J\_feces\_jej2\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_dis\_jej2\_lvn}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn}}}{\mathrm{d} t} &= \frac{1}{\mathrm{GU}_{\mathrm{\_Vlumen\_ile1}}} \Bigl( v_{\mathrm{GU\_\_J\_tr\_jej2\_lvn}} - v_{\mathrm{GU\_\_J\_tr\_ile1\_lvn}} - v_{\mathrm{GU\_\_J\_abs\_ile1\_lvn}} - v_{\mathrm{GU\_\_J\_feces\_ile1\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_dis\_ile1\_lvn}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn}}}{\mathrm{d} t} &= \frac{1}{\mathrm{GU}_{\mathrm{\_Vlumen\_ile2}}} \Bigl( v_{\mathrm{GU\_\_J\_tr\_ile1\_lvn}} - v_{\mathrm{GU\_\_J\_tr\_ile2\_lvn}} - v_{\mathrm{GU\_\_J\_abs\_ile2\_lvn}} - v_{\mathrm{GU\_\_J\_feces\_ile2\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_dis\_ile2\_lvn}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn}}}{\mathrm{d} t} &= \frac{1}{\mathrm{GU}_{\mathrm{\_Vlumen\_cae}}} \Bigl( v_{\mathrm{GU\_\_J\_tr\_ile2\_lvn}} - v_{\mathrm{GU\_\_J\_tr\_cae\_lvn}} - v_{\mathrm{GU\_\_J\_abs\_cae\_lvn}} - v_{\mathrm{GU\_\_J\_feces\_cae\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_dis\_cae\_lvn}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn}}}{\mathrm{d} t} &= \frac{1}{\mathrm{GU}_{\mathrm{\_Vlumen\_asc}}} \Bigl( v_{\mathrm{GU\_\_J\_tr\_cae\_lvn}} - v_{\mathrm{GU\_\_J\_tr\_asc\_lvn}} - v_{\mathrm{GU\_\_J\_abs\_asc\_lvn}} - v_{\mathrm{GU\_\_J\_feces\_asc\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_dis\_asc\_lvn}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn}}}{\mathrm{d} t} &= \frac{1}{\mathrm{GU}_{\mathrm{\_Vlumen\_tra}}} \Bigl( v_{\mathrm{GU\_\_J\_tr\_asc\_lvn}} - v_{\mathrm{GU\_\_J\_tr\_tra\_lvn}} - v_{\mathrm{GU\_\_J\_abs\_tra\_lvn}} - v_{\mathrm{GU\_\_J\_feces\_tra\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_dis\_tra\_lvn}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn}}}{\mathrm{d} t} &= \frac{1}{\mathrm{GU}_{\mathrm{\_Vlumen\_des}}} \Bigl( v_{\mathrm{GU\_\_J\_tr\_tra\_lvn}} - v_{\mathrm{GU\_\_J\_tr\_des\_lvn}} - v_{\mathrm{GU\_\_J\_abs\_des\_lvn}} - v_{\mathrm{GU\_\_J\_feces\_des\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_dis\_des\_lvn}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn}}}{\mathrm{d} t} &= \frac{1}{\mathrm{GU}_{\mathrm{\_Vlumen\_sig}}} \Bigl( v_{\mathrm{GU\_\_J\_tr\_des\_lvn}} - v_{\mathrm{GU\_\_J\_tr\_sig\_lvn}} - v_{\mathrm{GU\_\_J\_abs\_sig\_lvn}} - v_{\mathrm{GU\_\_J\_feces\_sig\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_dis\_sig\_lvn}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn}}}{\mathrm{d} t} &= \frac{1}{\mathrm{GU}_{\mathrm{\_Vlumen\_rec}}} \Bigl( v_{\mathrm{GU\_\_J\_tr\_sig\_lvn}} - v_{\mathrm{GU\_\_J\_tr\_rec\_lvn}} - v_{\mathrm{GU\_\_J\_abs\_rec\_lvn}} - v_{\mathrm{GU\_\_J\_feces\_rec\_lvn}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_dis\_rec\_lvn}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Asolid\_du\_lvn}}}{\mathrm{d} t} &= v_{\mathrm{GU\_\_J\_trs\_st\_lvn}} - v_{\mathrm{GU\_\_J\_dis\_du\_lvn}} - v_{\mathrm{GU\_\_J\_trs\_du\_lvn}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Asolid\_jej1\_lvn}}}{\mathrm{d} t} &= v_{\mathrm{GU\_\_J\_trs\_du\_lvn}} - v_{\mathrm{GU\_\_J\_dis\_jej1\_lvn}} - v_{\mathrm{GU\_\_J\_trs\_jej1\_lvn}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Asolid\_jej2\_lvn}}}{\mathrm{d} t} &= v_{\mathrm{GU\_\_J\_trs\_jej1\_lvn}} - v_{\mathrm{GU\_\_J\_dis\_jej2\_lvn}} - v_{\mathrm{GU\_\_J\_trs\_jej2\_lvn}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Asolid\_ile1\_lvn}}}{\mathrm{d} t} &= v_{\mathrm{GU\_\_J\_trs\_jej2\_lvn}} - v_{\mathrm{GU\_\_J\_dis\_ile1\_lvn}} - v_{\mathrm{GU\_\_J\_trs\_ile1\_lvn}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Asolid\_ile2\_lvn}}}{\mathrm{d} t} &= v_{\mathrm{GU\_\_J\_trs\_ile1\_lvn}} - v_{\mathrm{GU\_\_J\_dis\_ile2\_lvn}} - v_{\mathrm{GU\_\_J\_trs\_ile2\_lvn}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Asolid\_cae\_lvn}}}{\mathrm{d} t} &= v_{\mathrm{GU\_\_J\_trs\_ile2\_lvn}} - v_{\mathrm{GU\_\_J\_dis\_cae\_lvn}} - v_{\mathrm{GU\_\_J\_trs\_cae\_lvn}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Asolid\_asc\_lvn}}}{\mathrm{d} t} &= v_{\mathrm{GU\_\_J\_trs\_cae\_lvn}} - v_{\mathrm{GU\_\_J\_dis\_asc\_lvn}} - v_{\mathrm{GU\_\_J\_trs\_asc\_lvn}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Asolid\_tra\_lvn}}}{\mathrm{d} t} &= v_{\mathrm{GU\_\_J\_trs\_asc\_lvn}} - v_{\mathrm{GU\_\_J\_dis\_tra\_lvn}} - v_{\mathrm{GU\_\_J\_trs\_tra\_lvn}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Asolid\_des\_lvn}}}{\mathrm{d} t} &= v_{\mathrm{GU\_\_J\_trs\_tra\_lvn}} - v_{\mathrm{GU\_\_J\_dis\_des\_lvn}} - v_{\mathrm{GU\_\_J\_trs\_des\_lvn}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Asolid\_sig\_lvn}}}{\mathrm{d} t} &= v_{\mathrm{GU\_\_J\_trs\_des\_lvn}} - v_{\mathrm{GU\_\_J\_dis\_sig\_lvn}} - v_{\mathrm{GU\_\_J\_trs\_sig\_lvn}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Asolid\_rec\_lvn}}}{\mathrm{d} t} &= v_{\mathrm{GU\_\_J\_trs\_sig\_lvn}} - v_{\mathrm{GU\_\_J\_dis\_rec\_lvn}} - v_{\mathrm{GU\_\_J\_trs\_rec\_lvn}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Cpl\_lvn\_m2}}}{\mathrm{d} t} &= \frac{1}{\mathrm{GU}_{\mathrm{\_Vpl}}} \Bigl( v_{\mathrm{GU\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_out\_pl\_lvn\_m2}} + v_{\mathrm{GU\_\_J\_abs\_du\_lvn\_m2}} + v_{\mathrm{GU\_\_J\_abs\_jej1\_lvn\_m2}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_abs\_jej2\_lvn\_m2}} + v_{\mathrm{GU\_\_J\_abs\_ile1\_lvn\_m2}} + v_{\mathrm{GU\_\_J\_abs\_ile2\_lvn\_m2}} + v_{\mathrm{GU\_\_J\_abs\_cae\_lvn\_m2}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_abs\_asc\_lvn\_m2}} + v_{\mathrm{GU\_\_J\_abs\_tra\_lvn\_m2}} + v_{\mathrm{GU\_\_J\_abs\_des\_lvn\_m2}} + v_{\mathrm{GU\_\_J\_abs\_sig\_lvn\_m2}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_abs\_rec\_lvn\_m2}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn\_m2}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GU\_\_J\_tr\_st\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_st}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_st\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_tr\_du\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_abs\_du\_lvn\_m2}} + v_{\mathrm{GU\_\_J\_bile\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_du}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_du\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_tr\_jej1\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_abs\_jej1\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_jej1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_jej1\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_tr\_jej2\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_abs\_jej2\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_jej2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_jej2\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_tr\_ile1\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_abs\_ile1\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_ile1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_ile1\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_tr\_ile2\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_abs\_ile2\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_ile2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_ile2\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_tr\_cae\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_abs\_cae\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_cae}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_cae\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_tr\_asc\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_abs\_asc\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_asc}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_asc\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_tr\_tra\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_abs\_tra\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_tra}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_tra\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_tr\_des\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_abs\_des\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_des}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_des\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_tr\_sig\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_abs\_sig\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_sig}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_sig\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_tr\_rec\_lvn\_m2}} - v_{\mathrm{GU\_\_J\_abs\_rec\_lvn\_m2}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_rec}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Cpl\_lvn\_mx}}}{\mathrm{d} t} &= \frac{1}{\mathrm{GU}_{\mathrm{\_Vpl}}} \Bigl( v_{\mathrm{GU\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_out\_pl\_lvn\_mx}} + v_{\mathrm{GU\_\_J\_abs\_du\_lvn\_mx}} + v_{\mathrm{GU\_\_J\_abs\_jej1\_lvn\_mx}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_abs\_jej2\_lvn\_mx}} + v_{\mathrm{GU\_\_J\_abs\_ile1\_lvn\_mx}} + v_{\mathrm{GU\_\_J\_abs\_ile2\_lvn\_mx}} + v_{\mathrm{GU\_\_J\_abs\_cae\_lvn\_mx}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_abs\_asc\_lvn\_mx}} + v_{\mathrm{GU\_\_J\_abs\_tra\_lvn\_mx}} + v_{\mathrm{GU\_\_J\_abs\_des\_lvn\_mx}} + v_{\mathrm{GU\_\_J\_abs\_sig\_lvn\_mx}} \\
&\quad {} + v_{\mathrm{GU\_\_J\_abs\_rec\_lvn\_mx}} \Bigr) \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_st\_lvn\_mx}}}{\mathrm{d} t} &= \frac{-v_{\mathrm{GU\_\_J\_tr\_st\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_st}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_du\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_st\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_tr\_du\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_abs\_du\_lvn\_mx}} + v_{\mathrm{GU\_\_J\_bile\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_du}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_jej1\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_du\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_tr\_jej1\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_abs\_jej1\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_jej1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_jej2\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_jej1\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_tr\_jej2\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_abs\_jej2\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_jej2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_ile1\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_jej2\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_tr\_ile1\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_abs\_ile1\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_ile1}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_ile2\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_ile1\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_tr\_ile2\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_abs\_ile2\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_ile2}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_cae\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_ile2\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_tr\_cae\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_abs\_cae\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_cae}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_asc\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_cae\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_tr\_asc\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_abs\_asc\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_asc}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_tra\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_asc\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_tr\_tra\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_abs\_tra\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_tra}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_des\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_tra\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_tr\_des\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_abs\_des\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_des}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_sig\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_des\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_tr\_sig\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_abs\_sig\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_sig}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_Clumen\_rec\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GU\_\_J\_tr\_sig\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_tr\_rec\_lvn\_mx}} - v_{\mathrm{GU\_\_J\_abs\_rec\_lvn\_mx}}}{\mathrm{GU}_{\mathrm{\_Vlumen\_rec}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{SP}_{\mathrm{\_Cpl\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{SP\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{SP\_\_J\_out\_pl\_lvn}} - v_{\mathrm{SP\_\_J\_ti\_lvn}}}{\mathrm{SP}_{\mathrm{\_Vpl\_lvn}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{SP}_{\mathrm{\_Cti\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{SP\_\_J\_ti\_lvn}}}{\mathrm{SP}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{SP}_{\mathrm{\_Cpl\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{SP\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{SP\_\_J\_out\_pl\_lvn\_m2}}}{\mathrm{SP}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{SP}_{\mathrm{\_Cpl\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{SP\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{SP\_\_J\_out\_pl\_lvn\_mx}}}{\mathrm{SP}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{PA}_{\mathrm{\_Cpl\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{PA\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{PA\_\_J\_out\_pl\_lvn}} - v_{\mathrm{PA\_\_J\_ti\_lvn}}}{\mathrm{PA}_{\mathrm{\_Vpl\_lvn}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{PA}_{\mathrm{\_Cti\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{PA\_\_J\_ti\_lvn}}}{\mathrm{PA}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{PA}_{\mathrm{\_Cpl\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{PA\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{PA\_\_J\_out\_pl\_lvn\_m2}}}{\mathrm{PA}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{PA}_{\mathrm{\_Cpl\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{PA\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{PA\_\_J\_out\_pl\_lvn\_mx}}}{\mathrm{PA}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{MU}_{\mathrm{\_Cpl\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{MU\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{MU\_\_J\_out\_pl\_lvn}} - v_{\mathrm{MU\_\_J\_ti\_lvn}}}{\mathrm{MU}_{\mathrm{\_Vpl\_lvn}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{MU}_{\mathrm{\_Cti\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{MU\_\_J\_ti\_lvn}} - v_{\mathrm{MU\_\_J\_slow\_lvn}}}{\mathrm{MU}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{MU}_{\mathrm{\_Cpl\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{MU\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{MU\_\_J\_out\_pl\_lvn\_m2}}}{\mathrm{MU}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{MU}_{\mathrm{\_Cpl\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{MU\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{MU\_\_J\_out\_pl\_lvn\_mx}}}{\mathrm{MU}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{MU}_{\mathrm{\_Cslow\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{MU\_\_J\_slow\_lvn}}}{\mathrm{MU}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{SK}_{\mathrm{\_Cpl\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{SK\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{SK\_\_J\_out\_pl\_lvn}} - v_{\mathrm{SK\_\_J\_ti\_lvn}}}{\mathrm{SK}_{\mathrm{\_Vpl\_lvn}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{SK}_{\mathrm{\_Cti\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{SK\_\_J\_ti\_lvn}} - v_{\mathrm{SK\_\_J\_slow\_lvn}}}{\mathrm{SK}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{SK}_{\mathrm{\_Cpl\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{SK\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{SK\_\_J\_out\_pl\_lvn\_m2}}}{\mathrm{SK}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{SK}_{\mathrm{\_Cpl\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{SK\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{SK\_\_J\_out\_pl\_lvn\_mx}}}{\mathrm{SK}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{SK}_{\mathrm{\_Cslow\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{SK\_\_J\_slow\_lvn}}}{\mathrm{SK}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{AD}_{\mathrm{\_Cpl\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{AD\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{AD\_\_J\_out\_pl\_lvn}} - v_{\mathrm{AD\_\_J\_ti\_lvn}}}{\mathrm{AD}_{\mathrm{\_Vpl\_lvn}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{AD}_{\mathrm{\_Cti\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{AD\_\_J\_ti\_lvn}} - v_{\mathrm{AD\_\_J\_slow\_lvn}}}{\mathrm{AD}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{AD}_{\mathrm{\_Cpl\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{AD\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{AD\_\_J\_out\_pl\_lvn\_m2}}}{\mathrm{AD}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{AD}_{\mathrm{\_Cpl\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{AD\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{AD\_\_J\_out\_pl\_lvn\_mx}}}{\mathrm{AD}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{AD}_{\mathrm{\_Cslow\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{AD\_\_J\_slow\_lvn}}}{\mathrm{AD}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{BO}_{\mathrm{\_Cpl\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{BO\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{BO\_\_J\_out\_pl\_lvn}} - v_{\mathrm{BO\_\_J\_ti\_lvn}}}{\mathrm{BO}_{\mathrm{\_Vpl\_lvn}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{BO}_{\mathrm{\_Cti\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{BO\_\_J\_ti\_lvn}} - v_{\mathrm{BO\_\_J\_slow\_lvn}}}{\mathrm{BO}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{BO}_{\mathrm{\_Cpl\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{BO\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{BO\_\_J\_out\_pl\_lvn\_m2}}}{\mathrm{BO}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{BO}_{\mathrm{\_Cpl\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{BO\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{BO\_\_J\_out\_pl\_lvn\_mx}}}{\mathrm{BO}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{BO}_{\mathrm{\_Cslow\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{BO\_\_J\_slow\_lvn}}}{\mathrm{BO}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GO}_{\mathrm{\_Cpl\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GO\_\_J\_in\_ar\_pl\_lvn}} - v_{\mathrm{GO\_\_J\_out\_pl\_lvn}} - v_{\mathrm{GO\_\_J\_ti\_lvn}}}{\mathrm{GO}_{\mathrm{\_Vpl\_lvn}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GO}_{\mathrm{\_Cti\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GO\_\_J\_ti\_lvn}} - v_{\mathrm{GO\_\_J\_slow\_lvn}}}{\mathrm{GO}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GO}_{\mathrm{\_Cpl\_lvn\_m2}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GO\_\_J\_in\_ar\_pl\_lvn\_m2}} - v_{\mathrm{GO\_\_J\_out\_pl\_lvn\_m2}}}{\mathrm{GO}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GO}_{\mathrm{\_Cpl\_lvn\_mx}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GO\_\_J\_in\_ar\_pl\_lvn\_mx}} - v_{\mathrm{GO\_\_J\_out\_pl\_lvn\_mx}}}{\mathrm{GO}_{\mathrm{\_Vpl}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GO}_{\mathrm{\_Cslow\_lvn}}}{\mathrm{d} t} &= \frac{v_{\mathrm{GO\_\_J\_slow\_lvn}}}{\mathrm{GO}_{\mathrm{\_Vti}}} \\[1ex]
\frac{\mathrm{d} \,\mathrm{IVDOSE}_{\mathrm{lvn}}}{\mathrm{d} t} &= -v_{\mathrm{J\_iv\_lvn}} \cdot \mathrm{Mr}_{\mathrm{lvn}} + \mathrm{Ri}_{\mathrm{lvn}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{PODOSE}_{\mathrm{lvn}}}{\mathrm{d} t} &= -\mathopen{}\left(v_{\mathrm{GU\_\_J\_po\_lvn}} + v_{\mathrm{GU\_\_J\_trs\_st\_lvn}}\right) \cdot \mathrm{Mr}_{\mathrm{lvn}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{SOLDOSE}_{\mathrm{lvn}}}{\mathrm{d} t} &= -v_{\mathrm{GU\_\_J\_sol\_lvn}} \cdot \mathrm{Mr}_{\mathrm{lvn}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{GU}_{\mathrm{\_W\_dis\_lvn}}}{\mathrm{d} t} &= \frac{\mathrm{PODOSE}_{\mathrm{lvn}}}{\mathrm{Mr}_{\mathrm{lvn}}} + \mathrm{GU}_{\mathrm{\_Asolid\_du\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_jej1\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_jej2\_lvn}} \\
&\quad {} + \mathrm{GU}_{\mathrm{\_Asolid\_ile1\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_ile2\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_cae\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_asc\_lvn}} \\
&\quad {} + \mathrm{GU}_{\mathrm{\_Asolid\_tra\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_des\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_sig\_lvn}} + \mathrm{GU}_{\mathrm{\_Asolid\_rec\_lvn}} \\
&\quad {} - \mathopen{}\left(v_{\mathrm{GU\_\_J\_po\_lvn}} + v_{\mathrm{GU\_\_J\_dis\_du\_lvn}} + v_{\mathrm{GU\_\_J\_dis\_jej1\_lvn}} + v_{\mathrm{GU\_\_J\_dis\_jej2\_lvn}} + v_{\mathrm{GU\_\_J\_dis\_ile1\_lvn}} + v_{\mathrm{GU\_\_J\_dis\_ile2\_lvn}} + v_{\mathrm{GU\_\_J\_dis\_cae\_lvn}} + v_{\mathrm{GU\_\_J\_dis\_asc\_lvn}} + v_{\mathrm{GU\_\_J\_dis\_tra\_lvn}} + v_{\mathrm{GU\_\_J\_dis\_des\_lvn}} + v_{\mathrm{GU\_\_J\_dis\_sig\_lvn}} + v_{\mathrm{GU\_\_J\_dis\_rec\_lvn}} + v_{\mathrm{GU\_\_J\_trs\_rec\_lvn}}\right) \cdot \mathrm{GU}_{\mathrm{\_age\_dis\_lvn}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{PD}_{\mathrm{\_VEGF\_ratio}}}{\mathrm{d} t} &= \mathrm{PD}_{\mathrm{\_kout\_VEGF}} \cdot \mathopen{}\left(1 - \mathopen{}\left(1 - \mathrm{PD}_{\mathrm{\_Emax\_VEGF}} \cdot \mathrm{PD}_{\mathrm{\_I\_lvn}}\right) \cdot \mathrm{PD}_{\mathrm{\_VEGF\_ratio}}\right) \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{PD}_{\mathrm{\_ANG2\_ratio}}}{\mathrm{d} t} &= \mathrm{PD}_{\mathrm{\_kout\_ANG2}} \cdot \mathopen{}\left(1 - \mathrm{PD}_{\mathrm{\_Emax\_ANG2}} \cdot \mathrm{PD}_{\mathrm{\_I\_lvn}} - \mathrm{PD}_{\mathrm{\_ANG2\_ratio}}\right) \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{PD}_{\mathrm{\_FGF19\_ratio}}}{\mathrm{d} t} &= \mathrm{PD}_{\mathrm{\_kout\_FGF19}} \cdot \mathopen{}\left(1 + \mathrm{PD}_{\mathrm{\_Emax\_FGF19}} \cdot \mathrm{PD}_{\mathrm{\_I\_lvn}} - \mathrm{PD}_{\mathrm{\_FGF19\_ratio}}\right) \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{PD}_{\mathrm{\_FGF23\_ratio}}}{\mathrm{d} t} &= \mathrm{PD}_{\mathrm{\_kout\_FGF23}} \cdot \mathopen{}\left(1 + \mathrm{PD}_{\mathrm{\_Emax\_FGF23}} \cdot \mathrm{PD}_{\mathrm{\_I\_lvn}} - \mathrm{PD}_{\mathrm{\_FGF23\_ratio}}\right) \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{PD}_{\mathrm{\_Vs\_tumor}}}{\mathrm{d} t} &= \mathrm{PD}_{\mathrm{\_kg\_tumor}} \cdot \mathrm{PD}_{\mathrm{\_Vs\_tumor}} - \mathrm{PD}_{\mathrm{\_kd\_tumor}} \cdot \mathrm{PD}_{\mathrm{\_I\_lvn}} \cdot \mathrm{PD}_{\mathrm{\_Vs\_tumor}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{PD}_{\mathrm{\_Vr\_tumor}}}{\mathrm{d} t} &= \mathrm{PD}_{\mathrm{\_kg\_tumor}} \cdot \mathopen{}\left(1 - \mathrm{PD}_{\mathrm{\_Emax\_growth\_tumor}} \cdot \mathrm{PD}_{\mathrm{\_I\_lvn}}\right) \cdot \mathrm{PD}_{\mathrm{\_Vr\_tumor}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{PD}_{\mathrm{\_D\_tumor}}}{\mathrm{d} t} &= \mathrm{PD}_{\mathrm{\_kd\_tumor}} \cdot \mathrm{PD}_{\mathrm{\_I\_lvn}} \cdot \mathrm{PD}_{\mathrm{\_Vs\_tumor}} - \mathrm{PD}_{\mathrm{\_k\_clear\_tumor}} \cdot \mathrm{PD}_{\mathrm{\_D\_tumor}} \qquad \text{(rate rule)} \\[1ex]
\frac{\mathrm{d} \,\mathrm{PD}_{\mathrm{\_Tg\_ratio}}}{\mathrm{d} t} &= \mathrm{PD}_{\mathrm{\_kout\_Tg}} \cdot \mathopen{}\left(\mathrm{PD}_{\mathrm{\_V\_viable\_tumor}} - \mathrm{PD}_{\mathrm{\_Tg\_ratio}}\right) \qquad \text{(rate rule)}
\end{aligned}
$$
