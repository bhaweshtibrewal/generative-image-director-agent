# Changelog

All notable changes to Generative Image Director Agent are listed here. Versions follow semantic versioning.

## v0.5.2

Script fixes only. Each has a test that failed before and passes now.

- Fixed: `render_check.py` ended with exit 0 when a check came out NOT CHECKED, which reads as all clear. It now ends with exit 1.
- Fixed: `prompt_lint.py` did not ask for an age cue for children, babies and teenagers, nor for trades such as plumber, nurse and chef. It does now. "A chef's knife" stays a thing.
- Fixed: `prompt_lint.py` let a real person named by their role through ("our CEO", "my daughter"). It now asks for written consent first.

## v0.5.1

- The page has a new title: "Generative Image Director: AI pictures you can really use". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New: `scripts/render_check.py` measures a finished PNG: is the text half empty, can the words be read, is the wall the colour you asked for, where to crop for each ad size and is the background really transparent. Tests and drawn samples included.
- New: `references/faults.md`: twelve common faults with the fix OpenAI, Google and Black Forest Labs advise, plus ad sizes. Read on 31 December 2026, with links.
- New: `prompt_lint.py --tool openai|gemini|flux` knows that FLUX.2 has no negative prompts and that Google wants no solid background beside a transparent one.
- Fixed: `prompt_lint.py` passed "A plumber smiling" without an age. Job names count as people now.
- Removed: `references/house-look-defaults.md`. The look comes from your brand, not from this agent.

## v0.4.1

Fixes to `prompt_lint.py`.

- Fixed: an empty prompts file gave "0 prompt(s), 0 problem(s)" and passed. An empty or missing file is now exit 2 with one line.
- Fixed: a second file on the command line was ignored without a word. It is refused now.
- Fixed: a phrase such as "looks like" was missed when it wrapped over a line.
- Fixed: people in the plural ("two women", "shop owners") were not checked for an age.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `generative-image-director-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
