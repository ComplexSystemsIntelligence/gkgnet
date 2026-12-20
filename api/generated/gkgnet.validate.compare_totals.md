> Compare per-country (or per-topic) totals. estimate is typically a systematic day-sample total scaled by scale (= days in period / sampled days).

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.validate.compare_totals.html

# gkgnet.validate.compare_totals

gkgnet.validate.compare_totals(*estimate*, *published*, ***, *scale=1.0*, *min_published=100000.0*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/validate.html#compare_totals)

Compare per-country (or per-topic) totals.

`estimate` is typically a systematic day-sample total scaled by `scale` (= days in period / sampled days). Returns aggregate ratio, Spearman rho, Pearson r on log1p, and the distribution of published/estimate ratios for units with at least `min_published`.

## Examples using `gkgnet.validate.compare_totals`

!

[Reproducing the 2019 country table of the 2021 package](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/08_validation/plot_01_reproduction_2019.html)

Reproducing the 2019 country table of the 2021 package
