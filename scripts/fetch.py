"""Download from the European Alternative Fuels Observatory (EAFO) each country's chart CSVs for the
alternative-fuel passenger car and van fleet (M1+N1, by fuel) and public recharging points (AC/DC) into archive/eafo/.

EU27 total, the 27 member states and Norway; two small files each, one request every 3 seconds (the site rate-limits).

    python3 scripts/fetch.py
"""
import pathlib, sys, time, urllib.error, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://alternative-fuels-observatory.ec.europa.eu/sites/default/files/csv/"
SLUGS = ["european-union-eu27", "austria", "belgium", "bulgaria", "croatia", "cyprus", "czech-republic", "denmark", "estonia", "finland",
         "france", "germany", "greece", "hungary", "ireland", "italy", "latvia", "lithuania", "luxembourg", "malta", "netherlands",
         "poland", "portugal", "romania", "slovakia", "slovenia", "spain", "sweden", "norway"]
FILES = {"fleet": "total_number_of_af_passenger_cars_and_vans_m1_n1.csv", "recharging": "recharging_points.csv"}


def get(url):
    for attempt in range(5):
        time.sleep(3)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "datahub.io data bot"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == 4:
                raise SystemExit(f"{url}: HTTP {e.code}")
            time.sleep(30 * (attempt + 1))


def main():
    out = ROOT / "archive" / "eafo"
    out.mkdir(parents=True, exist_ok=True)
    for slug in SLUGS:
        for kind, name in FILES.items():
            if (out / f"{slug}--{kind}.csv").exists() and "--resume" in sys.argv:
                continue
            body = get(BASE + f"{slug}/{name}")
            if not body.startswith(b"YEAR,"):
                raise SystemExit(f"{slug}/{name}: unexpected content")
            (out / f"{slug}--{kind}.csv").write_bytes(body)
    print(len(SLUGS), "countries")


if __name__ == "__main__":
    main()
