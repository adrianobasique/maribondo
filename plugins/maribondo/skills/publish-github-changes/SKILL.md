---
name: publish-github-changes
description: Prepare small Conventional Commits, push branches, and create or update traceable GitHub pull requests. Use for authorized source delivery and standalone Git requests, within the requested publication scope.
---

Before acting, read [Maribondo](../maribondo/SKILL.md) unless already loaded for this request. Follow its scope, explicit approval, backlog and permission rules even when invoked directly.

# Publish changes to GitHub

## Prepare the change

Verify the requested actions, repository, remote, base, branch protections, access, and effects of automatic workflows. Inspect working tree and staged changes. Preserve unrelated edits and existing authorship. Follow branch conventions and include the task number in the branch name where practical.

Review the exact staged diff for scope, secrets, generated artifacts, and formatting. Keep each commit focused on one coherent outcome with its relevant tests and documentation. Record checks actually performed and unresolved failures.

## Commit and link

Write an English Conventional Commit subject using type, optional scope, and a concise imperative summary. Document breaking changes and migration steps when relevant. Reference the task in the body using a non-closing reference such as "Refs #123". When Codex contributed, include this trailer once after a blank line:

    Co-authored-by: Codex <noreply@openai.com>

Verify commit contents, message and SHA. Stop at the requested boundary. A local commit request does not authorize a push.

## Publish and verify

Push only the intended branch and confirm the remote SHA. Respect protected branches and concurrent updates. Avoid rewriting shared history. Create or update the authorized pull request against the intended base. Include task references, outcome, verification evidence, remaining risks, and rollout notes when relevant.

While completion checks remain, use plain issue references and reciprocal links. Avoid closing keywords and automatic issue links that could close work on merge. Check project automation before merging. Do not merge, release or deploy without authorization for that action.

Return verified commit and pull request URLs, head SHA, actual check states and pending approvals to the task tracker. Distinguish pushed, under review and merged states. Report permission or CI blockers before dependent actions.
