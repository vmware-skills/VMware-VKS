# CLI Reference

Full command reference for `vmware-vks` CLI.

All commands accept an optional `--target <name>` parameter to specify a named vCenter from your config.

## Pre-flight Check

```bash
vmware-vks check   # or: vmware-vks doctor — same checks, both names
```

Verifies connectivity, credentials, and WCP status for all configured vCenters (or a specific target).

```bash
# Which account is in use, and does it hold each tool's vSphere privileges (root folder)?
vmware-vks access-info [--tool create_namespace] [-t <target>]
```

`not_granted_at_root` may still be granted on a specific cluster. TKC, VM Service and kubeconfig calls are authorized by the namespace's own view/edit/owner permission, which this does not check.

## Supervisor

```bash
# Get Supervisor cluster status (ID, API endpoint, K8s version, state)
vmware-vks supervisor status <cluster-id> [--target <name>]

# Check whether the Broadcom 9.1.0/9.1.1 Supervisor upgrade advisory applies.
# The database schema is unmeasured; only the official checker or VDT can verify it.
vmware-vks supervisor upgrade-risk --to 9.1.1 [--target <name>]

# List vCenter storage policies (Policy ID / Name / Description).
# Pass the Policy ID — not the display name — when creating a Namespace or TKC.
vmware-vks supervisor storage-policies [--target <name>]
```

## Namespace

```bash
# List all vSphere Namespaces
vmware-vks namespace list [--target <name>]

# Get Namespace detail (quotas, storage bindings, role bindings)
vmware-vks namespace get <name> [--target <name>]

# Create Namespace with resource quotas and storage policy
# Defaults to dry-run (shows plan). Pass --apply to execute.
vmware-vks namespace create <name> --cluster <id> \
  [--cpu <mhz>] [--memory <mb>] \
  [--storage-policy <name>] [--apply]

# Update Namespace CPU/memory quotas
vmware-vks namespace update <name> \
  [--cpu <mhz>] [--memory <mb>] [--target <name>]

# Delete Namespace (rejects if TKC clusters exist inside)
vmware-vks namespace delete <name> [--target <name>]
# Shows a dry-run preview, then asks you to type the namespace name back.
# There is no flag to skip the confirmation, and a non-interactive stdin
# (no TTY) aborts without deleting anything.

# List available VM classes for TKC nodes (ID / CPU / Memory (MB) / GPU)
vmware-vks namespace vm-classes [--target <name>]
```

## TKC (TanzuKubernetesCluster)

```bash
# List TKC clusters (all namespaces or specific)
vmware-vks tkc list [-n <namespace>] [--target <name>]

# Get TKC cluster detail (nodes, versions, health conditions)
vmware-vks tkc get <cluster-name> -n <namespace> [--target <name>]

# List available K8s versions for a namespace
vmware-vks tkc versions -n <namespace> [--target <name>]

# Create TKC cluster (defaults to dry-run, pass --apply to execute)
vmware-vks tkc create <cluster-name> -n <namespace> \
  [--version <k8s-ver>] \
  [--control-plane <n>] [--workers <n>] \
  [--vm-class <name>] [--storage-policy <name>] \
  [--apply]

# Scale worker node count
vmware-vks tkc scale <cluster-name> -n <namespace> \
  --workers <n> [--target <name>]

# Upgrade TKC cluster to a newer K8s version
vmware-vks tkc upgrade <cluster-name> -n <namespace> \
  --version <k8s-ver> [--target <name>]

# Delete TKC cluster (rejects if workloads running; --skip-workload-check overrides that guard)
vmware-vks tkc delete <cluster-name> -n <namespace> \
  [--skip-workload-check] [--target <name>]
# Asks you to type the cluster name back before it deletes. No bypass flag;
# --skip-workload-check only skips the running-workload guard.
```

## Kubeconfig

```bash
# Get Supervisor-level kubeconfig (stdout, or -o to write a file)
vmware-vks kubeconfig supervisor -n <namespace> [-o <output-path>] [--target <name>]

# Get TKC cluster kubeconfig (stdout, or -o to write a file)
vmware-vks kubeconfig get <cluster-name> -n <namespace> \
  [-o <output-path>] [--target <name>]
```

Both commands are **credential access**: the kubeconfig embeds a Supervisor
bearer token (JWT from `/wcp/login`) that acts as your vCenter account until it
expires (typically hours). Run them only when the user asked for a kubeconfig,
and pass `-o`: the file is created owner-only (0600), also when it replaces an
existing file, and a symlink target is refused. Both are `@guarded`, so the
retrieval is recorded in `~/.vmware/audit.db` (the token is not). Delete the
file when you no longer need it.

## Harbor & Storage

```bash
# Get Harbor registry info (ID, cluster, version, UI URL, health status,
# storage used in MB; status/storage are null if the detail call fails)
vmware-vks harbor [--target <name>]

# List PVC usage statistics per Namespace
vmware-vks storage -n <namespace> [--target <name>]
```

Harbor prints the existing JSON and exits 1 when it contains an `error`; a successful registry list, including an empty list, exits 0. On the removed embedded-registry API, follow the returned Supervisor Services guidance.

`doctor` checks VKS readiness of every configured target. A target with no running Supervisor fails its WCP readiness check, even when vCenter connectivity succeeds. This does not establish a vCenter connectivity failure; configure targets intended for VKS and enable Workload Management where required.

## Interactive TKC Creation

When parameters are missing, the CLI guides interactively:

```
$ vmware-vks tkc create my-cluster -n dev
? K8s version (v1.27 / v1.28 / v1.29): v1.28
? VM class (best-effort-small / best-effort-large / guaranteed-large): best-effort-large
? Control plane nodes (1 / 3): 1
? Worker nodes [3]: 3
? Storage policy (vsphere-storage / vsphere-gold): vsphere-storage

Plan:
  Cluster   : my-cluster
  Namespace : dev
  K8s       : v1.28.4+vmware.1
  Control   : 1x best-effort-large
  Workers   : 3x best-effort-large
  Storage   : vsphere-storage

Apply? [y/N]: y
```

The same guided flow applies in MCP: the AI model collects missing params through follow-up questions before generating the YAML and applying.

### ClusterClass and offline schema selection

Available from skill 3.7.0; these options are not in the earlier 3.6.1 package.

```bash
# Offline template only: choose an installed class and verify its compatibility.
vmware-vks tkc create app -n dev --version '<installed-VKr-version>' \
  --vm-class best-effort-large --cluster-class '<installed-ClusterClass>' \
  --cluster-class-namespace vmware-system-vks-public --api-version v1beta2
# Add --apply only after review. Live API version is discovered, not forced by --api-version.
```

MCP `create_tkc_cluster` accepts the same class name/namespace. Its default call
previews with live admission validation; `confirm=True` applies only after the
existing confirmation and Policy checks. See capabilities for class limitations.
