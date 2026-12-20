> Unit x goal matrix of shares s_ug = n_ug / n_u for units with at least min_articles. Output of gkgnet.datasets.monthly(). Months to pool (default: all).

Source: https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.multilayer.profiles.html

# gkgnet.multilayer.profiles

gkgnet.multilayer.profiles(*monthly*, *months=None*, *groups=range(1,18)*, *min_articles=10000*, *units=None*)[[source]](https://complexsystemsintelligence.github.io/gkgnet/_modules/gkgnet/multilayer.html#profiles)

Unit x goal matrix of shares `s_ug=n_ug/n_u` for units with at least `min_articles`.

Parameters:

**monthly**`DataFrame`

Output of [`gkgnet.datasets.monthly()`](https://complexsystemsintelligence.github.io/gkgnet/api/generated/gkgnet.datasets.monthly.html#gkgnet.datasets.monthly).

**months**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), `optional`

Months to pool (default: all).

**min_articles**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Minimum number of lens articles of a unit over the pooled months.

**units**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), `optional`

Restrict to these units.

## Examples using `gkgnet.multilayer.profiles`

!

[Relative attention: which goals does the news about a country emphasise?](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/05_countries/plot_01_relative_attention.html)

Relative attention: which goals does the news about a country emphasise?

!

[Countries with similar news profiles](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/05_countries/plot_02_similar_profiles.html)

Countries with similar news profiles
