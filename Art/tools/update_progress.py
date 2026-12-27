"""Refresh only the marked task and copy summary in Art/Progress.md."""
import argparse
import csv
import re
from collections import Counter
from pathlib import Path

ART = Path(__file__).resolve().parents[1]
START = "<!-- progress:begin -->"
END = "<!-- progress:end -->"


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def task_row(directory):
    # Only the group's top-level STATUS is current. Old returns keep their history.
    card = (directory / "TASK.md").read_text(encoding="utf-8-sig")
    title = next(line[2:].strip() for line in card.splitlines() if line.startswith("# "))
    status = (directory / "STATUS.md").read_text(encoding="utf-8-sig")
    fields = {}
    for line in status.splitlines():
        if line.startswith("|") and line.count("|") >= 3:
            key, value = line.strip().strip("|").split("|", 1)
            # Link to the original file, avoiding relative links from a different folder.
            plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", value)
            fields.setdefault(key.strip(), plain.strip().replace("|", r"\|"))
    for key in ("状态", "执行方代号"):
        if not fields.get(key):
            raise ValueError(f"{directory.name}/STATUS.md 缺少 {key}")
    path = directory.relative_to(ART).as_posix()
    return (f"|[{title}]({path}/TASK.md)|[{fields['状态']}]({path}/STATUS.md)"
            f"|{fields['执行方代号']}|")


def summary():
    tasks = sorted(p.parent for p in (ART / "AI_Tasks").glob("*/TASK.md"))
    if not tasks:
        raise ValueError("找不到分包任务卡")
    copy = read_rows(ART / "Bilingual/Strings.csv")
    keys = [entry["Key"].strip() for entry in copy]
    if not all(keys) or len(set(keys)) != len(keys):
        raise ValueError("文案 Key 为空或重复")
    counts = Counter(entry["Status"].strip() for entry in copy)
    labels = {"draft": "草稿", "reviewed": "已校对", "approved": "已定稿"}
    if counts.keys() - labels.keys():
        raise ValueError(f"未知文案状态 {counts.keys() - labels.keys()}")
    totals = "、".join(f"{counts[key]} 条{label}" for key, label in labels.items())
    proofs = len(read_rows(ART / "Bilingual/Proof.csv"))
    return "\n".join([
        "|任务卡|组内状态与回执|执行方记录|", "|---|---|---|",
        *(task_row(task) for task in tasks), "",
        f"[文案主表](Bilingual/Strings.csv)共 {len(keys)} 个键，{totals}。"
        f"[双语排版记录](Bilingual/Proof.csv)共 {proofs} 处，同一键可以多次出现。",
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只检查是否与来源一致")
    args = parser.parse_args()
    path = ART / "Progress.md"
    original = path.read_text(encoding="utf-8")
    if original.count(START) != 1 or original.count(END) != 1 or original.index(START) >= original.index(END):
        parser.error("进度文档中的摘要标记缺失、重复或顺序不正确")
    updated = original.split(START)[0] + START + "\n\n" + summary() + "\n\n" + END + original.split(END)[1]
    if original == updated:
        print("分包与文案摘要已同步。")
    elif args.check:
        parser.exit(1, "摘要有变化，请运行 python3 Art/tools/update_progress.py 并复核进度。\n")
    else:
        path.write_text(updated, encoding="utf-8")
        print("已更新分包与文案摘要，请人工核对里程碑、阻塞和验收记录。")


if __name__ == "__main__":
    main()
