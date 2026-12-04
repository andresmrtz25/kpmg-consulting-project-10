# AI-assisted development — prompt and iteration log

**December 4, 2026 · Supplemental WOC consulting prototype**

We used ChatGPT to develop a functional proof of concept for our proposed Financial Information System. The development process was informed by our collaborative efforts as a consulting team, original coursework, business requirements, presentation rubric, and feedback throughout the project.

Given the collaborative nature of our engagement and the different inputs, discussions, and feedback that informed the development process, we consolidated these contributions into structured design prompts rather than reproducing individual conversations verbatim. The reconstructed prompts below provide a clearer and more cohesive representation of our requirements, design considerations, and iterative improvements. They are written retrospectively in our consulting voice and do not represent separate verbatim user submissions.

ChatGPT supported the technical implementation, code generation, and automated testing. The actual development outcomes, identified defects, corrective actions, and testing results are documented separately to maintain transparency and traceability throughout our AI-assisted development process.

## Iteration 1 — Define the business problem and prototype scope

**Development prompt**

> Our consulting engagement focuses on improving how Wasatch Outfitters Collective evaluates capital investments across its three locations. Throughout the semester, we have developed several deliverables, including a Tableau dashboard, a mobile ROI calculator, a financial workflow prototype, and analyses of responsible AI and outsourcing. I would like to consolidate the concepts from these deliverables into a functional web application that directly addresses our client's financial decision-making problem.
>
> Review our existing work and the final presentation requirements before proposing the design. The prototype should allow store managers to evaluate investment opportunities using consistent financial assumptions and give Finance a structured way to review those proposals. I would also like to preserve the original lab deliverables separately, rather than present the new application as our original Lab 10 submission. Keep the scope realistic for a proof of concept that we can demonstrate during our executive presentation.

**Implementation and outcome:** ChatGPT inspected the original WOC dataset and repository documentation, aggregated 400 unique historical records into 12 asset-location groups, and generated a self-contained HTML/CSS/JavaScript application. The initial design connects investment inputs, historical performance context, prospective financial analysis, and a simulated review workflow. The application is a supplemental December deliverable; the original Teachable Machine prototype and outsourcing analysis remain separate.

## Iteration 2 — Extend the financial evaluation and scenario analysis

**Development prompt**

> Our original Thunkable application demonstrated the basic concept of calculating ROI, but I would like the financial decision support prototype to provide a more comprehensive evaluation of a proposed capital investment. Incorporate annual projected revenue, cash operating costs, initial investment, useful life, discount rate, and the principles of time value of money. Calculate annual net cash flow, lifetime simple ROI, net present value, and payback period using consistent financial formulas.
>
> Additionally, managers should be able to evaluate how changes in expected revenue affect the viability of an investment. Include pessimistic, base, and optimistic sensitivity analysis scenarios and make the assumptions transparent. Our Tableau analysis showed that returns differ across asset categories and store locations, so provide the relevant historical ROI benchmark when an asset and location are selected. Make a clear distinction between historical performance and projected results. Historical average ROI SHOULD NOT be presented as a forecast or compared directly with lifetime projected ROI as if they measured the same thing. Use illustrative assumptions for the demonstration rather than inventing WOC financial forecasts.

**Implementation and outcome:** The application uses deterministic calculations, displays historical ROI benchmarks and their underlying record counts, and provides scenario-specific financial outputs. The demonstration assumes constant annual year-end cash flows and excludes taxes and residual value. The historical and projected metrics are presented separately. The financial formulas, assumptions, and limitations are explained in the [README](README.md).

## Iteration 3 — Incorporate financial process and governance controls

**Development prompt**

> One of our main recommendations is to improve the reliability and consistency of WOC's financial information. I would like the prototype to demonstrate not only the financial calculations, but also how information quality and internal controls can be incorporated into the investment evaluation process. Apply the concepts from our Lab 7 invoice workflow and Lab 8 AI testing to the proposed system.
>
> Validate the required inputs before evaluating or submitting an investment request. Prevent invalid investment costs, incomplete assumptions, and identical active requests from entering the review queue. When a manager changes an assumption, ensure that the previous financial results cannot be mistaken for the current evaluation. Include a simulated Finance review process that allows a request to be returned or approved, with a record of the activity and an option to export it for review. Make it clear that a favorable financial result does not authorize an expenditure and that the application does not yet provide actual authentication, authorization, or persistent records.

