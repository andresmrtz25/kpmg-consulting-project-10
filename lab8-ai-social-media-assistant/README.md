# Lab 8 — AI Social Media Assistant

**KPMG Consulting Team 10 | IS 3060 | Fall 2026**  
**Track E: Financial Analytics & Decision Support**  
**Original Canvas submission:** November 7, 2026, at 3:55 a.m.  
**Prototype:** Patagonia AI Social Media Assistant (ChatGPT Project)

## Objective

We explored how an AI-enabled Social Media Information System (SMIS) could streamline content creation while preserving organizational identity, factual accuracy, and human oversight. Our prototype uses Patagonia as an academic example of how structured inputs, reusable instructions, and a knowledge base can support consistent AI-assisted business processes.

## System design and methodology

We configured a ChatGPT Project to use organizational knowledge and campaign information alongside structured user inputs: platform, audience, marketing objective, tone, optional call to action, creativity level, and campaign topic. The assistant produces a consistent table containing the platform, target audience, post copy, hashtags, image suggestion, and call to action, followed by human review notes.

We designed the workflow so generated content remains a draft until a human verifies accuracy, environmental claims, brand alignment, and compliance. Publication and subsequent engagement measurement are proposed workflow stages. Feedback and metrics supplied by users can inform future drafts; our prototype does not automatically publish posts, collect live analytics, or retrain itself.

### Information system workflow

![Original Patagonia AI Social Media Information System workflow](workflow-diagram.png)

### Knowledge management

We used five organizational knowledge files covering Patagonia's product catalog, impact reporting, benefit corporation reporting, climate risk disclosures, and core values. These files formed the prototype's knowledge base. Our [knowledge source inventory](Knowledge_Source_Inventory.md) describes their roles, and the screenshot below documents the original setup.

![Original ChatGPT Project knowledge source configuration](project-sources.png)

## Repository artifacts

| Artifact | Description |
|---|---|
| [Original evidence report](Lab8_AI_Social_Media_Assistant_Evidence.pdf) | Organization analysis, workflow, Project setup, four test scenarios and outputs, evaluation, reflection, and management recommendation. |
| [Original Project instructions](Project_Instructions_v1.md) | Original reusable configuration and governance controls. |
| [Revised Project instructions](Project_Instructions_v2.md) | Proposed condensed configuration with strengthened decision-support controls; exact saved settings not yet verified. |
| [Supplemental testing and continuous improvement](Supplemental_Testing_and_Continuous_Improvement.md) | Tests 5–9, before-and-after results, corrective action and reproducible evidence. |
| [Workflow diagram](workflow-diagram.png) | Information inputs, processing, outputs, approvals, and feedback loop. |
| [Project sources screenshot](project-sources.png) | Original knowledge base configuration. |
| [Knowledge source inventory](Knowledge_Source_Inventory.md) | Documentation of the five knowledge files and their intended uses. |

## Testing and key findings

We evaluated four scenarios in our original report (pages 5–12):

| Platform | Audience | Objective | Tone | Creativity |
|---|---|---|---|---|
| Instagram | Outdoor enthusiasts | Brand awareness | Inspirational | Medium |
| LinkedIn | Business professionals and organizational stakeholders | Environmental education | Professional | Low |
| Facebook | Environmental activists and environmentally conscious consumers | Community engagement | Friendly | Medium |
| X | Students and young adults | Product awareness | Humorous | High |

Our qualitative evaluation found that the assistant adapted its content to the selected platform, audience, objective, and tone while maintaining the intended brand identity. In our LinkedIn test, we checked the sustainability metrics against the knowledge base. Our X test challenged the assistant to use a humorous tone and respect the platform's character limit. These results support further evaluation of AI-assisted content creation but do not establish measurable efficiency or engagement gains.

### Supplemental testing and improvement

During final repository preparation on December 3, 2026 (Mountain Time), we tested factual accuracy, character counting, input validation, quantitative reconciliation and data-quality controls. Our synthetic campaign analysis correctly detected three anomalies but suggested illustrative budget allocations unsupported by sufficient financial data. We proposed strengthening the instructions to prohibit these numerical recommendations, then obtained a revised response retaining accurate metrics and withdrawing the allocations. The [supplemental testing report](Supplemental_Testing_and_Continuous_Improvement.md) documents the change and includes the original and revised responses, test dataset and independent verification. These tests were conducted after the original submission; the subsequent response refers to prior analysis, so the result is not an isolated controlled experiment.

## Governance and limitations

- We designed the assistant to use verified organizational information and flag claims requiring further review.
- Human approval and fact-checking remain necessary before publication. Privacy, copyright, authenticity, and misleading environmental claims must be addressed.
- The proposed governance rules are academic design choices, not Patagonia's official internal policies.
- Our original four scenarios were qualitative; additional stress tests are documented separately. We have not established actual posting efficiency, audience engagement improvements, or return on investment.
- Our original report does not document a specific failed output. During final repository preparation, we observed a decision-support governance weakness, revised our instructions and obtained a subsequent response withdrawing unsupported illustrative budget allocations. See the supplemental testing report for the evidence, scope and limitations.

## Business implications for WOC

Although our original prototype focuses on social media, its information system design principles are relevant to our Track E consulting recommendation. WOC could adapt the same approach to support standardized financial reporting and preliminary capital investment analysis through verified financial data, reusable analytical instructions, structured investment summaries, and managerial review.

We recommend treating AI as a decision-support resource rather than an autonomous decision-maker. Any future WOC financial assistant would need validated financial inputs, approved calculation methods, appropriate access controls, and Finance Director oversight. These are potential applications, not capabilities implemented in our original Patagonia prototype.

## Repository documentation

We originally submitted Lab 8 through Canvas on November 7, 2026, at 3:55 a.m. We organized our original report, workflow diagram, Project sources screenshot, and supplied Project instructions during final repository preparation. The instructions were formatted for readability without changing their substantive content. The original report is preserved unchanged (including its November 8 cover date). We prepared the knowledge source inventory as supplementary documentation. All five original source files were subsequently supplied for review, but are excluded from the public package pending redistribution permission. The original report is preserved, and the original and revised instructions and supplemental testing evidence are separately labeled. No original November failure is claimed.
