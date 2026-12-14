---
name: test-dotnet-solution
description: Design, write, run, and diagnose automated .NET tests for expected behavior, boundaries, regressions, failure scenarios, and code coverage. Use for test requests and to verify backend changes. Respect requests limited to running existing tests or proposing a test strategy.
---

Before acting, read [Maribondo](../maribondo/SKILL.md) unless already loaded for this request. Follow its scope, explicit approval, backlog and permission rules even when invoked directly.

# Test a .NET solution

## Select meaningful cases

- Read the contract, affected code, test projects, fixtures, and repository test commands. Follow the current framework and runner. For a run-only request, leave tracked files unchanged.
- Map each relevant case to an observable result. Cover success, meaningful boundaries, and failures. For a regression, demonstrate that the test fails for the intended reason before the fix when practical.
- Choose failures that matter to the contract, such as invalid input, missing resources, denied access, duplicate messages, concurrency conflicts, cancellation, timeouts, or unavailable dependencies.
- Assert the error and the resulting state. Check that failed operations leave no unintended writes, duplicate events, or sensitive details. Verify recovery when the contract promises it.

## Choose the test boundary

Use unit tests for isolated rules. Use integration tests for routing, middleware, serialization, database constraints, transactions, or service wiring. Use a compatible isolated database when provider behavior matters. Avoid relying on an in-memory substitute for relational guarantees.

Control time and external responses with existing test seams. Isolate mutable data, clean up fixtures, and avoid fixed sleeps, order dependencies, production credentials, or live customer services.

## Exercise concurrency and recovery

When operations share state, coordinate competing operations using separate scopes and deterministic synchronization. Assert invariants such as no lost updates or duplicate effects. Where recovery matters, simulate a transient outage or interruption, restore the dependency, and verify retry limits, durable state and safe resumption. Include persistent failure behavior.

## Collect reproducible coverage

For project delivery or coverage requests, configure a collector compatible with the repository's .NET test runner. Produce machine-readable test results and coverage such as TRX and Cobertura. Keep outputs separate by service, suite and target framework. Document commands, report paths, metric, source scope and justified exclusions for CI.

Merge compatible reports by source identity and covered locations. Never average suite percentages or count the same source twice. Verify that expected assemblies and executable lines are present. Treat missing or empty data as unavailable. Apply only agreed thresholds. Bind results to the tested revision and relevant acceptance criteria.

## Execute and diagnose

- Follow repository commands. Otherwise use dotnet test with the relevant test project or solution. Run focused cases first and expand to affected suites. Confirm that intended tests were discovered and executed.
- Investigate failures using the first relevant diagnostic. Distinguish product defects, test defects, and environment issues. Never weaken assertions or hide intermittent failures to obtain a passing run.
- Report commands, scope, observed counts when available, failures, skips, and coverage gaps. Treat zero discovered tests and blocked runs as unverified. For a strategy-only request, deliver the proposed cases without writing or running tests.
