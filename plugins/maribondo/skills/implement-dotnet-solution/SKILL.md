---
name: implement-dotnet-solution
description: Implement features, bug fixes, integrations, and refactorings in C# and .NET backends. Use for requested code changes to APIs, services, workers, or persistence. Skip planning-only and review-only requests.
---

Before acting, read [Maribondo](../maribondo/SKILL.md) unless already loaded for this request. Follow its scope, explicit approval, backlog and permission rules even when invoked directly.

# Implement a .NET solution

## Establish the change

- For project delivery, start from the approved plan and the selected GitHub Task. If either is missing, return to the corresponding delivery phase before coding. Use the task criteria and DoD to bound the change. Trace the affected path from the entry point to its observable result. Identify the contract and behavior that must remain stable.
- Inspect the solution, target frameworks, SDK pin, shared build settings, dependency versions, and nearby tests. Follow the repository's architecture and conventions.
- For a defect, capture the failing behavior before changing production code when practical. For a refactor, protect existing behavior with characterization tests where coverage is missing.

## Make the smallest coherent change

- Keep transport concerns at the boundary and business rules close to the state they govern. Reuse existing components. Introduce a layer, package, or service only when a concrete requirement justifies the maintenance cost.
- Respect nullable annotations, dependency lifetimes, and resource ownership. Propagate cancellation through asynchronous I/O. Avoid blocking calls and sharing a DbContext across concurrent operations.
- For ASP.NET Core, validate inputs, enforce resource authorization, and preserve status codes and error formats. Keep sensitive data out of responses and telemetry.
- For persistence, inspect query shape, round trips, tracking, and result size. Define transaction and concurrency behavior. Explain compatibility, migration order, and recovery before changes that affect existing data.
- For workers and external calls, define timeouts, cancellation, and partial failure behavior. Retry only transient failures when repetition is safe. Account for duplicate delivery and graceful shutdown.

## Verify behavior

Build the affected targets and use $maribondo:test-dotnet-solution for changed behavior. Inspect the final diff for unrelated changes and accidental contract breaks. Report the outcome, validation evidence, and any deployment or migration considerations. Do not apply migrations to shared environments as part of local verification.
