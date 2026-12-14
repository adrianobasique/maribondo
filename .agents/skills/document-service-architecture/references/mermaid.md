# Mermaid diagrams

Select the smallest useful view. Copy the complete raw template into a fenced mermaid block, including its configuration. Adapt the sample topology, labels, classes and edges to the evidence. Keep a short explanatory caption in the project language. When editing existing diagrams, preserve meaning, direction, decision outcomes and recovery paths.

| View | Template | What to show |
| --- | --- | --- |
| Architecture | [architecture.mmd](../assets/templates/mermaid/architecture.mmd) | System boundary, callers, responsibilities, dependencies and data ownership. |
| Business flow | [business-flow.mmd](../assets/templates/mermaid/business-flow.mmd) | Entry, actions, explicit decision outcomes, failures, retries and end states. |
| Sequence | [sequence.mmd](../assets/templates/mermaid/sequence.mmd) | Participants, ordered calls, responses and relevant alternatives. |
| Vendor-neutral cloud deployment | [cloud-deployment.mmd](../assets/templates/mermaid/cloud-deployment.mmd) | Proposed topology with generic capabilities, trust boundaries, compute, storage and observability where needed. |
| Service integration | [service-integration.mmd](../assets/templates/mermaid/service-integration.mmd) | Producers, consumers, actual protocols or events, direction, ownership and failure handling. Replace messaging with direct calls when appropriate. |

Identify the requirement served by each component and what removing it would affect. Omit speculative services. Label proposed deployment separately from actual infrastructure. Share a deployment view across services where appropriate.

## Visual conventions

The templates carry the exact style values. Keep the target project's established style when present. Otherwise retain the supplied native Mermaid defaults.

- Use rounded navy nodes, pale blue text, quiet borders and thin gray links. Use bold groups and a single emphasized focal node for structural views. In flows, emphasize start and completion and reserve darker dotted rounded boxes for decisions. Label outcomes in words, including pending states where relevant.
- Use the horizontal structural layout for relationships and the vertical flow layout for branches. Keep the supplied spacing, curves and inherited typeface as a starting point. Break long labels at natural boundaries. Split dense views by purpose before shrinking text.
- Sequence diagrams use participant and message theme variables instead of flowchart classes. Keep participant text on dark boxes. Keep messages inside the navy rect block to preserve contrast on both page backgrounds. Use native alternative blocks for decisions.
- Check both light and dark previews at README width. Inspect arrow direction, overlap, clipping and readability. Keep diagrams understandable when a renderer ignores theme overrides. Avoid external stylesheets, plugins and runtime includes.
