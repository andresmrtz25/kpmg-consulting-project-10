# WOC Capital Investment Decision Support

**KPMG Consulting Team 10 · IS 3060 · Track E — Financial Analytics & Decision Support**  
**Supplemental final consulting prototype · December 2026**

## Executive overview

We developed an AI-assisted, browser-based proof of concept to demonstrate how our proposed Financial Information System could standardize capital investment evaluation for Wasatch Outfitters Collective (WOC). Our application connects historical investment context with prospective cash-flow analysis and a simulated Finance review workflow. We designed it for store managers and the Finance Director, not for automatic allocation of capital.

[Open the application (index.html)](index.html) — download and open in a modern browser, or navigate to its GitHub Pages URL after deployment. The application is self-contained and requires no account, API key, package installation or external JavaScript library. GitHub's source-file view displays code; use the downloaded HTML or GitHub Pages to run it.

## What we built

| Feature | Business purpose |
| --- | --- |
| Standardized investment inputs | Record location, asset category, acquisition cost, annual revenue and cash costs, useful life, discount rate and scenario sensitivity. |
| Historical context | Display the unweighted mean of reported 2025 ROI and sample count for the selected location and asset type. |
| Financial evaluation | Calculate annual net cash flow, lifetime simple ROI, NPV and simple payback using deterministic JavaScript. |
| Scenario comparison | Compare base, pessimistic and optimistic revenue assumptions with fixed operating costs. |
| Input validation | Block missing or out-of-range values, zero investment costs and fractional useful lives. Hide stale results after changes until recalculated. |
| Simulated review workflow | Submit requests, block exact duplicate active proposals, return or approve requests in a simulated queue, and export a session activity log. |

![Base case demonstration](screenshots/01-base-case.png)

## Historical data and assumptions

We used the original course-provided WOC finance CSV (`woc_track_e_finance (1).csv`) from Lab 2: 400 records with 400 unique investment IDs and no missing fields. We grouped by `Location` and `Asset_Type`, calculated the arithmetic mean of `ROI_Percent`, and counted observations. The application embeds only the resulting twelve aggregate pairs, not individual investment records. See [Historical aggregates](historical-aggregates.csv) and our [Lab 2 dashboard documentation](../lab2-tableau/README.md). The script [generate_history.py](generate_history.py) reproduces these aggregates from the original course CSV if available. Historical ROI is based on reported YTD measures, not a lifetime forward cash-flow return; it is not directly comparable to the prospective ROI or a forecast. Public sharing of course-derived aggregates remains subject to course permissions.

Our default demonstration assumes an illustrative $25,000 investment in High-End Skis in Park City, $15,000 annual revenue, $5,000 annual cash operating costs, five years of useful life, 10% discount rate and ±20% revenue scenarios. These are synthetic inputs, not actual WOC projections or a recommendation to purchase skis. We assume constant annual year-end cash flows and fixed cash operating costs, with no taxes, depreciation, working capital, residual value, inflation or financing.

| Scenario | Annual net cash flow | Lifetime simple ROI | NPV (rounded to cents) | Simple payback |
| --- | ---: | ---: | ---: | ---: |
| Pessimistic | $7,000 | 40.0% | $1,535.51 | 3.57 years |
| Base | $10,000 | 100.0% | $12,907.87 | 2.50 years |
| Optimistic | $13,000 | 160.0% | $24,280.23 | 1.92 years |

The application displays dollars rounded to whole dollars and retains full calculation precision in the export. Lifetime ROI = (annual net cash flow × useful life − initial investment) / initial investment × 100. NPV discounts each year-end cash flow and subtracts the initial outflow. Payback is shown only when positive annual cash flows recover the initial cost within the asset life. We do not use AI to generate numerical estimates or approve requests.

## How this builds on our semester work

- [Lab 2 — Tableau](../lab2-tableau/README.md): historical asset/location benchmarks establish context for investment evaluation.
- [Lab 3 — Thunkable](../lab3-mobile-app/README.md): our simplified ROI calculator provides the starting point for a richer cash-flow model.
- [Lab 7 — Web application](../lab7-web-app/README.md): structured intake, validation and review status inspire our proposed capital-request workflow.
- [Lab 8 — AI Social Media Assistant](../lab8-ai-social-media-assistant/README.md): our supplemental testing informs deterministic verification, clear limitations and human decision ownership.
- [Lab 10 — AI and outsourcing](../lab10-ai-outsourcing/README.md): we apply pilot testing and hybrid sourcing principles. We retain our original Teachable Machine deliverable separately; this web application is not our original Lab 10 submission.

## Development and verification evidence

| Artifact | Purpose |
| --- | --- |
| [Application](index.html) | Functional self-contained HTML/CSS/JavaScript prototype. |
| [Prompt and iteration log](PROMPT_LOG.md) | Actual user requests, agreed design context and observed implementation changes. |
| [Testing documentation](TESTING.md) | Reproducible test procedure, observed defect and correction, and limitations. |
| [Browser test script](test_prototype.py) | Playwright test cases, including independent Decimal-based NPV verification. |
| [Test results](test-results.txt) | Output from the successful final browser test run. |
| [Base case](screenshots/01-base-case.png) | Browser screenshot showing financial evaluation. |
| [Invalid input](screenshots/02-invalid-input.png) | Browser screenshot showing blocked zero-cost proposal. |
| [Review workflow](screenshots/03-review-workflow.png) | Browser screenshot showing simulated return, approval and activity. |

## Recorded demonstration plan (Slide 10)

1. Open the hosted page and identify it as a supplemental WOC prototype.
2. Show the default Park City ski scenario and historical ROI context. Select pessimistic and compare NPV to the base case.
3. Change initial investment to zero and evaluate; show the blocked request. Reset the example.
4. Submit the valid proposal and show Pending review. Demonstrate a simulated Finance action, explaining that real approvals require authenticated roles.
5. Refer to our actual AI-assisted development log and the reset-button bug we corrected through testing. Explain that no live ERP connection or production approval is implemented.

## Governance and limitations

We retain human oversight: no scenario is an investment decision. This is a static, client-side academic proof of concept. It contains no live AI service, database, ERP integration, forecasting model, authentication, role enforcement, persistent storage or secure audit trail. Review records exist only in the current page session and are lost on refresh unless exported. All buttons are available to the demo operator. Exact duplicate detection is limited to identical submitted input values in that session, not real duplicate asset requests. Positive NPV is only a signal under entered assumptions. Production adoption requires approved financial data, independently tested calculations, role-based permissions, durable records, security and privacy review, and a controlled pilot.

## Provenance

We developed this supplemental prototype with ChatGPT during final consulting presentation preparation on December 4, 2026, to demonstrate how the original labs could inform a WOC-specific decision-support application. We preserve the original coursework, original submission dates and original GitHub history separately. We document AI-assisted creation and automated test results without representing them as November work or production deployment. This is an academic consulting demonstration for a fictional client, not an official KPMG implementation.
