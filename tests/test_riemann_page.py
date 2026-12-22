from tasks import add_riemann_page


def test_copies_page_without_dotfiles_and_readme(tmp_path):
    src = tmp_path / "_riemann"
    (src / ".git").mkdir(parents=True)
    (src / ".git" / "HEAD").write_text("ref")
    (src / ".DS_Store").write_text("x")
    (src / "README.md").write_text("readme")
    (src / "index.html").write_text("<html></html>")
    (src / "zeta.js").write_text("js")
    out = tmp_path / "output"
    out.mkdir()

    add_riemann_page(src, out)

    copied = sorted(p.name for p in (out / "riemann").iterdir())
    assert copied == ["index.html", "zeta.js"]


def test_missing_source_is_skipped(tmp_path):
    add_riemann_page(tmp_path / "_riemann", tmp_path / "output")
    assert not (tmp_path / "output" / "riemann").exists()
