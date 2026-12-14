# MAKRENS parent, Consulting and Sidey: private preview handoff

Branch: `consulting-preview` (nothing here is published; `main` is untouched and is what makrens.com serves).

## What changed

| Area | Change |
|---|---|
| Parent `/` | New brand-led homepage: purpose, two offering cards (Consulting, Sidey), three-step way of working, principles, about, closing choice. Keeps the existing look (pale ground, Source Serif headlines, blue actions, teal mark) and the Cloudflare visit counter already described in `privacy.html`. |
| Sidey `/sidey/` | The previous homepage, moved whole with paths fixed. Copy, status labels, beta/download links and privacy/terms links preserved. Canonical is now `https://makrens.com/sidey/`. Added a "By MAKRENS" link back to the parent. |
| Consulting `/consulting/` | New separate, independently deployable site (own CSS, fonts, brand files, scripts): Home, Services, Approach, Demonstrations, About, Contact, Enquiry privacy notice. `noindex` while in preview. |
| MC mark | `consulting/brand/`: colour, one-colour and reversed SVG; horizontal lockup (wordmark converted to outlines, no font needed); square master/favicon; PNG 256 and 512; `favicon.ico` (16/32/48), 32px and 180px touch icon. Draft only, not trademark-cleared. |
| Demonstration | Purchase-request prototype with fictional data, runs in the browser, nothing stored or sent. |
| Sitemap | Adds `/sidey/` (a real public page once merged). Consulting pages are not listed. |

## Routes and old links

| Old address | Now |
|---|---|
| `/` | New parent homepage |
| `/#sidey`, `/#how`, `/#trust`, `/#faq`, `/#help`, `/#journey`, `/#grows`, `/#scope`, `/#forms`, `/#obstacles`, `/#believe`, `/#bandone` | Browser-side redirect to the same fragment on `/sidey/` (`assets/site-links.js`, fragments never reach the server) |
| `/#products`, `/#contact`, `/#mission` | Stay on the parent: offerings, closing choice, purpose |
| `/privacy.html`, `/terms.html` | Unchanged |
| `/consulting/`, `/consulting/services/`, `/approach/`, `/demo/`, `/about/`, `/contact/`, `/privacy/` | New |
| `makrens.com/consulting` short link | Not created. If wanted, a temporary redirect to the approved consulting address after launch approval. |

## Where the sites will live (configuration)

* Parent and Sidey: `assets/site-config.js` holds `parent`, `sidey`, `consulting`. Preview values are same-host paths.
* Consulting: `consulting/js/site-links.js` holds `parent` and `sidey`.
* Links carry a working preview `href`, so nothing breaks without JavaScript.
* **Before launch** set the approved final addresses in those two files (for example `consulting: 'https://consulting.makrens.com/'` once that site exists and you approve it). Do not point production at an address that does not exist yet.
* Consulting canonical links use the proposed `https://consulting.makrens.com` (`ORIGIN` in `tools/build-consulting.py`). Change it if the final address differs.

## Build, preview, roll back

* No build step for the parent and Sidey: they are static files.
* Consulting pages are generated: edit copy in `tools/build-consulting.py`, run `python3 tools/build-consulting.py`. MC assets: `python3 tools/build-mc-assets.py` (needs `fonttools`, `Pillow`, `rsvg-convert`).
* Preview: `python3 -m http.server 8765` from the repo root, then open `http://127.0.0.1:8765/`.
* Roll back: nothing is live. To undo after launch, revert the merge commit, or `git checkout main -- index.html` and remove `sidey/` and `consulting/`.
* Deploying Consulting on its own hostname: publish the `consulting/` folder as the root of a separate Pages/hosting project (it carries its own fonts, brand files and scripts), then add the DNS record you approve. Remove the `noindex` (`NOINDEX = False` in the builder) and add its sitemap only at launch.
* **Gate:** merging this branch to `main` as-is would make `/consulting/` reachable on makrens.com (hidden from search by `noindex`). Merge only when you are happy with that or have moved the folder.

## Checks run

* 11 pages at 360, 768 and 1280 px: no horizontal overflow after fixes; no console errors on the new pages.
* All 45 internal links resolve; legacy fragments map as above.
* One `h1`, no skipped heading levels, labelled controls, skip links, visible focus, reduced-motion respected.
* Text contrast on the new tokens passes WCAG AA (lowest ratio 4.54:1).
* MC mark: at 24 px tall, M and C stay separate and the C stays open (checked in a rasterised view).
* Demonstration scenarios tested: missing values, bad amount (text kept), duplicate submission blocked, requester blocked from approving, approve and reject (reject needs a reason), failed notification with manual follow-up, CSV export (formula-safe).

## Limitations

* The Consulting contact is an email link, not a form: there is no configured backend, so nothing pretends to send. Delivery to `contact@makrens.com` has not been tested and no message was sent.
* The demo's "roles" are a switch, not sign-in; it is a prototype, not a production system.
* Not verified here: installer download link (not downloaded or run), Cloudflare counter (blocked in the build sandbox), real-device testing, trademark status of MC.
* `assets/ui/ui.js` returns 404 on the existing site (also on live `main`); harmless today, listed for tidying.

## Decisions needed from the owner

1. Final spelling (MAKRENS and MAKRENS Consulting assumed) and consulting address (`consulting.makrens.com` proposed).
2. Founder introduction: verified name, relevant experience, reason for starting. The section is hidden until supplied.
3. Which services you may advertise now, capacity, and whether "By enquiry" is the right status label.
4. Contact: confirm the inbox, who receives enquiries, retention and deletion practice (the privacy notice is a draft describing email-only handling).
5. Sidey status label ("Private beta"), platforms and claims, unchanged from the current site.
6. Whether to show the Consulting demonstration publicly now.
7. Your nine-area list was used as follows: business consulting, automation and integration, websites and digital solutions, data and decision support, and maintenance and support appear on the Consulting services page ("Areas we can help with"). Digital assistance is Sidey. Software products, service access and coordination, and everyday services and physical products appear on the parent only as directions being explored, not services. Please confirm you can deliver data and decision support (dashboards, reporting, analysis) and procurement improvement now, or tell me to remove them.
8. Internal price hypotheses were left out of all public files on purpose.


## Consulting theme (updated)
MAKRENS Consulting now has its own look: deep ink and amber (#0B1626, #13263D, #C26A12 / #E8A04A on dark), Lato headlines, photographs in `consulting/img/` (credit: Yan Krukau, Edmond Dantes, Artem Podrez on Pexels; they illustrate the work, not clients), and motion in `consulting/js/motion.js` plus CSS (flow diagram, before/after, timeline). Motion respects prefers-reduced-motion; content is visible without JS. No metrics or counters.

### Theme v3 (supersedes the ink/amber note above)
Operations-desk look: warm paper #F5F2EB, ink #1C2024, one rust accent #A8401A, IBM Plex Sans and Mono (OFL, in consulting/fonts). Ledger-style hairline rules and mono section numbers are the signature. No gradients, glows, shadows or looping animation; motion is a one-time entrance, a once-drawn connected path, and a short scroll fade, all off under reduced motion.
