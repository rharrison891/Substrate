"""Shared release values for MkDocs and the company pages."""
import json
from pathlib import Path


def values():
    data = json.loads((Path(__file__).resolve().parents[1] / "versions.json").read_text())
    live = data["published"]
    if type(live) is not bool:
        raise ValueError("published must be a boolean")
    return dict(data, current=data["substrate"] if live else "0.1.0-preview.2",
                status="Available on NuGet.org" if live else "Coming soon",
                install="PowerShell" if live else "PowerShell · after publication",
                availability="Install the previews from NuGet.org." if live else
                "These versions are not yet public. Use the installation commands after publication.")


def feedback(product):
    release = values()
    if product == "preview-2":
        return ("Substrate", "0.1.0-preview.2")
    if product in ("kitten", "substrate"):
        name = "Kitten.V" if product == "kitten" else "Substrate"
        return (name, release[product] if release["published"] else "")
    return ("", "")


def on_page_context(context, page, **kwargs):
    slug = Path(page.file.src_uri).stem
    if page.parent and page.parent.title == "Substrate":
        slug = "substrate"
    context["page_feedback"] = feedback(slug)
    return context


def on_page_markdown(markdown, **kwargs):
    for name, value in values().items():
        markdown = markdown.replace("{{ " + name + " }}", str(value))
    return markdown
