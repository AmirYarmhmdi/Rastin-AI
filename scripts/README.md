This is an automated script for running **End-to-End (E2E) tests** in Rastin AI.

It works as follows:

1. Starts two isolated test services using Docker: PostgreSQL and Qdrant.
2. Configures the database connection URLs.
3. Runs the E2E tests using Pytest.
4. After the tests finish, it automatically stops the services and removes test containers and volumes, even if a test fails.

**Why is it important?**

It verifies that different components of Rastin AI work correctly together.

For example:

Document Upload → Database Storage → Qdrant Indexing → Information Retrieval.

The script runs the tests; it does not add any new functionality to the application.