import shutil
import subprocess

import pytest

from garten.subsites import add_subsites


def _git(repo, *args):
    ident = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
    subprocess.run(["git", "-C", str(repo), *ident, *args], check=True)


def _commit(repo):
    _git(repo, "add", "-A")
    _git(repo, "commit", "-qm", "x")


@pytest.fixture(autouse=True)
def not_in_ci(monkeypatch):
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)


@pytest.fixture
def repo(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    (repo / ".DS_Store").write_text("x")
    (repo / "README.md").write_text("readme")
    (repo / "index.html").write_text("v1")
    (repo / "zeta.js").write_text("js")
    _commit(repo)
    return repo


@pytest.fixture
def cfg(tmp_path, repo):
    return {
        "build_path": tmp_path / ".build",
        "output_path": tmp_path / "output",
        "subsites": [{"repo": str(repo), "path": "riemann"}],
    }


def test_copies_page_without_dotfiles_and_readme(cfg):
    add_subsites(cfg)

    copied = sorted(p.name for p in (cfg["output_path"] / "riemann").iterdir())
    assert copied == ["index.html", "zeta.js"]


def test_second_build_picks_up_new_commit(cfg, repo):
    add_subsites(cfg)
    (repo / "index.html").write_text("v2")
    _commit(repo)
    shutil.rmtree(cfg["output_path"])

    add_subsites(cfg)

    assert (cfg["output_path"] / "riemann" / "index.html").read_text() == "v2"


def test_several_subsites_and_nested_path(cfg, repo):
    cfg["subsites"].append({"repo": str(repo), "path": "math/zeta"})
    add_subsites(cfg)
    assert (cfg["output_path"] / "riemann" / "index.html").exists()
    assert (cfg["output_path"] / "math" / "zeta" / "index.html").exists()


def test_symlinked_working_copy_is_used_untouched(cfg, repo):
    (repo / "index.html").write_text("uncommitted")
    link = cfg["build_path"] / "subsites" / "riemann"
    link.parent.mkdir(parents=True)
    link.symlink_to(repo)

    add_subsites(cfg)

    assert (cfg["output_path"] / "riemann" / "index.html").read_text() == "uncommitted"
    assert (repo / "index.html").read_text() == "uncommitted"


def test_missing_source_is_skipped(cfg, tmp_path):
    cfg["subsites"][0]["repo"] = str(tmp_path / "missing")
    add_subsites(cfg)
    assert not (cfg["output_path"] / "riemann").exists()


def test_unreachable_repo_falls_back_to_last_fetch(cfg, repo):
    add_subsites(cfg)
    shutil.rmtree(cfg["output_path"])
    repo.rename(repo.with_name("gone"))

    add_subsites(cfg)

    assert (cfg["output_path"] / "riemann" / "index.html").read_text() == "v1"


def test_missing_source_fails_in_ci(cfg, tmp_path, monkeypatch):
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    cfg["subsites"][0]["repo"] = str(tmp_path / "missing")
    with pytest.raises(RuntimeError):
        add_subsites(cfg)


@pytest.mark.parametrize("path", ["", ".", "/abs", "../up", "a/../../b"])
def test_path_outside_output_is_rejected(cfg, path):
    cfg["subsites"][0]["path"] = path
    with pytest.raises(ValueError):
        add_subsites(cfg)


def test_path_taken_by_other_content_is_not_overwritten(cfg):
    article = cfg["output_path"] / "riemann" / "index.html"
    article.parent.mkdir(parents=True)
    article.write_text("article")
    with pytest.raises(FileExistsError):
        add_subsites(cfg)
    assert article.read_text() == "article"


def test_language_urls_redirect_to_subsite(cfg):
    cfg["multilingual"] = {"enabled": True, "languages": ["en", "de"]}
    cfg["subsites"][0]["path"] = "math/zeta"
    add_subsites(cfg)
    for lang in ("en", "de"):
        page = cfg["output_path"] / lang / "math" / "zeta" / "index.html"
        assert 'content="0; url=/math/zeta/"' in page.read_text()


def test_language_pages_lead_to_subsite_in_same_language(cfg, repo):
    (repo / "en").mkdir()
    (repo / "en" / "index.html").write_text("english")
    (repo / "index.html").write_text('<html lang="de">')
    _commit(repo)
    cfg["multilingual"] = {
        "enabled": True,
        "languages": ["en", "de", "fr"],
        "default_lang": "en",
    }
    out = cfg["output_path"]
    links = (
        '<a href="/riemann/">1</a><a href="/riemann/#x">2</a>'
        '<a href="/riemann/a.js">3</a>'
    )
    for page in ("article", "en/article", "de/article"):
        (out / page).mkdir(parents=True)
        (out / page / "index.html").write_text(links)
    add_subsites(cfg)

    assert 'url=/riemann/en/"' in (out / "en/riemann/index.html").read_text()
    assert 'url=/riemann/"' in (out / "de/riemann/index.html").read_text()
    # Not available in French: use the site's default language
    assert 'url=/riemann/en/"' in (out / "fr/riemann/index.html").read_text()
    # Pages without a language prefix are in the default language
    for page in ("article", "en/article"):
        assert (out / page / "index.html").read_text() == (
            '<a href="/riemann/en/">1</a><a href="/riemann/en/#x">2</a>'
            '<a href="/riemann/a.js">3</a>'
        )
    assert (out / "de/article/index.html").read_text() == links


def test_adds_google_analytics_to_every_page(cfg, repo):
    (repo / "en").mkdir()
    for page in ("index.html", "en/index.html"):
        (repo / page).write_text("<head><title>T</title></head><body>ζ</body>")
    _commit(repo)
    cfg["google_analytics"] = "G-TEST"
    add_subsites(cfg)
    for page in ("index.html", "en/index.html"):
        html = (cfg["output_path"] / "riemann" / page).read_text(encoding="utf-8")
        head, body = html.split("</head>")
        assert "googletagmanager.com/gtag/js?id=G-TEST" in head
        assert "gtag('config', 'G-TEST')" in head
        assert body == "<body>ζ</body>"


def test_no_google_analytics_without_id(cfg):
    add_subsites(cfg)
    page = cfg["output_path"] / "riemann" / "index.html"
    assert page.read_text() == "v1"


def test_language_redirect_does_not_overwrite_content(cfg):
    cfg["multilingual"] = {"enabled": True, "languages": ["en"]}
    (cfg["output_path"] / "en" / "riemann").mkdir(parents=True)
    with pytest.raises(FileExistsError):
        add_subsites(cfg)


def test_no_subsites_configured(cfg):
    del cfg["subsites"]
    add_subsites(cfg)
    assert not cfg["output_path"].exists()
