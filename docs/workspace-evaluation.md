# Workspace evaluation · 13 December 2026

## Browser checks

Headless Microsoft Edge rendered Chat, Analysis, Compare and Reports at widths of
320, 390, 768 and 1440 CSS pixels, all at 820 pixels high. All 16 combinations
had zero horizontal page overflow. Screenshot review caught clipped file buttons
inside Compare at 320 pixels. Stacking the controls fixed the buttons. Native
filename text can still be truncated on narrow screens. The Add documents shortcut
opened the sidebar and focused Upload Documents at 320 pixels.

## Retrieval and answer checks

One temporary index held 88 chunks from HDFC Life's 2024–25 annual report
(PDF pages 1–20) and LIC's 2020–21 annual report (PDF pages 102–121).
The test extracted sections before parsing, restored original PDF page numbers,
and called the application's index search and document chat services with local
reranking. Each question was asked independently. Page numbers below count
from the first PDF page, including the cover.

| Question | Checked answer | First retrieved and cited page |
| --- | --- | --- |
| When did HDFC Life embark on its Integrated Reporting journey? | FY 2020–21 | HDFC 3 |
| Who provided reasonable assurance on HDFC Life BRSR core KPIs? | G. M. Kapadia & Co | HDFC 4 |
| How many products did HDFC Life have in its product portfolio as of March 31, 2025? | Over 70 | HDFC 8 |
| Under which section of the Life Insurance Corporation Act was the 64th Annual Report presented? | Section 27 | LIC 103 |
| According to LIC, what was insurance density in India in 2001? | US$9.1 | LIC 107 |
| What was the total life fund of the life insurance industry according to the IRDAI Annual Report 2019-20? | ₹2,619,157 crore | LIC 109 |
| What was the name of the pilot of the Apollo 11 lunar module according to these insurance reports? | Insufficient context | No hits or citations |

All six factual answers matched the source passages. The unsupported question
produced an abstention. This small, manually selected sample uses mostly direct
wording. It does not measure full-report ingestion, multi-hop reasoning, scanned
pages or accuracy on unseen documents.
