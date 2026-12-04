# Dataset inventory and reconciliation

We inventoried the original Lab 10 archive during final repository preparation. The product images came from Decathlon's website, as documented in the original report. We have not redistributed the standalone source images because public redistribution rights have not been confirmed.

| Category | Archived training images | Archived testing images | Reported and screenshot-documented tests |
| --- | ---: | ---: | ---: |
| Backpacks | 16 | 3 | 3 |
| Jackets | 16 | 3 | 4 |
| Boots | 16 | 4 | 3 |
| **Total** | **48** | **10** | **10** |

The ten individual result screenshots show three backpacks, four jackets and three boots. The archive contains one fewer jacket testing image and one more boot testing image than the report describes. We do not assume the archived folders reproduce the tested image set exactly. The four archived boot test filenames share a product identifier; the archive may contain multiple views of the same product. A SHA-256 comparison found no byte-identical images among the 58 archived training/testing images, but does not establish product-level separation or exclude visually similar images.

For a larger pilot, we recommend obtaining permission to use source images, tracking product identifiers, splitting data by product rather than image, diversifying backgrounds and lighting, logging each test input and prediction, and evaluating accuracy on a substantially larger independent dataset. Keep the original archive privately for reconciliation.

Source: original Lab 10 archive and [original report](AI_Prototype_and_Outsourcing_Evidence.pdf), pages 2–3. See [test screenshots](model-evidence/) for the original observations.
