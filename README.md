# US AI Laws Dataset

Open data on US artificial intelligence legislation and regulation, state by state and federal,
maintained by [AI Threads](https://aithreads.org). Every record links to its official source.

| File | What it holds |
|---|---|
| `data/state-ai-laws.csv` / `.json` | 358 tracked state bills and laws: jurisdiction, identifier, title, type, stage, stage date, effective date, AI Threads page, official source |
| `data/all-tracked-items.csv` | All 1,018 tracked items (state and federal) with kind, stage, dates and topics |
| `data/deadlines.json` | Upcoming effective dates, compliance start dates and comment deadlines |

Counts are as of 2026-12-19. They describe items tracked by AI Threads, not every AI bill in existence.
See [methodology.md](methodology.md).

## Live versions
The same data is served live and updated daily:
- https://aithreads.org/data/state-ai-laws.json
- https://aithreads.org/data/state-ai-laws.csv
- https://aithreads.org/data/deadlines.json
- Report: [US AI Regulation: 2026 Year in Review](https://aithreads.org/research/ai-regulation-2026-year-in-review)

Run `python scripts/refresh.py` to pull the latest files. Examples: `examples/python/upcoming_deadlines.py`,
`examples/javascript/count-by-state.mjs`.

## Use it from an AI assistant
AI Threads has an MCP server and a REST API: https://aithreads.org/developers

## License and citation
Data: CC BY 4.0. Please credit "AI Threads (aithreads.org)". State bill data includes material from
LegiScan (CC BY 4.0). Code: MIT.

> AI Threads. *US AI Laws Dataset*, 2026-12-19. https://aithreads.org

Not legal advice. Errors and corrections: support@aithreads.org.
