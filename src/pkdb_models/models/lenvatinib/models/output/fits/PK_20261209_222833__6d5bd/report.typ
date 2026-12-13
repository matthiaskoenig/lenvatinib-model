#set page(paper: "a4", margin: 2cm)
#set text(size: 10pt)
#set heading(numbering: "1.1")
#set math.equation(numbering: "(1)")
// a table longer than a page continues on the next page, its
// caption above it and its header repeated
#show figure.where(kind: table): set block(breakable: true)
#show figure.where(kind: table): set figure.caption(position: top)

#align(center, text(size: 16pt, weight: "bold")[Lenvatinib PBPK model: fit PK])

= Methods: Lenvatinib PBPK model: fit PK

== Parameters and data

13 parameters were optimized: dissolution lag time lenvatinib (fasted) \[min\] (#raw("lag_ref_lvn")), time of half dissolution lvn \[min\] (#raw("t50_dis_lvn")), dissolution shape lvn (#raw("shape_dis_lvn")), fed effect on the dissolution lag time lenvatinib (#raw("f_lag_fed_lvn")), clearance per volume LVN2MX \[1\/min\] (#raw("LI__LVN2MX_k")), clearance per volume LVN2M2 \[1\/min\] (#raw("LI__LVN2M2_k")), whole-body exchange lvn \[l\/min\] (#raw("ftissue_lvn")), tissue to plasma coefficient lvn (#raw("Kp_lvn")), fraction reabsorbed lvn (#raw("f_reabsorbed_lvn")), fraction reabsorbed lvn\_m2 (#raw("f_reabsorbed_lvn_m2")), fraction reabsorbed lvn\_mx (#raw("f_reabsorbed_lvn_mx")), clearance per volume M2EXBI \[1\/min\] (#raw("LI__M2EXBI_k")) and clearance per volume MXEXBI \[1\/min\] (#raw("LI__MXEXBI_k")). The parameters of the adopted fit PD\_20261209\_181408\_\_d4982 were fixed at their fitted values.

A fit mapping is a curve of a study, the data and the observable of the model it is compared with. The fit has 17 fit mappings of training data with 214 data points, whose residuals enter the objective; and 66 fit mappings of validation data with 635 data points, which were simulated and evaluated with the fitted parameters but not fitted. The fit was set up and run with sbmlsim #cite(<Koenig2026_sbmlsim>).

== Objective function

The parameters were estimated by minimizing the objective function

$ F(arrow(p)) = 1/2 sum_k sum_i rho(w_(i,k) r_(i,k)(arrow(p))^2) $

where $k$ runs over the fit mappings of the training data and $i$ over their data points, $r_(i,k)$ is the residual, $w_(i,k) = w_k w^p_(i,k)$ the weight of the data point and $rho$ the loss function, applied to the squared weighted residual $z = w_(i,k) r_(i,k)^2$. The loss function is linear, $rho(z) = z$, i.e. a standard least squares problem.

The residuals are normalized by the mean $overline(y)_k$ of the data of their curve, which makes curves of different quantities and magnitudes comparable:

$ r_(i,k) = (y_(i,k) - f_k(x_(i,k), arrow(p))) / overline(y)_k $

The weight of curve $k$ is $w_k = n_k / N_k$, the weight $n_k$ of its fit mapping (the weight its fit mapping collection assigns, 1 by default, or, for a collection which uses the weights of its mappings, the weight of the mapping, by default the number of subjects of its data) divided by the number $N_k$ of its data points.

A data point is weighted with the inverse of its coefficient of variation, $w^p_(i,k) = |y_(i,k)| / sigma_(i,k)$, with $sigma_(i,k)$ the standard deviation of the data point, or its standard error for data without a standard deviation. An error of zero is missing, a missing error of a curve with errors is replaced by the largest error of the curve, and the data points of a curve without errors have the weight $w^p_(i,k) = 2$, the weight of a coefficient of variation of 0.5.

== Optimization

The optimizer searched the parameters in log10 space within their bounds; bounds, values and intervals are given in the units of the fit parameters, the units of the table of the parameters.

The objective was minimized in 48 runs with the trust region reflective method #cite(<Branch1999>) of sbmlsim-core, the algorithm of the least squares optimizer of SciPy #cite(<Virtanen2020>), with a Jacobian of finite forward differences with an automatic integration-noise-aware step scaled by the coordinate magnitude, with a unit floor. A run stopped at the tolerances of the change of the cost, of the parameters and of the gradient, ftol \= $10^(-6)$, xtol \= $10^(-6)$ and gtol \= $10^(-6)$, or after 1300 evaluations.

The start values of the runs were drawn by latin hypercube sampling #cite(<McKay1979>) log-uniformly, i.e. uniformly in the logarithm of the parameters, within their bounds, with the seed 1234.

The convergence of the runs was assessed from the waterfall plot of their final costs, and the parameter set with the lowest cost was used.

The models were simulated with sbmlsim-core and its integrator CVODE #cite(<Hindmarsh2005>) with the relative tolerance $10^(-6)$ and the absolute tolerances $10^(-13)$ of an amount, $10^(-13)$ of a concentration and $10^(-6)$ of the other states, which for a species in a concentration is multiplied by the initial volume of its compartment, and 4 states of its own. A data point at the time of a change after the start of a simulation, e.g. a dose or the reset of a collection, was compared with the state before the change, except the first data point of a curve with data at later times, which starts a collection and was compared with the state after the change.

== Goodness of fit

The goodness of fit is given per kind of data (training data and validation data) by metrics over its $n$ data points with the residuals $e_i = y_i - f(x_i, hat(arrow(p)))$ at the fitted parameters $hat(arrow(p))$, the mean squared error, its root and the root mean squared error normalized by the mean $overline(y)_(k(i))$ of the data of the curve of a point:

$ "MSE" = 1/n sum_(i=1)^n e_i^2, quad "RMSE" = sqrt("MSE"), quad "NRMSE" = sqrt(1/n sum_(i=1)^n (e_i / overline(y)_(k(i)))^2) $

The root mean square of the residuals of the objective, i.e. what the fit minimizes, and the coefficient of determination:

$ "RMSE"_w = sqrt(1/n sum_(i=1)^n rho(w_i r_i^2)), quad R^2 = 1 - (sum_i e_i^2) / (sum_i (y_i - overline(y))^2) $

The predictions of a non-linear model are no linear regression of the data, so $R^2$ can be negative: the prediction is worse than the mean of the data. The information criteria of Akaike #cite(<Akaike1974>) and Schwarz #cite(<Schwarz1978>) with the number $n_p$ of fitted parameters are those of a least squares fit with normally distributed residuals, up to an additive constant, so only differences between models fitted to the same data are meaningful:

$ "AIC" = n ln("MSE") + 2 n_p, quad "BIC" = n ln("MSE") + n_p ln(n) $

The percentage of the data points whose prediction $f_i = f(x_i, hat(arrow(p)))$ lies within twofold of the data is taken over the $n_(+)$ data points with positive data $y_i > 0$ and a positive prediction $f_i > 0$; the others have no ratio and are not counted, and a kind of data without such a point has no percentage:

$ P_2 = 100 / n_(+) abs(\{ i : 1/2 <= f_i / y_i <= 2 \}) $

The goodness of fit plot shows the predictions against the data on logarithmic axes, with the lines of twofold $f = 2y$ and $f = y/2$. The Bland-Altman plot #cite(<Bland1986>) shows the ratio of prediction and data as $d_i = log_10(f_i / y_i)$ against the geometric mean $sqrt(f_i y_i)$ for the data points with positive values, with the bias $overline(d)$ and the limits of agreement $overline(d) plus.minus 1.96 s_d$, with the sample standard deviation $s_d$ of $d_i$, of the training data; they are read as the fold factors $10^(overline(d))$ and $10^(overline(d) plus.minus 1.96 s_d)$.

== Identifiability

The identifiability of the parameters was analysed with the profile likelihood #cite(<Raue2009>) #cite(<Kreutz2013>). The profile of a parameter is the lowest objective with the parameter fixed:

$ "PL"(p_j) = min_(p_(l != j)) F(arrow(p)) $

At every point of a scan the other parameters were re-optimized from the previous point with the least squares optimizer of SciPy, which sbmlsim-core runs with an automatic integration-noise-aware step of 0.001 times the coordinate magnitude, with a unit floor. A scan ran from the optimum in both directions in the space of the optimizer, with steps in decades of the parameter, starting at the scale of its parameter, $sqrt(2 Delta F_max) "SE"_j$ with the standard error of the Fisher information at the optimum and the largest rise of a step $Delta F_max$, or at 0.1 without a standard error. A step which raised the objective by more than 0.2 of the distance between the objective at the optimum and the threshold, $Delta F_max$, was reduced by the curvature its rise $Delta F$ gives, to $h sqrt(Delta F_max / (2 Delta F))$, and repeated, down to 0.01, and the step after one which raised it by less than that divided by the factor 2 was enlarged by the factor, up to 1. A scan stopped at the threshold, at the bound of the parameter, at a point which failed or after 50 points.

The confidence intervals are the values at which the profile crosses the threshold of the likelihood ratio test

$ F_"thr" = F_"min" + chi^2_alpha ("df") / 2 $

with $F_"min"$ the lowest objective of the fit and of all profiles and $chi^2_alpha ("df")$ the quantile of the $chi^2$ distribution at the confidence level $alpha = 0.95$ with df \= 1 degrees of freedom, i.e. 1.92 above the lowest objective. The threshold has this confidence level if $F$ is the negative log-likelihood of the data up to a constant, i.e. if the weighted residuals are independent and normally distributed with unit variance; otherwise the level is approximate. A crossing is interpolated between two points of the profile, on the logarithm of a parameter on a logarithmic scale. A parameter is identifiable if its profile reaches the threshold within the scan on both sides of the optimum, i.e. its confidence interval is finite; practically non-identifiable towards the lower bound if its profile reaches the threshold above the optimum but not below it within the scan, which ends at the lower bound or after 50 points; practically non-identifiable towards the upper bound if its profile reaches the threshold below the optimum but not above it within the scan, which ends at the upper bound or after 50 points; practically non-identifiable if its profile reaches the threshold on neither side within the scans, which end at the bounds or after 50 points, and is not flat; and structurally non-identifiable if its profile is flat on both sides. A side of a profile is flat if it rises by less than 0.05 of the distance between the lowest objective and the threshold, and a profile with a point which failed or did not converge is not classified. The profile likelihood is preferred over the intervals of the Fisher information, its intervals are invariant under a transformation of the parameters and can be asymmetric #cite(<Wieland2021>).

The Fisher information is the local alternative to the profiles: it is the Gauss-Newton approximation of the curvature of the objective at the optimum, from the Jacobian $J$ of the weighted residuals of the training data with respect to the parameters $arrow(p)$ in the space of the optimizer, computed by central finite differences with the step $h_j = epsilon max(|p_j|, 1), space epsilon = 0.01$ of the parameter $p_j$:

$ I = J^top J, quad "cov" = sigma^2 I^(-1), quad sigma^2 = (2 F) / (n - n_p) $

with the number $n$ of data points of the training data and the number $n_p$ of parameters. The information has rank 12 of 13, the number of its eigenvalues above $10^(-8)$ of the largest one, and the condition number $1.49 dot 10^(8)$; the covariance of an information of a lower rank is computed with the pseudo-inverse. The Wald intervals are $hat(p)_j plus.minus t_((1+alpha)/2, n-n_p) "SE"_j$ with the standard errors $"SE"_j = sqrt("cov"_(j j))$ at the confidence level $alpha = 0.95$, transformed back into the units of the fit parameters.

== Provenance

The fit PK\_20261209\_222833\_\_6d5bd was run on 2026-12-09 21:28:37 UTC with sbmlsim 0.72.1 #cite(<Koenig2026_sbmlsim>), sbmlsim-core 0.75.0, SciPy 1.18.1 #cite(<Virtanen2020>), NumPy 2.5.5 #cite(<Harris2020>) and Python 3.14.10 (seed 1234). The models and data were those of commit #raw("ecbab526d9b64e06b206434f11eab30329a7c2d2") of #raw("https://github.com/matthiaskoenig/pkdb_models") with uncommitted changes; their SHA-256 checksums are listed in #ref(<tab:checksums:PK_20261209_222833__6d5bd>). The fit kept the values #raw("PD__Emax_VEGF") \= 0.636907, #raw("PD__Emax_ANG2") \= 0.689126, #raw("PD__Emax_FGF19") \= 4.12109, #raw("PD__Emax_FGF23") \= 4.40436, #raw("PD__kout_FGF19") \= $3.19 dot 10^(-5)$ and #raw("PD__kout_FGF23") \= $3.24 dot 10^(-5)$ of the model fixed.

#figure(
  table(
  columns: 2,
  align: (left, left,),
  table.header([File], [SHA-256]),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Backes2021/.Backes2021_FigS1.tsv"),
  raw("9a34ea198812..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Backes2021/.Backes2021_TabGroups.tsv"),
  raw("e1ec45db0424..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Backes2021/.Backes2021_TabIndividuals.tsv"),
  raw("e62f45cd320d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Backes2021/.Backes2021_TabInterventions.tsv"),
  raw("a40321c5f8ed..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Backes2021/.Backes2021_TabS1.tsv"),
  raw("61286d89a9c3..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Backes2021/.Backes2021_TabS2.tsv"),
  raw("8cee8c68a01c..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Backes2021/.Backes2021_study.json"),
  raw("37e937216cd1..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Dubbelman2015/.Dubbelman2015_Fig2.tsv"),
  raw("f7c715ae4f34..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Dubbelman2015/.Dubbelman2015_Fig3.tsv"),
  raw("cfbae2ad26f1..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Dubbelman2015/.Dubbelman2015_Tab1.tsv"),
  raw("487f9ff2f56b..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Dubbelman2015/.Dubbelman2015_Tab2.tsv"),
  raw("2e1e7b66d1ea..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Dubbelman2015/.Dubbelman2015_TabGroups.tsv"),
  raw("e76090f5adba..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Dubbelman2015/.Dubbelman2015_TabIndividuals.tsv"),
  raw("e62f45cd320d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Dubbelman2015/.Dubbelman2015_TabInterventions.tsv"),
  raw("2a110a5ea9d6..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Dubbelman2015/.Dubbelman2015_study.json"),
  raw("df620c9ffdf2..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Finn2021/.Finn2021_FigS2.tsv"),
  raw("cb025bb30d1f..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Finn2021/.Finn2021_TabGroups.tsv"),
  raw("59158b5e7141..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Finn2021/.Finn2021_TabIndividuals.tsv"),
  raw("e62f45cd320d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Finn2021/.Finn2021_TabInterventions.tsv"),
  raw("3614d1096da7..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Finn2021/.Finn2021_TabS3.tsv"),
  raw("251e9dfb1554..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Finn2021/.Finn2021_TabS4.tsv"),
  raw("41fbecb589f8..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Finn2021/.Finn2021_TabText1.tsv"),
  raw("52c2efc5472b..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Finn2021/.Finn2021_study.json"),
  raw("ea44fa36f312..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Hong2015a/.Hong2015a_Fig2.tsv"),
  raw("5ec010f34507..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Hong2015a/.Hong2015a_Tab3.tsv"),
  raw("c3d01a999e0e..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Hong2015a/.Hong2015a_TabGroups.tsv"),
  raw("84c5030b6c89..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Hong2015a/.Hong2015a_TabIndividuals.tsv"),
  raw("e62f45cd320d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Hong2015a/.Hong2015a_TabInterventions.tsv"),
  raw("334284eeadfc..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Hong2015a/.Hong2015a_study.json"),
  raw("c6528b42c379..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Ikeda2016/.Ikeda2016_Fig1.tsv"),
  raw("b4fea547a971..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Ikeda2016/.Ikeda2016_Tab3.tsv"),
  raw("6017e1951582..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Ikeda2016/.Ikeda2016_TabGroups.tsv"),
  raw("d69a30b25a7c..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Ikeda2016/.Ikeda2016_TabIndividuals.tsv"),
  raw("e62f45cd320d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Ikeda2016/.Ikeda2016_TabInterventions.tsv"),
  raw("015ec8b63ab7..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Ikeda2016/.Ikeda2016_study.json"),
  raw("818b595e4e18..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Kitano2022/.Kitano2022_FigS2.tsv"),
  raw("1d3d7309b323..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Kitano2022/.Kitano2022_FigS3.tsv"),
  raw("3e890fd2cff6..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Kitano2022/.Kitano2022_TabGroups.tsv"),
  raw("3a1d5ab9ca46..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Kitano2022/.Kitano2022_TabIndividuals.tsv"),
  raw("16f08eee8ce8..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Kitano2022/.Kitano2022_TabInterventions.tsv"),
  raw("bb1c8380bc4b..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Kitano2022/.Kitano2022_TabS5.tsv"),
  raw("af7caf5dda67..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Kitano2022/.Kitano2022_study.json"),
  raw("bb25583c0c6b..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Li2020a/.Li2020a_Fig1.tsv"),
  raw("fa0d695b78ce..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Li2020a/.Li2020a_Tab2S.tsv"),
  raw("5dc70186f655..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Li2020a/.Li2020a_Tab3.tsv"),
  raw("c40f8f73a08f..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Li2020a/.Li2020a_Tab3S.tsv"),
  raw("f20d63038fa6..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Li2020a/.Li2020a_Tab4.tsv"),
  raw("045159f3dc86..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Li2020a/.Li2020a_TabGroups.tsv"),
  raw("df5b2e1bbf69..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Li2020a/.Li2020a_TabIndividuals.tsv"),
  raw("eb0575759928..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Li2020a/.Li2020a_TabInterventions.tsv"),
  raw("e58dd20f58f9..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Li2020a/.Li2020a_study.json"),
  raw("74f8c002fa57..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Nakamichi2015/.Nakamichi2015_Fig1.tsv"),
  raw("5966e8fde02d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Nakamichi2015/.Nakamichi2015_Fig3.tsv"),
  raw("78f3045741b3..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Nakamichi2015/.Nakamichi2015_Tab3.tsv"),
  raw("96aea449eaba..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Nakamichi2015/.Nakamichi2015_TabGroups.tsv"),
  raw("7886bd27fe42..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Nakamichi2015/.Nakamichi2015_TabIndividuals.tsv"),
  raw("e62f45cd320d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Nakamichi2015/.Nakamichi2015_TabInterventions.tsv"),
  raw("c10c3e18842d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Nakamichi2015/.Nakamichi2015_study.json"),
  raw("74432329d52e..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/PMDA2015/.PMDA2015_Fig13-1.tsv"),
  raw("387ec415ec12..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/PMDA2015/.PMDA2015_Fig13-2.tsv"),
  raw("971ad94044cb..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/PMDA2015/.PMDA2015_Fig14-1.tsv"),
  raw("c0741b9e57e5..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/PMDA2015/.PMDA2015_Tab13-3.tsv"),
  raw("72859abe6e3e..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/PMDA2015/.PMDA2015_Tab13-4.tsv"),
  raw("c8dd81c72e9f..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/PMDA2015/.PMDA2015_Tab13-5.tsv"),
  raw("7969a1e85f05..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/PMDA2015/.PMDA2015_Tab13-6.tsv"),
  raw("cb31f2c5b500..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/PMDA2015/.PMDA2015_Tab13-7.tsv"),
  raw("0fb8000ff3ac..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/PMDA2015/.PMDA2015_Tab13-8.tsv"),
  raw("f11d6449a176..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/PMDA2015/.PMDA2015_Tab14-3.tsv"),
  raw("e2edfdca6e1a..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/PMDA2015/.PMDA2015_TabGroups.tsv"),
  raw("d38ea7e7415d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/PMDA2015/.PMDA2015_TabIndividuals.tsv"),
  raw("e62f45cd320d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/PMDA2015/.PMDA2015_TabInterventions.tsv"),
  raw("0362ecb9ba09..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/PMDA2015/.PMDA2015_study.json"),
  raw("ff4750df90c9..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shao2024/.Shao2024_Fig1.tsv"),
  raw("563d40da8ae3..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shao2024/.Shao2024_Tab1.tsv"),
  raw("51c68ce4170d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shao2024/.Shao2024_TabGroups.tsv"),
  raw("1a70b9343b3f..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shao2024/.Shao2024_TabIndividuals.tsv"),
  raw("e62f45cd320d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shao2024/.Shao2024_TabInterventions.tsv"),
  raw("fd7c5056bdb2..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shao2024/.Shao2024_study.json"),
  raw("ef476f8e4e45..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2014a/.Shumaker2014a_Fig1.tsv"),
  raw("61aed4205e02..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2014a/.Shumaker2014a_Tab2.tsv"),
  raw("086596754311..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2014a/.Shumaker2014a_Tab3.tsv"),
  raw("9711810d1bc4..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2014a/.Shumaker2014a_TabGroups.tsv"),
  raw("c951342ed2d9..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2014a/.Shumaker2014a_TabIndividuals.tsv"),
  raw("e62f45cd320d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2014a/.Shumaker2014a_TabInterventions.tsv"),
  raw("0aa703e8e66c..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2014a/.Shumaker2014a_study.json"),
  raw("78229028d39a..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2015/.Shumaker2015_Fig1.tsv"),
  raw("347d4c1ed769..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2015/.Shumaker2015_FigS2.tsv"),
  raw("8554a97e923c..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2015/.Shumaker2015_Tab2.tsv"),
  raw("74e7879a8369..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2015/.Shumaker2015_Tab3.tsv"),
  raw("c765d0249fc0..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2015/.Shumaker2015_TabGroups.tsv"),
  raw("ccadfbd2e3bd..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2015/.Shumaker2015_TabIndividuals.tsv"),
  raw("e62f45cd320d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2015/.Shumaker2015_TabInterventions.tsv"),
  raw("d7394858f1a9..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2015/.Shumaker2015_TabText1.tsv"),
  raw("ed5c82cebd93..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2015/.Shumaker2015_study.json"),
  raw("e2b62293ad79..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2015a/.Shumaker2015a_Fig1.tsv"),
  raw("994de2ecdcef..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2015a/.Shumaker2015a_Tab1.tsv"),
  raw("90ce63b35eb0..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2015a/.Shumaker2015a_TabGroups.tsv"),
  raw("8de31239dcd6..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2015a/.Shumaker2015a_TabIndividuals.tsv"),
  raw("e62f45cd320d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2015a/.Shumaker2015a_TabInterventions.tsv"),
  raw("5c1b4d1115cc..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2015a/.Shumaker2015a_study.json"),
  raw("2061550382e5..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2020/.Shumaker2020_Tab2.tsv"),
  raw("61ca1ec824ac..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2020/.Shumaker2020_Tab4.tsv"),
  raw("e797d200db87..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2020/.Shumaker2020_TabGroups.tsv"),
  raw("949988faad95..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2020/.Shumaker2020_TabIndividuals.tsv"),
  raw("e62f45cd320d..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2020/.Shumaker2020_TabInterventions.tsv"),
  raw("2dfcfd7dbe86..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Shumaker2020/.Shumaker2020_study.json"),
  raw("b1ece894c37f..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Yamada2011/.Yamada2011_Fig1.tsv"),
  raw("f90580b0656a..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Yamada2011/.Yamada2011_Fig1C.tsv"),
  raw("a2638fb71a81..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Yamada2011/.Yamada2011_Fig1D.tsv"),
  raw("3bcc11c374f1..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Yamada2011/.Yamada2011_Tab3.tsv"),
  raw("3484abcc7ec7..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Yamada2011/.Yamada2011_TabGroups.tsv"),
  raw("eda9eb2d98da..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Yamada2011/.Yamada2011_TabIndividuals.tsv"),
  raw("54fcc9382a3f..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Yamada2011/.Yamada2011_TabInterventions.tsv"),
  raw("43332fcd0682..."),
  raw("pkdb_models/models/lenvatinib/data/lenvatinib/Yamada2011/.Yamada2011_study.json"),
  raw("6e99cd20c162..."),
  raw("pkdb_models/models/lenvatinib/models/output/models/lenvatinib_body_female_flat.xml"),
  raw("06c268f0672a..."),
  raw("pkdb_models/models/lenvatinib/models/output/models/lenvatinib_body_flat.xml"),
  raw("afaf870801cb..."),
  ),
  caption: [SHA-256 checksums of the models and data of the fit PK\_20261209\_222833\_\_6d5bd, their first 12 characters; the full checksums are in the provenance of the result (optimization\_result.json).],
) <tab:checksums:PK_20261209_222833__6d5bd>

