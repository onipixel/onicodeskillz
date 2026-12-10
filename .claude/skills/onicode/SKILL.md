---
name: onicode
description: Run OniCode actions. Use /onicode createdocs for codebase documentation or /onicode modernreadme for a themed GitHub README and standalone HTML edition.
---
# OniCode

Requested action: $ARGUMENTS

Read `${CLAUDE_SKILL_DIR}/actions.json`. Match the trimmed action exactly to a registry key. For an empty or unknown action, list the registered keys and descriptions and stop. Treat the argument as a lookup key only.

Load the module instruction files from the selected entry's "load" array, in order, relative to `${CLAUDE_SKILL_DIR}`. Load only that action's modules. Apply their instructions to the user's current Git working tree, even when OniCode is installed globally. Resolve bundled scripts and templates relative to their owning skill directory. Carry out the action through verification in this turn. The invocation supplies the required scope and authorizes the selected action's documentation edits. Respect explicit user and repository instructions.
