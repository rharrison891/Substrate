# Substrate Solutions website

The company site and documentation share one static GitHub Pages publication tree at https://substratesolutions.co.uk/. Edit the sources in Substrate.slnx. Treat docs/ as generated output.

## Build and preview

Use Python 3.12 with pip and PowerShell. From the repository root, create an environment once and activate it in each new shell.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
./scripts/build.ps1
./scripts/serve.ps1
```

The preview script rebuilds before serving http://127.0.0.1:8000/ on loopback. Stop with Ctrl+C. Restart after editing. Both scripts accept -Python with the interpreter path if you prefer to skip activation. Use -Port to change the preview port.

## Edit and assemble

- website_src/ contains Jinja HTML templates, CSS, the SVG illustration, copy-button JavaScript, public licences and CNAME. Jinja and Pygments already come with the documentation toolchain.
- docs_src/ contains Markdown, shared brand images and documentation CSS. Update navigation in mkdocs.yml and the company links in overrides/main.html.
- scripts/release.py supplies version values to the templates and Markdown. scripts/build.py runs strict MkDocs in a fresh .build/ directory, adds company pages and compatibility routes, generates sitemaps and checks references before replacing docs/. A plain python -m mkdocs build --strict writes only to .build/documentation/.
- Keep source files in the solution folders. Add intentional new documentation assets to the build allowlist. Do not place private material under either source tree.
- Run one build at a time. A failed validation leaves docs/ untouched. The previous successful tree remains in .build/previous until the next successful validation. If an interrupted swap leaves docs/ absent, rename .build/previous to docs/ before rebuilding. Do not commit .build/ or .venv/.

If Windows locks the previous backup, the build reports a unique .build/previous-… folder for that run instead. Use the reported folder for recovery. Staging inherits the repository's normal permissions so builds can be shared across Windows accounts.

## Release switch

Keep published false in versions.json until the exact Kitten.V and all four Substrate packages are public and verified on NuGet.org. This keeps the installation guide on Preview.2 and marks coordinated examples as upcoming. Change the boolean to true for the coordinated release, rebuild and check the homepage, installation commands, search and release notes. Update the two version strings for later releases only after checking the matching licences, APIs, archived guidance and dependencies. Keep the Preview.2 archive pinned.

Review source and generated changes together. Publishing requires separate approval. See [the readiness report](LAUNCH-READINESS.md) for the review checklist and rollback procedure.
