# Engwire self review: test

This pull request tests one thing: Engwire reviews a pull request that its own
author labelled `engwire`.

It will be closed without a merge.

| Step | Expected |
|---|---|
| Opened as a draft with the label | Engwire holds it |
| Marked ready | Engwire reviews it once |
| Polled again | Nothing new |
