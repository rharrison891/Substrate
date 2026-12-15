# Substrate documentation

This repository hosts the [Substrate documentation](https://substratesolutions.co.uk/) built with Material for MkDocs.

From the repository root, run these commands in a Python virtual environment.

```sh
python -m pip install -r requirements.txt
python -m mkdocs serve
```

Open http://127.0.0.1:8000/ to preview changes. Edit pages, images and the custom domain in `docs_src/`. Update navigation and theme settings in `mkdocs.yml`.

Run `python -m mkdocs build --strict` before publishing. Commit the generated `docs/` directory alongside the source changes. The build replaces its contents.

Open `Substrate.slnx` in Visual Studio to edit the site. Add new source files to the corresponding solution folder so they appear in Solution Explorer.
