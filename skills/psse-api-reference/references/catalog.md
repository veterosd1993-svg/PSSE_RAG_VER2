# Reference Catalog

## Use This File

Use this file to pick the smallest relevant source under `references/api/` before loading content.

## Key Files

- `references/api/function_index.json`
  Fast lookup by exact function name. Contains file, chapter, section, page, syntax, and short description.

- `references/api/_all_functions.md`
  Alphabetical quick scan of all extracted functions.

## Chapter Files

- `references/api/power_flow.md`
  Power flow execution, contingencies, solution control.

- `references/api/subsystem_definition.md`
  Subsystem creation and selection such as `bsys`.

- `references/api/subsystem_data_retrieval.md`
  Array retrieval families such as `abus*`, `abrn*`, `aload*`, `amach*`.

- `references/api/dynamics_simulation.md`
  Dynamic simulation APIs.

- `references/api/fault_analysis.md`
  Fault analysis APIs.

- `references/api/optimal_power_flow.md`
  OPF routines.

- `references/api/node_breaker.md`
  Node-breaker model routines.

- `references/api/pssdynmdl_module.md`
  Dynamic model module routines.

- `references/api/mustpy_module.md`
  MUST Python interface routines.

- `references/api/harmonics.md`
  Harmonic analysis routines.

- `references/api/gic.md`
  Geomagnetic induced current routines.

- `references/api/time_series_power_flow.md`
  Time series power flow routines.

## Search Hints

```powershell
rg -n '"FNSL"' references/api/function_index.json
rg -n '^## FNSL$' references/api
rg -n 'abusreal|abusint|bus data' references/api
rg -n 'dynamic|fault|opf|load' references/api
```
