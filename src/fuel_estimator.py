"""Estimasi konsumsi bahan bakar dan biaya operasional per rute kapal."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from route_scheduler import plan_routes, route_length

ROOT = Path(__file__).resolve().parents[1]
FUEL_L_PER_KM = 2.4          # kapal feeder ~1500 GT
FUEL_PRICE_IDR = 14500.0     # MGO per liter


def estimate_fuel(routes, dist, load_factor=0.8):
    out = []
    for i, r in enumerate(routes, start=1):
        km = route_length(r, dist)
        fuel = km * FUEL_L_PER_KM * (0.7 + 0.5 * load_factor)
        out.append({"rute": f"R{i}", "jarak_km": round(km, 1), "bbm_liter": round(fuel, 1),
                    "biaya_bbm_idr": round(fuel * FUEL_PRICE_IDR),
                    "biaya_per_km_idr": round(fuel * FUEL_PRICE_IDR / km)})
    return out


if __name__ == "__main__":
    _, dist, routes = plan_routes()
    for row in estimate_fuel(routes, dist):
        print(row)