= Results: Lenvatinib PBPK model: fit PK

== Parameters

#figure(
  table(
  columns: 6,
  align: (left, left, right, left, right, left,),
  table.header([Parameter], [Description], [Value \[95% CI\]], [Unit], [Bounds], [Identifiable]),
  raw("lag_ref_lvn"),
  [dissolution lag time lenvatinib (fasted) \[min\]],
  [5.22 \[1.36, 31.8\]],
  [min],
  [\[1, 60\]],
  [yes],
  raw("t50_dis_lvn"),
  [time of half dissolution lvn \[min\]],
  [101 \[50.7, 151\]],
  [min],
  [\[8.32, 832\]],
  [yes],
  raw("shape_dis_lvn"),
  [dissolution shape lvn],
  [0.924 \[not determined, 1.29\]],
  [dimensionless],
  [\[0.5, 4\]],
  [-],
  raw("f_lag_fed_lvn"),
  [fed effect on the dissolution lag time lenvatinib],
  [20 \[3.24, UB\]],
  [dimensionless],
  [\[1, 20\]],
  [no (UB)],
  raw("LI__LVN2MX_k"),
  [clearance per volume LVN2MX \[1\/min\]],
  [1.76 \[1.31, UB\]],
  [1\/min],
  [\[0.331, 33.1\]],
  [no (UB)],
  raw("LI__LVN2M2_k"),
  [clearance per volume LVN2M2 \[1\/min\]],
  [0.123 \[0.0558, UB\]],
  [1\/min],
  [\[0.00662, 1.99\]],
  [no (UB)],
  raw("ftissue_lvn"),
  [whole-body exchange lvn \[l\/min\]],
  [1.36e+04 \[160, UB\]],
  [l\/min],
  [\[2.72, 1.36e+04\]],
  [no (UB)],
  raw("Kp_lvn"),
  [tissue to plasma coefficient lvn],
  [0.428 \[0.295, 0.698\]],
  [dimensionless],
  [\[0.05, 5\]],
  [yes],
  raw("f_reabsorbed_lvn"),
  [fraction reabsorbed lvn],
  [0.611 \[0.321, 0.878\]],
  [dimensionless],
  [\[0.001, 0.96\]],
  [yes],
  raw("f_reabsorbed_lvn_m2"),
  [fraction reabsorbed lvn\_m2],
  [0.001 \[LB, 0.583\]],
  [dimensionless],
  [\[0.001, 0.96\]],
  [no (LB)],
  raw("f_reabsorbed_lvn_mx"),
  [fraction reabsorbed lvn\_mx],
  [0.0209 \[LB, 0.804\]],
  [dimensionless],
  [\[0.001, 0.96\]],
  [no (LB)],
  raw("LI__M2EXBI_k"),
  [clearance per volume M2EXBI \[1\/min\]],
  [1.8 \[0.748, 3.52\]],
  [1\/min],
  [\[0.00662, 33.1\]],
  [yes],
  raw("LI__MXEXBI_k"),
  [clearance per volume MXEXBI \[1\/min\]],
  [0.117 \[0.0253, 0.184\]],
  [1\/min],
  [\[0.000662, 0.662\]],
  [yes],
  ),
  caption: [Parameters of the fit PK\_20261209\_222833\_\_6d5bd, the parameter set PK\_20261209\_222833\_\_6d5bd\_0, cost 14, with their bounds in the optimization. The 95% confidence intervals are those of the profile likelihood, LB and UB an interval which is open towards the lower or the upper bound, and the Wald intervals of the Fisher information for a parameter without a profile. Identifiable is the classification of the profile: yes, no (LB) or no (UB) if the profile does not reach the threshold towards the lower or the upper bound, no if it reaches it on neither side, structural if it is flat. A side is not determined if the profile does not reach the threshold on it and has points which failed or did not converge, so its end is not proven; such a profile is not classified (-).],
) <tab:parameters:PK_20261209_222833__6d5bd>

