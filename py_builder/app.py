from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


@dataclass
class Block:
    kind: str
    text: str


CLAUSES = ["MATCH", "OPTIONAL MATCH", "WHERE", "WITH", "RETURN"]
OPERATORS = ["AND", "OR", "NOT", "EXISTS", "+", "-", "*", "/", "%", "^"]
TEMPLATES = [
    {
        "name": "Basic node lookup",
        "blocks": [
            {"kind": "CLAUSE", "text": "MATCH"},
            {"kind": "NODE", "text": "(n:Person)"},
            {"kind": "CLAUSE", "text": "RETURN"},
            {"kind": "VAR", "text": "n"},
        ],
    },
    {
        "name": "Relationship traversal",
        "blocks": [
            {"kind": "CLAUSE", "text": "MATCH"},
            {"kind": "NODE", "text": "(p:Person)"},
            {"kind": "REL", "text": "-[:KNOWS]->"},
            {"kind": "NODE", "text": "(f:Person)"},
            {"kind": "CLAUSE", "text": "RETURN"},
            {"kind": "VAR", "text": "p, f"},
        ],
    },
]


def normalize_blocks(raw_blocks: list[dict[str, Any]]) -> list[Block]:
    normalized: list[Block] = []
    for raw in raw_blocks:
        kind = str(raw.get("kind", "TOKEN")).strip().upper()
        text = str(raw.get("text", "")).strip()
        if text:
            normalized.append(Block(kind=kind, text=text))
    return normalized


def generate_cypher(blocks: list[Block]) -> str:
    query_parts: list[str] = []
    for block in blocks:
        if block.kind == "CLAUSE":
            if query_parts:
                query_parts.append("\n")
            query_parts.append(block.text)
        elif block.kind in {"NODE", "REL"}:
            query_parts.append(f" {block.text}")
        else:
            query_parts.append(f" {block.text}")
    return "".join(query_parts).strip()


def wizard_suggestions(blocks: list[Block]) -> list[str]:
    if not blocks:
        return ["Start with MATCH or OPTIONAL MATCH"]

    last = blocks[-1]
    if last.kind == "CLAUSE" and last.text in {"MATCH", "OPTIONAL MATCH"}:
        return ["Add a node pattern like (n:Label)"]
    if last.kind == "NODE":
        return ["Add a relationship or another clause", "Try -[:TYPE]->"]
    if last.kind == "REL":
        return ["Complete the pattern with another node"]
    if last.text == "WHERE":
        return ["Add a condition, e.g. n.age > 30"]
    if last.text == "RETURN":
        return ["Add variables or expressions to return"]
    return ["Continue building the query", "Use WITH to chain projections"]


@app.get("/")
def index() -> str:
    return render_template("index.html", clauses=CLAUSES, operators=OPERATORS, templates=TEMPLATES)


@app.post("/api/generate")
def api_generate():
    payload = request.get_json(silent=True) or {}
    blocks = normalize_blocks(payload.get("blocks", []))
    query = generate_cypher(blocks)
    hints = wizard_suggestions(blocks)
    return jsonify({"query": query, "hints": hints, "block_count": len(blocks)})


@app.get("/api/templates")
def api_templates():
    return jsonify({"templates": TEMPLATES})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8000)
