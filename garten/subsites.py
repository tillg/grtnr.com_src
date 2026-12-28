"""Subsites: publish static pages from other git repos below a path of this site."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path, PurePosixPath

from .utils import get_logger

logger = get_logger("subsites")


def _git(*args: str) -> None:
    # Never prompt for credentials: a build must fail or skip, not hang
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    subprocess.run(["git", *args], check=True, env=env)


def _fetch(repo: str, checkout: Path) -> None:
    """Bring *checkout* to the latest commit of *repo*'s default branch."""
    # "owner/name" is short for a GitHub repo; anything else is a URL or path
    if re.fullmatch(r"[\w.-]+/[\w.-]+", repo):
        repo = f"https://github.com/{repo}.git"
    # Always init: without its own .git, git would act on the surrounding repo
    _git("init", "-q", str(checkout))
    _git("-C", str(checkout), "fetch", "-q", "--depth", "1", repo, "HEAD")
    _git("-C", str(checkout), "checkout", "-q", "--force", "FETCH_HEAD")


def _add_language_redirects(cfg: dict, path: PurePosixPath) -> None:
    """Forward /<lang>/<path>/ to the subsite, in that language if it has it.

    A subsite offers the language of its root page (``<html lang>``) and those
    with a ``<lang>/index.html``. For others, the site's default language is
    used if available, else the root page. Links on our pages follow.
    """
    ml = cfg.get("multilingual", {})
    if not ml.get("enabled"):
        return
    subsite = cfg["output_path"] / path
    root_page = subsite / "index.html"
    root_html = root_page.read_text(encoding="utf-8") if root_page.exists() else ""
    root_lang = re.search(r'<html[^>]*\slang="([\w-]+)"', root_html)
    for lang in ml["languages"]:
        version = lang
        if not (subsite / lang / "index.html").exists():
            is_root = root_lang and root_lang[1] == lang
            version = None if is_root else ml.get("default_lang")
        target = f"/{path}/"
        if version and (subsite / version / "index.html").exists():
            target = f"/{path}/{version}/"
            pages = list((cfg["output_path"] / lang).rglob("*.html"))
            if lang == ml.get("default_lang"):
                # Pages without a language prefix are in the default language
                skip = [*ml["languages"], *(s["path"] for s in cfg["subsites"])]
                skip = [cfg["output_path"] / p for p in skip]
                pages += [
                    page
                    for page in cfg["output_path"].rglob("*.html")
                    if not any(page.is_relative_to(p) for p in skip)
                ]
            for page in pages:
                html = page.read_text(encoding="utf-8")
                new = re.sub(
                    rf'href="/{re.escape(str(path))}/(?=["#])', f'href="{target}', html
                )
                if new != html:
                    page.write_text(new, encoding="utf-8")

        out_dir = cfg["output_path"] / lang / path
        # Raises if the path is already taken, e.g. by an article
        out_dir.mkdir(parents=True)
        (out_dir / "index.html").write_text(
            "<!DOCTYPE html>\n"
            f'<html lang="{lang}"><head><meta charset="utf-8"><title>{target}</title>\n'
            f'<meta http-equiv="refresh" content="0; url={target}">\n'
            f'<link rel="canonical" href="{target}"></head>\n'
            f'<body><a href="{target}">{target}</a></body></html>\n',
            encoding="utf-8",
        )


def _add_google_analytics(cfg: dict, path: PurePosixPath) -> None:
    """Track a subsite's pages like our own (see ``base.html``)."""
    ga_id = cfg.get("google_analytics")
    if not ga_id:
        return
    tag = (
        "<script async"
        f' src="https://www.googletagmanager.com/gtag/js?id={ga_id}"></script>\n'
        "<script>window.dataLayer = window.dataLayer || [];"
        " function gtag() { dataLayer.push(arguments); }"
        f" gtag('js', new Date()); gtag('config', '{ga_id}');</script>\n"
    )
    for page in (cfg["output_path"] / path).rglob("*.html"):
        html = page.read_text(encoding="utf-8")
        page.write_text(html.replace("</head>", f"{tag}</head>", 1), encoding="utf-8")


def add_subsites(cfg: dict) -> None:
    """Copy every repo in ``cfg["subsites"]`` to its path in the output.

    Repos are fetched to ``.build/subsites/<path>``. A symlink there (to a local
    working copy) is used as it is. An unreachable repo fails the build in CI,
    where deploying would remove the subsite; locally it only warns.
    """
    for subsite in cfg.get("subsites", []):
        repo, path = subsite["repo"], PurePosixPath(subsite["path"])
        if path.is_absolute() or not path.parts or ".." in path.parts:
            raise ValueError(f"Invalid subsite path for {repo}: '{path}'")

        checkout = cfg["build_path"] / "subsites" / path
        if not checkout.is_symlink():
            try:
                _fetch(repo, checkout)
            except subprocess.CalledProcessError as e:
                if os.environ.get("GITHUB_ACTIONS"):
                    raise RuntimeError(f"Cannot fetch subsite {repo}") from e
                if not any(p.name != ".git" for p in checkout.glob("*")):
                    logger.warning(f"Cannot fetch {repo}, skipping /{path}/")
                    continue
                logger.warning(f"Cannot fetch {repo}, using the last fetched version")

        # Raises if the path is already taken, e.g. by an article
        shutil.copytree(
            checkout,
            cfg["output_path"] / path,
            ignore=shutil.ignore_patterns(".*", "README.md"),
        )
        _add_google_analytics(cfg, path)
        _add_language_redirects(cfg, path)
        logger.info(f"Added subsite {repo} at /{path}/")
