Integration tests check whether different components of the project work correctly when connected together.

For example:

- Document Upload → PostgreSQL Storage → Qdrant Indexing.
- Testing repositories and conversation persistence.
- Testing document readers and file-processing skills.

**Important:**

- The Integration CI job uses a real Qdrant instance but does not configure PostgreSQL.
- Tests requiring PostgreSQL are skipped at this stage.
- More complete testing with both PostgreSQL and Qdrant happens in the separate E2E job.

**In short:**

- **Integration** = Checks whether different components work correctly together.
- **E2E** = Checks the entire system workflow from beginning to end.