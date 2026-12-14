---
name: configure-github-actions
description: Create, update, or troubleshoot GitHub Actions CI/CD workflows for .NET repositories. Use for automated builds, test gates, coverage reports, dynamic coverage badges, artifact publishing, and deployment configuration. Pipeline configuration alone does not authorize a release or deployment.
---

Before acting, read [Maribondo](../maribondo/SKILL.md) unless already loaded for this request. Follow its scope, explicit approval, backlog and permission rules even when invoked directly.

# Configure GitHub Actions for .NET

## Inspect the delivery path

Read existing workflows, build scripts, SDK and package settings, test dependencies, branch conventions, and deployment requirements. Identify the deployable project and target environment. If the destination is unknown, complete independent CI work and ask for the missing delivery details. Avoid inventing cloud resources or secret values.

## Build and verify

- Place workflow YAML under .github/workflows. Reuse repository commands and choose triggers that cover the intended pull requests and trusted branches. Check that filters will not leave required checks pending.
- Select a compatible runner and SDK. Restore dependencies, build, and run relevant tests with consistent paths and configuration. Reuse build outputs only when they match the test targets. Ensure failures block delivery.
- Publish the intended application from the tested revision. Identify artifacts by commit and run, and promote the same trusted artifact across environments. Keep secrets out of caches, logs, and artifacts.

## Publish test evidence and coverage

For service delivery, use the commands and report paths from $maribondo:test-dotnet-solution. Collect unit and integration results, generate a readable coverage report, and upload machine-readable results and rendered reports as workflow artifacts identified by service, commit and run. Summarize results with links. Preserve diagnostics on failures without masking failed tests. Fail required coverage checks on missing, invalid or incomplete input.

Use an approved coverage integration or generate a badge from the validated service report at a stable, access-controlled location suitable for repository readers. Publish only from trusted successful runs on the intended branch. Prevent older runs from overwriting newer data. Associate the badge with its source revision, metric and report. Never relabel old data as current. Keep unavailable results explicit and report missing publication permissions. Provide the workflow, branch, report and badge URLs to the documentation step.

## Protect delivery

- Give each job only required token permissions. Pin external actions to verified full commit SHAs. Keep untrusted contributions separate from privileged jobs and never interpolate untrusted event values directly into shell scripts.
- Restrict delivery to trusted events and refs after successful checks. Use environment protections and concurrency controls appropriate to the target. Prefer short-lived OIDC credentials when supported. Limit identity permissions to jobs that need them.
- Describe the health check, failure handling, and rollback to a known good artifact. Call out database compatibility where relevant. Review automatic triggers before publishing workflow changes.

## Validate without deploying

Lint with actionlint when available. Check triggers, job dependencies, conditions, permissions, artifact paths, and failure propagation. Run applicable local build and test commands where feasible. Distinguish local validation from a verified GitHub run.

Report required repository settings, environment approvals, and variable or secret names. Do not dispatch workflows, publish packages, modify remote settings, or deploy unless the user authorizes those actions.
