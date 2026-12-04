# KPMG Consulting Team 10 — Wasatch Outfitters Collective

**Track E — Finance: Financial Analytics & Decision Support**  
University of Utah · IS 3060 · Fall 2026  
KPMG-Sponsored IS Consulting Challenge

## Executive overview

Our consulting engagement focuses on improving how Wasatch Outfitters Collective (WOC) evaluates capital investments and allocates financial resources across its store locations. We recommend a centralized Financial Information System (FIS) that integrates financial and operational data, standardizes investment evaluation, and gives managers access to consistent, location-specific decision support.

Our work combines historical financial analysis, a mobile investment calculator, financial workflow prototypes, responsible AI testing, and technology sourcing analysis. We bring these concepts together through a functional WOC financial decision-support prototype and a WOC-specific cybersecurity risk register. Together, these deliverables establish a foundation for a practical, phased implementation rather than a production-ready integrated system.

## Client and business problem

WOC is a fictional outdoor recreation and retail company operating in Downtown Salt Lake City, Sandy, and Park City, with a fourth location planned. Its services include gear sales, rentals, repairs, and guided outdoor experiences.

WOC lacks a consistent, data-driven process for evaluating capital investments. Fragmented financial and operational information limits managers' ability to compare asset performance, assess proposed investments, forecast location-specific returns, and allocate limited capital effectively. As a result, major investment decisions can rely too heavily on intuition rather than standardized analysis.

We focus on the following consulting question:

> How should WOC use financial and operational data to evaluate capital investments and forecast location-specific ROI?

Our primary stakeholders are the Finance Director, store managers, executive leadership, and operations managers. They need reliable financial information, comparable investment metrics, and a clear process for reviewing and approving capital requests.

## Key analytical findings

Our [Tableau analysis](lab2-tableau/README.md) uses 400 course-provided investment records from 2025 across three locations and four asset categories.

- Only two of the twelve asset-location combinations had positive average ROI: High-End Skis in Park City (75.2%) and E-Bikes in Downtown SLC (35.9%).
- High-End Skis in Downtown SLC had an average ROI of -33.2%, illustrating why location-specific analysis matters.
- Similar acquisition costs can produce substantially different net profits; higher initial spending does not guarantee higher returns.

![WOC capital investment performance dashboard](lab2-tableau/dashboard.png)

These historical results support standardized capital evaluation and further investigation of location-specific performance. They do not establish future returns, causal relationships, or a capital-weighted portfolio ROI.

## Our proposed solution

We recommend a centralized FIS with the following capabilities:

| Component | Proposed business function |
| --- | --- |
| Centralized financial data | Consolidate asset, location, revenue, acquisition cost, maintenance, and other relevant financial information using consistent definitions. |
| Financial dashboards | Compare historical investment performance across stores and asset categories. |
| Investment evaluation | Standardize proposed investment inputs, evaluate expected cash flows and returns, and support location-specific forecasts once sufficient data are available. |
| Approval workflow | Route capital requests for review, document decisions, and maintain traceability. |
| Responsible AI and governance | Validate inputs and calculations, flag exceptions, restrict unsupported recommendations, and retain human approval of financial decisions. |

Our proposed workflow is to consolidate and validate data, analyze historical performance, evaluate prospective investments, obtain Finance Director and management approval, and monitor actual results against approved assumptions. Forecasting, integration, authentication, and production approval controls remain proposed capabilities.

## Supplemental final consulting deliverables

We developed two additional WOC-specific deliverables during final project preparation in December 2026 to demonstrate how our semester work informs the proposed FIS.

| Deliverable | Purpose and presentation connection |
| --- | --- |
| [WOC Financial Decision-Support Prototype](woc-financial-prototype/README.md) | AI-assisted web application integrating historical ROI benchmarks, standardized ROI, NPV and payback calculations, scenario analysis, input validation, and a simulated Finance review workflow. Includes development documentation and functional testing evidence. Supports Slide 10 (B6). |
| [WOC Cybersecurity Risk Register](woc-risk-governance/WOC_Cybersecurity_Risk_Register.md) | Applies Lab 9 cybersecurity and incident-response principles to our proposed FIS. Assesses four principal risks by likelihood, impact, business consequences, recommended controls, and proposed risk ownership. Supports Slide 9 (B5). |

The prototype demonstrates selected financial and workflow capabilities using historical benchmarks and illustrative investment assumptions. It does not connect to live financial systems or enforce production-level approval permissions. The risk register is a preliminary assessment of proposed system risks, not evidence of actual WOC incidents or implemented controls.

## Repository navigation

The five required lab folders contain our original deliverables and supporting documentation. Select a lab to access its artifacts, methodology, results, and limitations. Our supplemental consulting deliverables are linked separately above.

