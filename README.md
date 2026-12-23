Denmark had 73,000 babies in 1901 and 59,000 in 2025, though its population has grown from 2.4 million to 6 million. This dataset gives population, births, deaths, marriages, divorces, infant deaths and migration for every year since 1901.

## What stands out

- **Births peaked in 1946 and hit bottom in 1983.** 96,000 babies were born in 1946, the year after the German occupation ended, and 51,000 in 1983. The birth rate has since gone lower still: 9.6 births per 1,000 people in 2024, against 30 in 1901.
- **Deaths passed births twice**, from 1981 to 1988 and again in 2022 and 2023. The population grew by 33,000 in 2025, and 32,000 of that came from migration.
- **More than half of babies are born outside marriage**: 53% in 2025, up from a low of 7% in 1955 (10% in 1901). The share has been above half every year since 2012.
- **In 1901, 134 of every 1,000 babies died before their first birthday.** In 2025 it was 4.
- **Divorces hit a record 19,600 in 2014, then fell to 10,600 in 2019**, the fewest since 1970. Since July 2013 couples who agree can divorce without separating first; from April 2019 to July 2020 parents of under-18s had to wait three months. The [agency that handles divorces](https://familieretshuset.dk/media/sjypjdsw/separation-og-skilsmisse-2021.pdf) says the wait explains much of the 2019 fall, but [Statistics Denmark](https://www.dst.dk/nyt/30085) said it could not tell, and divorces were already down by more than a third in the three months before the wait began.

## Data

`data/population.csv` has one row per year from 1901. Population is for 1 January; everything else covers the whole year. The 2026 row holds the population only, until that year's births and deaths are published.

Birth, death and marriage rates are Statistics Denmark's own. We calculated births minus deaths, net migration and divorces per 100 marriages.

## Caveats

- **North Schleswig joined Denmark in 1920.** It brought about 164,000 people, so most of the jump of 203,000 between the 1920 and 1921 figures isn't growth. Births, deaths and marriages appear to include it only from 1921.
- **Population comes from the population register since 1971.** Earlier figures are worked out from censuses and rounded to hundreds, and the switch adds about 9,500 people between 1970 and 1971.
- Greenland and the Faroe Islands are not included.
- Migration starts in 1928. Statistics Denmark's table shows 0 for earlier years; we leave them blank.
- We corrected one figure. The online table has 36,770 emigrants for 1955; Statistics Denmark's [printed table](https://www.dst.dk/Site/Dst/Udgivelser/GetPubFile.aspx?id=19773&sid=folk1960) has 26,770, which also fits the change in population.
- Divorces per 100 marriages compares two events in the same year. It isn't the share of marriages that end in divorce.
- Same-sex couples are counted from 1989, as registered partnerships until 2012.
- Stillbirths were counted from 28 weeks of pregnancy until early 2004 and from 22 weeks since.

For neighbours with older records, see [Sweden](https://datahub.io/core/sweden-population) and [Finland](https://datahub.io/core/finland-population), both from 1749.

## Source and licence

Statistics Denmark, StatBank tables [HISB3](https://www.statbank.dk/HISB3) (births, deaths, marriages, divorces, migration), [BEFOLK2](https://www.statbank.dk/BEFOLK2) (population) and [FOD33](https://www.statbank.dk/FOD33) (fertility rate). Statistics Denmark lets anyone reuse its figures, commercially too, with credit, on terms it says [correspond to CC BY 4.0](https://www.dst.dk/en/presse/kildeangivelse).

## Upkeep

Updated annually. Statistics Denmark adds each year's figures in February and sometimes corrects older ones later; a job checks every month, rebuilds the file and publishes it if the checks pass.
