# Attribution and Licensing

This `skills/` directory aggregates **1,126 Claude Code Agent Skills** from
multiple upstream repositories. Every skill retains its original LICENSE and
includes a `SOURCE.md` with attribution back to its upstream repository and
path. None of this work is original — it is a curated import.

## Upstream Sources

| Collection Folder | Upstream Repository | License |
| --- | --- | --- |
| [`anthropic/`](./anthropic/) | https://github.com/anthropics/skills | Apache 2.0 |
| [`superpowers/`](./superpowers/) | https://github.com/obra/superpowers | MIT |
| [`composio/`](./composio/) | https://github.com/ComposioHQ/awesome-claude-skills | Apache 2.0 |
| [`composio-saas/`](./composio-saas/) | https://github.com/ComposioHQ/awesome-claude-skills | Apache 2.0 |
| [`scientific/`](./scientific/) | https://github.com/K-Dense-AI/claude-scientific-skills | See `LICENSE.md` per skill |
| [`trailofbits/`](./trailofbits/) | https://github.com/trailofbits/skills | See `LICENSE` per skill |
| [`expo/`](./expo/) | https://github.com/expo/skills | See `LICENSE` per skill |
| [`hashicorp/`](./hashicorp/) | https://github.com/hashicorp/agent-skills | MPL 2.0 |

## Per-Skill Attribution

Every skill folder contains:

- `SKILL.md` — the skill manifest (with YAML frontmatter declaring `name` and `description`)
- Supporting files copied verbatim from upstream
- `LICENSE` — original license text from the upstream repository
- `SOURCE.md` — explicit attribution: skill name, upstream repo URL, upstream path

If you redistribute or modify any individual skill, comply with the terms of
its upstream LICENSE.

## How This Was Built

The aggregation script lives at [`/scripts/build_skills.py`](../scripts/build_skills.py).
It walks each upstream clone in `/tmp/upstreams/`, finds every `SKILL.md`, and
copies the parent directory tree into `skills/<collection>/<slug>/`.

To rebuild from scratch, run:

```bash
mkdir -p /tmp/upstreams && cd /tmp/upstreams
git clone --depth=1 https://github.com/anthropics/skills.git anthropic-skills
git clone --depth=1 https://github.com/obra/superpowers.git superpowers
git clone --depth=1 https://github.com/ComposioHQ/awesome-claude-skills.git composio
git clone --depth=1 https://github.com/K-Dense-AI/claude-scientific-skills.git scientific
git clone --depth=1 https://github.com/trailofbits/skills.git trailofbits
git clone --depth=1 https://github.com/expo/skills.git expo
git clone --depth=1 https://github.com/hashicorp/agent-skills.git hashicorp
cd /home/user/legacy-voices && python3 scripts/build_skills.py
```

## Reporting Issues

If you are an author of one of these skills and have a concern about
attribution, licensing, or removal, please open an issue on this repository.
