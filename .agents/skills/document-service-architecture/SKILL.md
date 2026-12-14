---
name: document-service-architecture
description: Document significant architecture decisions in ADRs, draw Mermaid service and cloud deployment diagrams, and create or maintain service READMEs with verified CI and coverage badges. Use for new services and changes affecting their documentation.
---

# Document service architecture and operation

## Capture decisions

Follow repository conventions or use numbered Markdown ADRs under docs/adr. Record decisions with meaningful consequences for contracts, data, reliability, cost, security, or future change. Include status, date, context, constraints, alternatives considered, decision, rationale, consequences, risks and mitigations. Consider the simplest viable alternative. Distinguish proposals from accepted decisions. Preserve historical records and link superseding ADRs.

## Explain the architecture

Use fenced Mermaid diagrams in Markdown. Show the service boundary, callers, dependencies, data stores and labeled flows. Provide a second, explicitly proposed, vendor-neutral cloud deployment view showing how the service could run. Use generic capabilities and show relevant network boundaries, compute, storage, and operational dependencies. Share a deployment view across services when appropriate.

Explain which requirement justifies each component and what would be lost by removing it. Omit speculative infrastructure. Clearly separate deployed facts from proposed topology.

## Maintain a README for every service

Use README.md at the service root. Keep service-specific details in each README even when linking to shared documentation. Include:

- Purpose, responsibilities, technologies and relevant versions.
- Local prerequisites, setup, startup commands, and how to verify readiness.
- Configuration and environment variables with purpose, required status, safe defaults, and secret handling. Never include real credentials.
- APIs and contracts, including authentication, request and response behavior, errors, events or schemas as applicable.
- An embedded Mermaid architecture diagram, the cloud deployment view or its link, and links to relevant ADRs.
- Test prerequisites, commands, coverage instructions, and report locations.
- CI/CD workflow links, triggers, checks, delivery targets and approval requirements.
- A language badge matching the actual source, a dynamic GitHub Actions status badge, and a dynamic service coverage badge.

## Verify the documentation

Derive the workflow badge from the actual repository, workflow filename and intended branch. Link it to the workflow. Use the pipeline's verified coverage badge endpoint and link the underlying report. Check that metric, service, branch and source run match. Never hardcode percentages or success states. If publication or access is pending, identify the missing integration and keep the badge requirement open.

Check relative paths from each README, render Mermaid where possible, verify documented commands in a safe environment, and check badge visibility for intended readers. Report any unverified instructions, diagrams or links.
