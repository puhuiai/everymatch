# EveryMatch 1.4.3 Windows 安装版

发布页：[everymatch-1.4.3-windows](https://github.com/puhuiai/everymatch/releases/tag/everymatch-1.4.3-windows)。安装包文件名为 `EveryMatch_Setup_v1.4.3-droot.exe`。下面从「免费桌面软件」起，与该 Release 附件 `EveryMatch_1.4.3_windows_manual.md` 一致。

免费桌面软件。用一句话说清要做的事，它会先生成方案，经你确认后再执行。

## 功能介绍

- 把一句话任务拆成可执行步骤
- 按步骤选择本机可用的智能体来完成
- 默认先出方案，不自动执行
- 执行前会确认费用和工作目录；默认只在该任务目录里工作
- 程序和数据默认放在 D 盘，不以 C 盘作为主目录

本软件免费。若任务需要调用云端模型，费用由你自己的账号承担。

## 使用说明

1. 需要 Windows 10 或 11，并且要有 D 盘。
2. 下载 `EveryMatch_Setup_v1.4.3-droot.exe`，双击安装。程序在 `D:\EveryMatch\app`，数据在 `D:\EveryMatch\data`。
3. 本安装包尚未代码签名。Windows 可能提示「未知发布者」，选择「仍要运行」即可。
4. 安装完成后，从桌面或开始菜单打开「EveryMatch（D盘）」。
5. 在输入框说明任务，先点「生成方案」查看步骤；确认后再执行。
6. 卸载只删除程序目录，不会迁移或删除你原来在 C 盘的旧数据。

## 校验

- 文件：`EveryMatch_Setup_v1.4.3-droot.exe`
- SHA-256：`209a8443b0fac99c82eb8cf1657630fc036d61557f37ac449066671480f4e19e`

校验命令：

```powershell
Get-FileHash .\EveryMatch_Setup_v1.4.3-droot.exe -Algorithm SHA256
```
