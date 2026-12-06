# Clayton–Gumbel–Frank mixture copula

Code for the article *Mixtures of the Clayton, Gumbel, and Frank Copulas: Dependence Properties, Estimation, and Application to Philippine Financial Returns* by Milburn O. Macalos and Joe Vincent B. Deluao.

The mixture is C = w1·C_Clayton + w2·C_Gumbel + w3·C_Frank, with nonnegative weights that sum to 1.

## Contents

| File | What it reproduces |
|---|---|
| `cgf_dependence.ipynb` | Section 3: Spearman's rho, Kendall's tau, Blomqvist's beta, Gini's gamma, the tail dependence coefficients, and the check that the mixture is not Archimedean |
| `cgf_range.ipynb` | Table 2: attainable range of the measures of concordance |
| `cgf_estimation.ipynb` | Section 4, Tables 3–5 and Figure 1: simulation study of the maximum pseudo-likelihood, least squares and method-of-moments estimators (R = 1000, n = 250 to 5000) |
| `cgf_robustness.ipynb` | Section 5, Tables 6–10: AR(1)–GARCH(1,1)-t filtering with Ljung–Box tests, fits of 11 copulas, Cramér–von Mises goodness-of-fit test with parametric bootstrap (B = 1000), bootstrap confidence intervals, least squares check, error-based criteria with 10-fold cross-validation, and Kolmogorov–Smirnov tests of the standardized residuals (Section 11) |
| `cgf_article_figures.py` | Figures 1–4. Run `%run -i cgf_article_figures.py` inside `cgf_robustness.ipynb` after its Sections 1–5 |

Run the notebooks in the order listed. In `cgf_robustness.ipynb`, set `QUICK = False` for the full run reported in the article.

## Data

The data are not included in this repository. To run `cgf_robustness.ipynb`, download the following and place them in the same folder as the notebook:

- `psei_daily.csv`, `financials_daily.csv`, `property_daily.csv`: daily closing values of the PSE Composite, PSE Financials and PSE Property indices, from Investing.com.
- `pesodollar.xlsx`: daily peso–US dollar reference rate, from the Bangko Sentral ng Pilipinas, with the data on a sheet named `daily`.

The study period is 2019–2025.

## Requirements

Python 3.10 or later with the packages in `requirements.txt`:

```
pip install -r requirements.txt
```

The timings in Table 5 were measured on a laptop with a 12th Gen Intel Core i5-1235U processor and 8 GB of RAM, running 64-bit Windows 11.

## Citation

If you use this code, please cite the article. Full citation details will be added on publication.

## License

MIT License. See `LICENSE`.
