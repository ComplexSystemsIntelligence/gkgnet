"""Static visualizations (matplotlib) in the house style of the toolbox family.

Every function returns its Axes (or Figure for multi-panel views) and accepts ``ax=`` where a
single panel is drawn. Goals carry the official SDG colours; structure uses Pannon blue; the
case-study units (HU, V4, EU27, WORLD) have fixed colours.
"""
from ._style import (
                     BRAND,
                     BRAND_SEQ,
                     CATEGORICAL,
                     DIVERGING,
                     GRAY,
                     INK,
                     NAVY,
                     OKABE_ITO,
                     REGION_COLORS,
                     SDG_COLORS,
                     SDG_LINE_COLORS,
                     VERM,
                     despine,
                     finish,
                     sdg_label,
)
from .attention import (
                     plot_anomalies,
                     plot_cross_correlation,
                     plot_lead_lag,
                     plot_share_heatmap,
                     plot_share_lines,
                     plot_weekday_profile,
)
from .countries import plot_layer_overlap, plot_participation, plot_relative_attention, plot_similar_units
from .hypergraphs import plot_higher_order_gain, plot_itemsets, plot_set_sizes
from .interlinks import (
                     plot_contrast,
                     plot_emerging,
                     plot_goal_network,
                     plot_induced_share,
                     plot_lift_comparison,
                     plot_matrix,
)
from .pipeline import plot_column_costs, plot_cost_scenarios, plot_equivalence, plot_lens_breadth
from .topics import plot_confidence, plot_topic_backbone

__all__ = [
    "plot_share_heatmap", "plot_weekday_profile", "plot_share_lines", "plot_anomalies", "plot_lead_lag",
    "plot_cross_correlation", "plot_induced_share", "plot_lift_comparison", "plot_matrix", "plot_goal_network",
    "plot_emerging", "plot_contrast", "plot_relative_attention", "plot_similar_units", "plot_layer_overlap",
    "plot_participation", "plot_set_sizes", "plot_itemsets", "plot_higher_order_gain", "plot_confidence",
    "plot_topic_backbone", "plot_lens_breadth", "plot_column_costs", "plot_cost_scenarios", "plot_equivalence",
    "sdg_label", "finish", "despine", "BRAND", "NAVY", "INK", "GRAY", "VERM", "BRAND_SEQ", "DIVERGING", "OKABE_ITO", "CATEGORICAL", "REGION_COLORS", "SDG_COLORS",
    "SDG_LINE_COLORS",
]
