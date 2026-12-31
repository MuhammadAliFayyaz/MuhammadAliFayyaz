# AI Engineering Starter Lab

**Start here if you are completely new to AI engineering.** You only need basic Python: strings, lists, dictionaries, if statements and loops. Each project has a small `beginner.py` demo, with an optional deeper version for later. The three projects are AI-assisted learning prototypes, not professional AI engineering work.

## Start with one project at a time

| Project | In everyday words | First script |
|---|---|---|
| [Issue Triage Assistant](https://github.com/MuhammadAliFayyaz/issue-triage-assistant) | Sort a software bug into a category, like organizing a complaint. | `beginner.py` |
| [Document Q&A Assistant](https://github.com/MuhammadAliFayyaz/document-qa-assistant) | Find a simple answer in supplied notes. | `beginner.py` |
| [Prompt Evaluation Lab](https://github.com/MuhammadAliFayyaz/prompt-evaluation-lab) | Count how many example answers are correct. | `beginner.py` |

Download one repository using **Code → Download ZIP**, extract it, open that folder in VS Code, and run `py beginner.py` in the terminal (use `python beginner.py` if needed). Read its README for a worked example and explanation. Do not rush into the advanced code.

**Important:** the first scripts are intentionally simple offline rule-based or mock demonstrations. They teach how an AI application organizes inputs and outputs. They are not real LLM inference; use the optional LLM integration once you understand the flow.

## Optional next level

The previous versions are preserved, with advanced documentation, unit tests, and an optional free-model API integration. The combined lab below remains available for those who want to run everything together.

## Combined lab setup (optional)

1. Install Python 3.11 or newer if you do not already have Python.
2. Download this repository using **Code → Download ZIP** on GitHub, then extract it; or clone it with Git.
3. Inside the extracted GitHub profile repository, find the **ai-engineering-starter-lab** folder. Open that folder in VS Code and open **Terminal → New Terminal**.
4. Run `py --version` to confirm Python is available.
5. Open each project README; start with beginner.py, then follow optional advanced instructions.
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

All 37 unit tests for the earlier full versions passed locally (12 issue triage, 15 document Q&A, 10 prompt evaluation). The offline CLI demonstrations were executed. API response and error handling were tested using mocks; live model calls were not made.

## Next steps

Once you understand these projects, make your own incremental changes: add more realistic validation, try a compatible model, compare results on unseen examples, and write tests for errors and unsafe inputs. A future version could use embeddings, a vector database, or a web interface; those are intentionally not required here.
