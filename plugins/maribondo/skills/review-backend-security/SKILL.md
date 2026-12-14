---
name: review-backend-security
description: Review .NET backend designs, code, configuration, and delivery changes for security risks. Use for defensive security reviews, remediation advice, or changes affecting trust boundaries, sensitive data, identity, permissions, or secrets.
---

Before acting, read [Maribondo](../maribondo/SKILL.md) unless already loaded for this request. Follow its scope, explicit approval, backlog and permission rules even when invoked directly.

# Review backend security

## Establish scope

Identify the assets, actors, trust boundaries, and expected access rules. Inspect the supplied design, repository, configuration, and existing test evidence. Trace the relevant data flow from input to storage, external services, responses, and logs. Keep review-only work read-only. Redact sensitive values from all output.

## Evaluate relevant controls

- **Identity and access** — Check authentication settings, endpoint policies, and authorization for the specific operation, resource, and tenant. Account for background jobs and service identities.
- **Input and data access** — Check request limits, allowed writable fields, parameterized database operations, and validation at file and outbound request boundaries.
- **Data protection** — Review secret storage, transport settings, error responses, telemetry, retention, and access to sensitive records.
- **Dependencies and delivery** — Review applicable advisories against resolved versions, workflow permissions, artifact provenance, and separation of untrusted builds from deployment credentials.

Prioritize controls that protect the affected flow. Verify assumptions against framework defaults and existing safeguards. Use trusted vendor guidance for version-specific claims. Keep validation local and isolated. Do not probe deployed systems or disclose credentials.

## Report actionable findings

Lead with findings ordered by impact and likelihood. For each, give the affected location, evidence, required conditions, potential impact, smallest practical correction, and a safe regression check. Distinguish confirmed issues from questions that need more evidence.

If no material issue is supported, state the reviewed scope and remaining gaps. Apply fixes only when requested. When fixing, verify that permitted behavior still works and unauthorized operations are denied without side effects.
