"""Offline smoke tests for the skill, the research archive and its local links."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlsplit

from install import FILES, SKILL, install


ROOT = Path(__file__).resolve().parents[1]


def check_skill() -> None:
    body = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    if not body.startswith("---\nname: ai-douzi\ndescription: ") or "\n---\n" not in body:
        raise ValueError("检查 SKILL.md 的名称和说明")
    if "$ai-douzi" not in (SKILL / "agents/openai.yaml").read_text(encoding="utf-8"):
        raise ValueError("启动提示缺少 $ai-douzi")
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        target = install(root)
        actual = {p.relative_to(target).as_posix() for p in target.rglob("*") if p.is_file()}
        if actual != set(FILES):
            raise ValueError("安装清单不符")
        for name in FILES:
            if (target / name).read_bytes() != (SKILL / name).read_bytes():
                raise ValueError(name)
        marker = target / "SKILL.md"
        marker.write_text("local edit", encoding="utf-8")
        try:
            install(root)
        except FileExistsError:
            if marker.read_text(encoding="utf-8") != "local edit":
                raise ValueError("本地改动被覆盖")
        else:
            raise ValueError("重复安装没有停止")


def check_links() -> None:
    docs = [ROOT / name for name in ("README.md", "NOTICE.md", "CONTRIBUTING.md")]
    for folder in ("docs", "skills", "evals", ".github"):
        docs.extend(p for p in (ROOT / folder).rglob("*") if p.suffix in {".md", ".html"})
    checked = 0
    for doc in docs:
        body = doc.read_text(encoding="utf-8")
        urls = re.findall(r"\]\(([^)\s]+)\)", body)
        urls += re.findall(r"""(?:href|src)=["']([^"']+)["']""", body)
        for url in urls:
            parts = urlsplit(url)
            if parts.scheme in {"http", "https", "mailto"}:
                continue
            path = (doc.parent / unquote(parts.path)).resolve() if parts.path else doc
            if parts.scheme or parts.netloc or not path.is_relative_to(ROOT) or not path.exists():
                raise ValueError(f"{doc.relative_to(ROOT)} → {url}")
            if parts.fragment and path.suffix == ".html":
                html = path.read_text(encoding="utf-8")
                if f'id="{unquote(parts.fragment)}"' not in html:
                    raise ValueError(f"{doc.relative_to(ROOT)} → {url}")
            checked += 1
    print(f"技能安装与重复安装保护通过，已核对 {checked} 个本地链接。", flush=True)


def check_evals() -> None:
    archive = ROOT / "evals" / "douzi"
    scripts = sorted(archive.glob("*/verify.py"))
    if not {"20261220", "20261220-02"}.issubset({p.parent.name for p in scripts}):
        raise ValueError("缺少首两轮实验的验证脚本")
    for script in scripts:
        print(script.relative_to(ROOT), flush=True)
        subprocess.run([sys.executable, "-X", "utf8", str(script)], cwd=ROOT, check=True)


if __name__ == "__main__":
    check_skill()
    check_links()
    check_evals()
