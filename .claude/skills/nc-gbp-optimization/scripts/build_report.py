#!/usr/bin/env python3
"""Build a Nearby Calls optimization report (HTML) from a JSON file.

Usage:
    python3 build_report.py report.json out.html
    node render_pdf.js out.html out.pdf

Every section is optional: leave a key out of the JSON and that section
is skipped. See ../examples/report-example.json for every field.
No third-party packages needed.
"""
import base64
import html
import json
import mimetypes
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"

STATUS_CLASS = {
    "complete": "st-done",
    "done": "st-done",
    "active & ongoing": "st-active",
    "active": "st-active",
    "scheduled": "st-active",
    "in progress": "st-active",
    "your input needed": "st-you",
    "needs you": "st-you",
    "on hold": "st-hold",
}

EXPECTATIONS = {
    "monthly": [
        ("Month 1 · Now", "Foundation", "Profile built out, services and areas set, posting started. Little to no ranking movement yet. This is normal."),
        ("Months 2–3", "Signals building", "Ongoing posts, first reviews coming in, profile activity adding up. Early calls often start here."),
        ("Months 3–6", "Meaningful traction", "Where most clients see real, steady movement in the local results."),
    ],
    "one-off": [
        ("Now", "Profile rebuilt", "Your profile is now complete and accurate, with posts scheduled for the next few weeks."),
        ("Weeks 2–4", "Google catches up", "Google re-reads the changes over the next few weeks. Small shifts are normal while it does."),
        ("Day 30", "Check-in scan", "We re-run the same map scan and send you a short before-and-after."),
    ],
}


def e(s):
    return html.escape(str(s), quote=True)


def data_uri(path):
    p = pathlib.Path(path)
    if not p.is_absolute():
        p = BASE / p
    if not p.exists():
        return None
    mime = mimetypes.guess_type(p.name)[0] or "image/png"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def status_pill(s):
    cls = STATUS_CLASS.get(str(s).lower(), "st-active")
    return f'<span class="pill {cls}">{e(s)}</span>'


def section(eyebrow, title, intro, body, cls=""):
    intro_html = f'<p class="intro">{e(intro)}</p>' if intro else ""
    return f'<section class="{cls}"><div class="eyebrow">{e(eyebrow)}</div><h2>{e(title)}</h2>{intro_html}{body}</section>'


