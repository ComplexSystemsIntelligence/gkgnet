"""Backward-compatible names of the version 1.0 plotting helpers.

The figures of the package now live in :mod:`gkgnet.viz`; the four functions of version 1.0 are kept
here as aliases with their original signatures.
"""
from __future__ import annotations

from .viz import plot_goal_network as _plot_goal_network
from .viz import plot_matrix as _plot_matrix
from .viz import plot_relative_attention as _plot_relative_attention
from .viz import plot_share_lines as _plot_share_lines
from .viz import sdg_label

__all__ = ["sdg_label", "share_lines", "matrix_heatmap", "goal_network", "rai_bars"]


def share_lines(share, groups, ax=None, rolling: int = 7, title=None):
    """Alias of :func:`gkgnet.viz.plot_share_lines`."""
    return _plot_share_lines(share, groups, ax=ax, rolling=rolling, title=title)


def matrix_heatmap(M, ax=None, cmap="RdBu_r", vmax=None, title=None, annotate=False, fmt="{:.2f}"):
    """Alias of :func:`gkgnet.viz.plot_matrix` (version 1.0 default colour map)."""
    return _plot_matrix(M, ax=ax, vmax=vmax, cmap=cmap, title=title, annotate=annotate, fmt=fmt)


def goal_network(M, threshold, ax=None, node_size=None, title=None, seed: int = 7):
    """Alias of :func:`gkgnet.viz.plot_goal_network` (``seed`` is kept for compatibility; the layout is circular)."""
    return _plot_goal_network(M, threshold, ax=ax, node_size=node_size, title=title)


def rai_bars(rai, units, ax=None, title=None):
    """Alias of :func:`gkgnet.viz.plot_relative_attention`."""
    return _plot_relative_attention(rai, units, ax=ax, title=title)
