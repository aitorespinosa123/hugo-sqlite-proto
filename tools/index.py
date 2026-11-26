#!/usr/bin/env python3
"""tools/index.py — content/**/*.md → SQLite (solo en build) → JSON estático.

Filosofía Unix: hace UNA cosa. Lee Markdown, rellena build/site.db y la
consulta con SQL para exportar tres ficheros:

  static/search.json  → lo consume static/search.js en el navegador
  data/tags.json      → lo consume Hugo en layouts/index.html
  data/words.json     → total de palabras de las publicaciones

La base de datos NO se despliega: public/ contiene solo ficheros estáticos.

Solo biblioteca estándar (sqlite3, json, re, pathlib). Estilo funcional:
funciones puras para parsear; los efectos (disco, SQL) quedan al final.

Límites (a propósito, KISS): front matter YAML con pares `clave: valor` y
listas en línea `tags: [a, b]`. Nada de TOML (+++) ni listas multilínea.
"""
import json
import re
import sqlite3
import sys
from functools import reduce
from pathlib import Path

CONTENT = Path("content")
DB = Path("build/site.db")
OUT_SEARCH = Path("static/search.json")
OUT_TAGS = Path("data/tags.json")
OUT_WORDS = Path("data/words.json")

SCHEMA = """
CREATE TABLE posts (
  url     TEXT PRIMARY KEY,
  title   TEXT NOT NULL,
  date    TEXT NOT NULL DEFAULT '',
  summary TEXT NOT NULL DEFAULT '',
  body    TEXT NOT NULL DEFAULT ''
);
CREATE TABLE tags (
  url TEXT NOT NULL REFERENCES posts(url),
  tag TEXT NOT NULL,
  PRIMARY KEY (url, tag)
);
CREATE TABLE words (
  url TEXT PRIMARY KEY REFERENCES posts(url),
  n INTEGER NOT NULL
);
"""

# SQL produce directamente el JSON.
Q_SEARCH = """
SELECT json_group_array(json_object(
  'url', url, 'title', title, 'date', date, 'summary', summary,
  'tags', json(tags), 'text', body))
FROM (
  SELECT p.*,
         (SELECT json_group_array(tag) FROM tags t WHERE t.url = p.url) AS tags
  FROM posts p
  ORDER BY date DESC, title
)
"""

# Agregación: cuántas páginas hay por etiqueta.
Q_TAGS = """
SELECT json_group_array(json_object('tag', tag, 'total', total))
FROM (
  SELECT tag, COUNT(*) AS total FROM tags GROUP BY tag ORDER BY total DESC, tag
)
"""

# EJERCICIO 3: calcular el total de palabras mediante SQL.
Q_WORDS = """
SELECT json_object('total', COALESCE(SUM(n), 0))
FROM words
"""

# --- funciones puras ---------------------------------------------------------

def split_front_matter(text):
    """Separa el front matter YAML del contenido Markdown."""
    m = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n?(.*)\Z", text, re.S)
    return (m.group(1), m.group(2)) if m else ("", text)


def parse_scalar(raw):
    v = raw.strip()
    if v.startswith("[") and v.endswith("]"):
        return [parse_scalar(x) for x in v[1:-1].split(",") if x.strip()]
    if v in ("true", "false"):
        return v == "true"
    return re.sub(r"^(['\"])(.*)\1$", r"\2", v)


def parse_meta(block):
    pairs = (line.split(":", 1) for line in block.splitlines()
             if ":" in line and not line.lstrip().startswith("#"))
    return {k.strip(): parse_scalar(v) for k, v in pairs}


# Markdown → texto plano
CLEANERS = [
    (r"```.*?```", " "),
    (r"`([^`]*)`", r"\1"),
    (r"!?\[([^\]]*)\]\([^)]*\)", r"\1"),
    (r"^[ \t]{0,3}(?:#{1,6}|>|[-*+]|\d+\.)[ \t]+", ""),
    (r"\*{1,3}", ""),
    (r"\s+", " "),
]


def plain(markdown):
    step = lambda s, pr: re.sub(pr[0], pr[1], s, flags=re.S | re.M)
    return reduce(step, CLEANERS, markdown).strip()


def shorten(text, n=160):
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0] + "…"


# EJERCICIO 3: contar las palabras del texto plano.
def count_words(text):
    return len(text.split())


def url_of(path):
    """content/posts/x.md → /posts/x/"""
    parts = path.relative_to(CONTENT).with_suffix("").parts
    parts = parts[:-1] if parts[-1] == "index" else parts
    return "/" + "/".join(parts) + "/"


def read_page(path):
    front, body = split_front_matter(path.read_text(encoding="utf-8"))
    meta = parse_meta(front)
    text = plain(body)
    tags = meta.get("tags", [])
    return {
        "url": url_of(path),
        "title": meta.get("title", path.stem),
        "date": str(meta.get("date", "")),
        "summary": meta.get("description") or shorten(text),
        "tags": tags if isinstance(tags, list) else [tags],
        "draft": meta.get("draft", False) is True,
        "text": text,
    }


# EJERCICIO 2: permitir incluir borradores con --drafts
def read_all(include_drafts=False):
    files = (p for p in sorted(CONTENT.rglob("*.md"))
             if p.name != "_index.md")
    return [page for page in map(read_page, files)
            if include_drafts or not page["draft"]]


# --- efectos: disco y SQL ----------------------------------------------------

def build_db(pages):
    DB.parent.mkdir(parents=True, exist_ok=True)
    DB.unlink(missing_ok=True)
    con = sqlite3.connect(DB)
    con.executescript(SCHEMA)

    con.executemany(
        "INSERT INTO posts(url, title, date, summary, body)"
        " VALUES (:url, :title, :date, :summary, :text)", pages)

    con.executemany(
        "INSERT OR IGNORE INTO tags(url, tag) VALUES (?, ?)",
        [(p["url"], t) for p in pages for t in p["tags"]])

    # EJERCICIO 3: guardar el número de palabras de cada post.
    con.executemany(
        "INSERT INTO words(url, n) VALUES (?, ?)",
        [(p["url"], count_words(p["text"]))
         for p in pages if p["url"].startswith("/posts/")])

    con.commit()
    return con


def export(con, query, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(con.execute(query).fetchone()[0] + "\n", encoding="utf-8")


def main():
    if not CONTENT.is_dir():
        sys.exit("index.py: ejecútalo desde la raíz del repo (make index)")

    # EJERCICIO 2: comprobar si se ha utilizado --drafts
    pages = read_all(include_drafts="--drafts" in sys.argv[1:])

    con = build_db(pages)
    export(con, Q_SEARCH, OUT_SEARCH)
    export(con, Q_TAGS, OUT_TAGS)

    # EJERCICIO 3: exportar el total de palabras.
    export(con, Q_WORDS, OUT_WORDS)

    con.close()

    print(f"index: {len(pages)} páginas → {OUT_SEARCH}, {OUT_TAGS}, {OUT_WORDS}")


if __name__ == "__main__":
    main()
