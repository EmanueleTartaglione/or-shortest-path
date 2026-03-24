"""
Dijkstra's Algorithm — implemented from scratch.
Returns not just the shortest path, but every step of the algorithm
so we can animate the exploration process.
"""

import heapq
from dataclasses import dataclass, field


@dataclass
class DijkstraStep:
    """A snapshot of one step in Dijkstra's algorithm."""
    current_node: str
    neighbor: str | None         # neighbor being evaluated (None when just visiting)
    distances: dict[str, float]  # current best distances to all nodes
    visited: set[str]            # nodes already finalized
    previous: dict[str, str | None]  # predecessor map for path reconstruction
    action: str                  # human-readable description of this step


def dijkstra_with_steps(graph: dict, start: str, end: str) -> tuple[list[str], float, list[DijkstraStep]]:
    """
    Run Dijkstra's algorithm from `start` to `end`.

    Parameters
    ----------
    graph : dict
        Adjacency list: {city: [(neighbor, weight), ...]}
    start : str
        Source node.
    end : str
        Destination node.

    Returns
    -------
    path : list[str]
        Shortest path from start to end (empty if unreachable).
    total_distance : float
        Total distance of the shortest path (inf if unreachable).
    steps : list[DijkstraStep]
        Every step of the algorithm for visualization.
    """
    # Initialize distances
    distances = {node: float("inf") for node in graph}
    distances[start] = 0
    previous: dict[str, str | None] = {node: None for node in graph}
    visited: set[str] = set()
    steps: list[DijkstraStep] = []

    # Priority queue: (distance, node)
    pq = [(0, start)]

    # Record initial state
    steps.append(DijkstraStep(
        current_node=start,
        neighbor=None,
        distances=dict(distances),
        visited=set(visited),
        previous=dict(previous),
        action=f"Start at {start} with distance 0",
    ))

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        # Skip if already visited
        if current_node in visited:
            continue

        # Mark as visited
        visited.add(current_node)

        steps.append(DijkstraStep(
            current_node=current_node,
            neighbor=None,
            distances=dict(distances),
            visited=set(visited),
            previous=dict(previous),
            action=f"Visit {current_node} (distance: {current_dist} km)",
        ))

        # Early exit if we reached the destination
        if current_node == end:
            break

        # Explore neighbors
        for neighbor, weight in graph[current_node]:
            if neighbor in visited:
                continue

            new_dist = current_dist + weight

            if new_dist < distances[neighbor]:
                old_dist = distances[neighbor]
                distances[neighbor] = new_dist
                previous[neighbor] = current_node
                heapq.heappush(pq, (new_dist, neighbor))

                old_str = f"{old_dist} km" if old_dist < float("inf") else "∞"
                steps.append(DijkstraStep(
                    current_node=current_node,
                    neighbor=neighbor,
                    distances=dict(distances),
                    visited=set(visited),
                    previous=dict(previous),
                    action=f"Update {neighbor}: {old_str} → {new_dist} km (via {current_node})",
                ))

    # Reconstruct path
    path = []
    node = end
    while node is not None:
        path.append(node)
        node = previous[node]
    path.reverse()

    # If path doesn't start with start, there's no route
    if path[0] != start:
        return [], float("inf"), steps

    return path, distances[end], steps
