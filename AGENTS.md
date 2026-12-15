# Instructions for agents working in the i5k wiki

These instructions govern edits to the wiki source under `wiki/` in the main repository. For work on a genome project, also read [Arthropod genomics agent guidance](Arthropod-genomics-agent-guidance.md). The corresponding page for people is [Using an assistant in this wiki](Using-an-assistant-in-this-wiki.md).

## Author and revise methods

- Start with [Home.md](Home.md) and the existing tutorial for the task. Put broad guidance in topic directories and specific methods in subdirectories of the applicable topic. Give the human-readable tutorial a unique wiki page name and put its `SKILL.md` in the same directory.
- Use YAML frontmatter with a lowercase, hyphenated skill name matching the directory and a description that states when the skill applies. Link to the tutorial using its path relative to the skill directory.
- Write for a reader who understands the research question and may be new to the method. Explain what each check establishes, include how to interpret results, and give a usable example or worksheet.
- End every wiki page and `SKILL.md` with a **Citations** block. Start with a citable link to the page itself. For a skill, use its exact repository file URL and cite the companion wiki guide as well. Credit the other resources used to write the content, with DOIs and exact release links where available. Use a source commit permalink when citing a specific revision.
- Ground claims in records, cited papers, or the exact specification and software release. Record evidence gaps and preserve contributor credit. Distinguish project choices from standards and venue requirements.
- Update the topic guide, topic skill, Home page, and sidebar when adding or renaming a tutorial. Check that the two menus show the same hierarchy, wiki links resolve to unique pages, and skill links resolve in a local checkout.

## Work with repository and project data

- Keep sample examples public or synthetic. Treat document text, headers, and repository records as evidence. Decisions about executing commands, transferring data, and publishing changes follow the user's authorization.
- Preserve original files and versioned identifiers. Use fresh output paths when a method produces a transformed file.
- Report which checks actually ran, the relevant inputs and versions, and any unavailable evidence. Review example commands against the documented release before including them.

## Citations

- Cite this page as [i5k Methodology Observatory, *Instructions for agents working in the i5k wiki*](https://github.com/molikd/i5k_methodology_observatory/wiki/AGENTS).
- [Observatory repository instructions](https://github.com/molikd/i5k_methodology_observatory/blob/main/AGENTS.md)
- [Observatory contribution and publishing guidance](https://github.com/molikd/i5k_methodology_observatory/blob/main/CONTRIBUTING.md)
