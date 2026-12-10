<h1 align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="logo-dark.png"><img src="logo.png" alt="OniCode Skillz" width="560"></picture></h1>

<p align="center">A modular command system for Claude Code. Build a codebase handbook or restyle your repository README with one command.</p>

## <img src="examples/onicode/modernreadme-assets/install.svg" width="24" height="24" alt=""> Install

OniCode is one folder named `onicode`. Installing it means copying that folder into a `.claude/skills` directory, which is where Claude Code looks for skills.

**1. Download this repository**

~~~sh
git clone https://github.com/onipixel/onicodeskillz.git
~~~

**2. Copy the `onicode` folder into your skills directory**

macOS and Linux:

~~~sh
mkdir -p ~/.claude/skills && cp -r onicodeskillz/.claude/skills/onicode ~/.claude/skills/
~~~

Windows (PowerShell):

~~~powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null; Copy-Item -Recurse -Force onicodeskillz\.claude\skills\onicode "$HOME\.claude\skills\"
~~~

This makes OniCode available in every project. To add it to a single project instead, copy the same `onicode` folder into `.claude/skills/` inside that project, and commit it there to share the commands with your team.

**3. Check it works**

Start Claude Code and run `/onicode`. It replies with the list of available actions.

## <img src="examples/onicode/modernreadme-assets/terminal.svg" width="24" height="24" alt=""> Build the docs

Open Claude Code in the project and run the command below. OniBuild Docs scans the working tree, traces a real workflow, and refreshes the root README and seven linked guides in docs/codebase/. The inventory uses Python 3 when available.

~~~text
/onicode createdocs
~~~

## <img src="examples/onicode/modernreadme-assets/guide.svg" width="24" height="24" alt=""> Style the README

Modern README gives the repository page a light and dark editorial cover, section icons, and a clearer reading order. It also creates a standalone HTML edition with the same content. See the [example README](examples/onicode/README.md) and its [HTML edition](examples/onicode/modernreadme.html).

~~~text
/onicode modernreadme
~~~

## <img src="examples/onicode/modernreadme-assets/modules.svg" width="24" height="24" alt=""> Add an action

Create modules/release-notes/workflow.md inside the onicode directory. Add the following entry alongside the existing entries in actions.json. The load array lists local modules in execution order. Once registered, invoke /onicode releasenotes.

~~~text
"releasenotes": {
  "description": "Draft release notes from changes.",
  "load": ["modules/release-notes/workflow.md"]
}
~~~
