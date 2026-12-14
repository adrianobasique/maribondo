---
name: manage-github-project
description: Organize an explicitly approved delivery plan in GitHub Projects, track issues and sub-issues, select ready tasks, record evidence, and verify completion. Use for backlog and status management throughout delivery.
---

Before acting, read [Maribondo](../maribondo/SKILL.md) unless already loaded for this request. Follow its scope, explicit approval, backlog and permission rules even when invoked directly.

# Manage delivery in GitHub Projects

## Establish the backlog

Before writing, verify explicit approval of the current plan, the authorized repository and project, and access to issues, sub-issues, project items and fields. Inspect existing issue types, status options, automations and open or closed work. Reuse the intended project or create one only within the authorized scope. Report missing permissions before dependent work.

Map approved outcomes to Epic → Feature → User Story → Task. Use a real GitHub issue at every level, attach each child as a native sub-issue of its immediate parent, and add every issue to the project. Use available types or a consistent title prefix to express levels. Keep the hierarchy small and split tasks into independently verifiable changes.

For every issue record:

- Description of the outcome, scope, relevant plan reference and parent where applicable.
- Observable acceptance criteria with stable identifiers and a verification method for each.
- A separate Definition of Done (DoD) checklist for applicable quality, review, documentation and delivery obligations.
- Dependencies and blockers with issue links and their resolution conditions, or an explicit statement that none are known.

Reconcile existing issues, relationships and project membership before retrying writes. Verify the resulting hierarchy, fields, coverage of the approved scope and absence of dependency cycles by reading them back. Report partial creation with links. Do not start implementation with an incomplete backlog.

## Drive execution

Select an unblocked task whose prerequisites are verified. Read its criteria and DoD before work. Use the project's actual status values to reflect ready, in progress, blocked, in review and done. Record blockers and the required next action on the issue if no blocked status exists. Keep parent progress current. Route new scope back for plan approval.

## Verify completion

For every criterion and DoD item record the expected result, observed result, verdict and supporting evidence on the issue. Include applicable commit SHAs, pull requests, CI runs, test and coverage reports, documentation and review links. Tie checks to the delivered revision and repeat affected checks after changes. Redact secrets.

Keep the task open if any required check fails, is skipped, lacks evidence or awaits approval. A merge or green workflow alone cannot establish completion. Only after every item passes, close the issue and set its project status to Done within granted permissions. Verify both states. Check each parent's own criteria and DoD after all required children finish. Report any premature automation or unresolved discrepancy and correct it when authorized.
