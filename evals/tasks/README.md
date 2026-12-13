# evals/tasks

Task sets for the evals, held as pinned dependencies: this folder keeps the pins and the task
list, never the task files.

## SWE-bench Pro V2, HARD-51

[SWE-bench Pro V2](https://github.com/scaleapi/SWE-bench_Pro-os/tree/main/v2) is 642 tasks in
Harbor format. HARD-51 is the 51 of them that at least two of five model families failed under
Scale's locked protocol. Every HARD-51 task passes with its reference patch and fails with an
empty one (`v2/README.md`, section HARD-51).

| File | What it is |
|---|---|
| `hard51.lock` | Scale repo commit, Hugging Face dataset revision, and the sha256 of `v2/SHA256SUMS` and of the HARD-51 parquet file |
| `pick8.txt` | the 8 tasks we run: 4 React + TypeScript, 4 Python web backend |
| `fetch` | sparse-clones the pinned commit (only the listed tasks), checks every file, prints the tasks folder |

```bash
TASKS=$(evals/tasks/fetch)                 # pick8.txt; or: evals/tasks/fetch --all-hard51
# ok: 8 tasks, 96 files checked, HARD-51 on Hugging Face @2d52cb3 matches the repo @66f9276
evals/run none "$TASKS" --tasks evals/tasks/pick8.txt
```

`fetch` stops with an error if any of these fails:

1. `v2/SHA256SUMS` has the sha256 in `hard51.lock`, so the checksum list cannot change under us.
2. Every fetched file matches `v2/SHA256SUMS`, and every file of a listed task is listed there.
3. Every listed task is in `v2/hard51_ids.txt`.
4. The Hugging Face HARD-51 parquet at the pinned revision has the sha256 in `hard51.lock`, and its
   `instance_id` values equal `v2/hard51_ids.txt`.

The checkout goes to `evals/tasks/.cache/` (git ignores it). Scale's re-grader
(`v2/tooling/patch_replay.py`) comes with it, beside the tasks folder.

The images (`ghcr.io/scaleapi/swe-bench_pro-v2:<instance_id>`) are public and linux/amd64 only;
each `task.toml` names its image. Each image is 3–10 GB.

## The 8 tasks

| Task | Repo | Stack |
|---|---|---|
| `webclients-c5a2089` | protonmail/webclients | React + TypeScript |
| `webclients-e65cc5f` | protonmail/webclients | React + TypeScript |
| `element-web-772df30` | element-hq/element-web | React + TypeScript |
| `element-web-66d0b31` | element-hq/element-web | React + TypeScript |
| `openlibrary-630221a` | internetarchive/openlibrary | Python web backend ("Best Book Awards") |
| `openlibrary-322d7a4` | internetarchive/openlibrary | Python web backend |
| `openlibrary-53d376b` | internetarchive/openlibrary | Python web backend |
| `openlibrary-0dc5b20` | internetarchive/openlibrary | Python web backend |

HARD-51 has no FastAPI or Next.js tasks. Those come later as our own tasks.
