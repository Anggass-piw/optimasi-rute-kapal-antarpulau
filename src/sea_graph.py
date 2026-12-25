"""Graf laut antar-pelabuhan dan pencarian jalur terpendek."""
from pathlib import Path
import networkx as nx
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def load_network():
    ports = pd.read_csv(ROOT / "data/ports.csv")
    dist = pd.read_csv(ROOT / "data/sea_distances.csv")
    return ports, dist


def build_graph(ports=None, dist=None):
    if ports is None or dist is None:
        ports, dist = load_network()
    G = nx.Graph()
    for _, r in ports.iterrows():
        G.add_node(r["port"], lat=r["lat"], lon=r["lon"], island=r["island"], demand_teu=r["demand_teu"])
    for _, r in dist.iterrows():
        G.add_edge(r["from"], r["to"], weight=float(r["distance_km"]))
    return G


def shortest_paths(G, source):
    return nx.single_source_dijkstra_path_length(G, source, weight="weight")


if __name__ == "__main__":
    port_df, dist_df = load_network()
    G = build_graph(port_df, dist_df)
    print("pelabuhan:", G.number_of_nodes(), "| jalur laut:", G.number_of_edges())
    lens = shortest_paths(G, "Tanjung Priok")
    print("jarak terpendek dari Tanjung Priok ke Makassar (km):", round(lens["Makassar"], 1))
