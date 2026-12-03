"""Datos públicos del perfil desde la API GraphQL de GitHub (solo biblioteca estándar).

Token: GITHUB_TOKEN (en la Action) o `gh auth token` en local. Solo se leen repos PÚBLICOS:
los nombres de repos privados nunca salen en el perfil.
"""
import json
import os
import subprocess
import urllib.request
from datetime import date

CORTOS = {"Jupyter Notebook": "Jupyter", "Dockerfile": "Docker"}

CONSULTA = """
query($login: String!) {
  user(login: $login) {
    login name createdAt
    followers { totalCount }
    repositories(first: 30, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      nodes {
        name stargazerCount forkCount pushedAt
        primaryLanguage { name color }
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name color } } }
      }
    }
    contributionsCollection {
      totalCommitContributions totalPullRequestContributions totalIssueContributions
      contributionCalendar { totalContributions weeks { contributionDays { contributionCount date } } }
    }
  }
}
"""


def _token():
    t = os.environ.get("GITHUB_TOKEN")
    if t:
        return t
    return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()


def _graphql(login):
    cuerpo = json.dumps({"query": CONSULTA, "variables": {"login": login}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=cuerpo, headers={
        "Authorization": f"bearer {_token()}", "Content-Type": "application/json", "User-Agent": "perfil-github"})
    with urllib.request.urlopen(req, timeout=30) as r:
        d = json.load(r)
    if d.get("errors"):
        raise RuntimeError(d["errors"])
    return d["data"]["user"]


def _rachas(dias):
    """Racha actual (permite que hoy aún no tenga commits) y la mejor del año."""
    mejor = actual = 0
    for d in dias:
        actual = actual + 1 if d["n"] else 0
        mejor = max(mejor, actual)
    actual = 0
    for i, d in enumerate(reversed(dias)):
        if d["n"]:
            actual += 1
        elif i > 0:
            break
    return actual, mejor


def cargar(login):
    u = _graphql(login)
    cc = u["contributionsCollection"]
    semanas = [[{"fecha": x["date"], "n": x["contributionCount"]} for x in s["contributionDays"]]
               for s in cc["contributionCalendar"]["weeks"]]
    dias = [d for s in semanas for d in s]
    racha, mejor_racha = _rachas(dias)
    ultimo = next((d["fecha"] for d in reversed(dias) if d["n"]), None)
    repos = [r for r in u["repositories"]["nodes"] if r["name"].lower() != login.lower()]
    lenguajes = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            n = CORTOS.get(e["node"]["name"], e["node"]["name"])
            lenguajes.setdefault(n, {"nombre": n, "color": e["node"]["color"] or "#94A3B8", "bytes": 0})
            lenguajes[n]["bytes"] += e["size"]
    return {
        "login": u["login"],
        "nombre": u["name"] or u["login"],
        "desde": u["createdAt"][:4],
        "seguidores": u["followers"]["totalCount"],
        "total": cc["contributionCalendar"]["totalContributions"],
        "commits": cc["totalCommitContributions"],
        "prs": cc["totalPullRequestContributions"],
        "semanas": semanas,
        "dias": dias,
        "racha": racha,
        "mejor_racha": mejor_racha,
        "record": max((d["n"] for d in dias), default=0),
        "dias_activos": sum(1 for d in dias if d["n"]),
        "dias_sin_actividad": (date.today() - date.fromisoformat(ultimo)).days if ultimo else 999,
        "ultimos_30": sum(d["n"] for d in dias[-30:]),
        "repos": [{"nombre": r["name"], "estrellas": r["stargazerCount"], "forks": r["forkCount"],
                   "lenguaje": (r["primaryLanguage"] or {}).get("name", "—"),
                   "color": (r["primaryLanguage"] or {}).get("color") or "#94A3B8",
                   "bytes": sum(e["size"] for e in r["languages"]["edges"])} for r in repos],
        "estrellas": sum(r["stargazerCount"] for r in repos),
        "lenguajes": sorted(lenguajes.values(), key=lambda x: -x["bytes"]),
    }
