# EveryMatch · 多智能体任务总控台

**简体中文** | [English](README_EN.md)

[![Verify Release Assets](https://github.com/puhuiai/everymatch/actions/workflows/verify-release-assets.yml/badge.svg)](https://github.com/puhuiai/everymatch/actions/workflows/verify-release-assets.yml)

![EveryMatch 社交预览](assets/social-preview.png)

![EveryMatch 界面](assets/ui-home.png)

<sub>EveryMatch 1.5.0 实际界面：9 个智能体，8 个已就绪；默认主路径是先「生成方案」，看清费用与工作目录再执行。</sub>

一句话说清楚要什么，它把任务拆成步骤，按能力挑本机的 Agent 去干，干完再做独立验收。软件免费，跑在你自己的 Windows 电脑上。从 2026-11-30 起，请直接装 Windows 安装包，不必再解压后用 pip 和 `start.ps1` 启动。

EveryMatch is a free Windows desktop console: one sentence becomes a multi-agent task plan.  
It drafts the steps first and runs them only after you confirm.  
Download: https://github.com/puhuiai/everymatch/releases/tag/everymatch-1.5.0-windows (`EveryMatch_Setup_v1.5.0.exe`).  
It needs Windows 10 or 11 and a D: drive. The program installs to `D:\EveryMatch\app`; data stays in `D:\EveryMatch\data`.  
The installer is unsigned, so Windows may show an unknown publisher.  
The software is free. Any model cost is paid on your own accounts.

### 第一次来，看这三行

- **它是什么**：Windows 桌面小工具。你写一句话，它拆成几步，交给你电脑上已装好的 AI 助手（Hermes / Codex / Claude Code / Ollama）去做，做完再让另一个助手核对结果。
- **装之前要知道**：免费使用（非开源）；装到 `D:\EveryMatchpp`，需要 D 盘；安装包未签名，Windows 可能提示"未知发布者"，点"更多信息 → 仍要运行"。
- **装完先做什么**：点"生成方案"，看清要花多少钱、在哪个目录干活，再点执行。

### 1.5.0 更新要点（2026-12-06）

- 改为按用户安装：`%LOCALAPPDATA%\Programs\EveryMatch`，**不需要管理员权限，也不再要求 D 盘**。
- 数据位置：有 D 盘仍放 `D:\EveryMatch\data`（老数据不动）；没有 D 盘自动放 `%LOCALAPPDATA%\EveryMatchData`。
- 版本号统一：程序内部版本、控制面板显示版本、发布版本均为 1.5.0；显示名统一为 `EveryMatch`。
- 独立产品页：<https://puhuiai.com.cn/everymatch/>

### 1.4.6 更新要点（2026-12-04）

- 助手没登录或断网时，不再让任务空等 300 秒，0.3 秒预检后直接换下一个。
- 指定的助手中途掉线，会自动按能力换人并同步换模型，不用重来。
- 任务产物里含 `.pyc` 等二进制文件时，"验收结果"不再空白。
- 审查这一步默认交给 Codex + Hermes；Claude 恢复登录后仍可参与。

### 1.4.5 更新要点（2026-12-01）
- 修复：桌面壳不再强制 600 秒回收阈值，重启后卡住的任务立即回收（原来会永久停在 running）。
- 修复：确定性单步验收不再返回写死的 92 分，改为不打分。
- 修复：重跑复用已完成步骤前校验产物仍在，产物缺失则重新执行。
- 修复：产物时间戳解析失败时不再默认「新鲜」，避免旧产物冒充本次成果。

## 下载

**推荐：Windows 安装版**（2026-11-30 发布）

- 发布页：<https://github.com/puhuiai/everymatch/releases/tag/everymatch-1.5.0-windows>
- 推荐安装包：`EveryMatch_Setup_v1.5.0.exe`（[直接下载](https://github.com/puhuiai/everymatch/releases/download/everymatch-1.5.0-windows/EveryMatch_Setup_v1.5.0.exe)）
- 短说明：随该 Release 的 `EveryMatch_1.4.5_windows_manual.html` / `.pdf`，仓库内见 [docs/everymatch-1.4.5-windows-manual.html](docs/everymatch-1.4.5-windows-manual.html)

需要 Windows 10 或 11，并且要有 D: 盘。双击安装后，程序在 `D:\EveryMatch\app`，数据在 `D:\EveryMatch\data`。安装包未签名，Windows 可能提示未知发布者：先点「更多信息」，再点「仍要运行」。软件免费。默认先生成方案，确认后才执行。调用云端模型的费用由你自己的账号承担。平台临时额度即将提供，现在还不能通过填写手机号或邮箱领取。

推荐包 SHA-256：`76c5bc121fce230c403a4c2eb2cfe1be8767abfe384ed099f6b23abd3280244a`（与该 Release 的 `SHA256SUMS-v145.txt` 一致，25,706,977 字节）

```powershell
Get-FileHash .\EveryMatch_Setup_v1.5.0.exe -Algorithm SHA256
```

同一发布页仍保留此前已发布的 `EveryMatch_Setup_v1.4.3-droot.exe`（SHA-256：`209a8443b0fac99c82eb8cf1657630fc036d61557f37ac449066671480f4e19e`，见 `SHA256SUMS-windows.txt`），没有删除或覆盖。

### Python / extract editions still available

- [独立版](https://github.com/puhuiai/everymatch/releases/tag/everymatch-1.4.3)：`EveryMatch_1.4.3_standalone.zip`
- [合并版（含普惠 AI V3.0）](https://github.com/puhuiai/everymatch/releases/tag/everymatch-1.4.3-puhui-v3.0)：`EveryMatch_1.4.3_puhui_ai_v3.0_merged.zip`

解压版需要 Python 3.10+。两个包默认都用 8090 端口，不要同时启动；要同时开就给其中一个设 `EVERYMATCH_PORT`。

| 版本 | 里面有什么 | 适合谁 |
|---|---|---|
| **Windows 安装版** | 总控台安装包。默认先出方案，确认后再执行 | 想直接装上就用的人 |
| **独立版（解压）** | 只有总控台：拆解、选 Agent、执行、独立验收 | 需求本来就说得很清楚、又要自己跑 Python 的人 |
| **合并版（解压）** | 独立版 + 普惠 AI 任务包层：一句话先补全成带目标/步骤/验收/预案的任务包，再执行 | 经常「一句话说不全」、要验收有条款可对的人 |

## 安装版怎么用

1. 确认是 Windows 10 或 11，并且有 D: 盘。
2. 下载 `EveryMatch_Setup_v1.5.0.exe`，双击安装。程序在 `D:\EveryMatch\app`，数据在 `D:\EveryMatch\data`。
3. 安装包尚未代码签名。Windows 可能提示「未知发布者」：先点「更多信息」，再点「仍要运行」。
4. 从桌面或开始菜单打开「EveryMatch（D盘）」。
5. 在输入框说明任务，先点「生成方案」看步骤，确认后再执行。执行前会确认费用和工作目录。
6. 卸载只删除程序目录，不会迁移或删除你原来在 C 盘的旧数据。

## 核心功能

- **一句话变分工**：自动拆步骤，每步指定谁干、用什么模型、产出什么文件
- **按能力选人**：466 条模型记录、383 条技能记录、6 个出厂智能体，按能力标签与实测匹配
- **五种优化目标**：均衡 / 成本最低 / 速度最快 / 效果优先 / 隐私优先
- **真实执行不伪造**：真调本机 Agent，失败就报失败
- **独立验收**：高风险步骤由另一个 Agent 读产物正文与哈希判定，空占位文件过不了
- **失败停机 + 断点恢复**：某步失败不继续烧钱，重跑复用已完成步骤
- **多智能体交接**：一个任务里 Codex 实现、Claude 审查，交接内容自动落盘
- **全程留痕**：对话、计划、步骤、模型、产物、错误、费用都写本机数据库

## 工作原理

```text
你的一句话
   ↓  （仅合并版）普惠 AI V3.0：补全成任务包（目标/步骤/工具/限制/验收/自测/预案/提示词）
EveryMatch：按能力匹配 Agent 与模型 → 受控执行 → 产物落盘
   ↓
独立验收：读验收条款 + 产物正文与哈希 → 通过 / 打回
```

支持的本机执行适配器：Hermes、Codex、Claude Code、OpenClaw、Local Ollama，以及「人工交接」（只出 HANDOFF.md 不执行）。

安装版默认先生成方案，确认后才执行。解压版若要先看方案，在「更多选项」里关掉「发送后自动执行任务」。

## 说明书

- [Windows 安装版说明书 1.4.5](docs/everymatch-1.4.5-windows-manual.html)（正文与该 Release 附件 `EveryMatch_1.4.5_windows_manual.html` 一致）
- [独立版说明书](docs/everymatch-1.4.3-manual.html)（2026-11-28 解压版）
- [合并版说明书](docs/everymatch-1.4.3-puhui-ai-v3.0-manual.html)（2026-11-28 解压版）

### 解压版三步

```powershell
# 1. 解压后装依赖（Python 3.10+）
python -m pip install -r requirements.txt

# 2. 启动
.\start.ps1        # 或双击 start.cmd

# 3. 浏览器打开
http://127.0.0.1:8090/orchestrator
```

## 数据在哪

安装版：程序 `D:\EveryMatch\app`，数据 `D:\EveryMatch\data`。卸载只删程序目录，不动你原来在 C 盘的旧数据。

解压版：全部在解压目录的 `data\`（数据库、附件、普惠模板）与 `missions\`（每个任务的工作区与产物）。停掉进程、删除该目录即清理，不写注册表。

## 常见问题

**提示未知发布者？** 安装包未签名。核对文件来自上面的 Release 后，选择「仍要运行」。

**没有 D: 盘？** 安装版需要 D: 盘。没有的话用上面的 Python / 解压版。

**会不会一打开就自动跑任务？** 安装版默认先生成方案，确认后才执行。费用记在你自己的模型账号上，软件本身不收费。

**双击 start.cmd 一闪而过？** 这是解压版。没装 Python 或没勾 PATH 时，`python --version` 会报「不是内部或外部命令」。

**端口被占用？** 解压版可 `$env:EVERYMATCH_PORT = 8091` 再启动。

**左侧 Agent 显示不可用？** `online` 才是进程活着，`installed` 只是装了没连上；先在命令行手动跑一次那个 Agent 确认登录有效。

**任务一直转圈？** 看底部状态栏卡在哪个 Agent；常见的两种情况是该 Agent 等自己的登录授权，或本地模型上下文太大（会自动降到 16K 重试一次）。

**验收不通过？** 结果区会写原因（产物缺失、正文是占位、哈希对不上、没覆盖验收条款）。改描述或换模型重跑该步，已完成步骤会复用。

**能给多人一起用吗？** 本版是本机单用户。多人用需要另做鉴权、配额、审计与密钥托管，不在本版承诺范围。

**会不会偷偷上传我的文件？** 不会。除了你自己配置的 Agent 发起的调用，程序不往外发数据；默认连局域网都不对其它机器开放。

**开源吗？** 不开源，只分发可运行包。允许与禁止的范围以 [LICENSE](LICENSE) 为准。

## 反馈

用仓库里的反馈模板开 Issue，写上产品版本、Windows 版本和复现步骤。解压版请再附构建标识与本机 Python 版本。

- 构建标识：独立版 `B-20261128-audit1`，合并版 `C-20261128-audit1`（`/api/stats` 可回读）
- 出厂用例：独立版 41/41；合并版 50/50，另继承普惠内核 41/41、提示词生成器 34/34

安全问题不要发公开 Issue。按 [SECURITY.md](SECURITY.md) 使用 GitHub 私人漏洞报告；若未开启，通过 <https://puhuiai.com.cn> 联系。