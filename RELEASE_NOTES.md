## v3.8.1 (2026-12-23) — Refuse unsupported9.x guest exports

- Refuse the confirmed vCenter9.x guest kubeconfig path before building/writing an unusable Supervisor-token configuration; return complete official guest-name/namespace login guidance through CLI/MCP.
- Include merged Harbor error exit handling, bounded error guidance, condition provenance and signal-cleanup regression fixes.
- Independent source/installed identity and original CLI/MCP/audit replay cover guest refusal/file preservation and Supervisor export/read success. Guest credential exchange, CA/role/expiry matrices, full CR/schema/upgrade paths and8.x Supervisor comparison remain pending. The original intermittent TERM regression failure remains recorded with root cause unknown.

中文：在生成无效guest配置前明确拒绝已确认的9.x路径，CLI/MCP返回完整官方登录参数；包含已合并Harbor退出码、错误提示、条件来源及信号清理修复。独立原始轨迹验证guest拒绝/文件不变与Supervisor读取成功。guest真实凭据、CA/角色/过期、完整CR/schema/升级与8.x对照仍待验；原TERM间歇失败保留待定位。

## Unreleased

- Harbor CLI exits 1 for an error JSON and preserves successful lists; clarify all-target VKS readiness checks.
- Harbor CLI错误JSON退出1，成功列表保持原行为；明确doctor检查全部已配置目标的VKS就绪状态。

- Preserve reported Cluster condition reason, transition time and generation metadata in get_tkc_cluster; missing values remain unknown.
- get_tkc_cluster保留条件原因、转换时间和generation元数据；缺失值保持未知。

## v3.8.0 (2026-12-13)

Remove namespace deletion confirmation bypass; refuse noninteractive destructive CLI execution and retain previews.

Requires vmware-policy>=1.26.0 so installation uses the validated shared contracts.

Validation details and remaining device/SDK limits are retained in the following entries. Local synthetic checks do not establish new live backend compatibility.

## Unreleased

- Shorten Supervisor connection and invalid-address guidance so the 300-character error output retains the address, CA trust and retry steps.
- 缩短 Supervisor 连接失败及无效地址提示，使 300 字符错误输出完整保留地址配置、CA 信任与重试步骤。

- Prepare the bounded session-cleanup worker before stop signals are installed; a stop while the main thread holds Python's thread registry lock still runs atexit callbacks. Keep the existing 5-second cleanup deadline and add a deterministic lock-held regression.
- 提前准备会话清理线程，避免停止信号打断线程登记临界区时无法运行退出回调；保持原 5 秒清理期限，并补充确定性回归。

## v3.7.2 (2026-11-11) — Read 9.1 Supervisor version through the supported upgrades API

On vCenter 9.1+, resolve a compute cluster through Supervisor summaries and topology, then read its version from software/supervisors/upgrades. Do not substitute a compute MoRef for a Supervisor ID or fall back through the retired software/clusters endpoint. Missing/ambiguous/denied evidence remains unknown. Existing cluster health reads and pre-9.1 behavior are retained. Supervisor lookup is bounded to 20 entries; positive 9.1 appliance validation remains unavailable.

Validation: focused before-fix reproductions and repository regression suites; synthetic API contracts do not establish a positive 9.1/PAIS/Horizon appliance result.

## v3.7.0 — ClusterClass selection and discovered v1beta2 schema adaptation

Released 2026-11-09.

* Support discovered Cluster API v1beta2 alongside v1beta1, with schema-specific ClusterClass references and drain timeout fields.
* Allow explicit ClusterClass name/namespace in CLI and MCP creation; require it on v1beta2. MCP preview and apply validate with Supervisor admission dry-run and strict fields before persistence. Offline CLI templates remain unvalidated; no automatic rebase or variable conversion is performed.
* Read current readiness conditions without turning absent/Unknown evidence into a healthy result. No end-to-end VCF 9.1 or guest kubeconfig compatibility is claimed.

## v3.7.1 (2026-11-10) — Split MCP and cluster CLI registration

Separate Supervisor, cluster and access MCP registrations and cluster CLI callbacks while preserving the original shared runtime, aliases, tool metadata/order, Policy, audit and confirmation gates. Keep modern ClusterClass/CAPI behavior unchanged. Source guard checks cover extracted callbacks without lowering coverage floors.

Validation: existing suites, complete CLI/MCP surface comparison, structural guard checks and security scanning; exact results are retained in the private release record. Live 9.1/Supervisor, PAIS, NSX and Horizon validation is not established by synthetic tests.

中文：本轮修复和重构范围见上述说明；保留既有 Policy、审计及确认门。合成测试不代表 9.1/Supervisor、PAIS、NSX 或 Horizon 正向真机验证。

## v3.6.1 — Security documentation and Gemini extension packaging

Released 2026-11-09.

Clarify actual capability, credential, local-write and transport boundaries where applicable.
Pin documented setup/fallback tools and make credential examples owner-only before writing,
without overwriting existing files. Runtime permissions, TLS defaults and approval behavior are unchanged.
These edits do not establish a new ClawHub scan verdict.

Add the root Gemini CLI extension manifest and discovery metadata, using the existing canonical skill and exact MCP package version. No duplicate skill entrypoint is introduced.

Runtime infrastructure operations, permissions, TLS defaults and confirmation behavior are unchanged. No new vSphere/VCF 9.x or live product compatibility is claimed. ClawHub skill and bundle verdicts are checked separately after publication; documentation corrections are not a clean-scan claim.

## v3.6.0 — complete worker-pool evidence and measured API discovery (2026-11-08)

* Update public author/project contact metadata to `zhouwei008@gmail.com`.

### measured Cluster API discovery
* Live TKC lifecycle calls require an actually served `cluster.x-k8s.io/v1beta1` schema. Failed/invalid discovery and unsupported-only versions stop before resource reads/writes; successful or guessed versions are no longer cached across sessions or namespaces. Authentication failures remain explicit, with 401 token invalidation and discovery-client cleanup.
* Removed the incorrect assumption that Cluster API release v1.x means an object API named `v1`. Offline YAML generation rejects unimplemented schemas and CLI create dry-runs explicitly identify their legacy template as unvalidated. This does not implement modern ClusterClass selection, `v1beta2` or 9.1 guest authentication.

### complete worker-pool view
* `get_tkc_cluster` now returns every declared `worker_pools` entry and
  `worker_replica_total` when all fixed counts are known. An autoscaled or
  missing pool count makes the total `null`; the legacy `worker_replicas`
  remains the first pool only. No new write behavior or 3.8 compatibility
  claim is introduced. Real VCF 9.1/VKS 3.8 validation is pending.


## v3.5.0 — vCenter 9.1 Supervisor upgrade advisory report (2026-11-01)

