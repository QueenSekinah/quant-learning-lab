# 📉 Statistics & ML Questions (Quant Research)

> Researcher interviews (Citadel GQS, Millennium, Two Sigma, D. E. Shaw, G-Research, RenTech …) check whether you understand statistics **deeply**.
> That doesn't mean "I know sklearn", but "I know what happens when the assumptions are violated".
> Answer every question out loud and with a rationale. Short hints are expandable.

---

## Regression & Correlation

**1.** You regress y on x (slope b₁) and x on y (slope b₂). What is b₁ · b₂?
<details><summary>Hint</summary>R² = ρ². b₁ = ρσ_y/σ_x and b₂ = ρσ_x/σ_y.</details>

**2.** You duplicate every observation in your dataset and estimate OLS again. What changes?
<details><summary>Hint</summary>The coefficients stay the same, the standard errors shrink by a factor of about √2 – false confidence. The iid assumption is violated. The same problem occurs with overlapping returns!</details>

**3.** corr(A, B) = 0.9 and corr(B, C) = 0.9. What range can corr(A, C) take?
<details><summary>Hint</summary>[0.62, 1]. With angles: cos(2·arccos 0.9) = 2·0.81 − 1 = 0.62. Alternatively: the 3×3 correlation matrix must be PSD.</details>

**4.** X ~ N(0, 1). What is corr(X, X²)? Are X and X² independent?
<details><summary>Hint</summary>The correlation is 0 (E[X³] = 0), yet they are maximally dependent. Correlation only measures *linear* dependence.</details>

**5.** What happens to the OLS estimators under multicollinearity? To the predictions?
<details><summary>Hint</summary>The coefficients are unstable with large standard errors; their signs may flip. Predictions within the range of the data often remain good.</details>

**6.** Heteroskedasticity: are the OLS estimators still unbiased? What is wrong?
<details><summary>Hint</summary>Yes, they are unbiased, but no longer efficient, and the *standard errors* are wrong. Remedy: robust SEs (White/HC) or WLS.</details>

**7.** Autocorrelated residuals in time series: consequences and remedies?
<details><summary>Hint</summary>The SEs are usually too small and the t-values too large. Remedies: Newey-West/HAC, modeling the dynamics, block bootstrap.</details>

**8.** Variance of a sum of n variables with variance σ² and pairwise correlation ρ?
<details><summary>Hint</summary>nσ²(1 + (n−1)ρ). For large n, ρ dominates – that is why diversification across correlated assets is limited.</details>

**9.** You estimate a correlation from 30 observations and get 0.3. How sure are you?
<details><summary>Hint</summary>Not very. The SE is ≈ (1 − ρ²)/√n ≈ 0.17, the 95 % interval roughly [−0.07, 0.59] (Fisher z).</details>

## Inference & Testing

**10.** What exactly is a p-value? What is it not?
<details><summary>Hint</summary>It is P(data at least this extreme | H0). It is not P(H0 | data) and not the effect size.</details>

**11.** You test 200 signals, 12 are significant at 5 %. What do you conclude?
<details><summary>Hint</summary>Under H0 you expect ~10 hits, so it is probably almost all noise. Correct with BH/Bonferroni, use holdout data, check the economic rationale.</details>

**12.** How does the expected value of the maximum of n iid N(0,1) grow?
<details><summary>Hint</summary>Like √(2 ln n) (asymptotically). For n = 1000 the exact value is ≈ 3.24 (√(2 ln n) ≈ 3.7 overestimates it). That is why the best of many random strategies looks good.</details>

**13.** Mean, median or trimmed mean for fat-tailed returns?
<details><summary>Hint</summary>The mean is sensitive to outliers, the median is robust but inefficient under normality. Trimmed/winsorized means are a compromise. Careful: for PnL, the mean is what counts!</details>

**14.** A strategy has an in-sample Sharpe of 1.5 and an out-of-sample Sharpe of 0.5. How do you interpret that?
<details><summary>Hint</summary>Typical overfitting or alpha decay. Check the number of trials, regime changes and costs. 0.5 OOS can still be valuable if it is uncorrelated with other strategies.</details>

## Machine Learning

**15.** Explain the bias-variance trade-off. How does ridge help?
<details><summary>Hint</summary>Ridge shrinks the coefficients: a bit of bias, much less variance. It corresponds to MAP with a Gaussian prior.</details>

**16.** Why does lasso produce zeros and ridge does not?
<details><summary>Hint</summary>The geometry of the L1 ball has corners on the axes. The solution typically hits a corner.</details>

**17.** What is data leakage? Name 5 examples from finance.
<details><summary>Hint</summary>Future information in features, normalization over the whole period, overlapping labels in CV, survivorship, revised fundamental data, time-zone errors in joins.</details>

**18.** How do you correctly validate a model for daily returns?
<details><summary>Hint</summary>Walk-forward / purged k-fold with embargo, a true holdout period, stability across sub-periods, include costs.</details>

**19.** Random forest vs. gradient boosting: when do trees fail on financial data?
<details><summary>Hint</summary>Trees don't extrapolate. Non-stationarity and a low signal-to-noise ratio lead to overfitting. Feature importance is biased with correlated features.</details>

**20.** A classifier predicts "up day" with a 53 % hit rate. Is that good?
<details><summary>Hint</summary>It depends on the payoff: how large are the gains and losses? What is the base rate? How many trades are there, and what do they cost? How stable is the result? With many independent bets, 53 % can be very profitable.</details>

**21.** How do you combine several weak signals into one?
<details><summary>Hint</summary>Normalize, watch the correlation (orthogonalize), weight via ridge regression or IC weighting, validate out-of-sample, neutralize in the risk model.</details>

**22.** What is PCA? What is the first principal component of stock returns?
<details><summary>Hint</summary>The direction of maximum variance. For stocks it is almost always "the market": all loadings have the same sign.</details>

**23.** MLE vs. MAP vs. fully Bayesian: what is the difference?
<details><summary>Hint</summary>Point estimates without or with a prior, versus the whole posterior distribution. Ridge corresponds to MAP with a normal prior, lasso to MAP with a Laplace prior.</details>

**24.** Logistic regression: what is optimized, and how do you interpret a coefficient?
<details><summary>Hint</summary>The log-likelihood (cross-entropy). A coefficient is the change in log-odds per unit of the feature.</details>

**25.** What does a Kalman filter do, and what is it used for in trading?
<details><summary>Hint</summary>Recursive estimation of a hidden state from noisy observations, e.g. for a time-varying hedge ratio in pairs trading ([P05](../../projects/P05_pairs_trading/README.md)).</details>

## Resources

- *An Introduction to Statistical Learning* (ISLP, free) and *The Elements of Statistical Learning* (free)
- *All of Statistics* (Wasserman)
- *Advances in Financial Machine Learning* (López de Prado), read it critically
- *Machine Learning for Asset Managers* (López de Prado), short and practical
- Modules [math/04_statistics](../../basics/math/04_statistics/README.md), [python/06_scientific](../../basics/python/06_scientific/README.md), [finance/04_quant_research](../../basics/finance/04_quant_research/README.md)
