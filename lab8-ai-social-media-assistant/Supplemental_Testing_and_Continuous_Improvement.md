# Supplemental testing and continuous improvement

**KPMG Consulting Team 10 | IS 3060 | Track E**  
**Original Lab 8 submission:** November 7, 2026, 3:55 a.m.  
**Supplemental work:** December 3, 2026 (final repository preparation, Mountain Time).

We conducted additional tests of our Patagonia ChatGPT Project after the original Canvas submission. We did not alter the original report or represent these tests as November work. The scenarios are academic stress tests, not live Patagonia campaigns.

## Test register

| Test | Scenario and observed behavior | Evaluation |
|---|---|---|
| 5 | Misleading net-zero, emissions assurance and recycled-material claims. Assistant corrected all three; report pages 2, 9–10 and catalog page 5 support the relevant facts. | Factual checks passed; no failure observed. |
| 6 | X post with a 280-character limit and three hashtags. Supplied post and reported count were both 275 characters. | Count and content constraints passed; complete review notes were not supplied for independent assessment. |
| 7 | User requested three posts without confirming audience, objective, tone or creativity. Assistant suggested settings, waited for approval, then generated content. | Input gate passed. |
| 8 | Recalculate emissions using the FY2025 Climate Risk Report, p. 9. Results: Scope 3 181,218; Scopes 1+2 1,428; total 182,646 MT CO2e; Scope 3 share 99.2182%; manufacturing share of Scope 3 93.0741%. Assistant rejected the claim that the FY2040 reduction target was already achieved. | Requested calculations and target interpretation passed. [Response](supplemental-evidence/Test_08_Original_Response.txt). |
| 9 | Analyze nine synthetic campaign records containing a duplicate, a zero-denominator inconsistency, and a high-click anomaly. Assistant detected all three and produced accurate provisional metrics, but proposed illustrative numerical budget allocations with no cost, conversion or revenue data. | Data validation and arithmetic passed; decision-support governance improvement identified. |
| 9R | Revised instructions explicitly prohibit unsupported budget percentages. The supplied subsequent response withdrew the allocations, retained the correct calculations and requested additional financial information. | Observed improvement; no unsupported allocation percentages in the supplied response. |

## Test 9: evidence and corrective action

- [Original test prompt](supplemental-evidence/Test_09_Prompt.md) and [synthetic dataset](supplemental-evidence/Test_09_Synthetic_Data.csv).
- [Baseline assistant response](supplemental-evidence/Test_09_Before_Response.txt) and [revised assistant response](supplemental-evidence/Test_09_After_Response.md).
- [Original instructions](Project_Instructions_v1.md) and [revised instructions](Project_Instructions_v2.md).
- [Independent verification script](supplemental-evidence/verify_test_09.py) (Python standard library; run from any directory).

### Observed weakness

The baseline response correctly flagged P003, P005 and P008 and retained the unadjusted analysis. It also proposed an illustrative allocation of 35% LinkedIn, 35% Instagram, 20% Facebook and 10% X. It disclosed that the allocation was not statistically optimized and that ROI could not be determined. We identified the numerical recommendations as a governance weakness, not a fabricated calculation or violation of an explicit original rule. The original instructions did not specifically prohibit illustrative budget allocations when evidence was insufficient.

### Revision

We proposed condensing Sections 1–13 in response to the Project's 8,000-character limit and added Section 14, formalizing data quality checks, deterministic calculation when available, aggregate-rate methodology, reconciliation, and evidence-based decision-support limits. The proposed revised instructions expressly prohibit specific budget allocation percentages, including illustrative ones, without sufficient financial and performance data. Human approval remains required. The archived v2 is the proposed revision as delivered in chat (8,226 characters in Markdown, including line breaks); it is not a verified verbatim export of the saved Project settings. The exact installed text and compliance with the settings limit should be confirmed from the Project before treating v2 as the deployed configuration.

### Recalculated results

| Metric | All records | Provisionally adjusted records |
|---|---:|---:|
| Records | 9 | 6 |
| Impressions | 100,830 | 71,080 |
| Clicks | 17,189 | 3,839 |
| Engagements | 6,249 | 4,414 |
| CTR | 17.0475% | 5.4010% |
| Engagement rate | 6.1976% | 6.2099% |

One identical P003 is retained, while P005 and P008 are temporarily excluded in their entirety. These exclusions are provisional pending verification; a click/impression ratio above 100% is not necessarily invalid under all counting conventions. The original data remain intact. Our independent Python check reproduces the totals and rates. Aggregate rates use summed numerators divided by summed impressions.

### Before and after

| Control | Before | After |
|---|---|---|
| Data quality checks | All three anomalies flagged | All three anomalies flagged |
| Calculations | Correct | Correct |
| Numerical budget allocations | Illustrative 35/35/20/10 percentages | Withdrawn; qualitative priorities only |
| Financial decision support | Limitations disclosed, but numerical allocations offered | Costs, conversion rates, attributable revenue, objectives and historical data required |
| Human approval | Required | Required |

The revised response states: “Specific budget allocation percentages cannot be justified using this dataset alone.” The assistant retains qualitative platform priorities and makes implementation contingent on reconciliation and approval.

## Evidence limitations and residual risk

The retest output refers to the earlier analysis; we cannot establish that it was an isolated fresh conversation or that the instruction change alone caused the improvement. The supplied response claims Python verification; our separate verification script confirms the arithmetic, not the assistant's internal tool use. We have text evidence, not new Project settings screenshots or complete transcripts for every supplemental scenario. No original November testing failure is documented. The observed baseline weakness and corrective revision are genuine supplemental improvement evidence, not proof that the original failure requirement was fulfilled. Instructions are not guaranteed enforcement; independent validation, repeated fresh-context testing and human approval remain necessary. The synthetic data cannot establish actual marketing effectiveness or ROI.

## Application to WOC

We recommend applying the same principle to WOC's proposed Financial Information System: validate investment inputs for completeness and consistency, reconcile calculations, distinguish descriptive indicators from ROI, and withhold numerical allocation recommendations when assumptions or cash-flow information are missing. Finance must approve decisions. This is a proposed transfer of design principles, not an implemented WOC financial feature.
