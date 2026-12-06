# EveryMatch · 多智能体任务总控台

[![Verify Release Assets](https://github.com/puhuiai/everymatch/actions/workflows/verify-release-assets.yml/badge.svg)](https://github.com/puhuiai/everymatch/actions/workflows/verify-release-assets.yml)

![EveryMatch 界面](assets/ui-home.png)

<sub>EveryMatch 1.5.0 实际界面：9 个智能体，8 个已就绪；默认主路径是先「生成方案」，看清费用与工作目录再执行。</sub>

**一句话说需求，它拆成步骤、派给你电脑上已装好的 AI 助手去干，干完再由另一个助手核实结果。**

免费使用（非开源） · Windows 10 / 11 x64 · 免管理员权限 · 数据留在本机

EveryMatch is a free Windows desktop console: one sentence becomes a multi-agent task plan. It drafts the steps first and runs them only after you confirm, then lets a second agent verify the output. No admin rights needed. Runs locally; data stays on your machine.

## 下载

| 入口 | 链接 | 说明 |
|---|---|---|
| 国内直链（推荐） | <https://puhuiai.com.cn/static/EveryMatch_Setup_v1.5.0.exe> | 约 1 分钟，25.7 MB |
| GitHub 备份 | [EveryMatch_Setup_v1.5.0.exe](https://github.com/puhuiai/everymatch/releases/download/everymatch-1.5.0-windows/EveryMatch_Setup_v1.5.0.exe) | 与直链同一文件 |
| 全部版本 | <https://github.com/puhuiai/everymatch/releases> | 含历史版本与校验文件 |
| 产品页 | <https://puhuiai.com.cn/everymatch/> | 截图、更新记录、作者说明 |

```
文件名    EveryMatch_Setup_v1.5.0.exe
大小      25,728,091 字节
SHA-256   c23f19b2e589248cc2352935f26c04e0ff9dfe0ae841a0b8694ef0785330be93
```

校验：`Get-FileHash .\EveryMatch_Setup_v1.5.0.exe -Algorithm SHA256`，与上面一致再用。安装包未做代码签名，Windows 可能提示"未知发布者"：点 **更多信息 → 仍要运行**。

## 第一次来，看这三行

- **它是什么**：Windows 桌面小工具。你写一句话，它拆成几步，交给你电脑上已装好的 AI 助手（Hermes / Codex / Claude Code / Ollama）去做，做完再让另一个助手核对结果。
- **装之前要知道**：免费使用（非开源）；装到 `%LOCALAPPDATA%\Programs\EveryMatch`，**不需要管理员权限，有没有 D 盘都能装**；安装包未签名。
- **装完先做什么**：点"生成方案"，看清要花多少钱、在哪个目录干活，再点执行。

## 1.5.0 更新要点（2026-12-06）

- **改为按用户安装**：`%LOCALAPPDATA%\Programs\EveryMatch`，不需要管理员权限，也不再要求 D 盘。
- **数据位置**：检测到 `D:\EveryMatch\data` 时继续用它（老数据不迁移）；没有 D 盘时自动用 `%LOCALAPPDATA%\EveryMatchData`。
- **版本号统一**：程序内部版本、控制面板显示版本、发布版本均为 1.5.0；显示名统一为 `EveryMatch`。
- **卸载只删程序**：不动你的任务数据。

历史版本（1.4.6 / 1.4.5 及更早）的更新要点见 [CHANGELOG.md](CHANGELOG.md)。

## 安装版怎么用

1. 下载 `EveryMatch_Setup_v1.5.0.exe`，双击安装（装到用户目录，不需要管理员权限）。
2. 若弹出"Windows 已保护你的电脑"，点**更多信息 → 仍要运行**。
3. 从开始菜单或桌面打开 `EveryMatch`。
4. 输入任务，先点**生成方案**看步骤与费用，确认后再执行。
5. 结果区显示"通过 / 无法核实 / 未通过"，点开能看这一步的证据。
6. 卸载在控制面板里，和普通软件一样；只删程序，数据留着。

## 系统要求

Windows 10 / 11 x64。建议本机已有至少一个可用的 AI 助手（Hermes / Codex / Claude Code / Ollama 任一）。程序本地运行，服务默认只监听 `127.0.0.1`。

## 数据在哪

- 有 D 盘：`D:\EveryMatch\data`（老用户数据不动）
- 没有 D 盘：`%LOCALAPPDATA%\EveryMatchData`
- 想换位置：设环境变量 `EVERYMATCH_DATA_DIR` 指到任意目录

## 核心功能

- **一句话变分工**：自动拆步骤，每步指定谁干、用什么模型、产出什么文件
- **按能力选人**：按能力标签与实测匹配本机 Agent 与模型
- **五种优化目标**：均衡 / 成本最低 / 速度最快 / 效果优先 / 隐私优先
- **真实执行不伪造**：真调本机 Agent，失败就报失败
- **独立验收**：高风险步骤由另一个 Agent 读产物正文与哈希判定，空占位文件过不了
- **失败停机 + 断点恢复**：某步失败不继续烧钱，重跑复用已完成步骤
- **全程留痕**：对话、计划、步骤、模型、产物、错误、费用都写本机数据库

## 工作原理

```text
你的一句话
   ↓  EveryMatch：按能力匹配 Agent 与模型 → 受控执行 → 产物落盘
独立验收：读验收条款 + 产物正文与哈希 → 通过 / 打回
```

支持的本机执行适配器：Hermes、Codex、Claude Code、OpenClaw、Local Ollama，以及「人工交接」（只出 HANDOFF.md 不执行）。

## 常见问题

**提示未知发布者？** 安装包未签名。核对上面的 SHA-256 后再选「仍要运行」。

**会不会一打开就自动跑任务？** 不会，默认先生成方案，确认后才执行。模型费用记在你自己账号上，软件不收费。

**左侧 Agent 显示不可用？** `online` 才是进程活着，`installed` 只是装了没连上；先在命令行手动跑一次那个 Agent 确认登录有效。

**任务一直转圈？** 看状态栏卡在哪个 Agent：多数是该 Agent 在等自己的登录授权，或本地模型上下文过大（会自动降到 16K 重试一次）。

**验收不通过？** 结果区会写原因（产物缺失、正文是占位、哈希对不上、没覆盖验收条款）。改描述或换模型重跑该步，已完成步骤会复用。

**会不会偷偷上传我的文件？** 不会。除了你自己配置的 Agent 发起的调用，程序不往外发数据，默认连局域网都不对其它机器开放。

**开源吗？** 不开源，只分发可运行包。允许与禁止的范围以 [LICENSE](LICENSE) 为准。

## 反馈

用仓库里的反馈模板开 Issue，写上产品版本、Windows 版本和复现步骤。安全问题不要发公开 Issue，按 [SECURITY.md](SECURITY.md) 用私人漏洞报告。
