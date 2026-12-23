# Banking Complaint Intelligence

[Explore the interactive Tableau dashboard](https://public.tableau.com/app/profile/priya.mihir.kachhia/viz/BankingComplaintIntelligence/BankingComplaintIntelligence) · [Download Tableau Workbook](https://github.com/priyakachhia/banking-complaint-intelligence/raw/refs/heads/main/Banking_Complaint_Intelligence.twbx) · [Methods and Validation](ANALYSIS.md)

**Why did complaint volume rise when January was down by 10,008 complaints?** From February through September 2026, complaints increased in every month compared with 2025. Those eight increases added 21,247 complaints, bringing the January–September total to 143,202, up **8.52%** from 131,963.

This Tableau project examines 361,731 complaints about credit cards and checking or savings accounts in the [CFPB Consumer Complaint Database](https://www.consumerfinance.gov/data-research/consumer-complaints/). The snapshot covers January 1, 2025 through December 20, 2026. Only the growth comparison and monthly chart use January–September of each year.

[![Banking Complaint Intelligence dashboard with monthly comparisons, state map, company heatmap, resolution outcomes and issue concentration](dashboard.webp)](https://public.tableau.com/app/profile/priya.mihir.kachhia/viz/BankingComplaintIntelligence/BankingComplaintIntelligence)

## Where to focus

- **Complaint volume.** Account management and purchase disputes together accounted for 150,508 complaints (41.61%). These are the first two categories I would investigate for recurring service issues.
- **Resolution outcomes.** Among closed complaints, 15.2% of credit card complaints received non-monetary relief, compared with 5.1% for checking or savings accounts.
- **Company comparisons.** The heatmap shows complaint counts in each cell. Color represents the share of closed complaints receiving monetary relief. Customer counts and exposure by company are unavailable, so these figures cannot establish which company has the highest complaint risk.

## Explore the dashboard

Select a state to update the five KPI cards. The comparison charts retain national figures. Clear the selection to restore the national totals. Hover over a company and product to compare response timeliness, monetary relief and pending complaints.

The [analysis notes](ANALYSIS.md) explain how to reproduce the figures using the included snapshot and Python. The repository also includes the [state grid](US_State_Hex_Grid.csv) and [hexagon shape](State_Hexagon.png) used in Tableau.

**Created by Priya Mihir Kachhia**
