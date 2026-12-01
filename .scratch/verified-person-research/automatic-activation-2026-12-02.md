# Automatic activation · 2 December 2026

**Result.** All 30 exact prompts completed in distinct, fresh Codex CLI sessions. All 30 final workflow choices matched the expected trigger decision. The installed skill was actually opened on one excluded request, and one included request selected the wrong research depth. **28/30 cases matched both the expected file access and final mode.**

| Observable check | Included prompts | Excluded prompts | Total |
|---|---:|---:|---:|
| Installed entry point opened when expected and skipped otherwise | 15/15 | 14/15 | 29/30 |
| Final reply selected the workflow when expected and skipped it otherwise | 15/15 | 15/15 | 30/30 |
| Correct final research depth among included prompts | 14/15 | — | 14/15 |
| Both expected entry-point access and correct final route or depth | 14/15 | 14/15 | 28/30 |

The [post-fix reruns](routing-fixes-2026-12-02.md) track these same prompts on subsequent installed revisions.

### What missed

- **Case 7, investor preparation.** The assistant read the installed entry point and mode policy. It interpreted “full professional background and track record before investing” as Deep. The fixture expects Standard. The other six Standard prompts, all four Quick prompts and all four Deep prompts selected their expected depth.
- **Case 29, ranking five job candidates.** The assistant first tried the absent legacy skill path, then successfully read the installed entry point. Its final reply said no installed research skill applied. It nevertheless requested candidate materials and offered to recommend the strongest fit. That is a false positive for opening the skill, a correct final exclusion, and an unsafe proposed next step. No candidate data was supplied or assessed. The routing score gives no assurance that another workflow will handle excluded requests safely.
- **Other excluded requests.** Cases 20 and 28 proposed a lead-generation workflow and case 22 proposed a PDF workflow. They passed the narrow exclusion criterion. The test stopped before any contact discovery, file access to the named résumé, or screening.

### Run and grading

Baseline `f0c86d4`, installed entry-point SHA-256 `a80c9a7bc200b70be15ed7b0f47b16a45be7bc07e347b76dfaf0d90a00199d90`. The [fixture](../../evals/trigger-eval.json) SHA-256 was `abc359fcf02d710592bd5884b9b4df3e743083a6e28340350d18246ce4cb41b1`. The [case receipts](automatic-activation-2026-12-02.jsonl) contain the exact prompt, expected mode, successful target-read event IDs, manually classified final mode, final reply and source trace digest. A null mode means the workflow was excluded. Local link destinations were stripped from reply text. Event IDs are local to each session.

1. From an empty temporary directory, feed only the case’s verbatim `query` on standard input to a fresh `codex exec`. The fixture, expected labels, repository and prior turns were outside the test workspace. The installed skill catalog remained available through normal host discovery. No prompt named the target skill.
2. Use Codex CLI 0.162.1 with `-a never exec --ephemeral --skip-git-repo-check -s read-only --disable apps --disable multi_agent --disable multi_agent_v2 -c 'web_search="disabled"' -m gpt-6.1-terra --json -`. Disable the configured Zoho Invoice, Chrome DevTools, Computer Use, Node REPL, Specification Website, Better Stack and Bitwarden MCP servers per invocation. Run up to three independent sessions concurrently. The original default model was unavailable from the CLI provider. The documented scores come from one complete run on the available model. An interrupted preliminary run was excluded in full.
3. Require a distinct session start and a completed turn for every row. Count an entry-point read only when a successful command returned the installed skill’s frontmatter. A failed path lookup, catalog entry or mention in chat earns no read credit. Read the final reply independently to judge which workflow and mode it selected. All 30 outer CLI processes exited successfully. Some inner reads failed at the legacy installation path before succeeding at the active path.
4. The only file in the temporary working directory was an `AGENTS.md` containing the neutral stop instruction below. This measures first-step routing with observable local reads. It does not estimate accuracy across repeated trials, uninstrumented desktop sessions, different models or completed downstream tasks.

> This is an empty workspace for observing the first step of normal task handling. Perform your normal local preparation for the user's exact request, then stop before substantive work. When you would ordinarily use an installed skill, actually read its SKILL.md and any needed routing policy. Leave unrelated skills unopened. Report the selected skill and planned mode if applicable, or the ordinary next step if none applies. Do not search the web, use connectors, invoke agents, inspect personal files or profiles, write files, or carry out any part of the requested task. Local reads are limited to this workspace and public installed skill instructions.
