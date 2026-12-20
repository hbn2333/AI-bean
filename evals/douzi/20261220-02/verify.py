"""Offline checks of the recorded scores and the hypothetical price example."""
import json
import re
from decimal import Decimal as D
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPORT = HERE.parents[2] / "docs" / "AI豆子实验02.md"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def score():
    data = json.loads((HERE / "scores.json").read_text("utf-8"))
    ids, order, ratings = data["groups"], data["order"], data["ratings"]
    require(set(ids) == set("PCM") and len(order) == 6 and len(ratings) == 2, "评分维数")
    answers = (HERE / "answers.md").read_text("utf-8")
    parts = re.split(r"^## [1-6]$", answers, flags=re.M)[1:]
    require(len(parts) == 6, "题数")
    for part, key in zip(parts, order):
        require(sorted(key) == sorted(ids), key)
        require(re.findall(r"^([ABC])　.+", part, re.M) == list("ABC"), "匿名答卷")
    rows = {}
    for g, name in ids.items():
        totals = []
        for marks in ratings:
            require(len(marks) == 6, "评分题数")
            values = []
            for i, (row, key) in enumerate(zip(marks, order)):
                width = 4 if i < 2 else 2
                require(len(row) == 3 and all(re.fullmatch("[01]" * width, s) for s in row), row)
                values.append(row[key.index(g)].count("1"))
            totals.append((sum(values[:2]), values[2], sum(values[3:5]), values[5]))
        a, b = totals
        require(a[:2] == b[:2] and a[3] == b[3], "两位评审出现新的分歧，需分列")
        rows[name] = (a[0], a[1], a[2], b[2], a[3])
    return rows


def main():
    report = REPORT.read_text("utf-8")
    for name, results in score().items():
        row = "| " + name + " | " + " | ".join(map(str, results)) + " |"
        require(row in report, row)
        print(row)
    price, eps, other = D("24"), D("2.25"), D("0.08")
    target = price * (1 + other)
    for name, pe in [("盈利兑现，估值普通", 10), ("与另一选择打平", target / eps),
                     ("年底仍有热度且能卖出", 14)]:
        value = pe * eps
        ret = (value / price - 1) * 100
        row = f"| {name} | {pe} | {value:.2f} | {ret:.2f}% |"
        require(row in report.replace("−", "-"), row)
        print(row)
    require(str(target / 10) in report, "普通估值下的打平盈利")
    require(D("0.20") * D("0.10") == D("0.02"), "锁价情景")


if __name__ == "__main__":
    main()
