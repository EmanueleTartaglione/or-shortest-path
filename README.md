# Dijkstra's Shortest Path Visualizer

An interactive visualization of **Dijkstra's algorithm** applied to a network of 18 major European cities. Built with Python, this project demonstrates core concepts in **Operational Research** and **network optimization**.

## Features

- **Custom Dijkstra implementation** — algorithm coded from scratch (not a library call) with full step tracking
- **Step-by-step animation** — watch the algorithm explore the graph in real time
- **Interactive UI** — select any start/destination pair from 18 European cities
- **Visual graph** — color-coded nodes and edges showing visited, current, and shortest-path states
- **Algorithm log** — detailed record of every step the algorithm takes

## Tech Stack

| Component | Technology |
|---|---|
| Algorithm | Custom Dijkstra with priority queue (`heapq`) |
| Graph modeling | NetworkX |
| Visualization | Matplotlib |
| Interface | Streamlit |

## Project Structure

```
Shortest-Path-Visualizer/
├── app.py           # Streamlit web app (entry point)
├── dijkstra.py      # Dijkstra's algorithm with step-by-step recording
├── graph_data.py    # European cities graph (nodes, edges, coordinates)
├── visualizer.py    # Graph drawing and visualization logic
├── requirements.txt # Python dependencies
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10+

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd Shortest-Path-Visualizer

# Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Run the App

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

## How Dijkstra's Algorithm Works

1. **Initialize**: Set the distance to the source node as 0 and all others as infinity (∞)
2. **Select**: Pick the unvisited node with the smallest known distance
3. **Explore**: For each neighbor, calculate the distance through the current node. If it's shorter than the known distance, update it
4. **Mark visited**: The current node is now finalized — its shortest distance is known
5. **Repeat** until the destination is reached

**Time complexity**: O((V + E) log V) using a binary heap

## Cities Included

Lisbon, Madrid, Barcelona, Paris, London, Brussels, Amsterdam, Berlin, Prague, Vienna, Zurich, Milan, Rome, Munich, Warsaw, Budapest, Copenhagen, Stockholm

## Screenshots

Run the app and try routes like:
- **Lisbon → Stockholm** (longest, most interesting exploration)
- **Paris → Rome** (medium, through the Alps)
- **Berlin → Vienna** (short, through Prague)

## License

MIT
