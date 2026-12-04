# Lab 3 — Mobile App Using Thunkable

**KPMG Consulting Team 10 | IS 3060 | Fall 2026**  
**Track E: Financial Analytics & Decision Support**  
**Consulting milestone:** Executive Decision Dashboard Prototype  
**Original Canvas submission:** September 18, 2026, at 3:07 a.m.

## Objective

Our objective was to develop a mobile decision-support prototype for Wasatch Outfitters Collective (WOC) that helps store managers evaluate potential capital investments using a consistent financial calculation. The WOC Capital Investment Calculator addresses the absence of a standardized approach to evaluating investment opportunities and supports our recommendation to replace intuition-based capital spending with evidence-based decisions.

## Design and methodology

We developed a two-screen prototype using Thunkable's drag-and-drop interface and block-based logic editor. The Home Screen collects the asset name, initial cost, and estimated annual revenue. The Calculate ROI button leads to the Results Screen, which displays the entered values and estimated ROI. The Back to Calculator button returns the user to the input screen.

The prototype uses the simplified ROI formula specified in the lab:

**Estimated ROI (%) = ((Estimated Annual Revenue − Initial Cost) / Initial Cost) × 100**

For example, our original screenshots show a hypothetical mountain bike investment with an initial cost of $25,000 and estimated annual revenue of $32,500. The calculator displays an estimated ROI of 30%.

## Prototype

[Open the original WOC Capital Investment Calculator project in Thunkable](https://x.thunkable.com/projectPage/6aacf8d428fedbc9bea1919d)

[Existing Thunkable share/copy link](https://x.thunkable.com/copy/a393b2752e1eea8fa906f8e0909b7805)

The screenshots below document the original interface and example calculation without requiring access to Thunkable.

| Home Screen | Results Screen |
| --- | --- |
| <img src="Home%20Screen.png" alt="Calculator with asset name, initial cost, and estimated annual revenue inputs" width="280"> | <img src="Results%20Screen.png" alt="Results screen displaying the mountain bike investment inputs and 30% estimated ROI" width="280"> |
| Enter proposed investment information and select Calculate ROI. | Review the estimated ROI and return to the calculator to evaluate another opportunity. |

## Repository artifacts

| Artifact | Description |
| --- | --- |
| [Thunkable project](https://x.thunkable.com/projectPage/6aacf8d428fedbc9bea1919d) | Original no-code mobile prototype submitted for the WOC consulting project. |
| [Home Screen](Home%20Screen.png) | Original screenshot of the capital investment input interface. |
| [Results Screen](Results%20Screen.png) | Original screenshot of the calculated ROI and investment summary. |

## Business implications

Our Lab 2 Tableau analysis showed that historical investment returns differ substantially by asset type and location. This prototype complements that analysis by demonstrating how store managers could use a standardized calculation to assess prospective investments before submitting capital requests.

The mobile interface makes preliminary investment evaluation more accessible and provides a common starting point for discussions between store managers and the Finance Director. It is a proof of concept for one component of our proposed Financial Information System, rather than a replacement for comprehensive capital budgeting or managerial review.

## Limitations

- The simplified ROI calculation compares estimated annual revenue with initial acquisition cost; it does not account for maintenance, other operating costs, asset useful life, or the time value of money.
- The calculator relies on manually entered estimates, and the example is illustrative rather than a verified WOC investment forecast.
- The prototype does not demonstrate integration with the historical Tableau dataset or location-specific forecasting.
- A production-ready system would require additional financial inputs, validation of estimates and positive initial costs, standardized reporting, and an appropriate investment approval workflow.

## Repository documentation

We originally submitted the Lab 3 WOC prototype through Canvas on September 18, 2026, at 3:07 a.m. Our prototype screenshots and share link were committed to the repository on September 18, 2026. We expanded this README during final repository preparation to document the original prototype's functionality, business value, and limitations while preserving the original artifacts.
