# 6 Attention over time

> Daily attention series are dominated by the weekly production cycle of the news. This chapter turns counts into shares, removes the weekday profile, flags anomalies robustly against the recent past and tests whether attention to…

Source: https://complexsystemsintelligence.github.io/gkgnet/book/06-attention-over-time.html

## Chapter 6
Attention over time

Daily attention series are dominated by the weekly production cycle of the news. This chapter turns counts into shares, removes the weekday profile, flags anomalies robustly against the recent past and tests whether attention to one goal leads attention to another. The case study follows the four goals of the water–energy–food–climate nexus through the year: water news grows by almost a third in the summer of 2026, while no goal leads another at the daily scale.

### 6.1 Shares, not counts

The bundled window contains on average 203 000 SDG-coded articles per day, but the volume follows a sharp weekly cycle: compared with the weekly mean, Wednesdays carry 19 % more articles and Sundays 38 % fewer (fig. [6.1], left). Counts therefore measure the news industry first. The quantity of interest is the share of the SDG-coded articles of a region that mention a goal,

| sg(t)=ng(t)n(t), | (6.1) |
|---|---|

which timeseries.shares computes from the daily table. Shares have a weekly rhythm too, because the mix of weekend news differs: the share of water news (SDG 6) is 6–7 % higher on Saturdays and Sundays than its weekly mean (fig. [6.1], right).

```
daily = ds.daily()
total = daily[(daily.region == "WORLD") & (daily.sdg == 0)].set_index("date").n
share = ts.shares(daily, "WORLD")                 # date x goal, share of SDG-coded articles
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
print("volume:", dict(zip(days, (100 * (ts.weekday_profile(total) - 1)).round(1))))
print("SDG 6: ", dict(zip(days, (100 * (ts.weekday_profile(share[6]) - 1)).round(1))))

```

![Figure 6.1](https://complexsystemsintelligence.github.io/gkgnet/book/figures/03_time/plot_01_weekly_rhythm_1.png)

Figure 6.1. The weekly cycle of the news, worldwide, November 2025 – November 2026. Left: SDG-coded article volume; right: the share of SDG 6 among them; both as percentage deviation from the weekly mean. Produced by examples/03_time/plot_01_weekly_rhythm.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/03_time/plot_01_weekly_rhythm.ipynb)[Example `plot_01_weekly_rhythm.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/03_time/plot_01_weekly_rhythm.html)

The weekday profile differs between the goals (fig. [6.2]): water gains most at weekends, while reduced inequalities, decent work and gender equality lose 5–7 %. A common correction for all goals would therefore be wrong. weekday_adjust divides each series by its own mean weekday profile, normalised to mean one,

| s~g(t)=sg(t)wg(dow(t)),wg(d)=s¯g(d)17∑d′s¯g(d′), | (6.2) |
|---|---|

where s¯g(d) is the mean share on weekday d. The level of the series is kept and only the calendar effect is removed; smoothing, if any, is applied afterwards and only for display.

```
adjusted = ts.weekday_adjust(share)
print(dict(zip(days, ts.weekday_profile(adjusted[6]).round(3))))     # flat after adjustment

```

![Figure 6.2](https://complexsystemsintelligence.github.io/gkgnet/book/figures/03_time/plot_01_weekly_rhythm_2.png)

Figure 6.2. Weekday profile of the share of each goal, as percentage deviation from its weekly mean (blue: above, vermilion: below). Produced by examples/03_time/plot_01_weekly_rhythm.py.

### 6.2 The nexus over the year

The water–energy–food nexus describes the interdependence of three resource systems whose management has long been separated [[17], [18]]; with climate it forms the nexus of the case studies. Figure [6.3] shows the weekday-adjusted shares of the four goals. Food (SDG 2) and climate (SDG 13) each appear in roughly a third of SDG-coded articles, water (SDG 6) and energy (SDG 7) in about a sixth. The clearest movement is seasonal: the share of water news rose from 16.3 % between November and February to 21.1 % in July and August 2026, accompanied by smaller rises in climate action, life below water and life on land (fig. [1.3](https://complexsystemsintelligence.github.io/gkgnet/book/01-news-attention-as-a-sustainability.html#monthly-shares-of-the-goals-worldwide)). The figure marks the two UN climate conferences of the window, COP30 in Belém (10–21 November 2025) and COP31 in Antalya (9–20 November 2026) [[19]]; neither stands out in the share of SDG 13 at this scale.

```
share = ts.weekday_adjust(ts.shares(ds.daily(), "WORLD"))
cops = [("2025-11-10", "2025-11-21", "COP30"), ("2026-11-09", "2026-11-20", "COP31")]
viz.plot_share_lines(share, [2, 6, 7, 13], rolling=7, events=cops,
                     title="Nexus goals in the news, weekday-adjusted 7-day mean, worldwide")

```

![Figure 6.3](https://complexsystemsintelligence.github.io/gkgnet/book/figures/03_time/plot_02_nexus_year_1.png)

Figure 6.3. Weekday-adjusted daily shares (7-day centred mean) of water, food, energy and climate news, worldwide. Shaded: COP30 and COP31. Produced by examples/03_time/plot_02_nexus_year.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/03_time/plot_02_nexus_year.ipynb)[Example `plot_02_nexus_year.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/03_time/plot_02_nexus_year.html)

