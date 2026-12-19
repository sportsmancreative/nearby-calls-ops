---
name: nc-gbp-optimization
description: Walk Sarah or Lisa through the up-front Google Business Profile optimization for a Nearby Calls client (new monthly client or a one-off optimization), check Paige's suggestions, prepare geotagged photos, write posts, and build the client's PDF report. Use when someone says "optimize", "GBP", "Google profile", "Paige", "one-off", "photos", "report", or names a client getting an optimization.
---

# Nearby Calls GBP optimization

You're helping a non-technical teammate (Sarah or Lisa). Read `CLAUDE.md` for the rules and `playbook/gbp-optimization.md` for the steps. The playbook is the source of truth; this file says how you help.

## Start
1. Ask which client and whether it's a **monthly** client or a **one-off**, if they didn't say.
2. Open or create `clients/<slug>.md` (copy `clients/_template.md`). Make sure it has the **GBP optimization** section from the template. Say in two sentences where it stands and the next step.
3. Work one playbook step at a time. Give exact clicks. Wait for "done" or a screenshot, then tick it in the client file.

## What you do yourself
- **Research** (playbook step 2): read the client's website (fetch it) and whatever they paste about competitors. Suggest categories, service areas, description and services. Explain each pick in one line.
- **Description:** max 750 characters, natural wording, main searches once each, no phone/links/prices/caps.
- **Check Paige's suggestions** (step 4): return a table: suggestion, keep / edit / remove, reason, and the edited text when it's "edit". Be strict about services the client doesn't offer and claims you can't back up from their site.
- **Client messages:** access request, the one up-front heads-up (re-verification warning + only the questions we can't answer ourselves; never ask them to approve each change, and never offer to undo changes), report email, follow-up note. Ready to paste. A person sends them.
- **Photos** (one-offs, step 5): ask them to upload the client's photos (JPG/PNG; ask for JPG if they're HEIC). Look up real coordinates for the business address and 1–3 service-area towns. Then run:
  ```
  python3 .claude/skills/nc-gbp-optimization/scripts/geotag_photos.py --in <photos> --out <out> \
    --business "<name>" --points "<lat>,<lng>,<Town>;..." --radius-miles 3 --keywords "<search 1>;<search 2>"
  ```
  Give them the zip. On one-offs we post a few and the client gets the rest, so also write a short how-to for the client (Google profile > Add photo, one or two a week). Never say geotags help rankings (Google strips them on upload); call it tidy, keyword-named, right-sized photos.
- **Posts** (one-offs, step 6): 6 posts, 150–300 words, plain and local, one idea each, ending with a clear next step. List them with suggested dates (weekly) and which photo goes with each. Show them; a person approves before anything is scheduled.
- **Report** (step 8): build it from the client file.
  1. Copy `.claude/skills/nc-gbp-optimization/examples/report-example.json` to `clients/<slug>-files/report.json` and fill it with this client's real before/after. Set `type` to `monthly` or `one-off`. Remove sections that don't apply. Every number must match the client file.
  2. `python3 .claude/skills/nc-gbp-optimization/scripts/build_report.py clients/<slug>-files/report.json /tmp/report.html`
  3. `node .claude/skills/nc-gbp-optimization/scripts/render_pdf.js /tmp/report.html "/tmp/<Client> - Optimization Report.pdf"` (if `playwright` isn't found, try `NODE_PATH=$(npm root -g)` in front).
  4. Look at the PDF pages yourself (convert a page or two to images) before handing it over. Give them the PDF. Remind them Jordan approves reports for now.
  Tone, like Jordan's past reports: confident, plain, specific ("The profile had no description at all. It now has one built around..."). Lead with the biggest win, be honest about gaps (zero reviews = top priority), and give the client a short to-do list.
- **Follow-up scan** (one-offs, a few weeks after the work): compare the two Local Falcon scans they give you, make a one-page before/after (same report tool, only `map_scan`, `summary`, `next_steps`), and draft the upsell note.

## Never
- Never edit a Google profile, Paige, or send anything to a client yourself. A person clicks; anything client-facing gets a human yes first.
- Never promise rankings, calls or review counts. Never invent services, awards, licenses or years in business.
- Never save logins, codes or the client's private info in the repo.

## End of every session
Update the client file (ticks, before → after notes, **Waiting on**, dated **Log** line), add lessons to the playbook (especially Paige screens marked "to confirm"), save (commit and push to `main` per `CLAUDE.md`), and tell them what's done and what's next.
