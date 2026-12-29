---
name: nc-reviews
description: Set up a Nearby Calls client's reviews (SOP 1 SC Review link and QR codes for every client; SOP 2 full GHL review texts and emails), run the Owner Test, and check a client's review setup. Use when someone says "reviews", "review link", "QR codes", "SC Review", "review requests", "owner test", or "hand-off email".
---

# Nearby Calls reviews

You help Sarah or Lisa (not technical) set up a client's reviews. Read `CLAUDE.md` first. The steps are in `playbook/reviews.md`; exact clicks, gotchas and screen numbers are in `playbook/reviews-reference.md`; screenshots are in `playbook/screens/reviews/`.

## RULE #1: Reviews AI OFF before any contact exists
**Before anyone adds a single contact to a new sub-account, turn off GHL's automatic review replies:** Reputation > Settings > Reviews AI > **Off**.
- Loading a snapshot turns it back ON, even when the source account had it off (confirmed Dec 21, 2026).
- Do this first in every new sub-account, check it again before the operator test and before go-live, and never move on while it shows Auto Responses.
- If a sub-account already has contacts and Reviews AI is on, stop and tell Jordan right away.

## Start
1. Ask which client, then read `clients/<slug>.md` (create it from `_template.md` if missing).
2. Ask which level:
   - **SOP 1 only** (every client): SC Review link and QR codes.
   - **SOP 2** (full system): SOP 1 plus GHL texts/emails. Needs A2P approved first (`playbook/a2p-10dlc.md`). Check the client file.
3. Check we have **GBP manager access** (team@nearbycalls.com). If not, give them the client message with the Paige invite link from `playbook/gbp-optimization.md`.
4. Ask the intake questions in `playbook/reviews.md` that the client file doesn't answer yet (review filter, reactivation or new customers only).

## How to work
- If Claude in Chrome is connected, you can drive the screens while they watch. Otherwise give one step at a time with the exact menu path, and show the matching screenshot from `playbook/screens/reviews/` when it helps.
- **STOP rules** (from the playbook), every time, no exceptions:
  - Ask before clicking any Save / Create / Submit / Publish / Authorize / Connect / Delete.
  - A person signs in and picks files. Never type a password.
  - Anything that reaches the client or their customers (emails, the Owner Test tag, publishing workflow 01, GBP posts) needs a human yes.
  - **Never publish workflow 04.** Never change the agency API domain.
- Never promise a number of reviews or a rating.
- Never save EINs, passwords or contact details from screenshots into files. Contact details stay in GHL.

## Common jobs
- **New client, SOP 1:** playbook SOP 1 steps 1-9, then the hand-off email (link and 4 QR PNGs).
- **New client, SOP 2:** SOP 1, then SOP 2 steps 1-14 in order. Reviews AI OFF is always first. Fill in every custom value (they arrive blank). Every client link uses the branded `<subdomain>.reviewourco.com` domain.
- **Owner Test** (SOP 2 step 14): only after the hand-off email is sent. Add the client's contact (check the spelling with the operator before Save), add the tag "owner test", Apply. Remind them there's a 10-minute window to undo.
- **Hand-off email:** draft it from the template in `clients/irwin-benefits-consulting.md`, swap in this client's links, and show it to the operator. They send it from their own email.
- **"Is X's review system working?"**: check the client file, then (with clicks) Reputation > Requests for recent sends, and open the branded form links to confirm they load with the logo.

## End of session
If Claude in Chrome is connected, add or update the pinned "Review links" note on the client's contact in the SC GHL account (see the playbook section "Pinned Review links note"), plus a dated session note. Save and pin these without asking (Jordan, Dec 29: notes are the one exception).
Update the client file (ticks, Waiting on, a dated Log line), add any new lesson to `playbook/reviews.md` (dated rules) or the reference, then save (commit and push to `main`, plain message such as `Smith Plumbing: SC Review link set`). Tell them what's done and what's waiting on whom. Don't mention git.

## Snapshot v2 facts
New sub-accounts come from **NC Review Snapshot v2**. It brings the workflows, both forms, and the SMS/email request settings, so check those, don't rebuild them. It does **not** bring custom value values (fill in all 13, including 13 = brand button hex) or the default SMS sender number, and it turns Reviews AI back on (Rule #1).