| Lab and original Canvas submission | Artifacts and contribution to our recommendation |
| --- | --- |
| [Lab 2 — Tableau BI Data Visualization](lab2-tableau/README.md) · Sep 13, 2026, 11:42 a.m. | WOC-specific financial dashboard, workbook reference, and three analytical visualizations. Establishes the historical performance baseline for capital allocation. |
| [Lab 3 — Mobile App Using Thunkable](lab3-mobile-app/README.md) · Sep 18, 2026, 3:07 a.m. | WOC capital investment calculator, project links, and interface screenshots. Demonstrates a consistent preliminary investment evaluation interface. |
| [Lab 7 — Business Process Improvement](lab7-web-app/README.md) · Nov 1, 2026, 11:11 p.m. | Three HTML invoice-tracking prototypes and original process-improvement evidence. Demonstrates standardized intake, duplicate detection, review checkpoints, and workflow traceability. |
| [Lab 8 — AI Social Media Assistant](lab8-ai-social-media-assistant/README.md) · Nov 7, 2026, 3:55 a.m. | Patagonia assistant workflow, knowledge-source inventory, reusable instructions, original testing evidence, and supplemental governance testing. Demonstrates knowledge-based AI, data validation, and human oversight. |
| [Lab 10 — AI Strategy and Outsourcing Decision](lab10-ai-outsourcing/README.md) · Nov 21, 2026, 8:54 p.m. | Decathlon image-classification proof of concept, training and testing evidence, model link, staffing analysis, and scoped outsourcing cost estimate. Supports pilot-based implementation and hybrid sourcing. |

Labs 2 and 3 directly address WOC's capital investment problem. Labs 7, 8, and 10 were developed for other business processes or case organizations; we draw on their transferable design, governance, and implementation principles rather than present them as integrated WOC applications.

## Implementation recommendation

We recommend a phased approach within WOC's six-to-twelve-month planning horizon, subject to budget approval and technical feasibility.

| Phase | Proposed activities |
| --- | --- |
| 1. Establish the data foundation | Inventory financial data sources, define consistent investment metrics, resolve data quality issues, and assign data ownership. |
| 2. Develop and pilot | Pilot dashboards and standardized investment evaluation with Finance and selected store managers. Validate calculations and compare forecasts against actual results when available. |
| 3. Introduce workflow and controls | Implement review and approval procedures, access controls, audit logging, exception handling, and training. Evaluate AI only for defined, validated use cases. |
| 4. Evaluate and expand | Assess accuracy, usability, reporting timeliness, and implementation costs before expanding to other locations. |

We favor a hybrid sourcing strategy: retain ownership of financial data, business rules, approval decisions, and quality assurance internally while selectively outsourcing specialized development and integration. The Lab 10 estimate of $2,760 relates solely to its original outsourced ML engineering scenario and is not a WOC implementation budget.

## Governance and limitations

Our [cybersecurity risk register](woc-risk-governance/WOC_Cybersecurity_Risk_Register.md) identifies four principal risks associated with the proposed FIS:

| Risk | Preliminary likelihood | Impact | Recommended controls |
| --- | --- | --- | --- |
| Unauthorized access | High | High | Role-based access, multifactor authentication, immediate access revocation, and periodic access reviews. |
| Financial data integrity | High | High | Input validation, source reconciliation, separation of submission and approval, and audit trails. |
| Ransomware and system disruption | Medium | High | Protected automated backups, tested recovery procedures, and incident response planning. |
| Third-party and AI data exposure | Medium | High | Vendor assessments, restricted access, confidentiality requirements, and approved AI tools and data-sharing policies. |

We recommend prioritizing unauthorized access and financial data integrity before piloting the FIS, with minimum safeguards for all four risks before introducing live financial data. Our ratings are preliminary qualitative judgments before implementation of the proposed controls, not measured probabilities. Risk owners, control effectiveness, costs, and residual risk require validation with WOC leadership.

Additional limitations and considerations:

- Our Lab 3 calculator uses a simplified revenue-versus-acquisition-cost formula; comprehensive capital budgeting requires operating costs, useful life, cash flows, and the time value of money.
- Our web and AI prototypes demonstrate selected capabilities under limited conditions. They do not establish production reliability, security, integration, or measured operational savings.
- We recommend independent numerical validation, documented data quality checks, role-based access, appropriate security controls, and human review before financial decisions are made.
- WOC-specific implementation costs, forecast accuracy, realized ROI, and operational benefits require further analysis and validation.

## Our team

| Team member | Primary role |
| --- | --- |
| Tristan Cruwys | Data Analyst and Solution Designer |
| Andres Martinez | Technology Builder and Risk & Governance Lead |
| Summer Glick | Project Lead and Presentation Lead |

## Documentation and provenance

We preserve our original semester deliverables and identify their original Canvas submission dates in the corresponding lab documentation. We organized and expanded the repository documentation during final project preparation. Supplemental testing, revised instructions, our WOC financial decision-support prototype, and our WOC cybersecurity risk register are labeled separately from our original submissions. The risk register applies the lessons of Lab 9, which examined a simulated incident at Harborview Home & Garden; it is not an original Lab 9 submission. Submission dates identify our original coursework and do not represent GitHub commit dates.

We developed this repository as part of our academic consulting engagement. WOC is a fictional client, and our recommendations and prototypes do not represent an official KPMG, Patagonia, or Decathlon implementation.
