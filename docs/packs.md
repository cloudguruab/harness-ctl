# Packs

A pack is a project you work in. It is not a template, and it is not a folder in this repo.

## Register a project

```bash
harness-ctl packs add /path/to/your-project
harness-ctl packs list
harness-ctl packs remove your-project
```

The registry file is `.harness/packs.json`. Git ignores it. A clone starts with an empty registry.

`harness-ctl packs validate` checks that each registered path is still a directory.

## What not to put here

- Do not copy a project into harness-ctl.
- Do not add a Make target that creates a project.
- Do not replace the GitHub "start from a template" control. A Django starter, or any other starter, stays in its own gist or repository.

After you create a project, register the checkout. The harness then knows where you work. The project keeps its own history.

## Sandbox, later

A sandbox limits what an OpenCode session can read, write, and reach on the network. That is a later step. It is not a pack.

Do not use an OpenStack development stack for this. That stack builds a cloud lab. It does not wrap an agent.

`nono` fits the job. It sandboxes the OpenCode process with a local policy. It is not a dependency yet. Add it when the sandbox step starts. Until then, `duck` mode is the local limit: the agent reads and explains, and it does not edit files.

Do not add a local image registry for this step. A registry stores container images. It does not decide what an agent may touch. Add a registry only if a later step must publish pack images.