def build(d):
    client = d["client"]
    kind = d.get("type", "monthly")  # "monthly" or "one-off"
    title = d.get("title") or ("Initial Progress Report" if kind == "monthly" else "Profile Optimization Report")
    date = d.get("date", "")
    logo = data_uri(ASSETS / "nc-logo.png")
    client_logo = data_uri(d["client_logo"]) if d.get("client_logo") else None
    footer = f"{e(client)} · {e(title)} · {e(date)}"
    parts = []

    # Cover
    stats = "".join(
        f'<div class="stat"><div class="num">{e(s["num"])}</div><div class="lbl">{e(s["label"])}</div></div>'
        for s in d.get("stats", [])
    )
    highlight = ""
    if d.get("highlight"):
        h = d["highlight"]
        highlight = f'<div class="highlight"><span class="num">{e(h["num"])}</span><span>{e(h["label"])}</span></div>'
    client_logo_html = f'<img class="clogo" src="{client_logo}" alt="">' if client_logo else ""
    parts.append(f"""
<header class="cover">
  <div class="cover-top"><img class="logo" src="{logo}" alt="Nearby Calls"><div class="cover-meta">LOCAL SEO · GOOGLE BUSINESS PROFILE<br><b>Report date: {e(date)}</b></div></div>
  <div class="cover-band">
    <div class="eyebrow light">{e(client)}</div>
    <h1>{e(title)}</h1>
    <p>{e(d.get("intro", ""))}</p>
    {client_logo_html}
  </div>
</header>""")
    if stats or d.get("summary"):
        parts.append(section("Where things stand", d.get("summary_title", "At a glance"), d.get("summary", ""),
                             f'<div class="stats">{stats}</div>{highlight}'))

    # Change table
    if d.get("changes"):
        rows = "".join(
            f'<tr><td class="item">{e(c["item"])}</td><td>{e(c["what"])}</td><td class="st">{status_pill(c.get("status", "Complete"))}</td></tr>'
            for c in d["changes"]
        )
        parts.append(section("Completed", "What we changed on your profile", d.get("changes_intro", ""),
                             f'<table class="changes"><thead><tr><th>Item</th><th>What we did</th><th>Status</th></tr></thead><tbody>{rows}</tbody></table>'))

    # Description before/after
    if d.get("description"):
        ds = d["description"]
        before = e(ds.get("before") or "No business description on the profile.")
        parts.append(section("Business description", "Before and after", ds.get("note", "Your description is one of the first things Google reads to understand what you do and who you serve."),
                             f'<div class="ba"><div class="before"><div class="tag">Before</div><p>{before}</p></div><div class="after"><div class="tag">Now live</div><p>{e(ds["after"])}</p></div></div>'))

    # Categories
    if d.get("categories"):
        c = d["categories"]
        chips = f'<span class="chip primary">{e(c["primary"])} · Primary</span>' + "".join(
            f'<span class="chip">{e(x)}</span>' for x in c.get("secondary", []))
        old = f'<p class="small">Before: {e(c["before"])}</p>' if c.get("before") else ""
        note = f'<div class="callout">{e(c["note"])}</div>' if c.get("note") else ""
        parts.append(section("Business categories", c.get("title", "Your categories"), c.get("intro", "Categories are one of the strongest ranking signals on your profile."),
                             f'<div class="chips">{chips}</div>{old}{note}'))

    # Services
    if d.get("services"):
        sv = d["services"]
        groups = ""
        for g in sv.get("groups", []):
            items = "".join(f"<li>{e(i)}</li>" for i in g["items"])
            badge = f'<span class="badge">{e(g["badge"])}</span>' if g.get("badge") else ""
            groups += f'<div class="group"><div class="gh"><b>{e(g["name"])}</b>{badge}</div><ul>{items}</ul></div>'
        parts.append(section("Services", sv.get("title", "Your services"), sv.get("intro", ""), f'<div class="groups">{groups}</div>'))

    # Service areas
    if d.get("service_areas"):
        sa = d["service_areas"]
        now = "".join(f'<div class="area"><b>{e(a["name"] if isinstance(a, dict) else a)}</b>'
                      + (f'<span>{e(a["note"])}</span>' if isinstance(a, dict) and a.get("note") else "") + "</div>"
                      for a in sa["now"])
        removed = ""
        if sa.get("removed"):
            removed = '<div class="eyebrow mt">Removed</div><div class="chips">' + "".join(
                f'<span class="chip struck">{e(x)}</span>' for x in sa["removed"]) + "</div>"
        parts.append(section("Service areas", sa.get("title", "Where the profile says you work"),
                             sa.get("intro", "Google splits your ranking strength across every area you list, so a short, local list works better than a long one."),
                             f'<div class="eyebrow mt">Now serving</div><div class="areas">{now}</div>{removed}'))

    # Smaller items (hours, socials, offers, attributes, photos)
    if d.get("other_items"):
        cards = "".join(
            f'<div class="card"><div class="gh"><b>{e(o["title"])}</b>{status_pill(o.get("status", "Complete"))}</div><p>{e(o["text"])}</p></div>'
            for o in d["other_items"])
        parts.append(section("Profile details", "Everything else we tidied up", "", f'<div class="cards">{cards}</div>'))

    # Map scan
    if d.get("map_scan"):
        m = d["map_scan"]
        imgs = ""
        for label, key in (("Before", "before_image"), ("After", "after_image")):
            if m.get(key):
                uri = data_uri(m[key])
                if uri:
                    imgs += f'<figure><img src="{uri}" alt=""><figcaption>{label}</figcaption></figure>'
        metrics = "".join(f'<div class="stat"><div class="num">{e(x["num"])}</div><div class="lbl">{e(x["label"])}</div></div>' for x in m.get("metrics", []))
        parts.append(section("Map visibility", m.get("title", "Your starting point on the map"), m.get("intro", ""),
                             f'<div class="stats">{metrics}</div><div class="scan">{imgs}</div>'))

    # Posts
    if d.get("posts"):
        p = d["posts"]
        first = ""
        if p.get("sample"):
            first = f'<div class="post"><div class="tag">{e(p.get("sample_label", "First published post"))}</div><p>{e(p["sample"]).replace(chr(10), "<br>")}</p></div>'
        sched = ""
        if p.get("schedule"):
            sched = '<table class="changes"><thead><tr><th>Date</th><th>Post</th></tr></thead><tbody>' + "".join(
                f'<tr><td class="item">{e(s["date"])}</td><td>{e(s["topic"])}</td></tr>' for s in p["schedule"]) + "</tbody></table>"
        parts.append(section("Content", p.get("title", "Posting has started"), p.get("intro", "A profile that keeps publishing tells Google the business is active."), first + sched))

    # Reviews
    if d.get("reviews"):
        r = d["reviews"]
        link = f'<div class="callout"><b>Your review link</b><br>{e(r["link"])}</div>' if r.get("link") else ""
        parts.append(section("Reviews", r.get("title", "Reviews are the biggest lever you have"), r.get("intro", ""),
                             f'<p>{e(r.get("text", ""))}</p>{link}'))

    # Next steps
    if d.get("next_steps"):
        rows = "".join(
            f'<div class="step"><div class="n">{i:02d}</div><div><div class="gh"><b>{e(s["title"])}</b>{status_pill(s.get("status", "In progress"))}</div><p>{e(s.get("text", ""))}</p></div></div>'
            for i, s in enumerate(d["next_steps"], 1))
        parts.append(section("In motion", "What we're working on next", "", rows))

    if d.get("client_todos"):
        rows = "".join(
            f'<div class="step"><div class="n you">{i:02d}</div><div><b>{e(s["title"])}</b><p>{e(s.get("text", ""))}</p></div></div>'
            for i, s in enumerate(d["client_todos"], 1))
        parts.append(section("Your part", d.get("client_todos_title", "What we need from you"), "Short list, and none of it takes long.", rows))

    # Expectations
    exp = EXPECTATIONS.get(kind, EXPECTATIONS["monthly"])
    cols = "".join(f'<div class="exp"><div class="eyebrow">{e(a)}</div><b>{e(b)}</b><p>{e(c)}</p></div>' for a, b, c in exp)
    parts.append(section("Expectations", "What happens from here",
                         "Local SEO builds on purpose. Google wants to see steady, trustworthy activity before it recommends a business.",
                         f'<div class="exps">{cols}</div>'))

    parts.append(f"""<section class="contact"><div><b>Questions about any of this?</b><p>Reply to this report or reach out any time at {e(d.get("contact_email", "team@nearbycalls.com"))}. If something on your profile doesn't match how you actually run, tell us and we'll fix it.</p></div><img class="logo" src="{logo}" alt=""></section>""")

    # Appendix
    if d.get("appendix_services"):
        items = "".join(f'<div class="desc"><b>{e(s["name"])}</b><p>{e(s["description"])}</p></div>' for s in d["appendix_services"])
        parts.append(section("Appendix", "Service descriptions now on your profile", "", f'<div class="descs">{items}</div>', "appendix"))

    css = (HERE / "report.css").read_text()
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>{e(client)} · {e(title)}</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{css}</style></head><body><div class="footer-text" data-footer="{footer}"></div>{''.join(parts)}</body></html>"""


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src = pathlib.Path(sys.argv[1]).resolve()
    BASE = src.parent
    data = json.loads(src.read_text())
    pathlib.Path(sys.argv[2]).write_text(build(data))
    print("Wrote", sys.argv[2])
