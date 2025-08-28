# Contributing

1. Create a new branch for your change.
2. Add or update a prompt file under the relevant category.
3. Ensure each prompt has:
   - Unique `id` and semantic `version`.
   - Clear `description`, `input_format`, and `output_format`.
   - At least one `examples` entry.
   - `evaluation.test_cases` pointing to a file under `/tests`.
4. Run evaluation (manual or automated) and attach results.
5. Open a Pull Request and request review.
