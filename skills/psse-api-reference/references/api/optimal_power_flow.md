# Chapter 3. Optimal Power Flow

Total functions: 150

---

## ADD_DETAILS_TO_OPF_LOG

**Python syntax**: `ierr = add_details_to_opf_log(ival)`

3.1. Optimal Power Flow Operation
Use this API to specify or return the value of the OPF solution option to add details of the sensitivity values
and Lagrange multipliers to the OPF Output Log file.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_ADD_DETAILS_TO_OPF_LOG  IVAL
Python command syntax:
ierr = add_details_to_opf_log(ival)
ierr, ival = add_details_to_opf_log()
Fortran command syntax:
CALL ADD_DETAILS_TO_OPF_LOG(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to append the OPF log file with information on
sensitivity values and Lagrange multipliers (input; input if Batch com-
mand or for Python if specified as an argument, or for FORTRAN if
IOCODE is 0; else output, 0 by default).
IVAL = 0
do not print additional details in log file.
IVAL = 1
print additional details.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to the value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## APPLY_ALTERNATE_STEP_SIZE

**Python syntax**: `ierr = apply_alternate_step_size(ival)`

Use this API to specify or return the value of the OPF solution option for applying an alternate lambda mis-
match step size. This option works in conjunction with the OPF_BARRIER_STEP_LENGTH option setting
(Section 3.1.25), which specifies the alternate barrier step length value.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_APPLY_ALTERNATE_STEP_SIZE   IVAL
Python command syntax:
ierr = apply_alternate_step_size(ival)
ierr, ival = apply_alternate_step_size()
Fortran command syntax:
CALL APPLY_ALTERNATE_STEP_SIZE(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to limit the step size taken during the OPF solution
(input; if Batch command, or for Python if specified as an argument,
or for Fortran if IOCODE is 0, then input of 0 by default; else output).
IVAL = 0
do not limit the step size.
IVAL = 1
limit the step size.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## APPLY_AUTOMATIC_SCALING

**Python syntax**: `ierr = apply_automatic_scaling(ival)`

Use this API to specify or return the value of the OPF solution option to apply automatic scaling of the ob-
jective coefficients and derivatives to improve convergence of the OPF solution.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_APPLY_AUTOMATIC_SCALING   IVAL
Python command syntax:
ierr = apply_automatic_scaling(ival)
ierr, ival = apply_automatic_scaling()
Fortran command syntax:
CALL APPLY_AUTOMATIC_SCALING(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to apply automatic scaling of the objective during
the solution (input; if Batch command, or for Python if specified as
an argument, or for Fortran if IOCODE is 0, then input of 0 by default;
else output).
IVAL = 0
do not apply automatic scaling of the objec-
tive.
IVAL = 1
apply automatic scaling of the objective.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## BAD_ITER_COARSE_LIMIT

**Python syntax**: `ierr =  bad_iter_coarse_limit(ival)`

Use this API to specify or return the number of bad iterations allowed when the barrier coefficient is
greater than 0.011 (mu greater then -2) before the solution progress is terminated as being infeasible.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_BAD_ITER_COARSE_LIMIT IVAL
Python command syntax:
ierr =  bad_iter_coarse_limit(ival)
ierr, ival = bad_iter_coarse_limit()
Fortran command syntax:
CALL BAD_ITER_COARSE_LIMIT(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Bad iteration coarse limit value (input; if Batch command, or for
Python if specified as an argument, or for Fortran if IOCODE is 0, then
input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## BAD_ITER_FINE_LIMIT

**Python syntax**: `ierr =  bad_iter_fine_limit(ival)`

Use this API to specify or return the the bad iteration limit when the barrier coefficient is less than, or equal
to 0.011 (mu less than or equal to -2) before the solution progress is terminated as being infeasible.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_BAD_ITER_FINE_LIMIT IVAL
Python command syntax:
ierr =  bad_iter_fine_limit(ival)
ierr, ival = bad_iter_fine_limit()
Fortran command syntax:
CALL BAD_ITER_FINE_LIMIT(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Bad iteration fine limit value (input; if Batch command, or for Python
if specified as an argument, or for Fortran if IOCODE is 0, then input
of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## CLAMP_NONOPTIMIZED_GENS

**Python syntax**: `ierr = clamp_nonoptimized_gens(ival)`

Use this API to specify or return the value of the OPF solution option to apply the clamp equation to
non-optimized generators. The behavior of the clamp equation may be further customized through the
OPF_INITIAL_CLAMP_TOL, OPF_FINAL_CLAMP_TOL and the OPF_CLAMP_DECAY_FACTOR option settings.
For additional information on the clamp treatment of non-optimized generators, refer to Clamp Treatment
in the PSSE Program Operation Manual.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_CLAMP_NONOPTIMIZED_GENS   IVAL
Python command syntax:
ierr = clamp_nonoptimized_gens(ival)
ierr, ival = clamp_nonoptimized_gens()
Fortran command syntax:
CALL CLAMP_NONOPTIMIZED_GENS(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to apply the clamp equation to nonoptimized gen-
erators (input; if Batch command, or for Python if specified as an ar-
gument, or for Fortran if IOCODE is 0, then input of 0 by default; else
output).
IVAL = 0
do not clamp nonoptimized generators.
IVAL = 1
clamp nonoptimized generators.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## CONSTRAIN_INTERFACE_FLOWS

**Python syntax**: `ierr = constrain_interface_flows(ival)`

Use this API to specify or return the value of the OPF option to constrain interface flows. The setting of
this option affects recognition of any interface flow constraints and the behavior of the MINIMIZE_INTER-
FACE_FLOWS objective function option.
If the Constrain Interface Flows option is not enabled, the Minimize Interrface Flows objective and any in-
terface flow constraints will be ignored and not used.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_CONSTRAIN_INTERFACE_FLOWS   IVAL
Python command syntax:
ierr = constrain_interface_flows(ival)
ierr, ival = constrain_interface_flows()
Fortran command syntax:
CALL CONSTRAIN_INTERFACE_FLOWS(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the option to constrain interface flows
(input; if Batch command, or for Python if specified as an argument,
or for Fortran if IOCODE is 0, then input of 0 by default; else output).
IVAL = 0
do not constrain interface flows.
IVAL = 1
constrain interface flows.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## FINAL_OPF_BARRIER_COEFF

**Python syntax**: `ierr =  final_opf_barrier_coeff(rval)`

Use this API to specify or return the value of the final coefficient value that the barrier function is attempt-
ing to attain. It may be used in conjunction with the INITIAL_OPF_BARRIER_COEFF value.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_FINAL_OPF_BARRIER_COEFF   RVAL
Python command syntax:
ierr =  final_opf_barrier_coeff(rval)
ierr, rval = final_opf_barrier_coeff()
Fortran command syntax:
CALL FINAL_OPF_BARRIER_COEFF(RVAL, IOCODE, IERR)
Where:
Real RVAL
final barrier coefficient value (input; if Batch command, or for Python
if specified as an argument, or for Fortran if IOCODE is 0, then input
of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## IMPORT_ECDI

**Python syntax**: `ierr = import_ecdi(file)`

Use this API to import data from an Economics Dispatch Data File, as prepared for use in activity ECDI, into
the OPF working data. This function removes all existing Optimal Power Flow Generator Dispatch Data, Ac-
tive Power Dispatch Data, and Cost Curve Data, before adding new records from the ECD file.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_IMPORT_ECDI  FILE
Python command syntax:
ierr = import_ecdi(file)
Fortran command syntax:
CALL IMPORT_ECDI(FILE, IERR)
Where:
Character*260 FILE
name of the Economics Dispatch Data File (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
NEWOPF_API error occurred
IERR = 2
ECDIAPI error occurred
IERR = 3
CSTTBL_QUAD_API error occurred
IERR = 4
OPFDSP_TBL_API error occurred
IERR = 5
GENDSP_INDV_API error occurred
IERR = 6
prerequisite requirements for API are not met

---

## INITIAL_OPF_BARRIER_COEFF

**Python syntax**: `ierr =  initial_opf_barrier_coeff(rval)`

Use this API to specify or return the value of the initial OPF barrier coefficient. It may be used in conjunc-
tion with the FINAL_OPF_BARRIER_COEFF value.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_INITIAL_OPF_BARRIER_COEFF   RVAL
Python command syntax:
ierr =  initial_opf_barrier_coeff(rval)
ierr, rval = initial_opf_barrier_coeff()
Fortran command syntax:
CALL INITIAL_OPF_BARRIER_COEFF(RVAL, IOCODE, IERR)
Where:
Real RVAL
initial barrier coefficient value (input; if Batch command, or for
Python if specified as an argument, or for Fortran if IOCODE is 0, then
input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## INTERFACE_FLOW_COST_COEFF

**Python syntax**: `ierr =  interface_flow_cost_coeff(rval)`

Use this API to specify or return the value of the coefficient for the interface flow objective. This API works
in conjunction with the MINIMIZE_INTERFACE_FLOWS objective function option.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_INTERFACE_FLOW_COST_COEFF   RVAL
Python command syntax:
ierr =  interface_flow_cost_coeff(rval)
ierr, rval = interface_flow_cost_coeff()
Fortran command syntax:
CALL INTERFACE_FLOW_COST_COEFF(RVAL, IOCODE, IERR)
Where:
Real RVAL
value of the interface flow cost coefficient (input; if Batch command,
or for Python if specified as an argument, or for Fortran if IOCODE is
0, then input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## LSTO

**Python syntax**: `ierr = lsto(sid, all, opt, vrev)`

Use this API to list OPF working case data in a form suitable for data documentation.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_LSTO SID ALL OPT VREV
Python command syntax:
ierr = lsto(sid, all, opt, vrev)
Fortran command syntax:
CALL LSTONW(SID, ALL, OPT, VREV, IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Integer OPT
number corresponding to the category of OPF data that is to be tabu-
lated (input; no default allowed).
OPT = 1
case summary
OPT = 2
bus attribute data
OPT = 3
adjustable bus shunt data
OPT = 4
bus load data
OPT = 5
adjustable bus load table data
OPT = 6
generator dispatch data
OPT = 7
active power dispatch data
OPT = 8
generation reserve data
OPT = 9
generator reactive capability data
OPT = 10
adjustable branch reactance data
OPT = 11
linear cost table data
OPT = 12
quadratic cost table data
OPT = 13
polynomial and exponential cost table data
OPT = 14
period reserve constraint data
OPT = 15
branch flow constraint data
OPT = 16
interface flow constraint data
OPT = 17
linear constraint dependency data
OPT = 21
full listing
Integer VREV
option to change voltage units from the default units to the alternate
units (input; no default allowed).
VREV = 0
use default voltage units.
VREV = 1
use alternate voltage units.
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
invalid OPT value
IERR = 4
invalid VREV value
IERR = 5
prerequisite requirements for API are not met

---

## MINIMIZE_ADJ_BUS_SHUNTS

**Python syntax**: `ierr = minimize_adj_bus_shunts(ival)`

Use this API to specify or return the value of the OPF minimize adjustable bus shunts (var compensation)
objective function option.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_MINIMIZE_ADJ_BUS_SHUNTS   IVAL
Python command syntax:
ierr = minimize_adj_bus_shunts(ival)
ierr, ival = minimize_adj_bus_shunts()
Fortran command syntax:
CALL MINIMIZE_ADJ_BUS_SHUNTS(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the minimize adjustable bus shunts ob-
jective (input; if Batch command, or for Python if specified as an ar-
gument, or for Fortran if IOCODE is 0, then input of 0 by default; else
output).
IVAL = 0
do not enable the minimize adjustable bus
shunts objective.
IVAL = 1
enable the minimize adjustable bus shunts
objective.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## MINIMIZE_FUEL_COST

**Python syntax**: `ierr = minimize_fuel_cost(ival)`

Use this API to specify or return the value of the OPF minimize fuel cost objective option. The Minimize fu-
el cost objective and Minimize active power loss objective cannot be simultaneously employed due to the
competing goals.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_MINIMIZE_FUEL_COST   IVAL
Python command syntax:
ierr = minimize_fuel_cost(ival)
ierr, ival = minimize_fuel_cost()
Fortran command syntax:
CALL MINIMIZE_FUEL_COST(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the minimize fuel cost objective (input; if
Batch command, or for Python if specified as an argument, or for For-
tran if IOCODE is 0, then input of 0 by default; else output).
IVAL = 0
do not enable the minimize fuel cost objec-
tive.
IVAL = 1
enable the minimize fuel cost objective.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## MINIMIZE_INTERFACE_FLOWS

**Python syntax**: `ierr = minimize_interface_flows(ival)`

Use this API to specify or return the value of the OPF minimize interface flows objective option. Used in
conjuction with INTERFACE_FLOW_COST_COEFFICIENT. A negative coefficient value will maximize inter-
face flows.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_MINIMIZE_INTERFACE_FLOWS   IVAL
Python command syntax:
ierr = minimize_interface_flows(ival)
ierr, ival = minimize_interface_flows()
Fortran command syntax:
CALL MINIMIZE_INTERFACE_FLOWS(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the minimize interface flows objective
(input; if Batch command, or for Python if specified as an argument,
or for Fortran if IOCODE is 0, then input of 0 by default; else output).
IVAL = 0
do not enable the minimize interface flows
objective.
IVAL = 1
enable the minimize interface flows objec-
tive.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## MINIMIZE_LOAD_ADJUSTMENTS

**Python syntax**: `ierr = minimize_load_adjustments(ival)`

Use this API to specify or return the value of the OPF minimize adjustable bus load objective option.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_MINIMIZE_LOAD_ADJUSTMENTS   IVAL
Python command syntax:
ierr = minimize_load_adjustments(ival)
ierr, ival = minimize_load_adjustments()
Fortran command syntax:
CALL MINIMIZE_LOAD_ADJUSTMENTS(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the minimize adjustable bus loads objec-
tive (input; if Batch command, or for Python if specified as an argu-
ment, or for Fortran if IOCODE is 0, then input of 0 by default; else
output).
IVAL = 0
do not enable the minimize adjustable bus
loads objective.
IVAL = 1
enable the minimize adjustable bus loads ob-
jective.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## MINIMIZE_P_LOSSES

**Python syntax**: `ierr = minimize_p_losses(ival)`

Use this API to specify or return the value of the OPF minimize active power loss objective option. The Mini-
mize active power loss objective and Minimize fuel cost objective cannot be simultaneously employed due
to the competing goals
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_MINIMIZE_P_LOSSES   IVAL
Python command syntax:
ierr = minimize_p_losses(ival)
ierr, ival = minimize_p_losses()
Fortran command syntax:
CALL MINIMIZE_P_LOSSES(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the minimize active power loss objective
(input; if Batch command, or for Python if specified as an argument,
or for Fortran if IOCODE is 0, then input of 0 by default; else output).
IVAL = 0
do not enable the minimize active power loss
objective.
IVAL = 1
enable the minimize active power loss objec-
tive.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## MINIMIZE_P_SLACK

**Python syntax**: `ierr = minimize_p_slack(ival)`

Use this API to specify or return the value of the OPF minimize active power slack objective option.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_MINIMIZE_P_SLACK   IVAL
Python command syntax:
ierr = minimize_p_slack(ival)
ierr, ival = minimize_p_slack()
Fortran command syntax:
CALL MINIMIZE_P_SLACK(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the minimize active power slack objec-
tive (input; if Batch command, or for Python if specified as an argu-
ment, or for Fortran if IOCODE is 0, then input of 0 by default; else
output).
IVAL = 0
do not enable the minimize active power
slack objective.
IVAL = 1
enable the minimize active power slack objec-
tive.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## MINIMIZE_Q_LOSSES

**Python syntax**: `ierr = minimize_q_losses(ival)`

Use this API to specify or return the value of the OPF minimize reactive power loss objective option.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_MINIMIZE_Q_LOSSES   IVAL
Python command syntax:
ierr = minimize_q_losses(ival)
ierr, ival = minimize_q_losses()
Fortran command syntax:
CALL MINIMIZE_Q_LOSSES(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the minimize reactive power loss objec-
tive (input; if Batch command, or for Python if specified as an argu-
ment, or for Fortran if IOCODE is 0, then input of 0 by default; else
output).
IVAL = 0
do not enable the minimize reactive power
loss objective.
IVAL = 1
enable the minimize reactive power loss ob-
jective.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## MINIMIZE_Q_SLACK

**Python syntax**: `ierr = minimize_q_slack(ival)`

Use this API to specify or return the value of the OPF minimize reactive power slack objective option.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_MINIMIZE_Q_SLACK   IVAL
Python command syntax:
ierr = minimize_q_slack(ival)
ierr, ival = minimize_q_slack()
Fortran command syntax:
CALL MINIMIZE_Q_SLACK(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the minimize reactive power slack objec-
tive (input; if Batch command, or for Python if specified as an argu-
ment, or for Fortran if IOCODE is 0, then input of 0 by default; else
output).
IVAL = 0
do not enable the minimize reactive power
slack objective.
IVAL = 1
enable the minimize reactive power slack ob-
jective.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## MINIMIZE_REACTIVE_RESERVE

**Python syntax**: `ierr = minimize_reactive_reserve(ival)`

Use this API to specify or return the value of the OPF minimize reactive reserve objective option.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_MINIMIZE_REACTIVE_RESERVE   IVAL
Python command syntax:
ierr = minimize_reactive_reserve(ival)
ierr, ival = minimize_reactive_reserve()
Fortran command syntax:
CALL MINIMIZE_REACTIVE_RESERVE(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the minimize reactive reserves objective
(input; if Batch command, or for Python if specified as an argument,
or for Fortran if IOCODE is 0, then input of 0 by default; else output).
IVAL = 0
do not enable the minimize reactive reserves
objective.
IVAL = 1
enable the minimize reactive reserves objec-
tive.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## MINIMIZE_SERIES_COMP

**Python syntax**: `ierr = minimize_series_comp(ival)`

Use this API to specify or return the value of the OPF minimize series compensation (adjustable branch re-
actance) objective option.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_MINIMIZE_SERIES_COMP   IVAL
Python command syntax:
ierr = minimize_series_comp(ival)
ierr, ival = minimize_series_comp()
Fortran command syntax:
CALL MINIMIZE_SERIES_COMP(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the minimize series compensation ob-
jective (input; if Batch command, or for Python if specified as an ar-
gument, or for Fortran if IOCODE is 0, then input of 0 by default; else
output).
IVAL = 0
do not enable the minimize series compensa-
tion objective.
IVAL = 1
enable the minimize series compensation ob-
jective.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## NOPF

**Python syntax**: `ierr = nopf(sid, all)`

Use this API to run the Optimal Power Flow solution. Subsystems that have been specified will be opti-
mized to the objectives and tolerances specified, if a solution is achievable.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_NOPF   SID  ALL
Python command syntax:
ierr = nopf(sid, all)
Fortran command syntax:
CALL NOPF_SOLVE(SID, ALL, IERR)
Where:
Integer SID
a valid bus subsystem ID from 0 to 11. A bus subsystem must have
been previously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
error initializing OPF data
IERR = 4
generators are converted
IERR = 5
Topology error: buses exist with bus type
code and series element status inconsisten-
cies
IERR = 6
prerequisite requirements for API are not met

---

## OPEN_BUS_VOLTAGE_LIMITS

**Python syntax**: `ierr =  open_bus_voltage_limits(ival)`

Use this API to specify or return the value of the OPF solution option to automatically adjust bus voltage
limits, making them more open for initial feasibility.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPEN_BUS_VOLTAGE_LIMITS   IVAL
Python command syntax:
ierr =  open_bus_voltage_limits(ival)
ierr, ival = open_bus_voltage_limits()
Fortran command syntax:
CALL OPEN_BUS_VOLTAGE_LIMITS(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to open bus voltage limits for initial feasibility (in-
put; if Batch command, or for Python if specified as an argument, or
for Fortran if IOCODE is 0, then input of 0 by default; else output).
IVAL = 0
do not open up bus voltage limits.
IVAL = 1
open bus voltage limits for initial feasibility.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_BARRIER_STEP_LENGTH

**Python syntax**: `ierr =  opf_barrier_step_length(rval)`

Use this API to specify or return the value of the barrier function step length setting.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_BARRIER_STEP_LENGTH   RVAL
Python command syntax:
ierr =  opf_barrier_step_length(rval)
ierr, rval = opf_barrier_step_length()
Fortran command syntax:
CALL OPF_BARRIER_STEP_LENGTH(RVAL, IOCODE, IERR)
Where:
Real RVAL
value of the barrier function step length (input; if Batch command, or
for Python if specified as an argument, or for Fortran if IOCODE is 0,
then input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_CLAMP_DECAY_FACTOR

**Python syntax**: `ierr =  opf_clamp_decay_factor(rval)`

Use this API to specify or return the value of the clamp equation decay factor. This API works in con-
junction with the API option to CLAMP_NONOPTIMIZED_GENS, and is associated with the APIs for
OPF_INITIAL_CLAMP_TOL and OPF_FINAL_CLAMP_TOL.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_CLAMP_DECAY_FACTOR   RVAL
Python command syntax:
ierr =  opf_clamp_decay_factor(rval)
ierr, rval = opf_clamp_decay_factor()
Fortran command syntax:
CALL OPF_CLAMP_DECAY_FACTOR(RVAL, IOCODE, IERR)
Where:
Real RVAL
value of the clamp equation decay factor (input; if Batch command,
or for Python if specified as an argument, or for Fortran if IOCODE is
0, then input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_FINAL_CLAMP_TOL

**Python syntax**: `ierr =  opf_final_clamp_tol(rval)`

Use this API to specify or return the value of the final clamp tolerance. This API works in conjunction with
the API option to CLAMP_NONOPTIMIZED_GENS, and is associated with the APIs for OPF_INITIAL_CLAM-
P_TOL and the OPF_CLAMP_DECAY_FACTOR.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_FINAL_CLAMP_TOL   RVAL
Python command syntax:
ierr =  opf_final_clamp_tol(rval)
ierr, rval = opf_final_clamp_tol()
Fortran command syntax:
CALL OPF_FINAL_CLAMP_TOL(RVAL, IOCODE, IERR)
Where:
Real RVAL
value of the final clamp tolerance (input; if Batch command, or for
Python if specified as an argument, or for Fortran if IOCODE is 0, then
input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_FIXED_VOLTAGE_PENALTY

**Python syntax**: `ierr =  opf_fixed_voltage_penalty(rval)`

Use this API to specify or return the value of the penalty for fixed voltage excursions.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_FIXED_VOLTAGE_PENALTY   RVAL
Python command syntax:
ierr =  opf_fixed_voltage_penalty(rval)
ierr, rval = opf_fixed_voltage_penalty()
Fortran command syntax:
CALL OPF_FIXED_VOLTAGE_PENALTY(RVAL, IOCODE, IERR)
Where:
Real RVAL
value of the penalty for fixed voltage excursions (input; if Batch com-
mand, or for Python if specified as an argument, or for Fortran if
IOCODE is 0, then input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_FIX_ALL_GENERATORS

**Python syntax**: `ierr = opf_fix_all_generators(ival)`

Use this API to specify or return the value of the OPF option to treat all generators as nonoptimized (fixed).
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_FIX_ALL_GENERATORS   IVAL
Python command syntax:
ierr = opf_fix_all_generators(ival)
ierr, ival = opf_fix_all_generators()
Fortran command syntax:
CALL OPF_FIX_ALL_GENERATORS(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the option to treat all generators as
nonoptimized and fix their settings (input; if Batch command, or for
Python if specified as an argument, or for Fortran if IOCODE is 0, then
input of 0 by default; else output).
IVAL = 0
do not treat all generators as nonoptimized.
IVAL = 1
treat all generators as nonoptimized.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_FIX_PHASE_SHIFTERS

**Python syntax**: `ierr = opf_fix_phase_shifters(ival)`

Use this API to specify or return the value of the OPF option to fix transformer phase shift angle settings.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_FIX_PHASE_SHIFTERS   IVAL
Python command syntax:
ierr = opf_fix_phase_shifters(ival)
ierr, ival = opf_fix_phase_shifters()
Fortran command syntax:
CALL OPF_FIX_PHASE_SHIFTERS(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the option to fix transformer phase shift
angles (input; if Batch command, or for Python if specified as an ar-
gument, or for Fortran if IOCODE is 0, then input of 0 by default; else
output).
IVAL = 0
do not fix transformer phase shift angle set-
tings.
IVAL = 1
fix transformer phase shift angle settings.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_FIX_SWITCHED_SHUNTS

**Python syntax**: `ierr = opf_fix_switched_shunts(ival)`

Use this API to specify or return the value of the OPF option to fix switched shunt settings.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_FIX_SWITCHED_SHUNTS   IVAL
Python command syntax:
ierr = opf_fix_switched_shunts(ival)
ierr, ival = opf_fix_switched_shunts()
Fortran command syntax:
CALL OPF_FIX_SWITCHED_SHUNTS(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the option to fix switched shunt settings
(input; if Batch command, or for Python if specified as an argument,
or for Fortran if IOCODE is 0, then input of 0 by default; else output).
IVAL = 0
do not fix switched shunt settings.
IVAL = 1
fix switched shunt settings.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_FIX_TAP_RATIOS

**Python syntax**: `ierr = opf_fix_tap_ratios(ival)`

Use this API to specify or return the value of the OPF option to fix transformer tap ratio settings.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_FIX_TAP_RATIOS   IVAL
Python command syntax:
ierr = opf_fix_tap_ratios(ival)
ierr, ival = opf_fix_tap_ratios()
Fortran command syntax:
CALL OPF_FIX_TAP_RATIOS(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the option to fix transformer tap ratio
settings (input; if Batch command, or for Python if specified as an ar-
gument, or for Fortran if IOCODE is 0, then input of 0 by default; else
output).
IVAL = 0
do not fix transformer tap ratio settings.
IVAL = 1
fix transformer tap ratio settings.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_INITIAL_CLAMP_TOL

**Python syntax**: `ierr =  opf_initial_clamp_tol(rval)`

Use this API to specify or return the value of the initial clamp tolerance. This API works in conjunction with
the API option to CLAMP_NONOPTIMIZED_GENS, and is associated with the APIs for OPF_FINAL_CLAM-
P_TOL and the OPF_CLAMP_DECAY_FACTOR.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_INITIAL_CLAMP_TOL   RVAL
Python command syntax:
ierr =  opf_initial_clamp_tol(rval)
ierr, rval = opf_initial_clamp_tol()
Fortran command syntax:
CALL OPF_INITIAL_CLAMP_TOL(RVAL, IOCODE, IERR)
Where:
Real RVAL
value of the initial clamp tolerance (input; if Batch command, or for
Python if specified as an argument, or for Fortran if IOCODE is 0, then
input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_INTERIOR_SHIFT_FACTOR

**Python syntax**: `ierr =  opf_interior_shift_factor(rval)`

Use this API to specify or return the value of the interior shift factor multiplier. This value indicates by how
much a variable should be moved "more interior" of the upper and lower limits.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_OPF_INTERIOR_SHIFT_FACTOR   RVAL
Python command syntax:
ierr =  opf_interior_shift_factor(rval)
ierr, rval = opf_interior_shift_factor()
Fortran command syntax:
CALL OPF_INTERIOR_SHIFT_FACTOR(RVAL, IOCODE, IERR)
Where:
Real RVAL
interior shift factor multiplier value (input; if Batch command, or for
Python if specified as an argument, or for Fortran if IOCODE is 0, then
input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_LAMBDA_TOLERANCE

**Python syntax**: `ierr =  opf_lambda_tolerance(rval)`

Use this API to specify or return the value of the Lagrange multiplier blow-up tolerance during an optimal
power flow solution.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_LAMBDA_TOLERANCE   RVAL
Python command syntax:
ierr =  opf_lambda_tolerance(rval)
ierr, rval = opf_lambda_tolerance()
Fortran command syntax:
CALL OPF_LAMBDA_TOLERANCE(RVAL, IOCODE, IERR)
Where:
Real RVAL
lambda tolerance value (input; if Batch command, or for Python if
specified as an argument, or for Fortran if IOCODE is 0, then input of
0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_LF_CONTROL_PENALTY

**Python syntax**: `ierr =  opf_lf_control_penalty(rval)`

Use this API to specify or return the value of the quadratic penalty for loadflow controls. This penalty is ap-
plied to optimized loadflow control variable excursions from their initial condition, in $/pu.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_LF_CONTROL_PENALTY   RVAL
Python command syntax:
ierr =  opf_lf_control_penalty(rval)
ierr, rval = opf_lf_control_penalty()
Fortran command syntax:
CALL OPF_LF_CONTROL_PENALTY(RVAL, IOCODE, IERR)
Where:
Real RVAL
value of the quadratic penalty for loadflow controls (input; if Batch
command, or for Python if specified as an argument, or for Fortran if
IOCODE is 0, then input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_MAX_TAP_RATIO_STEP

**Python syntax**: `ierr =  opf_max_tap_ratio_step(rval)`

Use this API to specify or return the value of the maximum transformer tap ratio step.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_MAX_TAP_RATIO_STEP   RVAL
Python command syntax:
ierr =  opf_max_tap_ratio_step(rval)
ierr, rval = opf_max_tap_ratio_step()
Fortran command syntax:
CALL OPF_MAX_TAP_RATIO_STEP(RVAL, IOCODE, IERR)
Where:
Real RVAL
maximum tap ratio step value (input; if Batch command, or for
Python if specified as an argument, or for Fortran if IOCODE is 0, then
input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_MIN_TAP_RATIO_STEP

**Python syntax**: `ierr =  opf_min_tap_ratio_step(rval)`

Use this API to set or return the value of the minimum transformer tap ratio step.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_MIN_TAP_RATIO_STEP   RVAL
Python command syntax:
ierr =  opf_min_tap_ratio_step(rval)
ierr, rval = opf_min_tap_ratio_step()
Fortran command syntax:
CALL OPF_MIN_TAP_RATIO_STEP(RVAL, IOCODE, IERR)
Where:
Real RVAL
minimum tap ratio step value (input; if Batch command, or for
Python if specified as an argument, or for Fortran if IOCODE is 0, then
input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_REGULATE_AREA_INT

**Python syntax**: `ierr = opf_regulate_area_int(ival)`

Use this API to set or return the value of the OPF option to regulate area interchange.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_REGULATE_AREA_INT   IVAL
Python command syntax:
ierr = opf_regulate_area_int(ival)
ierr, ival = opf_regulate_area_int()
Fortran command syntax:
CALL OPF_REGULATE_AREA_INT(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to enable the option to regulate area interchange
(input; if Batch command, or for Python if specified as an argument,
or for Fortran if IOCODE is 0, then input of 0 by default; else output).
IVAL = 0
do not regulate area interchange.
IVAL = 1
regulate area interchange.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_ROUND_SWITCHED_SHUNTS

**Python syntax**: `ierr = opf_round_switched_shunts(ival)`

Use this API to set or return the value of the OPF solution option to discretize switched shunts.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_ROUND_SWITCHED_SHUNTS   IVAL
Python command syntax:
ierr = opf_round_switched_shunts(ival)
ierr, ival = opf_round_switched_shunts()
Fortran command syntax:
CALL OPF_ROUND_SWITCHED_SHUNTS(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to discretize switched shunt settings after initial
solution. (input; if Batch command, or for Python if specified as an
argument, or for Fortran if IOCODE is 0, then input of 0 by default;
else output).
IVAL = 0
do not discretize switched shunt settings.
IVAL = 1
discretize switched shunt settings.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_ROUND_TAP_RATIOS

**Python syntax**: `ierr = opf_round_tap_ratios(ival)`

Use this API to set or return the value of the OPF solution option to round transformer tap ratio settings.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_ROUND_TAP_RATIOS   IVAL
Python command syntax:
ierr = opf_round_tap_ratios(ival)
ierr, ival = opf_round_tap_ratios()
Fortran command syntax:
CALL OPF_ROUND_TAP_RATIOS(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to round transformer tap ratio settings (input; if
Batch command, or for Python if specified as an argument, or for For-
tran if IOCODE is 0, then input of 0 by default; else output).
IVAL = 0
do not round transformer tap ratio settings.
IVAL = 1
round transformer tap ratio settings.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_SCALE_QGEN_LIMITS

**Python syntax**: `ierr = opf_scale_qgen_limits(ival)`

Use this API to set or return the value of the OPF option to scale reactive generation limits in the clamped
constraint equation.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_SCALE_QGEN_LIMITS   IVAL
Python command syntax:
ierr = opf_scale_qgen_limits(ival)
ierr, ival = opf_scale_qgen_limits()
Fortran command syntax:
CALL OPF_SCALE_QGEN_LIMITS(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to scale reactive generation limits in the clamp
equation (input; if Batch command, or for Python if specified as an
argument, or for Fortran if IOCODE is 0, then input of 0 by default;
else output).
IVAL = 0
do not scale reactive generation limits.
IVAL = 1
scale reactive generation limits.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_STEP_LENGTH_TOLERANCE

**Python syntax**: `ierr =  opf_step_length_tolerance(rval)`

Use this API to set or return the value of the OPF minimum barrier step length tolerance.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_STEP_LENGTH_TOLERANCE   RVAL
Python command syntax:
ierr =  opf_step_length_tolerance(rval)
ierr, rval = opf_step_length_tolerance()
Fortran command syntax:
CALL OPF_STEP_LENGTH_TOLERANCE(RVAL, IOCODE, IERR)
Where:
Real RVAL
value of the minimum barrier step length tolerance (input; if Batch
command, or for Python if specified as an argument, or for Fortran if
IOCODE is 0, then input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_USE_GENERATOR_VSCHED

**Python syntax**: `ierr = opf_use_generator_vsched(ival)`

Use this API to set or return the value of the OPF option to employ the generator scheduled voltage.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPF_USE_GENERATOR_VSCHED   IVAL
Python command syntax:
ierr = opf_use_generator_vsched(ival)
ierr, ival = opf_use_generator_vsched()
Fortran command syntax:
CALL OPF_USE_GENERATOR_VSCHED(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to use generator scheduled voltage values (input;
if Batch command, or for Python if specified as an argument, or for
Fortran if IOCODE is 0, then input of 0 by default; else output).
IVAL = 0
do not use generator scheduled voltages.
IVAL = 1
use generator scheduled voltages.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## OPTO

**Python syntax**: `ierr = opto(sid, all, iary, rary, opfile, rcfile)`

Please use the individual OPF option setting API's described in this section.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPTO   SID  ALL  IARY(1) .. IARY(36)  RARY(1) .. RARY(19)  OPFILE
RCFILE
Python command syntax:
ierr = opto(sid, all, iary, rary, opfile, rcfile)
Fortran command syntax:
CALL OPTONW(SID, ALL, IARY, RARY, OPFILE, RCFILE, IERR)
Where:
Integer SID
a valid bus subsystem ID from 0 to 11. A bus subsystem must have
been previously defined (input).
Integer ALL
all buses or specified subsystem flag (input).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Integer IARY (36)
array of 36 elements specifying 36 integers, which are defined as fol-
lows(input).
IARY(1)
specifies the fuel cost objective
IARY(1) = 0
do not employ minimize fuel cost objective
IARY(1) = 1
employ the minimize fuel cost objective
IARY(2)
specifies the active power slack bus genera-
tion objective
IARY(2) = 0
do not employ minimize active power slack
bus generation objective
IARY(2) = 1
employ the minimize active power slack bus
generation objective
IARY(3)
specifies the reactive power slack generation
objective
IARY(3) = 0
do not employ the minimize reactive power
slack generation objective
IARY(3) = 1
employ the minimize reactive power slack
generation objective
IARY(4)
specifies the active power loss objective
IARY(4) = 0
do not employ the minimize active power
loss objective
IARY(4) = 1
employ the minimize active power loss ob-
jective
IARY(5)
specifies the reactive power loss objective
IARY(5) = 0
do not employ the minimize reactive power
loss objective
IARY(5) = 1
employ the minimize reactive power loss ob-
jective
IARY(6)
specifies the adjustable branch reactance
(series compensation) objective
IARY(6) = 0
do not employ the minimize adjustable
branch reactance objective
IARY(6) = 1
employ the minimize adjustable branch reac-
tance objective
IARY(7)
specifies the adjustable bus shunt (var com-
pensation) objective
IARY(7) = 0
do not employ the minimize adjustable bus
shunt objective
IARY(7) = 1
employ the minimize adjustable bus shunt
objective
IARY(8)
specifies the adjustable bus load (load shed-
ding/increase) objective
IARY(8) = 0
do not employ the adjustable bus load objec-
tive
IARY(8) = 1
employ the adjustable bus load objective
IARY(9)
specifies the interface flow objective
IARY(9) = 0
do not employ the interface flow objective
IARY(9) = 1
employ the interface flow objective
IARY(10)
specifies the reactive generation reserve ob-
jective
IARY(10) = 0
do not employ the reactive generation re-
serve objective
IARY(10) = 1
employ the reactive generation reserve ob-
jective
IARY(11)
specifies whether to apply the power flow
mismatch tolerance to the dual variable
problem
IARY(11) = 0
apply tolerance to the mismatch equation
only
IARY(11) = 1
apply tolerance to the entire equation
IARY(12)
specifies whether to apply the clamp equa-
tion to nonoptimized generators
IARY(12) = 0
do not clamp nonoptimized generators
IARY(12) = 1
clamp nonoptimized generators
IARY(13)
specifies whether to apply the clamp equa-
tion to nonoptimized transformers. (Not cur-
rently functional)
IARY(13) = 0
do not clamp nonoptimized transformers
IARY(13) = 1
clamp nonoptimized transformers
IARY(14)
specifies whether to constrain interface
flows
IARY(14) = 0
do not constrain interface flows
IARY(14) = 1
constrain interface flows
IARY(15)
specifies whether to employ automatic scal-
ing of the objective
IARY(15) = 0
do not employ automatic scaling
IARY(15) = 1
employ automatic scaling
IARY(16)
specifies whether to regulate area inter-
change
IARY(16) = 0
do not regulate area interchange
IARY(16) = 1
regulate area interchange
IARY(17)
specifies whether to fix transformer tap ratio
settings
IARY(17) = 0
do not fix transformer tap ratio settings
IARY(17) = 1
fix transformer tap ratio settings
IARY(18)
specifies whether to fix transformer phase
shift angles
IARY(18) = 0
do not fix transformer phase shift angles
IARY(18) = 1
fix transformer phase shift angles
IARY(19)
specifies whether to fix switched shunt set-
tings
IARY(19) = 0
do not fix switched shunt settings
IARY(19) = 1
fix switched shunt settings
IARY(20)
specifies whether to treat all generators as
nonoptimized
IARY(20) = 0
do not treat all generators as nonoptimized
IARY(20) = 1
treat all generators as nonoptimized
IARY(21)
specifies whether to employ the generator
scheduled voltage
IARY(21) = 0
do not employ generator scheduled voltage
IARY(21) = 1
use generator scheduled voltage
IARY(22)
specifies whether to scale reactive genera-
tion limits on clamped constraint equations
IARY(22) = 0
do not scale reactive generation limits
IARY(22) = 1
scale reactive generation limits
IARY(23)
specifies whether to round transformer tap
settings
IARY(23) = 0
do not round transformer tap settings
IARY(23) = 1
round transformer tap settings
IARY(24)
specifies whether to round switched shunt
settings
IARY(24) = 0
do not round switched shunt settings
IARY(24) = 1
round switched shunt settings
IARY(25)
specifies whether to limit the step size taken
during solution
IARY(25) = 0
do not limit the step size
IARY(25) = 1
limit the step size taken
IARY(26)
specifies whether to produce an optimization
log file
IARY(26) = 0
do not produce an optimization log file
IARY(26) = 1
produce an optimization log file
IARY(27)
specifies whether to include a detailed listing
of Lagrange multipliers in the optimization
log file. IARY(26) must be set to 1 for this to
take effect
IARY(27) = 0
do not print details
IARY(27) = 1
print Lagrange multipliers
IARY(28)
specifies whether to produce a PSSE raw data
change file. (Not currently functional)
IARY(28) = 0
do not produce an Read/Change File
IARY(28) = 1
produce an Read/Change File
IARY(29)
specifies whether to save the OPF solution
option settings to the OPF Options File,
PSSOPF.OPT
IARY(29) = 0
do not save settings
IARY(29) = 1
save settings to PSSOPF.OPT
IARY(30)
indicates whether the program should open
voltage limits to ensure an initial feasible
condition
IARY(30) = 0
do not have the program open the limits for
an initial feasible condition
IARY(30) = 1
have the program open the limits for an ini-
tial feasible condition
IARY(31)
specifies whether to impose emergency bus
voltage limits or normal bus voltage limits
IARY(31) = 0
impose normal voltage limits
IARY(31) = 1
impose emergency bus voltage limits
IARY(32)
specifies whether to impose emergency
branch flow limits or normal branch flow lim-
its
IARY(32) = 0
impose normal branch flow limits
IARY(32) = 1
impose emergency branch flow limits
IARY(33)
specifies whether to include transformer ad-
justment data in the Read/Change File (if
one is produced according to the setting of
IARY(28)). (Not currently functional)
IARY(33) = 0
do not include transformer adjustment data
IARY(33) = 1
include transformer adjustment data
IARY(34)
specifies the maximum iteration limit (corre-
sponds to ITMXN of the power flow solution
parameters)
IARY(35)
specifies the bad iteration coarse limit
IARY(36)
specifies the bad iteration fine limit
Real RARY (19)
array of 19 elements specifying which are defined as follows(input).
RARY(1)
specifies the initial barrier function coeffi-
cient
RARY(2)
specifies the final barrier function coefficient
RARY(3)
specifies the step length blow-up tolerance
RARY(4)
specifies the final clamp equation tolerance
value
RARY(5)
specifies the initial clamp equation tolerance
value
RARY(6)
specifies the clamp equation decay factor
RARY(7)
specifies the cost coefficient for the active
power loss objective
RARY(8)
specifies the cost coefficient for the reactive
power loss objective
RARY(9)
specifies the penalty value for power flow
controls
RARY(10)
specifies the cost coefficient for the interface
flow objective
RARY(11)
specifies the cost coefficient for the reactive
generation reserve objective
RARY(12)
specifies the penalty value for fixed voltage
RARY(13)
specifies the lambda (Lagrange multiplier)
blow-up tolerance
RARY(14)
specifies the minimum amount to open up
tap settings by
RARY(15)
specifies the maximum amount to open up
tap settings by
RARY(16)
specifies the amount to shift the interior
point by during solution
RARY(17)
specifies the step length taken for the barrier
method
RARY(18)
specifies the tolerance value used to deter-
mine which bus shunts get added to the
Read/Change File as switched shunts (if an
RDCH file is produced according to IARY(28)
and the minimize added vars objective is em-
ployed according to IARY(7)). (Not currently
functional)
RARY(19)
specifies the solution convergence tolerance,
in MVA (corresponds to TOLN of the power
flow solution parameters)
Character*260 OPFILE
name of the OPF Optimization Log File that will be produced if
IARY(26) is set to 1. It is a good idea to specify the filename in quotes
(input).
Character*260 RCFILE
name of the PTI Read Change Data File that will be produced if
IARY(28) is set to 1. It is a good idea to specify the filename in
quotes. (Not currently functional) (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
invalid IARY value
IERR = 4
invalid RARY value
IERR = 5
error opening OFILE
IERR = 6
prerequisite requirements for API are not met

---

## PRODUCE_OPF_LOG_FILE

**Python syntax**: `ierr = produce_opf_log_file(ival, ofile)`

Use this API to set or return the value of the OPF solution option to produce an OPF solution log file, and if
so, the name of the log file. This API can be used in conjunction with the ADD_DETAILS_TO_OPF_LOG API if
additional details of the Lagrange multipliers are desired.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PRODUCE_OPF_LOG_FILE   IVAL  OFILE
Python command syntax:
ierr = produce_opf_log_file(ival, ofile)
ierr, ival,ofile = produce_opf_log_file()
Fortran command syntax:
CALL PRODUCE_OPF_LOG_FILE(IVAL, IOCODE, OFILE, IERR)
Where:
Integer IVAL
Indicates whether to produce an OPF Optimization Log File (input; if
Batch command or for Python if specified as an argument, or for For-
tran if IOCODE is 0; else 0 by default for input).
IVAL = 0
do not produce an OPF solution log file.
IVAL = 1
produce an OPF solution log file.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Character*260 OFILE
OPF Optimization Log output filename (input; if Batch command or
for Python if specified as an argument, or for FORTRAN if IOCODE is
0; else DETAIL.DAT by default for input).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## P_LOSSES_COST_COEFF

**Python syntax**: `ierr =  p_losses_cost_coeff(rval)`

Use this API to set or return the value of the coefficient for the active power loss objective (OPF Solution
Options). This API works in conjunction with the MINIMIZE_P_LOSSES objective function option.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_P_LOSSES_COST_COEFF   RVAL
Python command syntax:
ierr =  p_losses_cost_coeff(rval)
ierr, rval = p_losses_cost_coeff()
Fortran command syntax:
CALL P_LOSSES_COST_COEFF(RVAL, IOCODE, IERR)
Where:
Real RVAL
value of the active power loss cost coefficient (input; if Batch com-
mand, or for Python if specified as an argument, or for Fortran if
IOCODE is 0, then input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## Q_LOSSES_COST_COEFF

**Python syntax**: `ierr =  q_losses_cost_coeff(rval)`

Use this API to set or return the value of the coefficient for the reactive power loss objective. This API works
in conjunction with the API option to MINIMIZE_Q_LOSSES.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_Q_LOSSES_COST_COEFF   RVAL
Python command syntax:
ierr =  q_losses_cost_coeff(rval)
ierr, rval = q_losses_cost_coeff()
Fortran command syntax:
CALL Q_LOSSES_COST_COEFF(RVAL, IOCODE, IERR)
Where:
Real RVAL
value of the reactive power loss cost coefficient (input; if Batch com-
mand, or for Python if specified as an argument, or for Fortran if
IOCODE is 0, then input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## REACTIVE_RESV_COST_COEFF

**Python syntax**: `ierr =  reactive_resv_cost_coeff(rval)`

Use this API to set or return the value of the coefficient for the reactive reserve objective. This API works in
conjunction with the API option to MINIMIZE_REACTIVE_RESERVE.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_REACTIVE_RESV_COST_COEFF   RVAL
Python command syntax:
ierr =  reactive_resv_cost_coeff(rval)
ierr, rval = reactive_resv_cost_coeff()
Fortran command syntax:
CALL REACTIVE_RESV_COST_COEFF(RVAL, IOCODE, IERR)
Where:
Real RVAL
value of the reactive reserve cost coefficient (input; if Batch com-
mand, or for Python if specified as an argument, or for Fortran if
IOCODE is 0, then input of 0 by default; else output).
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
RVAL.
IOCODE = 1
return the current value of the option setting
in RVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## ROPF

**Python syntax**: `ierr = ropf(rfile)`

Use this API to read an Optimal Power Flow Raw Data File.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_ROPF   RFILE
Python command syntax:
ierr = ropf(rfile)
Fortran command syntax:
CALL ROPFNW(RFILE, IERR)
Where:
Character*260 RFILE
Optimal Power Flow Data File name, or '1' if is coming directly from
the terminal or Response file (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
error opening file
IERR = 2
prerequisite requirements for API are not met

---

## RWOP

**Python syntax**: `ierr = rwop(sid, all, status, out, ofile)`

Use this API to replicate the OPF data contained in the working case in the form of an Optimal Power Flow
Data File.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_RWOP SID ALL STATUS(1)..STATUS(4) OUT OFILE
Python command syntax:
ierr = rwop(sid, all, status, out, ofile)
Fortran command syntax:
CALL RWOPNW(SID, ALL, STATUS, OUT, OFILE, IERR)
Where:
Integer SID
a valid bus subsystem ID from 0 to 11. A bus subsystem must have
been previously defined (input; no default allowed).
Integer ALL
all buses or specified buses subsystem flag (input; no default al-
lowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Integer STATUS (4)
array of 4 elements specifying Specifies whether to use various con-
trol options. A value of 0 means the option is not enabled. A value of
1 means the option is enabled.(input).
STATUS(1)
include isolated buses
STATUS(2)
include out-of-service branches
STATUS(3)
include subsystem data
STATUS(4)
include subsystem tie lines
Integer OUT
option selection (input; no default allowed).
OUT = 0
direct output to a data file specified by OFILE.
OUT = 1
direct output to the current report device.
Character*260 OFILE
output filename (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
invalid STATUS(n) value
IERR = 4
invalid OUT value
IERR = 5
error opening OFILE
IERR = 6
prerequisite requirements for API are not met

---

## SET_OPF_REPORT_SUBSYSTEM

**Python syntax**: `ierr = set_opf_report_subsystem(osid, all)`

Use this API to define the subsystem to be used when producing the opf output report. The records con-
tained in the report will be limited to just the equipment residing within the defined subsystem. This in-
cludes bounded and infeasible reactive power generation, regulated buses, transformer tap ratios, trans-
former phase shift angles and bounded switched shunts.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_SET_OPF_REPORT_SUBSYSTEM  OSID ALL
Python command syntax:
ierr = set_opf_report_subsystem(osid, all)
Fortran command syntax:
CALL SET_OPF_REPORT_SUBSYSTEM(OSID, ALL, IERR)
Where:
Integer OSID
Indicates the previously defined subsystem number to be used for
the opf report (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
prerequisite requirements for API are not met

---

## USE_DUAL_CRITERIA

**Python syntax**: `ierr = use_dual_criteria(ival)`

Use this API to set or return the value of the OPF solution option to apply the power flow mismatch toler-
ance to the dual variable problem.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_USE_DUAL_CRITERIA   IVAL
Python command syntax:
ierr = use_dual_criteria(ival)
ierr, ival = use_dual_criteria()
Fortran command syntax:
CALL USE_DUAL_CRITERIA(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to apply the power flow mismatch tolerance to
the dual variable problem (input; if Batch command, or for Python if
specified as an argument, or for Fortran if IOCODE is 0, then input of
0 by default; else output).
IVAL = 0
apply tolerance to the mismatch equation on-
ly.
IVAL = 1
apply tolerance to the entire equation.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## USE_EMERGENCY_FLOW_LIMITS

**Python syntax**: `ierr =  use_emergency_flow_limits(ival)`

Use this API to set or return the value of the OPF solution option to impose the emergency flow limits in-
stead of the normal flow limits.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_USE_EMERGENCY_FLOW_LIMITS   IVAL
Python command syntax:
ierr =  use_emergency_flow_limits(ival)
ierr, ival = use_emergency_flow_limits()
Fortran command syntax:
CALL USE_EMERGENCY_FLOW_LIMITS(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to use the emergency flow limits instead of the
normal bus voltage limits (input; if Batch command, or for Python if
specified as an argument, or for Fortran if IOCODE is 0, then input of
0 by default; else output).
IVAL = 0
do not impose the emergency flow limits
(normal flow limits will be imposed).
IVAL = 1
impose emergency flow limits.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## USE_EMERGENCY_VOLT_LIMITS

**Python syntax**: `ierr =  use_emergency_volt_limits(ival)`

Use this API to set or return the value of the OPF solution option to impose the emergency bus voltage lim-
its instead of the normal bus voltage limits.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_USE_EMERGENCY_VOLT_LIMITS   IVAL
Python command syntax:
ierr =  use_emergency_volt_limits(ival)
ierr, ival = use_emergency_volt_limits()
Fortran command syntax:
CALL USE_EMERGENCY_VOLT_LIMITS(IVAL, IOCODE, IERR)
Where:
Integer IVAL
Indicates whether to use the emergency bus voltage limits instead of
the normal bus voltage limits (input; if Batch command, or for Python
if specified as an argument, or for Fortran if IOCODE is 0, then input
of 0 by default; else output).
IVAL = 0
do not impose the emergency bus voltage
limits (normal voltage limits will be imposed).
IVAL = 1
impose emergency bus voltage limits.
Integer IOCODE
Indicates the operation mode of the API (no default allowed).
IOCODE = 0
set the option setting to value specified in
IVAL.
IOCODE = 1
return the current value of the option setting
in IVAL.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## WRITE_OPF_OPTIONS_FILE

**Python syntax**: `ierr =  write_opf_options_file()`

Use this API to save the PSSE OPF solution option settings to the PSSOPF.OPT file.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_WRITE_OPF_OPTIONS_FILE
Python command syntax:
ierr =  write_opf_options_file()
Fortran command syntax:
CALL WRITE_OPF_OPTIONS_FILE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met
Optimal Power Flow Operation APIs contains API routines corresponding to the operational functions of the
PSS®E OPF.

---

## NEWOPF

**Python syntax**: `ierr = newopf()`

3.2. Optimal Power Flow Data
Use this API to initialize the working case with default OPF data for all bus oriented data records. It must be
called prior to introducing any OPF data records. It has no effect if OPF data already exists in the working
case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_NEWOPF
Python command syntax:
ierr = newopf()
Fortran command syntax:
CALL NEWOPF_API(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## OPF_ADJBRX_INDV

**Python syntax**: `ierr = opf_adjbrx_indv(eibus, ejbus, cktid, intgar, realar)`

Use this API to add an individual adjustable branch reactance data record to the working case. It may also
be used to modify an existing adjustable branch reactance data record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_ADJBRX_INDV   EIBUS  EJBUS  CKTID  INTGAR(1)..INTGAR(3)
REALAR(1)..REALAR(4)
Python command syntax:
ierr = opf_adjbrx_indv(eibus, ejbus, cktid, intgar, realar)
Fortran command syntax:
CALL OPF_ADJBRX_INDV(EIBUS, EJBUS, CKTID, INTGAR, REALAR, IERR)
Where:
Integer EIBUS
from bus number (input; no default allowed).
Integer EJBUS
to bus number (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Integer INTGAR (3)
array of 3 elements specifying (input).
INTGAR(1)
cost curve type. This value is not currently
used by the program
INTGAR(1) = 1
polynomial and exponential cost curve
INTGAR(1) = 2
linear cost curve
INTGAR(1) = 3
quadratic cost curve
INTGAR(2)
adjustable branch reactance status (default
of 1 if new record, current value otherwise)
INTGAR(2) = 0
out of service
INTGAR(2) = 1
in service
INTGAR(3)
cost table cross reference number. This value
is not currently used by the program
Real REALAR (4)
array of 4 elements specifying (input).
REALAR(1)
reactance multiplier in pu (default value of
1.0 if new record, current value otherwise)
REALAR(2)
maximum reactance multiplier in pu (default
value of 1.0 if new record, current value oth-
erwise)
REALAR(3)
minimum reactance multiplier in pu (default
value of 1.0 if new record, current value oth-
erwise)
REALAR(4)
cost scale coefficient in $/pu (default value
of 1.0 if new record, current value otherwise)
Integer IERR
error code (output).
IERR = -1
non-fatal error occurred. Warning messages
are as follows: - Invalid cost curve type spec-
ified - Invalid branch reactance status speci-
fied. - Maximum branch reactance multipli-
er less than minimum multiplier - Branch re-
actance multiplier cannot be less than 0.1. -
Branch reactance multiplier cannot be set to
zero
IERR = 0
no error occurred
IERR = 1
invalid bus number
IERR = 2
specified branch does not exist
IERR = 3
branch reactance table full
IERR = 4
specified branch cannot be a transformer
IERR = 5
prerequisite requirements for API are not met

---

## OPF_ADJBRX_SUBSYS

**Python syntax**: `ierr = opf_adjbrx_subsys(sid, all, intgar, realar, useval)`

Use this API to add or modify all OPF branch reactance data records in a specified subsystem of the work-
ing case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_ADJBRX_SUBSYS   SID  ALL  INTGAR(1)..INTGAR(3)
REALAR(1)..REALAR(4)  USEVAL(1)..USEVAL(4)
Python command syntax:
ierr = opf_adjbrx_subsys(sid, all, intgar, realar, useval)
Fortran command syntax:
CALL OPF_ADJBRX_SUBSYS(SID, ALL, INTGAR, REALAR, USEVAL, IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Integer INTGAR (3)
array of 3 elements specifying (input).
INTGAR(1)
cost curve type. This value is not currently
used by the program
INTGAR(1) = 1
polynomial and exponential cost curve
INTGAR(1) = 2
linear cost curve
INTGAR(1) = 3
quadratic cost curve
INTGAR(2)
adjustable branch reactance status (default
value of 1 for new records, current values
otherwise)
INTGAR(2) = 0
out of service
INTGAR(2) = 1
in service
INTGAR(3)
cost table cross reference number. This value
is not currently used by the program
Real REALAR (4)
array of 4 elements specifying (input).
REALAR(1)
reactance multiplier in pu (default value of
1.0 for new records, current value otherwise)
REALAR(2)
maximum reactance multiplier in pu (default
value of 1.0 for new records, current value
otherwise)
REALAR(3)
minimum reactance multiplier in pu (default
value of 1.0 for new records, current value
otherwise)
REALAR(4)
cost scale coefficient in $/pu (default value
of 1.0 for new records, current value other-
wise)
Integer USEVAL (4)
array of 4 elements specifying (default treatment same as value of 0)
(input).
USEVAL(1)
indicates how the value of REALAR(1) should
be used
USEVAL(1) = 0
if the value of REALAR(1) is to be used as de-
fined
USEVAL(1) = 1
if the value of REALAR(1) is to be multiplied
by the present value of the branch reactance
multiplier
USEVAL(1) = 2
if the value of REALAR(1) is to be added to
the present value of the branch reactance
multiplier
USEVAL(2)
indicates how the value of REALAR(2) should
be used
USEVAL(2) = 0
if the value of REALAR(2) is to be used as de-
fined
USEVAL(2) = 1
if the value of REALAR(2) is to be multiplied
by the present value of the maximum branch
reactance multiplier
USEVAL(2) = 2
if the value of REALAR(2) is to be added to
the present value of the maximum branch re-
actance multiplier
USEVAL(3)
indicates how the value of REALAR(3) should
be used
USEVAL(3) = 0
if the value of REALAR(3) is to be used as de-
fined
USEVAL(3) = 1
if the value of REALAR(3) is to be multiplied
by the present value of the minimum branch
reactance multiplier
USEVAL(3) = 2
if the value of REALAR(3) is to be added to
the present value of the minimum branch re-
actance multiplier
USEVAL(4)
indicates how the value of REALAR(4) should
be used
USEVAL(4) = 0
if the value of REALAR(4) is to be used as de-
fined
USEVAL(4) = 1
if the value of REALAR(4) is to be multiplied
by the present value of the cost scale coeffi-
cient
USEVAL(4) = 2
if the value of REALAR(4) is to be added to
the present value of the cost scale coefficient
Integer IERR
error code (output).
IERR = -1
non-fatal error occurred. Warning messages
are as follows: - Invalid cost curve type spec-
ified - Invalid branch reactance status speci-
fied. - Maximum branch reactance multipli-
er less than minimum multiplier - Branch re-
actance multiplier cannot be less than 0.1. -
Branch reactance multiplier cannot be set to
zero
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
adjustable branch reactance table is full
IERR = 4
prerequisite requirements for API are not met

---

## OPF_ADJLOAD_TBL

**Python syntax**: `ierr = opf_adjload_tbl(tbl, intgar, realar)`

Use this API to add an individual adjustable bus load table record to the working case. It may also be used
to modify an existing adjustable bus load table record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_ADJLOAD_TBL   TBL  INTGAR(1)..INTGAR(3)   REALAR(1)..REALAR(7)
Python command syntax:
ierr = opf_adjload_tbl(tbl, intgar, realar)
Fortran command syntax:
CALL OPF_ADJLOAD_TBL(TBL, INTGAR, REALAR, IERR)
Where:
Integer TBL
adjustable bus load table number (input; no default allowed).
Integer INTGAR (3)
array of 3 elements specifying (input).
INTGAR(1)
cost curve type. This value is not currently
used by the program
INTGAR(1) = 1
polynomial and exponential cost curve
INTGAR(1) = 2
linear cost curve
INTGAR(1) = 3
quadratic cost curve
INTGAR(2)
adjustable bus load status (default of 1 if
new record, current value otherwise)
INTGAR(2) = 0
out of service
INTGAR(2) = 1
in service
INTGAR(3)
cost table cross reference number. This value
is not currently used by the program
Real REALAR (7)
array of 7 elements specifying (input).
REALAR(1)
load multiplier (default value of 1.0 if new
record, current value otherwise)
REALAR(2)
maximum load multiplier (default value of
1.0 if new record, current value otherwise)
REALAR(3)
minimum load multiplier (default value of
1.0 if new record, current value otherwise)
REALAR(4)
load ratio multiplier. This value is not current-
ly used by the program
REALAR(5)
maximum load ratio multiplier. This value is
not currently used by the program
REALAR(6)
minimum load ratio multiplier. This value is
not currently used by the program
REALAR(7)
load cost scale coefficient (default value of
1.0 if new record, current value otherwise)
Integer IERR
error code (output).
IERR = -1
non-fatal error occurred. Warning messages
are as follows: - invalid cost curve type speci-
fied - invalid load table status specified - Max-
imum load multiplier less than 0.0 - Minimum
load multiplier less than 0.0 - maximum load
multiplier less than minimum load multiplier -
maximum load ratio multiplier less than mini-
mum load ratio multiplier
IERR = 0
no error occurred
IERR = 1
adjustable bus load table is full
IERR = 2
prerequisite requirements for API are not met

---

## OPF_ADJVAR_INDV

**Python syntax**: `ierr = opf_adjvar_indv(eibus, shntid, intgar, realar)`

This API routine is obsolete. It has been replaced by the API routine  opf_adjvar_indv_2 .
Use this API to add an individual OPF adjustable bus shunt data record to the working case. It may also be
used to modify an existing adjustable bus shunt data record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_ADJVAR_INDV   EIBUS  SHNTID  INTGAR(1)..INTGAR(3)
REALAR(1)..REALAR(4)
Python command syntax:
ierr = opf_adjvar_indv(eibus, shntid, intgar, realar)
Fortran command syntax:
CALL OPF_ADJVAR_INDV(EIBUS, SHNTID, INTGAR, REALAR, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Character*2 SHNTID
bus shunt identifier (input; no default allowed).
Integer INTGAR (3)
array of 3 elements specifying The value of each is as follows(input).
INTGAR(1)
cost curve type. This value is not currently
used by the program
INTGAR(1) = 1
polynomial and exponential cost curve
INTGAR(1) = 2
linear cost curve
INTGAR(1) = 3
quadratic cost curve
INTGAR(2)
status (default value of 1 if new record, cur-
rent value otherwise)
INTGAR(2) = 0
out of service
INTGAR(2) = 1
in service
INTGAR(3)
cost table cross reference number. This value
is not currently used by the program
Real REALAR (4)
array of 4 elements specifying (input).
REALAR(1)
initial bus shunt susceptance in Mvar at
nominal voltage (default value of 0.0 if new
record, current value otherwise)
REALAR(2)
maximum bus shunt susceptance in Mvar
(default value of 0.0 if new record, current
value otherwise)
REALAR(3)
minimum bus shunt susceptance in Mvar
(default value of 0.0 if new record, current
value otherwise)
REALAR(4)
cost scale coefficient in $/Mvar (default value
of 1.0 if new record, current value otherwise)
Integer IERR
error code (output).
IERR = -1
non-fatal error occurred. Possible warning
messages are as follows: - Invalid cost curve
type specified. - Invalid adjustable bus shunt
status specified. - Maximum shunt suscep-
tance less than minimum shunt susceptance
IERR = 0
no error occurred
IERR = 1
adjustable bus shunt identifier is more than
two characters
IERR = 2
invalid bus number specified
IERR = 3
blank adjustable bus shunt identifier is invalid
IERR = 4
adjustable bus shunt table is full
IERR = 5
prerequisite requirements for API are not met

---

## OPF_ADJVAR_INDV_2

**Python syntax**: `ierr = opf_adjvar_indv_2(eibus, enod, shntid, intgar, realar)`

Use this API to add an individual OPF adjustable bus shunt data record to the working case. It may also be
used to modify an existing adjustable bus shunt data record.
This API routine was first introduced in release 34.2.0.
Batch command syntax:
BAT_OPF_ADJVAR_INDV_2 EIBUS ENOD SHNTID INTGAR(1)..INTGAR(3)
REALAR(1)..REALAR(4)
Python command syntax:
ierr = opf_adjvar_indv_2(eibus, enod, shntid, intgar, realar)
Fortran command syntax:
CALL OPF_ADJVAR_INDV_2(EIBUS, ENOD, SHNTID, INTGAR, REALAR, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Integer ENOD
Bus section number of the node number of one of the nodes in the
bus section of interest. 0 if bus is represented by a single bus section.
If 0 is specified and bus is represented by multiple bus sections, the
bus data of the parent bus and not that of one of the topology bus
sections will be changed. (input; no default allowed).
Character*2 SHNTID
bus shunt identifier (input; no default allowed).
Integer INTGAR (3)
array of 3 elements specifying The value of each is as follows(input).
INTGAR(1)
cost curve type. This value is not currently
used by the program
INTGAR(1) = 1
polynomial and exponential cost curve
INTGAR(1) = 2
linear cost curve
INTGAR(1) = 3
quadratic cost curve
INTGAR(2)
status (default value of 1 if new record, cur-
rent value otherwise)
INTGAR(2) = 0
out of service
INTGAR(2) = 1
in service
INTGAR(3)
cost table cross reference number. This value
is not currently used by the program
Real REALAR (4)
array of 4 elements specifying (input).
REALAR(1)
initial bus shunt susceptance in Mvar at
nominal voltage (default value of 0.0 if new
record, current value otherwise)
REALAR(2)
maximum bus shunt susceptance in Mvar
(default value of 0.0 if new record, current
value otherwise)
REALAR(3)
minimum bus shunt susceptance in Mvar
(default value of 0.0 if new record, current
value otherwise)
REALAR(4)
cost scale coefficient in $/Mvar (default value
of 1.0 if new record, current value otherwise)
Integer IERR
error code (output).
IERR = -1
warnings - one or more of: - Invalid cost curve
type specified. - Invalid adjustable bus shunt
status specified. - Maximum shunt suscep-
tance less than minimum shunt susceptance,
values have been switched
IERR = 0
no error occurred
IERR = 1
adjustable bus shunt identifier is more than
two characters
IERR = 2
invalid bus number
IERR = 3
blank adjustable bus shunt identifier is invalid
IERR = 4
adjustable bus shunt table is full
IERR = 5
node-breaker terminal connection table is full
IERR = 6
bus not found
IERR = 7
invalid node number
IERR = 8
bus does not belong to a substation
IERR = 9
node is not found in the substation
IERR = 10
node is not connected to any bus section of
bus
IERR = 11
prerequisite requirements for function not
met

---

## OPF_ADJVAR_SUBSYS

**Python syntax**: `ierr = opf_adjvar_subsys(sid, all, autoadd, shntid, intgar, realar,`

Use this API to add or modify all OPF adjustable bus shunt records in a specified subsystem of the working
case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_ADJVAR_SUBSYS   SID  ALL  AUTOADD  SHNTID   INTGAR(1)..INTGAR(4)
REALAR(1)..REALAR(4)   USEVAL(1)..USEVAL(4)
Python command syntax:
ierr = opf_adjvar_subsys(sid, all, autoadd, shntid, intgar, realar,
useval)
Fortran command syntax:
CALL OPF_ADJVAR_SUBSYS(SID, ALL, AUTOADD, SHNTID, INTGAR, REALAR, USEVAL,
IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Integer AUTOADD
Indicates whether new records can be added (default treatment
same as value of 3) (input).
AUTOADD = 0
do not add a new var record if it does not al-
ready exist.
AUTOADD = 1
add a new var record if it does not already ex-
ist.
AUTOADD = 2
add a separate shunt record at the bus.
AUTOADD = 3
only modify existing bus shunt records that
correspond to the shunt identifier given in
SHNTID.
Character*2 SHNTID
adjustable bus shunt identifier (input; '1' by default).
Integer INTGAR (4)
array of 4 elements specifying (input).
INTGAR(1)
cost curve type. This value is not currently
used by the program
INTGAR(1) = 1
polynomial and exponential cost curve
INTGAR(1) = 2
piece-wise linear cost curve
INTGAR(1) = 3
piece-wise quadratic cost curve
INTGAR(2)
status (default value of 1 for new records,
current value otherwise)
INTGAR(2) = 0
out of service
INTGAR(2) = 1
in service
INTGAR(3)
cost table cross reference number. This value
is not currently used by the program
INTGAR(4)
indicates which bus types should be
processed (default treatment same as value
of 0)
INTGAR(4) = 0
process all buses in subsystem
INTGAR(4) = 1
process only Type 1 buses in subsystem
INTGAR(4) = 2
process only Type 2 and 3 buses in subsys-
tem
Real REALAR (4)
array of 4 elements specifying (input).
REALAR(1)
bus shunt susceptance in Mvar at nominal
voltage (default value of 0.0 for new records,
current values used for existing ones)
REALAR(2)
maximum bus shunt susceptance in Mvar
(default value of 0.0 for new records, current
value otherwise)
REALAR(3)
minimum bus shunt susceptance in Mvar
(default value of 0.0 for new records, current
value otherwise)
REALAR(4)
cost scale coefficient in $/Mvar (default val-
ue of 1.0 for new records, current value oth-
erwise)
Integer USEVAL (4)
array of 4 elements specifying Used to indicate actions to be taken on
the REALAR values. If USEVAL is 1 then value REALAR value is multi-
plied by the current value. If USEVAL is 2 then REALAR value is added
to current real value. If USEVAL is 0 (default) then REALAR is used as
provided.(input).
USEVAL(1)
indicates how the value of REALAR(1) should
be adjusted
USEVAL(1) = 0
if the value of REALAR(1) is to be used as de-
fined
USEVAL(1) = 1
if the value of REALAR(1) is to be multiplied
by the present value of the bus shunt suscep-
tance
USEVAL(1) = 2
if the value of REALAR(1) is to be added to
the present value of the bus shunt suscep-
tance
USEVAL(2)
indicates how the value of REALAR(2) should
be used
USEVAL(2) = 0
if the value of REALAR(2) is to be used as de-
fined
USEVAL(2) = 1
if the value of REALAR(2) is to be multiplied
by the present value of the maximum bus
shunt susceptance
USEVAL(2) = 2
if the value of REALAR(2) is to be added to
the present value of the maximum bus shunt
susceptance
USEVAL(3)
indicates how the value of REALAR(3) should
be used
USEVAL(3) = 0
if the value of REALAR(3) is to be used as de-
fined
USEVAL(3) = 1
if the value of REALAR(3) is to be multiplied
by the present value of the minimum bus
shunt susceptance
USEVAL(3) = 2
if the value of REALAR(3) is to be added to
the present value of the minimum bus shunt
susceptance
USEVAL(4)
indicates how the value of REALAR(4) should
be used
USEVAL(4) = 0
if the value of REALAR(4) is to be used as de-
fined
USEVAL(4) = 1
if the value of REALAR(4) is to be multiplied
by the present value of the cost scale coeffi-
cient
USEVAL(4) = 2
if the value of REALAR(4) is to be added to
the present value of the cost scale coefficient
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
adjustable bus shunt identifier is more than
two characters
IERR = 2
invalid SID value or subsystem SID is not de-
fined
IERR = 3
invalid ALL value
IERR = 4
adjustable bus shunt table is full
IERR = 5
node-breaker terminal connection table is full
IERR = 6
prerequisite requirements for API are not met
IERR = -1
warnings - one or more of: - Invalid cost curve
type specified. - Invalid adjustable bus shunt
status specified. - Maximum shunt suscep-
tance less than minimum shunt susceptance

---

## OPF_APDSP_TBL

**Python syntax**: `ierr = opf_apdsp_tbl(tbl, intgar, realar)`

Use this API to add an individual active power dispatch table record to the working case. It may also be
used to modify an existing active power dispatch table record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_APDSP_TBL   TBL  INTGAR(1)..INTGAR(3)   REALAR(1)..REALAR(3)
Python command syntax:
ierr = opf_apdsp_tbl(tbl, intgar, realar)
Fortran command syntax:
CALL OPF_APDSP_TBL(TBL, INTGAR, REALAR, IERR)
Where:
Integer TBL
active power dispatch table number (input; no default allowed).
Integer INTGAR (3)
array of 3 elements specifying (input).
INTGAR(1)
cost curve type (default value of 1 if new
record, current value otherwise)
INTGAR(1) = 1
polynomial and exponential cost curve
INTGAR(1) = 2
linear cost curve
INTGAR(1) = 3
quadratic cost curve
INTGAR(2)
active power dispatch table status (default
value of 1 if new record, current value other-
wise)
INTGAR(2) = 0
out of service
INTGAR(2) = 1
in service
INTGAR(3)
cost table cross reference number (default
value of 0, current value otherwise)
Real REALAR (3)
array of 3 elements specifying (input).
REALAR(1)
maximum active power generation, in MW
(default value of 9999.0, current value other-
wise)
REALAR(2)
minimum active power generation, in MW
(default value of -9999.0, current value oth-
erwise)
REALAR(3)
fuel cost scale coefficient (default value of
1.0, current value otherwise)
Integer IERR
error code (output).
IERR = -1
non-fatal error occurred. Warning messages
are as follows: - invalid cost curve type speci-
fied - invalid active power dispatch table sta-
tus specified - maximum active power gener-
ation less than minimum active power gener-
ation
IERR = 0
no error occurred
IERR = 1
active power dispatch table is full
IERR = 2
prerequisite requirements for API are not met

---

## OPF_BRFLW_3WT_INDV

**Python syntax**: `ierr = opf_brflw_3wt_indv(eibus, ejbus, ekbus, cktid, bflwid, intgar,`

Use this API to add a flow constraint record for an individual winding of a three-winding transformer in the
working case. It may also be used to modify an existing three-winding transformer flow constraint record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_BRFLW_3WT_INDV   EIBUS  EJBUS  EKBUS  CKTID  BFLWID  INTGAR(1)
INTGAR(2)  REALAR(1)..REALAR(5)
Python command syntax:
ierr = opf_brflw_3wt_indv(eibus, ejbus, ekbus, cktid, bflwid, intgar,
realar)
Fortran command syntax:
CALL OPF_BRFLW_3WT_INDV(EIBUS, EJBUS, EKBUS, CKTID, BFLWID, INTGAR,
REALAR, IERR)
Where:
Integer EIBUS
from bus number The value of EIBUS indicates the from bus of the
winding for which the flow constraint is being introduced (input; no
default allowed).
Integer EJBUS
to bus number (input; no default allowed).
Integer EKBUS
third bus number (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Character*1 BFLWID
branch flow constraint identifier (input; no default allowed).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
branch flow type (default value of 4 if new
record, current value otherwise)
INTGAR(1) = 1
MW
INTGAR(1) = 2
Mvar
INTGAR(1) = 3
MVA
INTGAR(1) = 4
Ampere
INTGAR(2)
limit type imposed on the branch flow limits
(default value of 1 if new record, current val-
ue otherwise)
INTGAR(2) = 0
reporting only
INTGAR(2) = 1
hard limit
INTGAR(2) = 2
linear soft limit
INTGAR(2) = 3
quadratic soft limit
Real REALAR (5)
array of 5 elements specifying (input).
REALAR(1)
maximum normal flow limit in physical units
(default value of 0.0 for new record, current
value otherwise)
REALAR(2)
minimum normal flow limit in physical units
(default value of 0.0 for new record, current
value otherwise)
REALAR(3)
maximum emergency flow limit in physical
units (default value of 0.0 for new record,
current value otherwise)
REALAR(4)
minimum emergency flow limit in physical
units (default value of 0.0 for new record,
current value otherwise)
REALAR(5)
soft limit penalty weight (default value of 1.0
for new record, current value otherwise)
Integer IERR
error code (output).
IERR = -1
non-fatal error occurred. Possible warning
messages are: - Invalid branch flow type spec-
ified. - Invalid branch flow limit type speci-
fied. - Maximum normal flow limit is less than
the minimum normal flow limit. - Maximum
emergency flow limit is less than the mini-
mum emergency flow limit
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
specified three-winding transformer does not
exist
IERR = 3
specified winding of three-winding trans-
former not found
IERR = 4
branch flow constraint table is full
IERR = 5
prerequisite requirements for API are not met

---

## OPF_BRFLW_BRN_INDV

**Python syntax**: `ierr = opf_brflw_brn_indv(eibus, ejbus, cktid, bflwid, intgar, realar)`

Use this API to add an individual branch or two-winding transformer flow constraint record to the working
case. It may also be used to modify an existing branch or two-winding transformer flow constraint.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_BRFLW_BRN_INDV   EIBUS  EJBUS  CKTID  BFLWID  INTGAR(1)  INTGAR(2)
REALAR(1)..REALAR(5)
Python command syntax:
ierr = opf_brflw_brn_indv(eibus, ejbus, cktid, bflwid, intgar, realar)
Fortran command syntax:
CALL OPF_BRFLW_BRN_INDV(EIBUS, EJBUS, CKTID, BFLWID, INTGAR, REALAR, IERR)
Where:
Integer EIBUS
from bus number (input; no default allowed).
Integer EJBUS
to bus number (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Character*1 BFLWID
branch flow constraint identifier (input; no default allowed).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
branch flow type (default value of 4 if new
record, current value otherwise)
INTGAR(1) = 1
MW
INTGAR(1) = 2
Mvar
INTGAR(1) = 3
MVA
INTGAR(1) = 4
Ampere
INTGAR(2)
limit type imposed on the branch flow limits
(default value of 1 if new record, current val-
ue otherwise)
INTGAR(2) = 0
reporting only
INTGAR(2) = 1
hard limit
INTGAR(2) = 2
linear soft limit
INTGAR(2) = 3
quadratic soft limit
Real REALAR (5)
array of 5 elements specifying (input).
REALAR(1)
maximum normal flow limit in physical units
(default value of 0.0 if new record, current
value otherwise)
REALAR(2)
minimum normal flow limit in physical units
(default value of 0.0 if new record, current
value otherwise)
REALAR(3)
maximum emergency flow limit in physical
units (default value of 0.0 if new record, cur-
rent value otherwise)
REALAR(4)
minimum emergency flow limit in physical
units (default value of 0.0 if new record, cur-
rent value otherwise)
REALAR(5)
soft limit penalty weight (default value of 1.0
if new record, current value otherwise)
Integer IERR
error code (output).
IERR = -1
non-fatal error occurred. Possible warning
messages are: - Invalid branch flow type spec-
ified. - Invalid branch flow limit type speci-
fied. - Maximum normal flow limit is less than
the minimum normal flow limit. - Maximum
emergency flow limit is less than the mini-
mum emergency flow limit
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
specified branch does not exist
IERR = 3
branch flow constraint table is full
IERR = 4
prerequisite requirements for API are not met

---

## OPF_BRFLW_SUBSYS

**Python syntax**: `ierr = opf_brflw_subsys(sid, all, autoadd, bflwid, intgar, realar, useval)`

Use this API to add or modify all branch flow data records in a specified subsystem of the working case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_BRFLW_SUBSYS   SID  ALL  AUTOADD  BFLWID  INTGAR(1)..INTGAR(3)
REALAR(1)..REALAR(5)  USEVAL(1)..USEVAL(5)
Python command syntax:
ierr = opf_brflw_subsys(sid, all, autoadd, bflwid, intgar, realar, useval)
Fortran command syntax:
CALL OPF_BRFLW_SUBSYS(SID, ALL, AUTOADD, BFLWID, INTGAR, REALAR, USEVAL,
IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Integer AUTOADD
Indicates whether new records can be added, or are to be modified
(input; no default allowed).
AUTOADD = 0
do not add a new branch flow record if it does
not already exist.
AUTOADD = 1
add a new branch flow record if it does not al-
ready exist.
AUTOADD = 2
only modify existing branch flow records that
correspond to the flow identifier given in
BFLWID.
Character*1 BFLWID
branch flow identifier (input; no default allowed).
Integer INTGAR (3)
array of 3 elements specifying (input).
INTGAR(1)
branch flow type (default value of 4 for new
records, current value otherwise)
INTGAR(1) = 1
MW
INTGAR(1) = 2
Mvar
INTGAR(1) = 3
MVA
INTGAR(1) = 4
Ampere
INTGAR(2)
limit type imposed on the branch flow limits
(default value of 1 for new records, current
value otherwise)
INTGAR(2) = 0
reporting only
INTGAR(2) = 1
hard limit
INTGAR(2) = 2
linear soft limit
INTGAR(2) = 3
quadratic soft limit
INTGAR(3)
default rate setting (default value of 0)
INTGAR(3) = 0
use the limits that have been defined
INTGAR(3) = 1
base flow limits on RATEA
INTGAR(3) = 2
base flow limits on RATEB
INTGAR(3) = 3
base flow limits on RATEC
Real REALAR (5)
array of 5 elements specifying (input).
REALAR(1)
maximum normal flow limit in physical units
(default value of 0.0 for new records, current
value otherwise)
REALAR(2)
minimum normal flow limit in physical units
(default value of 0.0 for new records, current
value otherwise)
REALAR(3)
maximum emergency flow limit in physical
units (default value of 0.0 for new records,
current value otherwise)
REALAR(4)
minimum emergency flow limit in physical
units (default value of 0.0 for new records,
current value otherwise)
REALAR(5)
soft limit penalty weight (default value of 1.0
for new records, current value otherwise)
Integer USEVAL (5)
array of 5 elements specifying Specifies whether the corresponding
REALAR value should be applied as provided, or multiplied by the
present value or added to the present value.(input).
USEVAL(1)
indicates how the value of REALAR(1) should
be used
USEVAL(1) = 0
if the value of REALAR(1) is to be used as de-
fined
USEVAL(1) = 1
if the value of REALAR(1) is to be multiplied
by the present value of the maximum normal
flow limit
USEVAL(1) = 2
if the value of REALAR(1) is to be added to
the present value of the maximum normal
flow limit
USEVAL(2)
indicates how the value of REALAR(2) should
be used
USEVAL(2) = 0
if the value of REALAR(2) is to be used as de-
fined
USEVAL(2) = 1
if the value of REALAR(2) is to be multiplied
by the present value of the minimum normal
flow limit
USEVAL(2) = 2
if the value of REALAR(2) is to be added to
the present value of the minimum normal
flow limit
USEVAL(3)
indicates how the value of REALAR(3) should
be used
USEVAL(3) = 0
if the value of REALAR(3) is to be used as de-
fined
USEVAL(3) = 1
if the value of REALAR(3) is to be multiplied
by the present value of the maximum emer-
gency flow limit
USEVAL(3) = 2
if the value of REALAR(3) is to be added to
the present value of the maximum emer-
gency flow limit
USEVAL(4)
indicates how the value of REALAR(4) should
be used
USEVAL(4) = 0
if the value of REALAR(4) is to be used as de-
fined
USEVAL(4) = 1
if the value of REALAR(4) is to be multiplied
by the present value of the minimum emer-
gency flow limit
USEVAL(4) = 2
if the value of REALAR(4) is to be added to
the present value of the minimum emer-
gency flow limit
USEVAL(5)
indicates how the value of REALAR(5) should
be used
USEVAL(5) = 0
if the value of REALAR(5) is to be used as de-
fined
USEVAL(5) = 1
if the value of REALAR(5) is to be multiplied
by the present value of the soft limit penalty
weight
USEVAL(5) = 2
if the value of REALAR(5) is to be added to
the present value of the soft limit penalty
weight
Integer IERR
error code (output).
IERR = -1
non-fatal error occurred. Possible warning
messages are: - Invalid flow type specified.
- Invalid branch flow limit type specified. -
Maximum normal flow limit is less than the
minimum normal flow limit. - Maximum
emergency flow limit is less than the mini-
mum emergency flow limit
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
branch flow constraint table is full
IERR = 4
prerequisite requirements for API are not met

---

## OPF_BUS_INDV

**Python syntax**: `ierr = opf_bus_indv(eibus, intgar, realar)`

This API routine is obsolete. It has been replaced by the API routine  opf_bus_indv_2 .
Use this API to add OPF bus voltage magnitude data to the working case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_BUS_INDV   EIBUS  INTGAR(1)  INTGAR(2)  REALAR(1)..REALAR(5)
Python command syntax:
ierr = opf_bus_indv(eibus, intgar, realar)
Fortran command syntax:
CALL OPF_BUS_INDV(EIBUS, INTGAR, REALAR, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
limit type imposed on the bus voltage limits
(default is the current value; initialized to 1)
INTGAR(1) = 0
reporting only
INTGAR(1) = 1
hard limit
INTGAR(1) = 2
linear soft limit
INTGAR(1) = 3
quadratic soft limit
INTGAR(2)
indicates what to do with the defined voltage
limits (default treatment same as value of 0)
INTGAR(2) = 0
leave voltage limits as defined by REALAR(1)
and REALAR(2)
INTGAR(2) = 1
fix normal voltage limit at present voltage
values, ignoring any values defined by RE-
ALAR(1) and REALAR(2)
INTGAR(2) = 2
allow normal voltage limits to open up if
they exceed the bounds defined by RE-
ALAR(1) or REALAR(2)
INTGAR(2) = 3
set normal and emergency OPF voltage limits
to the normal and emergency voltage limits
as defined in the network bus data
Real REALAR (5)
array of 5 elements specifying (input).
REALAR(1)
normal maximum voltage limit in pu (default
is the current value; initialized to 9999.0)
REALAR(2)
normal minimum voltage limit in pu (default
is the current value; initialized to -9999.0)
REALAR(3)
emergency maximum voltage limit in pu
(default is the current value; initialized to
9999.0)
REALAR(4)
emergency minimum voltage limit in pu
(default is the current value; initialized to
-9999.0)
REALAR(5)
soft-limit penalty weight (default is the cur-
rent value; initialized to 1.0)
Integer IERR
error code (output).
IERR = -1
non-fatal error occurred. Warning messages
are as follows: - Invalid limit type specified. -
Maximum normal voltage limit less than min-
imum limit. - Maximum emergency voltage
limit less than minimum limit
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
prerequisite requirements for API are not met

---

## OPF_BUS_INDV_2

**Python syntax**: `ierr = opf_bus_indv_2(eibus, enod, intgar, realar)`

Use this API to add OPF bus voltage magnitude data to the working case.
This API routine was first introduced in release 34.2.0.
Batch command syntax:
BAT_OPF_BUS_INDV_2   EIBUS  ENOD  INTGAR(1)  INTGAR(2)
REALAR(1)..REALAR(5)
Python command syntax:
ierr = opf_bus_indv_2(eibus, enod, intgar, realar)
Fortran command syntax:
CALL OPF_BUS_INDV_2(EIBUS, ENOD, INTGAR, REALAR, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Integer ENOD
The bus section number or the external node number of one of the
nodes in the bus section of interest. Specify 0 if bus is represented by
a single bus section. If 0 is specified and bus is represented by multi-
ple bus sections, the data of the parent bus and not that of the bus
sections will be changed. (input; no default allowed).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
limit type imposed on the bus voltage limits
(default is the current value; initialized to 1)
INTGAR(1) = 0
reporting only
INTGAR(1) = 1
hard limit
INTGAR(1) = 2
linear soft limit
INTGAR(1) = 3
quadratic soft limit
INTGAR(2)
indicates what to do with the defined voltage
limits (default treatment same as value of 0)
INTGAR(2) = 0
leave voltage limits as defined by REALAR(1)
and REALAR(2)
INTGAR(2) = 1
fix normal voltage limit at present voltage
values, ignoring any values defined by RE-
ALAR(1) and REALAR(2)
INTGAR(2) = 2
allow normal voltage limits to open up if
they exceed the bounds defined by RE-
ALAR(1) or REALAR(2)
INTGAR(2) = 3
set normal and emergency OPF voltage limits
to the normal and emergency voltage limits
as defined in the network bus data
Real REALAR (5)
array of 5 elements specifying (input).
REALAR(1)
normal maximum voltage limit in pu (default
is the current value; initialized to 9999.0)
REALAR(2)
normal minimum voltage limit in pu (default
is the current value; initialized to -9999.0)
REALAR(3)
emergency maximum voltage limit in pu
(default is the current value; initialized to
9999.0)
REALAR(4)
emergency minimum voltage limit in pu
(default is the current value; initialized to
-9999.0)
REALAR(5)
soft-limit penalty weight (default is the cur-
rent value; initialized to 1.0)
Integer IERR
error code (output).
IERR = -1
non-fatal error occurred. Warning messages
are as follows: - Invalid limit type specified. -
Maximum normal voltage limit less than min-
imum limit. - Maximum emergency voltage
limit less than minimum limit
IERR = 0
no error occurred
IERR = 1
invalid bus number
IERR = 2
bus not found
IERR = 3
invalid node number
IERR = 4
node not found in substation of bus
IERR = 5
node not connected to any bus section of bus
in substation
IERR = 6
prerequisite requirements for API are not met

---

## OPF_BUS_SUBSYS

**Python syntax**: `ierr = opf_bus_subsys(sid, all, intgar, realar, useval)`

Use this API to add OPF bus attribute data for all records in a specified subsystem of the working case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_BUS_SUBSYS   SID  ALL  INTGAR(1)..INTGAR(3)  REALAR(1)..REALAR(5)
USEVAL(1)..USEVAL(5)
Python command syntax:
ierr = opf_bus_subsys(sid, all, intgar, realar, useval)
Fortran command syntax:
CALL OPF_BUS_SUBSYS(SID, ALL, INTGAR, REALAR, USEVAL, IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses, use existing data values.
ALL = 2
process all buses, use default data values.
Integer INTGAR (3)
array of 3 elements specifying (input).
INTGAR(1)
limit type imposed on the bus voltage limits
(default is the current value; initialized to 1)
INTGAR(1) = 0
reporting only
INTGAR(1) = 1
hard limit
INTGAR(1) = 2
linear soft limit
INTGAR(1) = 3
quadratic soft limit
INTGAR(2)
indicates what to do with the defined voltage
limits (default treatment same as value of 0)
INTGAR(2) = 0
leave voltage limits as defined by REALAR(1)
and REALAR(2)
INTGAR(2) = 1
fix normal voltage limit at present voltage
values, ignoring any values defined by RE-
ALAR(1) and REALAR(2)
INTGAR(2) = 2
allow normal voltage limits to open up if
they exceed the bounds defined by RE-
ALAR(1) or REALAR(2)
INTGAR(2) = 3
set normal and emergency OPF voltage limits
to the normal and emergency voltage limits
as defined in the network bus data
INTGAR(3)
indicates which bus types should be
processed (default treatment same as value
of 0)
INTGAR(3) = 0
all buses in subsystem
INTGAR(3) = 1
only Type 1 buses in subsystem
INTGAR(3) = 2
only Type 2 and 3 buses in subsystem
Real REALAR (5)
array of 5 elements specifying (input).
REALAR(1)
normal maximum voltage limit in pu (default
is the current value; initialized to 9999.0)
REALAR(2)
normal minimum voltage limit in pu (default
is the current value; initialized to -9999.0)
REALAR(3)
emergency maximum voltage limit in pu
(default is the current value; initialized to
9999.0)
REALAR(4)
emergency minimum voltage limit in pu
(default is the current value; initialized to
-9999.0)
REALAR(5)
soft-limit penalty weight (default is the cur-
rent value; initialized to 1.0)
Integer USEVAL (5)
array of 5 elements specifying (default treatment same as value of 0)
(input).
USEVAL(1)
indicates how the value of REALAR(1) should
be used
USEVAL(1) = 0
if the value of REALAR(1) is to be used as de-
fined
USEVAL(1) = 1
if the value of REALAR(1) is to be multiplied
by the present value of the normal bus volt-
age minimum limit
USEVAL(1) = 2
if the value of REALAR(1) is to be added to
the present value of the normal bus voltage
minimum limit
USEVAL(2)
indicates how the value of REALAR(2) should
be used
USEVAL(2) = 0
if the value of REALAR(2) is to be used as de-
fined
USEVAL(2) = 1
if the value of REALAR(2) is to be multiplied
by the present value of the normal bus volt-
age maximum limit
USEVAL(2) = 2
if the value of REALAR(2) is to be added to
the present value of the normal bus voltage
maximum limit
USEVAL(3)
indicates how the value of REALAR(3) should
be used
USEVAL(3) = 0
if the value of REALAR(3) is to be used as de-
fined
USEVAL(3) = 1
if the value of REALAR(3) is to be multiplied
by the present value of the emergency bus
voltage minimum limit
USEVAL(3) = 2
if the value of REALAR(3) is to be added to
the present value of the emergency bus volt-
age minimum limit
USEVAL(4)
indicates how the value of REALAR(4) should
be used
USEVAL(4) = 0
if the value of REALAR(4) is to be used as de-
fined
USEVAL(4) = 1
if the value of REALAR(4) is to be multiplied
by the present value of the emergency bus
voltage maximum limit
USEVAL(4) = 2
if the value of REALAR(4) is to be added to
the present value of the emergency bus volt-
age maximum limit
USEVAL(5)
indicates how the value of PENWGT should
be used
USEVAL(5) = 0
if the value of PENWGT is to be used as de-
fined
USEVAL(5) = 1
if the value of PENWGT is to be multiplied
by the present value of the soft limit penalty
weight
USEVAL(5) = 2
if the value of PENWGT is to be added to the
present value of the soft limit penalty weight
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
prerequisite requirements for API are not met
IERR = -1
non-fatal error occurred. Warning messages
are as follows: - Invalid limit type specified. -
Maximum normal voltage limit less than min-
imum limit. - Maximum emergency voltage
limit less than minimum limit

---

## OPF_CHANGE_3WT_FLOW_ID

**Python syntax**: `ierr = opf_change_3wt_flow_id(ibus, jbus, kbus, cktid, id, idnew)`

Use this API to change the identifier of a flow constraint record for an individual winding of a three-wind-
ing transformer in the working case.
This API routine was first introduced in release 34.8.0 and 35.2.0.
Batch command syntax:
OPF_CHANGE_3WT_FLOW_ID   IBUS  JBUS  KBUS  CKTID  ID  IDNEW
Python command syntax:
ierr = opf_change_3wt_flow_id(ibus, jbus, kbus, cktid, id, idnew)
Fortran command syntax:
CALL OPF_CHANGE_3WT_FLOW_ID(IBUS, JBUS, KBUS, CKTID, ID, IDNEW, IERR)
Where:
Integer IBUS
from bus number The value of IBUS indicates the from bus of the
winding for which the flow constraint is being introduced (input; no
default allowed).
Integer JBUS
to bus number (input; no default allowed).
Integer KBUS
third bus number (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Character*1 ID
branch flow constraint identifier (input; no default allowed).
Character*1 IDNEW
new branch flow constraint identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
a non-blank new identifier must be specified
IERR = 3
specified three-winding transformer does not
exist
IERR = 4
branch flow identifier is more than one char-
acter
IERR = 5
specified winding of three-winding trans-
former not found
IERR = 6
specified OPF branch flow constraint does not
exist
IERR = 7
branch flow constraint already exists
IERR = 8
prerequisite requirements for API are not met

---

## OPF_CHANGE_ADJVAR_ID

**Python syntax**: `ierr = opf_change_adjvar_id(ibus, id, idnew)`

This API routine is obsolete. It has been replaced by the API routine  opf_change_adjvar_id .
Use this API to change the identifier of an OPF adjustable bus shunt data record in the working case.
This API routine was first introduced in release 34.8.0 and 35.2.0.
Batch command syntax:
BAT_OPF_CHANGE_ADJVAR_ID   IBUS  ID  IDNEW
Python command syntax:
ierr = opf_change_adjvar_id(ibus, id, idnew)
Fortran command syntax:
CALL OPF_CHANGE_ADJVAR_ID(IBUS, ID, IDNEW, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
OPF adjustable bus shunt identifier (input; no default allowed).
Character*2 IDNEW
new OPF adjustable bus shunt identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
blank adjustable bus shunt identifier is invalid
IERR = 3
adjustable bus shunt identifier is more than
two characters
IERR = 4
adjustable bus shunt not found
IERR = 5
adjustable bus shunt already exists
IERR = 6
prerequisite requirements for API are not met

---

## OPF_CHANGE_BRN_FLOW_ID

**Python syntax**: `ierr = opf_change_brn_flow_id(ibus, jbus, cktid, id, idnew)`

Use this API to change the identifier of a branch or two-winding transformer OPF flow constraint record in
the working case.
This API routine was first introduced in release 34.8.0 and 35.2.0.
Batch command syntax:
OPF_CHANGE_BRN_FLOW_ID   IBUS  JBUS  CKTID  ID  IDNEW
Python command syntax:
ierr = opf_change_brn_flow_id(ibus, jbus, cktid, id, idnew)
Fortran command syntax:
CALL OPF_CHANGE_BRN_FLOW_ID(IBUS, JBUS, CKTID, ID, IDNEW, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Character*1 ID
branch flow constraint identifier (input; no default allowed).
Character*1 IDNEW
new branch flow constraint identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
a non-blank new identifier must be specified
IERR = 3
specified branch does not exist
IERR = 4
branch flow identifier is more than one char-
acter
IERR = 5
branch flow constraint does not exist
IERR = 6
branch flow constraint already exists
IERR = 7
prerequisite requirements for API are not met

---

## OPF_CSTTBL_LIN

**Python syntax**: `ierr = opf_csttbl_lin(tbl, labl, nprs, xy)`

Use this API to add a linear cost curve table record to the working case. It may also be used to modify an
existing linear cost curve table record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_CSTTBL_LIN   TBL  LABL  NPRS
Python command syntax:
ierr = opf_csttbl_lin(tbl, labl, nprs, xy)
Fortran command syntax:
CALL OPF_CSTTBL_LIN(TBL, LABL, NPRS, XY, IERR)
Where:
Integer TBL
linear cost curve table number (input; no default allowed).
Character*12 LABL
cost table description of, at most, 12 characters (input; ' ' by default).
Integer NPRS
number of (Xi, Yi) coordinate pairs being specified (input; no default
allowed).
Real XY (2*NPRS)
Coordinate pairs from 1 to NPRS. Xi is the control variable value. Yi is
the total cost or energy consumption value. (input; Xi and Yi have de-
faults of 0.0).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
cost table data table is full
IERR = 2
exceeded maximum number of allowable
cost curve data pairs
IERR = 3
number of data pairs must not be less than
zero
IERR = 4
incremental costs are not monotonically in-
creasing
IERR = 5
MW values are not monotonically increasing
IERR = 6
prerequisite requirements for API are not met

---

## OPF_CSTTBL_POLY

**Python syntax**: `ierr = opf_csttbl_poly(tbl, labl, cost, lincst, quacst, expcst, expon)`

Use this API to add a polynomial and exponential cost curve table record to the working case. It may also
be used to modify an existing polynomial and exponential cost curve table record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_CSTTBL_POLY   TBL  LABL  COST  LINCST  QUACST  EXPCST  EXPON
Python command syntax:
ierr = opf_csttbl_poly(tbl, labl, cost, lincst, quacst, expcst, expon)
Fortran command syntax:
CALL OPF_CSTTBL_POLY(TBL, LABL, COST, LINCST, QUACST, EXPCST, EXPON, IERR)
Where:
Integer TBL
polynomial and exponential cost curve table number (input; no de-
fault allowed).
Character*12 LABL
cost table description of, at most, 12 characters (input; ' ' by default).
Real COST
cost integration constant (input; 0.0).
Real LINCST
linear cost coefficient value (input; 1.0).
Real QUACST
quadratic cost coefficient value (input; 1.0).
Real EXPCST
exponential cost coefficient value (input; 0.0).
Real EXPON
exponent of the exponential cost coefficient (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
cost table data table full
IERR = 2
exceeded maximum number of allowable
cost curve data values
IERR = 3
prerequisite requirements for API are not met

---

## OPF_CSTTBL_QUAD

**Python syntax**: `ierr = opf_csttbl_quad(tbl, labl, cost, nprs, xy)`

Use this API to add a quadratic cost curve table record to the working case. It may also be used to modify
an existing quadratic cost curve table record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_CSTTBL_QUAD   TBL  LABL  COST  NPRS
Python command syntax:
ierr = opf_csttbl_quad(tbl, labl, cost, nprs, xy)
Fortran command syntax:
CALL OPF_CSTTBL_QUAD(TBL, LABL, COST, NPRS, XY, IERR)
Where:
Integer TBL
quadratic cost curve table number (input; no default allowed).
Character*12 LABL
cost table description of, at most, 12 characters (input; ' ' by default).
Real COST
cost integration constant (input; 0.0).
Integer NPRS
number of (Xi, Yi) coordinate pairs to be specified (no default) (in-
put).
Real XY (2*NPRS)
Coordinate pairs from 1 to NPRS. Xi is the control variable value. Yi is
the total cost or energy consumption value. (input; Xi and Yi have de-
faults of 0.0).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
cost table data table is full
IERR = 2
exceeded maximum number of allowable
cost curve data pairs
IERR = 3
number of data pairs must not be negative
IERR = 4
incremental costs are not monotonically in-
creasing
IERR = 5
MW values are not monotonically increasing
IERR = 6
prerequisite requirements for API are not met

---

## OPF_GENDSP_INDV

**Python syntax**: `ierr = opf_gendsp_indv(eibus, genid, apdtbl, dsptch)`

Use this API to add generator dispatch data to an individual record in the working case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_GENDSP_INDV   EIBUS  GENID  APDTBL  DSPTCH
Python command syntax:
ierr = opf_gendsp_indv(eibus, genid, apdtbl, dsptch)
Fortran command syntax:
CALL OPF_GENDSP_INDV(EIBUS, GENID, APDTBL, DSPTCH, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Character*2 GENID
machine identifier (input; no default allowed).
Integer APDTBL
active power dispatch table cross reference number (input; default of
0 if new record, current value otherwise).
Real DSPTCH
dispatch fraction (default value of 1.0 if new record, current value
otherwise) (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
specified machine does not exist
IERR = 3
prerequisite requirements for API are not met

---

## OPF_GENDSP_SUBSYS

**Python syntax**: `ierr = opf_gendsp_subsys(sid, all, apdtbl, dsptch, useval)`

Use this API to add OPF generator dispatch data to all records in a specified subsystem of the working case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_GENDSP_SUBSYS   SID  ALL  APDTBL  DSPTCH  USEVAL
Python command syntax:
ierr = opf_gendsp_subsys(sid, all, apdtbl, dsptch, useval)
Fortran command syntax:
CALL OPF_GENDSP_SUBSYS(SID, ALL, APDTBL, DSPTCH, USEVAL, IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses, use existing data values.
ALL = 2
process all buses, use default data values.
Integer APDTBL
active power dispatch table cross reference number (input; default of
0 for new record, current value otherwise).
Real DSPTCH
dispatch fraction (input; default of 1.0 for new record, current value
otherwise).
Integer USEVAL
Indicates how the value of DSPTCH should be applied (default treat-
ment same as value of 0) (input).
useval = 0
if the value of DSPTCH is to be used as de-
fined.
useval = 1
if the value of DSPTCH is to be multiplied by
the present value of the dispatch fraction.
useval = 2
if the value of DSPTCH is to be added to the
present value of the dispatch fraction.
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_GENRSV_INDV

**Python syntax**: `ierr = opf_genrsv_indv(eibus, genid, realar)`

Use this API to add an individual generator reserve data record to the working case. It may also be used to
modify an existing generator reserve data record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_GENRSV_INDV   EIBUS  GENID  REALAR(1)  REALAR(2)
Python command syntax:
ierr = opf_genrsv_indv(eibus, genid, realar)
Fortran command syntax:
CALL OPF_GENRSV_INDV(EIBUS, GENID, REALAR, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Character*2 GENID
machine identifier (input; no default allowed).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
unit ramp rate in MW/minute (default value
of 9999.0 if new record, current value other-
wise)
REALAR(2)
unit capability in MW (default value of
9999.0 if new record, current value other-
wise)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
specified machine does not exist
IERR = 3
generator reserve unit table full
IERR = 4
prerequisite requirements for API are not met

---

## OPF_GENRSV_SUBSYS

**Python syntax**: `ierr = opf_genrsv_subsys(sid, all, realar, useval)`

Use this API to add or modify all OPF generator reserve records in a specified subsystem of the working
case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_GENRSV_SUBSYS   SID  ALL  REALAR(1)  REALAR(2)  USEVAL(1)
USEVAL(2)
Python command syntax:
ierr = opf_genrsv_subsys(sid, all, realar, useval)
Fortran command syntax:
CALL OPF_GENRSV_SUBSYS(SID, ALL, REALAR, USEVAL, IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
unit ramp rate in MW/minute (default val-
ue of 9999.0 for new records, current value
used otherwise)
REALAR(2)
unit capability in MW (default value of
9999.0 for new records, current value used
otherwise)
Integer USEVAL (2)
array of 2 elements specifying (default treatment same as value of 0)
(input).
USEVAL(1)
indicates how the value of REALAR(1) should
be used
USEVAL(1) = 0
if the value of REALAR(1) is to be used as de-
fined
USEVAL(1) = 1
if the value of REALAR(1) is to be multiplied
by the present value of the unit ramp rate
USEVAL(1) = 2
if the value of REALAR(1) is to be added to
the present value of the unit ramp rate
USEVAL(2)
indicates how the value of REALAR(2) should
be used
USEVAL(2) = 0
if the value of REALAR(2) is to be used as de-
fined
USEVAL(2) = 1
if the value of REALAR(2) is to be multiplied
by the present value of the unit capability
USEVAL(2) = 2
if the value of REALAR(2) is to be added to
the present value of the unit capability
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
generator reserve unit table is full
IERR = 4
prerequisite requirements for API are not met

---

## OPF_GEN_RCAP_INDV

**Python syntax**: `ierr = opf_gen_rcap_indv(eibus, genid, rcstat, realar)`

Use this API to add an individual generation reactive capability data record to the working case. It may also
be used to modify an existing generation reactive capability data record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_GEN_RCAP_INDV   EIBUS  GENID  RCSTAT  REALAR(1)..REALAR(5)
Python command syntax:
ierr = opf_gen_rcap_indv(eibus, genid, rcstat, realar)
Fortran command syntax:
CALL OPF_GEN_RCAP_INDV(EIBUS, GENID, RCSTAT, REALAR, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Character*2 GENID
machine identifier (input; ' ' by default).
Integer RCSTAT
reactive capability limit status (input; 4 by default).
rcstat = 0
out of service.
rcstat = 1
in service, no reactive generation limits.
rcstat = 2
in service, inhibiting field increase.
rcstat = 3
in service, inhibiting field decrease.
rcstat = 4
in service, fixed Efd.
rcstat = 5
in service, apply reactive generation limits.
Real REALAR (5)
array of 5 elements specifying (input).
REALAR(1)
direct-axis synchronous reactance in pu on
Mbase (default of 1.0 if new record, current
value otherwise)
REALAR(2)
stator current limit in pu on Mbase (default
of 1.0 if new record, current value otherwise)
REALAR(3)
rated lagging power factor (default of 1.0 if
new record, current value otherwise)
REALAR(4)
rated leading power factor (default of 1.0 if
new record, current value otherwise)
REALAR(5)
maximum reactive absorption in pu on
Mbase (default of 1.0 if new record, current
value otherwise)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
specified machine does not exist
IERR = 3
generator reactive capability data table is full
IERR = 4
prerequisite requirements for API are not met
IERR = -1
non-fatal error occurred. Possible warning
messages are: - Invalid reactive capability sta-
tus specified

---

## OPF_GEN_RCAP_SUBSYS

**Python syntax**: `ierr = opf_gen_rcap_subsys(sid, all, rcstat, realar, useval)`

Use this API to add or modify all OPF generator reactive capability records in a specified subsystem of the
working case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_GEN_RCAP_SUBSYS   SID  ALL  RCSTAT  REALAR(1)..REALAR(5)
USEVAL(1)..USEVAL(5)
Python command syntax:
ierr = opf_gen_rcap_subsys(sid, all, rcstat, realar, useval)
Fortran command syntax:
CALL OPF_GEN_RCAP_SUBSYS(SID, ALL, RCSTAT, REALAR, USEVAL, IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Integer RCSTAT
reactive capability limit status (default value of 4 for new records,
current value otherwise) (input).
rcstat = 0
out of service.
rcstat = 1
in service, no reactive generation limits.
rcstat = 2
in service, inhibiting field increase.
rcstat = 3
in service, inhibiting field decrease.
rcstat = 4
in service, fixed Efd.
rcstat = 5
in service, apply reactive generation limits.
Real REALAR (5)
array of 5 elements specifying The value of each is as follows(input).
REALAR(1)
direct-axis synchronous reactance in pu on
Mbase (default value of 1.0 for new records,
current value otherwise)
REALAR(2)
stator current limit in pu on Mbase (default
value of 1.0 for new records, current value
otherwise)
REALAR(3)
rated lagging power factor (default value of
1.0 for new records, current value otherwise)
REALAR(4)
rated leading power factor (default value of
1.0 for new records, current value otherwise)
REALAR(5)
maximum reactive absorption in pu on
Mbase (default value of 1.0 for new records,
current value otherwise)
Integer USEVAL (5)
array of 5 elements specifying (default treatment same as value of 0)
(input).
USEVAL(1)
indicates how the value of REALAR(1) should
be used
USEVAL(1) = 0
if the value of REALAR(1) is to be used as de-
fined
USEVAL(1) = 1
if the value of REALAR(1) is to be multiplied
by the present value of the direct-axis syn-
chronous reactance
USEVAL(1) = 2
if the value of REALAR(1) is to be added to
the present value of the direct-axis synchro-
nous reactance
USEVAL(2)
indicates how the value of REALAR(2) should
be used
USEVAL(2) = 0
if the value of REALAR(2) is to be used as de-
fined
USEVAL(2) = 1
if the value of REALAR(2) is to be multiplied
by the present value of the stator current lim-
it
USEVAL(2) = 2
if the value of REALAR(2) is to be added to
the present value of the stator current limit
USEVAL(3)
indicates how the value of REALAR(3) should
be used
USEVAL(3) = 0
if the value of REALAR(3) is to be used as de-
fined
USEVAL(3) = 1
if the value of REALAR(3) is to be multiplied
by the present value of the rated lagging
power factor
USEVAL(3) = 2
if the value of REALAR(3) is to be added to
the present value of the rated lagging power
factor
USEVAL(4)
indicates how the value of REALAR(4) should
be used
USEVAL(4) = 0
if the value of REALAR(4) is to be used as de-
fined
USEVAL(4) = 1
if the value of REALAR(4) is to be multiplied
by the present value of the rated leading
power factor
USEVAL(4) = 2
if the value of REALAR(4) is to be added to
the present value of the rated leading power
factor
USEVAL(5)
indicates how the value of REALAR(5) should
be used
USEVAL(5) = 0
if the value of REALAR(5) is to be used as de-
fined
USEVAL(5) = 1
if the value of REALAR(5) is to be multiplied
by the present value of the maximum reac-
tive absorption
USEVAL(5) = 2
if the value of REALAR(5) is to be added to
the present value of the maximum reactive
absorption
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
generator reactive capability data table is full
IERR = 4
prerequisite requirements for API are not met
IERR = -1
non-fatal error occurred. Possible warning
messages are: - Invalid reactive capability sta-
tus specified

---

## OPF_INTFLW_3WT

**Python syntax**: `ierr = opf_intflw_3wt(ifid, eibus, ejbus, ekbus, cktid)`

Use this API to add a participating three-winding transformer winding to a specified interface flow con-
straint in the working case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_INTFLW_3WT   IFID  EIBUS  EJBUS  EKBUS  CKTID
Python command syntax:
ierr = opf_intflw_3wt(ifid, eibus, ejbus, ekbus, cktid)
Fortran command syntax:
CALL OPF_INTFLW_3WT(IFID, EIBUS, EJBUS, EKBUS, CKTID, IERR)
Where:
Integer IFID
interface flow identifier (input; no default allowed).
Integer EIBUS
from bus number The value of EIBUS indicates the from bus of the
winding for which the flow constraint is being introduced (input; no
default allowed).
Integer EJBUS
to bus number (input; no default allowed).
Integer EKBUS
third bus number (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
participating branch table is full
IERR = 2
invalid interface flow identifier specified
IERR = 3
invalid bus number specified
IERR = 4
specified three-winding transformer does not
exist
IERR = 5
specified winding is already participating in
the interface
IERR = 6
prerequisite requirements for API are not met

---

## OPF_INTFLW_BRN

**Python syntax**: `ierr = opf_intflw_brn(ifid, eibus, ejbus, cktid)`

Use this API to add a participating branch to a specified interface flow constraint in the working case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_INTFLW_BRN   IFID  EIBUS  EJBUS  CKTID
Python command syntax:
ierr = opf_intflw_brn(ifid, eibus, ejbus, cktid)
Fortran command syntax:
CALL OPF_INTFLW_BRN(IFID, EIBUS, EJBUS, CKTID, IERR)
Where:
Integer IFID
interface flow identifier (input; no default allowed).
Integer EIBUS
from bus number (input; no default allowed).
Integer EJBUS
to bus number (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
participating branch table is full
IERR = 2
invalid interface flow identifier specified
IERR = 3
invalid bus number specified
IERR = 4
specified branch does not exist
IERR = 5
specified branch is already participating in the
interface
IERR = 6
prerequisite requirements for API are not met

---

## OPF_INTFLW_MAIN

**Python syntax**: `ierr = opf_intflw_main(ifid, labl, intgar, realar)`

Use this API to add an interface flow constraint record to the working case. It may also be used to modify
an existing interface flow constraint record.
This API must be invoked prior to adding any participating branch or three-winding transformer flows to
the interface flow constraint.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_INTFLW_MAIN   IFID  LABL  INTGAR(1)  INTGAR(2)
REALAR(1)..REALAR(3)
Python command syntax:
ierr = opf_intflw_main(ifid, labl, intgar, realar)
Fortran command syntax:
CALL OPF_INTFLW_MAIN(IFID, LABL, INTGAR, REALAR, IERR)
Where:
Integer IFID
interface flow identifier (input; no default allowed).
Character*32 LABL
interface flow description made up of, at most, 32 characters (input;
' ' by default).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
interface flow type (default value of 1 if new
record, current value otherwise)
INTGAR(1) = 1
MW
INTGAR(1) = 2
Mvar
INTGAR(2)
interface flow limit type (default value of 1 if
new record, current value otherwise)
INTGAR(2) = 0
reporting only
INTGAR(2) = 1
hard limit
INTGAR(2) = 2
linear soft limit
INTGAR(2) = 3
quadratic soft limit
Real REALAR (3)
array of 3 elements specifying (input).
REALAR(1)
maximum interface flow, in physical units
(default value of 0.0 if new record, current
value otherwise)
REALAR(2)
minimum interface flow, in physical units
(default value of 0.0 if new record, current
value otherwise)
REALAR(3)
soft limit penalty weight (default value of 1.0
if new record, current value otherwise)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
interface flow constraint table is full
IERR = 2
prerequisite requirements for API are not met
IERR = -1
non-fatal error occurred. Possible warning
messages are: - Invalid flow type specified.
- Invalid interface flow limit type specified. -
Maximum interface flow is less than the mini-
mum interface flow

---

## OPF_INTFLW_RESET

**Python syntax**: `ierr = opf_intflw_reset(ifid)`

Use this API to remove all interface branches associated with a particular interface flow constraint in the
working case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_INTFLW_RESET   IFID
Python command syntax:
ierr = opf_intflw_reset(ifid)
Fortran command syntax:
CALL OPF_INTFLW_RESET(IFID, IERR)
Where:
Integer IFID
interface flow identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid interface flow identifier specified
IERR = 2
prerequisite requirements for API are not met

---

## OPF_LNCEQN_ADJLOAD

**Python syntax**: `ierr = opf_lnceqn_adjload(iqid, itbl, coeff)`

Use this API to add a participating adjustable bus load variable to a specified linear constraint dependency
equation in the working case. It may also be used to modify an existing record.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_OPF_LNCEQN_ADJLOAD   IQID  ITBL  COEFF
Python command syntax:
ierr = opf_lnceqn_adjload(iqid, itbl, coeff)
Fortran command syntax:
CALL OPF_LNCEQN_ADJLOAD(IQID, ITBL, COEFF, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer ITBL
adjustable bus load table identifier (input; no default allowed).
Real COEFF
value of the coefficient associated with the equation variable (input;
default of 1.0 if new record, current value otherwise).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
participating equation variable table is full
IERR = 3
specified adjustable bus load table does not
exist
IERR = 4
prerequisite requirements for API are not met

---

## OPF_LNCEQN_ADJVAR

**Python syntax**: `ierr = opf_lnceqn_adjvar(iqid, eibus, shntid, coeff)`

Use this API to add a participating adjustable bus shunt variable to a specified linear constraint dependency
equation in the working case. It may also be used to modify an existing record.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_OPF_LNCEQN_ADJVAR IQID EIBUS SHNTID COEFF
Python command syntax:
ierr = opf_lnceqn_adjvar(iqid, eibus, shntid, coeff)
Fortran command syntax:
CALL OPF_LNCEQN_ADJVAR(IQID, EIBUS, SHNTID, COEFF, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
Character*2 SHNTID
OPF adjustable bus shunt identifier (input; no default allowed).
Real COEFF
value of the coefficient associated with the equation variable (input;
default of 1.0 if new record, current value otherwise).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
participating equation variable table is full
IERR = 3
invalid bus number specified
IERR = 4
specified adjustable bus shunt does not exist
IERR = 5
prerequisite requirements for API are not met

---

## OPF_LNCEQN_BRFLOW

**Python syntax**: `ierr = opf_lnceqn_brflow(iqid, eibus, ejbus, ekbus, cktid, flwid, coeff)`

Use this API to add a participating branch flow variable to a specified linear constraint dependency equa-
tion in the working case. It may also be used to modify an existing record.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_OPF_LNCEQN_BRFLOW   IQID  EIBUS  EJBUS  EKBUS  CKTID  FLWID  COEFF
Python command syntax:
ierr = opf_lnceqn_brflow(iqid, eibus, ejbus, ekbus, cktid, flwid, coeff)
Fortran command syntax:
CALL OPF_LNCEQN_BRFLOW(IQID, EIBUS, EJBUS, EKBUS, CKTID, FLWID, COEFF,
IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
from bus number (input; no default allowed).
Integer EJBUS
to bus number (input; no default allowed).
Integer EKBUS
third bus number for a three-winding transformer and zero for a two-
winding transformer (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Character*1 FLWID
branch flow identifier (input; no default allowed).
Real COEFF
value of the coefficient associated with the equation variable. (input;
Default value of 1.0 if new record, current value otherwise.).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
participating equation variable table is full
IERR = 3
invalid bus number specified
IERR = 4
specified branch/transformer does not exist
IERR = 5
specified three-winding transformer does not
exist
IERR = 6
flow constraint does not exist at the specified
branch
IERR = 7
flow constraint does not exist at the specified
three-winding transformer
IERR = 8
prerequisite requirements for API are not met

---

## OPF_LNCEQN_INTFLOW

**Python syntax**: `ierr = opf_lnceqn_intflow(iqid, itbl, coeff)`

Use this API to add a participating interface flow constraint variable to a specified linear constraint depen-
dency equation in the working case. It may also be used to modify an existing record.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_OPF_LNCEQN_INTFLOW   IQID  ITBL  COEFF
Python command syntax:
ierr = opf_lnceqn_intflow(iqid, itbl, coeff)
Fortran command syntax:
CALL OPF_LNCEQN_INTFLOW(IQID, ITBL, COEFF, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer ITBL
interface flow identifier (input; no default allowed).
Real COEFF
value of the coefficient associated with the equation variable (input;
Default value of 1.0 if new record, current value otherwise.).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
participating equation variable table is full
IERR = 3
specified interface identifier does not exist
IERR = 4
prerequisite requirements for API are not met

---

## OPF_LNCEQN_MAIN

**Python syntax**: `ierr = opf_lnceqn_main(iqid, labl, realar)`

Use this API to add a linear constraint dependency record to the working case. It may also be used to modi-
fy an existing linear constraint dependency record.
This API must be invoked prior to adding any participating linear constraint equation variable records to the
specified linear constraint dependency equation.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_LNCEQN_MAIN   IQID  LABL  REALAR(1)  REALAR(2)
Python command syntax:
ierr = opf_lnceqn_main(iqid, labl, realar)
Fortran command syntax:
CALL OPF_LNCEQN_MAIN(IQID, LABL, REALAR, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Character*12 LABL
linear constraint description made up of, at most, 12 characters (in-
put; ' ' by default).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
maximum constraint slack value (Default val-
ue of 1.0 if new record, current value other-
wise. by default)
REALAR(2)
minimum constraint slack value (Default val-
ue of 1.0 if new record, current value other-
wise. by default)
Integer IERR
error code (output).
IERR = -1
non-fatal error occurred. Possible warning
messages are: - Maximum linear constraint
slack is less than the minimum linear con-
straint slack
IERR = 0
no error occurred
IERR = 1
linear constraint table is full
IERR = 2
prerequisite requirements for API are not met

---

## OPF_LNCEQN_PGEN

**Python syntax**: `ierr = opf_lnceqn_pgen(iqid, itbl, coeff)`

Use this API to add a participating active power dispatch variable to a specified linear constraint dependen-
cy equation in the working case. It may also be used to modify an existing record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_LNCEQN_PGEN   IQID  ITBL  COEFF
Python command syntax:
ierr = opf_lnceqn_pgen(iqid, itbl, coeff)
Fortran command syntax:
CALL OPF_LNCEQN_PGEN(IQID, ITBL, COEFF, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer ITBL
active power dispatch table number (input; no default allowed).
Real COEFF
value of the coefficient associated with the equation variable (input;
Default value of 1.0 if new record, current value otherwise.).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
participating equation variable table is full
IERR = 3
invalid active power dispatch table number
specified
IERR = 4
prerequisite requirements for API are not met

---

## OPF_LNCEQN_QGEN

**Python syntax**: `ierr = opf_lnceqn_qgen(iqid, eibus, genid, coeff)`

Use this API to add a participating reactive power dispatch variable of a specified linear constraint depen-
dency equation in the working case. It may also be used to modify an existing record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_LNCEQN_QGEN   IQID  EIBUS  GENID  COEFF
Python command syntax:
ierr = opf_lnceqn_qgen(iqid, eibus, genid, coeff)
Fortran command syntax:
CALL OPF_LNCEQN_QGEN(IQID, EIBUS, GENID, COEFF, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
Character*2 GENID
machine identifier (input; no default allowed).
Real COEFF
value of the coefficient associated with the equation variable (input;
Default value of 1.0 if new record, current value otherwise.).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
participating equation variable table is full
IERR = 3
specified bus does not exist
IERR = 4
specified machine does not exist at bus
IERR = 5
prerequisite requirements for API are not met

---

## OPF_LNCEQN_RESET

**Python syntax**: `ierr = opf_lnceqn_reset(iqid)`

Use this API to remove all participating variables from a particular OPF linear constraint dependency equa-
tion in the working case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_LNCEQN_RESET   IQID
Python command syntax:
ierr = opf_lnceqn_reset(iqid)
Fortran command syntax:
CALL OPF_LNCEQN_RESET(IQID, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
Invalid linear constraint identifier specified
IERR = 2
prerequisite requirements for API are not met

---

## OPF_LNCEQN_SWSHUNT

**Python syntax**: `ierr = opf_lnceqn_swshunt(iqid, eibus, coeff)`

This API routine is obsolete. It has been replaced by the API routine  opf_lnceqn_swshunt_2 .
Use this API to add a participating switched shunt variable to a specified linear constraint dependency
equation in the working case. It may also be used to modify an existing record.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_OPF_LNCEQN_SWSHUNT   IQID  EIBUS  COEFF
Python command syntax:
ierr = opf_lnceqn_swshunt(iqid, eibus, coeff)
Fortran command syntax:
CALL OPF_LNCEQN_SWSHUNT(IQID, EIBUS, COEFF, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
Real COEFF
value of the coefficient associated with the equation variable (input;
Default of 1.0 if new record, current value otherwise).
Integer IERR
error code (output).

---

## OPF_LNCEQN_SWSHUNT_2

**Python syntax**: `ierr = opf_lnceqn_swshunt_2(iqid, eibus, swshid, coeff)`

Use this API to add a participating switched shunt variable to a specified linear constraint dependency
equation in the working case. It may also be used to modify an existing record.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_OPF_LNCEQN_SWSHUNT_2 IQID EIBUS SWSHID COEFF
Python command syntax:
ierr = opf_lnceqn_swshunt_2(iqid, eibus, swshid, coeff)
Fortran command syntax:
CALL OPF_LNCEQN_SWSHUNT_2(IQID, EIBUS, SWSHID, COEFF, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
character*2 SWSHID
Switched shunt identifier (input; no default allowed).
Real COEFF
value of the coefficient associated with the equation variable (input;
Default of 1.0 if new record, current value otherwise).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
participating equation variable table is full
IERR = 3
invalid bus number specified
IERR = 4
specified switched shunt does not exist
IERR = 5
prerequisite requirements for API are not met

---

## OPF_LNCEQN_TRAN

**Python syntax**: `ierr = opf_lnceqn_tran(iqid, eibus, ejbus, ekbus, cktid, coeff)`

Use this API to add a participating transformer control variable to a specified linear constraint dependency
equation in the working case. It may also be used to modify an existing record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_LNCEQN_TRAN   IQID  EIBUS  EJBUS  EKBUS  CKTID  COEFF
Python command syntax:
ierr = opf_lnceqn_tran(iqid, eibus, ejbus, ekbus, cktid, coeff)
Fortran command syntax:
CALL OPF_LNCEQN_TRAN(IQID, EIBUS, EJBUS, EKBUS, CKTID, COEFF, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
from bus number (input; no default allowed).
Integer EJBUS
to bus number (input; no default allowed).
Integer EKBUS
third bus number if a three-winding transformer is specified and zero
for a two-winding transformer (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Real COEFF
value of the coefficient associated with the equation variable (input;
Default value of 1.0 if new record, current value otherwise).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
participating equation variable table is full
IERR = 3
invalid bus number specified
IERR = 3
specified branch/transformer does not exist
IERR = 4
specified three-winding transformer does not
exist
IERR = 5
specified branch is not a transformer
IERR = 6
specified branch is not a three-winding trans-
former
IERR = 8
prerequisite requirements for API are not met

---

## OPF_LNCEQN_VANG

**Python syntax**: `ierr = opf_lnceqn_vang(iqid, eibus, coeff)`

This API routine is obsolete. It has been replaced by the API routine  opf_lnceqn_vang_2 .
Use this API to add a participating bus voltage angle variable to a specified linear constraint dependency
equation in the working case. It may also be used to modify an existing record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_LNCEQN_VANG   IQID  EIBUS  COEFF
Python command syntax:
ierr = opf_lnceqn_vang(iqid, eibus, coeff)
Fortran command syntax:
CALL OPF_LNCEQN_VANG(IQID, EIBUS, COEFF, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
Real COEFF
value of the coefficient associated with the equation variable (input;
Default value of 1.0 if new record, current value otherwise).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
participating equation variable table is full
IERR = 3
invalid bus number specified
IERR = 4
prerequisite requirements for API are not met

---

## OPF_LNCEQN_VANG_2

**Python syntax**: `ierr = opf_lnceqn_vang_2(iqid, eibus, enode, coeff)`

Use this API to add a participating bus voltage angle variable to a specified linear constraint dependency
equation in the working case. It may also be used to modify an existing record.
This API routine was first introduced in release 34.6.0.
Batch command syntax:
BAT_OPF_LNCEQN_VANG_2 IQID EIBUS ENODE COEFF
Python command syntax:
ierr = opf_lnceqn_vang_2(iqid, eibus, enode, coeff)
Fortran command syntax:
CALL OPF_LNCEQN_VANG_2(IQID, EIBUS, ENODE, COEFF, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
Integer ENODE
The bus section number or the external node number of one of the
nodes in the bus section of interest. Specify 0 if bus is represented by
a single bus section. If 0 is specified and bus is represented by multi-
ple bus sections, then the data of the main parent bus and not that
of the bus sections will be changed. (input; Default of 0).
Real COEFF
value of the coefficient associated with the equation variable (input;
Default value of 1.0 if new record, current value otherwise).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
participating equation variable table is full
IERR = 3
invalid bus number
IERR = 4
bus not found
IERR = 5
invalid node number
IERR = 6
node not found in substation of bus
IERR = 7
node not connected to any bus section of bus
in substation
IERR = 8
prerequisite requirements for API are not met

---

## OPF_LNCEQN_VMAG

**Python syntax**: `ierr = opf_lnceqn_vmag(iqid, eibus, coeff)`

This API routine is obsolete. It has been replaced by the API routine  opf_lnceqn_vmag_2 .
Use this API to add a participating bus voltage magnitude variable to a specified linear constraint depen-
dency equation in the working case. It may also be used to modify an existing record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_LNCEQN_VMAG   IQID  EIBUS  COEFF
Python command syntax:
ierr = opf_lnceqn_vmag(iqid, eibus, coeff)
Fortran command syntax:
CALL OPF_LNCEQN_VMAG(IQID, EIBUS, COEFF, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
Real COEFF
value of the coefficient associated with the equation variable (input;
Default value of 1.0 if new record, current value otherwise).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
participating equation variable table is full
IERR = 3
invalid bus number specified
IERR = 4
prerequisite requirements for API are not met

---

## OPF_LNCEQN_VMAG_2

**Python syntax**: `ierr = opf_lnceqn_vmag_2(iqid, eibus, enode, coeff)`

Use this API to add a participating bus voltage magnitude variable to a specified linear constraint depen-
dency equation in the working case. It may also be used to modify an existing record.
This API routine was first introduced in release 34.6.0.
Batch command syntax:
BAT_OPF_LNCEQN_VMAG_2 IQID EIBUS ENODE COEFF
Python command syntax:
ierr = opf_lnceqn_vmag_2(iqid, eibus, enode, coeff)
Fortran command syntax:
CALL OPF_LNCEQN_VMAG_2(IQID, EIBUS, ENODE, COEFF, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
Integer ENODE
The bus section number or the external node number of one of the
nodes in the bus section of interest. Specify 0 if bus is represented by
a single bus section. If 0 is specified and bus is represented by multi-
ple bus sections, then the data of the main parent bus and not that
of the bus sections will be changed. (input; Default of 0).
Real COEFF
value of the coefficient associated with the equation variable (input;
Default value of 1.0 if new record, current value otherwise).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
participating equation variable table is full
IERR = 3
invalid bus number
IERR = 4
bus not found
IERR = 5
invalid node number
IERR = 6
node not found in substation of bus
IERR = 7
node not connected to any bus section of bus
in substation
IERR = 8
prerequisite requirements for API are not met

---

## OPF_LOAD_INDV

**Python syntax**: `ierr = opf_load_indv(eibus, loadid, intgar)`

Use this API to add an individual OPF bus load data record to the working case. It may also be used to mod-
ify an existing bus load data record.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_LOAD_INDV   EIBUS  LOADID  INTGAR
Python command syntax:
ierr = opf_load_indv(eibus, loadid, intgar)
Fortran command syntax:
CALL OPF_LOAD_INDV(EIBUS, LOADID, INTGAR, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Character*2 LOADID
bus load identifier (input; no default allowed).
Integer INTGAR
adjustable bus load table cross reference number (input; Default val-
ue of 0 if new record, current value otherwise).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
specified load does not exist
IERR = 3
prerequisite requirements for API are not met

---

## OPF_LOAD_SUBSYS

**Python syntax**: `ierr = opf_load_subsys(sid, all, intgar)`

Use this API to add or modify all OPF bus load data records in a specified subsystem of the working case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_LOAD_SUBSYS   SID  ALL  INTGAR(1)  INTGAR(2)
Python command syntax:
ierr = opf_load_subsys(sid, all, intgar)
Fortran command syntax:
CALL OPF_LOAD_SUBSYS(SID, ALL, INTGAR, IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses, use existing data values.
ALL = 2
process all buses, use default data values.
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
bus load table cross reference number (de-
fault value of 0, current value otherwise)
INTGAR(2)
indicates which bus types should be
processed (default treatment same as value
of 0)
INTGAR(2) = 0
all buses in subsystem
INTGAR(2) = 1
only Type 1 buses in subsystem
INTGAR(2) = 2
only Type 2 and 3 buses in subsystem
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
prerequisite requirements for API are not met

---

## OPF_PERRSV_GEN

**Python syntax**: `ierr = opf_perrsv_gen(rsvid, eibus, genid)`

Use this API to add a participating generation reserve unit to a previously defined period reserve constraint
in the working case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_PERRSV_GEN   RSVID  EIBUS  GENID
Python command syntax:
ierr = opf_perrsv_gen(rsvid, eibus, genid)
Fortran command syntax:
CALL OPF_PERRSV_GEN(RSVID, EIBUS, GENID, IERR)
Where:
Integer RSVID
period reserve identifier (1 through 15) (input; no default allowed).
Integer EIBUS
bus number (input; no default allowed).
Character*2 GENID
machine identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid period reserve identifier specified
IERR = 2
invalid bus number specified
IERR = 3
specified machine does not exist
IERR = 4
specified unit does not have any generator re-
serve data defined
IERR = 5
specified unit is already participating in the
reserve constraint
IERR = 6
generator reserve participating unit table full
IERR = 7
prerequisite requirements for API are not met

---

## OPF_PERRSV_MAIN

**Python syntax**: `ierr = opf_perrsv_main(rsvid, status, realar)`

Use this API to add a period reserve constraint record to the working case. It may also be used to modify an
existing period reserve constraint record.
This API must be invoked prior to adding any participating generator reserve units (via OPF_PERRSV_GEN)
to a specified period reserve constraint.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_PERRSV_MAIN   RSVID  STATUS  REALAR(1)  REALAR(2)
Python command syntax:
ierr = opf_perrsv_main(rsvid, status, realar)
Fortran command syntax:
CALL OPF_PERRSV_MAIN(RSVID, STATUS, REALAR, IERR)
Where:
Integer RSVID
a valid period reserve identifier (1 through 15) (input; no default al-
lowed).
Integer STATUS
status of the period reserve constraint (input; default value of 1 if
new record, current value otherwise).
status = 0
out of service.
status = 1
in service.
Real REALAR (2)
array of 2 elements specifying The value for each is as follows(input).
REALAR(1)
reserve limit, in MW (default value of 0.0 if
new record, current value otherwise)
REALAR(2)
period, in minutes (default value of 9999.0 if
new record, current value otherwise)
Integer IERR
error code (output).
IERR = -1
non-fatal error occurred. Possible warning
messages are: - Invalid period reserve status
specified
IERR = 0
no error occurred
IERR = 1
invalid period reserve identifier specified
IERR = 2
prerequisite requirements for API are not met

---

## OPF_PERRSV_RESET

**Python syntax**: `ierr = opf_perrsv_reset(rsvid)`

Use this API to remove all generation reserve units associated with a particular period reserve constraint in
the working case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_OPF_PERRSV_RESET   RSVID
Python command syntax:
ierr = opf_perrsv_reset(rsvid)
Fortran command syntax:
CALL OPF_PERRSV_RESET(RSVID, IERR)
Where:
Integer RSVID
period reserve identifier (1 through 15) (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid period reserve identifier specified
IERR = 2
prerequisite requirements for API are not met

---

## PURGE_ALL_OPF_DATA

**Python syntax**: `ierr = purge_all_opf_data()`

Use this API to purge and re-initialize all OPF data records in the working case. Unlike the NEWOPF_API call,
any OPF data in the working case will be purged and re-initialized.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_ALL_OPF_DATA
Python command syntax:
ierr = purge_all_opf_data()
Fortran command syntax:
CALL PURGE_ALL_OPF_DATA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## PURGE_OPF_ADJBRX_INDV

**Python syntax**: `ierr = purge_opf_adjbrx_indv(eibus, ejbus, cktid)`

Use this API to purge an individual adjustable branch reactance data record from the working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_ADJBRX_INDV   EIBUS  EJBUS  CKTID
Python command syntax:
ierr = purge_opf_adjbrx_indv(eibus, ejbus, cktid)
Fortran command syntax:
CALL PURGE_OPF_ADJBRX_INDV_2(EIBUS, EJBUS, CKTID, IERR)
Where:
Integer EIBUS
from bus number (input; no default allowed).
Integer EJBUS
to bus number (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
specified branch does not exist
IERR = 3
prerequisite requirements for API are not met
IERR = 4
specified branch cannot be a transformer

---

## PURGE_OPF_ADJBRX_SUBSYS

**Python syntax**: `ierr = purge_opf_adjbrx_subsys(sid, all)`

Use this API to purge all OPF branch reactance data records from a specified subsystem of the working
case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_ADJBRX_SUBSYS   SID  ALL
Python command syntax:
ierr = purge_opf_adjbrx_subsys(sid, all)
Fortran command syntax:
CALL PURGE_OPF_ADJBRX_SUBSYS_2(SID, ALL, IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_ADJLOAD_TBL

**Python syntax**: `ierr = purge_opf_adjload_tbl(tbl)`

Use this API to purge an individual adjustable bus load table from the working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_ADJLOAD_TBL   TBL
Python command syntax:
ierr = purge_opf_adjload_tbl(tbl)
Fortran command syntax:
CALL PURGE_OPF_ADJLOAD_TBL_2(TBL, IERR)
Where:
Integer TBL
adjustable bus load table number (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
adjustable bus load table does not exist
IERR = 2
load table still referenced by bus load(s) -- un-
able to delete
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_ADJVAR_INDV

**Python syntax**: `ierr = purge_opf_adjvar_indv(eibus, shntid)`

This API routine is obsolete. It has been replaced by the API routine  purge_opf_adjvar_indv_3 .
Use this API to purge an individual OPF adjustable bus shunt data record from the working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_ADJVAR_INDV   EIBUS  SHNTID
Python command syntax:
ierr = purge_opf_adjvar_indv(eibus, shntid)
Fortran command syntax:
CALL PURGE_OPF_ADJVAR_INDV_2(EIBUS, SHNTID, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Character*2 SHNTID
bus shunt identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
adjustable bus shunt identifier is more than
two characters
IERR = 2
invalid bus number specified
IERR = 3
blank adjustable bus shunt identifier is invalid
IERR = 4
OPF adjustable bus shunt at bus not found
IERR = 5
prerequisite requirements for API are not met

---

## PURGE_OPF_ADJVAR_INDV_3

**Python syntax**: `ierr = purge_opf_adjvar_indv_3(eibus, enod, shntid)`

Use this API to purge an individual OPF adjustable bus shunt data record from the working case.
This API routine was first introduced in release 34.2.0.
Batch command syntax:
BAT_PURGE_OPF_ADJVAR_INDV_3   EIBUS  ENOD SHNTID
Python command syntax:
ierr = purge_opf_adjvar_indv_3(eibus, enod, shntid)
Fortran command syntax:
CALL PURGE_OPF_ADJVAR_INDV_3(EIBUS, ENOD, SHNTID, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Integer ENOD
The section number or the node number of one of the nodes in the
bus section of interest. Specify 0 (zero) if the bus is represented by
a single bus section. If 0 is specified and the bus is represented by
multiple bus sections, then the data of the parent bus and not that of
one of the bus sections is changed. (input).
Character*2 SHNTID
bus shunt identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
adjustable bus shunt identifier is more than
two characters
IERR = 2
invalid bus number specified
IERR = 3
blank adjustable bus shunt identifier is invalid
IERR = 4
OPF adjustable bus shunt at bus not found
IERR = 5
prerequisite requirements for API are not met
IERR = 6
bus not found
IERR = 7
invalid node number
IERR = 8
bus does not belong to a substation
IERR = 9
node is not found in the substation
IERR = 10
node is not connected to any bus section of
bus

---

## PURGE_OPF_ADJVAR_SUBSYS

**Python syntax**: `ierr = purge_opf_adjvar_subsys(sid, all, shntid)`

Use this API to purge all OPF adjustable bus shunt records from a specified subsystem of the working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_ADJVAR_SUBSYS   SID  ALL  SHNTID
Python command syntax:
ierr = purge_opf_adjvar_subsys(sid, all, shntid)
Fortran command syntax:
CALL PURGE_OPF_ADJVAR_SUBSYS_2(SID, ALL, SHNTID, IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Character*2 SHNTID
Adjustable bus shunt identifier. If blank then all adjustable bus
shunts in subsystem will be deleted. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
adjustable bus shunt identifier is more than
two characters
IERR = 2
invalid SID value or subsystem SID is not de-
fined
IERR = 3
invalid ALL value
IERR = 4
prerequisite requirements for API are not met

---

## PURGE_OPF_APDSP_TBL

**Python syntax**: `ierr = purge_opf_apdsp_tbl(tbl)`

Use this API to purge an individual active power dispatch table record from the working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_APDSP_TBL   TBL
Python command syntax:
ierr = purge_opf_apdsp_tbl(tbl)
Fortran command syntax:
CALL PURGE_OPF_APDSP_TBL_2(TBL, IERR)
Where:
Integer TBL
active power dispatch table number (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
active power dispatch table does not exist
IERR = 2
active power dispatch table still referenced --
unable to delete
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_BRFLW_3WT

**Python syntax**: `ierr = purge_opf_brflw_3wt(eibus, ejbus, ekbus, cktid, bflwid)`

Use this API to purge an individual flow constraint record of a three-winding transformer from the working
case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_BRFLW_3WT   EIBUS  EJBUS  EKBUS  CKTID  BFLWID
Python command syntax:
ierr = purge_opf_brflw_3wt(eibus, ejbus, ekbus, cktid, bflwid)
Fortran command syntax:
CALL PURGE_OPF_BRFLW_3WT_2(EIBUS, EJBUS, EKBUS, CKTID, BFLWID, IERR)
Where:
Integer EIBUS
from bus of the winding from which the flow constraint is being
purged (input; no default allowed).
Integer EJBUS
to bus number (input; no default allowed).
Integer EKBUS
third bus number (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Character*1 BFLWID
branch flow constraint identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
specified three-winding transformer does not
exist
IERR = 3
specified winding of three-winding trans-
former not found
IERR = 4
prerequisite requirements for API are not met

---

## PURGE_OPF_BRFLW_BRN

**Python syntax**: `ierr = purge_opf_brflw_brn(eibus, ejbus, cktid, bflwid)`

Use this API to purge an individual branch or two-winding transformer flow constraint record from the
working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_BRFLW_BRN   EIBUS  EJBUS  CKTID  BFLWID
Python command syntax:
ierr = purge_opf_brflw_brn(eibus, ejbus, cktid, bflwid)
Fortran command syntax:
CALL PURGE_OPF_BRFLW_BRN_2(EIBUS, EJBUS, CKTID, BFLWID, IERR)
Where:
Integer EIBUS
from bus number (input; no default allowed).
Integer EJBUS
to bus number (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Character*1 BFLWID
branch flow constraint identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
specified branch does not exist
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_BRFLW_SUBSYS

**Python syntax**: `ierr = purge_opf_brflw_subsys(sid, all, bflwid)`

Use this API to purge all branch flow data records in a specified subsystem in the working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_BRFLW_SUBSYS   SID  ALL  BFLWID
Python command syntax:
ierr = purge_opf_brflw_subsys(sid, all, bflwid)
Fortran command syntax:
CALL PURGE_OPF_BRFLW_SUBSYS_2(SID, ALL, BFLWID, IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Character*1 BFLWID
branch flow identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_BUS_INDV

**Python syntax**: `ierr = purge_opf_bus_indv(eibus)`

This API routine is obsolete. It has been replaced by the API routine  purge_opf_bus_indv_3 .
Use this API to purge (re-initialize) OPF bus voltage magnitude data for an individual record in the working
case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_BUS_INDV   EIBUS
Python command syntax:
ierr = purge_opf_bus_indv(eibus)
Fortran command syntax:
CALL PURGE_OPF_BUS_INDV_2(EIBUS, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
prerequisite requirements for API are not met

---

## PURGE_OPF_BUS_INDV_3

**Python syntax**: `ierr = purge_opf_bus_indv_3(eibus, enod)`

Use this API to purge (re-initialize) OPF bus voltage magnitude data for an individual bus or bus section
record in the working case.
This API routine was first introduced in release 34.2.0.
Batch command syntax:
BAT_PURGE_OPF_BUS_INDV_3   EIBUS ENOD
Python command syntax:
ierr = purge_opf_bus_indv_3(eibus, enod)
Fortran command syntax:
CALL PURGE_OPF_BUS_INDV_3(EIBUS, ENOD, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Integer ENOD
The bus section number or the external node number of one of the
nodes in the bus sections of interest. Specify 0 if bus is represent-
ed by a single bus section. If 0 is specified and bus is represented by
multiple bus sections, then the data of parent bus and not that of
one of the bus sections is changed. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
prerequisite requirements for API are not met

---

## PURGE_OPF_BUS_SUBSYS

**Python syntax**: `ierr = purge_opf_bus_subsys(sid, all)`

Use this API to purge (re-initialize) OPF bus attribute data for all records in a specified subsystem of the
working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_BUS_SUBSYS   SID  ALL
Python command syntax:
ierr = purge_opf_bus_subsys(sid, all)
Fortran command syntax:
CALL PURGE_OPF_BUS_SUBSYS_2(SID, ALL, IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses, use existing data values.
ALL = 2
process all buses, use default data values.
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_CSTTBL_LIN

**Python syntax**: `ierr = purge_opf_csttbl_lin(tbl)`

Use this API to purge an optimal power flow linear cost curve record from the working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_CSTTBL_LIN   TBL
Python command syntax:
ierr = purge_opf_csttbl_lin(tbl)
Fortran command syntax:
CALL PURGE_OPF_CSTTBL_LIN_2(TBL, IERR)
Where:
Integer TBL
linear cost curve table number (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear cost table does not exist
IERR = 2
prerequisite requirements for API are not met

---

## PURGE_OPF_CSTTBL_POLY

**Python syntax**: `ierr = purge_opf_csttbl_poly(tbl)`

Use this API to purge an optimal power flow polynomial and exponential cost curve record from the work-
ing case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_CSTTBL_POLY   TBL
Python command syntax:
ierr = purge_opf_csttbl_poly(tbl)
Fortran command syntax:
CALL PURGE_OPF_CSTTBL_POLY_2(TBL, IERR)
Where:
Integer TBL
polynomial and exponential cost curve table number (input; no de-
fault allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified polynomial cost table does not exist
IERR = 2
prerequisite requirements for API are not met

---

## PURGE_OPF_CSTTBL_QUAD

**Python syntax**: `ierr = purge_opf_csttbl_quad(tbl)`

Use this API to purge an optimal power flow quadratic cost curve record from the working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_CSTTBL_QUAD   TBL
Python command syntax:
ierr = purge_opf_csttbl_quad(tbl)
Fortran command syntax:
CALL PURGE_OPF_CSTTBL_QUAD_2(TBL, IERR)
Where:
Integer TBL
quadratic cost curve table number (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified quadratic cost table does not exist
IERR = 2
prerequisite requirements for API are not met

---

## PURGE_OPF_GENDSP_INDV

**Python syntax**: `ierr = purge_opf_gendsp_indv(eibus, genid)`

Use this API to purge generator dispatch data for an individual record from the working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_GENDSP_INDV   EIBUS  GENID
Python command syntax:
ierr = purge_opf_gendsp_indv(eibus, genid)
Fortran command syntax:
CALL PURGE_OPF_GENDSP_INDV_2(EIBUS, GENID, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Character*2 GENID
machine identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
specified machine does not exist
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_GENDSP_SUBSYS

**Python syntax**: `ierr = purge_opf_gendsp_subsys(sid, all)`

Use this API to purge generator dispatch data for all records from a specified subsystem of the working
case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_GENDSP_SUBSYS   SID  ALL
Python command syntax:
ierr = purge_opf_gendsp_subsys(sid, all)
Fortran command syntax:
CALL PURGE_OPF_GENDSP_SUBSYS_2(SID, ALL, IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses, use existing data values.
ALL = 2
process all buses, use default data values.
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_GENRSV_INDV

**Python syntax**: `ierr = purge_opf_genrsv_indv(eibus, genid)`

Use this API to purge an individual optimal power flow generator reserve data record from the working
case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_GENRSV_INDV   EIBUS  GENID
Python command syntax:
ierr = purge_opf_genrsv_indv(eibus, genid)
Fortran command syntax:
CALL PURGE_OPF_GENRSV_INDV_2(EIBUS, GENID, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Character*2 GENID
machine identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
specified machine does not exist
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_GENRSV_SUBSYS

**Python syntax**: `ierr = purge_opf_genrsv_subsys(sid, all)`

Use this API to purge all OPF generator reserve records in a specified subsystem from the working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_GENRSV_SUBSYS   SID  ALL
Python command syntax:
ierr = purge_opf_genrsv_subsys(sid, all)
Fortran command syntax:
CALL PURGE_OPF_GENRSV_SUBSYS_2(SID, ALL, IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_GEN_RCAP_INDV

**Python syntax**: `ierr = purge_opf_gen_rcap_indv(eibus, genid)`

Use this API to purge an individual OPF generation reactive capability data record from the working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_GEN_RCAP_INDV   EIBUS  GENID
Python command syntax:
ierr = purge_opf_gen_rcap_indv(eibus, genid)
Fortran command syntax:
CALL PURGE_OPF_GEN_RCAP_INDV_2(EIBUS, GENID, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Character*2 GENID
machine identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
specified machine does not exist
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_GEN_RCAP_SUBSYS

**Python syntax**: `ierr = purge_opf_gen_rcap_subsys(sid, all)`

Use this API to purge all OPF generator reactive capability records in a specified subsystem from the work-
ing case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_GEN_RCAP_SUBSYS   SID  ALL
Python command syntax:
ierr = purge_opf_gen_rcap_subsys(sid, all)
Fortran command syntax:
CALL PURGE_OPF_GEN_RCAP_SUBSYS_2(SID, ALL, IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_INTFLW

**Python syntax**: `ierr = purge_opf_intflw(ifid)`

Use this API to purge an OPF interface flow constraint record, including all of its participating branches,
from the working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_INTFLW   IFID
Python command syntax:
ierr = purge_opf_intflw(ifid)
Fortran command syntax:
CALL PURGE_OPF_INTFLW_2(IFID, IERR)
Where:
Integer IFID
interface flow identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
interface flow identifier not found
IERR = 2
unable to remove interface flow record due to
participation in linear constraint record
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_INTFLW_3WT

**Python syntax**: `ierr = purge_opf_intflw_3wt(ifid, eibus, ejbus, ekbus, cktid)`

Use this API to remove a participating three-winding transformer winding from a specified OPF interface
flow constraint in the working case.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_PURGE_OPF_INTFLW_3WT   IFID  EIBUS  EJBUS  EKBUS  CKTID
Python command syntax:
ierr = purge_opf_intflw_3wt(ifid, eibus, ejbus, ekbus, cktid)
Fortran command syntax:
CALL PURGE_OPF_INTFLW_3WT(IFID, EIBUS, EJBUS, EKBUS, CKTID, IERR)
Where:
Integer IFID
interface flow identifier (input; no default allowed).
Integer EIBUS
from bus number The value of EIBUS indicates the from bus of the
winding to be removed from the flow constraint (input; no default al-
lowed).
Integer EJBUS
to bus number (input; no default allowed).
Integer EKBUS
third bus number (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid interface flow identifier specified
IERR = 2
invalid bus number specified
IERR = 3
specified three-winding transformer does not
exist
IERR = 4
prerequisite requirements for API are not met

---

## PURGE_OPF_INTFLW_BRN

**Python syntax**: `ierr = purge_opf_intflw_brn(ifid, eibus, ejbus, cktid)`

Use this API to remove a participating branch from a specified OPF interface flow constraint in the working
case.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_PURGE_OPF_INTFLW_BRN   IFID  EIBUS  EJBUS  CKTID
Python command syntax:
ierr = purge_opf_intflw_brn(ifid, eibus, ejbus, cktid)
Fortran command syntax:
CALL PURGE_OPF_INTFLW_BRN(IFID, EIBUS, EJBUS, CKTID, IERR)
Where:
Integer IFID
interface flow identifier (input; no default allowed).
Integer EIBUS
from bus number (input; no default allowed).
Integer EJBUS
to bus number (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid interface flow identifier specified
IERR = 2
invalid bus number specified
IERR = 3
specified branch does not exist
IERR = 4
prerequisite requirements for API are not met

---

## PURGE_OPF_LNCEQN

**Python syntax**: `ierr = purge_opf_lnceqn(iqid)`

Use this API to purge an OPF linear constraint dependency record, including all of its participating vari-
ables, from the working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_LNCEQN   IQID
Python command syntax:
ierr = purge_opf_lnceqn(iqid)
Fortran command syntax:
CALL PURGE_OPF_LNCEQN_2(IQID, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
linear constraint equation number not found
IERR = 2
prerequisite requirements for API are not met

---

## PURGE_OPF_LNCEQN_ADJLOAD

**Python syntax**: `ierr = purge_opf_lnceqn_adjload(iqid, itbl)`

Use this API to remove a participating adjustable bus load variable from a specified OPF linear constraint
dependency equation in the working case.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_PURGE_OPF_LNCEQN_ADJLOAD   IQID  ITBL
Python command syntax:
ierr = purge_opf_lnceqn_adjload(iqid, itbl)
Fortran command syntax:
CALL PURGE_OPF_LNCEQN_ADJLOAD(IQID, ITBL, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer ITBL
adjustable bus load table identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
specified adjustable bus load table does not
exist
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_LNCEQN_ADJVAR

**Python syntax**: `ierr = purge_opf_lnceqn_adjvar(iqid, eibus, shntid)`

Use this API to remove a participating adjustable bus shunt variable from a specified OPF linear constraint
dependency equation in the working case.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_PURGE_OPF_LNCEQN_ADJVAR   IQID  EIBUS  SHNTID
Python command syntax:
ierr = purge_opf_lnceqn_adjvar(iqid, eibus, shntid)
Fortran command syntax:
CALL PURGE_OPF_LNCEQN_ADJVAR(IQID, EIBUS, SHNTID, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
Character*2 SHNTID
adjustable bus shunt identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
invalid bus number specified
IERR = 3
specified adjustable bus shunt does not exist
IERR = 4
prerequisite requirements for API are not met

---

## PURGE_OPF_LNCEQN_BRFLOW

**Python syntax**: `ierr = purge_opf_lnceqn_brflow(iqid, eibus, ejbus, ekbus, cktid, flwid)`

Use this API to remove a participating branch flow variable from a specified OPF linear constraint depen-
dency equation in the working case.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_PURGE_OPF_LNCEQN_BRFLOW   IQID  EIBUS  EJBUS  EKBUS  CKTID  FLWID
Python command syntax:
ierr = purge_opf_lnceqn_brflow(iqid, eibus, ejbus, ekbus, cktid, flwid)
Fortran command syntax:
CALL PURGE_OPF_LNCEQN_BRFLOW(IQID, EIBUS, EJBUS, EKBUS, CKTID, FLWID,
IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
from bus number (input; no default allowed).
Integer EJBUS
to bus number (input; no default allowed).
Integer EKBUS
third bus number for a three-winding transformer and zero for a two-
winding transformer (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Character*1 FLWID
branch flow identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
invalid bus number specified
IERR = 3
specified branch/transformer does not exist
IERR = 4
specified three-winding transformer does not
exist
IERR = 5
flow constraint does not exist at the specified
branch
IERR = 6
flow constraint does not exist at the specified
three-winding transformer
IERR = 7
prerequisite requirements for API are not met

---

## PURGE_OPF_LNCEQN_INTFLOW

**Python syntax**: `ierr = purge_opf_lnceqn_intflow(iqid, itbl)`

Use this API to remove a participating interface flow constraint variable from a specified OPF linear con-
straint dependency equation in the working case.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_PURGE_OPF_LNCEQN_INTFLOW   IQID  ITBL
Python command syntax:
ierr = purge_opf_lnceqn_intflow(iqid, itbl)
Fortran command syntax:
CALL PURGE_OPF_LNCEQN_INTFLOW(IQID, ITBL, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer ITBL
interface flow identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
specified interface identifier does not exist
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_LNCEQN_PGEN

**Python syntax**: `ierr = purge_opf_lnceqn_pgen(iqid, itbl)`

Use this API to remove a participating active power dispatch variable from a specified OPF linear constraint
dependency equation in the working case.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_PURGE_OPF_LNCEQN_PGEN   IQID  ITBL
Python command syntax:
ierr = purge_opf_lnceqn_pgen(iqid, itbl)
Fortran command syntax:
CALL PURGE_OPF_LNCEQN_PGEN(IQID, ITBL, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer ITBL
active power dispatch table number (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
invalid active power dispatch table number
specified
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_LNCEQN_QGEN

**Python syntax**: `ierr = purge_opf_lnceqn_qgen(iqid, eibus, genid)`

Use this API to remove a participating reactive power dispatch variable from a specified OPF linear con-
straint dependency equation in the working case.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_PURGE_OPF_LNCEQN_QGEN   IQID  EIBUS  GENID
Python command syntax:
ierr = purge_opf_lnceqn_qgen(iqid, eibus, genid)
Fortran command syntax:
CALL PURGE_OPF_LNCEQN_QGEN(IQID, EIBUS, GENID, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
Character*2 GENID
machine identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
specified bus does not exist
IERR = 3
specified machine does not exist at bus
IERR = 4
prerequisite requirements for API are not met

---

## PURGE_OPF_LNCEQN_SWSHUNT

**Python syntax**: `ierr = purge_opf_lnceqn_swshunt(iqid, eibus)`

This API routine is obsolete. It has been replaced by the API routine  purge_opf_lnceqn_swshunt_2 .
Use this API to remove a participating switched shunt variable from a specified OPF linear constraint de-
pendency equation in the working case.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_PURGE_OPF_LNCEQN_SWSHUNT   IQID  EIBUS
Python command syntax:
ierr = purge_opf_lnceqn_swshunt(iqid, eibus)
Fortran command syntax:
CALL PURGE_OPF_LNCEQN_SWSHUNT(IQID, EIBUS, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
Integer IERR
error code (output).

---

## PURGE_OPF_LNCEQN_SWSHUNT_2

**Python syntax**: `ierr = purge_opf_lnceqn_swshunt_2(iqid, eibus, swshid)`

Use this API to remove a participating switched shunt variable from a specified OPF linear constraint de-
pendency equation in the working case.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_PURGE_OPF_LNCEQN_SWSHUNT_2   IQID  EIBUS SWSHID
Python command syntax:
ierr = purge_opf_lnceqn_swshunt_2(iqid, eibus, swshid)
Fortran command syntax:
CALL PURGE_OPF_LNCEQN_SWSHUNT_2(IQID, EIBUS, SWSHID, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
character*2 SWSHID
Switched shunt identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
invalid bus number specified
IERR = 3
specified switched shunt does not exist
IERR = 4
prerequisite requirements for API are not met

---

## PURGE_OPF_LNCEQN_TRAN

**Python syntax**: `ierr = purge_opf_lnceqn_tran(iqid, eibus, ejbus, ekbus, cktid)`

Use this API to remove a participating transformer control variable from a specified OPF linear constraint
dependency equation in the working case.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_PURGE_OPF_LNCEQN_TRAN   IQID  EIBUS  EJBUS  EKBUS  CKTID
Python command syntax:
ierr = purge_opf_lnceqn_tran(iqid, eibus, ejbus, ekbus, cktid)
Fortran command syntax:
CALL PURGE_OPF_LNCEQN_TRAN(IQID, EIBUS, EJBUS, EKBUS, CKTID, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
from bus number (input; no default allowed).
Integer EJBUS
to bus number (input; no default allowed).
Integer EKBUS
third bus number if a three-winding transformer is specified and zero
for a two-winding transformer (input; no default allowed).
Character*2 CKTID
circuit identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
invalid bus number specified
IERR = 3
specified branch/transformer does not exist
IERR = 4
specified three-winding transformer does not
exist
IERR = 5
specified branch is not a transformer
IERR = 6
specified branch is not a three-winding trans-
former
IERR = 7
prerequisite requirements for API are not met

---

## PURGE_OPF_LNCEQN_VANG

**Python syntax**: `ierr = purge_opf_lnceqn_vang(iqid, eibus)`

This API routine is obsolete. It has been replaced by the API routine  purge_opf_lnceqn_vang_2 .
Use this API to remove a participating bus voltage angle variable from a specified OPF linear constraint de-
pendency equation in the working case.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_PURGE_OPF_LNCEQN_VANG   IQID  EIBUS
Python command syntax:
ierr = purge_opf_lnceqn_vang(iqid, eibus)
Fortran command syntax:
CALL PURGE_OPF_LNCEQN_VANG(IQID, EIBUS, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
invalid bus number specified
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_LNCEQN_VANG_2

**Python syntax**: `ierr = purge_opf_lnceqn_vang_2(iqid, eibus, enode)`

Use this API to remove a participating bus voltage angle variable from a specified OPF linear constraint de-
pendency equation in the working case.
This API routine was first introduced in release 34.6.0.
Batch command syntax:
BAT_PURGE_OPF_LNCEQN_VANG_2   IQID  EIBUS ENODE
Python command syntax:
ierr = purge_opf_lnceqn_vang_2(iqid, eibus, enode)
Fortran command syntax:
CALL PURGE_OPF_LNCEQN_VANG_2(IQID, EIBUS, ENODE, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
Integer ENODE
The bus section number or the external node number of one of the
nodes in the bus section of interest. Specify 0 if bus is represented by
a single bus section. If 0 is specified and bus is represented by multi-
ple bus sections, the data of the parent bus and not that of the bus
sections will be changed. (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
invalid bus number
IERR = 3
prerequisite requirements for API are not met
IERR = 4
bus not found
IERR = 5
invalid node number
IERR = 6
node not found in substation of bus
IERR = 7
node not connected to any bus section of bus
in substation

---

## PURGE_OPF_LNCEQN_VMAG

**Python syntax**: `ierr = purge_opf_lnceqn_vmag(iqid, eibus)`

This API routine is obsolete. It has been replaced by the API routine  purge_opf_lnceqn_vmag_2 .
Use this API to remove a participating bus voltage magnitude variable from a specified OPF linear con-
straint dependency equation in the working case.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_PURGE_OPF_LNCEQN_VMAG   IQID  EIBUS
Python command syntax:
ierr = purge_opf_lnceqn_vmag(iqid, eibus)
Fortran command syntax:
CALL PURGE_OPF_LNCEQN_VMAG(IQID, EIBUS, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
invalid bus number specified
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_LNCEQN_VMAG_2

**Python syntax**: `ierr = purge_opf_lnceqn_vmag_2(iqid, eibus, enode)`

Use this API to remove a participating bus voltage magnitude variable from a specified OPF linear con-
straint dependency equation in the working case.
This API routine was first introduced in release 34.6.0.
Batch command syntax:
BAT_PURGE_OPF_LNCEQN_VMAG_2   IQID  EIBUS ENODE
Python command syntax:
ierr = purge_opf_lnceqn_vmag_2(iqid, eibus, enode)
Fortran command syntax:
CALL PURGE_OPF_LNCEQN_VMAG_2(IQID, EIBUS, ENODE, IERR)
Where:
Integer IQID
linear constraint equation identification number (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
Integer ENODE
The bus section number or the external node number of one of the
nodes in the bus section of interest. Specify 0 if bus is represented by
a single bus section. If 0 is specified and bus is represented by multi-
ple bus sections, the data of the parent bus and not that of the bus
sections will be changed. (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
specified linear constraint equation does not
exist
IERR = 2
invalid bus number
IERR = 3
prerequisite requirements for API are not met
IERR = 4
bus not found
IERR = 5
invalid node number
IERR = 6
node not found in substation of bus
IERR = 7
node not connected to any bus section of bus
in substation

---

## PURGE_OPF_LOAD_INDV

**Python syntax**: `ierr = purge_opf_load_indv(eibus, loadid)`

Use this API to purge (re-initialize) an individual OPF bus load data record from the working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_LOAD_INDV   EIBUS  LOADID
Python command syntax:
ierr = purge_opf_load_indv(eibus, loadid)
Fortran command syntax:
CALL PURGE_OPF_LOAD_INDV_2(EIBUS, LOADID, IERR)
Where:
Integer EIBUS
bus number (input; no default allowed).
Character*2 LOADID
bus load identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid bus number specified
IERR = 2
specified load does not exist
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_LOAD_SUBSYS

**Python syntax**: `ierr = purge_opf_load_subsys(sid, all)`

Use this API to purge (re-initialize) all OPF bus load data records in a specified subsystem of the working
case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_LOAD_SUBSYS   SID  ALL
Python command syntax:
ierr = purge_opf_load_subsys(sid, all)
Fortran command syntax:
CALL PURGE_OPF_LOAD_SUBSYS_2(SID, ALL, IERR)
Where:
Integer SID
a valid subsystem ID from 0 to 11. A subsystem must have been pre-
viously defined (input; no default allowed).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only specified buses.
ALL = 1
process all buses.
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid SID value or subsystem SID is not de-
fined
IERR = 2
invalid ALL value
IERR = 3
prerequisite requirements for API are not met

---

## PURGE_OPF_PERRSV

**Python syntax**: `ierr = purge_opf_perrsv(rsvid)`

Use this API to purge an OPF period reserve constraint record and its association with participating reserve
units from the working case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PURGE_OPF_PERRSV   RSVID
Python command syntax:
ierr = purge_opf_perrsv(rsvid)
Fortran command syntax:
CALL PURGE_OPF_PERRSV_2(RSVID, IERR)
Where:
Integer RSVID
a valid period reserve identifier (1 through 15) (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid period reserve identifier specified
IERR = 2
prerequisite requirements for API are not met

---

## PURGE_OPF_PERRSV_GEN

**Python syntax**: `ierr = purge_opf_perrsv_gen(rsvid, eibus, genid)`

Use this API to remove a participating period reserve unit from a specified OPF period reserve constraint.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_PURGE_OPF_PERRSV_GEN   RSVID  EIBUS  GENID
Python command syntax:
ierr = purge_opf_perrsv_gen(rsvid, eibus, genid)
Fortran command syntax:
CALL PURGE_OPF_PERRSV_GEN(RSVID, EIBUS, GENID, IERR)
Where:
Integer RSVID
a valid period reserve identifier (1 through 15) (input; no default al-
lowed).
Integer EIBUS
bus number (input; no default allowed).
Character*2 GENID
machine identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
period reserve constraint does not exist
IERR = 2
bus not found
IERR = 3
machine not found
IERR = 4
machine does not have generator reserve da-
ta defined
IERR = 5
prerequisite requirements for API are not met
Optimal Power Flow Data Changing APIs contains API routines specific to adding, modifying, and deleting
optimal power flow data.
Chapter 4
Fault Analysis
This chapter describes the API routines used in PSS®E Fault Analysis, also called PSS®E Short Circuit.

---

