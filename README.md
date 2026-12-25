# Honest simulation results skill

An agent skill for presenting simulated and estimated numbers without overclaiming, mainly in medical imaging.

| Skill | What it does |
| --- | --- |
| [`honest-simulation-results`](skills/honest-simulation-results/SKILL.md) | Labels and sources numbers, tests a model where it should fail, plans reader studies and corrects overclaiming text |

It comes from building an MRI protocol learning tool, and covers problems that project had to solve:

- a detection formula that held in flat tissue, and was up to 68 points too hopeful beside fluid;
- two definitions of a lesion pixel that made a comparison meaningless;
- a reader study whose image size gave the answer away.

For learning and research only, not for clinical use.

## Install

```shell
npx skills add BleonaHalimi/honest-simulation-results-skill
```

Or copy `skills/honest-simulation-results/` into your agent's skills folder, such as `~/.claude/skills/` for Claude Code.

## Layout

```text
skills/honest-simulation-results/
├── SKILL.md                    the rules, wording and final check
├── references/reader-study.md  planning a small study with people
└── scripts/ideal_reader.py     a formula that holds on a flat background and fails beside an edge
```

## Test

```shell
pip install -r requirements-dev.txt
python -m pytest -q
```

## Security

Read any skill before you install it, this one included: an agent follows its text and may run its scripts.

- The code in this repository makes no network requests, reads no credentials and sends no data anywhere.
- The script only calculates and prints.
- `tests/test_safety.py` runs on every change, and fails on network libraries, dynamic code, shell commands or hidden text.
- The skill never asks an agent to skip permission prompts or hide what it does.

If you find a security problem, report it privately under this repository's **Security** tab, if that is open, or open an issue without the details.

## Related skills

- [mri-bloch-simulation](https://github.com/BleonaHalimi/mri-bloch-simulation-skill)
- [slow-simulator-in-streamlit](https://github.com/BleonaHalimi/slow-simulator-in-streamlit-skill)
- [synthetic-anatomy-and-licences](https://github.com/BleonaHalimi/synthetic-anatomy-and-licences-skill)
- [mri-protocol-advisor](https://github.com/BleonaHalimi/mri-protocol-advisor-skill)

## Licence

MIT. See [LICENSE](LICENSE).
