# Model — actions

- `yidam query 'model -applies-to-> asset'`
- `yidam query 'parameter -parameter-of-> model'` — each model's published values
- Calculator `hydraulic-capacity-check` (declared, not built) — reads the models' `parameter` nodes
- Add a `parameter` node for each value a catalogued source states; a value with no source stays `[open]`
