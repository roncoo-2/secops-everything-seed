# Gap analysis — roqy-audit vs canonical frameworks

Date: 2026-11-10. Source frameworks: CIS Benchmarks (Linux, Docker, Kubernetes), AWS Startup Security Baseline (Prescriptive Guidance), AWS Well-Architected Security Pillar, Cloudflare security-audit-skill methodology.

Current coverage: VPS 23, AWS 57, GCP 14 (parked), K8S 18, IAC 6, CLIENT 9 = **127 checks**.

## Added in this pass (validated format, not yet run on a live host)

VPS L17-L23: sysctl/kernel hardening, UID-0 and empty passwords, sudoers breadth, secrets on disk, cron persistence, audit logging, container capabilities. These close the CIS Linux/Docker subset that every startup VPS audit needs.

## Remaining gaps, by priority

### PARKED — GCP (14 checks, dropped from scope 2026-11-10 by owner decision; file kept)
- Primitive role grants on service accounts (owner/editor) — the GCP equivalent of W3/W24 on AWS.
- Org policy: public access prevention on storage buckets at org/project level.
- Service account key age and unused-key detection.
- Cloud Audit Logs: data-access logs enabled and retention > 30 days.
- KMS key rotation period.
- VPC Flow Logs enabled on production subnets.
- GKE: public control plane, network policy enforcement, workload identity vs node SA keys.

### P1 — Kubernetes (18 checks)
- PodSecurity admission (restricted/baseline) enforced per namespace.
- Secrets encryption at rest (EncryptionConfiguration on the API server).
- API server audit logging policy and retention.
- etcd TLS peer/client certs.
- Image references pinned by digest; imagePullPolicy Always on mutable tags.
- ResourceQuota / LimitRange per namespace (no unbounded namespaces).
- Ingress TLS termination review (cert source, redirect).

### P2 — IAC (6 checks)
- Terraform state backend encryption and access control.
- Provider version pinning.
- Secrets in variables/state (grep plan output for key material).
- Drift detection cadence (plan in CI on schedule).
- Module source pinning (git ref, not branch).

### DONE — AWS Startup Security Baseline (W46-W57 added)
All 32 controls of the AWS Startup Security Baseline (ACCT.01-17, WKLD.01-15) now map to a check. Remaining AWS depth items: RDS PITR window, VPC Flow Logs, KMS key rotation, CIS AWS Foundations cross-check.

## Method notes

- Every new check must carry a runnable command, an explicit "finding if" condition, and read-only semantics.
- Validate on the roqy VPS first (the repo's standing rule: every check was run on a live environment before it landed).
- Verdicts stay the closed set: confirmed / needs_validation / rejected.
