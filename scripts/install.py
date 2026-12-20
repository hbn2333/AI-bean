"""Install the runtime files into an existing project without overwriting a skill."""
import argparse
from pathlib import Path
import shutil


SKILL = Path(__file__).resolve().parents[1] / "skills" / "ai-douzi"
FILES = ("SKILL.md", "agents/openai.yaml", "references/casebook.md", "references/voice.md")


def install(project: Path) -> Path:
    root = project.expanduser().resolve(strict=True)
    if not root.is_dir():
        raise NotADirectoryError(root)
    parent = root / ".agents" / "skills"
    for directory in (parent.parent, parent):
        if directory.is_symlink() or not directory.resolve().is_relative_to(root):
            raise ValueError(f"技能目录链接需要手动确认位置，停止安装。{directory}")
    for name in FILES:
        source = SKILL / name
        if not source.is_file() or not source.resolve().is_relative_to(SKILL):
            raise ValueError(f"缺少本地技能文件。{name}")
    dest = parent / SKILL.name
    dest.mkdir(parents=True, exist_ok=False)
    for name in FILES:
        target = dest / name
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(SKILL / name, target)
    return dest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="目标项目的根目录")
    try:
        print(install(parser.parse_args().project))
    except FileExistsError as error:
        parser.exit(1, f"目标已存在，未覆盖。请先比较并备份旧版。{error.filename}\n")
    except (OSError, ValueError) as error:
        parser.exit(1, f"未完成安装。{error}\n")
