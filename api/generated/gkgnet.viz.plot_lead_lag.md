> Cause x effect matrix of a lead-lag test table (gkgnet.timeseries.lead_lag()). Cells show -log10 of the chosen p-value column; the darker the cell, the stronger the evidence that the row goal leads the column goal.

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_lead_lag.html

# gkgnet.viz.plot_lead_lag

gkgnet.viz.plot_lead_lag(*ll*, *value='q'*, *ax=None*, *title=None*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/viz/attention.html#plot_lead_lag)

Cause x effect matrix of a lead-lag test table ([`gkgnet.timeseries.lead_lag()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.lead_lag.html#gkgnet.timeseries.lead_lag)).

Cells show `-log10` of the chosen p-value column; the darker the cell, the stronger the evidence that the row goal leads the column goal. Cells with `q<0.05` are outlined.

Returns:

[`matplotlib.axes.Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes)

## Examples using `gkgnet.viz.plot_lead_lag`

!

[Does attention to one goal lead another?](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/03_time/plot_04_lead_lag.html)

Does attention to one goal lead another?
