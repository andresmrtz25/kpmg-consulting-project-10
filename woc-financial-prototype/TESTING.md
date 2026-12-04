# Prototype verification

**Supplemental testing performed December 4, 2026.**

We used Chromium via Playwright to exercise the generated HTML and checked expected NPV independently using Python's Decimal arithmetic. The exact HTML was loaded using `page.set_content` because direct `file://` navigation was blocked by the execution environment. This tests browser behavior but does not establish that the page is deployed or accessible on GitHub Pages.

## Results

**31 of 31 automated assertions passed in the final run.** See the unedited [test output](test-results.txt) and [test script](test_prototype.py).

| Test area | Expected result | Final result |
| --- | --- | --- |
| Default inputs | $10,000 cash flow; 100% lifetime ROI; $12,908 rounded NPV; 2.50-year payback | Pass |
| Historical context | Park City skis: 75.2%, 34 records; Downtown SLC skis: −33.2% | Pass |
| Scenario switching | Downside $7,000 annual cash flow, $1,536 NPV; upside 160% ROI, $24,280 NPV | Pass |
| Changes to inputs | Hide stale results until evaluation | Pass |
| Invalid input | Block zero investment and fractional years; prevent submission of invalid proposal | Pass |
| Negative cash flow | −$1,000 cash flow, negative NPV, payback not recovered | Pass |
| Zero discount rate | $25,000 NPV for the default cash flows | Pass |
| Review workflow | Pending request, duplicate prevention, return, resubmit, simulated approval | Pass |
| Export and clear | Two request records, four activity entries, unrounded base NPV reconciles to cents; clear disables export | Pass |
| Browser behavior | No horizontal page overflow at 390px viewport; no captured JS runtime errors | Pass |

## Observed failure and corrective change

In the initial functional run, the first 14 checks passed. After clicking Reset Example and entering a lower annual revenue of $4,000, the negative cash-flow check expected −$1,000 but observed the stale $13,000 upside result. The form contained a button with the ID `reset`, which shadowed the form's native reset method. We changed the handler from `form.reset()` to `HTMLFormElement.prototype.reset.call(form)` and reran the complete suite. All 31 assertions passed.

This illustrates why AI-generated code requires functional testing and verification before business use. It is a real development defect from the supplemental prototype, not an original semester Lab 8 or Lab 10 failure.

## Reproduce

Open `index.html` in a modern browser for manual testing. To run the automated tests, install Playwright for Python and Chromium; run `python test_prototype.py` in this folder, setting `CHROMIUM_PATH` if Chromium is installed at a different path. The script writes three screenshots in the existing `screenshots` folder. No internet connection is necessary once the tools are installed. The test script itself is not required to run the application.

## Additional validation needed

We have not tested all possible input combinations, production data, financial policy compliance, security controls, real approval permissions, multi-user behavior, other browser engines or GitHub Pages deployment. We should verify the actual published link in a signed-out browser, confirm the historical course data may be shared publicly, and rehearse the recorded demo before submission.
