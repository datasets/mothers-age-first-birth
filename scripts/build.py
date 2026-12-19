"""Build the mean age of women at the birth of their first child in European countries from Eurostat dataset
demo_find (fertility indicators, indicator AGEMOTH1), via the dissemination API:
https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/demo_find/A.AGEMOTH1.?format=SDMX-CSV
Writes data/mothers-age-first-birth.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/demo_find/A.AGEMOTH1.?format=SDMX-CSV"
GEO = {
    "EU27_2020": "European Union (27)", "AL": "Albania", "AM": "Armenia", "AT": "Austria", "AZ": "Azerbaijan", "BY": "Belarus", "GE": "Georgia", "LI": "Liechtenstein", "MD": "Moldova", "SM": "San Marino", "UA": "Ukraine", "BA": "Bosnia and Herzegovina",
    "BE": "Belgium", "BG": "Bulgaria", "CH": "Switzerland", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany",
    "DK": "Denmark", "EE": "Estonia", "EL": "Greece", "ES": "Spain", "FI": "Finland", "FR": "France", "HR": "Croatia",
    "HU": "Hungary", "IE": "Ireland", "IS": "Iceland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg",
    "LV": "Latvia", "ME": "Montenegro", "MK": "North Macedonia", "MT": "Malta", "NL": "Netherlands", "NO": "Norway",
    "PL": "Poland", "PT": "Portugal", "RO": "Romania", "RS": "Serbia", "SE": "Sweden", "SI": "Slovenia",
    "SK": "Slovakia", "TR": "Türkiye", "UK": "United Kingdom", "XK": "Kosovo",
}
SKIP = {"EU27_2007", "EU28", "EA20", "EA21", "EFTA", "DE_TOT", "FX"}  # older aggregates; DE_TOT duplicates DE, FX (metropolitan France, 1998-2006) overlaps FR
FLAGS = {"b": "break in series", "e": "estimated", "p": "provisional"}


def main():
    text = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120).read().decode("utf-8-sig")
    rows = []
    for r in csv.DictReader(io.StringIO(text)):
        assert r["indic_de"] == "AGEMOTH1", r
        if r["OBS_VALUE"] == "" or r["geo"] in SKIP:
            continue
        assert r["geo"] in GEO, f"new geography {r['geo']}: add it to GEO"
        assert set(r["OBS_FLAG"]) <= set(FLAGS), f"new flag {r['OBS_FLAG']}: add it to FLAGS"
        rows.append([r["geo"], GEO[r["geo"]], int(r["TIME_PERIOD"]), f"{float(r['OBS_VALUE']):.1f}",
                     "; ".join(FLAGS[c] for c in "bep" if c in r["OBS_FLAG"])])
    order = list(GEO)
    rows.sort(key=lambda r: (order.index(r[0]), r[2]))
    assert len(rows) > 800 and any(r[0] == "EU27_2020" and r[2] >= 2023 for r in rows), len(rows)
    with open(ROOT / "data" / "mothers-age-first-birth.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["geo_code", "country", "year", "mean_age", "notes"])
        w.writerows(rows)
    print(f"{len(rows)} rows, {min(r[2] for r in rows)}-{max(r[2] for r in rows)}")


if __name__ == "__main__":
    main()
