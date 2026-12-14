# README editorial guide

## Start with the reader's goal

Use one H1 for the project or service, a bold one-line purpose, a compact row of linked badges and a short navigable index. Explain the intended audience, the problem solved and the first observable result. Use H2 for major topics and H3 for their steps. Regenerate the index after translating or removing sections.

Make setup and a concrete example easy to find before architectural details. Use tables for responsibilities, features, permissions and configuration when they improve comparison. Use callouts sparingly for material prerequisites or risks. Keep only applicable sections and respect established ordering.

## Anchor instructions in the project

- Derive technologies, versions, package manager, working directory and commands from maintained files. Separate installation, configuration, execution and readiness checks. Use safe sample values and state the expected outcome. Never include credentials.
- Ground examples in real interfaces. Include a minimal successful interaction and a useful failure case where relevant. For libraries show a call, for a CLI show a command, and for a service show a request or message. Identify illustrative output and avoid claims of execution without evidence.
- Show a concise tree of actual paths. For a monorepo, link from the root overview to each service README. Keep local setup, ownership, contracts and test instructions specific to each service.
- Document applicable APIs, events and schemas, authentication, error behavior and compatibility. Link canonical contracts. For services, embed the architecture view and include or link the proposed cloud view using the [diagram guide](mermaid.md). Link relevant ADRs.
- Explain test prerequisites, commands, coverage scope and report locations. Link actual CI/CD workflows and describe triggers, checks, deployment targets, approvals and operator responsibilities. Distinguish configured workflows from observed runs.

## Verify indicators

For services, check the actual implementation language, dynamic workflow status and dynamic service coverage. Link the language badge to a relevant source, the status badge to the workflow and coverage to the report. Derive GitHub Actions status from the actual owner, repository, workflow filename and branch. For other providers use their verified equivalents.

Verify the coverage endpoint, metric, service, revision, branch, run and audience access. Never hardcode percentages, passing states or speculative integrations. If publication or access is pending, omit the misleading badge and report the missing integration as open. For projects without applicable pipelines, use only factual identifiers. Include license information only from the target project's own verified license.
