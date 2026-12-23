# Provenance

All from Statistics Denmark (Danmarks Statistik), retrieved 23 December 2026 with `python3 scripts/build.py --archive`. No key or sign-in. www.dst.dk/robots.txt does not bar these addresses; api.statbank.dk has no robots.txt (404).

| File | Address | sha256 |
|---|---|---|
| HISB3.csv | https://api.statbank.dk/v1/data/HISB3/CSV?lang=en&valuePresentation=Code&BEV%C3%86GELSE=*&Tid=* | 022dcf6aff38485d069a7b2fc73eada8c6e6255512759baecb98b39aa9e6e409 |
| BEFOLK2.csv | https://api.statbank.dk/v1/data/BEFOLK2/CSV?lang=en&valuePresentation=Code&K%C3%98N=TOT,1,2&ALDER=TOT&Tid=* | f0145caf814f0b57b1680ec2d8cd5b4f0e62cb4ebadbd9ccf9c98cfe7b215d8a |
| FOD33.csv | https://api.statbank.dk/v1/data/FOD33/CSV?lang=en&valuePresentation=Code&ALDER=TOT1&Tid=* | 3f8bfe67dc88170b4a6daefd37486cf4f3dd85436b2041629ba4e583a05f46c0 |

HISB3 was last updated by the source on 3 July 2026; BEFOLK2 and FOD33 on 12 February 2026.

## Terms

https://www.dst.dk/en/presse/kildeangivelse (read 23 December 2026): "All statistics on Statistikbanken.dk and the website dst.dk can be used free of charge commercially as well as non-commercially. It is, however, required to indicate the source. This corresponds to the license known as Creative Commons, CC 4.0 BY". The page also asks that further processing of the data be stated, and bars use of its logo.

## Source faults found

- HISB3 `UDV` (emigrated) 1955 is 36770. Table 39 of Statistics Denmark's Befolkningens Bevægelser 1960 (https://www.dst.dk/Site/Dst/Udgivelser/GetPubFile.aspx?id=19773&sid=folk1960, printed page 30) gives immigrated 18,734, emigrated 26,770, net loss 8,036. With 26,770 the population change, births, deaths and migration of 1955 balance to within 20 people; with 36,770 they miss by 9,980. The other years of that table match HISB3. We publish 26,770.
- HISB3 `OÆT` (total dissolved marriages) 1952 is 33985, but its three parts add to 23,985. In every other year the parts add up. We publish the parts and leave the total out.
- HISB3 prints 0 for immigration and emigration before 1928: not counted, so blank here.
- HISB3 population (thousands) is 7,200 above BEFOLK2 in 1961 and about 2,000 above in 1966 to 1969. We use BEFOLK2.

## Notes behind the README

- North Schleswig: 163,622 people at the 1 February 1921 census (Statistisk Aarbog 1921, table 1, "Sydlige Jylland", the region with no 1916 or 1911 figure; Jutland's 1,498,479 less its other three regions gives the same, https://www.dst.dk/Site/Dst/Udgivelser/GetPubFile.aspx?id=13476&sid=areal).
- Divorce without separation from 2013: https://www.dst.dk/nyt/18103. The 2019 fall: https://www.dst.dk/nyt/30085 (Statistics Denmark could not say whether the new law caused it). Three-month wait from 1 April 2019 to 1 July 2020, and the agency's own view that it explains a large part of the 2019 fall, with the backlog cleared in 2020: https://familieretshuset.dk/media/sjypjdsw/separation-og-skilsmisse-2021.pdf
- Stillbirth limit, 28 weeks until 2004 and 22 since: https://www.dst.dk/da/Statistik/dokumentation/statistikdokumentation/fertilitetsdatabasen--afsluttet-/indhold
- Greenland and the Faroe Islands left out; same-sex marriage since 15 June 2012: https://www.dst.dk/en/Statistik/dokumentation/documentationofstatistics/the-population (statistical presentation, comparability)
- Same-sex couples in the marriage total: StatBank table VIE7 (329 of 31,223 in 1989).
