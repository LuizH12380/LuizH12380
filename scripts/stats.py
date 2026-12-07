#!/usr/bin/env python3
"""Gera os cards de estatísticas do perfil (SVG) a partir da API GraphQL do GitHub.

Sem dependências externas. Uso:
    GITHUB_TOKEN=... python3 scripts/stats.py --user LuizH12380 --out dist

Cards gerados:
    stats.svg     números gerais (contribuições, commits, PRs, repos, estrelas)
    langs.svg     linguagens mais usadas nos repositórios próprios
    streak.svg    sequência de dias úteis (sábado e domingo não contam nem quebram)
    activity.svg  contribuições por dia nos últimos 31 dias
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import pathlib
import urllib.request
from html import escape
from zoneinfo import ZoneInfo

API = "https://api.github.com/graphql"
TZ = ZoneInfo("America/Sao_Paulo")

BG = "#0b0f1a"
TITLE = "#22d3ee"
ACCENT = "#a78bfa"
TEXT = "#cbd5e1"
MUTED = "#64748b"
FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Sans-Serif"

# Linguagens de marcação ficam de fora do card de linguagens.
IGNORED_LANGS = {"HTML", "CSS", "SCSS", "Mermaid", "Jupyter Notebook"}

MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]


# --------------------------------------------------------------------------- dados


def gql(query: str, variables: dict, token: str) -> dict:
    body = json.dumps({"query": query, "variables": variables}).encode()
    req = urllib.request.Request(
        API,
        data=body,
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    if data.get("errors"):
        raise RuntimeError(data["errors"])
    return data["data"]


def fetch(user: str, token: str, today: dt.date) -> dict:
    base = gql(
        """query($login:String!){user(login:$login){
            createdAt
            followers{totalCount}
            pullRequests{totalCount}
            issues{totalCount}
            repositories(first:100, ownerAffiliations:OWNER, isFork:false, privacy:PUBLIC){
              totalCount
              nodes{stargazerCount languages(first:10, orderBy:{field:SIZE,direction:DESC}){
                edges{size node{name color}}}}}
        }}""",
        {"login": user},
        token,
    )["user"]

    created = dt.datetime.fromisoformat(base["createdAt"].replace("Z", "+00:00")).date()
    days: dict[str, int] = {}
    commits_year = 0
    start = created
    while start <= today:
        end = min(dt.date(start.year, 12, 31), today)
        col = gql(
            """query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){
                contributionsCollection(from:$from,to:$to){
                  totalCommitContributions
                  contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}""",
            {"login": user, "from": f"{start}T00:00:00Z", "to": f"{end}T23:59:59Z"},
            token,
        )["user"]["contributionsCollection"]
        if start.year == today.year:
            commits_year = col["totalCommitContributions"]
        for week in col["contributionCalendar"]["weeks"]:
            for d in week["contributionDays"]:
                if created.isoformat() <= d["date"] <= today.isoformat():
                    days[d["date"]] = d["contributionCount"]
        start = dt.date(start.year + 1, 1, 1)

    langs: dict[str, list] = {}
    stars = 0
    for repo in base["repositories"]["nodes"]:
        stars += repo["stargazerCount"]
        for e in repo["languages"]["edges"]:
            name = e["node"]["name"]
            if name in IGNORED_LANGS:
                continue
            langs.setdefault(name, [0, e["node"]["color"] or ACCENT])
            langs[name][0] += e["size"]

    return {
        "created": created,
        "days": dict(sorted(days.items())),
        "commits_year": commits_year,
        "prs": base["pullRequests"]["totalCount"],
        "issues": base["issues"]["totalCount"],
        "repos": base["repositories"]["totalCount"],
        "followers": base["followers"]["totalCount"],
        "stars": stars,
        "langs": langs,
    }


# --------------------------------------------------------------------------- regras


def is_weekend(day: dt.date) -> bool:
    return day.weekday() >= 5


def streaks(days: dict[str, int], today: dt.date) -> dict:
    """Sequências contando só dias úteis.

    Sábado e domingo não contam nem quebram a sequência. Hoje sem contribuição
    também não quebra (o dia ainda não acabou).
    """
    longest = (0, None, None)
    run, run_start, run_end = 0, None, None
    for iso, count in days.items():
        day = dt.date.fromisoformat(iso)
        if is_weekend(day):
            continue
        if count > 0:
            run += 1
            run_start = run_start or day
            run_end = day
            if run > longest[0]:
                longest = (run, run_start, run_end)
        elif day != today:
            run, run_start, run_end = 0, None, None
    return {
        "current": run,
        "current_start": run_start,
        "current_end": run_end,
        "longest": longest[0],
        "longest_start": longest[1],
        "longest_end": longest[2],
    }


def fmt(day: dt.date | None, year: bool = False, today: dt.date | None = None) -> str:
    if not day:
        return "—"
    txt = f"{day.day} de {MESES[day.month - 1]}"
    if year or (today and day.year != today.year):
        return f"{txt}. de {day.year}"
    return f"{txt}."


def num(n: int) -> str:
    return f"{n:,}".replace(",", ".")


# --------------------------------------------------------------------------- SVGs


def frame(width: int, height: int, body: str, title: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">'
        f"<title>{escape(title)}</title>"
        f"<style>text{{font-family:{FONT}}}</style>"
        f'<rect width="{width}" height="{height}" rx="10" fill="{BG}"/>'
        f"{body}</svg>\n"
    )


def stats_svg(d: dict, year: int) -> str:
    total = sum(d["days"].values())
    rows = [
        ("Contribuições (total)", num(total)),
        (f"Commits em {year}", num(d["commits_year"])),
        ("Pull requests", num(d["prs"])),
        ("Issues", num(d["issues"])),
        ("Repositórios públicos", num(d["repos"])),
        ("Estrelas recebidas", num(d["stars"])),
    ]
    body = f'<text x="25" y="38" fill="{TITLE}" font-size="18" font-weight="600">Estatísticas no GitHub</text>'
    for i, (label, value) in enumerate(rows):
        y = 72 + i * 22
        body += (
            f'<circle cx="31" cy="{y - 5}" r="4" fill="{ACCENT}"/>'
            f'<text x="45" y="{y}" fill="{TEXT}" font-size="14">{escape(label)}</text>'
            f'<text x="330" y="{y}" fill="{TEXT}" font-size="14" font-weight="700" text-anchor="end">{value}</text>'
        )
    return frame(360, 200, body, "Estatísticas no GitHub")


def langs_svg(d: dict) -> str:
    items = sorted(d["langs"].items(), key=lambda kv: kv[1][0], reverse=True)[:8]
    total = sum(v[0] for _, v in items) or 1
    body = f'<text x="25" y="38" fill="{TITLE}" font-size="18" font-weight="600">Linguagens mais usadas</text>'
    x = 25.0
    bar = ""
    for name, (size, color) in items:
        w = 310 * size / total
        bar += f'<rect x="{x:.2f}" y="56" width="{w:.2f}" height="8" fill="{color}"/>'
        x += w
    body += f'<clipPath id="c"><rect x="25" y="56" width="310" height="8" rx="4"/></clipPath><g clip-path="url(#c)">{bar}</g>'
    for i, (name, (size, color)) in enumerate(items):
        col, row = i % 2, i // 2
        cx, cy = 30 + col * 160, 92 + row * 24
        body += (
            f'<circle cx="{cx}" cy="{cy - 4}" r="5" fill="{color}"/>'
            f'<text x="{cx + 12}" y="{cy}" fill="{TEXT}" font-size="13">{escape(name)} '
            f'<tspan fill="{MUTED}">{100 * size / total:.1f}%</tspan></text>'
        )
    return frame(360, 200, body, "Linguagens mais usadas")


def streak_svg(d: dict, s: dict, today: dt.date) -> str:
    total = sum(d["days"].values())
    cur_range = (
        f"{fmt(s['current_start'], today=today)} – {fmt(s['current_end'], today=today)}" if s["current"] else "Sem sequência ativa"
    )
    long_range = (
        f"{fmt(s['longest_start'], today=today)} – {fmt(s['longest_end'], today=today)}" if s["longest"] else "—"
    )
    body = ""
    cols = [
        (110, num(total), "Total de contribuições", f"{fmt(d['created'], True)} – hoje", TITLE),
        (330, str(s["current"]), "Sequência atual", cur_range, ACCENT),
        (550, str(s["longest"]), "Maior sequência", long_range, TITLE),
    ]
    for x, value, label, sub, color in cols:
        if label == "Sequência atual":
            body += f'<circle cx="{x}" cy="72" r="40" fill="none" stroke="{TITLE}" stroke-width="5"/>'
            body += f'<text x="{x}" y="84" fill="{color}" font-size="32" font-weight="700" text-anchor="middle">{value}</text>'
            body += f'<text x="{x}" y="140" fill="{TITLE}" font-size="14" font-weight="700" text-anchor="middle">{label}</text>'
            body += f'<text x="{x}" y="162" fill="{MUTED}" font-size="12" text-anchor="middle">{escape(sub)}</text>'
        else:
            body += f'<text x="{x}" y="82" fill="{color}" font-size="30" font-weight="700" text-anchor="middle">{value}</text>'
            body += f'<text x="{x}" y="112" fill="{TEXT}" font-size="14" text-anchor="middle">{label}</text>'
            body += f'<text x="{x}" y="134" fill="{MUTED}" font-size="12" text-anchor="middle">{escape(sub)}</text>'
    body += f'<line x1="220" y1="30" x2="220" y2="170" stroke="{MUTED}" stroke-opacity=".4"/>'
    body += f'<line x1="440" y1="30" x2="440" y2="170" stroke="{MUTED}" stroke-opacity=".4"/>'
    body += f'<text x="330" y="186" fill="{MUTED}" font-size="10" text-anchor="middle">Contando só dias úteis: sábado e domingo não quebram a sequência</text>'
    return frame(660, 196, body, "Sequência de contribuições")


def activity_svg(d: dict, today: dt.date) -> str:
    last = [(today - dt.timedelta(days=i)) for i in range(30, -1, -1)]
    values = [d["days"].get(day.isoformat(), 0) for day in last]
    w, h, left, right, top, bottom = 900, 260, 50, 20, 50, 40
    pw, ph = w - left - right, h - top - bottom
    peak = max(values) or 1
    pts = [
        (left + pw * i / (len(values) - 1), top + ph - ph * v / peak) for i, v in enumerate(values)
    ]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = f"{left},{top + ph} {line} {left + pw},{top + ph}"
    body = f'<text x="{left}" y="30" fill="{TITLE}" font-size="18" font-weight="600">Contribuições nos últimos 31 dias</text>'
    body += f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{TITLE}" stop-opacity=".45"/><stop offset="1" stop-color="{TITLE}" stop-opacity="0"/></linearGradient></defs>'
    for frac in (0, 0.5, 1):
        y = top + ph - ph * frac
        body += f'<line x1="{left}" y1="{y:.1f}" x2="{left + pw}" y2="{y:.1f}" stroke="{MUTED}" stroke-opacity=".25"/>'
        body += f'<text x="{left - 8}" y="{y + 4:.1f}" fill="{MUTED}" font-size="11" text-anchor="end">{round(peak * frac)}</text>'
    body += f'<polygon points="{area}" fill="url(#g)"/>'
    body += f'<polyline points="{line}" fill="none" stroke="{TITLE}" stroke-width="2.5" stroke-linejoin="round"/>'
    for (x, y), day, v in zip(pts, last, values):
        body += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{ACCENT}"><title>{day.isoformat()}: {v}</title></circle>'
        if day.weekday() == 0 or day == today:
            body += f'<text x="{x:.1f}" y="{h - 15}" fill="{MUTED}" font-size="11" text-anchor="middle">{day.day}/{day.month:02d}</text>'
    return frame(w, h, body, "Contribuições nos últimos 31 dias")


# --------------------------------------------------------------------------- main


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--user", required=True)
    parser.add_argument("--out", default="dist")
    args = parser.parse_args()

    token = os.environ["GITHUB_TOKEN"]
    today = dt.datetime.now(TZ).date()
    data = fetch(args.user, token, today)
    s = streaks(data["days"], today)

    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "stats.svg").write_text(stats_svg(data, today.year), encoding="utf-8")
    (out / "langs.svg").write_text(langs_svg(data), encoding="utf-8")
    (out / "streak.svg").write_text(streak_svg(data, s, today), encoding="utf-8")
    (out / "activity.svg").write_text(activity_svg(data, today), encoding="utf-8")
    print(json.dumps({"total": sum(data["days"].values()), **{k: str(v) for k, v in s.items()}}))


if __name__ == "__main__":
    main()
