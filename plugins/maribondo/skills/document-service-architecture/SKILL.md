---
name: document-service-architecture
description: Create or update project and service documentation, including READMEs, ADRs, Mermaid diagrams, contracts, setup guides and verified badges. Use for documentation requests, new services, significant decisions and changes affecting existing docs.
---

Before acting, read [Maribondo](../maribondo/SKILL.md) unless already loaded for this request. Follow its scope, explicit approval, backlog and permission rules even when invoked directly.

# Document projects and services

## Establish context

Read the target repository's instructions, nearby documentation, source, manifests and workflows. Use its documentation language, terminology, identity, conventions and paths. If unspecified, follow the nearest maintained documentation, then the user's language. Localize headings, prose, examples, diagram labels and alt text while preserving literal commands, identifiers and product names.

Preserve unrelated content. Treat templates as defaults for gaps. Never transfer branding, mascots, attribution, social profiles, license terms or project facts from another repository. Keep updates proportional to the requested change.

## Select resources

Resolve these links from this file. Load only the relevant resources, including during updates.

- For a project README or a README.md at each new service root, apply the [README guide](references/readme.md) and adapt the [README template](assets/templates/readme.md).
- For architecture, business flows, sequences, deployment or integration, use the [Mermaid guide](references/mermaid.md) to select and adapt a native diagram.
- For decisions with significant impact on contracts, data, reliability, cost, security or future change, adapt the [ADR template](assets/templates/adr.md). Use existing numbering or numbered Markdown files under docs/adr. Preserve decision history and link superseding records in both directions. Distinguish proposals from accepted decisions.

## Verify before delivery

Replace template fields, remove unused sections and check claims against the target revision. Resolve links from each generated file, including localized anchors. Embed diagrams and link project-owned artifacts so the output remains usable without this skill. Render diagrams when possible, check safe commands in an isolated environment and report any unverified instructions, links, badges or diagrams.
