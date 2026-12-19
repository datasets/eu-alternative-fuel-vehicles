The EU has 10 million battery-electric cars and vans on the road, eight times as many as in 2020, and almost half of them are in Germany and France. This dataset has the fleet of alternative-fuel cars and vans (battery electric, plug-in hybrid, hydrogen, LPG and natural gas) and the number of public recharging points for the EU, each member state and Norway, every year since 2008 (recharging points since 2020), from the European Commission's European Alternative Fuels Observatory (EAFO).

## What stands out

- **Ten million battery-electric cars and vans.** The EU fleet grew from 1.2 million in 2020 to 10.2 million by the third quarter of 2026, with another 5.9 million plug-in hybrids. By 2026 battery-electric vehicles had overtaken LPG cars, long the main alternative fuel.
- **Germany and France lead.** Germany has 2.8 million and France 2.1 million; Norway, outside the EU, has 1.1 million.
- **Four times as many public chargers.** Public recharging points in the EU rose from 299,000 in 2021 to 1.2 million in 2026, a fifth of them fast DC chargers. The Netherlands has the most, 252,000.

## Data

- `data/alternative-fuel-fleet.csv`: alternative-fuel passenger cars and vans (categories M1 and N1) on the road, by country, year and fuel, 2008 onward.
- `data/recharging-points.csv`: public AC and DC recharging points by country and year, 2020 onward.

## Caveats

- **2026 is part-year.** The latest year is EAFO's latest quarter (Q3 2026 when retrieved); earlier years are year-end.
- **Fleet, not sales.** These are vehicles registered and on the road; EAFO gives them as counts, not as a share of all cars.
- **Countries' own sources.** EAFO compiles national registration and charging data, so definitions can differ between countries and years; the member states add up exactly to the EU27 total. Poland's LPG and CNG counts drop sharply between 2024 and 2025, which looks like a revision rather than real change.
- **Gaps.** France has no recharging figure for 2020, so the EU27 total for 2020 leaves it out. Where DC points are blank (Cyprus 2020-2022, Malta 2020-2024), the total is the AC count.

## Source and licence

European Commission, [European Alternative Fuels Observatory](https://alternative-fuels-observatory.ec.europa.eu/transport-mode/road), road transport country pages, chart data (data last updated 15 December 2026), retrieved 19 December 2026 and archived in `archive/eafo/`.

Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) under the [European Commission's reuse policy](https://commission.europa.eu/legal-notice_en): credit "European Alternative Fuels Observatory (European Commission)".

Changes made here: the per-country chart files combined into two long tables, fuel codes given plain names, and AC and DC points added up.

## Upkeep

Living: updated monthly. A GitHub Actions workflow re-downloads the EAFO chart files on the 20th of each month (58 small files, slowly, as the site rate-limits), rebuilds `data/`, checks it with the DataPressr data gate and commits any change. EAFO updates its figures each quarter.