== Data

#figure(
  table(
  columns: 5,
  align: (left, right, right, right, right,),
  table.header([Study], [Training], [Validation], [Outlier], [Total]),
  [Backes2021],
  [-],
  [8 (40)],
  [-],
  [8 (40)],
  [Dubbelman2015],
  [9 (104)],
  [-],
  [-],
  [9 (104)],
  [Hong2015a],
  [-],
  [5 (53)],
  [-],
  [5 (53)],
  [Ikeda2016],
  [-],
  [8 (74)],
  [-],
  [8 (74)],
  [Kitano2022],
  [-],
  [2 (12)],
  [-],
  [2 (12)],
  [Li2020a],
  [-],
  [2 (42)],
  [-],
  [2 (42)],
  [Nakamichi2015],
  [-],
  [4 (24)],
  [-],
  [4 (24)],
  [PMDA2015],
  [1 (13)],
  [8 (95)],
  [-],
  [9 (108)],
  [Shao2024],
  [2 (37)],
  [-],
  [-],
  [2 (37)],
  [Shumaker2014a],
  [2 (22)],
  [4 (48)],
  [-],
  [6 (70)],
  [Shumaker2015],
  [2 (24)],
  [6 (78)],
  [-],
  [8 (102)],
  [Shumaker2015a],
  [1 (14)],
  [1 (14)],
  [-],
  [2 (28)],
  [Yamada2011],
  [-],
  [18 (155)],
  [-],
  [18 (155)],
  [Total],
  [17 (214)],
  [66 (635)],
  [-],
  [83 (849)],
  ),
  caption: [Data of the fit PK\_20261209\_222833\_\_6d5bd: the number of fit mappings and, in parentheses, of data points per study and kind. The training data enters the cost, the validation data and the outliers are evaluated only.],
) <tab:data:PK_20261209_222833__6d5bd>

