# AGENTS.md

Agent skill `text-deslop`: `skills/text-deslop/SKILL.md`, scripts in `skills/text-deslop/scripts/`.

- `make check` before reporting done. `tests/test_site_server.py` binds a local port.
- Edits that move together; `make test` fails when one side is missing:

| Change | Also change |
|---|---|
| rule or perspective in `scripts/rules.json` | its `### \`ID\`` entry in `reference/patterns.md`, `structure.md` or `content.md` |
| genre in `scripts/rules.json` | its row in `reference/rewrite.md` §Genre |
| new `reference/*.md` | a citation in `SKILL.md`; a `**Read when:**` line at its top |
| rules, reference entries, `examples/`, SKILL.md phases, test count | `python3 site/build_data.py`; counts in `site/index.html` |
| `examples/before.*.md`, `examples/after.*.md` | the tests that pin their hits; an `after` sample has none |
