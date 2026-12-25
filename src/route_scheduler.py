"""Perencanaan rute dan jadwal mingguan kapal antarpulau (nearest neighbour + 2-opt)."""
from pathlib import Path
import pandas as pd
from sea_graph import load_network, build_graph

ROOT = Path(__file__).resolve().parents[1]


def edge_distance(dist, a, b):
    row = dist[((dist["from"] == a) & (dist["to"] == b)) | ((dist["from"] == b) & (dist["to"] == a))]
    return float(row["distance_km"].iloc[0])


def route_length(order, dist):
    return sum(edge_distance(dist, order[i], order[i + 1]) for i in range(len(order) - 1))


def two_opt(order, dist):
    best = list(order); improved = True
    while improved:
        improved = False
        for i in range(1, len(best) - 1):
            for k in range(i + 1, len(best)):
                cand = best[:i] + best[i:k + 1][::-1] + best[k + 1:]
                if route_length(cand, dist) < route_length(best, dist) - 1e-9:
                    best = cand; improved = True
    return best


def plan_routes(hub="Tanjung Priok", n_routes=2, seed=0):
    ports, dist = load_network()
    names = ports["port"].tolist()
    remaining = [p for p in names if p != hub]
    routes, k = [], 0
    while remaining:
        order, cur = [hub], hub
        while remaining and len(order) < max(3, len(names) // n_routes):
            nxt = min(remaining, key=lambda p: edge_distance(dist, cur, p))
            order.append(nxt); remaining.remove(nxt); cur = nxt
        if not remaining:
            last = order[-1]
            if last != hub:
                pass
        order = two_opt(order, dist)
        routes.append(order)
        k += 1
    return ports, dist, routes


def build_schedule(hub="Tanjung Priok", n_routes=2):
    ports, dist, routes = plan_routes(hub, n_routes)
    lookup = ports.set_index("port")
    rows = []
    for ridx, route in enumerate(routes, start=1):
        for seq, port in enumerate(route, start=1):
            rows.append({"rute": f"R{ridx}", "urutan": seq, "pelabuhan": port,
                         "pulau": lookup.loc[port, "island"],
                         "estimasi_tiba_jam": round(seq * 18.0, 1),
                         "demand_teu": int(lookup.loc[port, "demand_teu"])})
    df = pd.DataFrame(rows)
    out = ROOT / "outputs/jadwal_kapal.csv"; out.parent.mkdir(exist_ok=True)
    df.to_csv(out, index=False)
    info = [{"rute": f"R{i+1}", "tahapan": " -> ".join(r), "jarak_km": round(route_length(r, dist), 1)} for i, r in enumerate(routes)]
    return info, out


if __name__ == "__main__":
    info, out = build_schedule()
    for r in info:
        print(r["rute"], f"({r['jarak_km']} km):", r["tahapan"])
    print("jadwal:", out)