== Goodness of fit

#figure(
  table(
  columns: 11,
  align: (left, right, right, right, right, right, right, right, right, right, right,),
  table.header([Kind], [n], [cost], [MSE], [RMSE], [NRMSE], [RMSE\_w], [R²], [2-fold \[%\]], [AIC], [BIC]),
  [training],
  [214],
  [14],
  [9.09e-07],
  [0.000953],
  [0.243],
  [0.361],
  [0.982],
  [88.3],
  [-2951.1],
  [-2907.3],
  [validation],
  [635],
  [-],
  [1.88e-08],
  [0.000137],
  [0.763],
  [0.909],
  [0.747],
  [79.0],
  [-11269.9],
  [-11212.0],
  ),
  caption: [Goodness of fit of the fit PK\_20261209\_222833\_\_6d5bd per kind of data, the parameter set PK\_20261209\_222833\_\_6d5bd\_0. The cost is defined on the training data only, 2-fold is the percentage of the data points with a positive value and prediction whose prediction is within twofold of the data.],
) <tab:metrics:PK_20261209_222833__6d5bd>

== Figures

#figure(
  image("plots/waterfall.svg", width: 100%),
  caption: [Cost of the optimization runs, ordered, fit PK\_20261209\_222833\_\_6d5bd. The final cost of the runs, ordered. A flat plateau at the left is the global optimum found repeatedly, which is the evidence that the multistart converged; steps to the right are local minima.],
) <fig:waterfall:PK_20261209_222833__6d5bd>

