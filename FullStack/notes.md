Backend Design:
Framework: Flask for simplicity.
DB: SQLite (auto-created, no config needed).

Database Schema:
id | title | content

AI Search:
Uses TF-IDF vectorization + cosine similarity.
Finds note most semantically similar to the query.

Trade-offs:
Simple design, local-only storage.
No model download, instant setup.
