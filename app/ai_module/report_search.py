"""Bounded query planning and numeric evidence selection for document chat."""
import re
from pathlib import Path

from app.ai_module.lexical_index import STOP_WORDS, TERMS
from app.services.session_storage import IndexedDocument


def report_aliases(documents: list[IndexedDocument]) -> dict[str, set[str]]:
    """Map filename prefixes to digests without assuming that names are unique."""
    aliases = {}
    for doc in documents:
        words = TERMS.findall(Path(doc["name"]).stem.casefold())
        if not words or len(words[0]) < 3 or not words[0].isalpha():
            continue
        if words[0] in {"the", "annual", "report", "document", "financial", "company"}:
            continue
        aliases.setdefault(words[0], set()).add(doc["sha256"])
    return aliases


def report_queries(question: str, documents: list[IndexedDocument]) -> list[tuple[str, str | None]]:
    """Split only when distinct clauses identify different, unambiguous files."""
    aliases = report_aliases(documents)
    clauses = re.split(r"\s+(?:and|versus|vs\.?|whereas)\s+|;\s*", question, flags=re.I)
    if len(clauses) < 2:
        return [(question, None)]
    parts: list[tuple[str, str]] = []
    pending = []
    for clause in clauses:
        matches = {word for word in TERMS.findall(clause.casefold()) if word in aliases}
        if not matches:
            if parts:
                previous, digest = parts[-1]
                parts[-1] = (previous + " and " + clause, digest)
            else:
                pending.append(clause)
            continue
        if len(matches) != 1:
            return [(question, None)]
        digests = aliases[matches.pop()]
        if len(digests) != 1:
            return [(question, None)]
        digest = next(iter(digests))
        parts.append((" and ".join([*pending, clause]).strip(), digest))
        pending.clear()
    if not 2 <= len(parts) <= 4 or len({digest for _, digest in parts}) != len(parts):
        return [(question, None)]
    # "Compare Alpha and Beta revenue" needs the shared predicate in both searches.
    # Keep the full question for clauses without a searchable subject.
    queries = []
    for query, digest in parts:
        query = re.sub(
            r"^(?:using|from|based on|according to) (?:the )?(?:both|two|provided|selected) "
            r"(?:reports|documents|files)\s*[:,]\s*", "", query, flags=re.I,
        )
        terms = set(TERMS.findall(query.casefold())) - STOP_WORDS - aliases.keys()
        if not terms - {"compare", "between", "versus", "both", "reports"}:
            query = question
        queries.append((query, digest))
    return queries


def metric_scope(question: str, documents: list[IndexedDocument]) -> str | None:
    """Avoid inserting a table from another explicitly named report."""
    aliases = report_aliases(documents)
    hashes = {digest for word in TERMS.findall(question.casefold()) for digest in aliases.get(word, ())}
    return next(iter(hashes)) if len(hashes) == 1 else None


def section_evidence(question: str, lexical_index, digest: str | None) -> dict | None:
    """Match an explicitly requested heading, excluding contents-list references."""
    match = re.search(
        r"\b(?:in|under|according to) (?:its |the )?([\w -]{3,70})[?.!]*$", question, re.I,
    )
    if not match:
        return None
    words = TERMS.findall(match[1].casefold())
    if words and words[-1] in {"section", "chapter"}:
        words.pop()
    if not 2 <= len(words) <= 6 or any(word.isdigit() for word in words):
        return None
    subject = set(TERMS.findall(question[:match.start()].casefold())) - STOP_WORDS
    for hit in lexical_index.heading_matches(words, digest):
        lines = hit["text"].casefold().splitlines()
        for i, line in enumerate(lines[:12]):
            if TERMS.findall(line) == words:
                body = set(TERMS.findall(" ".join(lines[i + 1:])))
                if subject & body:
                    return hit
    return None


def metric_pairs(question: str, documents: list[IndexedDocument]) -> list[tuple[str, str]]:
    """Identify nearby content words for the financial row lookup."""
    if not re.search(r"\b(?:19|20)\d{2}\b|\b(?:how many|how much|percentage|ratio)\b", question, re.I):
        return []
    ignored = STOP_WORDS | {"many", "much", "year", "both", "give", "report", "annual", "according",
                            "first", "more", "than", "change", "points", "number", "periods"}
    ignored |= {word for doc in documents for word in TERMS.findall(Path(doc["name"]).stem.casefold())[:2]}
    words = [w for w in TERMS.findall(question.casefold()) if w.isalpha() and len(w) > 2 and w not in ignored]
    return list(dict.fromkeys(zip(words, words[1:])))[:16]


def numeric_evidence(question: str, pairs: list[tuple[str, str]], passages: list[dict]) -> dict | None:
    """Prefer a matching row with nearby numbers and the requested periods."""
    years = set(re.findall(r"\b(?:19|20)\d{2}\b", question))
    units = set(TERMS.findall(question.casefold())) & {"lakh", "crore", "million", "billion", "thousand"}
    best, best_score = None, 0
    for hit in passages:
        text = hit["text"].casefold()
        period_matches = sum(year in text for year in years)
        for line in text.splitlines():
            values = re.findall(r"\b\d[\d,.]*%?", line)
            if not values:
                continue
            words = TERMS.findall(line)
            matches = sum(any(a == word and b in words[i+1:i+4] for i, word in enumerate(words))
                          for a, b in pairs)
            if not matches:
                continue
            # Consecutive numeric cells are stronger evidence than dates in prose.
            cells = re.search(r"(?:\s+\(?[\d,.]+%?\)?){2,}\s*$", line)
            count = len(cells.group().split()) if cells else 0
            if count == 0 and not (period_matches and len(values) >= 2):
                continue
            if years and not period_matches and count < 2:
                continue
            score = matches * 2 + period_matches + min(count, 5)
            if any(unit in text for unit in units):
                score += 3
            if len(years) > 1 and count >= len(years):
                score += 2
            if score > best_score:
                best, best_score = hit, score
    return best