#figure(
  image("plots/goodness_of_fit.svg", width: 100%),
  caption: [Prediction against the measured data points, per kind of fit mapping, with the agreement of the training data, the lines of twofold and the metrics of the panel, fit PK\_20261209\_222833\_\_6d5bd. Within twofold of the data are 174 of the 197 training data points (88.3%) and 467 of the 591 validation data points (79.0%); only the data points with a positive value and prediction are counted. Prediction against measurement, one point per data point, with a panel per kind of fit mapping. The points scatter around the diagonal when the model describes the data; a systematic deviation from it is a systematic error of the model. The band is the agreement of the training data, i.e. the same band the Bland-Altman plot draws, here as lines parallel to the diagonal. The dark red dotted lines are twofold, prediction \= 2 x measurement and prediction \= measurement \/ 2; the caption states the points between them of every kind. A point which is zero or negative is not drawn on the logarithmic axes and not counted, the title of a panel then states the points drawn of all. The validation panel shows how the fit describes data it was not fitted on, the outlier panel the data the fit dropped. The box of a panel carries its R², its normalized RMSE, the RMSE of the residuals of the cost, its fold errors GMFE and AFE and the percentages of its points within twofold and within two standard deviations of the data.],
) <fig:goodness_of_fit:PK_20261209_222833__6d5bd>