```
month = share.index.to_period("M").astype(str)
winter = share[month.isin(["2025-11", "2025-12", "2026-01", "2026-02"])][6].mean()
summer = share[month.isin(["2026-07", "2026-08"])][6].mean()
print(f"SDG 6 share: {winter:.1%} (Nov-Feb) -> {summer:.1%} (Jul-Aug 2026)")

```

### 6.3 Robust anomalies

A news event or a level shift should be judged against the recent past, not against the whole year, and the judgement must not be distorted by the outliers it looks for. timeseries.anomalies compares each day with the median of the preceding w days and scales the deviation by the median absolute deviation [[20], [21], [22]],

| z(t)=x(t)−mediant−w≤τ<tx(τ)1.4826MADt−w≤τ<tx(τ), | (6.3) |
|---|---|

where the factor 1.4826 makes the MAD equal to the standard deviation for normal data. Days with |z|≥3.5 are flagged (fig. [6.4], algorithm [6.1]). The baseline excludes the day itself, so that a single extreme day cannot hide itself.

![Figure 6.4](https://complexsystemsintelligence.github.io/gkgnet/book/main_web10x.svg)

Figure 6.4. Robust anomaly detection. Each day is compared with the median and the median absolute deviation of the precedingwdays; the day itself is not part of its baseline.

![Algorithm\special {t4ht^+}](https://complexsystemsintelligence.github.io/gkgnet/book/main_web11x.svg)

Applied to the weekday-adjusted SDG 13 share, the method flags 12 days of the window (fig. [6.5]). The largest positive anomaly falls on 22 November 2026 (z=5.0), two days after the scheduled end of COP31; others fall on 10 May, 24–25 June and 5 April 2026. For food (SDG 2) the strongest anomalies cluster around the turn of the year, between 31 December 2025 and 5 January 2026, with the largest on 3 January (z=7.8). Anomalies are prompts for reading the underlying articles, not explanations.

```
a = ts.anomalies(share[13], window=28, threshold=3.5)
flagged = a[a.flag]
print(len(flagged), "flagged days")
print(flagged.sort_values("z", ascending=False).head(5)[["value", "median", "z"]].round(4))

```

![Figure 6.5](https://complexsystemsintelligence.github.io/gkgnet/book/figures/03_time/plot_03_anomalies_1.png)

Figure 6.5. Weekday-adjusted daily share of SDG 13 with its 28-day trailing median and the days flagged by the robust score. Produced by examples/03_time/plot_03_anomalies.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/03_time/plot_03_anomalies.ipynb)[Example `plot_03_anomalies.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/03_time/plot_03_anomalies.html)

The two parameters interact (fig. [6.6]). Short windows have a small MAD and flag more days, among them the first days of every level shift; long windows include the seasonal variation in their MAD and flag only the most extreme days. With a 28-day window, lowering the threshold from 3.5 to 2.5 triples the number of flagged days, from 12 to 38.

![Figure 6.6](https://complexsystemsintelligence.github.io/gkgnet/book/figures/03_time/plot_03_anomalies_2.png)

Figure 6.6. Number of flagged days of the SDG 13 share for combinations of the threshold and of the length of the trailing window. Produced by examples/03_time/plot_03_anomalies.py.

### 6.4 Does attention to one goal lead another?

If water news systematically preceded climate news, the past of the water share would help to predict the climate share beyond the climate share’s own past: a Granger-type relation [[23]]. timeseries.lead_lag fits, for every ordered pair of goals (a,b), two autoregressive models of the differenced log shares y=Δlog⁡s~b and x=Δlog⁡s~a,

| yt=α+∑i=1Lβiyt−i+𝜀tandyt=α+∑i=1Lβiyt−i+∑i=1Lγixt−i+𝜀t, | (6.4) |
|---|---|

selects the lag order L∈{1,…,7}by the BIC of the full model and tests γ1=⋯=γL=0 with an F test. With many pairs, the p-values are adjusted by the Benjamini–Hochberg procedure, which controls the expected share of false discoveries among the rejected hypotheses [[24]] (algorithm [6.2]).

![Algorithm\special {t4ht^+}](https://complexsystemsintelligence.github.io/gkgnet/book/main_web12x.svg)

For the six goals 2, 3, 6, 7, 10 and 13 (30 ordered pairs) the smallest raw p-value was 0.009 (SDG 2 → SDG 6, lag 3), but none of the relations survived the false discovery rate control: all q≥0.14 (fig. [6.7]). The result does not depend on the maximal lag (it is the same for Lmax from 3 to 21), and the cross-correlation of water and climate peaks at lag zero (0.29); its next largest value, at a lag of one week (0.14), is a remnant of the weekly rhythm rather than a lead (fig. [6.8]). At the daily scale the nexus goals move together within the same day rather than one after the other. The negative result is useful: it warns against reading causal chains into the co-movement of attention, and it suggests that lead–lag effects, if any, should be sought at other time scales or around specific events.

```
ll = ts.lead_lag(share, groups=[2, 3, 6, 7, 10, 13], maxlag=7)
print(ll.head(4)[["cause", "effect", "lag", "F", "p", "q"]].round(3))
print("smallest q:", round(ll.q.min(), 3))

```

![Figure 6.7](https://complexsystemsintelligence.github.io/gkgnet/book/figures/03_time/plot_04_lead_lag_1.png)

Figure 6.7. Benjamini–Hochberg adjusted q-values of the Granger-type tests between six goals (row leads column); darker cells mean stronger evidence. Produced by examples/03_time/plot_04_lead_lag.py.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/gh-pages/notebooks/auto_examples/03_time/plot_04_lead_lag.ipynb)[Example `plot_04_lead_lag.py` in the gallery](https://complexsystemsintelligence.github.io/gkgnet/auto_examples/03_time/plot_04_lead_lag.html)

![Figure 6.8](https://complexsystemsintelligence.github.io/gkgnet/book/figures/03_time/plot_04_lead_lag_2.png)

Figure 6.8. Cross-correlation of the differenced log shares of water (SDG 6) and climate (SDG 13), weekday-adjusted; the band is the approximate 95 % range under independence. Produced by examples/03_time/plot_04_lead_lag.py.

In a nutshell: Attention time series

Convert counts to shares of all lens articles in the region; remove each goal’s weekday profile multiplicatively and smooth only for display. Flag anomalies against the median and MAD of a trailing window that excludes the day itself; the window length and the threshold decide whether level shifts count as anomalies. Test lead–lag relations on differenced log shares with BIC-selected lags and control the false discovery rate across pairs. In the bundled data water news rises from 16.3 % to 21.1 % of SDG-coded coverage in the summer of 2026, and no goal leads another at the daily scale. In gkgnet: timeseries.shares, weekday_profile, weekday_adjust, anomalies, granger, lead_lag, bh, cross_correlation.
