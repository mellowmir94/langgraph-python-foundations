# Module 2 - State and Memory

## Key Concepts

- State is the shared data structure passed through the graph.
- Each node reads from state and returns updates.
- Checkpointers provide thread-level persistence.

## Implemented

- typed campaign state
- metric updates across nodes
- `InMemorySaver` checkpointer