**Implementation and outcome:** ChatGPT implemented input validation, stale-result prevention, duplicate active-request checks, simulated return/approval actions, activity history, and JSON export. These features illustrate the proposed process controls, not production-level enforcement. The workflow requires real identity management, secure storage, and authorization before organizational use.

## Iteration 4 — Independently verify the application and financial results

**Development prompt**

> Before we finalize the prototype, evaluate whether the application actually performs the functions we intend to demonstrate. I would like the financial outputs to be independently reconciled rather than relying solely on the AI-generated code or the results displayed on the interface. Use representative investment assumptions to establish expected results, including changes to revenue, negative cash flows, a zero discount rate, and invalid inputs.
>
> Test the application in a browser and verify the review workflow, duplicate detection, and data export as well. Document the expected and actual outcomes, including any failures. The objective is to demonstrate a credible proof of concept and identify areas requiring additional testing before WOC could rely on the system.

**Implementation and outcome:** ChatGPT created a Playwright browser test script, using independent Python Decimal calculations to establish expected NPV results. Direct `file://` navigation was blocked by the execution environment (`ERR_BLOCKED_BY_ADMINISTRATOR`), so the exact HTML was loaded through `page.set_content` in Chromium instead. The browser security policy was not changed. The first run passed 14 checks before exposing the defect described in the next iteration.

## Iteration 5 — Correct the reset defect and verify the improvement

**Development prompt**

> The initial browser testing indicates that the application can display a previous scenario's financial results after the example is reset and new assumptions are entered. This is particularly concerning for a financial system because a store manager could rely on outdated results when evaluating an investment.
>
> Investigate why the Reset Example function is not restoring the intended inputs and correct the underlying issue. Once the correction is implemented, repeat the negative cash-flow test and rerun the full test suite to ensure that the change does not affect the financial calculations, validation controls, scenario comparisons, or review workflow. Retain the original failed result and explain the corrective action in our testing documentation.

**Observed defect:** After resetting the example and entering $4,000 annual revenue, the test expected −$1,000 annual cash flow but observed the stale $13,000 upside result. A button with the ID `reset` shadowed the form's native reset method.

**Corrective action:** ChatGPT replaced `form.reset()` with `HTMLFormElement.prototype.reset.call(form)` in the reset handler. This restored the intended behavior.

**Retesting outcome:** All 31 automated checks passed in the final run. They covered independent NPV reconciliation, scenario changes, historical benchmarks, invalid inputs, stale outputs, negative cash flow, zero discount, duplicate requests, simulated return and approval, JSON export, and mobile-width overflow. No JavaScript runtime errors were captured during that run. See [test-results.txt](test-results.txt), [test_prototype.py](test_prototype.py), and [TESTING.md](TESTING.md).

## Iteration 6 — Prepare the final deliverable and document the development process

**Development prompt**

> Prepare the prototype for our team's final GitHub repository and executive presentation. I would like the documentation to follow the same professional consulting style as our original lab READMEs. Explain how the prototype integrates the concepts from our Tableau analysis, Thunkable calculator, financial workflow, AI governance, and outsourcing evaluation.

**Implementation and outcome:** ChatGPT captured screenshots from the successful browser test run and prepared the application, historical aggregates, calculation methodology, prompt and iteration log, testing script, and test results for repository upload. We also refined the prompt log to make the development rationale and our supplied requirements clearer. The documentation revision did not change the application or constitute a new user acceptance test.

## Human oversight and remaining validation

We retain responsibility for reviewing the application, its assumptions, and the final deliverables. Before relying on the prototype for the recorded demonstration, we should manually evaluate representative investment requests, reconcile financial outputs, confirm validation behavior, and verify the published GitHub Pages link. We should also confirm that the historical course-derived data is suitable for public sharing. Automated checks demonstrate functional behavior under the tested conditions; they do not establish production readiness, actual authorization controls, or complete security assurance.

Our prototype illustrates how WOC could standardize capital investment evaluation and strengthen financial decision-making. The simulated review workflow must not be used to authorize real expenditures. Future user feedback, requested changes, and observed retest results should be documented as they occur.
