# Website engineering and launch readiness

15 December 2026 · Candidate for Wednesday evening, 16 December 2026

**Design approved. Website-only deployment candidate.** Branch `website/launch-redesign` starts at `main` commit `77776b5456fbd46090e8c6192c961f5f9a2f8cfa`. Work is local and uncommitted. No push, merge, package publication or deployment occurred.

## Implementation and file inventory

- Added `website_src/` with the shared HTML layout, homepage, Kitten, Substrate, licensing, contact, both public licence texts and three local assets. The existing logo comes from the documentation images. CNAME moved from `docs_src/` to `website_src/` and remains at the publication root.
- Updated `mkdocs.yml`, `docs_src/index.md`, `features.md`, `getting-started.md` and `developer-tools.md` under the documentation source tree. Preserved the old homepage as `preview-2.md`. Added Kitten quick start, examples, releases, troubleshooting, limitations, site CSS and `overrides/main.html`.
- Added `versions.json` and `scripts/` with build, release substitution and preview support. Updated `README.md`, `requirements.txt`, `.gitignore` and `Substrate.slnx`. Added this report.
- Regenerated `docs/`. Material pages, scripts, styles and search moved under `docs/documentation/`. Old root Material bundles and search data are removed. Company assets, pages, redirects, sitemaps and an updated 404 page replace the former root portal. No hosting workflow was added.
- Jinja templates and Pygments run at build time. The browser receives static HTML, CSS and limited JavaScript. MkDocs defaults to staging. The assembly script validates a separate tree before swapping directories. The previous output is retained locally for one generation.

## Compatibility

All 14 former guide directories and their index files forward to the same slugs below `/documentation/`. JavaScript retains query strings and fragments. Meta refresh and ordinary links provide fallback navigation. The three original homepage heading fragments route to the Preview.2 archive with JavaScript and have equivalent destinations on the new homepage. Original root image paths remain valid.

The printed Kitten licence uses `/KITTEN`. Windows treats this as `/kitten`. A separate `KITTEN.html` redirect and a root 404 script cover case-sensitive hosting. Verify the uppercase path on Pages, including with JavaScript disabled. The 404 fallback depends on scripting if the host does not resolve extensionless HTML. Old hashed asset URLs are outside the guide compatibility guarantee.

## Verification

| Check | Result |
| --- | --- |
| Strict MkDocs and assembly | Passed using Python 3.12, MkDocs 1.6.1 and Material 9.8.2 from local cache. Network installation was unavailable. |
| Repeatability | Two consecutive builds matched by SHA-256 for all 102 files. |
| Static validation | 43 HTML files, 1,513 references including navigation, fragments, search entries and assets. All 36 original heading IDs were present at their destinations. |
| Preview | PowerShell preview served all 102 paths over loopback with HTTP 200 and matching file hashes. |
| Failure handling | Removing the staged company stylesheet caused validation to reject the build. Every published-tree hash stayed unchanged. |
| Consumer examples | The final Kitten quick-start project and Substrate product samples compiled against local target packages with SDK 10.0.401 and warnings as errors. No desktop execution or IDE live-generation test in this review. Existing reference tutorials were retained without recompiling every variation. |
| Licensing | Published licence files matched the Kitten.V and Substrate.Core package licences byte for byte. Third-party notices remain in the packages. |
| Privacy and hosting | Reviewed output inventory, scanned for local user paths, private Kitten repository references and release directory markers. CNAME contains substratesolutions.co.uk. |
| Accessibility | Static review of semantic landmarks, focus outlines, skip link, native buttons, scrollable code and responsive CSS. Representative body contrast 9.5:1 and marketing code accents at least 9.4:1 against their base backgrounds. |
| Browser review | No connected browser was available. No screenshots were captured. Actual layout, keyboard flow, clipboard, search interaction and redirects remain to be exercised. |

## Website-only deployment

The CEO approved the visual design and confirmed [email](mailto:substratewpf@gmail.com), [X](https://x.com/SubstrateWPF) and the [company website](https://substratesolutions.co.uk/). These destinations appear on all 28 non-redirect HTML pages including error pages. The contact page directs Kitten and licensing enquiries to email. Substrate issues and security policy links remain public.

Leave published false in versions.json for this deployment. Both target previews remain Coming soon. Preview.2 installation instructions remain active. Changing release status requires separate confirmation of public package availability.

The final local check compared every file across two builds, fetched all 102 paths over HTTP and checked 14 legacy redirects plus the uppercase compatibility file. It checked responsive CSS rules for 390, 768 and 1440 px. No connected browser was available for rendered verification. The publication inventory and content scan found no private Kitten source, repository links or internal release evidence. The only GitHub links in rendered pages point to the public Substrate framework repository, its issues and security policy.

## Deployment and recovery

1. Confirm approval to commit, push, merge and publish. Check GitHub Settings > Pages for rharrison891/Substrate. The existing repository layout indicates main and /docs. Remote access was unavailable. Verify branch rules, Pages source, custom domain and HTTPS before merging.
2. Fetch origin and confirm main has not advanced beyond the reviewed base. Review the staged diff, commit the website branch and push it. If branch rules allow, merge into main with a merge commit and push without force. Otherwise use a reviewed pull request. No NuGet action is required.
3. Check Pages deployment, DNS and HTTPS. Visit the six public routes, /KITTEN, /getting-started/ and a deep link with a fragment. Test email and X links, licence downloads, search, code copy, keyboard focus and responsive behaviour in a browser. No email was sent or live account ownership tested.
4. If rollback is authorised, revert the website merge using main as the first parent, review the revert and redeploy through the approved main branch process. Preserve unrelated changes. The base commit retains the prior site.
