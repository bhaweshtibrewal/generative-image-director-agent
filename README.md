<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Generative Image Director Agent: Gets consistent, on-brief images out of image models for ads, print and social. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Generative Image Director Agent: AI art director for image models

<h3>Fix the prompt before the whole batch comes back with the same pink wall.</h3>

Works in Claude Code, ChatGPT, Gemini, Codex, Cursor and GitHub Copilot.

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.4.1" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/generative-image-director-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of prompt_lint.py: three image prompts show six problems, then the reworded prompts pass." width="100%"></picture></p>

</div>

**Generative Image Director Agent** is a free, open-source AI agent skill. It gets consistent, on-brief images out of image models for ads, print and social. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>A famous face is stopped early</h3>

<img align="right" src="assets/row-1.svg" alt="A famous face is stopped early: a captured run" width="470">

A prompt that asks for a look-alike is flagged: it needs written consent or has to be removed.

<br clear="all">

<h3>Mood words that turn a wall peach</h3>

<img align="right" src="assets/row-2.svg" alt="Mood words that turn a wall peach: quoted from the worked example" width="470">

It flags a mood word next to a wall, because the model paints the mood and not the colour.

<br clear="all">

<h3>The character stays the same age</h3>

<img align="right" src="assets/row-3.svg" alt="The character stays the same age: quoted from the worked example" width="470">

One description block is reused in every request, and a render that reads too young is regenerated.

<br clear="all">

**What it won't do:** editing finished layouts (use the [Brand Lead Agent](https://github.com/bhaweshtibrewal/brand-lead-agent)) or planning a video (use the [Launch Video Producer Agent](https://github.com/bhaweshtibrewal/launch-video-agent)).

**What the script does not see:** `prompt_lint.py` reads the words of a prompt, never the image. It knows a fixed list of English words.
It does not see that a name belongs to a real person or a brand, so read each prompt for names yourself.

<details>
<summary><b>Everything it does, in full</b></summary>

- Starts with a consent gate for any real person. No consent, no generation. No face data is ever stored.
- Locks the client's sample as the minimum bar and uploads it with each request.
- Writes prompts from the viewer's side, with the person's role and age band, a plain background and a clear text zone.
- Builds images one element at a time and keeps characters consistent across sizes.
- Lints prompt batches with `scripts/prompt_lint.py` before they go to the model.
- Hands designers numbered transparent layers at full canvas size, plus a stacked preview.

- **Realistic 3D stack.** Describes a scene in five render stages (geometry, materials, lighting, air and camera, grade) with named techniques, and says when to switch to a code-driven 3D tool.
- **Video from stills.** Locks key frames from approved stills and checks every clip at full size. Prompts follow
  the shared house-look defaults.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/generative-image-director-agent
cd generative-image-director-agent/examples
python3 ../skills/generative-image-director-agent/scripts/prompt_lint.py prompts.txt
python3 ../skills/generative-image-director-agent/scripts/prompt_lint.py fixed.txt
python3 ../skills/generative-image-director-agent/scripts/prompt_lint.py likeness.txt
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/generative-image-director-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add generative-image-director -- npx -y bhaweshtibrewal-crew --only generative-image-director-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/generative-image-director-agent.md`, or detects what it can from your project and asks at most 5 short questions with suggested
defaults. It finds your tools, references and consent records, then asks for the minimum text size and any house-look items to switch off. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## How it works

1. The skill is one folder: `skills/generative-image-director-agent/SKILL.md` plus 5 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown plus one standard-library Python script (`prompt_lint.py`) that runs only when you call it. No account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers or quotes.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- Writing image prompts for ads, print or social.
- Fixing renders that keep drifting in colour, age or placement.
- Keeping one character consistent across a set.
- Improving on a sample image without losing what made it work.
- Preparing layered files for a designer.

## Example prompts

```text
Here is our approved sample banner. Write prompts for the same scene in three sizes with the person on the right and
the left half clear for text. Lint them and plan the layers our designer needs.

Write a realistic 3D prompt for a ceramic coffee cup on a bakery counter, in five stages, with the right half clear for text.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Generative Image Director Agent is one folder in the open Agent Skills format (`skills/generative-image-director-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install generative-image-director-agent@bhaweshtibrewal` or copy `skills/generative-image-director-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/generative-image-director-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/generative-image-director-agent
mkdir -p ~/.agents/skills && cp -R generative-image-director-agent/skills/generative-image-director-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Generative Image Director Agent?

Generative Image Director Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It gets consistent, on-brief images out of image models for ads, print and social.

### Is Generative Image Director Agent a Claude skill?

Yes. Generative Image Director Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Generative Image Director Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Generative Image Director Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/generative-image-director-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Generative Image Director Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Generative Image Director Agent installed?

Run `npx skills add bhaweshtibrewal/generative-image-director-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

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
cp -R generative-image-director-agent/skills/generative-image-director-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/generative-image-director-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/generative-image-director-agent/SKILL.md  the workflow (Agent Skills format)
AGENTS.md                         the same workflow for other agents
skills/generative-image-director-agent/references/   prompt anatomy, consent and rights, layer hand-off
skills/generative-image-director-agent/scripts/prompt_lint.py   image prompt lint
tests/                            plain-assert tests (python3 tests/run_all.py)
skills/generative-image-director-agent/references/   prompt anatomy, consent and rights, layer hand-off
skills/generative-image-director-agent/scripts/prompt_lint.py   image prompt lint
tests/                            plain-assert tests (python3 tests/run_all.py)
skills/generative-image-director-agent/references/   prompt anatomy, consent and rights, layer hand-off
skills/generative-image-director-agent/scripts/prompt_lint.py   image prompt lint
tests/                            plain-assert tests (python3 tests/run_all.py)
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
