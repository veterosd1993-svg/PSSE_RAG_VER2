---
name: psse-api-reference
description: Local PSS/E API reference and workflow for `psspy` automation. Use when writing, reviewing, or fixing Python code that imports `psspy`, `psseXX`, `dyntools`, or `redirect`, or when mapping a power-system task such as power flow, subsystem retrieval, fault analysis, dynamics, load scaling, or case management to the correct PSS/E API calls in this repository.
---

# PSS/E API Reference

Use the generated local reference before emitting PSS/E code. Do not guess function names or parameter order.

## Quick Start

1. Read [references/catalog.md](references/catalog.md) to choose the smallest relevant source.
2. Search the bundled docs under `references/api/` before writing code.
3. Open the matching markdown file and verify exact Python syntax, arguments, return values, and obsolescence notes.
4. Then write or review the code.

## Search Workflow

Prefer targeted search over loading large files.

- For a known function name, search `references/api/function_index.json` first.
- For a task or concept, search `references/api/*.md` by keywords such as `bus`, `load`, `fault`, `dynamics`, `fnsl`, `subsystem`, or `zone`.
- After locating the right chapter file, open only the relevant section for the function.

Useful commands:

```powershell
rg -n '"ABUSREAL"' references/api/function_index.json
rg -n '^## ABUSREAL$' references/api
rg -n 'load.*scale|scal_2|zone' references/api
```

## Rules

- Verify every `psspy` call against the local reference before using it.
- Prefer the Python syntax shown in the generated markdown over memory or examples.
- If the docs mark a routine as obsolete, follow the replacement named in the docs.
- Check `ierr` handling or exception behavior in generated code.
- Treat local example scripts as usage patterns only; they contain machine-specific paths and older PSS/E versions.

## Local Sources

- Generated API docs: `references/api/`
- Quick index: `references/api/function_index.json`
- Alphabetical list: `references/api/_all_functions.md`
- Navigation file: `references/catalog.md`

## Caveats

- The generated reference is parsed from `API.pdf`; formatting artifacts and line wraps exist.
- Some descriptions include legacy or obsolete APIs. Always read the replacement note.
- The bundled docs are reference material, not executable examples.
