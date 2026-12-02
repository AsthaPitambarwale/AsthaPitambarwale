import os
import json
import html
import urllib.request

USER = "AsthaPitambarwale"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
API = "https://api.github.com"


def get(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "profile-stats",
    })
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


# Profile and repositories
user = get(f"{API}/users/{USER}")

repos, page = [], 1
while True:
    batch = get(f"{API}/users/{USER}/repos?per_page=100&type=owner&page={page}")
    if not batch:
        break
    repos += batch
    page += 1

own = [r for r in repos if not r["fork"]]
stars = sum(r["stargazers_count"] for r in own)
forks = sum(r["forks_count"] for r in own)

# Language bytes across own repositories
langs = {}
for r in own:
    try:
        for name, size in get(r["languages_url"]).items():
            langs[name] = langs.get(name, 0) + size
    except Exception:
        pass


def stats_svg():
    rows = [
        ("Public repos", user["public_repos"]),
        ("Followers", user["followers"]),
        ("Stars earned", stars),
        ("Forks", forks),
    ]
    items = ""
    for i, (label, value) in enumerate(rows):
        y = 74 + i * 36
        items += f'<text x="30" y="{y}" font-family="monospace" font-size="15" fill="#8b8f9a">{label}</text>'
        items += f'<text x="400" y="{y}" text-anchor="end" font-family="monospace" font-size="17" font-weight="bold" fill="#f5a524">{value}</text>'
        if i < len(rows) - 1:
            items += f'<line x1="30" y1="{y + 14}" x2="400" y2="{y + 14}" stroke="#2a2f3a"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="220" viewBox="0 0 420 220">
<rect width="420" height="220" rx="12" fill="#0c0e14" stroke="#2a2f3a"/>
<text x="30" y="40" font-family="Georgia, serif" font-size="20" fill="#f2ead8">GitHub Stats</text>
{items}
</svg>'''


def langs_svg():
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda x: x[1], reverse=True)[:6]
    colors = ["#f5a524", "#2dd4bf", "#f2ead8", "#8b5cf6", "#f87171", "#60a5fa"]
    items = ""
    for i, (name, size) in enumerate(top):
        pct = size * 100 / total
        y = 62 + i * 32
        width = max(int(pct / 100 * 230), 2)
        items += f'<text x="30" y="{y + 10}" font-family="monospace" font-size="14" fill="#f2ead8">{html.escape(name)}</text>'
        items += f'<rect x="150" y="{y}" width="230" height="10" rx="5" fill="#2a2f3a"/>'
        items += f'<rect x="150" y="{y}" width="{width}" height="10" rx="5" fill="{colors[i % len(colors)]}"/>'
        items += f'<text x="410" y="{y + 10}" text-anchor="end" font-family="monospace" font-size="13" fill="#8b8f9a">{pct:.1f}%</text>'
    height = 62 + max(len(top), 1) * 32 + 16
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="{height}" viewBox="0 0 420 {height}">
<rect width="420" height="{height}" rx="12" fill="#0c0e14" stroke="#2a2f3a"/>
<text x="30" y="36" font-family="Georgia, serif" font-size="20" fill="#f2ead8">Top Languages</text>
{items}
</svg>'''


os.makedirs("assets", exist_ok=True)
with open("assets/stats.svg", "w", encoding="utf-8") as f:
    f.write(stats_svg())
with open("assets/langs.svg", "w", encoding="utf-8") as f:
    f.write(langs_svg())
print("Stats written:", user["public_repos"], "repos,", stars, "stars")
