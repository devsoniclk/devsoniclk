#!/usr/bin/env python3
"""Regenerate the profile panels.

The repository table in README.md is the single source of truth for which
projects the profile lists. Every count on the page is derived from that table
or from the GitHub API, so the panels cannot drift away from the page.
"""
import json
import os
import re
import urllib.request

LOGIN = "devsoniclk"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, "assets")
TOKEN = (os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or "").strip()

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

ROW = re.compile(
    r"^\|\s*\*\*\[`?([A-Za-z0-9_.-]+)`?\]\(https://github\.com/devsoniclk/\1\)\*\*\s*"
    r"\|\s*(.+?)\s*\|\s*$",
    re.MULTILINE,
)

CONTRIBUTIONS = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    contributionsCollection {
      contributionYears
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    createdAt
  }
}
"""


def esc(value):
    return str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def request(url, payload=None):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": LOGIN}
    if TOKEN:
        headers["Authorization"] = "bearer " + TOKEN
    data = json.dumps(payload).encode() if payload else None
    if data:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read())


def rest(path):
    return request("https://api.github.com" + path)


def listed_repos():
    """Every row of the README table, in order, as (name, description)."""
    with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
        text = fh.read()
    rows = ROW.findall(text)
    if not rows:
        raise SystemExit("README.md has no repository rows; refusing to write panels")
    out = []
    for name, desc in rows:
        desc = desc.replace("`", "")
        desc = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", desc)
        out.append((name, " ".join(desc.split())))
    return out


def save(name, svg):
    with open(os.path.join(ASSETS, name), "w", encoding="utf-8") as fh:
        fh.write(svg)
    print("wrote assets/" + name)


def open_svg(title, right, width, height, label):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="{esc(label)}">
  <defs>
    <style>@import url('https://fonts.googleapis.com/css2?family=Lato:wght@300;400;700;900&amp;display=swap');</style>
  </defs>
  <style>
    text{{font-family:'Lato',sans-serif}}
  </style>
  <rect width="{width}" height="{height}" fill="#fffef9" rx="12"/>
  <text x="36" y="30" font-size="10" font-weight="700" fill="#94a3b8" letter-spacing="3">{esc(title)}</text>
'''
    if right:
        svg += '  <text x="%d" y="30" font-size="10" fill="#cbd5e1" text-anchor="end">%s</text>\n' % (
            width - 36, esc(right))
    return svg


def plural(n, word, plural_form=None):
    if n == 1:
        return "1 " + word
    return "%d %s" % (n, plural_form or word + "s")


STOPWORDS = {"and", "with", "or", "the", "a", "an", "of", "to", "for", "in", "on", "that", "from", "by"}


def first_sentence(text, limit=84):
    cut = text.split(". ")[0]
    if len(cut) <= limit:
        return cut + ("." if cut != text else "")
    words = cut[:limit].rsplit(" ", 1)[0].rstrip(" ,.;:-").split()
    while words and words[-1].lower() in STOPWORDS:
        words.pop()
    return " ".join(words) + "."


def status_svg(repos, details, stars):
    langs = []
    for name, _ in repos:
        lang = (details.get(name) or {}).get("language")
        if lang and lang not in langs:
            langs.append(lang)
    langs.sort(key=lambda l: -sum(1 for n, _ in repos if (details.get(n) or {}).get("language") == l))
    line = " · ".join([plural(len(repos), "repository", "repositories"), " and ".join(langs[:2])])
    svg = open_svg("AT A GLANCE", "", 940, 80, "repositories and languages")
    svg += f'''  <text x="36" y="57" font-size="15" font-weight="700" fill="#1e293b">{esc(line)}</text>
</svg>
'''
    return svg


def stats_svg(repos, details, stars, nonfork, years, primary, last_year, home):
    cells = [
        ("OWN REPOS", str(nonfork), "#1e293b"),
        ("LAST YEAR", str(last_year), "#1e293b"),
        ("STARS", str(stars), "#1e293b"),
        ("YEARS", str(years), "#d97706"),
        ("PRIMARY", primary, "#d97706"),
        ("HOME", home, "#d97706"),
    ]
    xs = [36, 185, 330, 490, 640, 800]
    svg = open_svg("IN NUMBERS", "", 940, 120, "profile numbers")
    dots = []
    for x in xs[1:]:
        for y in (55, 75, 95):
            dots.append(f'  <circle cx="{x - 20}" cy="{y}" r="1.5" fill="#e2e8f0"/>')
    svg += "\n".join(dots) + "\n"
    for (label, value, colour), x in zip(cells, xs):
        size = 38 if len(value) <= 4 else 24
        svg += f'''  <text x="{x}" y="52" font-size="10" font-weight="700" fill="#94a3b8" letter-spacing="3">{esc(label)}</text>
  <text x="{x}" y="{92 if size == 38 else 88}" font-size="{size}" font-weight="{'900' if size == 38 else '700'}" fill="{colour}">{esc(value)}</text>
'''
    svg += "</svg>\n"
    return svg


def roster_svg(repos, details):
    step = 40
    top = 104
    height = top + step * (len(repos) - 1) + 34
    svg = open_svg("WHAT I MAINTAIN", plural(len(repos), "repository", "repositories"), 940, height, "repository roster")
    svg += f'''  <line x1="36" y1="48" x2="904" y2="48" stroke="#f1f5f9" stroke-width="1"/>
  <text x="52" y="72" font-size="9" font-weight="700" fill="#cbd5e1" letter-spacing="2">PROJECT</text>
  <text x="240" y="72" font-size="9" font-weight="700" fill="#cbd5e1" letter-spacing="2">LANGUAGE</text>
  <text x="380" y="72" font-size="9" font-weight="700" fill="#cbd5e1" letter-spacing="2">WHAT IT DOES</text>
  <line x1="36" y1="82" x2="904" y2="82" stroke="#f8fafc" stroke-width="1"/>
'''
    for i, (name, desc) in enumerate(repos):
        y = top + i * step
        lang = (details.get(name) or {}).get("language") or ""
        desc = first_sentence(desc)
        svg += f'''  <circle cx="44" cy="{y - 4}" r="3" fill="#d97706"/>
  <text x="58" y="{y}" font-size="13" font-weight="700" fill="#1e293b">{esc(name)}</text>
  <text x="240" y="{y}" font-size="11" fill="#64748b">{esc(lang)}</text>
  <text x="380" y="{y}" font-size="12" fill="#94a3b8">{esc(desc)}</text>
'''
        if i < len(repos) - 1:
            svg += f'  <line x1="36" y1="{y + 20}" x2="904" y2="{y + 20}" stroke="#f8fafc" stroke-width="0.5"/>\n'
    svg += "</svg>\n"
    return svg


def contributions_svg(user, languages):
    coll = user["contributionsCollection"]
    days = [d for w in coll["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    days.sort(key=lambda d: d["date"])
    monthly = {}
    for d in days:
        ym = d["date"][:7]
        monthly[ym] = monthly.get(ym, 0) + d["contributionCount"]
    total = sum(d["contributionCount"] for d in days)
    created = user["createdAt"][:4]
    years = len(coll["contributionYears"])

    months_this_year = {k: v for k, v in monthly.items() if k.startswith("2026")}
    top = max(months_this_year.values()) if months_this_year else 1
    bars = []
    for i, label in enumerate(MONTHS):
        value = months_this_year.get("2026-%02d" % (i + 1), 0)
        if value == 0 and i > 7:
            continue
        height = max(3, int(94 * value / top)) if top > 0 and value > 0 else 3
        y = 242 - height
        opacity = max(0.20, value / top) if top > 0 and value > 0 else 0.15
        x = 500 + i * 36
        bars.append(f'<rect class="bar" x="{x}" y="{y}" width="28" height="{height}" rx="3" fill="#d97706" opacity="{opacity:.2f}" style="animation-delay:{2.2 + i * 0.1:.1f}s"/>')
        bars.append(f'<text x="{x + 14}" y="258" text-anchor="middle" font-size="8" fill="#94a3b8">{label}</text>')
    bars_svg = "\n  ".join(bars)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 300" role="img" aria-label="contributions by month since {created}">
  <defs>
    <style>@import url('https://fonts.googleapis.com/css2?family=Lato:wght@300;400;700;900&amp;display=swap');</style>
    <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#f59e0b"/>
      <stop offset="1" stop-color="#d97706"/>
    </linearGradient>
  </defs>
  <style>
    text{{font-family:'Lato',sans-serif}}
    @keyframes islandPop{{from{{opacity:0;transform:scale(0)}}to{{opacity:1;transform:scale(1)}}}}
    .isle{{animation:islandPop .4s ease-out both}}
    @keyframes barGrow{{from{{transform:scaleY(0)}}to{{transform:scaleY(1)}}}}
    .bar{{transform-box:fill-box;transform-origin:bottom;animation:barGrow .6s ease-out both}}
    @keyframes drawRoute{{from{{stroke-dashoffset:900}}to{{stroke-dashoffset:0}}}}
    .route{{stroke-dasharray:900;animation:drawRoute 3s ease-out both}}
  </style>

  <rect width="940" height="300" fill="#fffef9" rx="12"/>

  <text x="36" y="30" font-size="10" font-weight="700" fill="#94a3b8" letter-spacing="3">CONTRIBUTIONS BY MONTH</text>
  <text x="904" y="30" font-size="10" fill="#cbd5e1" text-anchor="end">{total} contributions last year · since {created}</text>

  <rect x="24" y="48" width="892" height="180" rx="8" fill="#f0f9ff" opacity="0.25"/>

  <path class="route" d="M80,180 C140,170 180,150 240,155 C300,160 320,140 380,142 C440,144 460,125 520,128 C580,131 600,110 660,115 C720,120 740,95 800,100 C840,103 860,90 880,95"
        fill="none" stroke="#d97706" stroke-width="1.5" stroke-dasharray="6 4" opacity="0.35"/>

  <g class="isle" style="animation-delay:0.1s"><circle cx="80" cy="180" r="5" fill="#94a3b8" stroke="#64748b" stroke-width="1.5"/><text x="80" y="168" text-anchor="middle" font-size="8" fill="#94a3b8">first commit</text><text x="80" y="200" text-anchor="middle" font-size="10" font-weight="700" fill="#64748b">{created}</text></g>
  <g class="isle" style="animation-delay:0.3s"><circle cx="170" cy="160" r="4" fill="#cbd5e1" stroke="#94a3b8" stroke-width="1"/><text x="170" y="180" text-anchor="middle" font-size="9" font-weight="700" fill="#94a3b8">2019</text></g>
  <g class="isle" style="animation-delay:0.5s"><circle cx="250" cy="152" r="4" fill="#cbd5e1" stroke="#94a3b8" stroke-width="1"/><text x="250" y="172" text-anchor="middle" font-size="9" font-weight="700" fill="#94a3b8">2020</text></g>
  <g class="isle" style="animation-delay:0.7s"><circle cx="330" cy="142" r="4" fill="#cbd5e1" stroke="#94a3b8" stroke-width="1"/><text x="330" y="162" text-anchor="middle" font-size="9" font-weight="700" fill="#94a3b8">2021</text></g>
  <g class="isle" style="animation-delay:0.9s"><circle cx="410" cy="135" r="4" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1"/><text x="410" y="155" text-anchor="middle" font-size="9" font-weight="700" fill="#94a3b8">2022</text></g>
  <g class="isle" style="animation-delay:1.1s"><circle cx="490" cy="128" r="4" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1"/><text x="490" y="148" text-anchor="middle" font-size="9" font-weight="700" fill="#94a3b8">2023</text></g>
  <g class="isle" style="animation-delay:1.3s"><circle cx="570" cy="118" r="5" fill="#fcd34d" stroke="#f59e0b" stroke-width="1.5"/><text x="570" y="138" text-anchor="middle" font-size="9" font-weight="700" fill="#92400e">2024</text></g>
  <g class="isle" style="animation-delay:1.6s"><circle cx="680" cy="110" r="6" fill="#f59e0b" stroke="#d97706" stroke-width="2"/><text x="680" y="130" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e">2025</text></g>
  <g class="isle" style="animation-delay:2s"><circle cx="840" cy="92" r="8" fill="#d97706" stroke="#92400e" stroke-width="2.5"/><text x="840" y="76" text-anchor="middle" font-size="16" font-weight="900" fill="#92400e">{total}</text><text x="840" y="114" text-anchor="middle" font-size="11" font-weight="900" fill="#92400e">2026</text><text x="840" y="128" text-anchor="middle" font-size="9" fill="#d97706" font-weight="700">last 12 months</text></g>

  <text x="500" y="200" font-size="8" font-weight="700" fill="#94a3b8" letter-spacing="2">2026 MONTHLY BREAKDOWN</text>
  {bars_svg}

  <g transform="translate(36, 268)">
    <circle cx="0" cy="0" r="3.5" fill="#cbd5e1"/><text x="10" y="4" font-size="9" fill="#94a3b8">quiet</text>
    <circle cx="70" cy="0" r="3.5" fill="#fcd34d"/><text x="80" y="4" font-size="9" fill="#94a3b8">busy</text>
    <circle cx="130" cy="0" r="3.5" fill="#d97706"/><text x="140" y="4" font-size="9" fill="#94a3b8">busiest</text>
  </g>
  <text x="904" y="280" font-size="9" fill="#cbd5e1" text-anchor="end">{languages} languages · {years} years on GitHub</text>
</svg>
'''


def main():
    repos = listed_repos()
    details = {}
    stars = 0
    for name, _ in repos:
        repo = rest("/repos/%s/%s" % (LOGIN, name))
        details[name] = repo
        stars += repo.get("stargazers_count", 0)

    all_repos = []
    page = 1
    while True:
        batch = rest("/users/%s/repos?per_page=100&page=%d&type=owner" % (LOGIN, page))
        all_repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    own = [r for r in all_repos if not r.get("fork")]
    total_stars = sum(r.get("stargazers_count", 0) for r in all_repos)

    languages = sorted({(details[n] or {}).get("language") for n, _ in repos} - {None})

    save("status.svg", status_svg(repos, details, stars))
    save("manifest.svg", roster_svg(repos, details))

    user = None
    if TOKEN:
        payload = {"query": CONTRIBUTIONS, "variables": {"login": LOGIN}}
        user = request("https://api.github.com/graphql", payload)["data"]["user"]

    last_year = 0
    years = 0
    home = "Sri Lanka"
    created = "2018"
    if user:
        days = [d for w in user["contributionsCollection"]["contributionCalendar"]["weeks"]
                for d in w["contributionDays"]]
        last_year = sum(d["contributionCount"] for d in days)
        years = len(user["contributionsCollection"]["contributionYears"])
        created = user["createdAt"][:4]
        save("telemetry.svg", contributions_svg(user, len(languages)))
    else:
        print("no token: leaving telemetry.svg alone")

    primary = "Python"
    if own:
        counts = {}
        for repo in own:
            lang = repo.get("language")
            if lang:
                counts[lang] = counts.get(lang, 0) + 1
        if counts:
            primary = max(counts, key=counts.get)
    if not years:
        years = 2026 - int(created)

    save("gomu-stats.svg", stats_svg(repos, details, total_stars, len(own), years, primary, last_year, home))
    print("done: %d listed, %d own repos, %d stars" % (len(repos), len(own), total_stars))


if __name__ == "__main__":
    main()
