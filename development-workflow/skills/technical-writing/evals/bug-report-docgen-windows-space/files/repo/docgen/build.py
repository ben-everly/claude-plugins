from pathlib import Path
import subprocess

PANDOC = "pandoc"


def output_path(page: Path, out_dir: Path) -> Path:
    return out_dir / page.with_suffix(".html").name


def render_page(page: Path, out_dir: Path) -> None:
    """Render one markdown page to HTML with pandoc."""
    out = output_path(page, out_dir)
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = (
        f"{PANDOC} {page} "
        f"--standalone "
        f"--template default "
        f"-o {out}"
    )
    # Run pandoc and fail loudly if it errors.
    # TODO: capture stderr for nicer messages
    subprocess.run(cmd.split(), check=True)


def pages(root: Path):
    return sorted(root.glob("docs/**/*.md"))


def build_project(root: Path, out_dir: str = "site") -> None:
    out = root / out_dir
    for page in pages(root):
        render_page(page, out)
