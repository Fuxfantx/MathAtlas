# Contributing to MathAtlas

MathAtlas is a **study atlas**. The most valuable contributions are corrections, missing
cross-references, broken links, and new technique cards that make a route easier to recognize or
reuse.

## Ground rules

1. **Anchor every factual claim.** A new or changed claim should name the repository, file path,
   and — where possible — the declaration, theorem, or line. Add the evidence to the relevant
   page and, if it is load-bearing, to [`AUDIT.md`](AUDIT.md).
2. **Separate checked from planned.** Say “checked theorem”, “conditional reduction”, “plan”, or
   “conjecture” explicitly. Do not turn a docstring or a route sketch into a proof claim.
3. **Prefer the source's vocabulary.** Use the name a repository uses for a technique, then add a
   normalized alias in [`techniques/index.md`](techniques/index.md) if useful.
4. **Keep the atlas navigable.** Add a link from the nearest index page; do not create a page that
   only a search engine can find.
5. **Do not paste credentials, personal paths, or private data.** Use repository-relative paths
   and upstream URLs.

## What to change

| Contribution | Where |
|---|---|
| Wrong count, path, pin, or quotation | the page that states it, plus `AUDIT.md` if load-bearing |
| Broken internal link | the page containing the link; run the link check before opening a PR |
| New technique card | `techniques/index.md`; link it from the relevant area page |
| New recall question | `recall/flashcards.md` or a `recall/self-test-*.md` |
| New case study | `pnp/04-case-studies.md` or the matching area folder |
| New source repository | add it to `sources.md` first, then the README and the closest area page |

## Style

- Markdown only; UTF-8; LF line endings.
- Use ATX headings (`##`), fenced code blocks with a language tag, and descriptive link text.
- Keep tables readable; prefer one claim per row.
- Dates use ISO `YYYY-MM-DD`.
- Use em dashes sparingly; do not use smart quotes in code or paths.

## Before opening a pull request

1. Run the link checker (or `make check`):

   ```bash
   python3 scripts/check_links.py
   ```

2. Check that no old repository name remains:

   ```bash
   grep -R "math-tech-atlas" .
   ```

3. Confirm the diff contains only the intended pages and generated indexes. Do not rewrite a
   generated index by hand unless you also update its generator and the audit note.

## License of contributions

By contributing, you agree that your contribution is licensed under the repository's
**MIT-0** license. You retain copyright to your contribution; you do not need to add a per-file
copyright header.

## Reporting a problem

Open an issue using the **Correction** template. Include the page, the current text, the evidence
for the correction, and the upstream commit. For a security or privacy problem, do not open a
public issue; contact the maintainers through the repository's private reporting channel.
