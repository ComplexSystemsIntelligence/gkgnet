> Robust z-scores against the trailing window (excluding the day itself). z = (x - median) / (1.4826 MAD); days with |z| >= threshold are flagged. Robust anomalies against a trailing baseline

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.anomalies.html

# gkgnet.timeseries.anomalies

gkgnet.timeseries.anomalies(*x*, *window=28*, *threshold=3.5*, *min_periods=14*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/timeseries.html#anomalies)

Robust z-scores against the trailing window (excluding the day itself).

`z=(x-median)/(1.4826MAD)`; days with `|z|>=threshold` are flagged.

## Examples using `gkgnet.timeseries.anomalies`

!

[Robust anomalies against a trailing baseline](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/03_time/plot_03_anomalies.html)

Robust anomalies against a trailing baseline
