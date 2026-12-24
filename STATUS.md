# Wesley Chapel Cooling Pros: Status

**Last updated:** 2026-12-24
**Full log:** RECORD-REGISTER.md · **Plan:** PLAN.md

| | Step | State |
|---|---|---|
| Previous | Step 3: Build 1 (home, 4 services, hub, legal and trust pages) | Done, audit 0 issues |
| Current | Step 4: Semrush check of page overlap and Build 2 keywords | Done |
| Next | Step 5: Build 2, six more service pages | Waiting for owner's go-ahead |
| Coming | Build 3 locations, Build 4 blog and glossary, then launch | Planned |

## Working rules
- Update STATUS.md and RECORD-REGISTER.md after every step or build, then push all files to `main`.
- Follow the criteria docs and LeadSmart referral wording. No 24/7, license or years-in-business claims.
- Use Semrush in the owner's Chrome browser for this project.
- Put external source links and internal links in the text, on the relevant words.

## Build and deploy
- Build: `python3 _src/build.py` (writes `/public`). Audit: `python3 _src/audit.py`.
- Cloudflare Pages: no build command, output directory `public`. `functions/` runs the contact form.
- Form variables: RESEND_API_KEY (secret), LEAD_TO_EMAIL, LEAD_FROM_EMAIL.

## Open items (owner)
- Buy acrepairwesleychapelfl.us (available on 2026-12-24).
- Decide whether the brand is too close to "Wesley Chapel A/C Company", a business listed on Yelp, before buying the domain.
- Real phone number to replace (800) 555-0199. Do not launch with the placeholder.
- Confirm the LeadSmart call flow announces recording at the start. Florida needs everyone's consent.
- Confirm Anjam Javed as the owner named on the legal pages.
- Have a Florida lawyer confirm the referral wording is enough under the contractor advertising rules.
- Photos: Build 1 uses drawn diagrams. Pexels photos can be added in Build 2.