* New read-only `get_supervisor_upgrade_risk` tool and `vmware-vks supervisor upgrade-risk --to 9.1.1` command report the source vCenter version/build, Supervisor inventory, and whether the published 9.1.0/9.1.1 advisory matrix applies. An unreadable inventory or unrecognized source version stays `unknown`.
* The VUMDB schema is **always `unmeasured`** and upgrade clearance is **never established** by this report. For an affected Supervisor/VKS environment, run the official checker in [Broadcom KB 455737](https://knowledge.broadcom.com/external/article/455737) or VDT, remediate if required, and back up vCenter and Supervisor before upgrading. The no-Supervisor path was checked against a live vCenter 8.0.3; the affected 9.1 Supervisor path still needs live validation.

## v3.4.2 — the `confirmed` / `dry_run` aliases are gone

* **Breaking for callers still sending the old aliases:** `dry_run` on `create_namespace` and `create_tkc_cluster`,
  and `confirmed` / `dry_run` on `delete_namespace` and `delete_tkc_cluster`, are removed. A call that passes one
  is refused as an unknown argument ("Extra inputs are not permitted") and changes nothing; pass `confirm=true`.
  A call without `confirm` previews, as before.

## v3.4.1 — a login refused with NoPermission gets an authored error, not the raw fault (2026-10-19)

* **A login vCenter refuses with `NoPermission` now names the target and points at `doctor`.** Found on a vCenter
  8.0.3 lab (follow-up to AIops#47): vCenter refuses the login itself for an account that may not log in, and VKS
  showed the raw fault. It is now a configuration error naming the target and `doctor`. Unlike the vSphere skills it
  does not claim "no vSphere role": an account with only Supervisor namespace permissions is a real VKS user. Other
  faults are unchanged.

## v3.4.0 — roles for network callers (HLD §18)

* Declares the role metadata vmware-policy ≥ 1.24.0 needs to apply **roles** to this server over HTTPS
  (HLD §18): how a missing target resolves, and that `issue_supervisor_kubeconfig` and `issue_tkc_kubeconfig` escape a role (they issue a Supervisor token that acts as the account). With an older vmware-policy nothing changes. Once an operator runs
  `vmware-audit roles enable`, a token's role decides which tools and targets it may use here; a refused call is
  audited as `denied`. See vmware-policy's README, "Roles for network callers".
* A target-limited role is checked against the same config the connection uses: the copy the server's connection manager loaded on its first connection. Edit `config.yaml` and restart for both to see the change.
* README and setup guide: one endpoint for several people or roles.

## v3.3.2 — tools may not touch this server's own control files

* **Security fix (HLD §18 step 0).** `issue_*_kubeconfig(output_path)` could name this server's own files, so over HTTPS a token holder could
  overwrite `$OPS_HOME/mcp-tokens` or `rules.yaml`, or read a skill's `.env`. A path that resolves into `$OPS_HOME`,
  a `~/.vmware-*` directory, a `VMWARE_*_CONFIG` directory, or the server's token file or TLS key/certificate is now
  refused before anything is read or written. Over a network transport these tools read and write host files only
  inside `VMWARE_MCP_FILE_ROOT` (unset: refused). Needs vmware-policy 1.23.1.

## v3.3.1 — "session is not authenticated" names both causes (AIops#47)

* `NotAuthenticated` (session expired, or an account with no vSphere role) now says both causes and the remedy
  for each, on the CLI (it was a raw traceback) and over MCP (it was `NotAuthenticated: operation failed.` plus a
  hint to check credentials). It no longer carries the "check credentials" hint; the password is not the problem.
* Unlike the other vSphere skills, VKS does **not** refuse a login that shows no session at connect time: an
  account that holds only Supervisor namespace permissions can look the same to any vSphere-role check and still
  work, so a refusal would break it. The error is named on the first call that fails instead.
* Requires vmware-policy 1.23.0.

## v3.3.0 — calls run side by side on one target; `get_access_info`

**Concurrent calls (HLD §16 D-13(2)).** On a shared HTTPS server, calls no longer wait for each other:

* Each call holds its own vCenter session for as long as it runs, so two calls never share one SOAP connection.
  Calls on the same target, or naming no target, now run side by side.
* The server keeps up to `VMWARE_MCP_POOL_SIZE` (default 2) vCenter sessions per target. Each is a login on the
  target. A call waits at most 300 s for a free session, then fails with a message naming the setting.
* The vSphere Automation (REST) session id and the Supervisor `/wcp/login` token stay shared per vCenter and
  account. Calls that need a new one at the same moment now share one login instead of each opening a session,
  and a call whose REST session was refused no longer discards the fresh one another call just obtained.
* The CLI and stdio are unchanged: one session per target.

**Check what the account may do (HLD §17 D-17).** New read tool `get_access_info` (CLI: `vmware-vks access-info
[--tool NAME] [-t TARGET]`) reports which account the server uses and, per tool, whether it holds the vSphere
privileges the tool needs on the root folder. `not_granted_at_root` is not "no access"; `undetermined` is never read
as granted. Kubernetes calls (TKC, VM Service, kubeconfigs) are authorized by the namespace's own view/edit/owner
permission, which this cannot check, so those tools always report `undetermined`. Namespace writes are checked
against Namespaces.Configure.
24 MCP tools (15 read, 9 write).

Requires `vmware-policy>=1.22.0`.

## v3.2.0 — serve MCP over HTTPS

`vmware-vks mcp` can now serve the network as well as stdio (HLD §16, via vmware-policy 1.21.0):

```bash
vmware-audit token create alice          # once per caller; shown once
vmware-vks mcp --transport https --host 0.0.0.0 --port 8443 \
    --cert server.pem --key server-key.pem --public-name mcp.example.com
```

Connect a client and manage callers (Claude Code shown; any MCP client with streamable HTTP and custom headers works):

```bash
claude mcp add --transport http vmware-vks https://mcp.example.com:8443/mcp \
    --header "Authorization: Bearer $VMWARE_MCP_TOKEN"
vmware-audit token list                  # names only
vmware-audit token revoke alice          # refused from its next request, no restart
```

* Every request needs `Authorization: Bearer <token>`; the server will not start without a token, refuses Host or
  Origin values outside `--public-name`, and checks itself (unauthenticated requests must get 401) before it
  binds. `--transport http` binds loopback only, for a TLS-terminating reverse proxy.
* Audit rows record the caller as `token:<name>` and the surface as `mcp-https`. Calls naming different targets
  run in parallel; calls naming no target run one at a time.
* stdio remains the default; the `vmware-vks-mcp` console script and `python -m` are unchanged.
* Everyone who can reach the endpoint acts with this server's account; run one endpoint per privilege level.
* Requires `vmware-policy>=1.21.0` and `mcp>=1.28`.

## v3.1.0 — offer only read tools, plus chosen write tools

`vmware-vks mcp` can now offer a subset of this server's tools (HLD §17 D-16, via vmware-policy 1.20.0):

```bash
vmware-vks mcp --expose read --allow-write create_namespace
```

* `--expose read` (or `VMWARE_VKS_MCP_EXPOSE=read`) keeps only tools annotated `readOnlyHint: true`; `--allow-write a,b`
  (or `VMWARE_VKS_MCP_ALLOW_WRITE`) keeps chosen write tools on top. The default is unchanged: every tool.
* A bad value, or a name that is not a write tool of this server, stops the server before it serves (exit 2).
  Flags and environment variables are not mixed; a blank flag counts as not given. Pre-2.0 names are accepted.
* This limits what clients are offered; it is not authorization. See "Limiting which tools are offered" in
  `references/setup-guide.md`, which also notes that an agent with a shell can bypass MCP, so the account itself
  must be least-privilege.
* Requires `vmware-policy>=1.20.0`.

## v3.0.1 — the Supervisor login goes to the Supervisor (issue #13)

Reported in [#13](https://github.com/vmware-skills/VMware-VKS/issues/13) from a live VCF 9.1 (vCenter 9.1.0,
Supervisor v1.32.9): `POST https://<vcenter>/wcp/login` answers **404**, while the same request to the Supervisor
API endpoint answers 200 with the `session_id` JWT, and that JWT works as a bearer against the Supervisor API.
`get_wcp_token` logged in at the vCenter host from `config.yaml`, so on 9.1 every Supervisor and TKC call failed.

* The login now goes to the Supervisor API endpoint that vCenter publishes for the running Supervisor
  (`api_server_cluster_endpoint`), without its port: the published endpoint may carry 6443, while `/wcp/login`
  is served on 443. The token cache and its invalidation on 401 use the same host.
* New optional per-target **`supervisor_host`** in `config.yaml`. When set, it is used for the login **and** for
  every Supervisor API call (kubeconfig `server`, preflight probe), without asking vCenter. Use it when the
  published endpoint is not reachable from the machine running the skill. The login goes to its host on 443;
  Kubernetes calls keep a port if you give one (`sup.example.com:6443`). A bare IPv6 address and a trailing FQDN
  dot are accepted; one parser serves both uses, so a bad port is refused the same way on both.
* An address that does not leave a usable host (empty, contains whitespace, not a hostname or IP) is refused with
  a teaching error before any request; the value is not echoed.
* A transport failure at the login now says the **Supervisor** is unreachable, names where its address came from,
  and points to `supervisor_host` and to trusting the Supervisor's CA. It used to give the vCenter remedy, and
  `vmware-vks check` (which tests vCenter) would pass. `http.client.HTTPException` (an unusable URL, a connection
  dropped mid-response) is now a teaching error instead of a raw exception.
* `vmware-vks preflight-auth` resolves the login address first and reports where it came from; a 404 now suggests
  `supervisor_host` as well as a different endpoint path.

**Not verified live:** vSphere 7 and 8. The old target (vCenter) was never confirmed there either; the only live
data point is 9.1. If `preflight-auth` reports 404 at the Supervisor on 7/8, please tell us on #13.

## v3.0.0 — kubeconfig tools are named for what they do

Two MCP tools are renamed. Both hand back a kubeconfig that embeds a live Supervisor bearer token (JWT from
`/wcp/login`) acting as the configured vCenter account for hours. That is issuing a credential, not reading
something — the tools have been annotated `readOnlyHint: false` since 1.x, but a `get_` name still told agents
(and people writing deny rules) that they only read. The family's verb-first convention reserves `get_` for reads.

| Old name (2.x) | New name (3.0.0) |
|---|---|
| `get_supervisor_kubeconfig` | `issue_supervisor_kubeconfig` |
| `get_tkc_kubeconfig` | `issue_tkc_kubeconfig` |

* The server exposes only the new names. Clients and prompts that call the old names must switch. Saved
  vmware-pilot workflows keep working: Pilot ≥ 2.0.0 translates the old step names (install VKS 3.0.0 and
  Pilot 2.0.0 together — Pilot 2.0 calls the new names, which VKS 2.x does not register).
* CLI commands are unchanged (`vmware-vks kubeconfig supervisor`, `vmware-vks kubeconfig get`); their audit rows
  now carry the new tool names.
* Parameters, annotations (`risk_level="medium"`, `sensitive_result=True`) and behaviour are unchanged.
* Deny rules in `~/.vmware/rules.yaml` written with the old names keep working with vmware-policy ≥ 1.19.0, which
  matches both names; `vmware-audit policy` lists any rule that now matches more.

## v2.0.0 — MCP tools renamed verb-first

The family now follows one naming convention for MCP tools: the verb comes first, and a domain word is added
wherever a bare noun would collide with another skill's tool. Twenty of this server's 23 tools already followed
it and keep their names. The three VM Service tools change.

| Old name (1.x) | New name (2.0.0) |
|---|---|
| `list_vm_snapshots` | `list_vm_service_snapshots` |
| `list_vm_groups` | `list_vm_service_groups` |
| `list_vm_network_interfaces` | `list_vm_service_network_interfaces` |

**Why these three.** In 2.0 the vSphere snapshot tool of vmware-aiops and vmware-monitor takes the name
`list_vm_snapshots`. This server's tool lists something different: `VirtualMachineSnapshot` objects of the
Kubernetes VM Service (vm-operator CRDs in a vSphere Namespace), not vSphere VM snapshots. Two different things
under one name would let a client call the wrong one, so all three VM Service tools now say `vm_service`.

* The server exposes only the new names. Clients that call the old names must switch.
* CLI commands are unchanged (`vmware-vks vm snapshots` etc.); their audit rows now carry the new tool names.
* Tool count, parameters, annotations and behaviour are unchanged.
* Deny rules in `~/.vmware/rules.yaml` written with old names keep working with vmware-policy ≥ 1.18.0 (it matches
  both names); `vmware-audit policy` lists any rule that now matches more.

## v1.12.0 — the MCP instructions name the configured targets

`initialize` hands the client this server's `instructions`, and for a skill whose every tool takes a target that
text is the only place the client learns which targets exist. Until now this one shipped no instructions at all. The model then
called tools with no target, got whatever the default was, and answered confidently about the wrong system —
measured in vmware-monitor on 2026-09-15, where a standalone ESXi host was the default, so "how many VMs does the
vCenter have" was answered from that host.

The instructions now carry, built from the loaded config on every server start:

* **`Configured targets:`** — each configured target with its host, and which one answers when none is named.
* **`Choosing a target:`** — how to pick one from what the user asked, and to ask rather than guess when the
  request does not say and the targets would answer differently.

**A config that cannot be read is said out loud, not dropped.** On a machine that has not run `init` yet — every
new install — this server now reports `Configured targets: could not be read (FileNotFoundError) — run `vmware-vks doctor`.` instead of falling silent. A client shown no listing cannot
tell "this skill has no targets worth naming" from "this skill could not read them", and only the first reading
produces a confident answer about a system nobody chose. Only the error's type is included; its text quotes the
config path.

No tool, parameter or result shape changed. A new family gate (`mcp_instructions_name_targets.py`, in
`family_smoke`) probes every server under an empty HOME, so the check runs in the state a new user is in rather
than the one the developer happens to be in.

## v1.11.0 — the two creates and two deletes preview by default and report their blast radius

HLD §7 (revised 2026-09-16), MCP surface only. The CLI (`--apply`, `--dry-run`, the typed confirmations) is
unchanged.

**Breaking for MCP callers:**

* `create_namespace`, `create_tkc_cluster`, `delete_namespace` and `delete_tkc_cluster` take
  `confirm: bool = False`. A call without `confirm=True` changes nothing and returns
  `{"action": "preview", "blast_radius": {...}, "hint": ...}`. The preview response no longer carries
  `dry_run: true`, `spec`, `yaml` or `warning` at the top level: `spec` (namespace create) and `yaml` (TKC
  create) are inside `blast_radius`, `dry_run` and `warning` are gone, and a create preview's `action` is
  `"preview"` rather than `"create_namespace"`.
* `confirmed` and `dry_run` are deprecated aliases (default `None`), removed in the next minor release. The more
  cautious reading wins: `confirmed=True, dry_run=False` still deletes and `dry_run=False` still creates, but
  `confirmed=False` or `dry_run=True` previews even next to `confirm=True`. A response to a call that used an
  alias carries `"deprecated": "<name> is deprecated; use confirm. Removed in the next minor release."`
* The acting responses gain `action` (`created` / `deleted`) and `blast_radius`; their old keys stay.

**What `blast_radius` reports:**

* `delete_namespace`: the namespace and its `config_status`; its TKC clusters, VirtualMachines (VM Service) and
  PVCs, as counts plus up to 16 names each.
* `delete_tkc_cluster`: phase, Kubernetes version, control-plane nodes, worker nodes per pool and in total, and
  the running Deployments, StatefulSets and DaemonSets. A pool with no `replicas` (sized by the cluster-autoscaler)
  is reported as `autoscaled` with the `min_size` / `max_size` from its
  `cluster.x-k8s.io/cluster-api-autoscaler-node-group-{min,max}-size` annotations; the total is then
  `worker_nodes: null` plus `worker_nodes_range` (`null` when a pool declares no range). With `force=True` the
  workload check is not run at all, as before, and the radius says so under `skipped`.
* `create_namespace`: the spec that would be posted and whether the name is already taken.
* `create_tkc_cluster`: node counts, VM class, storage class, the resolved Cluster API version, the YAML manifest,
  and whether the name is already taken in the namespace.

**New refusals on `confirm=True`** (returned as the usual `{"error", "hint"}` envelope, audited as a failure,
nothing changed): the existing guards (TKC clusters inside a namespace, running workloads in a cluster), a
namespace or cluster name that already exists, and any part of the blast radius that could not be read (a
namespace list that is not a list counts as unread, not as "no namespaces"). An autoscaled worker pool is **not**
a gap — deleting the cluster removes all its nodes whatever their number — so it does not block a delete; an
unreadable workload check still does, unless `force=True`, and both workload refusals name that escape. A
misspelt cluster name returns the usual 404 teaching error (`run list_tkc_clusters`) on preview and on
`confirm=True`. A refusal's envelope also carries `blast_radius`. Reading the VMs in a namespace uses the VirtualMachine list on
the pinned `vmoperator.vmware.com` group; a Supervisor without VM Service reports zero VMs, not a failure.

* An undo token is now recorded only when a create really created something. The undo descriptors now pass
  `confirm: true` instead of `confirmed` / `dry_run`.
* Requires `vmware-policy>=1.17.0`, which audits a `confirm=False` preview as `dry_run` and redacts long
  audit text in linear time.

## v1.10.3 — a stopped MCP server exits within five seconds, even if its logout hangs

A correction to 1.10.2, from an independent review on 2026-09-15. 1.10.2 made the server log out when Claude
Code stops it: the first stop signal ignored further stop signals and ran the `atexit` logout. The logout had no
time limit. pyVmomi connects with `httpConnectionTimeout=None`, so a logout to a vCenter that stopped answering,
or one waiting on the SOAP connection lock a tool call held when the signal arrived, kept the server running and
deaf to every further stop signal until something sent SIGKILL. Before 1.10.2, SIGTERM at least ended it.

* The logout now runs on a worker thread and gets 5 seconds. If it has not finished, the server writes one line
  to stderr without blocking (a full pipe cannot hold the exit) and exits with 128 + signal anyway; vCenter or
  ESXi ends that session when it idles out.
* New test: the real server with stdin held open, an `atexit` callback that blocks for ten minutes, then SIGINT
  and SIGTERM. The server must exit within 15 seconds and say it gave up on the logout. It failed on 1.10.2.
* Correction to the 1.10.2 notes: "conversations against the lab left no session behind" was not measured for
  this server. It is now, on this code: a conversation that called `check_vks_compatibility` and
  `list_namespaces` against vCenter 8.0.3 left no session behind.

## v1.10.2 — stopping the MCP server logs out its vCenter session

Measured in real Claude Code conversations against the lab vCenter 8.0.3 / ESXi 8.0.3 on 2026-09-15:
Claude Code stops a stdio MCP server with SIGINT and then SIGTERM about a millisecond later, with stdin still
open. Python's default SIGTERM ended the server before `atexit`, so the vSphere logout the connection layer
registers never ran and every conversation left its session open — 13 root sessions on one ESXi host and 11
Administrator sessions on vCenter in about eleven minutes.

**The server now logs out when it is stopped.** The first stop signal ignores the rest, runs the `atexit`
callbacks (the `Disconnect`), and exits with status 128 + signal. Raising `SystemExit` from the handler was tried
first and is not enough: the interpreter then waits on the thread reading stdin and hangs without logging out.
The new test starts the real server with stdin held open, completes the MCP handshake and sends the same two
signals; it failed on the `SystemExit` version. After the change, conversations against the lab left no session
behind.

## v1.10.1 — CLI reads are audited

No CLI read wrote `~/.vmware/audit.db` — only MCP calls and CLI writes (`@guarded`) did. A live
`vmware-aria resource list` left the audit row count unchanged while the same read over MCP added a row.

Every CLI command that reaches vCenter now passes the same `guard()` as its MCP twin and writes one
audit row under that tool's name (16 commands, `@audited`). Commands that reach nothing remote say so, with a reason (1, `@cli_local`).
A family gate now fails any CLI command that declares none of `@guarded` / `@audited` / `@cli_local`.

**Behaviour change:** a deny rule in `~/.vmware/rules.yaml` whose `operations` name a read tool now stops
that CLI command too, as it already stopped the MCP call.

Docs that said only MCP calls (or only CLI writes) reach `audit.db` are corrected.

Requires `vmware-policy>=1.15.0`.

## v1.10.0 — a kubeconfig is credential access, on every surface

`get_supervisor_kubeconfig` was published `readOnlyHint: true`, so MCP clients ran it without
asking — the higher-privileged of the two kubeconfig tools. Both are now `readOnlyHint: false`,
risk `medium`, and described as credential access: fetch only on an explicit request, write to a
file rather than into the conversation. **Behaviour change:** a deny rule with
`min_risk_level: medium` now also stops kubeconfig retrieval.

Exported kubeconfigs are written to a new owner-only temp file and moved into place, so a reader
already holding the old file never sees the token and a failed export leaves the old file intact.
`vmware-vks kubeconfig supervisor` gained `-o` and is guarded, and CLI output is byte-exact — Rich
used to wrap long lines at 80 columns when piped, corrupting the token.

**CLI writes are authorised and audited under their MCP tool names**, so one deny rule scopes
both surfaces; audit rows for these commands carry the new names from this release on:

| CLI command | was | now |
|---|---|---|
| `namespace create` | `namespace_create` | `create_namespace` |
| `namespace update` | `namespace_update` | `update_namespace` |
| `namespace delete` | `namespace_delete` | `delete_namespace` |
| `tkc create` | `tkc_create` | `create_tkc_cluster` |
| `tkc scale` | `tkc_scale` | `scale_tkc_cluster` |
| `tkc upgrade` | `tkc_upgrade` | `upgrade_tkc_cluster` |
| `tkc delete` | `tkc_delete` | `delete_tkc_cluster` |
| `kubeconfig get` | `kubeconfig_get` | `get_tkc_kubeconfig` |
| `kubeconfig supervisor` | (not audited) | `get_supervisor_kubeconfig` |

Rows written before this release keep the old names, so a query over `~/.vmware/audit.db` that
spans the upgrade needs both. **A deny rule written against an old CLI name no longer matches** —
rename it to the MCP tool name in the table, or the command it was meant to stop runs unchecked.

CLI writes also register the environment resolver, so environment-scoped rules apply to them.

**OpenClaw could not show this skill to the model.** `metadata.openclaw.requires` listed
config *file paths* under `requires.config`, which OpenClaw reads as `openclaw.json` keys that
must be truthy — so the skill was "needs setup / not visible to the model" whatever was on disk
(verified on OpenClaw 2026.6.35). `requires.env` named an optional override and `requires.bins`
demanded a CLI that a plugin install (uvx) never has. `requires` is now `anyBins: [<cli>, "uvx"]`;
the variables are still declared, under `optional.env`.

**Install commands in the skill pin this release.** ClawHub reviews SKILL.md and references/,
not the package they install, so an unpinned `uv tool install` vouched for code nobody reviewed.
Every install command for this package in the skill now names this version.

**A config path written as `~/…` now resolves.** Every MCP example config and setup-guide snippet
sets `VMWARE_VKS_CONFIG` to `~/.vmware-vks/config.yaml`, but MCP clients pass env values verbatim and the
path was used unexpanded, so copying the snippet gave "Config file not found" for a file that was
there. `~` is now expanded in the variable and in `--config`.

## v1.9.4 — a dropped connection no longer keeps itself alive

Every `connect()` registered an `atexit` cleanup that closes over the
ServiceInstance, and `atexit` held that closure — and so the SI, its stub and
its socket — until the process exited. Nothing ever unregistered it. A
long-running MCP server that reconnects after each session expiry therefore
pinned one dead connection per reconnect, and at exit would run a `Disconnect`
against every session it had ever opened.

Measured before the fix: 20 evict-and-reconnect cycles left all 20 evicted
ServiceInstance objects reachable. The `id(si)` side stores were correctly down
to one entry throughout — the side-store discipline was never the leak, the
registration was.

`_release_si()` now takes the handler back off at both points that drop a
connection: the eviction inside `connect()` and `disconnect()`. Five repos had
the identical shape, so `family_smoke` gained a gate for it (154 → 155).

Not `WeakKeyDictionary`, which looks like the obvious fix and is a regression:
pyVmomi's `ManagedObject.__eq__` compares moId, class and serverGuid, and every
ServiceInstance carries moId `'ServiceInstance'` with serverGuid `None`. Two
vCenters collapse into one entry — connecting to the second silently hands the
first one's `verify_ssl` to both. Keying by `id()` is right precisely because
it is identity.

## v1.9.3 — two documented flags that do not exist

`tkc delete` was documented with `[--force]`. The option is called
`--skip-workload-check` — following the documentation gets "No such option" on
the command that deletes a Kubernetes cluster.

`check` was documented with `--target`. It takes only `--config`; the doctor
checks every configured target and cannot be pointed at one.

Neither delete command mentioned that it asks you to type the resource name back
before proceeding, so a reader had no way to know the command would stop and
wait. The reference now says so, and that `--skip-workload-check` skips the
workload guard rather than the confirmation.

Documentation only; no behaviour changes.

## v1.9.2 — a kubeconfig fetch is not destructive, and never defaulted to ~/.kube/config

Two corrections to `get_tkc_kubeconfig`, neither of which changes behaviour.

`destructiveHint` is now False. It reads the managed cluster and destroys nothing
in it. It stays `[WRITE]` and `sensitive_result=True`, because with `output_path`
it truncates a file the caller named and the content is a live token.

The docstring claimed `output_path` defaults to `~/.kube/config`, "i.e. the
user's own kubeconfig". It never did — the tool parameter and the CLI's
`--output` both default to None, and with no path nothing is written and the
kubeconfig is returned inline. A docstring inventing a dangerous default is the
same defect class an external scan had just flagged elsewhere in this family:
documentation disagreeing with the code about a safety property.

## v1.9.1 — `doctor` as a name for the check that was already there

Every other skill in the family calls this `doctor`. The documentation,
troubleshooting steps and habit all say "run doctor"; someone following those
against VKS got "No such command" and no hint that the identical check was one
word away. Both names share the body, so they cannot drift into meaning different
things.

Also: `.env` permissions go through `vmware_policy.fsperms` instead of POSIX mode
bits.

## v1.9.0 — the diagnostic tool answered `compatible: true` throughout the outage it exists to diagnose


**`check_vks_compatibility` stopped reporting a failed query as zero clusters.**
It wrapped its REST call in `except Exception: clusters = []`, so a healthy
vCenter with no Supervisor and a vCenter whose REST session was completely broken
returned byte-for-byte identical payloads. This is the tool the rest of the skill
points people at -- `k8s_connection` says "Run check_vks_compatibility to confirm
this vCenter supports VKS" -- so for the whole of the previous round's
all-REST-401 outage, the designated diagnostic answered `compatible: true`.

The two questions are now separate: `version_compatible` (is the build new
enough) and `workload_management_enabled` (is there a Supervisor), the latter
`null` rather than `false` when the query failed, plus `wcp_query_failed` /
`wcp_query_error` and a hint that names the actual state.

**`list_namespaces` says which kind of empty it found.** The endpoint answers
`200 []` on a vCenter with no Workload Management exactly as it does on a healthy
Supervisor with no namespaces, so an agent read "no namespaces here" when the
true statement was "no Supervisor here". Its three sibling tools already raised a
teaching error for that state. An empty result now carries `empty_reason`.

**One pasted remediation line removed from sixteen handlers.** "Run 'vmware-vks
check' to verify connectivity." was attached to every tool's outer `except`, and
it is wrong more often than right -- on a vCenter without Workload Management
`get_supervisor_status` returns vCenter's own precise sentence and then told the
reader to check a connection that was fine. Worse, it displaced remedies this
skill had already written. Errors this skill authored now keep their own next
step; only unauthored ones get a generic one.

**`get_supervisor_kubeconfig` gained `output_path`.** Its sibling's docstring
tells callers to "always prefer output_path so the credential never enters agent
context", and the higher-privileged of the two kubeconfigs had no such parameter.

**The suite now runs on a cp936 machine.** Round 3 of the VCF 9 field testing ran
on Windows Server 2025 with locale cp936. Across the family four repos' suites --
1687 tests -- never executed at all, dying at collection reading our own UTF-8
sources, and 101 more failed the same way. Most of those were the tests that
verify the destructive-operation guardrails: the guardrails were fine, the tests
that check them could not open a file. On the UTF-8 CI every one of them was
green. A security test that cannot run is not a security test.

Every text read and write here names its encoding now, `tests/` included -- the
previous round fixed only the package, which is why this came back. A gate in
`family_smoke` scans both trees by AST, and the whole family's suites were re-run
under an ASCII locale to confirm: 15 of 15 green, from 1 of 15.

**`--help` no longer dies on a console that cannot encode it.** On any console
whose encoding cannot carry the characters in our own help text, `--help` exited
with a `UnicodeEncodeError` traceback -- unavailable exactly on the machines
where it is most needed. Four repos were affected; the handler is now relaxed in
all fifteen so a glyph degrades instead of killing the command.

**Its environment resolver no longer answers for other skills.**
`set_environment_resolver` wrote one process-global slot and twelve servers
registered into it at import time, so the last one won for all of them --
measured taking a `freeze-production-writes` rule from DENY to ALLOW on another
skill's production target. Registration is keyed by skill now (requires
vmware-policy 1.12.0).

**The `.env` permission check stopped being permanently red on Windows.** It was
POSIX-only, and `chmod 600` there exits 0 without changing any bits -- so
`doctor` printed a failure on every run with a remedy that could not clear it.
Three states now, via `vmware_policy.fsperms`: only a demonstrated exposure
fails, and "this platform cannot answer" says so and offers `icacls`.

**Unknown tool arguments are refused instead of dropped.** The schema declared
`additionalProperties: false` and the runtime accepted them anyway, so a filter
argument whose name a model guessed wrong returned the *unfiltered* result with
nothing to indicate anything had been discarded. Fixed in vmware-policy 1.12.0
and in force here.

Requires vmware-policy 1.12.0.

## v1.8.15 — a SOAP key used as a REST token, and a 401 blamed on the password

Every REST tool returned 401, and the error said "insufficient permission" — so
the user was sent to fix credentials that were correct. The code put a **SOAP**
session key in the `vmware-api-session-id` header for the vSphere **Automation**
API, which mints its own id at `POST /api/session` and rejects one it never
issued. The previous release's REST-auth fix was for a different layer entirely;
this half had never been done.

A 401 and a 403 no longer share a sentence: one has already survived a silent
re-login and names the session and any proxy stripping the header, the other
keeps the permissions message.

The suite also stopped writing to the operator's real audit database, where it
had left rows including `delete_tkc_cluster {"confirmed": true}` for a cluster
that never existed.

**The `vmware-policy` floor moves to >=1.11.0.** Policy 1.11.0 stops the engine
failing open: on a host whose locale is not UTF-8, reading `rules.yaml` raised a
decode error that was swallowed, and a `freeze-production-writes` rule came back
ALLOW. No new API is used here, so the floor could have stayed — it is raised
because leaving it low means a user resolving 1.10.0 keeps the permissive engine
and the fix never reaches them. One behaviour travels with it: on a host whose
rules file cannot be read, operations move from all-allowed to all-denied.
`VMWARE_POLICY_DISABLED=1` is checked above the rules, so the escape hatch does
not itself depend on them loading.

Also in this release: the suite no longer appends to the operator's real
`~/.vmware/audit.db`. It held over 30,000 rows dominated by tool names nobody
had invoked, including 1,400 entries for a destructive operation that never
happened — an audit trail carrying test fiction cannot answer the question it is
kept for.

## v1.8.14 — the schema an agent reads now carries the descriptions

Parameter descriptions reach the JSON schema for the first time. An MCP client
sees the schema, not the docstring, and this repo's coverage of `description`
and `additionalProperties` was 0% — while nearly every parameter was already
described in an `Args:` block no client ever receives.

Measured on a real VCF 9.1 estate, the gap produced a silent failure with no
error at any stage: a parameter name guessed wrong is discarded and the tool
returns the full unfiltered result; a value guessed wrong (`power_state=
"running"`) returns 0 rows where there were 11.

vmware-policy 1.10.0's `describe_tool_parameters` copies what is already
written, so the docstring is now load-bearing and the two cannot drift apart. It
removes the `Args:` block from the description once copied — both travel in
every `tools/list` response, so leaving it bills the same sentences twice
against the manifest's token budget. `additionalProperties` is closed: an open
schema is room for a model to invent arguments that are then silently
discarded, which is the other half of the same failure.

**The `vmware-policy` floor moves to >=1.10.0.** Older releases have no
`describe_tool_parameters`, and resolving one gives an ImportError at server
start rather than a missing feature.

Also in this release: `get_tkc_kubeconfig` returns a live session token, and the
audit database was storing tool return values verbatim — so the credential
landed in `~/.vmware/audit.db` in plaintext, written by the machinery that
exists to make operations accountable, and which is also the artefact most
likely to be copied off the machine or attached to a ticket. Both kubeconfig
tools now declare `sensitive_result`, and vmware-policy 1.10.0 redacts the value
while keeping who, when, with what arguments and whether it succeeded.

Its `readOnlyHint` was also wrong: `output_path` creates directories and
truncates a caller-chosen file — `~/.kube/config` by default, i.e. the user own
kubeconfig. Correcting it surfaced that `vmware-vks kubeconfig get` was not
`@guarded` either, bypassing policy and audit entirely. The `[READ]` marker went
with it, matching how vmware-aiops `vm_guest_download` was decided in the same
round.

The Chinese README also said 20 tools where there are 23.

## v1.8.13 — six copies of "which config file", down to one

Found against a real VCF 9.1 estate. `load_config()` never consulted
`VMWARE_VKS_CONFIG`, but the MCP server did — so the agent and the human opened
different files, and `doctor` reported on the human's.

This repo had the worst spread in the family: **six** places each deciding the
config path for themselves — `load_config`, `cli._get_si`,
`cli.cmd_preflight_auth`, `preflight_auth._connect_step`,
`server._get_conn_mgr`, and the doctor. Inside the CLI alone, `check` and
`preflight-auth` could validate different Supervisors in the same shell. The
doctor's copy was the worst of them: it resolved the default itself and then
passed that path *explicitly* down to `load_config`, suppressing the variable
there too — internally consistent about the wrong file, and reporting it green.

The precedence now lives in one `resolve_config_path`. A structural test asserts
no caller re-derives it, and asserts on `os.environ` rather than on the
variable's name, because three docstrings here mention that name and a grep
cannot tell a read from a mention.

**This changes CLI behaviour**: `vmware-vks` now honours `VMWARE_VKS_CONFIG`,
where it previously ignored it. The variable is this skill's advertised
`primaryEnv`, so ignoring it was the defect.

Also: `server.json` never started the MCP server — it carried only the package
identifier, so a registry client composed `uvx vmware-vks`, which runs the CLI
and exits. And the Dockerfile copied `pyproject.toml` without `README.md`, which
`readme =` declares, so `docker build` failed before it started.

## v1.8.12 — a Workload Management failure was reported as a connectivity failure

`vmware-vks check` against a real vCenter printed the same row twice: passing
with the vCenter version, then failing with a 401 from the namespace-management
endpoint. One `try` wrapped connect, version and the WCP query, and the single
`except` labelled every failure "vCenter reachable" — while the row above proved
vCenter was reachable. What failed was WCP.

A diagnostic that names the wrong layer sends the operator to check networking
and credentials that are already fine. Failures are now attributed to the stage
that raised them.

Found running against a live vCenter 8.0.3 with no Supervisor enabled.

## v1.8.11 — two wrong numbers: the server's own version, and the advertised tool count

Both defects were invisible to the test suites and both were user-facing.

- **The MCP server reported the SDK's version as its own.** `FastMCP` accepts no
  `version` argument and leaves the lowlevel server's at `None`; with it `None`
  the SDK answers `initialize` with its OWN version. Every skill in the family
  therefore told its client it was mcp 1.29.1 — a number that exists for no
  package here, and one that would change with an SDK bump and no code change of
  ours. Verified end to end rather than by reading: unset the field and a probe
  server reports the installed SDK's version; set it and it reports ours.

Also new: this repo is installable as a Claude Code plugin
(`/plugin install vmware-vks@vmware-skills`). The skill and its MCP server arrive in
one step; nothing is duplicated, the manifest points at the existing `skills/`
tree. family_smoke gained three gates — the server's reported version, the plugin
manifest's agreement with pyproject, and the advertised tool count against the
live registration.

## v1.8.10 — VM Service reads (VCF 9.1 vm-operator CRDs): snapshots, VM groups, multi-NIC readout

### Added: three read-only VM Service tools (20 → 23 MCP tools)

Supervisor **VM Service** objects are now readable through the same Layer-2 path
as the TKC tools — the Supervisor Kubernetes API via the kubernetes client
(`CustomObjectsApi`), reading `vmoperator.vmware.com` CRDs. **Not** vCenter REST,
**not** pyVmomi.

| tool | reads | envelope adds |
|---|---|---|
| `list_vm_snapshots` | `VirtualMachineSnapshot` in a Namespace | `served_version` |
| `list_vm_groups` | `VirtualMachineGroup` + `spec.bootOrder` | `served_version` |
| `list_vm_network_interfaces` | one VM's `spec.network.interfaces[]` (multi-NIC) | `vm_name`, `served_version` |

All three are `[READ]`, `risk_level="low"`, return the family list envelope, and
have matching CLI subcommands (`vmware-vks vm snapshots|groups|nics`). SKILL.md,
the tools table, and the header count are updated to **23 MCP tools (16 read, 7
write)** — verified against `mcp.list_tools()` (踩坑 #34: declared count must
equal the exposed count).

The served CRD version is **discovered at runtime** through the K8s discovery API
(`ApisApi.get_api_versions()`), newest served among v1alpha4/5/6 preferred —
never hardcoded. When a kind's CRD is not served (e.g. `VirtualMachineSnapshot`
needs vmoperator v1alpha5+, `VirtualMachineGroup` needs v1alpha4+), the tool
returns a teaching error that names the required version instead of a traceback.

