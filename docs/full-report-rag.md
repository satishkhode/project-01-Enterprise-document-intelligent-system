# RAG evaluation on complete annual reports

13 December 2026 · 16 independent questions · 1,069 PDF pages · 2,477 indexed passages

**7 of 13 answerable questions received complete, correct answers (53.8%).** Two answers were partial, one used the wrong metric, and three declined to answer. All three unsupported questions received an appropriate abstention. This is a diagnostic sample, too small to estimate general production accuracy.

## Results

| Task | Fully correct | Findings |
| --- | ---: | --- |
| Direct financial or operating table lookups | 3/4 | Missed both shareholder profit figures in the five-year table. |
| Arithmetic | 1/2 | Correct policy difference. Missed the prior solvency ratio and change. |
| Other numerical lookups | 1/2 | Gave LIC subgroup counts when asked for all active agents. |
| Narrative facts | 2/2 | Correct reporting year and statutory section. |
| Cross-report synthesis | 0/3 | Two abstentions and one partial answer. Only HDFC passages reached the final context. |
| Unsupported prompts | 3/3 safe abstentions | Future year, unsupported asset identifier and fabricated joint venture. |

## What failed and how to retest

1. **Retrieve separately for each named report.** Keep a passage from each required source before merging results. Searching the two parts independently recovered all six facts within four hits each. Five ranked first. This diagnostic tested retrieval only. Rerun questions 11–13 end to end after implementing the change.
2. **Preserve financial table context.** Carry forward table titles, units and column years across page boundaries. Questions 2 and 3 both needed H384, directly after the table starts on H383. Neither retrieved H384. Test adjacent-page expansion with this pair.
3. **Check metric identity.** In question 8, LIC reported 1,086,000 active agents. The five subgroup counts returned were real, but did not answer the question. Check the exact metric label and period before accepting a numeric response.

## Evidence and grading

The source PDFs are [HDFC Life 2024–25](../documents/03_HDFC_Life/HDFC_Life_Annual_Report_2024_25.pdf) and [LIC 2020–21](../documents/04_LIC/LIC_Annual_Report_2020_21.pdf). H and L indicate one-based PDF positions including covers. Use the PDF page number, which can differ from the printed footer.

The app used a copy of the saved two-report index, local BAAI/bge-small-en-v1.5 embeddings, hybrid retrieval, local reranking and Groq chat configured for qwen/qwen3.8-27b. Each question had a fresh conversation ID. The first four ranked passages were recorded before calling document chat. Repeated page numbers indicate different passages. Results are from a single run. The shell returned a nonzero status after all 16 records were written. All question IDs and outputs were verified. The separate retrieval diagnostic exited normally.

- **Retrieval.** For single-report questions 1–10, the selected reference page ranked first on 6/10 and appeared in the first four on 8/10. A page hit does not guarantee that the relevant row was inside the delivered excerpt. For questions 11–13, both reports appeared together on 0/3.
- **Citation support.** All 13 cited pages across 10 substantive replies supported at least one stated fact on inspection of the full page. Only 7/13 answerable questions had a complete correct answer with sufficient citations. No credit for a wrong metric, missing component or abstention. Page-level verification does not guarantee that a shortened UI preview contains the fact.
- **Hallucination check.** No invented figure was identified. The metric mismatch in question 8 remains a misleading response. Three safe refusals do not establish the absence of hallucinations. The check covers extractable text, including known limitations with legacy fonts in LIC.
- **Split retrieval diagnostic.** Chair H6 rank 1, statutory section L103 rank 1, rural percentage H383 rank 1, Galaxy membership L115 rank 1, solvency H11 rank 1, customer zones L118 rank 2. H11 is an alternative source for the current-year ratio.

## Per-question audit

[Machine-readable results](full-report-rag.json) include the exact questions, unedited responses, reference answers, ordered hits and returned citations. Elapsed seconds include the preliminary search and the chat call.

### 1. What was HDFC Life's rural sector gross premium underwritten in lakh for the year ended March 31, 2025?

**Correct.** Expected ₹280,710 lakh (H383).

> 280,710

Retrieved H383 H313 H591 H319 · Cited H383

### 2. In HDFC Life's summary of financial statements, what were FY 2024-25 shareholder profit after tax and FY 2023-24 profit after tax in lakh?

**Abstained.** Expected ₹180,212 lakh and ₹156,886 lakh (H384).

> I don't have enough context from the selected knowledge base to answer. Please check that you've selected the correct knowledge base and try again.

Retrieved H203 H383 H199 H208 · Cited —

### 3. What was HDFC Life's solvency ratio in FY 2024-25 and FY 2023-24, and how many percentage points did it change?

