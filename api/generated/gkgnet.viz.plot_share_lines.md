> Daily shares of selected goals (in percent), optionally smoothed by a centred rolling mean. Date x goal table of shares (gkgnet.timeseries.shares(), possibly weekday-adjusted).

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_share_lines.html

# gkgnet.viz.plot_share_lines

gkgnet.viz.plot_share_lines(*share*, *groups*, *ax=None*, *rolling=7*, *title=None*, *events=None*, *legend=True*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/viz/attention.html#plot_share_lines)

Daily shares of selected goals (in percent), optionally smoothed by a centred rolling mean.

Parameters:

**share**`DataFrame`

Date x goal table of shares ([`gkgnet.timeseries.shares()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.timeseries.shares.html#gkgnet.timeseries.shares), possibly weekday-adjusted).

**groups**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Goals to draw; the colours are the line variants of the SDG colours.

**rolling**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Window of the centred moving average (`0` draws the raw series).

**events**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of` (`start`, `end`, `label`), `optional`

Periods to shade, e.g. climate conferences.

Returns:

[`matplotlib.axes.Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes)

## Examples using `gkgnet.viz.plot_share_lines`

!

[Water, food, energy and climate over the year](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/03_time/plot_02_nexus_year.html)

Water, food, energy and climate over the year
