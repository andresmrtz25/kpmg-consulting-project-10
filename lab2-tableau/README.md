# Lab 2 — Tableau BI Data Visualization

**KPMG Consulting Team 10 | IS 3060 | Fall 2026**  
**Track E: Financial Analytics & Decision Support**  
**Consulting milestone:** Financial Performance Analysis  
**Original Canvas submission:** September 13, 2026, at 11:42 a.m.

## Objective

Our objective was to analyze Wasatch Outfitters Collective (WOC)'s capital investment performance to identify differences in return on investment (ROI), profitability, and maintenance costs across asset types and store locations. The analysis supports the design of a centralized Financial Information System that enables evidence-based capital allocation.

## Data and methodology

We used the course-provided `woc_track_e_finance.csv` dataset, containing 400 unique investment records dated January–December 2025 across Downtown SLC, Park City, and Sandy. The four asset categories are E-Bikes, Guided Tour Vans, High-End Skis, and Store Remodel.

We used Tableau to visualize average ROI by asset type and location, initial cost versus net profit, and total year-to-date revenue versus maintenance costs. We consolidated the three visualizations into an executive dashboard.

## Dashboard

![WOC Capital Investments — What Is Actually Working?](dashboard.png)

## Repository artifacts

| Artifact | Description |
| --- | --- |
| [Packaged Tableau workbook](Part2_WOC_Dashboard%20%28Packaged%20Workbook%29.twbx) | Our original Tableau workbook containing the financial visualizations and consolidated dashboard. |
| [Executive dashboard](dashboard.png) | Consolidated view of the three financial visualizations. |
| [Average ROI by asset type and location](roi-by-asset-and-location.png) | Compares average investment returns across assets and stores. |
| [Initial cost vs. net profit](initial-cost-vs-net-profit.png) | Examines the relationship between acquisition cost and investment profitability. |
| [Revenue vs. maintenance cost by location](revenue-vs-maintenance-by-location.png) | Compares location-level revenue and maintenance expenses. |

To explore our original analysis, download the packaged `.twbx` workbook and open it in Tableau Desktop or Tableau Reader. The static images above provide a convenient preview directly in GitHub.

## Key findings

- **Returns vary substantially by location.** High-End Skis in Park City (75.2% average ROI) and E-Bikes in Downtown SLC (35.9%) were the only two of twelve asset-location combinations with positive average ROI. High-End Skis in Downtown SLC recorded -33.2%.
- **Higher acquisition costs do not guarantee greater profitability.** The scatterplot shows substantial variation in net profit for assets with similar initial costs.
- **Store-level financial performance differs.** Park City generated approximately $4.40 million in revenue and $0.48 million in maintenance costs, compared with $4.04 million and $0.50 million in Downtown SLC, and $3.27 million and $0.42 million in Sandy.

## Business implications

WOC should use standardized financial metrics and location-specific reporting when assessing capital investment requests. Historical performance can help managers identify promising investment categories and flag underperforming assets for further review. This is particularly relevant to WOC's planned fourth location, where historical patterns can inform, but not determine, future capital planning.

The dashboard establishes the analytical foundation for our proposed Financial Information System and executive decision-support solution.

## Limitations

- The data represent a single calendar year and do not establish long-term investment performance or forecast future returns.
- Average ROI is the arithmetic mean of individual asset ROI percentages, not a capital-weighted portfolio return.
- Revenue and maintenance comparisons do not account for all operating costs or establish total store profitability.
- The provided dataset does not contain a separate utilization field; the visualizations do not establish why returns differ by location.

## Repository documentation

We originally submitted Lab 2 through Canvas on September 13, 2026, at 11:42 a.m. We organized the original Tableau visualizations and added this documentation during final repository preparation. We verified the numerical findings against the course-provided CSV. We include our original packaged Tableau workbook alongside the visualizations. The source CSV is not provided as a separate repository file; the packaged workbook may contain embedded source data.
