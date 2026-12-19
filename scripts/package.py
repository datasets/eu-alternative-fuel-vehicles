"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
S = lambda name, desc: F(name, "string", desc)
YEAR = F("year", "integer", "Year; the latest year (2026) is EAFO's latest quarter (Q3 2026 at retrieval), earlier years are year-end.")
pkg = {
    "name": "eu-alternative-fuel-vehicles",
    "title": "Electric and Alternative-Fuel Cars and Vans in the EU",
    "description": "The EU has 10 million battery-electric cars and vans on the road, eight times as many as in 2020, and almost half of them are in Germany and France. The fleet of alternative-fuel cars and vans (battery electric, plug-in hybrid, hydrogen, LPG, natural gas) and public recharging points for the EU, each member state and Norway, every year since 2008 (recharging points since 2020), from the European Alternative Fuels Observatory.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "electric cars EU by country", "EV fleet Europe", "battery electric vehicles EU", "plug-in hybrid fleet",
        "charging points EU by country", "public recharging points", "EAFO data", "European Alternative Fuels Observatory",
        "electric vans Europe", "LPG cars EU", "Norway electric cars", "EV adoption Europe",
    ],
    "licenses": [{"name": "CC-BY-4.0", "title": "Creative Commons Attribution 4.0, under the European Commission's reuse policy (Decision 2011/833/EU); credit the European Alternative Fuels Observatory",
                  "path": "https://creativecommons.org/licenses/by/4.0/"}],
    "sources": [{"title": "European Commission, European Alternative Fuels Observatory (EAFO): road transport country pages, chart data", "path": "https://alternative-fuels-observatory.ec.europa.eu/transport-mode/road"},
                {"title": "European Commission legal notice (reuse policy)", "path": "https://commission.europa.eu/legal-notice_en"}],
    "upkeep": {"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 130,
               "gate": {"resources": {"fleet": {"key": ["country", "year", "fuel"], "maxKeyLoss": 0, "minRows": 2000},
                                      "recharging-points": {"key": ["country", "year"], "maxKeyLoss": 0, "minRows": 190}}}},
    "resources": [
        {"path": "data/alternative-fuel-fleet.csv", "name": "fleet", "title": "Alternative-fuel cars and vans on the road (M1+N1), by country, year and fuel",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [S("country", "EU27 (total), a member state, or Norway."), YEAR,
                               F("fuel", "string", "Fuel: Battery electric, Plug-in hybrid, Hydrogen, LPG, CNG (compressed natural gas) or LNG (liquefied natural gas).",
                                 constraints={"enum": ["Battery electric", "Plug-in hybrid", "Hydrogen", "LPG", "CNG", "LNG"]}),
                               F("plug_in", "boolean", "True for battery electric and plug-in hybrid."),
                               F("vehicles", "integer", "Passenger cars and light commercial vehicles (categories M1 and N1) in the fleet.")],
                    "primaryKey": ["country", "year", "fuel"]}},
        {"path": "data/recharging-points.csv", "name": "recharging-points", "title": "Public recharging points by country and year",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [S("country", "EU27 (total), a member state, or Norway."), YEAR,
                               F("ac_points", "integer", "Public AC (normal-power) recharging points."),
                               F("dc_points", "integer", "Public DC (fast) recharging points."),
                               F("total_points", "integer", "AC plus DC (a blank AC or DC count counts as zero). EU27 2020 excludes France, which has no 2020 figure.")],
                    "primaryKey": ["country", "year"]}},
    ],
    "views": [{
        "name": "eu-plug-in-fleet",
        "title": "The EU has 10 million battery-electric cars and vans, eight times as many as in 2020",
        "description": "Battery-electric and plug-in hybrid cars and vans on the road in the EU27, 2010 to Q3 2026 (European Alternative Fuels Observatory).",
        "resourceName": "fleet",
        "specType": "plot",
        "spec": {
            "height": 340, "marginLeft": 55,
            "x": {"tickFormat": "d", "label": None},
            "y": {"grid": True, "label": "Cars and vans on the road", "tickFormat": "~s"},
            "color": {"legend": True, "range": ["#1d4ed8", "#93c5fd"]},
            "marks": [{"type": "line", "x": "year", "y": "vehicles", "stroke": "fuel", "strokeWidth": 2.5,
                       "filter": [{"field": "country", "eq": "EU27"}, {"field": "plug_in", "eq": "true"}, {"field": "year", "gte": 2010}]}],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
