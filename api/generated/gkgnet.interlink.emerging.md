> Pairs whose co-occurrence rate in month departs from a baseline period. The rate is the share of SDG-coded articles that mention both goals. The change is tested with a two-proportion z statistic;

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.interlink.emerging.html

# gkgnet.interlink.emerging

gkgnet.interlink.emerging(*pairs*, *monthly*, *month*, *baseline=None*, *region='WORLD'*, *supported=True*, *min_n=100*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/interlink.html#emerging)

Pairs whose co-occurrence rate in `month` departs from a baseline period.

The rate is the share of SDG-coded articles that mention both goals. The change is tested with a two-proportion z statistic; `log_ratio` is the log of the rate ratio. The baseline defaults to all earlier months.

## Examples using `gkgnet.interlink.emerging`

!

[Emerging pairs](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/04_interlinks/plot_04_emerging_pairs.html)

Emerging pairs
