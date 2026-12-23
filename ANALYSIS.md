# Methods and validation

[Dashboard overview](README.md) · [CFPB data source](https://www.consumerfinance.gov/data-research/consumer-complaints/)

## Scope

The compressed [processed CSV](Financial_Pulse_Banking.csv.gz) contains one row per distinct complaint ID. It includes the two product categories shown in the dashboard, received from January 1, 2025 through December 20, 2026 inclusive. December is partial. The snapshot excludes complaint narratives. Current CFPB downloads can differ as companies respond and records change.

The preparation step derives Month from Date received, assigns missing states to Unknown and encodes the response fields as binary indicators. Comparison Period separates January–September from October–December. To use the data in Tableau, decompress the file to Financial_Pulse_Banking.csv.

## KPI definitions

| Measure | Calculation | National result |
|---|---|---:|
| Total complaints | Distinct complaint IDs | 361,731 |
| Complaint growth | (143,202 − 131,963) / 131,963 for January–September 2026 vs. 2025 | +8.52% |
| Timely response rate | 359,008 timely responses / 361,731 complaints | 99.25% |
| Monetary relief rate | 46,647 closed with monetary relief / 349,684 closed complaints | 13.34% |
| Pending complaints | Company response is In progress | 11,607 |

The three closed response categories are explanation (266,903), monetary relief (46,647) and non-monetary relief (36,134). Another 440 complaints have the response status Untimely response. Counting every row with Closed = 0 as pending would overstate the backlog by 440. Timeliness uses the separate Timely flag.

## Reading the charts

- **Monthly comparison** pairs the same calendar months on a synchronized axis. The matched nine-month period avoids comparing incomplete December data. The January decline offsets part of the February–September increase.
- **State map** relates State to State Code in US_State_Hex_Grid.csv. Average Hex X and Hex Y place the custom shape for each state and D.C. The grid matches 357,692 complaints. The other 4,039 remain in the national totals. State counts depend on population and customer exposure.
- **Company heatmap** ranks companies by combined complaint volume across both products. The top ten account for 220,224 complaints. Relief rates use the closed cases within each cell.
- **Resolution bars** divide each outcome by closed cases for that product, with 168,463 checking or savings cases and 181,221 credit card cases.
- **Pareto chart** sorts 21 issue categories by descending count. The running sum first exceeds 80% at category nine, with 291,784 of 361,731 complaints (80.66%). Category names are shortened for display.

## Reproduce the results

Run the following from the repository root with Python 3.9 or later. The script reads the compressed snapshot directly using the standard library.

```sh
python validate.py
```

The checks validate the supplied snapshot and the published measures. They do not reconstruct the original data download or test Tableau interactions.
