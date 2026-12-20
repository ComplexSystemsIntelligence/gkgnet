> Attention time series: shares, weekday adjustment, anomalies and lead-lag tests. News volume follows a strong weekly rhythm and the composition of the news changes at weekends too, so raw daily shares mix calendar effects with…

Source: https://complexsystemsintelligence.github.io/gkgnet/api/timeseries.html

# Attention over time

Attention time series: shares, weekday adjustment, anomalies and lead-lag tests.

News volume follows a strong weekly rhythm and the *composition* of the news changes at weekends too, so raw daily shares mix calendar effects with real shifts of attention. The helpers here therefore work on shares (articles mentioning a goal / all lens articles), remove the weekday profile multiplicatively, flag anomalies against a trailing robust baseline (median and MAD), and test lead-lag relations with Granger-type F tests on differenced log shares, with Benjamini-Hochberg control of the false discovery rate across many pairs.

Shares, weekday adjustment, robust anomalies, lead-lag tests and cross-correlation.

## Functions

| [`shares`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.shares.html#gkgnet.timeseries.shares)(daily[, region, groups]) | Date x group table of the share of lens articles that mention each group. |
|---|---|
| [`weekday_profile`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.weekday_profile.html#gkgnet.timeseries.weekday_profile)(x) | Mean weekday profile of a daily series, normalised to mean 1 (Monday = 0). |
| [`weekday_adjust`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.weekday_adjust.html#gkgnet.timeseries.weekday_adjust)(x) | Divide by the mean weekday profile (multiplicative seasonal index, mean 1). |
| [`anomalies`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.anomalies.html#gkgnet.timeseries.anomalies)(x[, window, threshold, min_periods]) | Robust z-scores against the trailing window (excluding the day itself). |
| [`granger`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.granger.html#gkgnet.timeseries.granger)(x, y[, maxlag]) | Does the past of `x` improve the prediction of `y` beyond y's own past? |
| [`lead_lag`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.lead_lag.html#gkgnet.timeseries.lead_lag)(share_table[, groups, maxlag, ...]) | Pairwise Granger tests on differenced log shares; columns `cause,effect,lag,F,p,q`. |
| [`bh`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.bh.html#gkgnet.timeseries.bh)(pvalues) | Benjamini-Hochberg adjusted p-values. |
| [`cross_correlation`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.cross_correlation.html#gkgnet.timeseries.cross_correlation)(x, y[, maxlag]) | corr(x_{t-k}, y_t) for k = -maxlag..maxlag on differenced log values (k > 0: x leads). |
