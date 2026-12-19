"""Build data/alternative-fuel-fleet.csv (cars and vans by fuel, one row per country, year and fuel) and
data/recharging-points.csv (public AC and DC points, one row per country and year) from the EAFO chart CSVs.

    python3 scripts/build.py
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FUELS = {"BEV": "Battery electric", "PHEV": "Plug-in hybrid", "H2": "Hydrogen", "LPG": "LPG", "CNG": "CNG", "LNG": "LNG"}
NAMES = {"european-union-eu27": "EU27", "czech-republic": "Czechia"}


def country(slug):
    return NAMES.get(slug, slug.replace("-", " ").title())


def rows(path, header):
    r = list(csv.reader(open(path, encoding="utf-8-sig")))
    if r[0] != header:
        raise SystemExit(f"{path.name}: unexpected header {r[0]}")
    return r[1:]


def num(s):
    return int(float(s)) if s.strip() else ""


def main():
    src = ROOT / "archive" / "eafo"
    slugs = sorted({p.name.split("--")[0] for p in src.glob("*--fleet.csv")}, key=lambda s: (s != "european-union-eu27", country(s)))
    if len(slugs) < 29:
        raise SystemExit(f"only {len(slugs)} countries")
    fleet, points = [], []
    for s in slugs:
        for r in rows(src / f"{s}--fleet.csv", ["YEAR"] + list(FUELS)):
            for code, v in zip(FUELS, r[1:]):
                if v.strip():
                    fleet.append({"country": country(s), "year": int(r[0]), "fuel": FUELS[code], "plug_in": "true" if code in ("BEV", "PHEV") else "false", "vehicles": num(v)})
        for r in rows(src / f"{s}--recharging.csv", ["YEAR", "AC", "DC"]):
            ac, dc = num(r[1]), num(r[2])
            points.append({"country": country(s), "year": int(r[0]), "ac_points": ac, "dc_points": dc,
                           "total_points": (ac or 0) + (dc or 0) if ac != "" or dc != "" else ""})
    (ROOT / "data").mkdir(exist_ok=True)
    for name, data in (("alternative-fuel-fleet.csv", fleet), ("recharging-points.csv", points)):
        with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(data[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(data)
    print(len(slugs), "countries;", len(fleet), "fleet rows;", len(points), "recharging rows")


if __name__ == "__main__":
    main()
