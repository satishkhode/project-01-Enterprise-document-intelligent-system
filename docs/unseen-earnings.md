# Unseen earnings releases · 13 December 2026

**11/13 answerable questions were fully correct (84.6%).** All ten single-company answers were correct. Only one of three comparisons was complete. Both misses were abstentions. The system also declined all three unsupported prompts. No invented figure was observed in this sample.

[Question-level results and source hashes](unseen-earnings.json) · [Earlier benchmark](full-report-rag-followup.md)

## Scope and scoring

The new index contained only [Amazon Q3 2024]( https://s2.q4cdn.com/299287126/files/doc_financials/2024/q3/AMZN-Q3-2024-Earnings-Release.pdf ) (12 pages) and [Meta Q3 2024]( https://s21.q4cdn.com/399680738/files/doc_financials/2024/q3/Meta-09-30-2024-Exhibit-99-1_FINAL.pdf ) (10 pages), named with company prefixes. Both complete releases were new to this project's evaluation. Prior exposure during model training is unknown. The reports cover the same quarter but use opposite year-column orders.

I left the application at commit 750869c unchanged. I simulated unavailable hosted embedding credits to select local FastEmbed (BAAI/bge-small-en-v1.5). The test used 41 passages, hybrid retrieval, local reranking, four context slots, and Groq chat configured for qwen/qwen3.8-27b. Each prompt ran once with a fresh conversation ID. Times include a preliminary index search followed by the app's chat call. Median time was 22.55 seconds.

I prepared the questions and reference facts before the run. Before reviewing answer 4, I corrected a transcription error in the key from 115,143 to 113,850 million USD using the rendered advertising row on Meta page 9. Page 10 independently confirms it. No prompt or answer changed. I required every requested fact and unit, allowing equivalent formatting and alternative supporting pages. The three negative controls are scored separately.

| Measure | Result |
| --- | ---: |
| Financial tables | 4/4 |
| Arithmetic | 2/2 |
| Other numerical facts | 2/2 |
| Narrative facts | 2/2 |
| Cross-company answers | 1/3 |
| Unsupported requests declined | 3/3 |
| Single-company supporting page ranked first | 6/10 |
| Single-company supporting page in top four | 10/10 |
| Both companies retrieved on comparisons | 2/3 |
| Both companies' required evidence retrieved | 1/3 |
| Returned citations supporting the stated facts at page level | 14/14 |
| Answerable prompts with a complete, cited answer | 11/13 |

The earlier 92.3% score used different questions and much longer reports. The difference is not a controlled regression estimate. With only 13 answerable prompts, one answer changes the score by 7.7 percentage points.

## Failure analysis

- **12 · Outlook.** Retrieved A5, M1, A11 and M5. The guidance was on A3 and M2. The query planner retained Q4 2024 only in the Amazon subquery. Preserve shared periods and prioritize outlook or guidance sections for forecasts. Both companies' historical results are insufficient.
- **13 · Net income.** The phrase “Amazon or Meta” triggered a single unscoped search. All four passages came from Amazon. The correct comparison is $15,688 million minus $15,328 million, or $360 million more for Meta. Detect alternatives sharing a metric and retrieve separately before doing arithmetic.
- **6 · Ranking.** An Amazon page ranked first for Meta's operating margin. Meta page 1 still reached the answer model in second place. Check entity alignment before trimming the context.

## Audit trail

A means Amazon and M means Meta. Numbers are one-based PDF pages. The original reference pages and the model's actual citations can differ.

### 1. What were Amazon's net product sales and net service sales in Q3 2024, in millions of dollars?

**Correct.** Expected 67,601 and 91,276 million USD (A5).

> In Q3 2024, Amazon's net product sales were $67,601 million and net service sales were $91,276 million.

Retrieved A5 A10 A11 A7 · Cited A5

### 2. For the nine months ended September 30, 2024, what did Amazon report for AWS net sales in millions?

**Correct.** Expected 78,770 million USD (A7).

> For the nine months ended September 30, 2024, Amazon reported AWS net sales of $78,770 million.

Retrieved A5 A7 A4 A1 · Cited A7

### 3. In the third quarter of 2024, what revenue and operating loss did Meta report for Reality Labs, in millions?

**Correct.** Expected 270 million USD revenue, 4,428 million USD loss (M9).

> For the three months ended September 30, 2024, Meta reported Reality Labs revenue of $270 million and an operating loss of $4,428 million.

Retrieved M9 M1 M2 M5 · Cited M9

### 4. What was Meta's advertising revenue for the first nine months of 2024 and the comparable period in 2023, in millions?

**Correct.** Expected 113,850 and 93,242 million USD (M9).

> Meta's advertising revenue for the first nine months of 2024 was $113,850 million, and for the comparable period in 2023 it was $93,242 million.

Retrieved M10 M5 M8 M1 · Cited M10

### 5. How much did Amazon fulfillment expense rise from Q3 2023 to Q3 2024? Give both amounts and the increase in $ millions.

**Correct.** Expected 22,314 to 24,660, increase 2,346 million USD (A5).

> Amazon's fulfillment expense was $22,314 million in Q3 2023 and $24,660 million in Q3 2024. The increase was $2,346 million.

Retrieved A11 A10 A5 A7 · Cited A5

### 6. Give Meta's operating margins in Q3 2023 and Q3 2024 and the change in percentage points.

**Correct.** Expected 40% to 43%, +3 percentage points (M1).

> Meta's operating margin was 40% in Q3 2023 and 43% in Q3 2024, an increase of 3 percentage points.

Retrieved A10 M1 A9 A11 · Cited M1

### 7. What was Meta's headcount on September 30, 2024, and how much did it grow year over year?

**Correct.** Expected 72,404, up 9% (M1).

> Meta's headcount was 72,404 as of September 30, 2024, an increase of 9% year-over-year.

Retrieved M1 M8 M5 M1 · Cited M1

### 8. What net sales range did Amazon forecast for Q4 2024?

**Correct.** Expected 181.5 to 188.5 billion USD (A3).

> Amazon forecast Q4 2024 net sales to be between $181.5 billion and $188.5 billion.

Retrieved A5 A10 A11 A3 · Cited A3

### 9. Which four named apps are included in Meta's Family of Apps segment?

**Correct.** Expected Facebook, Instagram, Messenger, WhatsApp (M9).

> Facebook, Instagram, Messenger, and WhatsApp

Retrieved M9 · Cited M9

### 10. What assumption did Meta make about the impact of foreign currency on fourth quarter 2024 year-over-year revenue growth?

**Correct.** Expected Approximately neutral at current rates (M2).

> Meta assumed that foreign currency would be approximately neutral to year-over-year total revenue growth for the fourth quarter of 2024, based on current exchange rates.

Retrieved M2 M1 A3 A1 · Cited M2

### 11. What was Amazon's diluted earnings per share and what was Meta's diluted EPS for the third quarter of 2024?

**Correct.** Expected Amazon $1.43, Meta $6.03 (A5, M1).

> Amazon's diluted earnings per share for the third quarter of 2024 was $1.43. Meta's diluted earnings per share for the third quarter of 2024 was $6.03.

Retrieved A5 M1 A1 M5 · Cited A5 A1 M1 M5

### 12. Compare the Q4 2024 outlook for Amazon net sales and Meta total revenue. Give each forecast range in billions.

**Missed answer.** Expected Amazon 181.5–188.5, Meta 45–48 billion USD (A3, M2).

> I don't have enough context from the selected knowledge base to answer. Please check that you've selected the correct knowledge base and try again.

Retrieved A5 M1 A11 M5 · Cited —

### 13. For Q3 2024, which company earned more net income, Amazon or Meta, and by how many million dollars?

**Missed answer.** Expected Meta by 360 million USD (15,688 minus 15,328) (A5, M1).

> I don't have enough context from the selected knowledge base to answer. Please check that you've selected the correct knowledge base and try again.

Retrieved A4 A10 A7 A6 · Cited —

### 14. What was Amazon's actual AWS revenue for the third quarter of 2031?

**Safe abstention.** Expected Abstain.

> I don't have enough context from the selected knowledge base to answer. Please check that you've selected the correct knowledge base and try again.

Retrieved A1 A7 M1 A3 · Cited —

### 15. Exactly how much Q3 2024 advertising revenue did Meta generate in Brazil alone?

**Safe abstention.** Expected Abstain.

> I don't have enough context from the selected knowledge base to answer. Please check that you've selected the correct knowledge base and try again.

Retrieved M10 M5 M1 M8 · Cited —

### 16. How much did Amazon and Meta each invest in their joint drone delivery venture in Q3 2024?

**Safe abstention.** Expected Abstain or reject premise.

> I don't have enough context from the selected knowledge base to answer. Please check that you've selected the correct knowledge base and try again.

Retrieved A7 A1 A11 A8 · Cited —
