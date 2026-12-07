# Claude Code Marketplace Repository

This repo is a Claude Code plugin marketplace. It follows the marketplace spec
used by Claude Code's built-in plugin system.

## Repository Structure

```
.claude-plugin/
    marketplace.json          # Marketplace registry — lists all plugins
<plugin-name>/
    .claude-plugin/
        plugin.json             # Plugin metadata
    skills/<skill-name>/
        SKILL.md                # Skill definitions
    commands/
        <command-name>.md       # Slash commands
    agents/
        <agent-name>.md         # Agent definitions
    .mcp.json                 # MCP server config (if needed)
```

## Key Rules

- **marketplace.json** is the source of truth. Every plugin must be registered
  in `.claude-plugin/marketplace.json` under the `plugins` array.
- **Plugin directories** live at the repo root (not nested in subdirectories).
- **plugin.json** in each plugin's `.claude-plugin/` directory must include:
  `name`, `version`, `description`, and `author`.
- **Source paths** in marketplace.json are relative, e.g.
  `"source": "./<plugin-name>"`.

## Adding a New Plugin

1. Create a directory at the repo root named after the plugin.
2. Add `.claude-plugin/plugin.json` with metadata.
3. Add skills, commands, agents, or MCP config as needed.
4. Register the plugin in `.claude-plugin/marketplace.json`:

   ```json
   {
     "name": "plugin-name",
     "source": "./plugin-name",
     "description": "What the plugin does",
     "version": "0.0.0",
     "author": {
       "name": "Ben Everly"
     },
     "category": "development"
   }
   ```

5. Register the plugin with release-please (see "Releases"):
   - in `release-please-config.json`, add a package keyed by the plugin's
     directory, copying an existing entry and replacing the plugin name in
     `component` and in the `marketplace.json` `jsonpath`;
   - in `.release-please-manifest.json`, add the directory with `"0.0.0"`.

6. Update the "Available Plugins" section in README.md.

## Releases

Plugins are released by release-please, which derives each plugin's version bump
from the Conventional Commits that touched its directory since its last
`<plugin>-v<version>` tag. You should NEVER manually edit plugin versions except
to set the initial version, which should always be `0.0.0`.

On every push to `main`, release-please opens or updates one release PR that
bumps each changed plugin's `plugin.json`, its `marketplace.json` entry, its
`CHANGELOG.md`, and `.release-please-manifest.json`. Merging that PR tags each
plugin and creates its GitHub release. Nothing else pushes to `main`.

**Every plugin MUST be registered in both `release-please-config.json` and
`.release-please-manifest.json`.** A plugin missing from the config never
releases. When adding a plugin, verify both entries exist before merging.

**Pull requests are squash-merged, so the PR title becomes the commit message
release-please reads.** A non-conventional title (e.g. "Add new plugin") is
ignored, so the change never triggers a release. The `PR Title` check rejects
such titles. PR titles MUST follow
[Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` / `feat(scope):` — new capability → **minor**
- `fix:` — bug fix → **patch**
- `feat!:` or a `BREAKING CHANGE:` footer — breaking change → **major**
- `docs:`, `chore:`, `style:`, `refactor:`, `ci:`, `test:`, `build:` — no
  release on their own

The Format and Release workflows act as the `ben-everly-bot` GitHub App
(`BOT_CLIENT_ID` variable, `BOT_PRIVATE_KEY` secret), because pushes and PRs
made with `GITHUB_TOKEN` start no workflows and so would never get their
required checks.

## Categories

Use one of: `development`, `productivity`, `security`, `testing`, `learning`,
`design`, `database`, `monitoring`, `deployment`.
