# Lab 2 — Tableau BI Data Visualization

**KPMG Consulting Team 10 | IS 3060 | Fall 2026**  
**Track E: Financial Analytics & Decision Support**  
**Consulting milestone:** Financial Performance Analysis

## Objective

Analyze Wasatch Outfitters Collective (WOC)'s capital investment performance to identify differences in return on investment (ROI), profitability, and maintenance costs across asset types and store locations. The analysis supports the design of a centralized Financial Information System that enables evidence-based capital allocation.

## Data and methodology

The analysis uses the course-provided `woc_track_e_finance.csv` dataset, containing 400 unique investment records dated January–December 2025 across Downtown SLC, Park City, and Sandy. The four asset categories are E-Bikes, Guided Tour Vans, High-End Skis, and Store Remodel.

Tableau was used to visualize average ROI by asset type and location, initial cost versus net profit, and total year-to-date revenue versus maintenance costs. The three visualizations were consolidated into an executive dashboard.

## Dashboard

![WOC Capital Investments — What Is Actually Working?](dashboard.png)

## Repository artifacts

| Artifact | Description |
| --- | --- |
| [Executive dashboard](dashboard.png) | Consolidated view of the three financial visualizations. |
| [Average ROI by asset type and location](roi-by-asset-and-location.png) | Compares average investment returns across assets and stores. |
| [Initial cost vs. net profit](initial-cost-vs-net-profit.png) | Examines the relationship between acquisition cost and investment profitability. |
| [Revenue vs. maintenance cost by location](revenue-vs-maintenance-by-location.png) | Compares location-level revenue and maintenance expenses. |

## Key findings

- **Returns vary substantially by location.** High-End Skis in Park City (75.2% average ROI) and E-Bikes in Downtown SLC (35.9%) were the only two of twelve asset-location combinations with positive average ROI. High-End Skis in Downtown SLC recorded -33.2%.
- **Higher acquisition costs do not guarantee greater profitability.** The scatterplot shows substantial variation in net profit for assets with similar initial costs.
- **Store-level financial performance differs.** Park City generated approximately $4.40 million in revenue and $0.48 million in maintenance costs, compared with $4.04 million and $0.50 million in Downtown SLC, and $3.27 million and $0.42 million in Sandy.

## Business implications

WOC should use standardized financial metrics and location-specific reporting when assessing capital investment requests. Historical performance can help managers identify promising investment categories and flag underperforming assets for further review. This is particularly relevant to WOC's planned fourth location, where historical patterns can inform, but not determine, future capital planning.

The dashboard establishes the analytical foundation for the team's proposed Financial Information System and executive decision-support solution.

## Limitations

- The data represent a single calendar year and do not establish long-term investment performance or forecast future returns.
- Average ROI is the arithmetic mean of individual asset ROI percentages, not a capital-weighted portfolio return.
- Revenue and maintenance comparisons do not account for all operating costs or establish total store profitability.
- The provided dataset does not contain a separate utilization field; the visualizations do not establish why returns differ by location.
- The repository includes static dashboard and chart images. An interactive Tableau workbook or published dashboard link was not provided for this repository preparation.

## Repository preparation

The four images preserve the original Tableau visual evidence supplied for the final submission. The explanatory documentation was prepared during final repository organization; the original lab completion date has not been independently verified. The numerical findings were checked against the course-provided CSV. The source CSV is not included in this public repository package pending confirmation that redistribution is permitted.
