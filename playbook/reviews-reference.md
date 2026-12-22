# Reviews: detailed step notes (reference)

Raw, detailed notes captured during Cody Irwin's setup (Dec 17-21, 2026). The clean step list is in `playbook/reviews.md`; come here for exact clicks, gotchas and screenshot numbers. "Screenshot N" / "screen N" = `playbook/screens/reviews/N-*.jpg|png`; "nifty/NN" = `playbook/screens/reviews/nifty/`. Paths like reviews-screens/ or nifty/ in the text mean the same folders. Screens 102, 105 and 109 (contact add/tag/delete with personal details) were left out on purpose.



Two SOPs:
1. SC Review setup (every Nearby Calls client): unique review request link + QR codes. No A2P.
2. Full review system (opt-in): GHL sub-account + A2P + SC Review (SOP 1) + NiftyImages. Enables automated requests + review reactivation campaign.

## SOP 1: SC Review
1. app.screview.com > Customers > Manage Customers > Add customer.
2. Full name, client's email (becomes their login; they never use it), business name (must be unique across SC Review; dupes error "The company has already been taken"), logo optional.
3. Plan: always FREE (we bill outside SC Review; other plans are old).
4. Account Access: leave "Email login credentials to customer" OFF. Leave "Send Google Business Profile link" and "Send Facebook page link" OFF (to confirm with Jordan).
5. Create Customer -> lands on Manage Customer page (customer id in URL).
6. Rename / logo: Customers > Organizations > find the business > Edit > Update Organization (name + logo upload, PNG/SVG/JPG up to 5MB, cropped tight, needs to show on white). Save.
   - Add the logo at creation (Add customer form has Business Logo upload) to skip this.
   - Where to find a logo: (a) the client's website, (b) Google Drive > Customers > [customer folder], (c) company Canva (login info@sportsmancreative.com, in shared Apple Passwords). Use a dark/color version; white header logos disappear. SC Review shows a "Logo Quality" score after upload.
7. Org page shows a 'Default Location' card (Edit / Delete) + Create Location.
8. Don't use the location card's Edit (it doesn't go where you'd expect). Instead: top-left toggle Agency -> **Customer** view, then pick the business from the customer drop-down.
9. Integrations & Sources -> connect the Google Business Profile. Sign in with whichever of OUR Google accounts has manager access to the client's GBP: usually **team@nearbycalls.com**, some older clients **info@sportsmancreative.com**.

PREREQUISITE (before any reviews setup): we need manager access to the client's GBP. New clients get Paige's one-click invite link; they sign in to their GBP and it shares manager access with team@nearbycalls.com:
https://portal.nearbycalls.com/external-gbp-invitation/495344d6-4e02-47d2-a1b7-12b1efd2f176
(already documented in nearby-calls-ops playbook/gbp-optimization.md + playbook/onboarding.md: in the reviews SOP LINK to that step, do not rewrite it)
(next steps: to capture)
RULE: Claude checks with Jordan before clicking any Save/Create/Submit.

## HUMAN CHECKPOINTS (a person must do or approve these; Claude stops and asks)
Mark each in the final SOP + skill with a "STOP: human" callout.
- Any Save / Create / Submit / Confirm button on any screen (Jordan rule: Claude asks first).
- Passwords / sign-ins: NiftyImages, Canva, GHL, SC Review, Google accounts. Claude can't type passwords; the person signs in (shared Apple Passwords).
- Logo upload: the file picker needs a file from the person's computer; person drags it in.
- Google OAuth (SC Review > Integrations > Google > Grant Access > Sign in with Google): choose our account (team@nearbycalls.com, or info@sportsmancreative.com for older clients) -> consent screen "signing in to revw.me" (revw.me = SC Review backend; scope: manage Business Profiles + profile/email). Person approves "Continue".
- GHL first phone number purchase in a new sub-account: Persona ID check (photo ID + face scan) -> Jordan only.
- A2P: EIN + legal name typed by the person (never stored in files); final submit confirmation checkboxes (incl. "may be charged for rejected submissions").
- Switching customer in SC Review Customer view changes it for the whole login: make sure nobody else is working in another customer first.

### Connect Google Business Profile page (after OAuth)
10. Step 1: click the Google account card "Nearby Calls Team" (the team@nearbycalls.com login). Screenshot 10.
11. Step 2: type the business name in the location search, tick ONLY this client's location (check the street address matches). Screenshot 11.
    - Note shown on FREE plan: "plan includes 1 location (1 in use)... Additional locations are billed if set up on the plan." One location per client is normal; never tick extra locations.
12. STOP: human. Ask before clicking "Connect Location & Sync Reviews".
13. After Connect: lands on Integrations > Sources with toast "Google My Business connected!". Google card shows Connected, "Connected to [business]", "Synced X ago, next in 60 minutes". Screenshot 12.
    - The "1 location (1 in use)" note appears even on a fresh customer (Jordan: probably because the same GBP is linked to another SC Review account). If you see this message, just continue on: SC Review can't bill our clients (Jordan, Dec 17).
    - Google card also shows "Publishing: not in this customer's plan (UPGRADE) / Switch It On for Them". Leave OFF: Paige handles all GBP posts (Jordan, Dec 17).

### Review link (SOP 1 continues)
14. Review Tools > Feedback Forms > Edit. Needs a few settings + a link from GHL.
15. Form editor (Setup tab) defaults: Funnel Type Stars; STOP NEGATIVE FEEDBACK On, threshold 4.00 stars; Review Sites: Google Places (1 active); Form URL app.screview.com/review/<slug>. Screenshots 13-14.
    - STOP NEGATIVE FEEDBACK: the CLIENT decides, and we ask BEFORE setup (add the question to intake/onboarding call). We RECOMMEND OFF. It's still compliant ON because the low-rating screen keeps a "post a review, click here" link. If the client was never asked / it never came up: leave it OFF. Cody Irwin was pitched with the filter: ON (Jordan, Dec 17).