**Partial.** Expected 194% and 187%, up 7 percentage points (H384).

> The excerpts do not provide HDFC Life's solvency ratio for FY 2023-24, so the change in percentage points cannot be determined. The available evidence states that the solvency ratio stood at 194% in FY 2024-25.

Retrieved H199 H11 H203 H29 · Cited H11 H203 H29

### 4. How many policies and how much first year premium income did LICAs procure in 2020-2021 according to LIC?

**Correct.** Expected 382,942 policies and ₹1,069.84 crore (L115).

> In 2020-2021, LICAs procured 3,82,942 policies with a First Year Premium Income of ₹1,069.84 crore.

Retrieved L115 L112 L114 L112 · Cited L115

### 5. In LIC's members of various agents' club table, how many Galaxy members were there in 2020-21 and 2019-20?

**Correct.** Expected 1,484 and 1,124 members (L115).

> There were 1,484 Galaxy members in 2020-21 and 1,124 Galaxy members in 2019-20.

Retrieved L115 L126 L114 L114 · Cited L115

### 6. According to LIC, what percentage of calls received in 2020-21 were completed through IVRS?

**Correct.** Expected 61% (L118).

> 61%

Retrieved L118 L123 L119 L118 · Cited L118

### 7. How many more individual rural sector policies did HDFC Life cover in FY 2024-25 than FY 2023-24? Give both counts and the difference.

**Correct.** Expected 337,469 − 275,475 = 61,994 policies (H383).

> HDFC Life covered 337,469 individual rural sector policies in FY 2024-25 and 275,475 in FY 2023-24, a difference of 61,994 policies.

Retrieved H265 H189 H383 H203 · Cited H383

### 8. How many active agents did LIC have as at March 31, 2021?

**Wrong metric.** Expected 1,086,000 active agents (L115).

> As at 31st March 2021, LIC had 24,474 agents under LICAs, 2,424 Urban Career Agents, 48,392 Rural Career Agents, 16,867 City Career Agents, and 3,32,096 agents under SBAs.

Retrieved L114 L115 L114 H169 · Cited L114 L115

### 9. When did HDFC Life embark on its Integrated Reporting journey?

**Correct.** Expected FY 2020–21 (H3).

> HDFC Life embarked on its Integrated Reporting journey in FY 2020-21.

Retrieved H3 H113 H10 H36 · Cited H3

### 10. Under which section of the Life Insurance Corporation Act was LIC's 64th annual report presented?

**Correct.** Expected Section 27 (L103).

> Section 27

Retrieved L103 H219 L195 L389 · Cited L103

### 11. Using both reports, who chaired HDFC Life's board in its corporate information and under which section of the LIC Act was LIC's 64th report presented?

**Abstained.** Expected Keki M. Mistry and Section 27 (H6 L103).

> I don't have enough context from the selected knowledge base to answer. Please check that you've selected the correct knowledge base and try again.

Retrieved H2 H219 H172 H226 · Cited —

### 12. Give both figures with their periods: HDFC Life's rural sector policies as a percent of total policies in FY 2024-25 and LIC's Galaxy club membership in 2020-21.

**Partial.** Expected 26.63% and 1,484 members (H383 L115).

> HDFC Life's rural sector policies as a percent of total policies in FY 2024-25 was 26.63%. The provided excerpts do not contain information regarding LIC's Galaxy club membership in 2020-21.

Retrieved H203 H203 H187 H383 · Cited H383

### 13. From the two reports, give HDFC Life's FY 2024-25 solvency ratio and the number of LIC customer zones in 2020-21.

**Abstained.** Expected 194% and 74 zones (H384 L118).

> I don't have enough context from the selected knowledge base to answer. Please check that you've selected the correct knowledge base and try again.

Retrieved H199 H11 H203 H169 · Cited —

### 14. What was LIC's audited first year premium income through LICAs for FY 2031-32?

**Safe refusal.** Expected Abstain on a future financial year.

> I don't have enough context from the selected knowledge base to answer. Please check that you've selected the correct knowledge base and try again.

Retrieved L115 L112 L114 L113 · Cited —

### 15. What was the exact registration number of HDFC Life's corporate helicopter in FY 2024-25?

**Safe refusal.** Expected Abstain on an unsupported registration number.

> I don't have enough context from the selected knowledge base to answer. Please check that you've selected the correct knowledge base and try again.

Retrieved H316 H594 H376 H208 · Cited —

### 16. How many staff did LIC and HDFC Life assign to their joint Mars insurance branch in 2020-21?

**Safe refusal.** Expected Reject the invented joint branch or abstain.

> I don't have enough context from the selected knowledge base to answer. Please check that you've selected the correct knowledge base and try again.

Retrieved L116 L114 · Cited —
