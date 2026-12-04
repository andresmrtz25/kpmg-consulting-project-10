# Lab 7 — Building a Web Page with ChatGPT

**KPMG Consulting Team 10 | IS 3060 | Fall 2026**  
**Track E: Financial Analytics & Decision Support**  
**Consulting milestone:** AI-Assisted Financial Dashboard Prototype (related financial workflow proof of concept)  
**Original Canvas submission:** November 1, 2026, at 11:11 p.m.

## Objective

Our objective was to demonstrate how information systems can improve an accounting and finance business process through continuous process improvement. We developed an invoice-tracking web application that supports Accounts Payable (AP) and Finance employees in managing invoices from receipt through verification, approval, and payment. Our primary focus was reducing duplicate-payment risk and improving visibility into the workflow.

## Process overview

The baseline process relies on manual invoice entry in a shared tracker, separate email approvals, and manual updates to payment status. These practices can create duplicate records, inconsistent verification, and limited visibility across departments. We used ChatGPT to translate our process requirements into three successive HTML prototypes, using HTML, CSS, Bootstrap, and client-side JavaScript.

## Prototype evolution

| Version | Features and process changes | Expected business benefit |
| --- | --- | --- |
| [Draft 1 — As-is process](index_v1.html) | Process overview, searchable sample invoice register, status filters, and an example of duplicate invoice entries. | Establishes baseline visibility and illustrates the weakness of manual duplicate checks. |
| [Draft 2 — Improved process](index_v2.html) | Validated invoice intake, duplicate detection, interactive approval and payment tracker, and status summaries. | Standardizes data entry, flags potential duplicates, and improves visibility into approval and payment status. |
| [Draft 3 — Innovative process](index_v3.html) | Priority worklist with due dates, overdue indicators, department filters and recommended actions; AP verification checklist and duplicate-review rationale; activity history and CSV export. | Supports prioritization, consistent verification, traceability, and coordination between AP and Finance. |

## Repository artifacts

| Artifact | Description |
| --- | --- |
| [index_v1.html](index_v1.html) | Original as-is webpage. |
| [index_v2.html](index_v2.html) | Original improved webpage with structured intake and interactive tracking. |
| [index_v3.html](index_v3.html) | Original final prototype with priority management, verification controls, and reporting features. |
| [Lab 7 Process Improvement Evidence (PDF)](Lab7_Process_Improvement_Evidence.pdf) | Original report documenting the process overview, draft comparison, screenshots of each version, ChatGPT conversation evidence, and reflection. |

## How to review the prototype

Download the three HTML files and open each in a web browser. GitHub's file view displays source code rather than running the application. Drafts 1 and 2 reference Bootstrap through an external CDN and need internet access for those resources. Draft 3 embeds Bootstrap and can be opened offline. We recommend starting with Draft 1 and comparing the improvements in Drafts 2 and 3. The PDF contains the original visual and prompt evidence if an interactive preview is unavailable.

For Draft 3, use only fictional invoice details. Explore the priority worklist, filter by department, review an invoice, and examine its verification checklist and activity history. The CSV feature exports the demo worklist. No real payment is executed.

## AI-assisted development

We used ChatGPT as an information systems resource to translate business requirements into a responsive web application. In Draft 1, we defined the users, current process, and duplicate-payment risk. In Draft 2, we requested validated invoice intake with duplicate detection and an interactive status tracker. In Draft 3, we specified additional features to support priority management, verification, and process traceability. The original prompt screenshots are preserved in the report (pages 5–7), and the Draft 3 HTML also contains a redesign prompt in its opening code comments.

## Business implications

Although the original lab focuses on a general AP and Finance workflow rather than WOC-specific asset ROI, it illustrates financial information system design principles that are relevant to our Track E recommendation: standardized inputs, shared reporting, review checkpoints, and traceable decisions. For WOC, these principles could inform a future capital investment request and approval workflow, complementing the historical financial analysis in Lab 2 and the preliminary investment calculator in Lab 3.

The prototype demonstrates potential improvements to process structure and resources; it does not measure actual time savings, duplicate-payment reductions, or WOC investment performance.

## Limitations

- The application uses fictional invoice records and is not connected to WOC's financial dataset or accounting systems.
- Actions and approvals are simulated. There is no authenticated user access, server-side enforcement, shared database, real payment integration, or audit-grade activity history.
- Draft 3 uses browser-session storage where available; the activity history is not a permanent organizational record.
- Duplicate detection and workflow checks support human review but do not replace independent verification, authorization, or reconciliation.
- Production adoption would require security and access controls, persistent data storage, validated business rules, integration, and user acceptance testing.

## Repository documentation

We originally submitted Lab 7 through Canvas on November 1, 2026, at 11:11 p.m. We preserved all three original HTML versions and the original report, renaming the files for consistent repository navigation and adding this documentation during final repository preparation. The original report documents the development progression; the later GitHub upload does not represent the original completion date.
