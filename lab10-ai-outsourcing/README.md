# Lab 10 — AI Strategy and Outsourcing Decision

**KPMG Consulting Team 10 | IS 3060 | Fall 2026**  
**Track E — Financial Analytics & Decision Support**  
**Original Canvas submission:** November 21, 2026, at 8:54 p.m.  
**Original individual report date:** November 22, 2026  
**Original case organization:** Decathlon

## Executive summary

We evaluated an AI-assisted product image classification process for Decathlon as an academic proof of concept. The proposed solution uses Google Teachable Machine to recommend product categories while retaining employee verification before inventory records are updated. Our original report recommends a larger pilot, not immediate enterprise deployment. This lab provides transferable evidence for WOC's financial information system recommendation through model validation, data governance, implementation planning and sourcing decisions.

## Business opportunity

Manual review of product images and descriptions can consume staff time and introduce inconsistent classifications. We explored machine learning as a pattern-recognition resource for identifying backpacks, jackets and boots. Expected benefits are improved classification consistency, reduced manual processing and more reliable inventory data. These benefits have not been measured in actual operations.

| Proposed KPI | Pilot target |
| --- | --- |
| Independent image classification accuracy | At least 90% |
| Mean classification time | 90 seconds baseline assumption to 30 seconds target |
| Accuracy after employee verification | At least 98% |

The time target implies a potential 66.7% reduction, or 16.67 hours per 1,000 products, assuming the stated times are achieved. No labor savings or ROI have been validated.

## Proof of concept and evidence

[Original hosted Teachable Machine model](https://teachablemachine.withgoogle.com/models/DOJkmdbKW/) — transcribed from the [original export screenshot](model-evidence/model-share-link.png). The link was captured during the lab; current availability and inference have not been independently tested. No local model weights were provided.

![Trained image classification model](model-evidence/05-trained-model.png)

We trained the original model on 48 images (16 per category). The report describes 10 correctly classified test images not used for training (3 backpacks, 4 jackets, 3 boots), with displayed confidence scores of 95–100%. The ten screenshots show correct top-ranked categories for these examples. Confidence scores are not equivalent to calibrated probabilities or population accuracy. The small, controlled sample and limited classes restrict generalization.

| Category | Training images | Documented tests |
| --- | ---: | ---: |
| Backpacks | 16 | 3 |
| Jackets | 16 | 4 |
| Boots | 16 | 3 |
| Total | 48 | 10 |

[Dataset inventory and reconciliation](Dataset_Inventory.md) documents the mismatch between the archived test folders (3 backpacks, 3 jackets, 4 boots) and report/screenshots (3, 4, 3). We preserve the original observations and do not claim exact reproducibility from the archived data.

### Original individual test results

| Backpacks | Jackets | Boots |
| --- | --- | --- |
| [Test 01](model-evidence/test-01-backpack.png) | [Test 04](model-evidence/test-04-jacket.png) | [Test 08](model-evidence/test-08-boot.png) |
| [Test 02](model-evidence/test-02-backpack.png) | [Test 05](model-evidence/test-05-jacket.png) | [Test 09](model-evidence/test-09-boot.png) |
| [Test 03](model-evidence/test-03-backpack.png) | [Test 06](model-evidence/test-06-jacket.png) | [Test 10](model-evidence/test-10-boot.png) |
| | [Test 07](model-evidence/test-07-jacket.png) | |

## Project planning and outsourcing

We recommend a hybrid sourcing approach: retain project management, data engineering, QA and IT security internally; outsource specialized machine learning engineering and software integration. Original Upwork research compared two ML candidates based on technical experience, feedback, qualifications, rates and top-rated status. The report recommends one candidate at $40/hour. This is historical research, not a current quote or hiring commitment.

| Outsourced ML engineering estimate | Amount |
| --- | ---: |
| 60 hours × $40/hour | $2,400 |
| 15% contingency | $360 |
| **Total estimated ML work** | **$2,760** |

The estimate excludes outsourced software development, internal labor, infrastructure, integration and ongoing maintenance. It is not an enterprise implementation budget. Before procurement, we would validate rates and availability, agree on scope and acceptance criteria, and require confidentiality, data access restrictions, IP ownership and knowledge transfer.

## Connection to WOC — Track E

The original prototype classifies retail product images; it does not classify financial transactions, calculate ROI or integrate with WOC's systems. Its transferable principles are relevant to our proposed Financial Information System:

| Lab 10 principle | Potential WOC application |
| --- | --- |
| Labeled training data and independent testing | Validate any future AI-supported financial classification or data-quality workflow |
| Employee verification | Review AI recommendations before changing financial records or approving investments |
| Measurable pilot KPIs | Establish acceptance criteria for reporting accuracy and processing efficiency |
| Hybrid staffing and scoped cost estimates | Retain finance/data governance internally while sourcing specialized technical skills |
| Pilot before rollout | Evaluate reliability, security, integration and total cost before expanding across locations |

## Risks, limitations and next steps

- Expand the dataset and classes; test different product designs, backgrounds, lighting and previously unseen products. Use product-level separation to reduce leakage risk.
- Add an exception or human-review path for ambiguous/out-of-scope inputs. Do not rely on confidence alone for automated decisions.
- Monitor classification accuracy, processing time, errors and drift; verify employee-reviewed records before production changes.
- Assess data rights, privacy, security, vendor dependency, system integration and full lifecycle costs. Validate proposed savings against actual volumes and labor costs.
- Keep all recommendations provisional until the pilot meets measurable acceptance criteria.

## Repository artifacts and sources

| Artifact | Purpose |
| --- | --- |
| [Original report and evidence PDF](AI_Prototype_and_Outsourcing_Evidence.pdf) | Business opportunity, prototype results, staffing, sourcing, recommendation and learning outcome |
| [Model evidence](model-evidence/) | Original setup, training, export link and ten result screenshots |
| [Outsourcing evidence](outsourcing-evidence/) | Original candidate search and two candidate screenshots |
| [Dataset inventory](Dataset_Inventory.md) | Original archive counts, reconciliation gap and data-rights limitation |
| [Decathlon](https://www.decathlon.com/) | Original product image source |
| [Google Teachable Machine](https://teachablemachine.withgoogle.com/) | Original prototyping platform |
| [Upwork](https://www.upwork.com/) | Original sourcing research platform |

## Documentation and provenance

We preserved our original report and screenshots without modification, using descriptive filenames to improve repository navigation. We prepared the README and dataset inventory during final repository organization to provide additional context and transparency.

We originally submitted Lab 10 through Canvas on November 21, 2026, at 8:54 p.m. Our report is dated November 22, 2026, which we retain as a separate document date.

We excluded standalone product images and unnecessary archive metadata to maintain an organized repository and respect intellectual property considerations. Our original report and screenshots contain third-party imagery and marketplace profile information, which remain subject to applicable permissions for public distribution.

We developed this proof of concept and outsourcing analysis as part of our academic consulting engagement. It does not represent an official Decathlon or KPMG implementation.
