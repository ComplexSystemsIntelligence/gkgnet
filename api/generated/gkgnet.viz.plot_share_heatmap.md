> Goal x month heatmap of the share (%) of lens articles that mention each goal. Output of gkgnet.datasets.monthly() (columns month, unit, sdg, n). Months to show (default: all).

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_share_heatmap.html

# gkgnet.viz.plot_share_heatmap

gkgnet.viz.plot_share_heatmap(*monthly*, *unit='WORLD'*, *months=None*, *ax=None*, *vmax=None*, *annotate=True*, *title=None*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/viz/attention.html#plot_share_heatmap)

Goal x month heatmap of the share (%) of lens articles that mention each goal.

Parameters:

**monthly**`DataFrame`

Output of [`gkgnet.datasets.monthly()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.monthly.html#gkgnet.datasets.monthly) (columns `month,unit,sdg,n`).

**unit**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Country code or region.

**months**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), `optional`

Months to show (default: all).

**vmax**[`float`](https://docs.python.org/3/builtins/functions.html#float), `optional`

Upper end of the colour scale in percent.

**annotate**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)

Print the rounded share in every cell.

Returns:

[`matplotlib.axes.Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes)

## Examples using `gkgnet.viz.plot_share_heatmap`

!

[A first look at the bundled data](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/01_basics/plot_01_first_look.html)

A first look at the bundled data
