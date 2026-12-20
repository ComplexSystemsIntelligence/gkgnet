> Grouped bars of the relative attention index on a log2 scale. Unit x goal table of gkgnet.multilayer.relative_attention(). Units to compare (bars in this order).

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.viz.plot_relative_attention.html

# gkgnet.viz.plot_relative_attention

gkgnet.viz.plot_relative_attention(*R*, *units*, *ax=None*, *colors=None*, *title=None*, *groups=None*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/viz/countries.html#plot_relative_attention)

Grouped bars of the relative attention index on a log2 scale.

Parameters:

**R**`DataFrame`

Unit x goal table of [`gkgnet.multilayer.relative_attention()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.relative_attention.html#gkgnet.multilayer.relative_attention).

**units**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Units to compare (bars in this order).

**colors**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), `optional`

Unit -> colour; defaults to the case-study colours.

Returns:

[`matplotlib.axes.Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes)

## Examples using `gkgnet.viz.plot_relative_attention`

!

[Relative attention: which goals does the news about a country emphasise?](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/05_countries/plot_01_relative_attention.html)

Relative attention: which goals does the news about a country emphasise?
