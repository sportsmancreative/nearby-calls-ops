# Reviews

Built from Cody Irwin's setup (Irwin Benefit Consulting, live Dec 21, 2026) with Jordan.
- **Exact clicks, gotchas, screenshot numbers:** `playbook/reviews-reference.md`
- **Screenshots:** `playbook/screens/reviews/` (Nifty ones in `nifty/`)

Never promise a client a number of reviews or a rating.

## Two levels
1. **SOP 1: SC Review setup.** Every Nearby Calls client gets this. A review link and QR codes. No texting registration needed.
2. **SOP 2: Full review system.** Automated review texts and emails, plus an optional "reactivation" blast to past customers. It's included in every NC package. It needs a GHL sub-account with A2P approved (`playbook/a2p-10dlc.md`), SOP 1, a NiftyImages personalized image, and a branded review domain.

## RULE #1: Reviews AI OFF before any contact is added
In every new GHL sub-account, the very first thing you do is **Reputation > Settings > Reviews AI > Off**. Loading a snapshot turns it back **on**, even when the account it came from had it off (confirmed Dec 21, 2026). Check it again before the operator test and before go-live.

## STOP rules (Claude and the operator)
**STOP: human** means Claude stops and asks before going further. A person has to do the step or say yes to it.
- Any **Save / Create / Submit / Publish / Authorize / Connect** button on any screen. Claude asks first, every time (Jordan's rule).
- **Sign-ins and passwords.** This covers Google, Cloudflare, NiftyImages, GHL, SC Review and Canva. The person signs in using the shared Apple Passwords. Claude never types a password.
- **File uploads** (logos, images). The file picker needs a person.
- **Anything that reaches the client or their customers.** That means emails, the Owner Test tag, workflows going live and GBP posts.
- **Deleting anything** (test contacts, DNS records).

## Prerequisite
We need **manager access to the client's Google Business Profile** before starting. See `playbook/gbp-optimization.md` (Paige invite link, team@nearbycalls.com).

## Ask the client up front (intake)
- **Review filter.** Should low ratings (1-3 stars) see a private feedback form first? We recommend **OFF**. If it never came up, leave it OFF. Cody: ON (he was pitched with it).
- For SOP 2: **reactivation** to past customers, or only new customers going forward?
- A photo of the owner or a company vehicle for the review image. Don't wait on it: we build one from their logo and site.
- Facebook/Instagram for 5-star review posts? This is asked after go-live, in the hand-off email.

---

## SOP 1: SC Review setup (every client)
SC Review = app.screview.com (white-label). Reference: "SOP 1" through "QR codes".

1. **Add the customer:** Customers > Manage Customers > Add customer.
   - Use the client's name, email and business name. The business name must be unique; we use "Name 2" if it's taken.
   - Upload the **dark-text logo** now.
   - Plan: always **FREE**. Leave "Email login credentials" **OFF**, along with the GBP/FB link options.
   - **STOP: human** before Create Customer.
2. **Switch view:** top-left toggle Agency > **Customer**, then pick the business. This switches the view for the whole login, so check nobody is working in another customer.
3. **Connect Google:** Integrations & Sources > Google > Grant Access. **STOP: human** for the Google sign-in, using **team@nearbycalls.com** (older clients: info@sportsmancreative.com). Pick the "Nearby Calls Team" account, then tick ONLY this client's location (check the address). **STOP: human** before "Connect Location & Sync Reviews". Leave Publishing OFF, because Paige posts.
4. **Mobile fix (every client):** add a custom "Google" source. The built-in one opens the iPhone Maps app with no review box.
   - Get the GBP **Ask for reviews** link (g.page/r/.../review) from business.google.com, signed in as team@. Use the copy icon.
   - Integrations > Custom Sources > Add custom source:
     - Name **Google**
     - Domain `https://www.google.com/` (with the trailing slash)
     - Review URL = the g.page link
     - Logo = `.claude/skills/nc-reviews/assets/google-g-logo-cropped.png`
   - **STOP: human** for the upload and Create.
   - Then Review Tools > Feedback Forms > Main > Edit > Setup > Review Sites: tick **Google** (custom), untick **Google Places**. It should show "1 active". **STOP** before Save.
5. **Feedback form settings:**
   - **Stop Negative Feedback:** per the client's answer. Default OFF.
   - If ON, low ratings go to the client's GHL "Internal Feedback Form" (SOP 2, step 6). Set it under Content & Flow > Private Feedback > More Options: turn "Show Custom Form" OFF, then paste the **branded** GHL form URL into **Redirect URL**.
   - Feedback Recipients stays empty.
   - Under Appearance, set the button colors to the brand color.
   - **STOP** before Save.
6. **Test the review link** (Setup > Form URL, e.g. app.screview.com/review/<slug>):
   - Desktop: click 5 stars. A Google review box should open, ready to type.
   - **STOP: human:** do the same on a phone.
   - Never post a test review.
7. **Auto Respond rule:**
   - Name "Sportsman Creative Responding". All stars, all sources.
   - AI reply with the "Local Service Business" prompt.
   - **Require approval ON**, with approval email **team@nearbycalls.com**.
   - We never auto-post an AI reply. **STOP** before Save. Don't click "Old Reviews".
8. **QR codes:**
   - Review Tools > QR Codes > Create. Name it "Main" and keep the defaults. **STOP** before Save.
   - Download the PNG versions (Standard, With Google Logo, Modern, Minimal) to attach to the hand-off email. Don't save them anywhere else: if anyone needs a QR code later, grab it straight from SC Review (Jordan, Dec 29).
9. **Hand-off email (SOP 1-only clients):** the review link plus the 4 QR PNGs (all go to the same place; they're just different designs). **STOP: human** sends it.

---

## SOP 2: Full review system (GHL)
Do SOP 1 first. GHL = app.nearbycalls.com, in the client's sub-account, made from the snapshot **"NC Review Snapshot v2"** (Agency > Account Snapshots). Older clients may be on the old snapshot. Reference: "FIRST THING", "Branded Domain", "Custom Values", "Owner Test".

1. **Reviews AI = OFF, FIRST, before any contacts:** Reputation > Settings > Reviews AI > **Off**. It applies at once. GHL never replies to reviews; SC Review does, with approval.
2. **Branded Domain (required):**
   - Settings > Business Profile > Branded Domain, using `<business>.reviewourco.com`. Jordan prefers the business name, e.g. irwinbenefits; initials are OK, e.g. Cody = ibc. This is different from the client's screview.com subdomain.
   - Add Domain > Continue. GHL detects Cloudflare.
   - **STOP: human:** Authorize domain. Sign in to Cloudflare with Google (info@sportsmancreative.com) if asked. On the "Authorize DNS records from LeadConnector" page, check the single CNAME, then click Authorize.
   - Wait ~30s ("Authorizing...") until the field shows Modify and a trash icon.
   - **KNOWN GLITCH:** retype **Business Phone with +1**, then click **Update Information AGAIN**. Then **reload** and confirm the domain is still there. If you skip this, the domain silently doesn't stick (it happened to Cody).
   - **NEVER change the agency API domain.** A2P forms must stay on a Nearby Calls domain.
   - Screens 85-93.
3. **Review link:** Reputation > Settings > Review Link > Custom Link = the SC Review form link. **STOP** before Save.
4. **Custom values** (Settings > Custom Values). Change **Value** only. Never touch Name, Folder or Key.
   - **The snapshot brings every value in BLANK** (names only, confirmed with snapshot v2). Fill in **all** of them, every client. The forms take their logo, business name and button color from these, so blanks show up as a missing logo and a gold button.
   - 01 SC Review link
   - 02 400x160 dark-text logo URL (a person uploads it to Media Storage)
   - 03 Nifty URL (see step 5)
   - 04 owner first name
   - 05 business name
   - 06 `reviewourco.com` (every new client, even if they have their own domain; Jordan, Dec 21)
   - 07 `0`
   - 08 `No`
   - 09 blank
   - 10-12 Nearby Calls / team@nearbycalls.com / app.nearbycalls.com
   - 13 Brand Button Color For Forms: the client's brand color as a hex code, e.g. `#997747`
   - **STOP** before each Update.
5. **NiftyImages personalized image:**
   - Claude builds the image unless the client sent one. 1000x1000: big logo, at most one short line, empty bottom band.
   - In Nifty: upload it (**STOP: human**, file picker). Add a 75%-white rounded shape and a merge tag "name", with the text **"Hey, [name]!"** in bold charcoal at the largest size where long first names fit. Test Bartholomew and Christopher.
   - Fallback = **"Hey, Friend!"**. The fallback replaces the whole line.
   - Name it "<Business> - Review Request". **STOP** before Save.
   - Copy only the URL (https:// through MERGE_TAG) and swap MERGE_TAG for `{{contact.first_name}}`. That goes in custom value 03.
6. **Check both forms** (Sites > Forms; they come from the snapshot):
   - **Internal Feedback Form** (low ratings) and **Review Request Enrollment Form**. Both have an HTML header that pulls the logo (02), business name (05) and button color (13) from custom values, so there's nothing to edit here.
   - Open each form's **branded** link and check the client's logo, business name and button color show. If not, fix the custom value, not the form.
   - Links = `https://<subdomain>.reviewourco.com/widget/form/<id>`, never link.nearbycalls.com. Put the feedback form's link in SC Review's Redirect URL (SOP 1, step 5).
7. **Email sending domain:** Agency view > Settings > Email Services > Sub-account Settings > pencil > LeadConnector, domain **mail.reviewourco.com** for every new client, even ones with their own domain (Jordan, Dec 21). **STOP** before Save. Emails come from "Review Us"; Jordan says that's fine.
8. **Reputation > Settings > SMS Requests and Email Requests** (check every client):
   - **Set the default SMS sender number** to the client's texting number (the snapshot leaves it blank).
   - Check: Send Immediately, repeat every **3 Days**, max retries **2** (snapshot v2 brings these in). These auto-save.
   - Nifty image on the **first text only**: Follow Ups #1-#3 have "Request with Image" OFF.
   - Templates: keep each to 2 segments or fewer. Use straight apostrophes only. Never say "last message".
   - The approved follow-up copy is in the reference.
9. **Check the snapshot pieces** (snapshot v2 brings them in; just look):
   - Automation > Workflows > folder **"1. Review Workflows"**: 10 workflows. **01 and 04 Draft**, the rest Published, including "Internal Form - Add Contact To Campaign", "Chat widget inquiry" and "08. Owner Test (Send Client A Sample Review Request)".
   - Trigger link "Review Link (Owner Test)".
   - Sites > Chat Widget: the texting registration makes its own. The snapshot adds none.
10. **Review repurposing:**
    - Marketing > Social Planner > connect the GBP. **STOP: human** for the Google sign-in; if Chrome loops, try Safari.
    - Reputation > Settings > Integrations > Connect account (human).
    - Planner > New Post > Post reviews:
      - Google Business Profile, 5 stars, max 1 post, every week Mon 10:00 AM
      - Brand gradient background with the logo in the bottom fifth
      - **4 caption variations**: no claims, no regulated wording
    - Zoom-screenshot the preview card for the hand-off email. **STOP** before Create post.
11. **Go live:**
    - Confirm Reviews AI still shows **Off** (Rule #1). Look over everything. **STOP: Jordan/operator OK**, then **Publish 01 Review Requests**.
    - **NEVER publish 04** (it enrolls every new contact). It's only for integrations with no other trigger.
12. **Operator test (your own info):**
    - Submit the enrollment form with your own name, cell and email.
    - In 01, skip the 2-hour wait: step badge > tick your contact > running-person icon > Move all (screens 80-83).
    - Check:
      - the text comes from the client's number, with the "Hey, <you>!" image
      - the email "Question for <you>"
      - the link starts with `https://<subdomain>.reviewourco.com`
      - 5 stars forward to Google
    - Also run the **Owner Test on yourself** (step 14).
    - Replying to a review text fires workflow 02 (auto-reply: unmonitored line). That reply creates a contact tagged "replied".
    - **Delete every test contact you created** (including that "replied" one): contact > trash icon > type DELETE > Delete contact. Reload the list to confirm.
13. **Hand-off email to the client** (the operator sends it from their own email; **STOP: human**):
    - The **branded** enrollment form link, `https://<subdomain>.reviewourco.com/widget/form/<id>`. Tell them to bookmark it.
    - Their review link and QR codes.
    - "You'll be getting a sample review request text and email **shortly**." Never give a time.
    - The review-post example image, and a question about Facebook/Instagram.
    - Template: `clients/irwin-benefits-consulting.md` (Hand-off email).
14. **Owner Test (after the hand-off email is sent):**
    - Add the client's own contact: Customers > Add Contact, with name, email and cell (it adds the +1). **STOP: check the spelling with the requester before Save.**
    - Tags **+** > search "owner test" > click the chip (check mark) > **Apply**. Never create a new spelling of the tag. Screens 100-104.
    - What happens next:
      - The workflow waits **10 minutes** (safety wait), then sends the sample text (Nifty image and trigger link) and the sample email from "Review Us".
      - 1 minute later, the NC explainer text: "Questions? Email us at team@nearbycalls.com or call/text us at 417-815-5774."
      - Then it removes the tag. No follow-ups fire.
    - **Tagged the wrong person?** You have 10 minutes. Remove them from "08. Owner Test" (from the workflow, or contact > Actions), then remove the tag.

## Pinned "Review links" note (every client, Claude does it)
At the end of setup, Claude adds a pinned note to the client's contact in the **SC GHL account** (app.sportsmancreative.com) with the SC Review link, where to download the QR codes in SC Review, and the branded enrollment form link (SOP 2). Clients lose these and ask again; grab them from that note. Claude saves and pins it without asking: notes are the one exception to the ask-before-Save rule (Jordan, Dec 29, 2026).

## Rules learned (dated)
- 2026-12-17: Reviews AI OFF first. No review filter unless the client wants it. AI replies always need human approval. Custom "Google" source for every client.
- 2026-12-21: 3 days, max 2 retries. Nifty image on the first text only. Opt someone out: Reputation > Requests > search > **Stop** (SMS/email).
- 2026-12-21: Every sub-account gets a Branded Domain (watch for the phone glitch). Every link we give the client or their customers uses it. Put a 10-minute safety wait before actions in tag-triggered workflows. Timing in client emails stays generic.
- 2026-12-21: Every new sub-account sends email from mail.reviewourco.com (custom value 06 = reviewourco.com), whether or not the client has their own domain.
- 2026-12-21: The Internal Feedback Form needs a logo header like the enrollment form (Cody's was missing it).
- 2026-12-21: Unsaved GHL workflow-builder work is lost if the tab navigates away. Save early. GHL lists can be stale, so reload, or use Search on the Workflows list.

## Snapshot
- Current: **NC Review Snapshot v2** (Dec 21, 2026), built from the client-less master sub-account "NC Master Snapshot". Future changes: edit the master, then re-snapshot. Never snapshot a client account.
- Snapshots never carry custom value values and always turn Reviews AI back on. That's why Rule #1 and step 4 exist.
