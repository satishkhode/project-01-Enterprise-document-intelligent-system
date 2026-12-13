from app.ai_module.lexical_index import LexicalIndex
from app.ai_module.report_search import (
    metric_pairs, metric_scope, numeric_evidence, report_queries, section_evidence,
)


def test_ambiguous_prefix_does_not_select_one_edition():
    documents = [{"name": "Alpha_2022.pdf", "sha256": "a"}, {"name": "Alpha_2023.pdf", "sha256": "b"},
                 {"name": "Beta_2023.pdf", "sha256": "c"}]
    question = "Alpha revenue and Beta revenue"
    assert report_queries(question, documents) == [(question, None)]
    assert metric_scope("Alpha revenue", documents) is None
    assert metric_scope("Beta revenue", documents) == "c"
    assert metric_scope("Betamax revenue", documents) is None


def test_table_search_uses_matching_document_and_same_page_years(tmp_path):
    index = LexicalIndex(tmp_path)
    docs = [{"name": "North.pdf", "sha256": "a", "chunks": 3},
            {"name": "South.pdf", "sha256": "b", "chunks": 1}]
    rows = {"a": [(1, "Periods 2010 2009"), (2, "Period FY 2024 FY 2023"),
                  (2, "Capital ratio 18% 15%")], "b": [(2, "Capital ratio 99% 95%")]}
    index.sync(docs, lambda d: [
        {"chunk_id": f"{d['sha256']}:{page}:{i}", "text": text, "page": page}
        for i, (page, text) in enumerate(rows[d["sha256"]])
    ])
    question = "North capital ratio in 2024 and 2023?"
    pairs = metric_pairs(question, docs)
    matches = index.metric_rows(pairs, metric_scope(question, docs))
    assert len(matches) == 1
    best = numeric_evidence(question, pairs, matches)
    passage = index.with_table_header(best)
    assert "FY 2024 FY 2023" in passage["text"]
    assert "2010" not in passage["text"]
    assert passage["page"] == 2 and passage["sha256"] == "a"


def test_numeric_match_requires_a_label_and_figures_on_one_line():
    question = "How many active accounts in 2024?"
    pairs = metric_pairs(question, [])
    assert numeric_evidence(question, pairs, [{"text": "Active accounts\nBranches 23 45"}]) is None
    assert metric_pairs("Summarize company strategy", []) == []


def test_short_comparison_keeps_the_shared_metric():
    docs = [{"name": "Alpha.pdf", "sha256": "a"}, {"name": "Beta.pdf", "sha256": "b"}]
    question = "Compare Alpha and Beta revenue"
    assert report_queries(question, docs) == [(question, "a"), ("Beta revenue", "b")]
    combined = "Using both reports, who runs Alpha and who founded Beta?"
    assert report_queries(combined, docs) == [("who runs Alpha", "a"), ("who founded Beta?", "b")]


def test_section_heading_beats_contents_and_requires_related_body(tmp_path):
    index = LexicalIndex(tmp_path)
    docs = [{"name": "Operations.pdf", "sha256": "a", "chunks": 53}]
    index.sync(docs, lambda doc: [
        {"chunk_id": "1", "page": 1, "text": "Regional offices 28\nTeam 29"},
        {"chunk_id": "2", "page": 2, "text": "Regional offices\nExpense rules"},
        {"chunk_id": "3", "page": 3, "text": "Regional offices\nThe West team is led by Mira."},
    ] + [{"chunk_id": str(i), "page": i, "text": "Regional plans for city offices"} for i in range(4, 54)])
    query = "Who leads the team in the regional offices section?"
    assert section_evidence(query, index, "a")["page"] == 3
    assert section_evidence(query, index, "b") is None
    assert section_evidence("Who leads the team in 2025?", index, "a") is None
