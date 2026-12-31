# AI Engineering Starter Lab

Three small, Python-first practice projects for learning the fundamentals of reliable LLM applications, inspired by real software quality-assurance work.

These are **AI-assisted learning prototypes**, not commercial products or evidence of professional AI engineering employment. Each project is designed to be run, modified, tested and independently explained by a beginner. All examples use fictional data.

| Project | Problem | Concepts |
|---|---|---|
| [01 · Issue Triage Assistant](01-issue-triage/) | Turn a messy bug report into an organized record. | LLM API requests, structured JSON, validation |
| [02 · Document Q&A Assistant](02-document-qa/) | Answer a question from relevant pieces of local documents. | Retrieval, grounding, source citations, abstention |
| [03 · Prompt Evaluation Lab](03-prompt-eval/) | Compare two prompt designs using labeled examples. | Prompt engineering, test cases, evaluation metrics |

## Standalone GitHub repositories

Each project now also has its own public repository, with the full code, tests, and instructions:

- [Issue Triage Assistant](https://github.com/MuhammadAliFayyaz/issue-triage-assistant)
- [Document Q&A Assistant](https://github.com/MuhammadAliFayyaz/document-qa-assistant)
- [Prompt Evaluation Lab](https://github.com/MuhammadAliFayyaz/prompt-evaluation-lab)

The combined lab below remains available for running all 37 tests together.

## Getting started (Windows / VS Code)

1. Install Python 3.11 or newer if you do not already have Python.
2. Download this repository using **Code → Download ZIP** on GitHub, then extract it; or clone it with Git.
3. Inside the extracted GitHub profile repository, find the **ai-engineering-starter-lab** folder. Open that folder in VS Code and open **Terminal → New Terminal**.
4. Run `py --version` to confirm Python is available.
5. Open each project README in order and follow its run and test commands.
6. From this root folder, run `py check_all.py` to execute all three unit test suites.

The default demonstrations work offline, without an API key or paid services. A deterministic demo is useful for learning the workflow and testing application logic, but it is **not** a trained AI model and cannot measure a real LLM's quality.

Optional API mode connects to a model through OpenRouter. It requires an account, a compatible model and your own credentials. These examples accept only models marked free (identifiers ending in :free or openrouter/free). Check current availability, compatibility and rate limits before making requests. No project uses a real API key by default, and no live requests were made while verifying the offline examples.

Never enter API keys into code, commit them to GitHub, paste them in screenshots or use private company/customer data. Use environment variables only, and run live mode solely when intended.

## Learn, don't memorize

**Issue triage:** Read the input, follow how the program generates a structured record, then inspect the validation rules. Change a sample issue and add a test for a missing field.

**Document Q&A:** Ask a question answered by a sample document, then one outside the documents. Inspect the retrieved evidence and explain why an answer should cite its source or admit it cannot answer.

**Prompt evaluation:** Compare the prompt variants against expected answers, inspect failures, change a test case and rerun. Explain why valid JSON doesn't automatically mean a correct answer.

For an interview: show a working demo, describe what you personally changed or learned, and state the difference between an offline mock and a genuine model response. Do not claim production deployment or model performance based on the mock output.

## Verification

All 37 unit tests passed locally (12 issue triage, 15 document Q&A, 10 prompt evaluation). The offline CLI demonstrations were executed. API response and error handling were tested using mocks; live model calls were not made.

## Next steps

Once you understand these projects, make your own incremental changes: add more realistic validation, try a compatible model, compare results on unseen examples, and write tests for errors and unsafe inputs. A future version could use embeddings, a vector database, or a web interface; those are intentionally not required here.
