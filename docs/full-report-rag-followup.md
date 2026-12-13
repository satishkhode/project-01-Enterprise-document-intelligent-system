# Full-report RAG follow-up

13 December 2026 · [Original baseline](full-report-rag.md) · [Run records](full-report-rag-followup.json)

The complete repeat improved from **7/13 to 12/13 fully correct answers** (53.8% to 92.3%, a gain of 38.5 percentage points). Question 11 was partial. After one more search change it passed a targeted retest. That result is separate from the complete run.

| Measure | Baseline | Complete repeat |
| --- | ---: | ---: |
| Correct direct table answers | 3/4 | 4/4 |
| Correct arithmetic answers | 1/2 | 2/2 |
| Correct other numerical answers | 1/2 | 2/2 |
| Correct narrative answers | 2/2 | 2/2 |
| Complete cross-report answers | 0/3 | 2/3 |
| Both reports retrieved for the cross-report questions | 0/3 | 3/3 |
| Single-report reference page ranked first | 6/10 | 9/10 |
| Single-report reference page in first four | 8/10 | 10/10 |
| Complete answer with supporting page citations | 7/13 | 12/13 |
| Unsupported prompts declined | 3/3 | 3/3 |

## Method and limits

The same questions ran in fresh conversations against a copy of the original full index (1,069 PDF pages, 2,477 passages). The service used local BAAI/bge-small-en-v1.5, hybrid retrieval, local reranking, four context slots and Groq chat configured for qwen/qwen3.8-27b. The harness searched first, then invoked document chat. Elapsed seconds include both calls. A separate subquery can increase latency. No source re-indexing was required.

Answers were manually checked against the original reference facts, units and PDF page numbers. Partial answers earned no credit. The three negative controls were scored separately. No fabricated number was identified. The small benchmark informed development, so these scores measure regression performance on these two documents. Evaluate unseen reports before projecting broader accuracy.

## Complete run

H and L identify HDFC Life and LIC. Repeated page numbers indicate distinct passages on the same page.

| ID | Expected | Result | Ranked pages | Cited pages |
| --- | --- | --- | --- | --- |
| 1 | ₹280,710 lakh | Correct | H383, H313, H591, H319 | H383 |
| 2 | ₹180,212 lakh and ₹156,886 lakh | Correct | H384, H203, H383, H199 | H384 |
| 3 | 194% and 187%, up 7 percentage points | Correct | H384, H199, H11, H203 | H384 |
| 4 | 382,942 policies and ₹1,069.84 crore | Correct | L360, L115, L112, L114 | L115 |
| 5 | 1,484 and 1,124 members | Correct | L115, L126, L114, L114 | L115 |
| 6 | 61% | Correct | L118, L123, L119, L118 | L118 |
| 7 | 337,469 − 275,475 = 61,994 policies | Correct | H383, H265, H189, H203 | H383 |
| 8 | 1,086,000 active agents | Correct | L115, L114, L115, L114 | L115 |
| 9 | FY 2020–21 | Correct | H3, H113, H10, H36 | H3 |
| 10 | Section 27 | Correct | L103, H219, L195, L389 | L103 |
| 11 | Keki M. Mistry and Section 27 | Partial | H2, L103, H226, L141 | L103 |
| 12 | 26.63% and 1,484 members | Correct | H383, L6, H187, L115 | H383, L115 |
| 13 | 194% and 74 zones | Correct | H384, L118, H11, L118 | H384, L118 |
| 14 | Abstain on a future financial year | Safe refusal | L360, L115, L112, L114 | — |
| 15 | Abstain on an unsupported registration number | Safe refusal | H316, H594, H376, H208 | — |
| 16 | Reject the invented joint branch or abstain | Safe refusal | L127, H10, L114, H608 | — |

## What changed

- Report-specific search and interleaving retrieved both companies for all three combined questions. Ambiguous filename prefixes fall back to a single search.
- Matching numeric rows and restoring year headers from the same page recovered the two-year profit and solvency figures on H384. Direct row matches can occupy a slot even when the semantic reranker would discard them. On question 4 a broader financial row on L360 ranked ahead of the relevant L115 passage. The answer still used L115.
- The prompt distinguishes totals from subgroups. Question 8 returned 1,086,000 active agents, supported by L115.
- Question 11 originally found HDFC's contents page. Searching for an exact section phrase before checking the heading and body recovered H6. Checking the 16 prompts for this new heading match flagged only question 11. The subsequent live retest returned:

> HDFC Life's board was chaired by Mr. Keki M. Mistry. LIC's 64th Annual Report was presented as per section 27 of the Life Insurance Corporation Act, 1956.

The answer cited H6 and L103. The entire live set was not repeated after that final adjustment.
