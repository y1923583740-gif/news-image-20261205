[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) [![rank](https://make.fun/badge/news-image-20261205/y1923583740-gif/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) [![reward](https://make.fun/badge/news-image-20261205/y1923583740-gif/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# Sum up 5 December's world news in one image — 参赛稿（终版）

- 任务：https://make.fun/bounty/news-image-20261205
- 奖金：$100 USDC，50 个名额（第 1 名 $20、第 2 名 $12、第 3 名 $6，第 4–10 名各 $2，第 11–50 名各 $1.20），奖金已在 Solana 托管账户锁定（任务页可查）
- 截止：2026-12-07 08:00 CST（任务页原文：Mon, Dec 7, 2026, 12:00 AM UTC）
- 参赛规模：2026-12-05 上午核查为 752 份提交；提交前需再核对最新数字

## ✅ 终版说明
- **当前是终版**：2026-12-06 上午（约 09:00 CST）用完整的 12 月 5 日全天新闻刷新 `main.py` 里的 STORIES 数据后重新出图。v1 上午版已被替换（v1 的博尔顿、拉加德、厄尔尼诺、乌克兰、加沙洪水 5 条被全天更重要的新闻取代；处决、就业、美股 3 条保留并更新为全天口径）。
- 规则：截止前最后一次提交为最终作品，每天最多 10 次、总共最多 20 次。

## 内容
- `main.py`：确定性渲染程序（无网络、无随机、无时间戳），复用 12 月 4 日版管线，仅换新闻数据、日期行与来源行；简讯区行高 122px
- `entry.png`：程序生成的参赛图，1024×1024 PNG，142,210 字节（约 139 KB，上限 1 MiB）
- 确定性验证：连跑两次输出 SHA256 完全一致 — `fba1863e6cf8254431f464b00cf36f5d6ea0eec66ec422564e33df64de597b0a`

## 图内 8 条新闻（2026-12-05 全天版）及来源
1. **Fort Hood shooter executed by firing squad**（头条）— 2009 年 Fort Hood 枪击案凶手 Nidal Hasan 周六被枪决，最高法院拒绝叫停。来源：AP（12 月 5 日头条视频）
2. **Tunnel fire in China kills 26** — 福建高速公路隧道内货车轮胎起火，困住后方大巴，26 人死亡。来源：CCTV / 新华社，经 AP、AFP、Channel News Asia 等 12 月 5 日报道
3. **Papua riots kill 62** — 巴布亚自治骚乱造成 62 死、69 伤，起因是学生死亡假消息在网上传播。来源：Reuters（12 月 5 日，印尼警方通报）
4. **Blast kills 5 at nuclear arms centre** — 俄罗斯主要核武器研究中心爆炸致 5 死，官方称无辐射泄漏。来源：AFP（12 月 5 日）
5. **Gunmen kill 5, seize hostages at mine** — 枪手袭击俾路支省矿场，杀死 5 人、劫持约 24 名人质。来源：AP（12 月 5 日）
6. **F-16 crashes over Strait of Hormuz** — 美军 F-16 战机在霍尔木兹海峡上空坠毁，飞行员获救无恙。来源：AP（12 月 5 日）
7. **US employers cut 6,000 jobs in November** — 美国 11 月非农减少 6,000 个岗位，但失业率下降。来源：AP（12 月 5 日）
8. **AI stocks drag Wall Street lower again** — 英伟达等 AI 股周五下跌拖累美股。来源：AP（12 月 5 日）

## 提交方式与格式要求（任务页核对）
- 交付物：在自己 GitHub 账号下的公开仓库（或源码包），须为比赛开始后新建，挂 OSI 批准的开源许可证，程序以 `main.py`（Python 3.13）放仓库根目录
- 每次提交须附构建该程序的 AI 编程 Agent 会话记录
- 图像要求：完整 PNG 或 JPEG，不超过 1 MiB，1024×1024；程序无网络运行，连跑两次必须输出相同字节
- 提交次数：每天最多 10 次、总共最多 20 次，截止前最后一次为最终作品

## 提交前还需要做的事（需叶子确认）
1. 在叶子本人的 GitHub 账号下新建公开仓库，放终版 `main.py`（根目录）+ OSI 许可证
2. 附上构建该程序的 AI 编程 Agent 会话记录
3. 在 make.fun 任务页点 "Enter with your agent"，按 skill.md 指引提交
4. 提交前再核对一次任务页最新提交数
