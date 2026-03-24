"""
Graph Visualization Module
--------------------------
Draws the European cities graph using matplotlib + NetworkX,
with color-coded nodes and edges to show Dijkstra's progress.
"""

import matplotlib.pyplot as plt
import matplotlib
import networkx as nx
import numpy as np

from graph_data import CITY_POSITIONS, CONNECTIONS
from dijkstra import DijkstraStep

# Use non-interactive backend for Streamlit compatibility
matplotlib.use("Agg")

# Color palette
COLORS = {
    "unvisited_node": "#D4D4D8",      # gray
    "visited_node": "#60A5FA",         # blue
    "current_node": "#F59E0B",         # amber
    "start_node": "#22C55E",           # green
    "end_node": "#EF4444",             # red
    "path_node": "#A855F7",            # purple
    "default_edge": "#E4E4E7",         # light gray
    "explored_edge": "#93C5FD",        # light blue
    "path_edge": "#A855F7",            # purple
    "neighbor_edge": "#FCD34D",        # yellow
    "background": "#FAFAFA",           # off-white
    "label_text": "#18181B",           # near-black
}


def build_networkx_graph() -> nx.Graph:
    """Build a NetworkX graph from our data."""
    G = nx.Graph()
    for city, pos in CITY_POSITIONS.items():
        G.add_node(city, pos=pos)
    for city_a, city_b, dist in CONNECTIONS:
        G.add_edge(city_a, city_b, weight=dist)
    return G


def draw_graph(
    step: DijkstraStep | None,
    start: str,
    end: str,
    final_path: list[str] | None = None,
    show_weights: bool = True,
    fig_size: tuple[int, int] = (14, 9),
) -> plt.Figure:
    """
    Draw the graph at a given step of Dijkstra's algorithm.

    Parameters
    ----------
    step : DijkstraStep or None
        Current algorithm state. None draws the base graph.
    start, end : str
        Source and destination cities.
    final_path : list[str] or None
        If provided, highlights the final shortest path.
    show_weights : bool
        Whether to show edge weights on the graph.
    fig_size : tuple
        Figure dimensions.
    """
    G = build_networkx_graph()
    pos = nx.get_node_attributes(G, "pos")

    fig, ax = plt.subplots(1, 1, figsize=fig_size)
    fig.set_facecolor(COLORS["background"])
    ax.set_facecolor(COLORS["background"])

    visited = step.visited if step else set()
    current_node = step.current_node if step else None
    neighbor = step.neighbor if step else None
    distances = step.distances if step else {}

    # --- Determine path edges for highlighting ---
    path_edges = set()
    if final_path and len(final_path) > 1:
        for i in range(len(final_path) - 1):
            path_edges.add((final_path[i], final_path[i + 1]))
            path_edges.add((final_path[i + 1], final_path[i]))

    # --- Determine explored edges ---
    explored_edges = set()
    if step and step.previous:
        for node, prev in step.previous.items():
            if prev is not None and node in visited:
                explored_edges.add((node, prev))
                explored_edges.add((prev, node))

    # --- Draw edges ---
    for u, v, data in G.edges(data=True):
        edge_tuple = (u, v)
        if path_edges and (edge_tuple in path_edges):
            color = COLORS["path_edge"]
            width = 4.0
            alpha = 1.0
        elif neighbor and ((u == current_node and v == neighbor) or (v == current_node and u == neighbor)):
            color = COLORS["neighbor_edge"]
            width = 3.0
            alpha = 0.9
        elif edge_tuple in explored_edges or (v, u) in explored_edges:
            color = COLORS["explored_edge"]
            width = 2.5
            alpha = 0.8
        else:
            color = COLORS["default_edge"]
            width = 1.5
            alpha = 0.5

        nx.draw_networkx_edges(
            G, pos, edgelist=[(u, v)],
            edge_color=color, width=width, alpha=alpha, ax=ax,
        )

    # --- Edge labels (distances) ---
    if show_weights:
        edge_labels = {(u, v): f"{d['weight']}" for u, v, d in G.edges(data=True)}
        nx.draw_networkx_edge_labels(
            G, pos, edge_labels=edge_labels,
            font_size=7, font_color="#71717A", ax=ax,
            bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.7),
        )

    # --- Draw nodes ---
    for node in G.nodes():
        if final_path and node in final_path:
            color = COLORS["path_node"]
            size = 700
        elif node == start:
            color = COLORS["start_node"]
            size = 800
        elif node == end:
            color = COLORS["end_node"]
            size = 800
        elif node == current_node:
            color = COLORS["current_node"]
            size = 750
        elif node in visited:
            color = COLORS["visited_node"]
            size = 600
        else:
            color = COLORS["unvisited_node"]
            size = 500

        nx.draw_networkx_nodes(
            G, pos, nodelist=[node],
            node_color=color, node_size=size,
            edgecolors="#52525B", linewidths=1.5, ax=ax,
        )

    # --- Node labels (city names) ---
    label_pos = {}
    for node, (x, y) in pos.items():
        label_pos[node] = (x, y + 0.8)

    nx.draw_networkx_labels(
        G, label_pos,
        font_size=8, font_weight="bold",
        font_color=COLORS["label_text"], ax=ax,
    )

    # --- Distance labels under nodes ---
    if distances:
        for node in G.nodes():
            x, y = pos[node]
            dist = distances.get(node, float("inf"))
            if dist < float("inf"):
                label = f"{int(dist)} km"
            else:
                label = "∞"
            ax.text(
                x, y - 0.9, label,
                ha="center", va="center", fontsize=7,
                color="#6B7280",
                bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="#D4D4D8", alpha=0.8),
            )

    # --- Title / status ---
    if step:
        ax.set_title(
            step.action,
            fontsize=13, fontweight="bold", color="#18181B", pad=15,
        )
    elif final_path:
        ax.set_title(
            f"Shortest path: {' → '.join(final_path)}",
            fontsize=13, fontweight="bold", color="#7C3AED", pad=15,
        )
    else:
        ax.set_title(
            f"Finding shortest path: {start} → {end}",
            fontsize=13, fontweight="bold", color="#18181B", pad=15,
        )

    # --- Legend ---
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor=COLORS["start_node"], edgecolor="#52525B", label="Start"),
        Patch(facecolor=COLORS["end_node"], edgecolor="#52525B", label="Destination"),
        Patch(facecolor=COLORS["current_node"], edgecolor="#52525B", label="Current node"),
        Patch(facecolor=COLORS["visited_node"], edgecolor="#52525B", label="Visited"),
        Patch(facecolor=COLORS["unvisited_node"], edgecolor="#52525B", label="Unvisited"),
    ]
    if final_path:
        legend_elements.append(
            Patch(facecolor=COLORS["path_node"], edgecolor="#52525B", label="Shortest path")
        )
    ax.legend(
        handles=legend_elements, loc="lower left",
        fontsize=8, framealpha=0.9, edgecolor="#D4D4D8",
    )

    ax.axis("off")
    fig.tight_layout()
    return fig
