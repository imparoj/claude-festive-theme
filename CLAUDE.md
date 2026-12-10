# claude-festive-theme

A Claude Code theme plugin whose background follows the holiday calendar.

- To add scenes, update holiday dates or publish, follow [MAINTAINING.md](MAINTAINING.md) step by step. Its rules on drawing, respect and which files may change are binding.
- Scenes live in `scenes/<id>/`. `hooks/scenes.ts` and `dist/festive.plugin` are generated, so never edit them by hand.
- Before any push: `python3 scripts/compile-scenes.py`, `claude plugin validate .` and `claude plugin test .` must all pass.
