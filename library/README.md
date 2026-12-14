# Principles library

A searchable list of software engineering principles. Each entry is one of three kinds:
- **timeless:** first principles that keep holding;
- **radical:** respected positions that challenge mainstream practice;
- **agentic:** how practice changes when agents write most of the code.

It has two jobs:
1. A place to learn from. Every entry names its sources and the one to read first.
2. A recall index for agents. Every entry lists the actions that should bring it to mind ("about to add a retry"), so an agent can look it up before it acts.

The data is `entries.jsonl`, one JSON object per line. Search it with `scripts/lib`, which needs only Python's standard library.

## Search

```
scripts/lib search canonical log        # full text, every field
scripts/lib on "about to add a retry"   # entries whose triggers match the action
scripts/lib list --area frontend --kind radical
scripts/lib show observability-canonical-log-lines
scripts/lib check                       # validate the file
```

A search shows the entries that match every word first. If none match, it falls back to entries that match any word, best five only. It ignores the verbs most triggers start with ("add", "write"), and it matches parts of words too, so "effect" finds `useEffect`.

## Entry

| Field | What it holds |
|---|---|
| `id` | `<area>-<slug>`, stable; other files may point to it |
| `name`, `claim` | the principle in a few words, then in one sentence |
| `area` | general, python-backend, databases, system-design, frontend, sdk-library, security, testing, observability, delivery, agentic |
| `kind` | timeless, radical, agentic |
| `argument` | why it holds, with the strongest evidence |
| `challenges` | the mainstream practice it pushes against (empty for timeless) |
| `agentic_take` | what changes, or stays, when agents write the code |
| `on` | triggers: actions that should bring it to mind, `;` separated, each "about to …" |
| `related` | names of related entries |
| `sources` | title, author, year, url, type, `verified` (the URL was opened and matched) |
| `learn_first` | the one source to read first |

## Adding an entry

Add one line to `entries.jsonl` and run `scripts/lib check`.
- Every source needs a real URL. Set `verified` only after opening it.
- Write triggers as actions the agent is taking, not as topics.
