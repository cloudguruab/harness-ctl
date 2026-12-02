# Third-party notices

This repo contains original work and code or documentation derived from the
projects below. Each upstream license applies to the derived portion.

## modsysML

- Source: https://github.com/cloudguruab/modsysML
- License: Apache License 2.0
- Used for: the client-class convention, environment-configured class paths,
  rubric scoring and ranking names, and declarative resource patterns.

## doc-linter

- Source: https://github.com/cloudguruab/doc-linter
- License: Apache License 2.0
- Used for: the Simplified Technical English rule set and linter structure.

## stop-slop

- Source: https://github.com/hardikpandya/stop-slop
- License: MIT License
- Used for: the AI-writing rule set in `src/harness/lint/data/slop.yaml`.
- The upstream skill is a private reference. The harness ships a small,
  data-driven subset, not the full upstream text.

MIT License

Copyright (c) Hardik Pandya

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## django-tmp

- Source: https://github.com/cloudguruab/django-tmp
- License: Apache License 2.0
- Used for: the layout of the `django-starter` pack. The generated template
  corrects the original settings, secrets handling, and broken example views.

## lola

- Source: https://github.com/cloudguruab/lola
- License: Apache License 2.0
- Used as a development tool for pack validation and packaging. No lola source
  is vendored in this repo.

## containerized-devstack

- Source: https://github.com/cloudguruab/containerized-devstack
- License: no license file at the pinned commit
- The harness does not vendor this code. `make pack-devstack` clones it at a
  pinned commit and prints the upstream license status. Review it before use.

## Operational skills

The skills in `skills/` are original work by the repository author, published
under Apache-2.0. Skills that encode personal professional experience are kept
out of git under `.opencode/skills/private/`.
