#!/usr/bin/env python3
"""Maakt sitemap.xml uit een gebouwde site en zet de regel Sitemap in robots.txt.

Gebruik, na het bouwen van de site:
  python3 scripts/sitemap.py _site
De adressen volgen de livesite: een map met index.html wordt /map/, een ander bestand wordt /naam zonder .html.
"""
import sys
from pathlib import Path

BASIS = "https://groenliberaalplatform.nl"
SLA_OVER = {"404.html"}


def adres(pad: Path, wortel: Path) -> str:
    rel = pad.relative_to(wortel).as_posix()
    if rel == "index.html":
        return BASIS + "/"
    if rel.endswith("/index.html"):
        return f"{BASIS}/{rel[: -len('index.html')]}"
    return f"{BASIS}/{rel[: -len('.html')]}"


def main(map_: str) -> None:
    wortel = Path(map_)
    paginas = sorted(
        adres(p, wortel)
        for p in wortel.rglob("*.html")
        if p.name not in SLA_OVER and "noindex" not in p.read_text(encoding="utf-8", errors="ignore").lower()
    )
    regels = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    regels += [f"  <url><loc>{u}</loc></url>" for u in paginas]
    regels.append("</urlset>")
    (wortel / "sitemap.xml").write_text("\n".join(regels) + "\n", encoding="utf-8")

    robots = wortel / "robots.txt"
    tekst = robots.read_text(encoding="utf-8") if robots.exists() else "User-agent: *\nAllow: /\n"
    tekst = "".join(r for r in tekst.splitlines(True) if not r.lower().startswith("sitemap:"))
    if not tekst.endswith("\n"):
        tekst += "\n"
    robots.write_text(tekst + f"Sitemap: {BASIS}/sitemap.xml\n", encoding="utf-8")
    print(f"{len(paginas)} adressen in {wortel / 'sitemap.xml'}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "_site")