16. Content & Flow tab sections: Rating Screen, Review Sites Screen, Private Feedback, Thank You Page, Advanced Settings.
    - Private Feedback (shown for low ratings when filter is ON): title "We strive for 100% customer satisfaction", name/email/phone/message, and the line "If you do not wish to address your concerns privately and prefer to post a review, click here." That link keeps it compliant: the Google option is always offered (Jordan, Dec 17). Screenshot 15.
    - Feedback Recipients: leave empty. We don't use SC Review's built-in private feedback form; low ratings go to a custom form built in GHL (next step).

### Review subdomain (do BEFORE the GHL feedback form, so links say "review", not nearbycalls)
A. Cloudflare (dash.cloudflare.com): STOP: human signs in with Google, info@sportsmancreative.com. Open domain reviewourco.com.
   - Existing example: accuratax.reviewourco.com = CNAME to brand.ludicrous.cloud, DNS only (gray cloud). Screenshot 20.
B. Subdomain = business name + .reviewourco.com (e.g. smithplumbing.reviewourco.com). Long names: use initials (Cody: ibc.reviewourco.com). Team uses best judgment.
C. GHL sub-account > Settings > Business Profile > General Information > "Branded Domain" field: type the subdomain, click "+ Add Domain" (greyed until text is typed). GHL detects Cloudflare and can set the DNS automatically while you are logged in. STOP: human approves Add Domain and any Cloudflare authorize/connect. Screenshots 21-22.
   - Flow: Connect your domain/subdomain dialog > Continue > "Setting up your domain..." > "Your domain provider is CLOUDFLARE" (expand "Find out what records will be added": CNAME, host = subdomain, value brand.ludicrous.cloud) > "Authorize domain" = STOP: human clicks it (grants GHL access to Cloudflare). Screenshots 23-24. A Cloudflare tab then opens: "Authorize DNS records from LeadConnector" (one-time, no future access), showing CNAME <subdomain> > brand.ludicrous.cloud, DNS only. STOP: human checks the record and clicks Authorize. Screenshot 25.
   - Back in GHL the Branded Domain shows the subdomain with Modify/delete (= connected). Then click "Update Information". Known quirk: Business Phone shows "INVALID_COUNTRY" and blocks saving: retype the phone with +1 in front (e.g. +1 417-555-0123), then click Update Information AGAIN (if you don't, the domain is NOT kept), then reload and confirm it's still there. STOP: human before Update. Screenshot 26.

### GHL internal feedback form (low ratings go here, not SC Review's built-in form)
17. GHL sub-account (app.nearbycalls.com) > Sites > Forms > "Internal Feedback Form" (comes with the snapshot) > Edit.
18. Change the submit button color to the client's brand color: click the "Submit Feedback" button > gear icon > Colors & Background > Button Background > click the color swatch. If the sub-account's Brand Colors already hold the client's color (Cody's "Primary" #997747 was there), pick it. Otherwise pull a hex from the logo and add it. Typing a hex into the text box did NOT apply; use the swatch picker. Screenshots 16-18. STOP: human before Save.
19. Save, then Integrate > Share > Copy Link. Format: https://link.nearbycalls.com/widget/form/<formId> (Cody 2: .../3ExDTcDfV6YybWnpL2L6). Screenshot 19. Then back to the SC Review form editor to finish the feedback setup.
20. Branded form URL: swap the host in the form's share link: https://<subdomain>.reviewourco.com/widget/form/<formId> (Cody 2: https://ibc.reviewourco.com/widget/form/3ExDTcDfV6YybWnpL2L6). The Share tab still shows link.nearbycalls.com; the branded host works the same (tested Dec 17). Open it once to check it loads with the brand-color button. Screenshot 27.

### Point SC Review low ratings to the GHL form (hidden setting)
21. SC Review > Review Tools > Feedback Forms > Edit > Content & Flow > Private Feedback > scroll to bottom of that section > More Options > turn OFF "Show Custom Form". A "Redirect URL" field appears: paste the branded GHL form URL (step 20). Button Text defaults to "Submit Message". Screenshots 28-29. STOP: human before Save (top right).
22. Private feedback button color: Appearance tab > Colors > Buttons & Links > PRIVATE FEEDBACK BUTTON > Background swatch > type the brand hex > picker's little "Save" (only applies the color). Default is red #E53E3E; set to client brand color (Cody: #997747). Set PRIMARY BUTTON (Submit/Next) background to the brand color too (default blue #3680FF). Then main Save (top right). Screenshot 30.

### TEST the review link (every onboarding)
23. Review link = Setup tab > Form URL > Open (e.g. https://app.screview.com/review/irwin-benefit-consulting-2). Open it, click 5 stars. PASS = a new tab opens Google with the "write a review" box open, ready to type (desktop passed for Cody 2, Dec 17). Screenshots 31-32. Never post a test review: click Cancel / close the tab.
24. STOP: human. Repeat on a PHONE (the mobile link is the one that has broken before). The operator opens the review link on their own phone, taps 5 stars, and confirms the Google review box opens ready to type.
25. FAIL looks like: on iPhone the link opens the Google Maps app on the business profile (no review box). Cody 2 FAILED on mobile Dec 17 (screenshot 33), so the mobile fix below is part of the SOP.

### MOBILE FIX: custom "Google" source (under Custom Sources)
26. Get the GBP review link: Business Profile Manager (business.google.com) > avatar top-right > switch to the account with manager access (usually "Nearby Calls Team", team@nearbycalls.com; opens in a new tab) > client row > "See your profile" (opens Google Search with the owner panel) > "Ask for reviews" > "Get more reviews" dialog > Review link (https://g.page/r/<id>/review) > copy icon. Use the copy icon, do not retype (0 vs O). Screenshots 34-35.
27. SC Review (Customer view, right client) > Integrations > Custom Sources > "Add custom source" > New Custom Source dialog: Source name "Google" (NOT "Google Fixed": if the client ever adds a 2nd source like Facebook, customers see the source names on a chooser screen. With one source the chooser is skipped. Ours is the Custom Sources "Google", not the built-in Google source); Domain: www.google.com; Leave a Review URL: the "Ask for reviews" link; Logo: crisp Google logo, PNG only (Jordan has the one we use; file picker = human). STOP: human before "Create". Screenshot 36.
    - Google logo for the custom source: assets/google-g-logo-cropped.png (Google "G", cropped tight, transparent background, 960x980 PNG). Reuse it for every client.

- Step 27b (custom source DOMAIN format): the Domain field must be a full URL with https:// AND a trailing slash: `https://www.google.com/`. "www.google.com" and "https://www.google.com" both show "The domain format is invalid." (matches the placeholder https://www.yourcustomsource.com/). After Create, the "Google" custom source shows on Integrations > Custom Sources (screenshot 38).

- Step 28 (use the custom source): Review Tools > Feedback Forms > Main > Edit > Setup tab > Review Sites. TICK "Google" (the custom one) and UNTICK "Google Places" (built-in). Must show "1 active". Note: ticking shows an "Updating..." toast, so the review-site ticks may save on their own; still click the main Save top right (STOP: human OK first). Screenshot 39.

- Step 29 (re-test after the custom source): desktop 5 stars → new tab opens Google Maps with the "Share details of your experience" review box (PASS, screenshot 40); the SC Review tab shows "Thank you". Do NOT post. Then the phone test (human) on the same review link.

- Step 30 (phone re-test, human): Jordan's iPhone, Dec 17: PASS. The review link now opens Google's "Share details of your own experience" review box in the browser (search.google.com), not the Maps app (screenshot 41). Mobile fix confirmed: custom "Google" source with the g.page Ask-for-reviews link, Google Places unticked. Do this for EVERY client by default (Jordan confirmed Dec 17): skip the built-in Google Places source so nobody hits the mobile dead end.

## Auto Respond rule (SC Review) — Jordan, Dec 17
- Left sidebar > Auto Respond > "Create your first rule".
- Rule name: "Sportsman Creative Responding". Organization: leave the current one selected.
- Star ratings: leave ALL. Review sources: leave ALL selected.
- Reply type: AI reply > prompt "Local Service Business" (saved prompt).
- BEFORE RESPONDING: turn ON "Require approval". Approval email: team@nearbycalls.com (only one allowed).
- RULE: we NEVER auto-post an AI reply without a human reading it first. Sarah/team approve, or edit and then approve, each reply.
- STOP: human OK before Save.
- Auto Respond screen notes: AI Prompt is a dropdown ("Local Service Business" is the only saved prompt). The Approval Email box appears once Require Approval is ON; it is ONE text box labelled singular ("We'll send a notification to this email"). It takes ONE email only (a comma list is rejected: "A part following '@' should not contain ','"). Use **team@nearbycalls.com** (Jordan, Dec 17): the shared inbox that Sarah, and later Lisa, watch. "Delay Before Sending" (0 hours) disappears when approval is on. "Pause this rule" stays OFF. Screenshot 42.
- Saved Dec 17: rule card shows "Generate AI Reply · 1.0-5.0 Stars · Irwin Benefit Consulting 2 · Instant" (screenshot 43). Do NOT click "Old Reviews" (it would draft replies to past reviews) unless Jordan asks.

## QR codes + client hand-off (Jordan, Dec 17)
- Review Tools > QR Codes > "Create Your First QR Code". Name: Main. Type: Feedback Form (default). Feedback Form: Main (default). Leave URL slug (random, e.g. app.screview.com/qr/6f276) and Description as they are. Save (screenshots 44-45).
- Then we send the client the QR codes + their review link in a friendly "we've set this up for you" email (Cody already has his, so skipped for him). Next steps from Jordan: download/format of the QR codes (pending).
- QR downloads: on the Main card click the gold download button > download the PNG versions of: Standard QR Code, With Google Logo, Modern Style, Minimal Style (skip SVG, Elegant, Custom Design). The menu closes after each pick, so reopen it for each one (screenshot 46). Files land in the operator's Downloads folder.
- Hand-off email to the client (human sends, STOP: get OK on text + recipient): attach the 4 PNGs, explain they ALL go to the same place and are just design options for different uses (counter sign, receipts, email signature, website), and include the review link. Feedback form link = Review Tools > Feedback Forms > Main > Edit > Form URL copy icon (default https://app.screview.com/review/<customer-slug>).
- Next: copy the feedback form link and put it into GHL (Jordan to walk through).
- Store the QR PNGs (Jordan, Dec 17): Google Drive > Customers > <client business name> folder > create a folder "Review Request QR Codes" > upload all the QR PNGs there. Then attach them to the client email. (Uploading needs a human or the operator's own file picker.)

## !!! FIRST THING IN EVERY NEW GHL SUB-ACCOUNT: Reviews AI = OFF !!!
- Before ANY contact is added (ideally the very first step after the sub-account is created): Reputation > Settings > Reviews AI > Off. New sub-accounts can come up as "Auto Responses", which would let GHL auto-post AI replies to the client's Google reviews. GHL never replies to reviews for our clients; replies only go through SC Review with human approval. Check it again before importing contacts or turning on any review workflow.

## GHL sub-account: review link + Reviews AI OFF (Jordan, Dec 17)
- Reputation > Settings > Review Link > Custom Link: paste the SC Review feedback form link (https://app.screview.com/review/<customer-slug>) > Save (screenshot 47). Review Balancing stays OFF.
- CRITICAL, do BEFORE any contacts are added: Reputation > Settings > Reviews AI > select **Off** (the snapshot ships with "Auto Responses" ON). GHL never replies to reviews; replies happen only in SC Review with human approval. Selecting Off applies at once, with no Save button (screenshot 48). A "Legacy Reviews AI" agent row may show under Reviews AI Agents; with Reviews AI Off it shouldn't respond (to confirm with Jordan).
- Cody's real sub-account uses the Cody 2 SC Review link (Jordan: either works; Cody 2 is the freshly verified one).

## NiftyImages personalized review image (Jordan, Dec 17)
- What it is: the image texted to the client's customers with their first name laid over it ("Hey, Jordan") in the review request. Branded to the client: owner headshot + company vehicle, or just the logo.
- Ask the client for a photo, but DON'T let it stall onboarding: offer "we'll make something for now; send a new photo anytime and we'll swap it". Then dig through their Facebook / Instagram / website for usable photos + logo; if nothing, combine headshot + logo into a generated design.
- ALWAYS leave clear empty space (usually the bottom) for the dynamic name box. Name box: slightly TRANSPARENT background, not solid white (classier).
- Must match NiftyImages' required format + pixel size or the upload is rejected (see specs below).
- Best examples (Jordan): "SC Pers Img" (real photos + logo combined into one graphic), "Accura Tax Pers Img", "Maxx Method". Weaker (don't copy): The Best Roofing Co (logo only), Ozarks Overhead Door, Precise SMS. Screenshot nifty/00.
- Cody example (Dec 17): his site has no owner photo (stock only), so I built a logo-led design: the site's own background photo in grayscale under a charcoal overlay, the white logo, gold eyebrow "THANK YOU FOR TRUSTING US", the site tagline, a gold accent, and a gold sweep at the bottom. The bottom ~1/3 is left EMPTY for the name box. 1080x1080 JPG (~105 KB). Assets pulled from the client site's CDN (logo file IrwinLogoWhiteWideTransparent.png). Script: nifty/make_irwin_review_image.py; the preview shows the name box at ~72% white.
- DESIGN RULE (Jordan, Dec 17): the image shows SMALL in a text thread (see nifty/sms-example-*.png). Branding only: a BIG logo plus at most one short line (e.g. "Thank you for trusting us") in large type. No taglines or paragraphs. Check it by shrinking the image to ~370px wide; every word must still read. Cody v2: logo 900px wide, 60px thank-you line, tagline removed.
- OFFICIAL STEP (Jordan, Dec 17): Claude makes the review image unless the client supplied one. Claude pulls the logo, colors and photos itself (it requests access to the client's site, and the operator just clicks Allow on the card). The fallback is the operator dropping in the files. Maximize what Claude does, to minimize team training. Claude can't generate photoreal AI images (no image model); for an "AI blend" look the options are ChatGPT by hand, or a future image-API hookup.
- Nifty steps: Dashboard > Create new image > Personalized Image > "Drop a background image" / Upload Image (HUMAN: file picker, choose the approved JPG) (nifty/01). No size rule shows on this screen; 1080x1080 JPG ~105 KB used for Cody.
- NIFTY SIZE LIMIT: the canvas can be at most 1000 x 1000 px. A larger upload shows "Resize This Image?" > click "Resize and continue" (nifty/02). Going forward, export review images at 1000x1000 so the dialog never appears.
- Name box (Jordan): a semi-transparent rounded Shape in the empty bottom area; on top of it a Merge Tag text reading "Hey, <first name merge tag>"; fallback text "Valued Customer".

### Nifty name box (built Dec 17, Cody)
1. Add Element > Shape (rectangle): Color #FFFFFF, Corners 20, no border. Layer "..." > Opacity 75. Place it in the empty band under the gold rule (about canvas y 540-680 on 1000x1000), width ~80% of canvas, centered.
2. Add Element > Merge Tag > tag "name" (URL param ?name=) > Insert Tag.
3. Text box: type "Hey, " before the [name] chip.
4. Fallback toggle ON, fallback text "Valued Customer".
5. Font style: Bold, color #1C1C1F (type hex in the picker's hex box, then Tab to apply; typing in the Color field alone doesn't apply), align center, vertical middle. Size 100 is fine because More font options > Shrink to fit is ON by default (long names shrink to fit).
6. Drag the text into the shape; pull the text box sides in ~30px each so text doesn't touch the box edges.
7. Preview, then STOP: human OK before Save.
Screenshot: nifty/04-name-box-built.jpg
8. LONG-NAME TEST (Jordan, Dec 17): we only send FIRST names. Make the text as big as possible while a long first name still fits on one line. Test "Preview as" with Bartholomew, Christopher, Maximilian, a short name (Bo), and "Valued Customer" (the fallback). Type the name, press Enter, wait a second (canvas lags one step).
   Final Cody layout: shape ~92% of canvas width (x 40-960), ~160 tall; text box ~3-4% narrower than the shape each side; font 100px. Bartholomew/Christopher fill the line at 100px, short names stay 100px, "Valued Customer" shrinks slightly via Shrink to fit. Screenshot: nifty/05-long-name-test.jpg
9. Text ends with "!" ("Hey, [name]!"), Jordan's standard. Fallback = "Friend" (Jordan, Dec 17: these go to OUR CLIENT'S customers, e.g. Cody's Medicare clients, so "Neighbor" was too folksy; "Valued Customer" too stiff). Fallback should almost never show.
10. Save > Image name "<Business Name> - Review Request" > Save. Lands on Image Tag page with the dynamic URL, e.g. Cody: https://img1.niftyimages.com/n6nh/qdhf/pe9l?name=MERGE_TAG (replace MERGE_TAG with the GHL first-name merge field). Screenshot nifty/06-saved-image-tag.jpg
11. GOTCHA: Nifty's fallback replaces the WHOLE text element, not just the tag. So the fallback must be the full line: "Hey, Friend!" (NOT just "Friend"). Verified live: ?name= (blank) shows "Hey, Friend!", ?name=Jordan shows "Hey, Jordan!". To edit later: image page > Edit > Edit Image > select text layer > change > Save (URL stays the same).
12. TEST the live URL in a browser after saving: <url>?name=Jordan and <url>?name= . Screens: nifty/07-live-hey-jordan.jpg, nifty/08-live-fallback.jpg

## GHL Custom Values (Settings > Custom Values) — Jordan, Dec 17
Only change the VALUE column. Never touch Name, Folder or Key. Example of finished set: reviews-screens/49-accuratax-custom-values-EXAMPLE.png. Cody's start (all blank from snapshot): reviews-screens/50.
- Nifty step first: on the Nifty image's Image Tag page, copy ONLY the URL: from https:// through MERGE_TAG. NOT the <img src=" opening or the " /> closing (screenshot nifty/09-image-tag-copy-url-only.png). Then replace MERGE_TAG with {{contact.first_name}}.
- 01 Google Review Link = SC Review feedback form link (https://app.screview.com/review/<slug>)
- 02 Logo Link (400w x 160h) = logo sized EXACTLY 400x160 (transparent PNG, padded), uploaded to GHL Media Storage in the sub-account, then copy its URL. Use a dark-text version (shows on white).
- 03 Nifty Personalized Image = https://img1.niftyimages.com/<id>?name={{contact.first_name}}
- 04 Business Owner First Name = owner's first name ("Hey, this is Cody")
- 05 Business Name For Texts & Emails = business name as customers know it
- 06 Domain After The @ = client's email domain, used for reply-to. OPEN: clients with only @gmail (Cody) — Jordan to decide.
- 07 = 0 (turns OFF the system nagging the client about low review volume; Jordan doesn't want it)
- 08 = No (we don't run referral asks yet)
- 09 = leave BLANK (system calculates)
- 10 Nearby Calls / 11 team@nearbycalls.com / 12 app.nearbycalls.com (same for every client)
- How to edit: row "..." (far right) > Edit > type in Value > Update. Name and Folder fields are in the same dialog: DON'T touch them. The table may not refresh after Update; the green "Custom Value updated successfully" toast confirms. Reload to see. Screens 51-53.
- 06 for Cody = reviewourco.com (Jordan, Dec 17): clients without their own domain use OUR sending domain mail.reviewourco.com, so the "after the @" value is reviewourco.com (no "mail.").
- 02 logo: Claude can't upload files through Chrome (file picker = human). Operator uploads the 400x160 PNG to Media Storage and pastes its URL.

## Email sending domain (agency level) — Jordan, Dec 17
1. In the sub-account, click the account switcher (top of left menu) > "Switch to Agency View" (screen 54).
2. Settings (bottom left) > Email Services (55) > top tab "Sub-account Settings" (56).
3. Pencil icon at far right of the client's row > Provider stays "Leadconnector" > Domain dropdown = mail.reviewourco.com (57) [UPDATE Dec 21, Jordan: mail.reviewourco.com for EVERY new client, even if they have their own domain].
4. STOP: human OK > Save. Toast "Successfully Updated Domain", row shows the domain (58).
Custom value 06 must match: reviewourco.com (the part after mail.).
Note: Accura Tax has "Email Verification" toggled ON in this table; others OFF. Not part of Jordan's steps; ask before changing.
- 02 Logo, done Dec 17: Jordan uploaded irwin-logo-400x160.png to GHL Media Storage (+ Business Profile logo "to be safe"). Click the file > preview shows Copy link; URL format https://files.leadconnectorhq.com/file/<id>/<name>.png (screen 59). Cody's: https://files.leadconnectorhq.com/file/6b24674efd32cd4cdb31fcdf/irwin-logo-400x160.png. All 12 custom values now set.
- LOGO RULE (Jordan): use the dark-text 400x160 logo in SC Review too (looks better on the white form). Upload it at customer creation so the form picks it up automatically.

## EXTRA NOTE (not main SOP): changing a client's logo in SC Review AFTER setup
1. SC Review Agency view > Customers > Organizations (NOT Manage Customers) (screen 60).
2. Find the client's card > Edit (lands on org page with "Default Location") (61).
3. Top right: "Update Organization" (not Manage Users / Create Location) > Upload a file > select it > STOP human OK > Save (62).
4. GOTCHA: the feedback form does NOT update automatically. Review Tools > Feedback Forms > Edit "Main" > Appearance > Branding & Identity > pick the new logo (already listed) > Save (63). New logo shows a bit smaller; fine.

## Review Request Enrollment Form (GHL, built Dec 17 for Cody; remove from SOP once snapshot v2 has it)
1. Sites > Forms > Builder > + Add form > Start from Scratch > Create.
2. Delete First Name, Last Name, the consent checkbox block, and the Privacy/Terms footer.
3. Add Full Name (placeholder "Full Name"). Phone and Email: placeholders "Phone"/"Email", Required OFF (matches Accura Tax).
4. Add an Html element > Edit HTML > paste the header HTML (logo = custom value 02 URL, heading "Review Request Enrollment Form", intro paragraph naming the business, "Enter your customer's info:") > Yes, Save. Drag it to the top (it moves one slot per drag).
5. Submit button: Content text "Add them to the campaign!" (triple-click the text box to replace; Backspace keys don't work there). Colors & Background > swatch > + Add > type the brand hex in the HEX box > Tab > click OUTSIDE the picker (the X reverts the color). Full Width ON.
6. Click the pencil by "Form 1" and rename "Review Request Enrollment Form".
7. STOP: human OK, then Save. An "Alert! Third-party scripts in HTML block" pops up: click Proceed (our block is plain HTML, no script).
8. The "Script Added!" tag in the builder is editor-only; the live form (Preview) doesn't show it. Screens: reviews-screens/64-enrollment-form-built-unsaved.jpg, 65-enrollment-form-live.jpg.

## Form workflow "Internal Form - Add Contact To Campaign" (built + published Dec 17 for Cody, Jordan OK)
- Automation > Workflows > Create workflow > Start from Scratch. Rename via pencil.
- Trigger: Form submitted > Add filters > "Form is" > Review Request Enrollment Form > Save trigger.
- Action: Add to workflow, name "Add to Workflow - Review Request", workflow "01. Review Requests (Reactivation & Normal)", Pass input trigger parameters OFF > Save action.
- STOP: human OK, then top Save, then Draft→Publish toggle ("Workflow is now published and live").
- Note: new workflows land at the root, not inside "1. Review Workflows"; move them into the folder.
- Jordan (Dec 17): 01 Review Requests and 04 Contact Created stay DRAFT until the very end of the setup. How they go live depends on whether the client gets a reactivation campaign to their existing list or only new contacts as they're added.

## Chat widget inquiry workflow (built + published Dec 17 for Cody, Jordan OK)
- Trigger: Customer replied > Add filters > Reply channel > Chat widget > Save trigger.
- Action: Send internal notification > Type Email > To User Type: Custom email > team@nearbycalls.com > Subject "New <Business> Lead" > Message: intro line + Contact Name {{contact.name}} / Contact Phone {{contact.phone}} / Message {{message.body}} > Save action.
- STOP: human OK, then top Save + Publish. Then move both new workflows into "1. Review Workflows".

## Remaining steps (Jordan, Dec 17 evening)
1. Check over everything.
2. Review repurposing: Marketing tab > connect the client's Google Business Profile > set it to post 5-star reviews as GBP posts, once a week (Mon or Wed). If the client wants, also connect Facebook/other socials.
3. Then turn it on (publish 01 Review Requests / 04 Contact Created depending on reactivation vs new-contacts-only).
Jordan may add steps after a fresh look.
- GOTCHA (Dec 21): workflows created from inside a folder land in that folder, but the folder's list may NOT show them (only the 7 snapshot ones appeared). Use the Search box on the Workflows list to find them.
- Also: GHL lists (Forms, Workflows) can show stale data; refresh the page before assuming something is missing (Jordan, Dec 21).

## Go-live sequence (Jordan, Dec 21)
1. Operator connects the client's GBP in Marketing > Social Planner (GBP > + Connect, Google sign-in = human). Later ASK the client whether they also want Facebook/other accounts connected for 5-star review posts.
2. Set up review repurposing (5-star reviews -> GBP post weekly, Mon or Wed).
3. Look over every piece. If all good, PUBLISH 01 Review Requests.
4. NEVER publish 04 (Contact Created -> enroll in 01) unless there's no other way to enroll contacts (e.g. odd CRM integration with no trigger). It sends a review request to EVERY new contact. Form-based or source-based (e.g. Contact created + source QuickBooks) enrollment uses its own small workflow instead.
5. Test: operator submits the Review Request Enrollment Form with THEIR OWN name/phone/email -> Internal Form workflow -> 01. Check the text/email/Nifty image/review link end to end.
6. If all good: DELETE the operator's test contact, then send the client the form (+ review link/QR codes).

## Review repurposing setup (Jordan, Dec 21)
1. Marketing > Social Planner > + Socials / GBP > Connect (human does Google sign-in). GOTCHA: OAuth may loop in one browser; try the other (Chrome looped, Safari worked for Jordan).
2. Reputation > Settings > Integrations: the GBP from step 1 shows at top ("<Business> - Connect account"). Click Connect account (human) so GHL can import reviews. (screens 71, 72)
3. Marketing > Social Planner > Planner > New Post (blue, top right) > Post reviews > Review source: Google Business Profile > ... (STOP: human checks before saving so nothing posts by accident)
   - What you'll see (Jordan, Dec 21): after Connect, the Google card drops lower on the page and only shows "Settings". Settings > Integrations lists Google + Google Calendar "connected as team@nearbycalls.com". That's normal: GHL connects the whole Google login to the sub-account, but only what's linked syncs. Search "Google" there: Google Business Profile shows the client's page. Google Calendar > "Connected calendars: no connection found" = none of our calendars come in. Don't link any calendar.
   Step 1 settings: Review source Google Business Profile; rating 5 stars; social account = client GBP (+ FB etc. if client wants); Max posts 1; Feed; Every week, Monday 10:00 AM (or Wed). (screen 73)
   Step 2 background: Claude generates a 1080x1080 gradient in the client's brand colors (e.g. Irwin gold #997747 -> charcoal #1C1C1F, diagonal) into review-post-backgrounds/; operator downloads it and uploads via "Add image" (Claude can't use file pickers). (screen 74)
   Background must include the client's logo in the BOTTOM FIFTH (y 864-1080 of 1080) so it shows below the review card (Jordan, Dec 21). Use the light/white-text logo version on dark gradients; a top-to-bottom gradient keeps the bottom darkest so the logo pops. Cody: review-post-backgrounds/irwin-review-bg-vertical-logo.png.
   Step 3 (Jordan, Dec 21): screenshot the Content preview card (zoom/crop to just the post) and put it in the client hand-off email: "Here's what your 5-star reviews will look like on your Google profile. Want them on Facebook/Instagram too? Connect them here and we'll post there as well." (screen 75)

### Review posts, step 3 captions (Jordan, Dec 21)
- Don't leave the caption blank and don't use one caption every week. Use **Caption variations** (the "1 +" tabs above the caption box): GHL allows **max 4**, and rotates them.
- Claude writes 4 short thank-you captions per client from their business type. No claims, prices or regulated topics (e.g. no Medicare wording for insurance agents).
- Other step 3 settings left at defaults: Full author name, Inter 32px, text #000000, stars #FDB022, white card.
- STOP before **Create post**: operator/Jordan approves, since it schedules real GBP posts.
- Screens: reviews-screens/76-post-reviews-step2-selected.jpg, 77-post-reviews-step3-content.jpg.
- After Create post: lands on Social Planner > Content > Review tab, rule shows "1 Post, Every Week 10:00 AM", Status Active (screen 79). Cody's rule created Dec 21 with Jordan's OK.
- Client email image: zoom-screenshot the step 3 Content preview card BEFORE clicking Create post (screen 78). It shows GHL's sample review ("Dexter Wordsmith"), so call it an example in the email.

### Enrollment form: success message (Jordan, Dec 21; missed on Cody's first build)
- Form builder > Settings tab > On Submit > Message. Replace GHL's default "We appreciate your feedback!" with:
  - **Your customer has been added and more 5 star reviews are coming your way!** (bold)
  - (blank line) Refresh this page to enroll another contact.
- Tip: cmd+A + Delete in the editor, type both lines, then triple-click line 1 and hit B. STOP for OK, then Save (+ Proceed on the third-party script alert).

### Test run: skip the 2-hour wait (Jordan, Dec 21)
Workflow 01 holds new contacts at "Wait 2 Hours (or event delay)" (No Review branch). When testing:
1. Open 01 > Builder, scroll to the No Review branch. A small blue badge (person icon + "1") sits just above the Wait 2 Hours step (screen 80). Click it.
2. Right panel "Action statistics > Active contacts in this step" lists the test contact (screen 81). Tick the box left of YOUR test contact only.
3. Above the list: running-person icon = "Move selected contacts to next step" (trash can next to it = remove, don't use). Click the running person.
4. Confirm "Move all selected contacts in this step to next step" > blue **Move all** (screen 82). The step is now empty (screen 83) and the SMS Review Request goes out.
5. Check the text + email on your phone/inbox, then delete your test contact.

### Test-run findings (Dec 21, Cody)
- SMS + email review requests are NOT edited in workflow 01: the "Review request" actions point to Reputation > Settings > SMS Requests / Email Requests (templates, retries, sender).
- iPhone may color the short review link only up to an underscore (…/l/j13vHQu_d shows "d" in white). It's still one link; not a template problem.
- Clients without their own domain: email arrives From "Review Us", reply-to info@mail.reviewourco.com (Gmail default sender can't be used). Jordan, Dec 21: that's FINE, leave it (Accura Tax works this way). No per-client sending domain needed.
- Operator test check: text arrives from client's number with Nifty "Hey, <name>!" image; email "Question for <name>"; tap the link > SC Review star page > pick 5 stars > confirm it forwards to Google. Then delete your test contact.

### Reputation > Settings > SMS Requests: CHECK EVERY CLIENT (Jordan, Dec 21)
- When to send = Immediately. Until clicked, repeat every = **3 Days** (snapshot ships "Custom 1 Days": WRONG, fix it). Maximum retries = **2** (initial + Follow Up #1 + #2, then stops) unless the client asks to be more aggressive (then 3).
- Changes AUTO-SAVE (no Save button; verified by reload). Cody fixed Dec 21.
- Email Requests tab has the same fields (Cody: Custom 1 Day, max 3): confirm with Jordan what email should be.
- Ignore the "Donate A Meal" templates (unused).
- SMS copy: keep each message <= 2 segments with a real name + business + link. Use straight apostrophes (') not curly (’): a curly quote switches the whole text to UCS-2 (70 chars/segment instead of 160).
- Never write 'last message/we promise' in a follow-up: retries 4+ reuse Follow Up #1/#2 (Type column: #1 = Retry 1 & 4, #2 = Retry 2 & 5, #3 = Retry 3). (Jordan, Dec 21)
- Email Requests: same rule (Jordan OK Dec 21): Immediately / every 3 Days / max retries 2. Cody set + verified by reload.
- NEW SMS follow-up copy (Jordan approved Dec 21, live in Cody; use in master/snapshot). Initial Review Request unchanged.
  - Follow Up #1: Hi {{contact.first_name}}! We know life gets busy, so no worries if you haven't had a chance yet. If you loved working with {{custom_values.business_name}}, a quick review would mean a lot: {{reputation.review_link}}
  - Follow Up #2: Hi {{contact.first_name}}, just a friendly reminder from {{custom_values.business_name}}. If you have a minute, your review helps other folks find us. Thank you either way! {{reputation.review_link}}
  - Follow Up #3: Hi {{contact.first_name}}! Hope all is well. If you enjoyed working with {{custom_values.business_name}}, we'd be so grateful for a quick review whenever you have a moment: {{reputation.review_link}}
  - Edit path: SMS Requests > Manage Your SMS Templates > pencil > "SMS sent to the user" > Save. Note: Follow Up #1 and #3 have "Request with Image" ON (no image set); #2 OFF.

## Owner Test workflow: FIRST DRAFT (superseded: see "Owner Test — final build" below)
Purpose: show the client (business owner) exactly what their customers get, without enrolling them in Reputation follow-ups.
- Name: "08. Owner Test (Send Client A Sample Review Request)", in folder "1. Review Workflows". Screen 84.
- Trigger: Contact tag added = "owner test".
- Action 1 SMS "Sample Review Request (same as client's first text)": same copy as Initial Review Request but with custom values only:
  "Hi {{contact.first_name}}! This is {{custom_values.business_owner_name}}, if you loved working with {{custom_values.business_name}}, would you mind leaving us a review? We really appreciate it! Here's the link: {{custom_values.google_review_link}}"
  Attachment URL: {{custom_values.text_1_image_link}} (GHL shows "Invalid format, Twilio may throw in error": expected, it can't preview a custom value; confirm on first real send).
- Action 2: Wait 1 minute.
- Action 3 SMS "Nearby Calls explainer text": "Hi, this is the {{custom_values.01_your_agencysaas_business_name}} team and we just sent you that text so you could see a test of how the system works and what your clients will see. If you have any questions, reply to the email we just sent you and we'll be happy to assist!"
- Action 4: Remove contact tag "owner test" (so it can be re-run).
- Uses custom value 01 link, NOT reputation.review_link, so no Reputation retries fire for the owner.
- SOP step: after go-live, add the client's own contact (their cell) and tag "owner test". Send the hand-off email first (the explainer text points to it).
- Snapshot: include this workflow (generic, custom values only).

## Follow-up templates image (Dec 21)
- Rule (Jordan): Nifty image on the FIRST text only. Follow Up #1/#2/#3 "Request with Image" OFF. Done in Cody's account Dec 21 (verified FU1 after reload).

## Branded Domain per sub-account (Jordan, Dec 21) — REQUIRED; the "Review subdomain" steps A-C above stay the source of truth
Why: Reputation review-request links are trigger links; without a Branded Domain they show link.nearbycalls.com. NEVER change the agency API domain (A2P intake forms etc. must stay on a Nearby Calls domain). One subdomain per client on reviewourco.com (business name, or initials if long: Cody = ibc.reviewourco.com). SC Review uses a different domain (screview.com, e.g. ibc.screview.com), so no clash.
- KNOWN GHL GLITCH (Jordan): after the domain connects, Update Information won't save until the Business Phone is retyped with the country code (+1 ...). Retype it, then CLICK Update Information AGAIN. If you skip that second save, the domain silently does not stick (this happened to Cody on Dec 17: field was blank Dec 21, links went out on link.nearbycalls.com).
- Then RELOAD the page and confirm Branded Domain still shows the subdomain with Modify/delete (screen 93).
- Operators should be signed into Cloudflare (Google, info@sportsmancreative.com); the Cloudflare popup may still ask a human to sign in (89). Authorize page = 90.
- Final check: send a test review request; the link must start with https://<subdomain>.reviewourco.com.
- Dec 21 history: I briefly set Cody to ibcreviews.reviewourco.com (screens 85-92), then switched back to ibc.reviewourco.com and saved; verified after reload. The leftover Cloudflare CNAME "ibcreviews" is unused (can be deleted).

## Owner Test link = trigger link (Jordan, Dec 21)
- Don't use the Reputation "Send Review Request" action in the Owner Test (it would enroll the owner in the follow-up sequence). Instead: Marketing > Trigger Links > Add Link: Name "Review Link (Owner Test)", Link URL {{custom_values.google_review_link}} (custom value, so it stays generic in the snapshot) > Save (screens 94, 95). Cody's key: {{trigger_link.oVd0LWmMtvA8lkwfeR19}}.
- In the Owner Test's first SMS, replace {{custom_values.google_review_link}} with the trigger link (insert via the trigger link picker), so the owner sees the same branded <subdomain>.reviewourco.com tracked link customers get.
- Snapshot: include the trigger link (check it imports and the workflow still points at it).

## Owner Test — final build + how to send it (Jordan, Dec 21)
Workflow "08. Owner Test (Send Client A Sample Review Request)", PUBLISHED Dec 21 in Cody's account:
1. Trigger: Contact tag added = "owner test".
2. Safety wait 10 minutes (Jordan's rule: put a wait before any action in tag-triggered workflows, so a mistaken tag can be undone).
3. SMS "Sample Review Request" = client's first text, custom values only, link = trigger link "Review Link (Owner Test)", Nifty image attached ({{custom_values.text_1_image_link}}).
4. Email "Sample review request email (same as client's first email)" (added Dec 21): From name "Review Us", From email info@mail.{{custom_values.9_email_sending_subdomain_after_the_}} (= info@mail.reviewourco.com; CONFIRM on first test that GHL resolves the custom value, else type the address), subject "Question for {{contact.first_name}}", body = Reputation "Review Request (plain text)" wording with owner/business custom values; "Click here to leave a review." links to the trigger link. Built via the editor's </> source code button.
5. Wait 1 minute.
6. SMS "Nearby Calls explainer text" (reworded Dec 21, Jordan): "Hi, this is the {{custom_values.01_your_agencysaas_business_name}} team! We just sent you a sample text and email so you can see exactly what your customers will get. Questions? Email us at [custom value 11, insert via picker] or call/text us at 417-815-5774." (Not "reply to the email": client would think we mean the reviewourco email. Not "reply to this text": replies land in the client's GHL inbox.) 417-815-5774 = Nearby Calls call/text number.
7. Remove tag "owner test".
Screens 96 (built), 97 (saved), 106-107 (email step), 108 (explainer), 98 (Draft/Publish toggle top right: click it so it shows Publish), 99 (published notice).
- Unsaved builder work is LOST if the tab navigates away. Click Save (top right) early; Saving with the toggle on Draft sends nothing.

HOW TO SEND THE OWNER TEST (operator):
1. Send the client the hand-off email first. Keep the timing generic (Jordan): e.g. "You'll be getting a sample review request shortly, so you can see exactly what your customers will get." Don't promise "10 minutes" (operator may not tag right away).
2. Add the contact and tag it (Jordan, Dec 21: detailed, with screens):
   a. Left menu Customers (Contacts > Smart Lists > All). Search the name first; if they exist, open them and skip to d. Otherwise click "+ Add Contact" (screen 100).
   b. Add Contact panel (101): First name, Last name, Email, Phone (click INSIDE the "Enter phone number" box, type 10 digits; it adds +1 itself). Leave Contact type, Time zone and DND alone (102). STOP: check the spelling of email + number with the requester before Save.
   c. Click Save (bottom right). The contact page opens.
   d. Next to "Tags" click the small blue + (103). In "Select tags", click the search box, type owner test, click the "owner test" chip so it shows a check mark, then click Apply (104). Do NOT create a new tag with a different spelling.
   e. The contact now shows "Tags (1) owner test" (105). That's it: the 10-minute safety wait starts now. Note the time.
   For the operator's own first test, use your own cell + email; afterwards DELETE your contact (contact page > trash icon next to the name > type DELETE > Delete contact; screen 109; restorable for 60 days). The contacts list can keep showing it until you reload the page.
3. ~10 minutes after the tag, the client gets the sample text (with their Nifty image) + sample email and, 1 minute after, the Nearby Calls explainer text. No follow-ups fire (it is not a Reputation request).
Tagged the wrong person? You have 10 minutes: open the contact > Actions/workflows > remove them from "08. Owner Test", or open the workflow and remove them from the Safety wait step. Then remove the tag.
Operator test of the workflow itself (first time per account): tag YOURSELF first, check both texts + that the link starts with https://<subdomain>.reviewourco.com, then delete your contact.

## Client-facing form links use the Branded Domain (Jordan, Dec 21)
After the sub-account Branded Domain is connected, EVERY GHL link we hand the client or their customers must use it, not link.nearbycalls.com:
- Enrollment form for the hand-off email: https://<subdomain>.reviewourco.com/widget/form/<form id> (Cody: https://ibc.reviewourco.com/widget/form/VXfyI2fRGsAvzGUArhGz, verified loading Dec 21).
- Private feedback form (low ratings) linked from SC Review: same swap; check SC Review's redirect URL.
Quick check: open the URL in a browser, confirm the logo + fields load.
Also: replying to a review text creates/tags a contact "replied" and fires workflow 02 (auto-reply: unmonitored line, contact the business). Delete the operator's reply-test contact too.

## Private feedback form needs a logo header (found Dec 21)
- The snapshot's "Internal Feedback Form" has NO header or logo. Clients' customers see a bare form after a low rating.
- Fix: Sites > Forms > Internal Feedback Form > scroll the left panel to Customized > drag **Html** to the very top (drag it up again if it lands mid-form) > Edit HTML > paste the header below (swap in the client's logo URL from custom value 02 and the business name) > Yes, Save > STOP: show Jordan > top Save > Proceed on the scripts alert.
- Header used for Cody (Jordan OK, saved + verified live Dec 21 5:32 PM). GHL shows an "Alert! Third-party scripts" box on Save: click Proceed (our HTML is just an image + text).
  `<div style="font-family:Inter,Arial,sans-serif;color:#111827;"><div style="text-align:center;margin:10px 0 30px;"><img src="LOGO_URL" alt="BUSINESS NAME" style="max-width:100%;width:400px;height:auto;"></div><h1 style="font-size:28px;font-weight:700;margin:0 0 16px;">We'd love your feedback</h1><p style="font-size:16px;line-height:1.6;margin:0 0 20px;">Thank you for taking a moment to tell us about your experience. Your feedback goes straight to our team and helps us serve you better.</p></div>`
