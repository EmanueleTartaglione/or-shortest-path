"""
Dijkstra's Shortest Path Visualizer — Streamlit App
====================================================
Interactive visualization of Dijkstra's algorithm on a
network of major European cities.

Run with: streamlit run app.py
"""

import streamlit as st
import time

from graph_data import CITY_POSITIONS, build_adjacency_list
from dijkstra import dijkstra_with_steps
from visualizer import draw_graph

# --- Page config ---
st.set_page_config(
    page_title="Dijkstra's Shortest Path Visualizer",
    page_icon="🗺️",
    layout="wide",
)

# --- Header ---
st.title("🗺️ Dijkstra's Shortest Path Visualizer")
st.markdown(
    "Explore how **Dijkstra's algorithm** finds the shortest path between "
    "major European cities. Watch the algorithm explore the network step by step."
)

# --- Sidebar controls ---
st.sidebar.header("Settings")

cities = sorted(CITY_POSITIONS.keys())

start_city = st.sidebar.selectbox(
    "🟢 Start city",
    cities,
    index=cities.index("Lisbon"),
)

end_city = st.sidebar.selectbox(
    "🔴 Destination city",
    cities,
    index=cities.index("Stockholm"),
)

if start_city == end_city:
    st.sidebar.error("Start and destination must be different!")
    st.stop()

show_weights = st.sidebar.checkbox("Show edge distances", value=True)

mode = st.sidebar.radio(
    "Visualization mode",
    ["Step-by-step (animated)", "Final result only"],
    index=0,
)

if mode == "Step-by-step (animated)":
    speed = st.sidebar.slider(
        "Animation speed (seconds per step)",
        min_value=0.1,
        max_value=3.0,
        value=0.8,
        step=0.1,
    )

# --- Algorithm explanation in sidebar ---
st.sidebar.divider()
st.sidebar.header("How it works")
st.sidebar.markdown("""
**Dijkstra's algorithm** finds the shortest path in a weighted graph:

1. Set distance to start = 0, all others = ∞
2. Visit the unvisited node with smallest distance
3. Update distances to its neighbors
4. Repeat until destination is reached

**Time complexity:** O((V + E) log V)

**Colors:**
- 🟢 Start node
- 🔴 Destination
- 🟡 Currently exploring
- 🔵 Already visited
- ⚪ Not yet reached
- 🟣 Final shortest path
""")

# --- Run algorithm ---
graph = build_adjacency_list()
path, total_distance, steps = dijkstra_with_steps(graph, start_city, end_city)

# --- Display ---
if mode == "Final result only":
    # Show the final result directly
    st.subheader(f"Shortest path: {start_city} → {end_city}")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Distance", f"{int(total_distance)} km")
    col2.metric("Cities in Path", len(path))
    col3.metric("Algorithm Steps", len(steps))

    st.markdown(f"**Route:** {' → '.join(path)}")

    fig = draw_graph(
        step=steps[-1],
        start=start_city,
        end=end_city,
        final_path=path,
        show_weights=show_weights,
    )
    st.pyplot(fig)

else:
    # Animated step-by-step
    st.subheader(f"Finding shortest path: {start_city} → {end_city}")

    # Progress bar
    progress_bar = st.progress(0)
    status_text = st.empty()

    # Step counter and info
    info_col1, info_col2 = st.columns(2)
    step_counter = info_col1.empty()
    current_info = info_col2.empty()

    # Main graph display
    graph_placeholder = st.empty()

    # Algorithm log
    with st.expander("Algorithm Log", expanded=False):
        log_placeholder = st.empty()

    if st.sidebar.button("▶️ Run Algorithm", type="primary", use_container_width=True):
        log_entries = []

        for i, step in enumerate(steps):
            progress = (i + 1) / len(steps)
            progress_bar.progress(progress)
            status_text.markdown(f"**Step {i + 1}/{len(steps)}:** {step.action}")
            step_counter.metric("Step", f"{i + 1} / {len(steps)}")
            current_info.metric("Nodes Visited", f"{len(step.visited)} / {len(CITY_POSITIONS)}")

            # Draw current state
            is_last = i == len(steps) - 1
            fig = draw_graph(
                step=step,
                start=start_city,
                end=end_city,
                final_path=path if is_last else None,
                show_weights=show_weights,
            )
            graph_placeholder.pyplot(fig)

            # Update log
            log_entries.append(f"**Step {i + 1}:** {step.action}")
            log_placeholder.markdown("\n\n".join(log_entries))

            time.sleep(speed)

        # Final result
        status_text.markdown(f"**✅ Done!** Shortest path found: **{int(total_distance)} km**")
        st.balloons()

        # Show path details
        st.divider()
        st.subheader("Results")

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Distance", f"{int(total_distance)} km")
        col2.metric("Cities in Path", len(path))
        col3.metric("Algorithm Steps", len(steps))

        st.markdown(f"### Route: {' → '.join(path)}")

        # Path breakdown
        st.markdown("#### Path Breakdown")
        for i in range(len(path) - 1):
            city_a = path[i]
            city_b = path[i + 1]
            # Find distance for this segment
            for neighbor, dist in graph[city_a]:
                if neighbor == city_b:
                    st.markdown(f"- **{city_a}** → **{city_b}**: {dist} km")
                    break

    else:
        # Show base graph before running
        fig = draw_graph(
            step=None,
            start=start_city,
            end=end_city,
            show_weights=show_weights,
        )
        graph_placeholder.pyplot(fig)
        st.info("👆 Click **Run Algorithm** in the sidebar to start the visualization.")
