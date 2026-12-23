<!-- mcp-name: io.github.vmware-skills/vmware-vks -->

MCP onboarding: [positioning, connections, safety and audit](https://github.com/vmware-skills/marketplace/blob/main/docs/mcp-guide.md).

# VMware-VKS

<!-- weekly-highlights:2026-12-07:start -->
## This week — 7–13 December 2026

Based on main and published releases at the time of this update.

- Released 3.8.0: removed namespace delete --force as a confirmation bypass; destructive CLI execution requires an interactive terminal and a typed resource name.
- Workload-check bypass and human confirmation are distinct: --skip-workload-check still cannot skip the confirmation.
- Local regression and package checks passed. No new live Supervisor/TKC deletion was performed.

See [release notes](RELEASE_NOTES.md) for details.
<!-- weekly-highlights:2026-12-07:end -->

<a id="readme-overview"></a>

Work with Supervisor and VKS Kubernetes lifecycle using discovered APIs.

English · [简体中文](https://github.com/vmware-skills/VMware-VKS/blob/main/README-CN.md)

Community-maintained · MIT · Not an official VMware/Broadcom product.

[![24-second illustrative investigation demo](https://raw.githubusercontent.com/vmware-skills/marketplace/main/assets/demos/vmware-skills-en.gif)](https://github.com/vmware-skills/marketplace/releases/download/demos-2026-11-13-operations/vmware-skills-en.mp4)

Synthetic-data GIF; video includes redacted historical screenshots. [Download the AI-narrated family introduction (~3 min)](https://github.com/vmware-skills/marketplace/releases/download/demos-2026-11-13-operations/vmware-skills-en.mp4)

<a id="readme-capabilities-and-workflows"></a>

## Why use it?

- Inspect namespaces, VM classes and storage policies.
- Use explicit ClusterClass and server validation where supported.
- Expose conditions and discovery gaps instead of guessing.

<a id="readme-quick-start"></a>

## Get started

Install the published CLI and inspect its commands:

```sh
uv tool install vmware-vks==3.8.1
vmware-vks --help
```

Requires uv and Python >=3.10. Configure targets and credentials locally before remote queries. [Setup guide](https://github.com/vmware-skills/VMware-VKS/blob/main/skills/vmware-vks/references/setup-guide.md).

One-click installs, after local setup: [Claude Desktop extension (.mcpb)](https://github.com/vmware-skills/VMware-VKS/releases/download/v3.8.1/vmware-vks-3.8.1.mcpb) · [Install in VS Code](https://insiders.vscode.dev/redirect/mcp/install?name=vmware-vks&config=%7B%22type%22%3A%22stdio%22%2C%22command%22%3A%22uvx%22%2C%22args%22%3A%5B%22--from%22%2C%22vmware-vks%3D%3D3.8.1%22%2C%22vmware-vks-mcp%22%5D%7D). Both run the same pinned 3.8.1 server. The desktop extension starts with read-only tools; change *Tools to offer* to `all` for writes.

For agent-host installation, use the [setup guide](https://github.com/vmware-skills/VMware-VKS/blob/main/skills/vmware-vks/references/setup-guide.md) and [Cursor, Codex, Gemini CLI, Cline and local-model examples](https://github.com/vmware-skills/marketplace/blob/main/docs/agent-hosts.md).

Choose a model with the [shared model-fit workflow](https://github.com/vmware-skills/marketplace/blob/main/model-fit/RUNNER.md): compare the same tasks, review quality and safety, then select the smallest tested passing configuration per task group; this is not a production guarantee.

<a id="readme-safety-and-audit"></a>

## Know the boundaries

Includes lifecycle writes and kubeconfig export. API/GVK support is target-specific; package availability is not a claim of positive 9.1/Supervisor live validation.

<a id="readme-mcp-configuration"></a> <a id="readme-troubleshooting"></a> <a id="readme-reference"></a>

## Go deeper

- [Capabilities](https://github.com/vmware-skills/VMware-VKS/blob/main/skills/vmware-vks/references/capabilities.md)
- [CLI reference](https://github.com/vmware-skills/VMware-VKS/blob/main/skills/vmware-vks/references/cli-reference.md)
- [Agent guardrails](https://github.com/vmware-skills/VMware-VKS/blob/main/skills/vmware-vks/references/agent-guardrails.md)
- [Detailed usage and architecture](https://github.com/vmware-skills/VMware-VKS/blob/main/skills/vmware-vks/references/detailed-guide.md)
- [MCP launch configuration](https://github.com/vmware-skills/VMware-VKS/blob/main/.mcp.json)
- [Canonical skill instructions](https://github.com/vmware-skills/VMware-VKS/blob/main/skills/vmware-vks/SKILL.md)

<a id="readme-companion-skills"></a>

Part of [VMware Skills](https://github.com/vmware-skills/marketplace): 15 skills, 14 MCP servers and one shared Policy library. If it helps your work, star the family portal.

<a id="readme-license"></a>

[Issues and feedback](https://github.com/vmware-skills/VMware-VKS/issues) · [MIT](https://github.com/vmware-skills/VMware-VKS/blob/main/LICENSE)

Testing: [local tests and validation boundaries](TESTING.md).