#figure(
  image("plots/bland_altman.svg", width: 100%),
  caption: [Agreement of prediction and measurement as a ratio, per kind of fit mapping, with the agreement of the training data and the agreement of the panel, fit PK\_20261209\_222833\_\_6d5bd. The ratio of prediction and measurement over the geometric mean of the two, i.e. the goodness of fit with the diagonal turned into the horizontal. The band is the same, the bias and the limits of agreement #raw("bias ± 1.96 SD") of the training data as fold factors. A bias away from 1 is a systematic over- or underprediction, wide limits are a large scatter, and a trend over the mean is a model which describes the large or the small values better. The box of a panel carries the bias and the SD of its own points as fold factors and the share of them inside the limits of agreement of the training data.],
) <fig:bland_altman:PK_20261209_222833__6d5bd>

#figure(
  image("plots/profiles.svg", width: 100%),
  caption: [Profile likelihood of every parameter: the cost with the parameter fixed and the other parameters optimized, the threshold of the confidence level and the confidence interval, fit PK\_20261209\_222833\_\_6d5bd. One profile per parameter. A profile which crosses the dashed threshold on both sides gives a finite confidence interval; one which stays below it up to a bound is practically non-identifiable; a flat profile is structurally non-identifiable, the parameter is compensated by the others.],
) <fig:profiles:PK_20261209_222833__6d5bd>

== Provenance

#figure(
  table(
  columns: 2,
  align: (left, left,),
  table.header([Item], [Value]),
  [Fit],
  raw("PK_20261209_222833__6d5bd"),
  [Created],
  [2026-12-09 21:28:37 UTC],
  [Seed],
  [1234],
  [Python],
  [3.14.10],
  [sbmlsim],
  [0.72.1],
  [sbmlsim-core],
  [0.75.0],
  [SciPy],
  [1.18.1],
  [NumPy],
  [2.5.5],
  [Repository],
  raw("https://github.com/matthiaskoenig/pkdb_models"),
  [Commit],
  raw("ecbab526d9b64e06b206434f11eab30329a7c2d2"),
  [Uncommitted changes],
  [yes],
  ),
  caption: [Provenance of the fit PK\_20261209\_222833\_\_6d5bd: the versions it ran with and the revision of its models and data; the SHA-256 checksums of the models and data are listed in #ref(<tab:checksums:PK_20261209_222833__6d5bd>).],
) <tab:provenance:PK_20261209_222833__6d5bd>

#bibliography("references.bib", style: "references.csl")
