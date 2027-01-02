<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Generative Image Director Agent: Measure the picture before your headline goes on it, then fix the prompt behind it. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Generative Image Director: AI pictures you can really use

AI art director for image models: an AI agent skill for any AI assistant or agent.

<h3>Measure the picture before your headline goes on it, then fix the prompt behind it.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/generative-image-director-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the worked example: a banner that looked fine fails on the empty half, the contrast and the wall colour, then passes after two changes." width="100%"></picture></p>

</div>

**Generative Image Director Agent** is a free, open-source AI agent skill. It gets consistent, on-brief images out of image models for ads, print and social. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Twelve faults and the makers' own fix</h3>

<img align="right" src="assets/row-1.svg" alt="Twelve faults and the makers' own fix: quoted from the worked example" width="470">

For each common fault you get what the maker of the image model advises, with its link.

<br clear="all">

<h3>A famous face is stopped early</h3>

<img align="right" src="assets/row-2.svg" alt="A famous face is stopped early: a captured run" width="470">

A prompt that asks for a look-alike is flagged: it needs written consent or has to be removed.

<br clear="all">

<h3>Mood words that turn a wall peach</h3>

<img align="right" src="assets/row-3.svg" alt="Mood words that turn a wall peach: quoted from the worked example" width="470">

It flags a mood word next to a wall, because the model paints the mood and not the colour.

<br clear="all">

<h3>The character stays the same age</h3>

<img align="right" src="assets/row-4.svg" alt="The character stays the same age: quoted from the worked example" width="470">

One description block is reused in every request, and a render that reads too young is regenerated.

<br clear="all">

**What it won't do:** editing finished layouts (use the [Brand Lead Agent](https://github.com/bhaweshtibrewal/brand-lead-agent)) or planning a video (use the [Launch Video Producer Agent](https://github.com/bhaweshtibrewal/launch-video-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**The picture looks fine. Then your headline goes on it.** A plant stands in the text half, white is not white beside your website and
the tall ad cuts off a shoulder. The script measures that before you pay for more pictures:

```text
$ python3 scripts/render_check.py banner-first.png --text left --wall "#FFFFFF" --ink "#1A1A1A" --sizes 1200x628,1200x1200,720x900
  FAIL        the left half is not empty: 18% of it is covered, mostly bottom centre
  FAIL        words in #1A1A1A on it: contrast 3.3 to 1 in the worst places, 4.5 is needed (3 for large type)
  FAIL        the wall is #FAE4D2 and not #FFFFFF: more yellow and darker and more pink (distance 15)
  FAIL        720x900: cuts 12% off the subject
```

Shortened. The sample is a drawn picture: `python3 make_samples.py .` inside `examples/` makes it, so you can repeat the run. For the fix there is a table: twelve
faults with what three image model makers themselves advise, read on 31 December 2026. The script reads PNG files on your machine.
It does not see hands, faces, spelling or logos. It makes no picture.

**What the scripts do not see:** `render_check.py` reads PNG only and finds a person only on a plain background. `prompt_lint.py` reads the words of a prompt, never the image. It knows a fixed list of English words.
It does not see that a name belongs to a real person or a brand, so read each prompt for names yourself.

1. **The measurement.** Text half, contrast, wall colour, crop for each ad size, real transparency and the same wall over a whole set.
2. **Twelve faults.** What to write in the prompt by the makers' own guides. What to do when it stays.
3. **Prompts.** Viewer's left and right, age bands, colour codes and an empty half. Checked in a batch before you pay.
4. **The same person again.** One description block and one approved picture as reference.
5. **Parts for a designer.** Numbered layers that fit on each other.
6. **Consent.** No real person without a written yes, no lookalikes and no foreign logos.

It writes prompts, measurements and a list of fixes. It makes no picture and calls no paid tool by itself.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/generative-image-director-agent
cd generative-image-director-agent/examples
python3 ../skills/generative-image-director-agent/scripts/prompt_lint.py likeness.txt
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/generative-image-director-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only generative-image-director-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste or point at, before any question. Then the skill reads `.crew/profile.md` (shared
by every crew member) and `.crew/generative-image-director-agent.md` if they exist, asks at most 3 short questions with defaults and offers to
save the answers: which image tool, the colour codes of the brand and the sizes needed. Skip any question, or say "reconfigure" later. No secrets are
stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/generative-image-director-agent/SKILL.md` plus 6 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and two Python scripts (standard library, no network). No binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers or quotes. A maker's advice comes with its link and date.
- A real, recognisable person: written consent for this use first. No consent, no prompt. Never keep face data.
- No public figures, no lookalikes, no foreign logos and no living artist's style.
- A real product: work from its photo and compare shape and label. A picture must not promise what is not sold.
- Every picture costs money or credits: say how many you would make and wait for a yes. You call no paid tool by yourself.
- Never call a picture checked when only the script saw it.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Can I put my headline on this picture?"
- "Every render comes back with a pink wall. Fix the prompt."
- "Keep the same character across six banners."
- "I need this as a cut-out with a transparent background."
- "Write image prompts for this ad set."
- "Give the designer separate layers they can move around."

## Example prompts

```text
Check banner.png: my dark headline goes on the left, the wall should be white and I need it for Google and LinkedIn. Tell me what to change in the prompt.
Write one prompt for a banner for my heating repair firm. Person on the right, left half empty. I use ChatGPT.
I need the same shop owner in six pictures. Give me the description block and tell me how to keep her the same.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Generative Image Director Agent is one folder in the open Agent Skills format (`skills/generative-image-director-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/generative-image-director-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install generative-image-director-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/generative-image-director-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only generative-image-director-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/generative-image-director-agent
mkdir -p ~/.agents/skills && cp -R generative-image-director-agent/skills/generative-image-director-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Generative Image Director Agent?

Generative Image Director Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It gets consistent, on-brief images out of image models for ads, print and social.

### Does Generative Image Director Agent work with my AI assistant?

Yes. Generative Image Director Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Generative Image Director Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Generative Image Director Agent installed?

Run `npx skills add bhaweshtibrewal/generative-image-director-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Generative Image Director Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install generative-image-director-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/generative-image-director-agent
/plugin install generative-image-director-agent@generative-image-director-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/generative-image-director-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/generative-image-director-agent
cp -R generative-image-director-agent/skills/generative-image-director-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/generative-image-director-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/generative-image-director-agent/SKILL.md          the workflow (Agent Skills format)
skills/generative-image-director-agent/references/       tables, templates and the worked example
skills/generative-image-director-agent/scripts/          the scripts the skill runs
examples/                         files to try the scripts on
tests/                            plain-assert tests (python3 tests/run_all.py)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
python3 tests/run_all.py   # the tests: standard library only, no network
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/generative-image-director-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/generative-image-director-agent/issues/new?template=agent-got-it-wrong.yml&agent=Generative%20Image%20Director%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/generative-image-director-agent/edit/main/skills/generative-image-director-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Generative Image Director Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
