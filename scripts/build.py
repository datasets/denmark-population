"""Build Denmark's population, births, deaths, marriages, divorces and migration for every year since 1901
from Statistics Denmark's StatBank API (api.statbank.dk, no key).

HISB3    summary vital statistics (everything except the two below)
BEFOLK2  population on 1 January, exact counts (HISB3 only gives thousands)
FOD33    total fertility rate, from 1973

Writes data/population.csv. Standard library only. Run: python3 scripts/build.py [--archive]
--archive also saves the three raw answers in archive/.
"""
import csv
import io
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.statbank.dk/v1/data/{}/CSV?lang=en&valuePresentation=Code&{}"
UA = "DataHub (+https://datahub.io)"

# HISB3 movement code -> our column
COUNTS = {
    "LFT": "births", "LFD": "births_boys", "LFP": "births_girls", "FUÆ": "births_outside_marriage",
    "DFT": "stillbirths", "DT": "deaths", "DM": "deaths_men", "DK": "deaths_women",
    "IND": "immigrations", "UDV": "emigrations", "VIT": "marriages", "VIB": "civil_marriages",
    "OSK": "divorces", "OKD": "marriages_ended_by_death_of_wife", "OMD": "marriages_ended_by_death_of_husband",
}
# Rates the source gives per 10,000 people; we show them per 1,000
RATES = {"LEV": "birth_rate", "DØD": "death_rate", "VIE": "marriage_rate"}
HEADER = ["year", "population", "men", "women",
          "births", "births_boys", "births_girls", "birth_rate", "total_fertility_rate",
          "births_outside_marriage", "births_outside_marriage_pct", "stillbirths",
          "deaths", "deaths_men", "deaths_women", "death_rate", "infant_mortality_rate", "natural_change",
          "immigrations", "emigrations", "net_migration",
          "marriages", "marriage_rate", "civil_marriages", "divorces", "divorces_per_100_marriages",
          "marriages_ended_by_death_of_wife", "marriages_ended_by_death_of_husband"]

# StatBank prints 36,770 emigrants for 1955. Statistics Denmark's own printed table (Befolkningens Bevægelser 1960,
# table 39) has 26,770, with a net loss of 8,036, and only that figure fits the change in population. Corrected here;
# if StatBank changes the cell, StatBank's new figure is used.
EMIGRATION_1955 = (36770, 26770)


def fetch(table, query, archive):
    url = API.format(table, urllib.parse.quote(query, safe="=&*,"))
    for attempt in range(8):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            raw = urllib.request.urlopen(req, timeout=120).read()
            break
        except urllib.error.HTTPError:
            raise  # a refusal is an answer, not a dropped line
        except OSError:
            if attempt == 7:
                raise
            time.sleep(4)
    if archive:
        (ROOT / "archive" / f"{table}.csv").write_bytes(raw)
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig")), delimiter=";"))
    assert rows and {"TID", "INDHOLD"} <= set(rows[0]), (table, rows[:1])
    return rows


def main():
    archive = "--archive" in sys.argv
    num = lambda s: None if s.strip() in ("..", "") else int(s)
    his = {(r["BEVÆGELSE"], int(r["TID"])): num(r["INDHOLD"]) for r in fetch("HISB3", "BEVÆGELSE=*&Tid=*", archive)}
    pop = {(r["KØN"], int(r["TID"])): num(r["INDHOLD"])
           for r in fetch("BEFOLK2", "KØN=TOT,1,2&ALDER=TOT&Tid=*", archive)}
    tfr = {int(r["TID"]): float(r["INDHOLD"]) / 1000 for r in fetch("FOD33", "ALDER=TOT1&Tid=*", archive)
           if r["INDHOLD"].strip() != ".."}
    years = sorted({y for _, y in his})
    assert years[0] == 1901 and years == list(range(1901, years[-1] + 1)) and years[-1] >= 2026, years
    assert {c for c, _ in his} >= {*COUNTS, *RATES, "UÆF", "DU1", "M+K", "OÆT"}
    assert min(tfr) == 1973 and all(1 < v < 3 for v in tfr.values())

    out = []
    for y in years:
        h = {c: his.get((c, y)) for c, _ in his}
        r = dict.fromkeys(HEADER)
        r.update(year=y, population=pop[("TOT", y)], men=pop[("1", y)], women=pop[("2", y)])
        assert r["men"] + r["women"] == r["population"], y
        assert abs(r["population"] / 1000 - h["M+K"]) < 8, y  # HISB3 rounds, and differs a little in 1961 and 1966-69
        r.update({name: h[c] for c, name in COUNTS.items()})
        if y < 1928:  # StatBank prints 0 for migration before 1928; it was not counted
            assert not h["IND"] and not h["UDV"], y
            r["immigrations"] = r["emigrations"] = None
        if y == 1955 and r["emigrations"] == EMIGRATION_1955[0]:
            r["emigrations"] = EMIGRATION_1955[1]
        if r["births"] is not None:
            assert r["births"] == r["births_boys"] + r["births_girls"], y
            assert r["deaths"] == r["deaths_men"] + r["deaths_women"], y
            assert r["births_outside_marriage"] < r["births"] and r["divorces"] < r["marriages"], y
            # the published total of ended marriages for 1952 is 10,000 too high, so we publish the three parts only
            parts = h["OKD"] + h["OMD"] + h["OSK"]
            assert h["OÆT"] == parts or y == 1952, y
            r.update({name: h[c] / 10 for c, name in RATES.items()})
            r["total_fertility_rate"] = f"{tfr[y]:.3f}" if y >= 1973 else None
            r["births_outside_marriage_pct"] = h["UÆF"] / 10
            r["infant_mortality_rate"] = h["DU1"]
            r["natural_change"] = r["births"] - r["deaths"]
            r["divorces_per_100_marriages"] = round(r["divorces"] / r["marriages"] * 100, 1)
            if y >= 1928:
                r["net_migration"] = r["immigrations"] - r["emigrations"]
        out.append(r)
    full = [r for r in out if r["births"] is not None]
    assert len(full) >= 125 and [r["year"] for r in full] == years[:len(full)] and len(years) - len(full) <= 1

    with open(ROOT / "data" / "population.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=HEADER, lineterminator="\n")
        w.writeheader()
        w.writerows({k: "" if v is None else v for k, v in r.items()} for r in out)
    print(f"{len(out)} years, {years[0]}-{years[-1]}; births and deaths to {full[-1]['year']}")


if __name__ == "__main__":
    main()
