<!-- mcp-name: io.github.vmware-skills/vmware-vks -->

MCP 接入：[定位、连接方式、安全与审计指南](https://github.com/vmware-skills/marketplace/blob/main/docs/mcp-guide-CN.md)。

# VMware-VKS

<!-- weekly-highlights:2026-12-07:start -->
## 本周更新 — 2026 年 12 月 7–13 日

以下区分截至本次更新时的主线改动与已发布内容。

- 发布 3.8.0：移除 namespace delete --force 确认旁路；破坏性 CLI 操作必须在交互终端中回输资源名称。
- 工作负载检查与人工确认分开：--skip-workload-check 仍不能跳过确认。
- 本地回归与安装包检查通过，未新增真实 Supervisor/TKC 删除操作。

详见[发布说明](RELEASE_NOTES.md)。
<!-- weekly-highlights:2026-12-07:end -->

<a id="readme-overview"></a>

基于实际发现的 API 处理 Supervisor 与 VKS Kubernetes 生命周期。

[English](https://github.com/vmware-skills/VMware-VKS/blob/main/README.md) · 简体中文

社区维护 · MIT 开源 · 非 VMware/Broadcom 官方产品。

[![24 秒调查示意演示](https://raw.githubusercontent.com/vmware-skills/marketplace/main/assets/demos/vmware-skills-zh.gif)](https://github.com/vmware-skills/marketplace/releases/download/demos-2026-11-13-operations/vmware-skills-zh.mp4)

GIF 使用合成数据；视频包含脱敏的历史截图。[下载家族 AI 配音介绍（约 3 分钟）](https://github.com/vmware-skills/marketplace/releases/download/demos-2026-11-13-operations/vmware-skills-zh.mp4)

<a id="readme-capabilities-and-workflows"></a>

## 能解决什么问题？

- 检查命名空间、VM Class 与存储策略。
- 在受支持的目标使用显式 ClusterClass 与服务端校验。
- 展示条件状态与发现缺口，避免猜测。

<a id="readme-quick-start"></a>

## 快速开始

安装已发布 CLI，并查看可用命令：

```sh
uv tool install vmware-vks==3.8.1
vmware-vks --help
```

需要 uv 与 Python >=3.10。远程查询前，在本地配置目标与凭据。[配置指南](https://github.com/vmware-skills/VMware-VKS/blob/main/skills/vmware-vks/references/setup-guide.md)。

完成本地配置后可一键安装：[Claude Desktop 扩展（.mcpb）](https://github.com/vmware-skills/VMware-VKS/releases/download/v3.8.1/vmware-vks-3.8.1.mcpb) · [在 VS Code 中安装](https://insiders.vscode.dev/redirect/mcp/install?name=vmware-vks&config=%7B%22type%22%3A%22stdio%22%2C%22command%22%3A%22uvx%22%2C%22args%22%3A%5B%22--from%22%2C%22vmware-vks%3D%3D3.8.1%22%2C%22vmware-vks-mcp%22%5D%7D)。两者运行同一个固定的 3.8.1 版本。桌面扩展默认只提供只读工具，需要写操作时把“Tools to offer”改为 `all`。

Agent 宿主安装见本模块的[配置指南](https://github.com/vmware-skills/VMware-VKS/blob/main/skills/vmware-vks/references/setup-guide.md)，以及 [Cursor、Codex、Gemini CLI、Cline 与本地模型示例](https://github.com/vmware-skills/marketplace/blob/main/docs/agent-hosts-CN.md)。WorkBuddy 用户可在 [SkillHub](https://skillhub.cn) 搜索 `vmware-vks` 安装技能，并按 [WorkBuddy 说明](https://github.com/vmware-skills/marketplace/blob/main/docs/agent-hosts-CN.md#workbuddy) 注册 MCP。

选模型可用[共享模型自测流程](https://github.com/vmware-skills/marketplace/blob/main/model-fit/RUNNER-CN.md)：统一任务、复核质量与安全，再按任务组选择最小已测通过配置；不代表生产质量保证。

<a id="readme-safety-and-audit"></a>

## 使用边界

包含生命周期写操作及 kubeconfig 导出。API/GVK 支持取决于目标；包可下载不代表已有 9.1/Supervisor 正向真机验证。

<a id="readme-mcp-configuration"></a> <a id="readme-troubleshooting"></a> <a id="readme-reference"></a>

## 详细文档

- [能力范围](https://github.com/vmware-skills/VMware-VKS/blob/main/skills/vmware-vks/references/capabilities.md)
- [CLI 用法](https://github.com/vmware-skills/VMware-VKS/blob/main/skills/vmware-vks/references/cli-reference.md)
- [Agent 使用约束](https://github.com/vmware-skills/VMware-VKS/blob/main/skills/vmware-vks/references/agent-guardrails.md)
- [详细用法与架构](https://github.com/vmware-skills/VMware-VKS/blob/main/skills/vmware-vks/references/detailed-guide-CN.md)
- [MCP 启动配置](https://github.com/vmware-skills/VMware-VKS/blob/main/.mcp.json)
- [唯一技能指令正本](https://github.com/vmware-skills/VMware-VKS/blob/main/skills/vmware-vks/SKILL.md)

<a id="readme-companion-skills"></a>

属于 [VMware Skills 家族](https://github.com/vmware-skills/marketplace/blob/main/README-CN.md)：15 个 skill、14 个 MCP server 与一个共享 Policy 库。如果对你有用，欢迎 Star 家族门户。

<a id="readme-license"></a>

[问题与反馈](https://github.com/vmware-skills/VMware-VKS/issues) · [MIT](https://github.com/vmware-skills/VMware-VKS/blob/main/LICENSE)

测试：[本地测试与验收边界](TESTING-CN.md)。

### Harbor 退出码与诊断范围

`vmware-vks harbor`保留原JSON输出；含`error`时退出1，成功列表（包括空列表）退出0。内置registry API已移除时按返回的Supervisor Services指引处理。`doctor`检查每个已配置目标的VKS就绪状态：vCenter连接成功但没有运行中的Supervisor时，WCP检查仍失败。请配置计划用于VKS的目标，并按需启用Workload Management。
