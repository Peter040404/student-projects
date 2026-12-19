# Campus guide assistant
Portfolio reconstruction using a fictional campus guide. Each Markdown heading defines a source. Try it locally from this directory with Python 3.11+.

```sh
python -m pip install -r requirements.txt
python ask.py "How long can I borrow a laptop?"
python ask.py "computer"
python ask.py "cafeteria prices"
python -m unittest
```

The agent searches TF-IDF vectors, retries once with synonyms when there is no hit, and abstains if nothing meets the threshold. Local mode quotes the top passages with section names and the decision trace. Keyword overlap alone cannot guarantee relevance.

For **LLM mode**, set `OPENAI_API_KEY` in the environment and pass `--model` followed by an OpenAI chat model available to your account. This sends the question and matching excerpts to the provider and may incur charges. The LangChain prompt, model and parser form a separate generation step. Tests exercise this path using a fake chat model.

Use `--guide path/to/guide.md` to try other public guides with one heading per section.
