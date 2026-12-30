<p align="center"><img src="images/banner-en.png" alt="HiTechCloud Skills"></p>

# HiTechCloud Skills: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

52 Agent Skills and a Claude Code plugin for HiTechCloud accounts, APIs and SDKs.

Download: [PowerPoint](hitechcloud-skills-en.pptx) · [PDF](hitechcloud-skills-en.pdf)

## Why skills instead of long prompts

| Before | With this project |
| --- | --- |
| The assistant guesses an endpoint or a parameter | Each skill documents the real calls and where to read more |
| Twenty AI tools, each with its own notes | One source, copied unchanged into every plugin |
| A helpful assistant pays an invoice too soon | Every skill says to ask before cost, damage or secrets |

## What the skills cover

<img src="images/features-en.png" alt="Account tasks; Product SDKs; AI Hub; Frameworks; Resellers; Tools">

## How a skill is used

<img src="images/flow-en.png" alt="Install → Ask → Skill loads → Tools run → You approve">

## What is in the repository

| Part | What it does |
| --- | --- |
| plugins/hitechcloud/skills | 52 skills, one folder each |
| plugins/hitechcloud/commands | Five slash commands for Claude Code |
| plugins/hitechcloud/agents | A read-only account reviewer |
| .claude-plugin/marketplace.json | The plugin marketplace |
| catalogue.json, llms.txt | Machine-readable index of repositories, packages and URLs |

## Start in Claude Code

1. Add the marketplace and install the plugin
2. Run /mcp, authenticate and pick read scopes
3. Try /hitechcloud:services
4. Elsewhere: upload a skill zip from the latest release

```bash
claude plugin marketplace add hitechcloudvn/hitechcloud-skills
claude plugin install hitechcloud@hitechcloud

# inside Claude Code
#   /mcp                               sign in
#   /hitechcloud:services
#   /hitechcloud:dns example.vn
#   /hitechcloud:domain-check example.vn
#   /hitechcloud:invoices unpaid
```

## Good to know

- **Skills are instructions.** They guide the assistant; the server and your approval enforce the limits
- **Live data needs a connection.** Without the MCP server or a token a skill can explain, not look up
- **claude.ai needs code execution.** Turn it on before uploading a skill zip

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](hitechcloud-skills-en.pdf)
