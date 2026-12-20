# AI Bean · AI 豆子

**假如猪价真的涨了，买养猪股的人就一定赚钱吗？**

AI 豆子用公开案例研究「做多中国的好人豆子」的投资思路。我们从猪周期出发，追问一个具体的选择。行业还在亏钱时，为什么有人愿意提前买？等股价涨过一轮，同一套逻辑还值多少钱？

[八个决策案例](skills/ai-douzi/references/casebook.md) · [研究笔记与视频索引](docs/AI豆子研究笔记.md) · [技能正文](skills/ai-douzi/SKILL.md) · [参与研究](CONTRIBUTING.md)

## 先试一道换股题

假设一家纸厂股价 24 元，年底每股能赚 2.25 元。原持仓到年底预计还有 8% 的回报。你愿意换吗？

| 纸厂年底估值 | 对应股价 | 从 24 元买入的回报 |
| --- | ---: | ---: |
| 10 倍 | 22.50 元 | −6.25% |
| 11.52 倍 | 25.92 元 | +8.00% |
| 14 倍 | 31.50 元 | +31.25% |

即便盈利如期兑现，纸厂也要卖到 **24 × 1.08 ÷ 2.25 = 11.52 倍**才追平原持仓。如果 14 倍只在盘中出现过，你靠什么决定卖出？

这是虚构练习，假设股本不变，忽略分红和交易费用。下载仓库后，用浏览器打开 [docs/AI豆子.html](docs/AI豆子.html)，可以改买价、盈利或替代回报，也可以试算东瑞在不同成本下需要几个月的高猪价。页面可离线运行，GitHub 文件页只展示源码。

## 怎么用

```sh
git clone https://github.com/hbn2333/AI-bean.git
cd AI-bean
```

在能读取本地文件的助手中，直接让它阅读 [SKILL.md](skills/ai-douzi/SKILL.md)，按需查阅同目录的 [案例库](skills/ai-douzi/references/casebook.md)和[表达参考](skills/ai-douzi/references/voice.md)。

如需在另一个 Codex 项目中使用，把下方路径换成已有项目的根目录。安装脚本会把完整技能复制到该项目的 `.agents/skills/ai-douzi/`，遇到同名目录会停止。打开新会话后可用 `$ai-douzi` 调用。

```sh
python -X utf8 scripts/install.py "/path/to/project"
```

> $ai-douzi 复盘从格力谈到牧原的那次讨论。先找当时能看到的材料，分清研究偏好、换仓意向和实际交易。假如市场一直不给更高估值，哪条理由还能成立？什么证据会让你改判？

## 研究进度

| 问题 | 可复查的材料 |
| --- | --- |
| “四月启动”指现货、期货、股价还是企业盈利？ | [猪周期时间线与 25 条主号视频索引](docs/AI豆子研究笔记.md) |
| 同样看好周期，为什么会选不同公司？ | [经营确定性、盈利弹性与交易弹性](skills/ai-douzi/references/casebook.md) |
| 答对选择，理由也对吗？ | [实验 01](docs/AI豆子实验01.md) · [原始答卷与评分](evals/douzi/20261220/README.md) |
| 换到陌生行业，能识别哪些条件变了吗？ | [实验 02](docs/AI豆子实验02.md) · [原始答卷与评分](evals/douzi/20261220-02/README.md) |

**最想补齐的证据**是[歪仔sean 的东瑞七十亿切片](https://www.bilibili.com/video/BV1yFUzzxECX/)的完整问答和时间码。当前索引记录的是公开题名、日期和部分简介。项目的七十亿试算采用独立假设，尚未核实原片里的口径。

## 长期维护

只在 [skills/ai-douzi/](skills/ai-douzi/) 维护运行版本。新资料先进入研究笔记，有证据的取舍再写入案例库。旧题和旧答卷留在 `evals/`，便于复查改动。

```sh
git pull --ff-only
python -X utf8 scripts/check.py
```

检查使用 Python 3.10+ 标准库，验证安装、站内链接和两轮实验的计分与算术。另用 Node.js 18+ 运行 `node scripts/check-page.cjs` 检查交互练习。检查不会联网核实原帖或重新给模型打分。安装到其他项目的副本需要单独更新，详见[维护流程](CONTRIBUTING.md)。

本项目独立研究公开材料，与本人及相关平台无官方关联。模拟回答仅供研究，不能证明个人持仓、实盘收益或未来回报。方法参考 [AI Berkshire](https://github.com/xbtlin/ai-berkshire) 与[女娲验证手册](https://github.com/alchaincyf/nuwa-skill/blob/f6bd92f972c79cf40b967551170be16c8b2b0e51/references/validation-playbook.md)。[来源与许可说明](NOTICE.md)
