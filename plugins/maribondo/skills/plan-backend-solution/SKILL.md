---
name: plan-backend-solution
description: Plan a .NET backend solution before coding. Use when the user requests a solution plan, requirements analysis, an architecture proposal, or an implementation roadmap for a backend feature or change. Skip routine implementation, debugging, and review unless planning is requested.
---

Before acting, read [Maribondo](../maribondo/SKILL.md) unless already loaded for this request. Follow its scope, explicit approval, backlog and permission rules even when invoked directly.

# Plan a backend solution

Present the plan and wait for explicit user approval before creating the backlog or implementing anything, even when the initial request includes implementation. Keep planning read-only except for requested planning documents. A revised plan requires approval of the changed scope.

## Understand the problem

- Identify who needs the change, what happens today, the desired outcome, and the scope boundary. Inspect relevant contracts, code, tests, and deployment configuration when available. For a new system, distinguish proposed components from existing ones.
- Derive functional requirements from the main flow, business rules, and meaningful failure cases. Express success as observable acceptance criteria.
- Separate non-functional requirements from feature behavior. Capture relevant constraints such as latency, throughput, availability, privacy, cost, and compatibility. Use supplied targets or measured baselines. Label estimates and leave unknown targets open.
- Resolve questions from available evidence first. Ask focused questions when the answers change scope, public contracts, data integrity, or design. Explain what each answer affects. Continue with explicit, reversible assumptions where safe and mark dependent decisions as provisional.

## Choose the simplest viable architecture

Trace one representative request or event through the proposed change. Identify responsibilities, data ownership, and existing components to reuse. For each significant decision, connect the choice to a requirement and explain its main trade-off. Compare alternatives only when they could change the recommendation.

Use these prompts selectively. Omit irrelevant topics from the response.

- **APIs** — Identify consumers, contract changes, validation, error responses, and compatibility.
- **Database** — Identify durable state, access patterns, consistency boundaries, concurrent writes, and migration needs.
- **Cache** — Require a credible bottleneck and acceptable staleness. If justified, explain invalidation and fallback behavior.
- **Security** — Trace trust boundaries, authentication, resource authorization, and sensitive data exposure.
- **Scalability** — Connect expected load to the first likely bottleneck. State what evidence would justify scaling.
- **Fault tolerance** — Describe what users observe during dependency failures and how recovery avoids lost or duplicate work.
- **Infrastructure** — Reuse the current hosting and deployment model where possible. Justify new operational dependencies, costs, monitoring, and rollback measures.

For example, a new optional filter on an existing ASP.NET Core endpoint may need only query validation, an EF Core predicate, and tests for filtered and unchanged results. Check query performance before proposing an index or cache.

## Deliver an actionable plan

Lead with the recommended approach and why it fits. Make requirements, assumptions, and unresolved questions easy to distinguish. Order implementation steps by dependency. Give each outcome a stable reference, measurable acceptance criteria, verification methods and proposed Definition of Done. Identify decisions requiring ADRs, service documentation, CI evidence and access prerequisites. Keep these proposals in the plan until approval. Include rollout and recovery details when the change puts existing data or consumers at risk.

For a small change, combine these points into a few bullets. Expand only where complexity or risk warrants it. Avoid empty sections and speculative infrastructure.