### Fixed — Fable5-review hardening applied during this build

- **Anti-phantom-endpoint guard (踩坑 #36).** The group, plurals, kinds and
  minimum versions are pinned in `tests/eval/spec/vmservice_endpoints.py`; a
  regression test uses AST + literal scanning to assert the ops module can never
  reach a `group=`/`plural=` outside that pinned set — so the CRD surface cannot
  silently drift into an invented path (the failure mode a prior skill shipped,
  where half the hallucinated REST paths 404'd).
- **Empty is an explicit answer, not "no problem" (踩坑 形态 #1).** Every
  collection is walked to exhaustion via the `continue` token, so `total` is a
  real count and `truncated` is always `False` rather than inferred from a page.
  A missing field degrades to `""` / `None` / `[]` (never a crash), and a VM
  with no `spec.network` returns an empty NIC list instead of an error.
- **Non-dict members/stages/NICs are skipped** rather than trusted, and each
  `api_client` is closed in a `finally`.
- Removed a dead `import json` in `kubeconfig_get` left over from an earlier edit
  (surgical cleanup, no behavior change).

### Beta / real-hardware caveats (read before trusting field-level output)

This is a **beta** surface. The CRD **paths** — group `vmoperator.vmware.com`,
plurals `virtualmachines` / `virtualmachinesnapshots` / `virtualmachinegroups`,
and the per-kind minimum versions — are pinned to the **VCF 9.1 verified-endpoints
spec (section D)** and cross-checked by regression tests, but they have **not been
exercised against a live VCF 9.1 Supervisor**. Verification is at the CRD-surface
/ path level only.

- **Response FIELD names are not confirmed on a live 9.1 appliance.** The fields
  read — `spec.vmName`, `spec.network.interfaces[].network.{name,kind,apiVersion}`,
  `spec.bootOrder[].members[].{kind,name}` / `powerOnDelay`,
  `status.conditions[].Ready` — are how vm-operator has shaped these objects, read
  defensively so an unexpected/renamed field degrades to empty rather than
  crashing. Treat field-level output as provisional until real-hardware
  verification (same posture as the still-pending `/wcp/login` real-machine check).
- **INFERRED bits, called out explicitly:** the snapshot `vmName` vs
  `virtualMachineName` spelling is a guessed-either-way guard (vm-operator has
  used both across versions); the per-kind minimum-version gate (Snapshot
  v1alpha5+, Group v1alpha4+) is a **spec claim**, not a live check — the actual
  served version is runtime-discovered so the tool adapts, but the minimum gate
  itself is inferred from the spec.
- **No PromQL / PAIS / metrics-collector paths are involved here.** Those
  INFERRED / collector-pending surfaces live in other skills' specs; this change
  touches only the vmoperator CRD read path, and nothing in it is
  collector-pending.

No new dependencies; read-only, so no policy/audit posture change beyond the
existing `@vmware_tool` wrapping.

## v1.8.9 — moved to vmware-skills org + MCP Registry namespace io.github.vmware-skills/vmware-vks

Repo transferred from github.com/zw008 to github.com/vmware-skills (redirects preserve old links).
MCP Registry server renamed to `io.github.vmware-skills/*`; the old `io.github.zw008/*` entry is deprecated.
All in-repo links updated. No functional code change on this line beyond the org move.

## v1.8.8 — CLI writes now route through policy + audit, exactly like the MCP tools

Every state-changing CLI command is now wrapped by `@guarded`, the CLI counterpart
to the MCP `@vmware_tool` decorator: it runs the same vmware-policy `guard()`
authorization and writes the same `audit_call()` row to `~/.vmware/audit.db`. A
`delete`/`disable`/destructive command run through a shell is now authorized and
recorded exactly like the equivalent MCP tool — closing the gap where CLI writes
bypassed policy and landed only in the legacy per-skill log (HLD I-1/I-8).

- a policy `deny` rule now refuses the operation on the CLI with a teaching line
  naming the rule that fired, not a traceback
- the legacy per-skill audit log is still written this release (dual-write); it is
  removed at 2.0
- **requires vmware-policy >= 1.8.8** (the release that adds the shared `guarded` core)
- a regression test derives the write-command set from the MCP `[WRITE]` markers and
  asserts every one is `@guarded`, so a new write command cannot ship unguarded

Also carries the environment-field docstring correction (an optional label a `deny`
rule may scope to — there is no "warn now / refuse next major" gate).

## v1.8.7 (2026-07-21) — the skill-level read-only switch is removed; read/write authorization is the vCenter account's job (RBAC)

### Removed: `VMWARE_READ_ONLY` / `read_only:` — give the agent a read-only service account instead

The skill-level read-only switch is gone. It was enforced only on the MCP tool
registry, and any agent with a shell (every SKILL.md grants `allowed-tools: Bash`)
could reach the same change one CLI command away — so it withheld the *tool*, not
the *capability*. It was never a real boundary.

To run an agent read-only, give it a **read-only vCenter/NSX service account
(RBAC)**. Writes are then refused at the platform, un-bypassably, regardless of
surface or shell — the one place read/write control cannot be stepped around. A
config still carrying `read_only: true` is ignored, with a one-time warning that
names the replacement (no silent behavior change).

### Removed: approval tiers and the declared-environment gate (via vmware-policy)

The graduated-autonomy approval tiers (`confirm`/`dual`/`review`) and the "declare
an environment or be refused" baseline are removed — they only ever fired on the
rarest configuration while carrying the family's most complex machinery. Opt-in
`deny` rules and the maintenance window remain, and apply identically wherever a
tool runs.

### Added: offline / air-gapped install docs

The README now covers installing from source without editable mode (for older
`pip`) and building wheels to carry onto an air-gapped host — the modern PEP 517
layout has no `setup.py` by design, which is expected, not a missing file.

This release also carries the accumulated fixes staged since 1.8.5.

## v1.8.6 (unreleased) — `clusters`, `pvcs` and `pvc_count` come back as deprecated aliases

### Fixed — two v1.8.0 renames that broke callers without telling them

v1.8.0 said every `[READ]` list tool now returns the family envelope "instead of
a bare array". For two tools in this skill that was not true — both already
returned a keyed dict, so the conversion renamed a key:

| tool | v1.7.7 | v1.8.0 |
|---|---|---|
| `list_tkc_clusters` | `{total, clusters}` | `clusters` → `items` |
| `list_namespace_storage_usage` | `{namespace, pvc_count, pvcs}` | `pvcs` → `items`, `pvc_count` **deleted** |

The distinction matters because it decides whether you find out. Replacing a
bare array with a dict breaks loudly — `result[0]` raises. Renaming a key inside
a dict that was already there breaks quietly: `result.get("clusters", [])` kept
returning a value, just always `[]` — which reads as "this namespace has no
clusters", not as a failure.

The v1.8.0 notes made this worse rather than surfacing it. A reader who used
either tool, checked the sentence, saw that their payload was a keyed dict and
not a bare array, would correctly conclude the described change was not
theirs — and ship the bug. The v1.8.0 entry below now carries a correction
saying so explicitly.

Worth stating plainly: **this repo already knew.**
`tests/eval/regression/test_result_envelope.py` has recorded both old shapes in
its module docstring since 2026-07-20. The knowledge was in the test suite and
never reached the release notes.

**`clusters` and `pvcs` are restored as deprecated aliases**, pointing at the
*same list object* as `items` rather than copies, so they cannot drift.
**`pvc_count` is restored** as well — it was deleted outright rather than
renamed — and is derived from `returned`, so it cannot disagree with the list it
counts. `items` remains the primary key. **All three are removed in 2.0** —
migrate to `items` / `returned`.

Pinned by `tests/eval/regression/test_deprecated_key_aliases.py`, which asserts
a pre-v1.8.0 caller still sees its rows, that each alias is the same object
(verified by mutating one and reading the other), and that `pvc_count` always
equals `len(pvcs)`.

Two sibling skills shipped the same shape and are fixed in the same release:
`list_virtual_machines` in vmware-monitor and `list_vm_tags` in
vmware-nsx-security.

---

## v1.8.5 (2026-07-20) — the two fixes v1.8.4 announced now actually work

Four adversarial reviews of v1.8.4 found that both of its headline fixes were
incomplete in ways the release notes did not reflect. This release makes them
real. If you are on 1.8.4, this is the one to take.

### Fixed — a failure that was *returned* was still audited as a success

vmware-policy 1.8.4 added `report_tool_failure()` for tools that catch an
exception and return an error payload instead of raising. **No skill called it.**

Every string-returning tool therefore kept doing exactly what 1.8.4 said it had
stopped doing: writing `status=ok` to `~/.vmware/audit.db` for an operation that
failed, recording an undo token for a change that never happened, and telling the
circuit breaker the call succeeded so repeated failures never tripped it.

The surface this covered is not marginal:

| Skill | What was mis-audited |
|---|---|
| vmware-aiops | 25 of 49 tools, including **every undo-bearing write** — a failed `vm_power_on` left an undo token saying "power it back off" |
| vmware-avi | all 28 tools, including `vs_toggle` and `ako_restart` |
| vmware-storage | all 4 write tools |
| vmware-nsx | the 5 delete tools |

vmware-avi is worth calling out: before 1.8.4 its exceptions propagated and the
audit was correct. 1.8.4 caught them and returned a string, so **that release made
its audit trail worse than it had been.**

Skills whose tools already return dict payloads (vmware-monitor, vmware-vks,
vmware-aria, vmware-log-insight, vmware-harden, vmware-debug, vmware-pilot) were
already detected correctly. They gained a test proving it rather than a redundant
call.

### Fixed — narrowing `OSError` did not close the leak it was meant to close

1.8.4 narrowed the `_safe_error` passthrough because bare `OSError` let TLS and
DNS failures reach the agent with hostnames and certificate subjects in them.
That narrowing had no effect on the error it was written for:

```
ssl.SSLCertVerificationError → ssl.SSLError → OSError, ValueError
```

`ValueError` has been on every allowlist since long before 1.8.4, so a
certificate failure kept passing through — the commonest self-signed-certificate
failure in this family, carrying the hostname it was checked against. An
allowlist structurally cannot express "not this one".

Where `ssl.SSLError` can actually surface — the pyVmomi skills — it is now
reduced *ahead* of the allowlist. In the httpx skills TLS arrives wrapped as
`httpx.ConnectError`, and in vmware-avi as `requests.exceptions.SSLError`, so the
guard cannot fire there; in those skills the leak was the raw exception
interpolated into an already-allowlisted `*ApiError`, and that is now authored
text naming the config target and `verify_ssl` instead of the exception.

The missing-password error — this family's most common first-run failure, whose
entire remedy is the environment variable name it carries — keeps its message
through a narrow `ConfigError(OSError)` rather than the base class. Connection
failures are translated at the connection layer into an authored remedy that
names the target and the setting to change, with the raw detail left on
`__cause__` for the server log.

### Also fixed

- **vmware-vks**: the quickstart documented a password variable the code never
  reads — following `README.md` verbatim produced "Password not found". Five
  places, plus six references to a `doctor` command this CLI has never had, two
  descriptions promising fields the tools do not return, and eight teaching
  messages that `RuntimeError` was masking.
- **vmware-nsx**: an error cited `--route-advertisement`; the flag is `--advertise`.
- **vmware-pilot**: `get_workflow_status` told the model to call `approve` — a
  tool the read-only gate withholds — as the required next step; and a hint
  pointed at a filename that could never appear in that message.
- **vmware-aiops**: `vm_task_status` polling a *failed task* returned
  `{"state": "error", "error": ...}` from a successful read, which the new
  detection read as the call itself failing. The field is now `task_error`.
  **This is a breaking change for anything parsing that payload.**
- Several remedies that were still being cut by the 300-character cap the 1.8.4
  notes claimed to have addressed.

### Known and not fixed

`ConnectionError` remains one type from two sources in several skills — a
skill's own authored message and urllib3's `HTTPSConnectionPool(host=..., port=...)`
share it, and an allowlist cannot separate them. vmware-vks is converted; the
rest need their own domain type and are deferred rather than half-done.

## v1.8.4 (2026-07-20) — errors that teach, and tool descriptions a small model can route from

A capability eval was rolled out across the family and asked two open questions:
when a call fails, is the model told enough to fix it, and can it pick the right
tool from the description alone? Both answers were worse than anyone thought, and
in several places the reason was that the measurement was looking somewhere other
than where the model reads.

### Fixed — teaching messages were being discarded on the way to the agent

`_safe_error` reduces unrecognised exceptions to `"<Class>: operation failed."`
so raw API text, credentials in URLs and internal paths cannot reach an agent.
Its allowlist held only the builtin validation errors — so this skill's **own**
domain exceptions, the ones that exist precisely to carry a corrected next step,
had their messages replaced by their class names.

The effect was invisible from the CLI, which prints those messages in full.

The worst case was shared by nine skills: `config.py` raises exactly one
`OSError`, the missing-password error, whose entire remedy is the environment
variable name it names. An agent hitting an unconfigured target received
`OSError: operation failed.` and had nothing to act on. That is the family's most
common first-run failure, and it landed one release after the documented variable
names were corrected — so the message that would have unstuck the operator was
the one being thrown away.

The rule is now the property it always meant: **every exception this skill raises
on purpose passes through**, and only genuinely unplanned ones are reduced.
`RuntimeError` stays reduced — it is the generic catch-all and in several skills
carries raw upstream text.

### Fixed — error messages now carry the correction

Every message that reported a failure without saying how to recover was
rewritten: it names the offending value, gives an imperative remedy, and names
something concrete to act on — a tool that exists, a real CLI command, a config
file, an environment variable. Recovery becomes an instruction-following problem
rather than an inference one, which is what a weak model can still do.

Three classes of defect surfaced while doing it:

- **Remedies that were never delivered.** `_safe_error` truncates with no
  ellipsis, so a message longer than the cap loses its closing sentence
  silently. One message had been shipping at 396 characters against a 300-char
  cap — its remedy had never once reached an agent. Messages now lead with the
  remedy so a long interpolated value truncates the expendable detail instead.
- **Commands that do not exist.** One skill's error hints named a `doctor`
  subcommand it does not have.
- **Tools that do not exist.** A tool description pointed at two sibling-skill
  tools that had been renamed, and another named a tool that had moved to a
  different skill entirely.

### Improved — tool descriptions state when to use them and what to call next

The description is the API for a small model: an unstated routing rule is a
routing rule that does not exist, and a tool with no stated next hop is one the
model stops at. Descriptions now say when to prefer this tool over a sibling,
what shape comes back, the caveat that bites, and which tool to call after.

**Manifest size did not grow.** Descriptions load into every session, so the
routing clauses were paid for by cutting duplicated reference material —
repeated boilerplate, examples that restated the parameter list, and prose
copies of the pagination contract.

### Note

Every tool and CLI command named anywhere in this release was verified against
the live MCP registry and the live command tree, not against documentation.

## v1.8.3 (2026-07-20) — credentials resolve as a pair; documented env vars now exist

### Added — the per-target username can come from the environment

Adapted from [VMware-AIops#33](https://github.com/vmware-skills/VMware-AIops/pull/33) by
@wright-bench, with thanks. The password already resolved from an env var; the
username did not, so a deployment injecting credentials from a secret store
(systemd `EnvironmentFile`, container secrets, a vault sidecar) could externalise
only half of the pair — and a config-file username paired with an env password
from a different account logs in as nobody.

`<PASSWORD-KEY-PREFIX>_USERNAME` now overrides the `username:` in config.yaml,
using that skill's own password-key convention. Absent, config.yaml still wins;
nothing changes for anyone not setting it.

**Resolved on every access, like the password.** The contributed version read the
username once at load time while the password stayed a property, which
reintroduces exactly the split the override exists to prevent: a sidecar rotating
both halves mid-process moves the password and leaves the username behind. A test
pins that both halves resolve at the same moment.

### Fixed — documented credential variables that the code never read

Rolling the above across the family surfaced a separate defect: four skills
documented a password variable their own loader does not look up. An operator
following the documentation exactly — correct file, correct place, correct-looking
name — got "Password not found".

| Skill | Documented | Actually read |
|---|---|---|
| vmware-nsx | `VMWARE_NSX_<TARGET>_PASSWORD` for target `nsx-prod` → `VMWARE_NSX_PROD_PASSWORD` | `VMWARE_NSX_NSX_PROD_PASSWORD` |
| vmware-nsx-security | `VMWARE_<TARGET>_PASSWORD` | `VMWARE_NSX_SECURITY_<TARGET>_PASSWORD` |
| vmware-aria | `VMWARE_<TARGET>_PASSWORD` | `VMWARE_ARIA_<TARGET>_PASSWORD` |
| vmware-vks | `VMWARE_<TARGET>_PASSWORD` | `VMWARE_VKS_<TARGET>_PASSWORD` |
| vmware-avi | three different forms across three files | `<CONTROLLER>_PASSWORD` |

The prefixes genuinely differ per skill, so nothing could be fixed by
standardising a pattern — each repo's docs were corrected against its own code.
The code was left alone: changing a key would break every existing deployment.

`family_smoke.sh` now compares the credential variables named in each repo's docs
against the ones that repo's code builds, so the two cannot drift apart again.

## v1.8.2 (2026-07-20) — the MCP server moves into the package namespace

### Fixed — co-installing two skills broke all but the last one

Every skill shipped its MCP server as a **top-level `mcp_server` package**. Python
has one top-level namespace, so installing any two of them into one environment let
the second overwrite the first — silently, with no error and no warning.

    uv tool install vmware-aiops   ->  49 tools   (correct)
    uv pip  install vmware-aiops   ->  27 tools   (Monitor's read-only server)

vmware-aiops depends on vmware-monitor, so this was not an edge case: **every pip
install hit it**, and the operator got 27 read-only tools where 49 were expected,
with all 35 write tools missing. Docker images, shared MCP hosts and CI runners that
install more than one skill were affected the same way.

The server now lives at `vmware_<skill>/mcp_server/`, a name only this package can
claim. Introduced 2026-02-26; it survived 70 releases because every test ran against
a single package in its own repo, where the local directory shadows site-packages —
the conflict was invisible by construction.

**Migration.** Console scripts are unchanged: `vmware-<skill>` and
`vmware-<skill>-mcp` work exactly as before, as does `"command": "vmware-<skill>",
"args": ["mcp"]` in an MCP client config. Only a direct `python -m mcp_server`
breaks; use `python -m vmware_<skill>.mcp_server`.

### Added — `references/agent-guardrails.md` in every skill

The operating rules for local and small models (Llama 3.3 70B, Qwen, Mistral via
Goose / Ollama / OpenShift AI) existed in two skills. They now ship in all 13, each
with its own tool counts and failure modes, and are linked from every SKILL.md.

### Added — `doctor` checks `.env` permissions

Every other skill's doctor checked this; vmware-vks imported `ENV_FILE` and never
used it — the fingerprint of a check planned and dropped. The file holds per-target
passwords and CLAUDE.md requires it be `chmod 600`.

## v1.8.1 (2026-07-19) — read-only mode reaches the surfaces that teach it

v1.8.0 put read-only mode in the code and documented it in the README only.
Every other layer was empty, and each serves a different reader: SKILL.md is what
the agent loads, setup-guide is what an operator reads while configuring, `doctor`
is where they verify it took. The gap had two concrete costs.

An agent read SKILL.md, called a write tool the gate had withheld, and got nothing
back — with no way to learn that the absence was a deliberate lockdown rather than
a fault. It reads as a broken tool, so the model retries or hunts for a workaround.

An operator who set the switch had no way to confirm it. The only signal was a line
in the MCP server's start-up log.

### Added — the feature is now documented where each reader looks

- **SKILL.md** — a short section telling the agent that a missing write tool is a
  lockdown, not a fault: name the blocked operation, do not retry, do not route
  around it.
- **references/setup-guide.md** — the operator's view: how to enable it, the
  precedence chain, and how to verify.
- **references/capabilities.md** — which tools the gate withholds.

### Added — the doctor reports the read-only state

`vmware-vks check` (which runs the doctor) now shows whether read-only mode is on, **which** of the three
switches decided it, and the value as written. A typo'd value (`ture`) is called
out as a typo rather than reported as a confident ON — it resolves to on, which is
fail-closed but almost never what was meant.

The resolution runs through `vmware_policy.read_only_status()` rather than a local
copy of the precedence chain: a doctor that disagrees with the gate it reports on is
worse than no doctor. Requires `vmware-policy>=1.8.1`.

## v1.8.0 (2026-07-18) — read-only mode, working policy defaults, declared environments

Family release driven by [VMware-AIops#31](https://github.com/vmware-skills/VMware-AIops/issues/31),
where an operator running Llama 3.3 70B (Goose / OpenShift AI, on-prem H100) had to
hand-write 17 prompt guardrails to make tool calling reliable. A prompt is advisory — a
model can ignore it. Every guardrail that could move into the harness has.

### Added
- **Read-only mode.** Set `VMWARE_READ_ONLY=true` (or `VMWARE_<SKILL>_READ_ONLY`, or
  `read_only: true` in config.yaml) and every write tool is removed from the MCP registry
  at start-up. `list_tools()` never offers them, so the model cannot call what it cannot
  see. **Off by default** — nothing changes unless you turn it on. Fail-closed: if the
  mode is requested but cannot be guaranteed, the server refuses to start rather than
  running open.
- **`environment:` on each config target**, declaring which environment it is
  (production / staging / lab). Policy rules scope by this value.

### Added — list results now state whether they are complete

Every `[READ]` list tool returns the family envelope instead of a bare array:

    {"items": [...], "returned": 50, "limit": 50, "total": 213,
     "truncated": true, "hint": "Showing 50 of 213. Raise limit or narrow the query..."}

This closes the reported failure where long responses were summarised as "no data
returned": a bare list gives a model no way to tell a complete answer from page one, so
it guessed. `truncated: false` now positively states completeness — including when
`items` is empty, which means "checked, found none", not "the call failed".

> **Correction (v1.8.6).** The sentence "instead of a bare array" above is true
> of 51 of the 55 tools converted family-wide. It is false of four, and **two of
> them are in this repo**.
>
> Neither was a bare array before v1.8.0. Both returned a keyed dict, so the
> conversion renamed a key rather than changing the payload type:
>
> | tool | v1.7.7 | v1.8.0 |
> |---|---|---|
> | `list_tkc_clusters` | `{total, clusters}` | `clusters` → `items` |
> | `list_namespace_storage_usage` | `{namespace, pvc_count, pvcs}` | `pvcs` → `items`, `pvc_count` **deleted** |
>
> That is a different kind of break from the other 51. A bare-array caller doing
> `result[0]` gets an immediate `KeyError` on a dict and finds out at once; a
> caller doing `result.get("clusters", [])` kept running and silently saw zero
> clusters, which reads as "this namespace is empty" rather than as a failure.
>
> If you read this section when v1.8.0 shipped, checked either tool, saw a keyed
> dict and concluded the change did not apply to you: it did. The count in the
> bullet below is the tell — three tools are listed as converted, but five ops
> functions return the envelope. The two missing from the count are exactly the
> two above, and they were left out of the prose for the same reason.
>
> **v1.8.6 restores `clusters` and `pvcs`** as deprecated aliases pointing at the
> *same list object* as `items` (not copies — copies drift), and restores
> `pvc_count`, derived from `returned` so it cannot disagree with the list it
> counts. All three are removed in 2.0. Migrate to `items` / `returned`.
>
> The other two, for anyone running more of the family: `list_virtual_machines`
> (`vms` → `items`) in vmware-monitor, and `list_vm_tags` (`tags` → `items`) in
> vmware-nsx-security.

- **3 tool(s) converted** across ops, MCP and CLI. All three report a real `total` and `truncated: false` — the REST call is a single
  un-paged GET, so "this is complete" is stated rather than left to inference.

### Changed — migration, read this
- **Approval tiers now actually run.** They shipped in v1.6.0 but the engine only ever
  read `~/.vmware/rules.yaml`, and a fresh install has no such file — so every deny rule,
  maintenance window and approval tier had been inert on every install that never
  hand-authored one. A packaged baseline now loads when you have written no rules of your
  own. Writes at medium risk and above are stamped with their tier in the audit log;
  irreversible work and guest execution against a target declared `production` require a
  named approver via `VMWARE_AUDIT_APPROVED_BY`.
- **`environment:` will become required for writes.** Today a state-changing operation
  against a target that declares none still runs and logs a warning. **The next major
  release refuses it.** Declare it now and that upgrade is a no-op:

      targets:
        prod-vc01:
          host: vc01.corp.local
          environment: production

  Read-only operations are never affected, in this release or the next. Check what applies
  to your targets before upgrading: `vmware-audit policy --operation vm_delete --env <env>`.

### Fixed
- **Policy glob patterns with a leading wildcard silently matched nothing.** A rule written
  `operations: ["*_delete"]` parsed fine, read correctly, and never fired — only a trailing
  `*` was honoured. Now full glob matching, for operations and environments alike.
- Config-path overrides (`VMWARE_<SKILL>_CONFIG`) are honoured when reading `read_only`
  and `environment`, so a setting in a custom config file is no longer silently ignored.

### Notes
- Requires `vmware-policy>=1.8.0`; publish that package first.
- `vmware-audit policy` reports which rules are in force and where they came from —
  including the case where your rules file exists but failed to parse, which previously
  looked identical to "policy is working".

## v1.7.7 (2026-07-17) — session-probe None-shape fix + mcp 1.28.1

Family fix pack — no new tools, no schema changes.

### Fixed
- **A dead cached session could be returned as live** (family fix, external
  fork report VMware-AIops PR #32). An expired token can make
  `sessionManager.currentSession` return `None` without raising, and the
  raise-only liveness probe treated that dead session as alive. The probe now
  checks `currentSession is not None`; the exception path (already correct
  here) is unified on the family-standard bare `except Exception`. Three
  regression tests pin the probe shapes (raise → evict + reconnect, None →
  evict + reconnect, live → cache reuse).

### Security
- Lockfile bumps `mcp` to **1.28.1**, clearing three GHSA HIGH advisories
  against the MCP Python SDK (WebSocket Host/Origin validation, HTTP
  transport principal verification, experimental task-handler cross-client
  access). stdio-only servers are not directly exposed, and installs resolve
  `mcp` fresh from PyPI — this mainly matters for from-source checkouts.

## v1.7.5 (2026-07-13) — family version alignment (no code change)

Version-alignment release only; no functional change since v1.7.4.

## v1.7.4 (2026-07-13) — family version alignment

## v1.7.3 (2026-07-03) — family version alignment

## v1.7.2 (2026-07-02) — list hardening

### Fixed
- **Graceful listing at scale.** Harbor registry info now degrades gracefully
  (a warning, not an aborted listing) if a per-registry detail call fails, and
  TKC cluster / workload listings page via `limit` + continuation tokens so very
  large fleets don't land in one response. Output shape unchanged.

## v1.7.1 (2026-07-02) — family version alignment

No code changes. Version bump to stay aligned with the v1.7.1 family release
(VMware-AIops + VMware-Monitor large-inventory scale fix — PropertyCollector
batching to stop per-object lazy SOAP round-trips, GitHub issue #31).

## v1.7.0 (2026-06-27) — guided onboarding + teaching auth errors

### Added
- **`vmware-vks init` — interactive first-run setup wizard.** Prompts for host /
  username / password and writes `config.yaml` + `.env` for you. The password is
  stored grep-safe (`b64:`, never plaintext on disk) and `.env` is locked to
  0600, then the connection is verified. Replaces the manual "mkdir + cp
  config.example.yaml + edit YAML + chmod 600" dance.

### Changed
- `doctor` now points to `vmware-vks init` when config/credentials are missing
  (previously suggested a command that did not exist), keeping the manual steps
  as a fallback.
- Authentication and TLS failures now print a teaching message naming the exact
  file and env var to fix (`~/.vmware-vks/.env` password var, `config.yaml`
  username) plus a `verify_ssl: false` hint for self-signed labs.
- Teaching now covers all three auth paths: vCenter login (pyVmomi
  `InvalidLogin`), Supervisor `/wcp/login` (HTTP 401/403), and TLS.

## v1.6.1 (2026-06-24)

### Added
- **`.env` passwords are auto-obfuscated to a grep-safe `b64:` form** on first
  load and decoded transparently at runtime — plaintext no longer sits in
  `~/.<skill>/.env` for a casual `grep` to find. Values are read/written through
  python-dotenv's own parser, so the stored secret never drifts from the
  configured one (handles quotes, inline comments, trailing whitespace, and a
  password that literally starts with `b64:`). **Obfuscation, not encryption** —
  for real at-rest secrecy, inject the password from a secret manager instead of
  storing `.env`. New regression suite (10 cases) covers dotenv parity, the
  `b64:`-prefixed edge case, idempotency, and 0600 preservation.

## v1.6.0 (2026-06-22) — trust architecture: undo tokens

### Added
- **Undo-token recording** (vmware-policy 1.6.0): `create_namespace`→`delete_namespace`,
  `create_tkc_cluster`→`delete_tkc_cluster`.
- Inherits harness budget guard, audit accountability fields, and graduated risk tiers.

### Changed
- Requires **vmware-policy >= 1.6.0**.

## v1.5.39 (2026-06-22) — family version alignment

No code changes. Version bump to stay aligned with the v1.5.39 family release
(AIops snapshot-delete async + honest-timeout token-burn fix; Storage datastore-browse timeout fix).

## v1.5.38 (2026-06-12) — backlog finish: one-command Supervisor auth preflight

### Added
- **`vmware-vks preflight-auth [--target <name>]`** — runs the real `POST /wcp/login` flow against the
  configured Supervisor and reports, per target: vCenter reachable → `/wcp/login` HTTP status →
  parseable `session_id` → does the JWT authenticate a trivial Supervisor K8s API call. Makes the
  v1.5.36 auth rewrite validatable in one command (it never tracebacks; failures are teaching status). (#13)
- Tightened wcp_login unit tests (exact endpoint/field/verify_ssl pins) so future Supervisor-version
  drift is caught.

## v1.5.37 (2026-06-12) — backlog: fewer Supervisor round-trips

### Fixed
- TKC operations resolve the Supervisor endpoint once (cached per host) instead of re-running two vCenter
  REST calls per Kubernetes-client build. (#12)

## v1.5.36 (2026-06-12) — correct Supervisor authentication + safety fixes

### Fixed
- **Supervisor/TKC authentication rewritten** — the Kubernetes bearer token was the pyVmomi SOAP
  session key, which a real Supervisor rejects; it now comes from `POST /wcp/login` (the JWT that
  `kubectl vsphere login` uses), cached per host/user with TTL + 401 invalidation.
  *(This auth path should be smoke-tested against a live Supervisor before relying on it.)*
- **`scale_tkc_cluster` no longer wipes the worker pool spec** — the merge-patch replaced the whole
  machineDeployments list (dropping `class: node-pool`); it now reads, edits the matched pool, and
  patches the full preserved list.
- **Namespace-delete TKC guard fails closed** — it previously deleted a namespace with clusters
  inside if the Kubernetes API was unreachable.
- **Stale session metadata is evicted immediately** (fixing an `id(si)`-reuse hazard) and a latent
  `vmodl.fault.NotAuthenticated` AttributeError on eviction was corrected.
- `dry_run` previews no longer require `confirmed=True`; topology access is null-guarded; CLI writes
  are audited; `tkc delete --force` renamed to `--skip-workload-check` so `--force` means one thing.

### Added
- Centralized `VksApiError` translation across the REST and Kubernetes paths (teaching hints,
  GET-only transient retry).

## v1.5.35 (2026-06-10) — security fix: kubeconfig TLS bypass + token-file hardening

### Fixed
- **Generated kubeconfigs now honour `verify_ssl`** instead of hardcoding
  `insecure-skip-tls-verify: true`. Previously the kubernetes client never validated the
  Supervisor/TKC API certificate — even in production. It now validates against the system
  CA bundle unless `verify_ssl: false` is explicitly set for a lab.
- **Kubeconfig file writes** (which carry a live session token) refuse to follow a symlink
  and are created with `O_NOFOLLOW` + mode 0600.
- **MCP tools route errors through `_safe_error()`**; audit dir 0700 / log 0600.
- **Docs corrected** to reflect that auditing writes both `~/.vmware/audit.db` (SQLite, via
  vmware-policy) and a local JSON-Lines mirror at `~/.vmware-vks/audit.log`.

This release aligns the whole family back to a single version (1.5.35); vmware-policy and vmware-pilot return to the shared number after sitting at 1.5.22.

## v1.5.32 (2026-06-08) — Invented Supervisor REST endpoint + wire-field fixes

### Fixed
- `list_supervisor_storage_policies`: calls the real
  `GET /api/vcenter/storage/policies` (the previously used
  `namespace-management/storage/storage-policies` path never existed — 404 on
  every call). Returns policy ID, name, description.
- VM classes: memory from the `memory_MB` wire field; `gpu_count` derived from
  `devices` (vGPU + dynamic DirectPath I/O) — the old flat fields don't exist.
- Harbor: Summary fields parsed correctly (`registry`/`ui_access_url`/
  `cluster`/`version`) + per-registry enrichment for storage/health.
- Supervisor status: Kubernetes version from
  `GET /namespace-management/software/clusters/{cluster}` → `current_version`
  (not a Clusters.Info field), with graceful degradation.

### Tests & docs
- +9 shape regression tests; vim-attribute conformance regression added;
  safety test asserts CLI confirm guards; docs synced (including removal of a
  false "admin credentials" claim from the Harbor tool description).

## v1.5.30 (2026-06-07) — Tool description quality (Glama TDQS)

### Improved
- Rewrote MCP tool descriptions flagged by Glama's Tool Description Quality Score review:
  per-parameter semantics (format, defaults, valid values), return-field documentation,
  sibling-tool routing guidance, and behavioral transparency (side effects, audit logging,
  async semantics). Corrected descriptions that overstated or misstated actual behavior.
- No functional changes; descriptions only.

## v1.5.29 (2026-05-29) — VCF 9 Verification Status + TKC API Auto-Detect Docs

### Documentation
- README.md / README-CN.md: VCF 9.0/9.1 row in Version Compatibility table strengthened with v1.5.23 RELEASE_NOTES exact framing ("Workload Management API surface not yet verified by maintainers"). Architecture diagram updated to show API auto-detection + in-memory kubeconfig.
- SKILL.md: TKC API version auto-detection note in "Deploy a New TKC Cluster" pre-flight section (preference order: `cluster.x-k8s.io/v1` → `v1beta1` with optional override); in-memory kubeconfig paragraph in Audit & Safety.
- capabilities.md: new "TKC API Version Auto-Detection (v1.5.18+)" subsection explaining `_resolve_tkc_version()`, per-host caching, fallback behavior; "In-Memory Kubeconfig" row in Safety Features table.
- setup-guide.md: VCF 9 verification caveat; in-memory kubeconfig in Security elements.
- README files: Python 3.10+ prerequisite (v1.5.27).

### No code changes
Documentation-only release. No version bump for the underlying TKC auto-detect or kubeconfig features (those shipped in v1.5.18).

## v1.5.28 (2026-05-20)

**Fix `subclass() arg 1 must be a class` in goose/old mcp environments** —
v1.5.25–1.5.27 replaced `X | None` with `Optional[X]` but kept
`from __future__ import annotations` at the top of `mcp_server/server.py`.
Under mcp 1.10–1.13 (which Goose and some sandboxes pin), `Tool.from_function`
calls `issubclass(param.annotation, Context)` without resolving forward refs,
so string annotations crash the entire server load. Removed
`from __future__ import annotations` from `mcp_server/server.py` so annotations
are real classes; verified all tools load under mcp 1.10 and 1.14.

Traceback location: `mcp/server/fastmcp/tools/base.py:67`. CLAUDE.md 踩坑 #33
updated. family_smoke.sh Check 4b now installs `mcp==1.10.0` to catch this
regression class.

## v1.5.27 (2026-05-20)

**Loosen Python requirement: now supports Python >= 3.10** — v1.5.25/26 fixed
the PEP 604 root cause in MCP tool signatures (Optional[X] instead of X | None),
but kept `requires-python = ">=3.11"` and a 3.11 hard guard in `mcp_cmd`. Both
relaxed to 3.10 so users on Python 3.10 (e.g. Goose default sandbox, Ubuntu
22.04 system python) can install and run directly without a Python upgrade.

- `pyproject.toml`: `requires-python = ">=3.10"` (was `>=3.11`; VMware-VKS
  was `>=3.12`, now also `>=3.10` for family alignment).
- `<pkg>/cli.py` `mcp_cmd()`: version guard now triggers on `< (3, 10)`.
- Behavior on Python 3.10 matches 3.11/3.12 — the Optional[X] fix from v1.5.25
  is what actually enables this; this release just stops blocking installs.

---

## v1.5.26

**Family-wide MCP server fix — Python 3.10 compatibility (踩坑 #33)** — `vmware-vks mcp`
crashed at decorator time on Python 3.10 with `subclass() arg 1 must be a class`.
Root cause: `mcp_server/server.py` used PEP 604 `X | None` in tool signatures
plus `from __future__ import annotations`; on Python 3.10 + older mcp/pydantic
combos, `typing.get_type_hints()` evaluates `"str | None"` to a
`types.UnionType` instance, which FastMCP/Pydantic then feeds to `issubclass()`.
Reported by a goose user (qwen3.6:27, Python 3.10).

- `mcp_server/server.py`: all `X | None` → `Optional[X]`; ops layer untouched.
- `<pkg>/cli.py` `mcp_cmd()`: hard guard — exits with installation fix command
  if Python < 3.11 (defense in depth, our actual lower bound).
- `pyproject.toml`: `mcp[cli]>=1.10,<2.0` (was `>=1.0`) so uv doesn't pick
  an ancient version that has the same issubclass bug.

**Tooling — family smoke gains MCP schema-build check** — `scripts/family_smoke.sh`
new Check 4b runs `asyncio.run(mcp.list_tools())` per skill, forcing FastMCP to
build Pydantic models for every declared tool. Supports both module-level `mcp`
and `build_server()` factory patterns.

**Docs — CLAUDE.md gains 踩坑 #33 (PEP 604 / Python 3.10) and #34 (CLI/MCP exposure parity).**

---

## v1.5.24 (2026-05-19)

**Fix — pyVmomi 8.x compatibility (踩坑 #32)** — `connection.py` previously set
`si._vmware_<skill>_verify_ssl = ...` on the pyVmomi `ServiceInstance`. pyVmomi 8.x
rejects attribute writes on `ManagedObject` with `Managed object attributes are
read-only`, which surfaced as `vmware-<skill> doctor` → `vSphere authentication: Auth
failed: Managed object attributes are read-only` on vCenter 8.0U3 even though raw
`SmartConnect()` worked fine.

- `connection.py`: introduce module-level `_SI_VERIFY_SSL: dict[int, bool]` keyed by
  `id(si)` plus `get_verify_ssl(si)` helper. Cleanup is wired into the same `atexit`
  hook that runs `Disconnect`.
- Downstream consumers (`ops/guest_ops.py`, `ops/vm_deploy.py`, `ops/supervisor.py`)
  switched from `getattr(si, "_vmware_*_verify_ssl", True)` to `get_verify_ssl(si)`.
- `scripts/family_smoke.sh`: new cross-skill check forbids `setattr` on pyVmomi
  ManagedObjects across the entire family (catches the same regression in future).

## v1.5.23 (2026-05-19)

**VCF 9.0 / 9.1 — partial / unverified compatibility note.**

- **docs:** README Version Compatibility table now explicitly lists vSphere 9.0 / 9.1 as ⚠ Not yet verified — Workload Management (Supervisor / WCP) API surface in vSphere 9 has not been tested by maintainers. Existing vSphere 8.x code paths should work but no guarantees until a lab run is completed. Users on vSphere 9 are encouraged to file issues with `check_vks_compatibility` output.
- **docs:** Added pointer to [VCF Python SDK](https://developer.broadcom.com/sdks) (the unified SDK in VCF 9+).
- **align:** Family v1.5.23 — all 9 skills tracking VCF 9.0 / 9.1 compatibility declaration.

## v1.5.22 (2026-05-08)

**Family alignment** — no source changes in this skill.

- **align:** Tracks v1.5.22 family bump driven by Smithery onboarding for vmware-avi / vmware-harden / vmware-pilot.

## v1.5.21 (2026-05-08)

**Family alignment** — no source changes in this skill.

- **deps:** Bumped `python-multipart` 0.0.26 → 0.0.27 (transitive, fixes GHSA HIGH DoS via unbounded multipart headers).
- **align:** Tracks v1.5.21 family bump driven by vmware-monitor folder_path feature (community PR #11).

## v1.5.20 (2026-05-08)

**Family alignment** — no source changes in this skill.

- **align:** Tracks v1.5.20 family bump driven by vmware-nsx-security and vmware-aria PyPI README `mcp-name:` ownership marker fix required by MCP Registry validation. Other 7 skills already had the marker; this release re-publishes them to keep the family version aligned per CLAUDE.md policy.
- **registry:** All 9 skills now registered on registry.modelcontextprotocol.io as `isLatest=true`.

## v1.5.19 (2026-05-06)

**Critical fix** — `delete_tkc_cluster` no longer leaks the Kubernetes ApiClient connection.

- **fix(ops):** `vmware_vks/ops/tkc.py:delete_tkc_cluster` now wraps `api.delete_namespaced_custom_object(...)` in `try/finally: api.api_client.close()`. Sibling functions (list/get/scale/upgrade/create) were already correct — only the delete path was missing the cleanup. Repeated deletes previously could exhaust the ApiClient connection pool (yjs review 2026-05-06).
- **smoke:** Family `scripts/family_smoke.sh` now recursively walks every Typer subcommand to trigger lazy imports.
- **align:** Family version bump to v1.5.19.

## v1.5.18 (2026-05-02)

**Security + compatibility fixes from external code review (2026-05-02 by Hermes Agent / MiniMax-M2.7)**

- **security:** `k8s_connection.py` and `ops/tkc.py::_check_running_workloads` — kubeconfig (with vCenter session bearer token) is no longer written to a temp file. New `_build_supervisor_kubeconfig()` and `ops/kubeconfig.py::build_tkc_kubeconfig()` return dicts; the kubernetes client loads them via `load_kube_config_from_dict()`. Eliminates the TOCTOU window where a credential file existed on disk between create and unlink.
- **compat:** `ops/tkc.py` — TKC API version is now resolved at runtime via the K8s discovery API. `_resolve_tkc_version()` prefers `cluster.x-k8s.io/v1` when the Supervisor serves it, falls back to `v1beta1` (vSphere 8.0). Result is cached per vCenter host. `generate_tkc_yaml()` accepts an optional `api_version` parameter (defaults to `v1beta1` for backwards compatibility). vSphere 8.0 environments are unaffected; later releases auto-upgrade with no code change.
- **dev:** `[dependency-groups]` block aligned to the canonical family set (`pytest>=8.0,<10.0`, `pytest-cov`, `ruff`).
- **test:** new `tests/eval/regression/test_release_blockers.py` enforces that the wheel ships `mcp_server`, every module imports cleanly, the Typer app loads, and runtime names like `re.match()` always have a matching `import re`.
- **align:** Family version bump to v1.5.18.

Tests: 5/5 release-blocker evals + 3/3 kubeconfig + 2/2 connection pass; pre-existing `test_no_destructive_ops` failure on `delete_namespace` unchanged from v1.5.17.

## v1.5.17 (2026-05-01)

**Family alignment** — no source changes in this skill.

This release tracks vmware-pilot v1.5.17 (new `investigate_alert` template + `review_workflow` MCP tool + `parallel_group` step type) and vmware-policy v1.5.17 (L5 pattern matcher integrated into `@vmware_tool`). Both work with the existing skill MCP surface unchanged.

- **align:** Family version bump to v1.5.17.

## v1.5.16 (2026-04-30)

**Enterprise Harness Engineering alignment** — adapted from the Linkloud × addxai framework articles ([part 1](https://mp.weixin.qq.com/s/hz4W7ILHJ1yz_pG0Z1xP-A), [part 2](https://mp.weixin.qq.com/s/F3qYbyB3S8oIqx-Y4BrWNQ)).

- **docs:** "Automation Level Reference" section in `references/capabilities.md` — every tool tagged L1-L5 per the EHE framework.
- **docs:** Common Workflows in `SKILL.md` rewritten with pre-flight judgment for TKC deploy (storage policy + VM class + quota), worker scaling (drain before scale-down), and namespace quota changes.
- **align:** Family version bump to v1.5.16.

## v1.5.15 (2026-04-29)

**UX improvements from real user feedback**

- **feat:** New top-level CLI subcommand `vmware-vks mcp` starts the MCP server. Single command, single binary on PATH after `uv tool install vmware-vks` — no more `uvx --from`, no PyPI re-resolve, no TLS-proxy issues.
- **feat:** Default `verify_ssl: true` on new targets (was `false`). Self-signed cert environments must now opt in explicitly with `verify_ssl: false` in `config.yaml`. Strengthens default security posture.
- **docs:** README, SKILL.md, setup-guide.md, and `examples/mcp-configs/*.json` switched to `command: "vmware-vks"`, `args: ["mcp"]`. uvx form moved to fallback with TLS-proxy troubleshooting note.
- **compat:** Legacy `vmware-vks-mcp` console script kept — existing user configs continue to work.

## v1.5.14 (2026-04-21)

**Bug fixes from code review by @yjs-2026 (follow-up)**

- **fix:** `tkc.py` — all 8 functions using K8s ApiClient now close it via try/finally, preventing urllib3 connection pool leaks in long-lived MCP servers
- **fix:** `storage.py` — same ApiClient leak fix for `list_namespace_storage_usage`
- **fix:** `kubeconfig.py` — same ApiClient leak fix for `get_tkc_kubeconfig_str`

## v1.5.13 (2026-04-21)

- Align with VMware skill family v1.5.13 (code review bug fixes)

## v1.5.12 (2026-04-17)

- Align with VMware skill family v1.5.12 (security & bug fixes from code review by @yjs-2026)

## v1.5.11 (2026-04-17)

- Align with VMware skill family v1.5.11 (AVI 22.x fixes from @timwangbc)

## v1.5.10 (2026-04-16)

- Security: bump python-multipart 0.0.22→0.0.26 (DoS via large multipart preamble/epilogue)
- Align with VMware skill family v1.5.10

## v1.5.9 (2026-04-15)

- Docs: corrected vSphere version requirement in SKILL.md routing table from "vSphere 7.x+" to "vSphere 8.x+" (matches the `_MIN_VERSION = (8, 0, 0)` enforced in `vmware_vks/ops/supervisor.py`). The earlier TKGS / vSphere with Tanzu product worked on 7.x; the "VKS" rebrand applies to the vSphere 8.x+ Workload Management API surface this skill targets.
- Docs: branding cleanup from external contributor — TKGS → VKS, NSX-T → NSX, HAProxy → Avi Networks (#6, credit @ryanconley1).

## v1.5.8 (2026-04-15)

- Align with VMware skill family v1.5.8 (NSX/AVI/Aria/AIops bug fixes)

## v1.5.7 (2026-04-15)

- Fix: VKS REST calls hardcoded `ssl.CERT_NONE` regardless of `target.verify_ssl` config, silently ignoring users who opted in to certificate verification. Added `_build_ssl_context(si)` that honours the trust preference recorded on the ServiceInstance by the connection manager.
- Fix: VKS REST calls had no timeout — default global socket timeout could hang the session on unreachable endpoints. Added `timeout=30` seconds on all REST requests (override via `VMWARE_VKS_REST_TIMEOUT`).
- Refactor: de-duplicated `_rest_post/_rest_patch/_rest_delete` helpers into a single `_rest_request(method, path, body)` in supervisor.py; namespace.py now imports from supervisor.
- Align with VMware skill family v1.5.7

## v1.5.6 (2026-04-15)

- Align with VMware skill family v1.5.6 (AVI bugfixes + packaging hotfix)

## v1.5.5 (2026-04-15)

- Align with VMware skill family v1.5.5

## v1.5.4 (2026-04-14)

- Security: bump pytest 9.0.2→9.0.3 (CVE-2025-71176, insecure tmpdir handling)

## v1.5.0 (2026-04-12)

### Anthropic Best Practices Integration

- **[READ]/[WRITE] tool prefixes**: All MCP tool descriptions now start with [READ] or [WRITE] to clearly indicate operation type
- **Read/write split counts**: SKILL.md MCP Tools section header shows exact read vs write tool counts
- **Negative routing**: Description frontmatter includes "Do NOT use when..." clause to prevent misrouting
- **Broadcom author attestation**: README.md, README-CN.md, and pyproject.toml include VMware by Broadcom author identity (zhouwei008@gmail.com) to resolve Snyk E005 brand warnings

### VKS-specific

- **Kubeconfig security notes**: get_supervisor_kubeconfig and get_tkc_kubeconfig docstrings include credential handling warnings (Snyk W007)

## v1.4.9 (2026-04-11)

- Fix: require explicit VMware/vSphere context in skill routing triggers (prevent false triggers on generic "clone", "deploy", "alarms" etc.)
- Fix: clarify vmware-policy compatibility field (Python transitive dep, not a required standalone binary)

## v1.4.8 (2026-04-09)

- Security: bump cryptography 46.0.6→46.0.7 (CVE-2026-39892, buffer overflow)
- Security: bump urllib3 2.3.0→2.6.3 (multiple CVEs) [VMware-VKS]
- Security: bump requests 2.32.5→2.33.0 (medium CVE) [VMware-VKS]

## v1.4.7 (2026-04-08)

- Fix: align openclaw metadata with actual runtime requirements
- Fix: standardize audit log path to ~/.vmware/audit.db across all docs
- Fix: update credential env var docs to correct VMWARE_<TARGET>_PASSWORD convention
- Fix: declare .env config and vmware-policy optional dependency in metadata

# Release Notes

<!-- weekly-highlights:2026-12-07:start -->
## This week — 7–13 December 2026

Based on main and published releases at the time of this update.

- Released 3.8.0: removed namespace delete --force as a confirmation bypass; destructive CLI execution requires an interactive terminal and a typed resource name.
- Workload-check bypass and human confirmation are distinct: --skip-workload-check still cannot skip the confirmation.
- Local regression and package checks passed. No new live Supervisor/TKC deletion was performed.

### 中文

- 发布 3.8.0：移除 namespace delete --force 确认旁路；破坏性 CLI 操作必须在交互终端中回输资源名称。
- 工作负载检查与人工确认分开：--skip-workload-check 仍不能跳过确认。
- 本地回归与安装包检查通过，未新增真实 Supervisor/TKC 删除操作。
<!-- weekly-highlights:2026-12-07:end -->

## v1.4.5 — 2026-04-03

- **Security**: bump pygments 2.19.2 → 2.20.0 (fix ReDoS CVE in GUID matching regex)
- **Infrastructure**: add uv.lock for reproducible builds and Dependabot security tracking


## v1.4.6 — 2026-04-06

- fix: remove suspicious content from SKILL.md for ClawHub clean scan

---

## v1.4.0 — 2026-03-29

### Architecture: Unified Audit & Policy

- **vmware-policy integration**: All MCP tools now wrapped with `@vmware_tool` decorator
- **Unified audit logging**: Operations logged to `~/.vmware/audit.db` (SQLite WAL), replacing per-skill JSON Lines logs
- **Policy enforcement**: `check_allowed()` with rules.yaml, maintenance windows, risk-level gating
- **Sanitize consolidation**: Replaced local `_sanitize()` with shared `vmware_policy.sanitize()`
- **Risk classification**: Each tool tagged with risk_level (low/medium/high) for confirmation gating
- **Agent detection**: Audit logs identify calling agent (Claude/Codex/local)
- **New family members**: vmware-policy (audit/policy infrastructure) + vmware-pilot (workflow orchestration)


## v1.4.6 — 2026-04-06

- fix: remove suspicious content from SKILL.md for ClawHub clean scan

---

## v1.3.1 — 2026-03-27

### Family expansion: NSX, NSX-Security, Aria

- Added vmware-nsx, vmware-nsx-security, vmware-aria to companion skills routing table
- README updated with complete 7-skill family table
- vmware-aiops is now the family entry point (`vmware-aiops hub status`)


## v1.4.6 — 2026-04-06

- fix: remove suspicious content from SKILL.md for ClawHub clean scan

---

## v1.3.0 — 2026-03-26

### Docs / Skill optimization

- SKILL.md restructured with progressive disclosure (3-level loading)
- Created `references/` directory: cli-reference.md, capabilities.md, setup-guide.md
- Added trigger phrases to YAML description for better skill auto-loading
- Added Common Workflows section (Deploy TKC, Scale workers, Namespace management)
- Added Troubleshooting section (6 common issues)
- README.md and README-CN.md updated with Companion Skills, Workflows, Troubleshooting


## v1.4.6 — 2026-04-06

- fix: remove suspicious content from SKILL.md for ClawHub clean scan

---

## v0.1.0 (2026-03-25)

### New Features

**Phase 1 — Supervisor + Namespace (9 tools)**
- `check_vks_compatibility` — vCenter version check + WCP status
- `get_supervisor_status` — Supervisor cluster status and K8s API endpoint
- `list_supervisor_storage_policies` — Available storage policies
- `list_namespaces` — All vSphere Namespaces with status
- `get_namespace` — Namespace detail (quotas, storage, roles)
- `create_namespace` — Create Namespace with dry-run preview
- `update_namespace` — Modify quotas and storage policy
- `delete_namespace` — Delete with TKC guard (rejects if clusters exist)
- `list_vm_classes` — Available VM classes for TKC sizing

**Phase 2 — TKC + Access (11 tools)**
- `list_tkc_clusters` — TanzuKubernetesCluster list with status
- `get_tkc_cluster` — Cluster detail (nodes, health, conditions)
- `get_tkc_available_versions` — Supported K8s versions on Supervisor
- `create_tkc_cluster` — Create TKC with YAML plan + dry-run default
- `scale_tkc_cluster` — Scale worker node count
- `upgrade_tkc_cluster` — Upgrade K8s version
- `delete_tkc_cluster` — Delete with workload guard
- `get_supervisor_kubeconfig` — Supervisor kubeconfig YAML
- `get_tkc_kubeconfig` — TKC kubeconfig (stdout or file)
- `get_harbor_info` — Embedded Harbor registry info
- `list_namespace_storage_usage` — PVC list and capacity stats

**CLI**
- `vmware-vks check` — Pre-flight diagnostics
- `vmware-vks supervisor status|storage-policies`
- `vmware-vks namespace list|get|create|update|delete|vm-classes`
- `vmware-vks tkc list|get|versions|create|scale|upgrade|delete`
- `vmware-vks kubeconfig supervisor|get`
- `vmware-vks harbor`
- `vmware-vks storage`

### Requirements
- vSphere 8.0+ with Workload Management (Supervisor) enabled
- vSphere with Tanzu license (Enterprise Plus or VCF)
