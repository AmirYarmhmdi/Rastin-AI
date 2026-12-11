Both files are **GitHub Actions Workflows**. They define automated tasks that GitHub runs to check the project.

\- `ci.yml`: Runs on every Push and Pull Request. It checks code quality and project health through Lint, Unit Tests, Integration Tests, E2E Tests, and Docker Build.

\- `evaluation.yml`: Focuses on RAG and LLM evaluation. Dataset validation runs automatically, while DeepEval and Ragas evaluations are triggered manually and require an API key.

**In short:**

- `ci.yml` = Are the code and infrastructure working correctly?
- `evaluation.yml` = Are the datasets and AI system quality working correctly?