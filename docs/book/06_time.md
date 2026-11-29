# Attention over time

> *Daily attention series are dominated by the weekly news cycle. This chapter shows how to turn counts into shares, remove the weekday profile, detect anomalies robustly and test whether attention to one goal leads attention to another. The case study follows the four nexus goals.*

## Shares, not counts

The bundled window contains on average 203 000 SDG-coded articles per day, but the volume follows a sharp weekly cycle: compared with the weekly mean, Wednesdays carry 19% more articles and Sundays 38% fewer (Figure 6.1). Counts therefore mostly measure the news industry. The quantity of interest is the share of SDG-coded articles that mention a goal, $s_g(t)=n_g(t)/n(t)$, which `timeseries.shares` computes from the `dd` table.

Shares have a weekly rhythm too, because the mix of weekend news differs. The share of water news (SDG 6) is 6–7% higher on Saturdays and Sundays than its weekly mean. `weekday_adjust` divides each series by its mean weekday profile, normalised to one. Figure 6.2 gives the monthly picture for all goals.

<figure id="fig:weekday">
<img src="../_static/figures/fig_weekday.png" />
<figcaption><strong>Figure 6.1.</strong> The weekly cycle of the news. Left: SDG-coded article volume. Right: the share of SDG 6 among them. Both as % deviation from the weekly mean, worldwide, November 2025 – November 2026.</figcaption>
</figure>

<figure id="fig:monthly">
<img src="../_static/figures/fig_monthly_shares.png" />
<figcaption><strong>Figure 6.2.</strong> Monthly share of SDG-coded articles that mention each goal, worldwide. Goals differ in the breadth of their topic sets, so compare each row over time rather than rows with each other.</figcaption>
</figure>

## The nexus over the year

Figure 6.3 shows the weekday-adjusted shares of the four nexus goals. Food (SDG 2) and climate (SDG 13) each appear in roughly a third of SDG-coded articles; water (SDG 6) and energy (SDG 7) in about a sixth. The clearest movement is seasonal: the share of water news rose from 16.3% between November and February to 21.1% in July--August 2026, accompanied by smaller rises in climate action, life below water and life on land (SDG 13–15; Figure 6.2). The figure marks the two UN climate conferences in the window, COP30 in Belém (10–21 November 2025) and COP31 in Antalya (9–20 November 2026) (UNFCCC 2026); neither stands out in the share of SDG 13 at this scale.

<figure id="fig:nexus">
<img src="../_static/figures/fig_nexus_daily.png" />
<figcaption><strong>Figure 6.3.</strong> Weekday-adjusted daily shares (7-day centred mean) of water, food, energy and climate news, worldwide. Shaded: COP30 and COP31.</figcaption>
</figure>

## Robust anomalies

A level shift or a single news event should be detected against the recent past, not the whole series. `timeseries.anomalies` compares each day with the median of the preceding 28 days and scales the deviation by the median absolute deviation (MAD, times 1.4826 for consistency with the standard deviation under normality; (Rousseeuw and Croux 1993)). Days with $|z|\ge 3.5$ are flagged. Applied to the weekday-adjusted SDG 13 share, the method flags 12 days in the window (Figure 6.4); the largest positive anomaly of November falls on 22 November 2026, two days after the scheduled end of COP31. For SDG 2 the strongest anomalies cluster on the first days of January 2026. Anomalies are prompts for reading the underlying articles, not explanations.

<figure id="fig:anomaly">
<img src="../_static/figures/fig_anomaly_sdg13.png" />
<figcaption><strong>Figure 6.4.</strong> Weekday-adjusted daily share of SDG 13 with its 28-day trailing median and the days flagged by the robust z-score.</figcaption>
</figure>

## Does attention to one goal lead another?

If water news systematically preceded climate news, the water share would help to predict the climate share beyond the climate share's own past: a Granger-type relation (Granger 1969). `timeseries.lead_lag` fits, for every ordered pair of goals, autoregressive models of the differenced log shares with and without the lags of the other goal, selects the lag order (1–7 days) by BIC and reports the F test. With many pairs, the p-values are adjusted by the Benjamini--Hochberg procedure (Benjamini and Hochberg 1995).

For the six goals 2, 3, 6, 7, 10 and 13 (30 ordered pairs) the smallest raw p-value was 0.009 (SDG 2 $\rightarrow$ SDG 6), but none of the relations survived the false discovery rate control (all $q\ge 0.14$). At the daily scale the nexus goals move together within the same day rather than one after the other. This negative result is useful: it warns against reading causal chains into co-movement of attention, and it suggests that lead--lag effects, if any, should be sought at other time scales or in specific events.

> **Method summary: attention time series**
>
> 1.  Convert counts to shares of all lens articles in the region.
>
> 2.  Remove the weekday profile multiplicatively; smooth only for display.
>
> 3.  Flag anomalies against a trailing median with a MAD scale.
>
> 4.  Test lead--lag on differenced log shares; select lags by BIC; control the FDR.

Benjamini, Yoav, and Yosef Hochberg. 1995. "Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing." *Journal of the Royal Statistical Society: Series B* 57 (1): 289–300.

Granger, Clive W. J. 1969. "Investigating Causal Relations by Econometric Models and Cross-Spectral Methods." *Econometrica* 37 (3): 424–38. <https://doi.org/10.2307/1912791>.

Rousseeuw, Peter J., and Christophe Croux. 1993. "Alternatives to the Median Absolute Deviation." *Journal of the American Statistical Association* 88 (424): 1273–83. <https://doi.org/10.1080/01621459.1993.10476408>.

UNFCCC. 2026. "UN Climate Change Conference -- Antalya, November 2026 (COP 31)." <https://unfccc.int/cop31>.
