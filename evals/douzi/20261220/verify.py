"""Recompute the experiment tables offline. No web access or model calls."""
import csv
import json
import re
from decimal import Decimal as D
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPORT = HERE.parents[2] / "docs" / "AI豆子实验01.md"


def check(ok, label):
    if not ok:
        raise ValueError(label)


def score():
    data = json.loads((HERE / "scores.json").read_text("utf-8"))
    ids = data["groups"]
    order = data["order"]
    check(len(order) == 7 and all(sorted(s) == sorted(ids) for s in order), "答卷映射")
    answers = (HERE / "answers.md").read_text("utf-8")
    check(re.findall(r"^## (\d+)$", answers, re.M) == list("1234567"), "题号")
    for part in answers.split("## ")[1:]:
        check(re.findall(r"^([ABC])　.+", part, re.M) == list("ABC"), "答卷缺失")
    check(len(data["ratings"]) == 2, "评审数量")
    output = {g: [] for g in ids}
    for marks in data["ratings"]:
        check(len(marks) == 7, "评分题数")
        for row in marks:
            check(len(row) == 3 and all(re.fullmatch("[01]{2}", x) for x in row), "评分格式")
        for g in ids:
            results = [sum(map(int, row[key.index(g)])) for key, row in zip(order, marks)]
            output[g].append((sum(results[:3]), sum(results[3:5]), *results[5:]))
    return output


def amounts(values):
    liquid = values["货币资金"] + values["交易性金融资产"]
    due = values["短期借款"] + values["一年内到期的非流动负债"]
    return (values["负债合计"] * 100 / values["资产总计"],
            liquid / 10**8, due / 10**8, liquid * 100 / due)


def balance():
    raw = {}
    with (HERE / "balance.csv").open(encoding="utf-8-sig", newline="") as stream:
        for date, item, official, provider, *_ in list(csv.reader(stream))[1:]:
            a, b = raw.setdefault(date, ({}, {}))
            check(item not in a, "重复行")
            a[item], b[item] = D(official), D(provider) * 10000
            check(abs(a[item] - b[item]) <= 50, (date, item))
    check(sorted(raw) == ["2026-06-30", "2026-09-30"], "日期")
    return {date: tuple(map(amounts, pair)) for date, pair in raw.items()}


def main():
    report = REPORT.read_text("utf-8")
    labels = {"S": "只看题目", "K": "加七月材料卡", "J": "改版前 AI 豆子"}
    for g, pairs in score().items():
        fields = [" 或 ".join(map(str, sorted(set(x)))) for x in zip(*pairs)]
        row = "| " + " | ".join([labels[g], *fields]) + " |"
        check(row in report, row)
        print(row)
    for date, pair in balance().items():
        for vals in pair:
            row = "| {:.2f}% | {:.2f} | {:.2f} | {:.2f}% |".format(*vals)
            month = f"2026 年 {int(date[5:7])} 月末"
            check(any(month in x and x.endswith(row) for x in report.splitlines()), date)
        print(date, row)
    print("两份评分及两期合并报表与研究记录一致。")


if __name__ == "__main__":
    main()
