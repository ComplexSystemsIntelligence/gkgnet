> Does the past of x improve the prediction of y beyond y’s own past? Restricted model: y_t ~ y_{t-1..t-L}; full model adds x_{t-1..t-L}.

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.granger.html

# gkgnet.timeseries.granger

gkgnet.timeseries.granger(*x*, *y*, *maxlag=7*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/timeseries.html#granger)

Does the past of `x` improve the prediction of `y` beyond y’s own past?

Restricted model: `y_t~y_{t-1..t-L}`; full model adds `x_{t-1..t-L}`. Returns the F statistic and p-value for the lag order `L` minimising the BIC of the full model (1..maxlag).
