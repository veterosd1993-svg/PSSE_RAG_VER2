# Chapter 8. Dynamics Simulation

Total functions: 366

---

## ADDMODELLIBRARY

**Python syntax**: `ierr = addmodellibrary(libraryname)`

8.1. Dynamic Simulation Operation
Dynamic Simulation Operation contains API routines that deals with general operations of dynamics simu-
lation functions, including option settings and reports.
8.1.1. ADDMODELLIBRARY
Use this API to add a library to the list to be searched for library models.
This API routine was first introduced in release 30.3.0.
Batch command syntax:
BAT_ADDMODELLIBRARY  LIBRARYNAME
Python command syntax:
ierr = addmodellibrary(libraryname)
Fortran command syntax:
CALL ADDMODELLIBRARY(LIBRARYNAME, IERR)
Where:
Character*260 LIBRARYNAME
name of the library of model programs (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
library not found
IERR = 2
library load failed
IERR = 3
prerequisite requirements for API are not met

---

## ASTR

**Python syntax**: `ierr = astr(option, maxderiv, perturb, nstate, minstate, maxstate,`

Use this API to calculate and replicates the state variable system matrices in the form required by the Linear
Dynamic Analysis Program, LSYSAN (activity ASTR).
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_ASTR  OPTION  MAXDERIV  PERTURB  NSTATE  MINSTATE(1)..MINSTATE(NSTATE)
MAXSTATE(1)..MAXSTATE(NSTATE)  NOUTPUT  MINCHAN(1)..MINCHAN(NOUTPUT)
MAXCHAN(1)..MAXCHAN(NOUTPUT)  NINPUT  INTYPE(1)..INTYPE(NINPUT)
INPERT(1)..INPERT(NINPUT)  INBUS(1)..INBUS(NINPUT)
INMCID(1)..INMCID(NINPUT)  INIDENT(1)..INIDENT(NINPUT)  OUTFILE
Python command syntax:
ierr = astr(option, maxderiv, perturb, nstate, minstate, maxstate,
noutput, minchan, maxchan, ninput, intype, inpert, inbus, inmcid,
inident, outfile)
Fortran command syntax:
CALL ASTRAPI(OPTION, MAXDERIV, PERTURB, NSTATE, MINSTATE, MAXSTATE,
NOUTPUT, MINCHAN, MAXCHAN, NINPUT, INTYPE, INPERT, INBUS, INMCID,
INIDENT, OUTFILE, IERR)
Where:
Integer OPTION
network solution convergence monitor option (input; 0 by default).
OPTION = 1
automatically print the convergence monitor.
OPTION = 0
print the convergence monitor only if it is en-
abled via the CM interrupt control code.
Real MAXDERIV
largest derivative threshold for considering that the initialization re-
flects a steady-state condition (input; 0.01).
Real PERTURB
amount by which the specified state variables are to be perturbed
(input; 0.01).
Integer NSTATE
number of state variable ranges defining those state variables that
are to be perturbed; 0 to include all STATEs (input; 0 by default).
Integer MINSTATE (NSTATE)
a list of starting STATE indices defining the ranges of state variables
to be perturbed; ignored if NSTATE = 0 (input; no default allowed).
Integer MAXSTATE (NSTATE)
a list of ending STATE indices defining the ranges of state variables to
be perturbed; ignored if NSTATE = 0 (input; no default allowed).
Integer NOUTPUT
number of channel ranges defining those output channels that are to
be included in the system output vector; 0 to use the first 'NCHAN' or
50, whichever is less (input; 0 by default).
Integer MINCHAN (NOUTPUT)
a list of starting channel indices defining the ranges of output chan-
nels to be included in the system output vector; ignored if NOUTPUT
= 0 (input; no default allowed).
Integer MAXCHAN (NOUTPUT)
a list of ending channel indices defining the ranges of output chan-
nels to be included in the system output vector; ignored if NOUTPUT
= 0 (input; no default allowed).
Integer NINPUT
number of system variables that are to be perturbed (input; 0 by de-
fault).
Integer INTYPE (NINPUT)
a list of variable type codes; ignored if NINPUT = 0 (input; no default
allowed).
INTYPE = 1
EFD, generator main field voltage (pu)
INTYPE = 2
PMECH, turbine mechanical power (pu on
MBASE)
INTYPE = 3
VOTHSG, stabilizer output signal (pu)
INTYPE = 4
VREF, voltage regulator voltage setpoint (pu)
INTYPE = 5
VAR
Real INPERT (NINPUT)
a list of perturbation factors to be applied to those system variables
that are to be perturbed; ignored if NINPUT = 0 (input; PERTURB).
Integer INBUS (NINPUT)
a list of buses (when the corresponding INTYPE is 1 through 4) and/
or VAR indices (when the corresponding INTYPE is 5) used to define
those system variables that are to be perturbed; ignored if NINPUT =
0 (input; no default allowed).
Character*2 INMCID (NINPUT)
a list of machine identifiers used to define those system variables
that are to be perturbed (when the corresponding INTYPE is 1
through 4; ignored when the corresponding INTYPE is 5); ignored if
NINPUT = 0 (input; '1' by default).
Character*32 INIDENT (NINPUT)
a list of text strings used to identify those system variables that are to
be perturbed; ignored if NINPUT = 0. If a blank identifier is specified,
the ASTR API provides an appropriate identifier (input; blank by de-
fault).
Character*260 OUTFILE
name of the Matrix Output File into which the results of this API's cal-
culation are to be placed; this file may then be used as to the LSYSAN
program (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
generators are not converted
IERR = 2
invalid OPTION value
IERR = 3
invalid MAXDERIV value
IERR = 4
invalid PERTURB value
IERR = 5
derivative threshold exceeded--not in steady
state
IERR = 6
invalid code of input to be perturbed
IERR = 7
invalid perturbation amount
IERR = 8
machine is out-of-service
IERR = 9
invalid VAR index
IERR = 10
attempting to select more STATEs than are in
the system model
IERR = 11
too many channels selected
IERR = 12
prior initialization modified the loads--pick up
original converted case
IERR = 13
error opening OUTFILE
IERR = 14
prerequisite requirements for API are not met

---

## AULIST

**Python syntax**: `ierr = aulist(sid, all, status)`

Use this API to list auxiliary signal models that inject signals into dc lines or FACTS devices connected to
subsystem buses, along with their storage locations in the dynamics data arrays.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_AULIST SID ALL STATUS
Python command syntax:
ierr = aulist(sid, all, status)
Fortran command syntax:
CALL AULIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
a valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS
active/bypassed flag (input; 0 by default).
STATUS = 0
active and bypassed models
STATUS = 1
active models only
STATUS = 2
bypassed models only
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## CHANGE_CHANNEL_OUT_FILE

**Python syntax**: `ierr = change_channel_out_file(outfile)`

Use this API to modify the dynamic simulation channel output filename in dynamics working memory (see
PSSE Program Operation Manual, activity ALTR).
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CHANGE_CHANNEL_OUT_FILE  OUTFILE
Python command syntax:
ierr = change_channel_out_file(outfile)
Fortran command syntax:
CALL CHANGE_CHANNEL_OUT_FILE(OUTFILE, IERR)
Where:
Character*260 OUTFILE
name of the Channel Output File (blank to bypass recording of the
output channel values in a Channel Output File) (input; blank by de-
fault).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
error occurred
IERR = 1
error opening OUTFILE
IERR = 2
prerequisite requirements for API are not met
IERR = -1
warnings: - None

---

## CHANGE_CHRICN

**Python syntax**: `ierr = change_chricn(number, newval)`

Use this API to change the value of an element of the CHRICN array (a character ICON). The element is
specified relative to the beginning of the CHRICN array.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_CHANGE_CHRICN  NUMBER  'NEWVAL'
Python command syntax:
ierr = change_chricn(number, newval)
Fortran command syntax:
CALL CHANGE_CHRICN(NUMBER, NEWVAL, IERR)
Where:
Integer NUMBER
CHRICN number or array index (must be between 1 and the number
of ICONs allowed at the present size level of PSSE) (input; no default
allowed).
Character*12 NEWVAL
new value to be assigned to CHRICN (NUMBER) (input; blank by de-
fault).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid CHRICN index
IERR = 2
prerequisite requirements for API are not met

---

## CHANGE_CON

**Python syntax**: `ierr = change_con(number, newval)`

Use this API to change the value of an element of the CON array. The element is specified relative to the
beginning of the CON array.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_CHANGE_CON  NUMBER  NEWVAL
Python command syntax:
ierr = change_con(number, newval)
Fortran command syntax:
CALL CHANGE_CON(NUMBER, NEWVAL, IERR)
Where:
Integer NUMBER
CON number or array index (must be between 1 and the number of
CONs allowed at the present size level of PSSE) (input; no default al-
lowed).
Real NEWVAL
new value to be assigned to CON (NUMBER) (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid CON index
IERR = 2
prerequisite requirements for API are not met

---

## CHANGE_GREF

**Python syntax**: `ierr = change_gref(ibus, id, newval)`

Use this API to change the value of the element of the GREF (governor reference) array associated with a
specified machine.
This API routine was first introduced in release 31.0.2.
Batch command syntax:
BAT_CHANGE_GREF  IBUS  'ID'  NEWVAL
Python command syntax:
ierr = change_gref(ibus, id, newval)
Fortran command syntax:
CALL CHANGE_GREF(IBUS, ID, NEWVAL, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Real NEWVAL
new value to be assigned to the GREF array entry associated with ma-
chine ID at bus IBUS (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
bus not found
IERR = 2
machine not found
IERR = 3
prerequisite requirements for API are not met
IERR = -1
warnings - one or more of: - This machine is
not a synchronous machine - No turbine-gov-
ernor model at this machine - Turbine-gover-
nor model at this machine is bypassed - Ma-
chine is out of service - Bus is disconnected -
Bus is not a generator bus

---

## CHANGE_ICON

**Python syntax**: `ierr = change_icon(number, newval)`

Use this API to change the value of an element of the ICON array (an integer ICON). The element is speci-
fied relative to the beginning of the ICON array.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_CHANGE_ICON  NUMBER  NEWVAL
Python command syntax:
ierr = change_icon(number, newval)
Fortran command syntax:
CALL CHANGE_ICON(NUMBER, NEWVAL, IERR)
Where:
Integer NUMBER
ICON number or array index (must be between 1 and the number of
ICONs allowed at the present size level of PSSE) (input; no default al-
lowed).
Integer NEWVAL
new value to be assigned to ICON (NUMBER) (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid ICON index
IERR = 2
prerequisite requirements for API are not met

---

## CHANGE_PREF

**Python syntax**: `ierr = change_pref(ibus, id, newval)`

Use this API to change the value of PREF (Plant Controller active power reference) associated with a speci-
fied renewable machine.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_CHANGE_PREF  IBUS  'ID'  NEWVAL
Python command syntax:
ierr = change_pref(ibus, id, newval)
Fortran command syntax:
CALL CHANGE_PREF(IBUS, ID, NEWVAL, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Real NEWVAL
new value to be assigned to the PREF associated with machine ID at
bus IBUS (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
bus not found
IERR = 2
machine not found
IERR = 3
this machine is not a renewable machine
IERR = 4
no electrical control model at this machine
IERR = 5
electrical control model at this machine is by-
passed
IERR = 6
machine is out of service
IERR = 7
bus is disconnected
IERR = 8
bus is not a generator bus
IERR = 9
prerequisite requirements for API are not met

---

## CHANGE_QVREF

**Python syntax**: `ierr = change_qvref(ibus, id, newval)`

Use this API to change the value of QVREF (Plant Controller reactive power / voltage reference) associated
with a specified renewable machine.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_CHANGE_QVREF  IBUS  'ID'  NEWVAL
Python command syntax:
ierr = change_qvref(ibus, id, newval)
Fortran command syntax:
CALL CHANGE_QVREF(IBUS, ID, NEWVAL, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Real NEWVAL
new value to be assigned to QVREF associated with machine ID at
bus IBUS (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
bus not found
IERR = 2
machine not found
IERR = 3
this machine is not a renewable machine
IERR = 4
no electrical control model at this machine
IERR = 5
electrical control model at this machine is by-
passed
IERR = 6
machine is out of service
IERR = 7
bus is disconnected
IERR = 8
bus is not a generator bus
IERR = 9
prerequisite requirements for API are not met

---

## CHANGE_STATE

**Python syntax**: `ierr = change_state(number, newval)`

Use this API to change the value of an element of the STATE array, as well as the values of the correspond-
ing time derivative (DSTATE) and the associated memory cell used in the integration algorithm (STORE).
The element is specified relative to the beginning of the STATE array.
Note: Although this API may be used to modify the value of a state variable (along with its time deriva-
tive and integration memory cell) used in state-space and response test simulations, this ability is rarely
required in normal dynamic simulation work. Unless some very special purpose is being served, this API
should not be used.
Note: This API should never be used during extended term simulations.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_STATE  NUMBER  NEWVAL(1)..NEWVAL(3)
Python command syntax:
ierr = change_state(number, newval)
Fortran command syntax:
CALL CHANGE_STATE(NUMBER, NEWVAL, IERR)
Where:
Integer NUMBER
STATE number or array index (must be between 1 and the number of
STATEs allowed at the present size level of PSSE) (input; no default al-
lowed).
Real NEWVAL (3)
array of 3 elements specifying (input).
NEWVAL(1)
new value to be assigned to STATE(NUMBER)
(unchanged by default)
NEWVAL(2)
new value to be assigned to DSTATE(NUM-
BER) (unchanged by default)
NEWVAL(3)
new value to be assigned to STORE(NUMBER)
(unchanged by default)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid STATE index
IERR = 2
prerequisite requirements for API are not met

---

## CHANGE_SWSREF

**Python syntax**: `ierr = change_swsref(ibus, newval)`

This API routine is obsolete. It has been replaced by the API routine  change_swsref_2 .
Use this API to change the value of the element of the SWREF array associated with a specified switched
shunt.
This API routine was first introduced in release 32.2.1.
Batch command syntax:
BAT_CHANGE_SWSREF  IBUS NEWVAL
Python command syntax:
ierr = change_swsref(ibus, newval)
Fortran command syntax:
CALL CHANGE_SWSREF(IBUS, NEWVAL, IERR)
Where:
Integer IBUS
switched shunt bus number (input).
Real NEWVAL
new value to be assigned to the SWSREF array entry associated with
switched shunt at bus IBUS (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
bus not found
IERR = 2
switched shunt not found
IERR = 3
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - no table mode for
switched shunt at this bus. - switched shunt
dynamic model at this switched shunt is by-
passed.

---

## CHANGE_SWSREF_2

**Python syntax**: `ierr = change_swsref_2(ibus, id, newval)`

Use this API to change the value of the element of the SWREF array associated with a specified switched
shunt.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CHANGE_SWSREF_2  IBUS ID  NEWVAL
Python command syntax:
ierr = change_swsref_2(ibus, id, newval)
Fortran command syntax:
CALL CHANGE_SWSREF_2(IBUS, ID, NEWVAL, IERR)
Where:
Integer IBUS
switched shunt bus number (input).
Character*2 ID
switched shunt identifier (input; blank by default).
Real NEWVAL
new value to be assigned to the SWSREF array entry associated with
switched shunt at bus IBUS (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
bus not found
IERR = 2
switched shunt not found
IERR = 3
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - no table mode for
switched shunt at this bus. - switched shunt
dynamic model at this switched shunt is by-
passed.

---

## CHANGE_VAR

**Python syntax**: `ierr = change_var(number, newval)`

Use this API to change the value of an element of the VAR array. The element is specified relative to the be-
ginning of the VAR array.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_VAR  NUMBER  NEWVAL
Python command syntax:
ierr = change_var(number, newval)
Fortran command syntax:
CALL CHANGE_VAR(NUMBER, NEWVAL, IERR)
Where:
Integer NUMBER
VAR number or array index (must be between 1 and the number of
VARs allowed at the present size level of PSSE) (input; no default al-
lowed).
Real NEWVAL
new value to be assigned to VAR (NUMBER) (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid VAR index
IERR = 2
prerequisite requirements for API are not met

---

## CHANGE_VREF

**Python syntax**: `ierr = change_vref(ibus, id, newval)`

Use this API to change the value of the element of the VREF (voltage reference) array associated with a
specified machine.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_VREF  IBUS  'ID'  NEWVAL
Python command syntax:
ierr = change_vref(ibus, id, newval)
Fortran command syntax:
CALL CHANGE_VREF(IBUS, ID, NEWVAL, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Real NEWVAL
new value to be assigned to the VREF array entry associated with ma-
chine ID at bus IBUS (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
bus not found
IERR = 2
machine not found
IERR = 3
prerequisite requirements for API are not met
IERR = -1
warnings - one or more of: - This machine is
not a synchronous machine - No excitation
system model at this machine - Excitation sys-
tem model at this machine is bypassed - Ma-
chine is out of service - Bus is disconnected -
Bus is not a generator bus

---

## CRCTRUN

**Python syntax**: `ierr, crct_val = crctrun(initial_fd, total_sim_t, stp_srch_flg,`

Use this API to run critical clearing time calculation in dynamic simulations.
This API routine was first introduced in release 35.5.0.
Batch command syntax:
BAT_CRCTRUN INITIAL_FD TOTAL_SIM_T STP_SRCH_FLG STP_SRCH_FD GENANG_THR
IBUSEX ID FD_UNIT
Python command syntax:
ierr, crct_val = crctrun(initial_fd, total_sim_t, stp_srch_flg,
stp_srch_fd, genang_thr, ibusex, id, fd_unit)
Fortran command syntax:
CALL CRCTRUN(INITIAL_FD, TOTAL_SIM_T, STP_SRCH_FLG, STP_SRCH_FD,
GENANG_THR, IBUSEX, ID, FD_UNIT, CRCT_VAL, IERR)
Where:
Real INITIAL_FD
Initial fault duration while starting critical clearing time calculation
(unit depends on 'FD_UNIT' argument) (input; 5.0).
Real TOTAL_SIM_T
Total simulation time (second) (input; 10.0).
Logical STP_SRCH_FLG
Flag for stop searching Critical Clearing Time Calculation (if network
remain stable after STP_SRCH_FD duration) (input; TRUE).
Real STP_SRCH_FD
Stop searching Critical Clearing Time Calculation, if network remain
stable after STP_SRCH_FD duration (unit depends on 'FD_UNIT' argu-
ment) (input; 30.0).
Real GENANG_THR
Value of the deviation threshold for conventional generators to deter-
mine stability (degree) (input; 180.0).
Integer IBUSEX
relative angle calculation to be applied (input; if batch command; un-
changed by default)).
IBUSEX > 0
use machine ID at bus IBUSEX as the refer-
ence machine
IBUSEX = 0
use system average angle
IBUSEX = -1
use system weighted average angle
Character*2 ID
Machine identifier (input; if batch command; '1' by default)).
Integer FD_UNIT
Unit for 'INITIAL_FD', 'STP_SRCH_FD', and 'CRCT_VAL' arguments (in-
put; 1 by default).
FD_UNIT = 1
cycle
FD_UNIT = 2
second
Real CRCT_VAL
Critical Clearing Time output value (output).
CRCT_VAL > 0
Critical Clearing Time output value (unit de-
pends on 'FD_UNIT' argument)
CRCT_VAL = -1.0
CrCT search stopped because CrCT is longer
than (Total Simulation Time - Contingency
Starting Time)
CRCT_VAL = -2.0
CrCT search stopped because of 'ST-
P_SRCH_FLG' being Active
CRCT_VAL = -3.0
CrCT can not be found, there is no stable fault
duration
CRCT_VAL = -4.0
CrCT Calculation aborted
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
fault definition not found
IERR = 2
invalid INITIAL_FD value
IERR = 3
invalid TOTAL_SIM_T value
IERR = 4
invalid STP_SRCH_FD value
IERR = 5
invalid GENANG_THR value
IERR = 6
invalid IBUSEX value
IERR = 7
Invalid FD_UNIT value
IERR = 8
bus not found (for relative angle calculation)
IERR = 9
bus is not a type 2 bus (for relative angle cal-
culation)
IERR = 10
machine does not have a synchronous ma-
chine model (for relative angle calculation)
IERR = 11
machine not found (for relative angle calcula-
tion)
IERR = 12
machine is out of service (for relative angle
calculation)
IERR = 13
RUN has already been executed
IERR = 14
fault already been applied
IERR = 15
an internal error occured, please check mes-
sages
IERR = 16
prerequisite requirements for API are not met

---

## DCLIST

**Python syntax**: `ierr = dclist(sid, all, status)`

Use this API to list dc line models connected to subsystem buses along with their storage locations in the
dynamics data arrays.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DCLIST SID ALL STATUS(1) STATUS(2)
Python command syntax:
ierr = dclist(sid, all, status)
Fortran command syntax:
CALL DCLIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
a valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID.
ALL = 1
process all buses.
Integer STATUS (2)
array of 2 elements specifying a two-element array(input).
STATUS(1)
active/bypassed flag (0 by default)
STATUS(1) = 0
list active and bypassed models
STATUS(1) = 1
list active models only
STATUS(1) = 2
list bypassed models only
STATUS(2)
dc line model type (1 by default)
STATUS(2) = 1
two-terminal dc line models
STATUS(2) = 2
multi-terminal dc line models
STATUS(2) = 3
VSC dc line models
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## DLST

**Python syntax**: `ierr = dlst(ntype, atype, first, last)`

Use this API to tabulate specified portions of one or more of the PSSE dynamics data storage arrays.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DLST NTYPE ATYPE(1)..ATYPE(NTYPE) FIRST(1)..FIRST(NTYPE)
LAST(1)..LAST(NTYPE)
Python command syntax:
ierr = dlst(ntype, atype, first, last)
Fortran command syntax:
CALL DLSTAPI(NTYPE, ATYPE, FIRST, LAST, IERR)
Where:
Integer NTYPE
number of array portion specifications to be supplied; must be be-
tween 1 and 6, inclusive (input; no default allowed).
Integer ATYPE (NTYPE)
a list of PSSE array type codes. No more than one occurrence of each
of the valid ATYPE values is allowed in each use of this API (input; no
default allowed).
ATYPE = 1
for CONs
ATYPE = 2
for STATEs
ATYPE = 3
for VARs
ATYPE = 4
for ICONs and CHRICNs
ATYPE = 5
for output channels
ATYPE = 6
for CRT plot channels
Integer FIRST (NTYPE)
a list of starting indices in the data array(s) specified by the corre-
sponding ATYPE entry (input; 1 by default).
Integer LAST (NTYPE)
a list of ending indices in the data array(s) specified by the corre-
sponding ATYPE entry (input; next available - 1 by default for ATYPE =
1 through 5; 6 by default for ATYPE = 6).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid NTYPE value
IERR = 2
invalid ATYPE value (entry skipped)
IERR = 3
ATYPE value previously specified (entry
skipped)
IERR = 4
prerequisite requirements for API are not met

---

## DOCU

**Python syntax**: `ierr = docu(sid, all, status)`

Use this API to tabulate the data associated with equipment models referenced in the user's simulation set-
up.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_DOCU SID ALL STATUS(1)..STATUS(3)
Python command syntax:
ierr = docu(sid, all, status)
Fortran command syntax:
CALL DOCUNW(SID, ALL, STATUS, IERR)
Where:
Integer SID
a valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS (3)
array of 3 elements specifying reporting options(input).
STATUS(1)
processing mode (0 by default)
STATUS(1) = 0
reporting mode
STATUS(1) = 1
data checking mode
STATUS(2)
models to process (3 by default)
STATUS(2) = 2
process all CHAN models
STATUS(2) = 3
process models by subsystem
STATUS(2) = 4
process Miscellaneous, "other," type models
STATUS(3)
value depends on the value of STATUS(2). If
STATUS(2) = 3 then STATUS(3) is the type of
model for which data is to be processed (1 by
default)
If STATUS(2) = 4:
STATUS(3) = 0
Miscellaneous "Other" model. DOCU for
every model instance
STATUS(3) > 0
Miscellaneous "Other" model. DOCU for the
specified model instance
If STATUS(2) = 3:
STATUS(3) = 1
all models
STATUS(3) = 2
all plant models
STATUS(3) = 3
generator models
STATUS(3) = 4
compensator models
STATUS(3) = 5
stabilizer models
STATUS(3) = 6
minimum excitation limiter models
STATUS(3) = 7
maximum excitation limiter models
STATUS(3) = 8
excitation system models
STATUS(3) = 9
turbine governor models
STATUS(3) = 10
load characteristic models
STATUS(3) = 11
load relay models
STATUS(3) = 12
line relay models
STATUS(3) = 13
auxiliary signal models
STATUS(3) = 14
two-terminal dc line models
STATUS(3) = 15
multi-terminal dc line models
STATUS(3) = 16
VSC dc line models
STATUS(3) = 17
FACTS device models
STATUS(3) = 20
CHAN models
STATUS(3) = 21
turbine load controller
STATUS(3) = 22
switched shunt models
STATUS(3) = 23
all renewable models
STATUS(3) = 24
renewable generator models
STATUS(3) = 25
renewable electrical control models
STATUS(3) = 26
renewable mechanical system models
STATUS(3) = 27
renewable pitch models
STATUS(3) = 28
renewable aerodynamic models
STATUS(3) = 29
renewable gust models
STATUS(3) = 30
renewable plant control models
STATUS(3) = 31
induction machine models
STATUS(3) = 32
branch device models
STATUS(3) = 33
two-winding transformer device models
STATUS(3) = 34
three-winding transformer models
STATUS(3) = 35
protection models associated with machines
STATUS(3) = 36
"other" models associated with machines
STATUS(3) = 37
"other" models associated with bus
STATUS(3) = 38
"other" models associated with two-terminal
dc lines
STATUS(3) = 40
renewable torque control models
STATUS(3) = 41
"other" models associated with branch
STATUS(3) = 42
"other" models associated with switched
shunt
STATUS(3) = 43
renewable weak grid control models
STATUS(3) = 44
renewable Paux Control models
STATUS(3) = 45
all load component models
STATUS(3) = 46
load main component models
STATUS(3) = 47
load distribution component models
STATUS(3) = 48
load individualcomponent # 1 models
STATUS(3) = 49
load individualcomponent # 2 models
STATUS(3) = 50
load individualcomponent # 3 models
STATUS(3) = 51
load individualcomponent # 4 models
STATUS(3) = 52
load individualcomponent # 5 models
STATUS(3) = 53
load individualcomponent # 6 models
STATUS(3) = 54
load individualcomponent # 7 models
STATUS(3) = 55
load individualcomponent # 8 models
STATUS(3) = 56
load individualcomponent # 9 models
STATUS(3) = 57
load individualcomponent # 10 models
STATUS(3) = 58
load individualcomponent # 11 models
STATUS(3) = 59
Stator Current Limiter models
STATUS(3) = 60
Power Factor Controller models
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## DROPMODELLIBRARY

**Python syntax**: `ierr = dropmodellibrary(libraryname)`

Use this API to remove a library from the list being searched for library models.
This API routine was first introduced in release 30.3.0.
Batch command syntax:
BAT_DROPMODELLIBRARY LIBRARYNAME
Python command syntax:
ierr = dropmodellibrary(libraryname)
Fortran command syntax:
CALL DROPMODELLIBRARY(LIBRARYNAME, IERR)
Where:
Character*260 LIBRARYNAME
name of the library of model programs (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
library not found
IERR = 2
there are still models in use from this library;
unload not done
IERR = 3
library unload failed
IERR = 4
prerequisite requirements for API are not met

---

## DROPMODELPROGRAM

**Python syntax**: `ierr = dropmodelprogram(programname)`

Use this API to remove a model from the list of known library models; library models are added to this list
the first time that they are called.
This API routine was first introduced in release 30.3.0.
Batch command syntax:
BAT_DROPMODELPROGRAM PROGRAMNAME
Python command syntax:
ierr = dropmodelprogram(programname)
Fortran command syntax:
CALL DROPMODELPROGRAM(PROGRAMNAME, IERR)
Where:
Character*260 PROGRAMNAME
name of the model program (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
program not found
IERR = 2
program unload failed
IERR = 3
prerequisite requirements for API are not met

---

## DYDA

**Python syntax**: `ierr = dyda(sid, all, status, out, ofile)`

Use this API to replicate dynamics model data in the form of a Dynamics Data Input file.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_DYDA SID ALL STATUS(1)..STATUS(3) OUT OFILE
Python command syntax:
ierr = dyda(sid, all, status, out, ofile)
Fortran command syntax:
CALL DYDANW(SID, ALL, STATUS, OUT, OFILE, IERR)
Where:
Integer SID
a valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID.
ALL = 1
process all buses.
Integer STATUS (3)
array of 3 elements specifying a three-element array(input).
STATUS(1)
models to process (2 by default)
STATUS(1) = 2
process models by subsystem
STATUS(1) = 3
process Miscellaneous other type models
STATUS(2)
value depends on the value of STATUS(1). If
STATUS(1) = 2 then STATUS(2) is the type of
model for which data is to be processed (1 by
default)
If STATUS(1) = 3:
STATUS(2) = 0
Miscellaneous, "Other," model DYDA for
every model instance.
STATUS(2) > 0
Miscellaneous, "Other," model DYDA for the
specificed model instance.
If STATUS(1) = 2:
STATUS(2) = 1
all models
STATUS(2) = 2
all plant models
STATUS(2) = 3
generator models
STATUS(2) = 4
compensator models
STATUS(2) = 5
stabilizer models
STATUS(2) = 6
minimum excitation limiter models
STATUS(2) = 7
maximum excitation limiter models
STATUS(2) = 8
excitation system models
STATUS(2) = 9
turbine governor models
STATUS(2) = 10
load characteristic models
STATUS(2) = 11
load relay models
STATUS(2) = 12
line relay models
STATUS(2) = 13
auxiliary signal models
STATUS(2) = 14
two-terminal dc line models
STATUS(2) = 15
multi-terminal dc line models
STATUS(2) = 16
VSC dc line models
STATUS(2) = 17
FACTS device models
STATUS(2) = 20
turbine load controller
STATUS(2) = 21
switched shunt models
STATUS(2) = 22
all renewable models
STATUS(2) = 23
renewable generator models
STATUS(2) = 24
renewable electrical control models
STATUS(2) = 25
renewable mechanical system models
STATUS(2) = 26
renewable pitch models
STATUS(2) = 27
renewable aerodynamic models
STATUS(2) = 28
renewable gust models
STATUS(2) = 29
renewable plant control models
STATUS(2) = 30
induction machine models
STATUS(2) = 31
branch device models
STATUS(2) = 32
two-winding transformer device models
STATUS(2) = 33
three-winding transformer models
STATUS(2) = 34
protection models associated with machines
STATUS(2) = 35
"other" models associated with machines
STATUS(2) = 36
"other" models associated with bus
STATUS(2) = 37
"other" models associated with two-terminal
dc lines
STATUS(2) = 39
renewable torque control models
STATUS(2) = 40
"other" models associated with branch
STATUS(2) = 41
"other" models associated with switched
shunt
STATUS(2) = 42
renewable weak grid control models
STATUS(2) = 43
renewable Paux Control models
STATUS(2) = 44
all load component models
STATUS(2) = 45
load main component models
STATUS(2) = 46
load distribution component models
STATUS(2) = 47
load individualcomponent # 1 models
STATUS(2) = 48
load individualcomponent # 2 models
STATUS(2) = 49
load individualcomponent # 3 models
STATUS(2) = 50
load individualcomponent # 4 models
STATUS(2) = 51
load individualcomponent # 5 models
STATUS(2) = 52
load individualcomponent # 6 models
STATUS(2) = 53
load individualcomponent # 7 models
STATUS(2) = 54
load individualcomponent # 8 models
STATUS(2) = 55
load individualcomponent # 9 models
STATUS(2) = 56
load individualcomponent # 10 models
STATUS(2) = 57
load individualcomponent # 11 models
STATUS(2) = 58
Stator Current Limiter models
STATUS(2) = 59
Power Factor Controller models
STATUS(3)
load model option (0 by default)
STATUS(3) = 0
include all subsystem load models attached
to loads in the specified subsystem
STATUS(3) = 1
exclude subsystem load models attached
to loads in the specified subsystem except
when subsystem number is explicitly in the
list
Integer OUT
destination selection (input; 1 by default).
OUT = 0
direct output to a data file specified by OFILE.
OUT = 1
direct output to the current report device.
Character*260 OFILE
name of the file to which data records are to be written (when OUT is
0) (input; no default allowed).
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
invalid STATUS value
IERR = 4
invalid OUT value
IERR = 5
error opening OFILE
IERR = 6
prerequisite requirements for API are not met

---

## DYNAMICSMODE

**Python syntax**: `ierr = dynamicsmode(opt)`

Use this API to return PSSE to dynamics mode following the use of the POWERFLOWMODE API while in dy-
namics mode. (The POWERFLOWMODE API would normally be followed by the use of one or more of the
power flow data editor APIs).
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_DYNAMICSMODE  OPT
Python command syntax:
ierr = dynamicsmode(opt)
Fortran command syntax:
CALL DSMODE(OPT, IERR)
Where:
Logical OPT
factorize admittance matrix flag (input; FALSE).
OPT = TRUE
(or T or 1 in batch command and Python) to
factorize the admittance matrix
OPT = FALSE
(or F or 0 in batch command and Python) to
omit the matrix factorization
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
PSSE was started up at its powerflow entry
point
IERR = 2
prerequisite requirements for API are not met

---

## DYNAMICS_SOLUTION_PARAMS

**Python syntax**: `ierr = dynamics_solution_params(intgar, realar, outfile)`

This API routine is obsolete. It has been replaced by the API routine  dynamics_solution_param_2 .
Use this API to modify the dynamic simulation solution parameters in dynamics working memory.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DYNAMICS_SOLUTION_PARAMS  INTGAR(1)..INTGAR(8)  REALAR(1)..REALAR(8)
OUTFILE
Python command syntax:
ierr = dynamics_solution_params(intgar, realar, outfile)
Fortran command syntax:
CALL DYNAMICS_SOLUTION_PARAMETERS(INTGAR, REALAR, OUTFILE, IERR)
Where:
Integer INTGAR (8)
array of 8 elements specifying (input).
INTGAR(1)
network solution maximum number of itera-
tions
INTGAR(2)
number of channels being monitored; must
be less than or equal to the number of out-
put channels defined
INTGAR(3)
number of state variables in use in the sim-
ulation model; should not normally be
changed by the user
INTGAR(4)
next available location in the CON array
INTGAR(5)
next available location in the STATE array
INTGAR(6)
next available location in the VAR array
INTGAR(7)
next available location in the ICON and
CHRICN arrays
INTGAR(8)
next available location in the channel arrays
Real REALAR (8)
array of 8 elements specifying (input).
REALAR(1)
acceleration sfactor used in the network so-
lution
REALAR(2)
convergence tolerance used in the network
solution
REALAR(3)
simulation time step (DELT)
REALAR(4)
filter time constant used in calculating bus
frequency deviations
REALAR(5)
intermediate simulation mode time step
threshold used in extended term simulations
REALAR(6)
large (island frequency) simulation mode
time step threshold used in extended term
simulations
REALAR(7)
large (island frequency) simulation mode ac-
celeration factor used in extended term sim-
ulations
REALAR(8)
large (island frequency) simulation mode
convergence tolerance used in extended
term simulations
Character*260 OUTFILE
name of the Channel Output File (blank to bypass recording of the
output channel values in a Channel Output File) (input; blank by de-
fault).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
error occurred
IERR = 1
error opening OUTFILE
IERR = 2
prerequisite requirements for API are not met
IERR = -1
warnings: - None

---

## DYNAMICS_SOLUTION_PARAM_2

**Python syntax**: `ierr = dynamics_solution_param_2(intgar, realar)`

Use this API to modify the dynamic simulation solution parameters (except the channel output filename) in
dynamics working memory (see PSSE Program Operation Manual, activity ALTR).
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_DYNAMICS_SOLUTION_PARAM_2  INTGAR(1)..INTGAR(8)  REALAR(1)..REALAR(8)
Python command syntax:
ierr = dynamics_solution_param_2(intgar, realar)
Fortran command syntax:
CALL DYNAMICS_SOLUTION_PARAMETERS_2(INTGAR, REALAR, IERR)
Where:
Integer INTGAR (8)
array of 8 elements specifying (input).
INTGAR(1)
network solution maximum number of itera-
tions
INTGAR(2)
number of channels being monitored; must
be less than or equal to the number of out-
put channels defined
INTGAR(3)
number of state variables in use in the sim-
ulation model; should not normally be
changed by the user
INTGAR(4)
next available location in the CON array
INTGAR(5)
next available location in the STATE array
INTGAR(6)
next available location in the VAR array
INTGAR(7)
next available location in the ICON and
CHRICN arrays
INTGAR(8)
next available location in the channel arrays
Real REALAR (8)
array of 8 elements specifying (input).
REALAR(1)
acceleration sfactor used in the network so-
lution
REALAR(2)
convergence tolerance used in the network
solution
REALAR(3)
simulation time step (DELT)
REALAR(4)
filter time constant used in calculating bus
frequency deviations
REALAR(5)
intermediate simulation mode time step
threshold used in extended term simulations
REALAR(6)
large (island frequency) simulation mode
time step threshold used in extended term
simulations
REALAR(7)
large (island frequency) simulation mode ac-
celeration factor used in extended term sim-
ulations
REALAR(8)
large (island frequency) simulation mode
convergence tolerance used in extended
term simulations
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
error occurred
IERR = 1
prerequisite requirements for API are not met
IERR = -1
warnings: - None

---

## DYNEXPORTCSV

**Python syntax**: `ierr = dynexportcsv(csvfilename)`

Use this API to export dynamics engine and dynamics model messages that are displayed after running a
dynamics simulation to CSV file format. If applicable the following data will be included in the specified
output file: type, severity, model, model type, bus number, bus name, base kv, area number, owner num-
ber, and engine/model messages
This API routine was first introduced in release 33.10.0 and 34.2.0.
Batch command syntax:
BAT_DYNEXPORTCSV CSVFILENAME
Python command syntax:
ierr = dynexportcsv(csvfilename)
Fortran command syntax:
CALL DYNEXPORTCSV(CSVFILENAME, IERR)
Where:
character*260 CSVFILENAME
name of the CSV file to hold exported data (input).
Integer IERR
error code (output).
IERR = -1
Prerequisite requirements for API not met
IERR = 0
no error
IERR = 1
error opening csv file
IERR = 2
error closing csv file; data may not have been
written to file
IERR = 3
error writing data to csv file

---

## DYRE_ADD

**Python syntax**: `ierr = dyre_add(startindx, dyrefile, conecfile, conetfile)`

This API routine is obsolete. It has been replaced by the API routine  dyre_add_2 .
Use this API to read a Dynamics Model Raw Data File and append the model references specified in its data
records to the simulation data already contained in dynamics working memory (activity DYRE,ADD).
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DYRE_ADD  STARTINDX(1)..STARTINDX(4)  DYREFILE  CONECFILE  CONETFILE
Python command syntax:
ierr = dyre_add(startindx, dyrefile, conecfile, conetfile)
Fortran command syntax:
CALL DYRE_ADD(STARTINDX, DYREFILE, CONECFILE, CONETFILE, IERR)
Where:
Integer STARTINDX (4)
array of 4 elements specifying starting locations in the dynamics data
storage arrays(input).
STARTINDX(1)
starting CON index (the next available CON
by default)
STARTINDX(2)
starting STATE index (the next available
STATE by default)
STARTINDX(3)
starting VAR index (the next available VAR by
default)
STARTINDX(4)
starting ICON index (the next available ICON
by default)
Character*260 DYREFILE
name of the Dynamics Model Raw Data File (input; no default al-
lowed).
Character*260 CONECFILE
name of the output file for CONEC additions; blank to route data to
the progress area (input; blank by default).
Character*260 CONETFILE
name of the output file for CONET additions; blank to route data to
the progress area (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid STARTINDX value
IERR = 2
machine model connection tables full--use
pack plant model tables function
IERR = 3
error opening output file DYREFILE
IERR = 4
prerequisite requirements for API are not met

---

## DYRE_ADD_2

**Python syntax**: `ierr = dyre_add_2(startindx, dyrefile)`

Use this API to read a Dynamics Model Raw Data File and append the model references specified in its data
records to the simulation data already contained in dynamics working memory (activity DYRE,ADD).
This API routine was first introduced in release 36.0.
Batch command syntax:
BAT_DYRE_ADD_2  STARTINDX(1)..STARTINDX(4)  DYREFILE
Python command syntax:
ierr = dyre_add_2(startindx, dyrefile)
Fortran command syntax:
CALL DYRE_ADD_2(STARTINDX, DYREFILE, IERR)
Where:
Integer STARTINDX (4)
array of 4 elements specifying starting locations in the dynamics data
storage arrays(input).
STARTINDX(1)
starting CON index (the next available CON
by default)
STARTINDX(2)
starting STATE index (the next available
STATE by default)
STARTINDX(3)
starting VAR index (the next available VAR by
default)
STARTINDX(4)
starting ICON index (the next available ICON
by default)
Character*260 DYREFILE
name of the Dynamics Model Raw Data File (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid STARTINDX value
IERR = 2
machine model connection tables full--use
pack plant model tables function
IERR = 3
error opening output file DYREFILE
IERR = 4
prerequisite requirements for API are not met

---

## DYRE_NEW

**Python syntax**: `ierr = dyre_new(startindx,dyrefile,conecfile,conetfile,compilfil)`

This API routine is obsolete. It has been replaced by the API routine  dyre_new_2 .
Use this API to clear dynamics working memory, read a Dynamics Data File, and place the model references
specified on its data records into dynamics working memory. It optionally creates a command file for com-
piling the CONEC and CONET subroutines.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DYRE_NEW  STARTINDX(1)..STARTINDX(4)  DYREFILE  CONECFILE  CONETFILE
COMPILFIL
Python command syntax:
ierr = dyre_new(startindx,dyrefile,conecfile,conetfile,compilfil)
Fortran command syntax:
CALL DYRE_NEW(STARTINDX, DYREFILE, CONECFILE, CONETFILE, COMPILFIL, IERR)
Where:
Integer STARTINDX (4)
array of 4 elements specifying starting locations in the dynamics data
storage arrays(input).
STARTINDX(1)
starting CON index (1 by default)
STARTINDX(2)
starting STATE index (1 by default)
STARTINDX(3)
starting VAR index (1 by default)
STARTINDX(4)
starting ICON index (1 by default)
Character*260 DYREFILE
name of the Dynamics Model Raw Data File (input; no default al-
lowed).
Character*260 CONECFILE
name of CONEC output file; blank for output to the progress area (in-
put; blank by default).
Character*260 CONETFILE
name of CONET output file; blank for output to the progress area (in-
put; blank by default).
Character*260 COMPILFIL
name of file containing commands to compile the CONEC and CONET
output files; blank for none (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid STARTINDX value
IERR = 3
error opening output file DYREFILE
IERR = 4
prerequisite requirements for API are not met

---

## DYRE_NEW_2

**Python syntax**: `ierr = dyre_new_2(startindx,dyrefile)`

Use this API to clear dynamics working memory, read a Dynamics Data File, and place the model references
specified on its data records into dynamics working memory. It optionally creates a command file for com-
piling the CONEC and CONET subroutines.
This API routine was first introduced in release 36.0.
Batch command syntax:
BAT_DYRE_NEW_2  STARTINDX(1)..STARTINDX(4)  DYREFILE
Python command syntax:
ierr = dyre_new_2(startindx,dyrefile)
Fortran command syntax:
CALL DYRE_NEW_2(STARTINDX, DYREFILE, IERR)
Where:
Integer STARTINDX (4)
array of 4 elements specifying starting locations in the dynamics data
storage arrays(input).
STARTINDX(1)
starting CON index (1 by default)
STARTINDX(2)
starting STATE index (1 by default)
STARTINDX(3)
starting VAR index (1 by default)
STARTINDX(4)
starting ICON index (1 by default)
Character*260 DYREFILE
name of the Dynamics Model Raw Data File (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid STARTINDX value
IERR = 3
error opening output file DYREFILE
IERR = 4
prerequisite requirements for API are not met

---

## ERUN

**Python syntax**: `ierr = erun(tpause, nprt, nplt, crtplt)`

Use this API to calculate PSSE state-space dynamic simulations of excitation system response tests.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_ERUN  TPAUSE  NPRT  NPLT  CRTPLT
Python command syntax:
ierr = erun(tpause, nprt, nplt, crtplt)
Fortran command syntax:
CALL ERUNAPI(TPAUSE, NPRT, NPLT, CRTPLT, IERR)
Where:
Real TPAUSE
value of simulated time at which the simulation should next pause
(input; no default allowed).
Integer NPRT
number of time steps between the printing of the channel values (in-
put; unchanged).
Integer NPLT
number of time steps between the writing of the output channel val-
ues to the current Channel Output File (input; unchanged).
Integer CRTPLT
number of time steps between the plotting of those channel val-
ues that have been designated as CRT output channels (input; un-
changed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
activity ESTR needs to be executed
IERR = 2
error opening the current Channel Output File
IERR = 3
prerequisite requirements for API are not met

---

## ESTR_OPEN_CIRCUIT_TEST

**Python syntax**: `ierr = estr_open_circuit_test(option, vdelta, outfile)`

Use this API to initialize a PSSE dynamic simulation for excitation system open circuit response simulations
(i.e., in preparation for activity ERUN) and to specify the Channel Output File into which the output chan-
nel values are to be recorded during the simulation.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_ESTR_OPEN_CIRCUIT_TEST  OPTION  VDELTA  OUTFILE
Python command syntax:
ierr = estr_open_circuit_test(option, vdelta, outfile)
Fortran command syntax:
CALL ESTR_OPEN_CIRCUIT_TEST(OPTION, VDELTA, OUTFILE, IERR)
Where:
Integer OPTION
bus flag indicating those buses to be tested (input; 0 by default).
OPTION = 0
run test on all in-service machines with exci-
tation system models.
OPTION > 0
bus number for which machines are to be
tested.
Real VDELTA
per unit voltage reference step applied at TIME = 0.0 (input; 0.05).
Character*260 OUTFILE
name of the Channel Output File (blank to bypass recording of the
output channel values in a Channel Output File) (input; blank by de-
fault).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
bus not found
IERR = 2
error opening OUTFILE
IERR = 3
generators are not "converted"
IERR = 4
prerequisite requirements for API are not met

---

## ESTR_RESPONSE_RATIO_TEST

**Python syntax**: `ierr = estr_response_ratio_test(option, pfdefalt, nmachs, busary, idary,`

Use this API to initialize a PSSE dynamic simulation for excitation system response ratio test simulations
(i.e., in preparation for activity ERUN) and to specify the Channel Output File into which the output chan-
nel values are to be recorded during the simulation.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_ESTR_RESPONSE_RATIO_TEST  OPTION  PFDEFALT  NMACHS
BUSARY(1)..BUSARY(NMACHS)   IDARY(1)..IDARY(NMACHS)
PFARY(1)..PFARY(NMACHS)  OUTFILE
Python command syntax:
ierr = estr_response_ratio_test(option, pfdefalt, nmachs, busary, idary,
pfary, outfile)
Fortran command syntax:
CALL ESTR_RESPONSE_RATIO_TEST(OPTION, PFDEFALT, NMACHS, BUSARY, IDARY,
PFARY, OUTFILE, IERR)
Where:
Integer OPTION
bus flag indicating those buses to be tested (input; 0 by default).
OPTION = 0
run test on all in-service machines with exci-
tation system models.
OPTION > 0
bus number for which machines are to be
tested.
Real PFDEFALT
default power factor at which machines are initialized (input; 0.95).
Integer NMACHS
number of machines to be initialized at other power factors (input; 0
by default).
Integer BUSARY (NMACHS)
a list of bus numbers identifying machines to be initialized at other
power factors; ignored if NMACHS = 0 (input; no default allowed).
Character*2 IDARY (NMACHS)
a list of machine identifiers identifying machines to be initialized at
other power factors; ignored if NMACHS = 0 (input; '1' by default).
Real PFARY (NMACHS)
a list of power factors; ignored if NMACHS = 0. Machine IDARY(n) at
bus BUSARY(n) is initialized to the power factor specified in PFARY(n)
(input; PFDEFALT).
Character*260 OUTFILE
name of the Channel Output File (blank to bypass recording of the
output channel values in a Channel Output File) (input; blank by de-
fault).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
bus not found
IERR = 2
invalid power factor
IERR = 3
error opening OUTFILE
IERR = 4
generators are not "converted"
IERR = 5
prerequisite requirements for API are not met

---

## FCLIST

**Python syntax**: `ierr = fclist(sid, all, status)`

Use this API to list FACTS device models connected to subsystem buses along with their storage locations in
the dynamics data arrays.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_FCLIST SID ALL STATUS
Python command syntax:
ierr = fclist(sid, all, status)
Fortran command syntax:
CALL FCLIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
a valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS
active/bypassed flag (input; 0 by default).
STATUS = 0
active and bypassed models
STATUS = 1
active models only
STATUS = 2
bypassed models only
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## GRUN

**Python syntax**: `ierr = grun(tpause, nprt, nplt, crtplt)`

Use this API to calculate PSSE state-space dynamic simulations of turbine-governor response tests.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_GRUN  TPAUSE  NPRT  NPLT  CRTPLT
Python command syntax:
ierr = grun(tpause, nprt, nplt, crtplt)
Fortran command syntax:
CALL GRUNAPI(TPAUSE, NPRT, NPLT, CRTPLT, IERR)
Where:
Real TPAUSE
value of simulated time at which the simulation should next pause
(input; no default allowed).
Integer NPRT
number of time steps between the printing of the channel values (in-
put; unchanged).
Integer NPLT
number of time steps between the writing of the output channel val-
ues to the current Channel Output File (input; unchanged).
Integer CRTPLT
number of time steps between the plotting of those channel val-
ues that have been designated as CRT output channels (input; un-
changed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
activity GSTR needs to be executed
IERR = 2
error opening the current Channel Output File
IERR = 3
prerequisite requirements for API are not met

---

## GSTR

**Python syntax**: `ierr = gstr(option, pinitial, pdelta, outfile)`

Use this API to initialize a PSSE dynamic simulation for governor response simulations and to specify the
Channel Output File into which the output channel values are to be recorded during the simulation.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_GSTR  OPTION  PINITIAL  PDELTA  OUTFILE
Python command syntax:
ierr = gstr(option, pinitial, pdelta, outfile)
Fortran command syntax:
CALL GSTRAPI(OPTION, PINITIAL, PDELTA, OUTFILE, IERR)
Where:
Integer OPTION
bus flag indicating those buses to be tested (input; 0 by default).
OPTION = 0
run test on all in-service machines with tur-
bine-governor models.
OPTION = 0
bus number for which machines are to be
tested.
Real PINITIAL
initial per unit loading of all machines being tested (input; 0.8).
Real PDELTA
per unit loading step applied at TIME = 0.0 (input; 0.1).
Character*260 OUTFILE
name of the Channel Output File (blank to bypass recording of the
output channel values in a Channel Output File) (input; blank by de-
fault).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
bus not found
IERR = 2
error opening OUTFILE
IERR = 3
generators are not, "converted"
IERR = 4
prerequisite requirements for API are not met

---

## INCREMENT_GREF

**Python syntax**: `ierr = increment_gref(ibus, id, newval)`

Use this API to add a specified value to the value of the element of the GREF (governor reference) array as-
sociated with a specified machine.
This API routine was first introduced in release 31.0.2.
Batch command syntax:
BAT_INCREMENT_GREF  IBUS  'ID'  NEWVAL
Python command syntax:
ierr = increment_gref(ibus, id, newval)
Fortran command syntax:
CALL INCREMENT_GREF(IBUS, ID, NEWVAL, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Real NEWVAL
new value to be added to the GREF array entry associated with ma-
chine ID at bus IBUS (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
bus not found
IERR = 2
machine not found
IERR = 3
prerequisite requirements for API are not met
IERR = -1
warnings - one or more of: - This machine is
not a synchronous machine - No turbine-gov-
ernor model at this machine - Turbine-gover-
nor model at this machine is bypassed - Ma-
chine is out of service - Bus is disconnected -
Bus is not a generator bus

---

## INCREMENT_PREF

**Python syntax**: `ierr = increment_pref(ibus, id, newval)`

Use this API to add a specified value to the value of PREF (Plant Controller active power reference) associat-
ed with a specified renewable machine.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_INCREMENT_PREF  IBUS  'ID'  NEWVAL
Python command syntax:
ierr = increment_pref(ibus, id, newval)
Fortran command syntax:
CALL INCREMENT_PREF(IBUS, ID, NEWVAL, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Real NEWVAL
new value to be added to the PREF associated with machine ID at bus
IBUS (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
bus not found
IERR = 2
machine not found
IERR = 3
this machine is not a renewable machine
IERR = 4
no electrical control model at this machine
IERR = 5
electrical control model at this machine is by-
passed
IERR = 6
machine is out of service
IERR = 7
bus is disconnected
IERR = 8
bus is not a generator bus
IERR = 9
prerequisite requirements for API are not met

---

## INCREMENT_QVREF

**Python syntax**: `ierr = increment_qvref(ibus, id, newval)`

Use this API to add a specified value to QVREF (Plant Controller reactive power / voltage reference) associat-
ed with a specified renewable machine.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_INCREMENT_QVREF  IBUS  'ID'  NEWVAL
Python command syntax:
ierr = increment_qvref(ibus, id, newval)
Fortran command syntax:
CALL INCREMENT_QVREF(IBUS, ID, NEWVAL, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Real NEWVAL
new value to be added to QVREF associated with machine ID at bus
IBUS (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
bus not found
IERR = 2
machine not found
IERR = 3
this machine is not a renewable machine
IERR = 4
no electrical control model at this machine
IERR = 5
electrical control model at this machine is by-
passed
IERR = 6
machine is out of service
IERR = 7
bus is disconnected
IERR = 8
bus is not a generator bus
IERR = 9
prerequisite requirements for API are not met

---

## INCREMENT_SWSREF

**Python syntax**: `ierr = increment_swsref(ibus, newval)`

This API routine is obsolete. It has been replaced by the API routine  increment_swsref_2 .
Use this API to add a specified value to the value of the element of the SWREF (switched shunt reference)
array associated with a specified switched shunt.
This API routine was first introduced in release 32.2.1.
Batch command syntax:
BAT_INCREMENT_SWSREF  IBUS NEWVAL
Python command syntax:
ierr = increment_swsref(ibus, newval)
Fortran command syntax:
CALL INCREMENT_SWSREF(IBUS, NEWVAL, IERR)
Where:
Integer IBUS
switched shunt bus number (input).
Real NEWVAL
new value to be added to the SWSREF array entry associated with
switched shunt at bus IBUS (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
error occurred
IERR = 1
bus not found
IERR = 2
switched shunt not found
IERR = 3
prerequisite requirements for API are not met
IERR = -1
warnings - one or more of: - no table mod-
el for switched shunt at this bus. - switched
shunt dynamic model as this bus is bypassed.

---

## INCREMENT_SWSREF_2

**Python syntax**: `ierr = increment_swsref_2(ibus, id, newval)`

Use this API to add a specified value to the value of the element of the SWREF (switched shunt reference)
array associated with a specified switched shunt.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_INCREMENT_SWSREF_2  IBUS ID  NEWVAL
Python command syntax:
ierr = increment_swsref_2(ibus, id, newval)
Fortran command syntax:
CALL INCREMENT_SWSREF_2(IBUS, ID, NEWVAL, IERR)
Where:
Integer IBUS
switched shunt bus number (input).
Character*2 ID
switched shunt identifier (input; blank by default).
Real NEWVAL
new value to be added to the SWSREF array entry associated with
switched shunt at bus IBUS (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
error occurred
IERR = 1
bus not found
IERR = 2
switched shunt not found
IERR = 3
prerequisite requirements for API are not met
IERR = -1
warnings - one or more of: - no table mod-
el for switched shunt at this bus. - switched
shunt dynamic model as this bus is bypassed.

---

## INCREMENT_VREF

**Python syntax**: `ierr = increment_vref(ibus, id, newval)`

Use this API to add a specified value to the value of the element of the VREF (voltage reference) array asso-
ciated with a specified machine.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_INCREMENT_VREF  IBUS  'ID'  NEWVAL
Python command syntax:
ierr = increment_vref(ibus, id, newval)
Fortran command syntax:
CALL INCREMENT_VREF(IBUS, ID, NEWVAL, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Real NEWVAL
new value to be added to the VREF array entry associated with ma-
chine ID at bus IBUS (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
bus not found
IERR = 2
machine not found
IERR = 3
prerequisite requirements for API are not met
IERR = -1
warnings - one or more of: - This machine is
not a synchronous machine - No excitation
system model at this machine - Excitation sys-
tem model at this machine is bypassed - Ma-
chine is out of service - Bus is disconnected -
Bus is not a generator bus

---

## LDCLIST

**Python syntax**: `ierr = ldclist(sid, all, status)`

Use this API to list load models connected to subsystem loads along with their storage locations in the dy-
namics data arrays.
This API routine was first introduced in release 35.x.0.
Batch command syntax:
BAT_LDCLIST SID ALL STATUS(1) STATUS(2) STATUS(3)
Python command syntax:
ierr = ldclist(sid, all, status)
Fortran command syntax:
CALL LDCLIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS (3)
array of 3 elements specifying a three-element array(input).
STATUS(1)
active/bypassed flag (0 by default)
STATUS(1) = 0
active and bypassed models
STATUS(1) = 1
active models only
STATUS(1) = 2
bypassed models only
STATUS(2)
model connection report option (0 by de-
fault)
STATUS(2) = 0
list models connected to loads
STATUS(2) = 1
list loads connected to model
STATUS(3)
load component model type (1 by default)
STATUS(3) = 1
all load component models
STATUS(3) = 10
main component models
STATUS(3) = 11
distribution component models
STATUS(3) = 21
individual component 1 models
STATUS(3) = 22
individual component 2 models
STATUS(3) = 23
individual component 3 models
STATUS(3) = 24
individual component 4 models
STATUS(3) = 25
individual component 5 models
STATUS(3) = 26
individual component 6 models
STATUS(3) = 27
individual component 7 models
STATUS(3) = 28
individual component 8 models
STATUS(3) = 29
individual component 9 models
STATUS(3) = 30
individual component 10 models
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## LDLIST

**Python syntax**: `ierr = ldlist(sid, all, status)`

Use this API to list load models connected to subsystem loads along with their storage locations in the dy-
namics data arrays.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_LDLIST SID ALL STATUS(1) STATUS(2)
Python command syntax:
ierr = ldlist(sid, all, status)
Fortran command syntax:
CALL LDLIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS (2)
array of 2 elements specifying a two-element array(input).
STATUS(1)
active/bypassed flag (0 by default)
STATUS(1) = 0
active and bypassed models
STATUS(1) = 1
active models only
STATUS(1) = 2
bypassed models only
STATUS(2)
model connection report option (0 by de-
fault)
STATUS(2) = 0
list models connected to loads
STATUS(2) = 1
list loads connected to model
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## LOAD_ARRAY_CHANNEL

**Python syntax**: `ierr = load_array_channel(status, id, ident)`

Use this API to add an output channel containing the active or reactive component of a designated load.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_LOAD_ARRAY_CHANNEL  STATUS(1)..STATUS(3)  'ID'  'IDENT'
Python command syntax:
ierr = load_array_channel(status, id, ident)
Fortran command syntax:
CALL LOAD_ARRAY_CHANNEL(STATUS, ID, IDENT, IERR)
Where:
Integer STATUS (3)
array of 3 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
used to indicate the quantity to be placed in
an channel (1 by default)
STATUS(2) = 1
PLOAD
STATUS(2) = 2
QLOAD
STATUS(3)
number of the bus to which the load for
which quantity is to be placed in an channel
is connected (no default allowed)
Character*2 ID
load identifier (input; '1' by default).
Character*32 IDENT
identifier to be assigned to the channel. If a blank channel identifier
is specified, the API generates an appropriate channel identifier (in-
put; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
bus not found
IERR = 4
load not found
IERR = 5
prerequisite requirements for API are not met

---

## MLST

**Python syntax**: `ierr = mlst(sid, all, status)`

Use this API to list plant models connected to subsystem machines along with their storage locations in the
dynamics data arrays.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_MLST SID ALL STATUS(1)..STATUS(3)
Python command syntax:
ierr = mlst(sid, all, status)
Fortran command syntax:
CALL MLSTNW(SID, ALL, STATUS, IERR)
Where:
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS (3)
array of 3 elements specifying a three-element array(input).
STATUS(1)
connected/unconnected flag (1 by default)
STATUS(1) = 0
list all unconnected models
STATUS(1) = 1
list connected subsystem models
STATUS(2)
active/bypassed flag (0 by default)
STATUS(2) = 0
active and bypassed models
STATUS(2) = 1
active models only
STATUS(2) = 2
bypassed models only
STATUS(3)
plant model type (1 by default)
STATUS(3) = 1
all plant models
STATUS(3) = 2
generator models
STATUS(3) = 3
compensator models
STATUS(3) = 4
stabilizer models
STATUS(3) = 5
minimum excitation models
STATUS(3) = 6
maximum excitation models
STATUS(3) = 7
excitation system models
STATUS(3) = 8
governor models
STATUS(3) = 9
turbine load controller models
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## MRUN

**Python syntax**: `ierr = mrun(option, tpause, nprt, nplt, crtplt)`

Use this API to calculate PSSE extended term dynamic simulations.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_MRUN  OPTION  TPAUSE  NPRT  NPLT  CRTPLT
Python command syntax:
ierr = mrun(option, tpause, nprt, nplt, crtplt)
Fortran command syntax:
CALL MRUNAPI(OPTION, TPAUSE, NPRT, NPLT, CRTPLT, IERR)
Where:
Integer OPTION
network solution convergence monitor option (input; 0 by default).
OPTION = 1
automatically print the convergence monitor.
OPTION = 0
print the convergence monitor only if it is en-
abled via the CM interrupt control code.
Real TPAUSE
value of simulated time at which the simulation should next pause
(input; no default allowed).
Integer NPRT
number of time steps between the printing of the channel values (in-
put; unchanged).
Integer NPLT
number of time steps between the writing of the output channel val-
ues to the current Channel Output File (input; unchanged).
Integer CRTPLT
number of time steps between the plotting of those channel val-
ues that have been designated as CRT output channels (input; un-
changed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
long time step mode threshold is at or below
intermediate mode threshold
IERR = 2
activity MSTR needs to be executed
IERR = 3
invalid OPTION value
IERR = 4
generators are not converted
IERR = 5
error opening the current Channel Output File
IERR = 6
prerequisite requirements for API are not met

---

## MSTR

**Python syntax**: `ierr = mstr(option, outfile)`

Use this API to initialize a PSSE dynamic simulation for extended term simulations and to specify the Chan-
nel Output File into which the output channel values are to be recorded during the dynamic simulation.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_MSTR  OPTION  OUTFILE
Python command syntax:
ierr = mstr(option, outfile)
Fortran command syntax:
CALL MSTRAPI(OPTION, OUTFILE, IERR)
Where:
Integer OPTION
network solution convergence monitor option (input; 0 by default).
OPTION = 1
automatically print the convergence monitor.
OPTION = 0
print the convergence monitor only if it is en-
abled via the CM interrupt control code.
Character*260 OUTFILE
name of the Channel Output File (blank to bypass recording of the
output channel values in a Channel Output File) (input; blank by de-
fault).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
long time step mode threshold is at or below
intermediate mode threshold
IERR = 2
DELT is greater than intermediate time step
mode threshold
IERR = 3
generators are not converted
IERR = 4
invalid OPTION value
IERR = 5
Prior initialization modified the loads--pick up
original converted case
IERR = 6
error opening OUTFILE
IERR = 7
prerequisite requirements for API are not met

---

## POWERFLOWMODE

**Python syntax**: `ierr = powerflowmode()`

Use this API to switch PSSE from dynamics mode to power flow mode. (This API would normally be fol-
lowed by the use of one or more of the power flow data editor APIs, and then the DYNAMICSMODE API).
Batch command syntax.
BAT_POWERFLOWMODE
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_POWERFLOWMODE
Python command syntax:
ierr = powerflowmode()
Fortran command syntax:
CALL PFMODE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## PSAS

**Python syntax**: `ierr, respfil = psas(inpfile, outfile)`

Use this API to convert a PSAS Command File into a PSSE Response File.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PSAS INPFILE OUTFILE
Python command syntax:
ierr, respfil = psas(inpfile, outfile)
Fortran command syntax:
CALL PSASAPI(INPFILE, OUTFILE, RESPFIL, IERR)
Where:
Character*260 INPFILE
name of the PSAS command file (input; no default allowed).
Character*260 OUTFILE
name of Response file; blank to have PSAS assign the filename (in-
put; blank by default).
Character*260 RESPFIL
pathname of the Response file constructed by PSAS (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
error opening INPFILE
IERR = 2
error opening OUTFILE
IERR = 3
errors detected while reading the PSAS com-
mand data input file
IERR = 4
prerequisite requirements for API are not met

---

## RLLIST

**Python syntax**: `ierr = rllist(sid, all, status)`

Use this API to list line relay models connected to subsystem buses along with their storage locations in the
dynamics data arrays.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_RLLIST SID ALL STATUS
Python command syntax:
ierr = rllist(sid, all, status)
Fortran command syntax:
CALL RLLIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS
active/bypassed flag (input; 0 by default).
STATUS = 0
active and bypassed models
STATUS = 1
active models only
STATUS = 2
bypassed models only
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## RSTR

**Python syntax**: `ierr = rstr(sfile)`

Use this API to read a dynamics Snapshot File into PSSE working memory.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_RSTR  SFILE
Python command syntax:
ierr = rstr(sfile)
Fortran command syntax:
CALL RSTRNW(SFILE, IERR)
Where:
Character*260 SFILE
snapshot file; '*' to restore the most recently accessed snapshot file
in the current execution of PSSE (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
error opening SFILE
IERR = 2
error reading from SFILE
IERR = 3
prerequisite requirements for API are not met

---

## RUN

**Python syntax**: `ierr = run(option, tpause, nprt, nplt, crtplt)`

Use this API to calculate PSSE state-space dynamic simulations.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_RUN  OPTION  TPAUSE  NPRT  NPLT  CRTPLT
Python command syntax:
ierr = run(option, tpause, nprt, nplt, crtplt)
Fortran command syntax:
CALL RUNAPI(OPTION, TPAUSE, NPRT, NPLT, CRTPLT, IERR)
Where:
Integer OPTION
network solution convergence monitor option (input; 0 by default).
OPTION = 1
automatically print the convergence monitor
OPTION = 0
print the convergence monitor only if it is en-
abled via the CM interrupt control code
Real TPAUSE
value of simulated time at which the simulation should next pause
(input; no default allowed).
Integer NPRT
number of time steps between the printing of the channel values (in-
put; unchanged).
Integer NPLT
number of time steps between the writing of the output channel val-
ues to the current channel output file (input; unchanged).
Integer CRTPLT
number of time steps between the plotting of those channel val-
ues that have been designated as CRT output channels (input; un-
changed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
activity STRT needs to be executed
IERR = 2
invalid OPTION value
IERR = 3
generators are not converted
IERR = 4
error opening the current channel output file
IERR = 5
prerequisite requirements for API are not met

---

## RWDY

**Python syntax**: `ierr = rwdy(options, out, ofile)`

Use this API to replicate portions of dynamics model data in the form of either a breaker duty data file, unit
inertia and governor data file, or PSSPLT relay characteristic data file.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_RWDY OPTIONS(1)..OPTIONS(3) OUT OFILE
Python command syntax:
ierr = rwdy(options, out, ofile)
Fortran command syntax:
CALL RWDYAPI(OPTIONS, OUT, OFILE, IERR)
Where:
Integer OPTIONS (3)
array of 3 elements specifying (input).
OPTIONS(1)
type of file to be (1 by default)
OPTIONS(1) = 1
breaker duty data file
OPTIONS(1) = 2
unit inertia and governor data file
OPTIONS(1) = 3
PSSPLT relay characteristic data file
OPTIONS(2)
machine limits flag for activity INLF (ignored
unless OPTIONS(1) = 2) (0 by default)
OPTIONS(2) = 0
include machine limits
OPTIONS(2) = 1
suppress machine limits
OPTIONS(3)
flag indicating the treatment of machines
without governor models in activity INLF (ig-
nored unless OPTIONS(1) = 2) (0 by default)
OPTIONS(3) = 0
use the working case limits
OPTIONS(3) = 1
treat them as non-dispatchable
Integer OUT
destination selection (input; 1 by default).
OUT = 0
direct output to a data file specified by OFILE
OUT = 1
direct output to the current report device
Character*260 OFILE
name of the file to which data records are to be written (input; blank
by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPTIONS value
IERR = 2
invalid OUT value
IERR = 3
error opening OFILE
IERR = 4
prerequisite requirements for API are not met

---

## SET_CHNFIL_TYPE

**Python syntax**: `ierr = set_chnfil_type(status)`

Use this API to set/Get the channel output file type (extended type or not).
This API routine was first introduced in release 33.8.0.
Batch command syntax:
BAT_SET_CHNFIL_TYPE  STATUS ICODE
Python command syntax:
ierr = set_chnfil_type(status)
ierr, status = set_chnfil_type()
Fortran command syntax:
CALL SET_CHNFIL_TYPE(STATUS, ICODE, IERR)
Where:
Integer STATUS
value of the option setting (input; if batch command or ICODE is 0 or
negative; unchanged by default) (if ICODE is positive).
STATUS = 0
channel output file is not of extended type
(.out)
STATUS = 1
channel output file is of extended type (.outx)
Integer ICODE
indicates the operation mode of the API (1 by default).
ICODE = 0
set the option setting to the value specified in
STATUS
ICODE > 0
return the current value of the option setting
in STATUS
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## SET_DISABLE_RUN

**Python syntax**: `ierr = set_disable_run(status)`

Use this API to enable or disable the simulation option setting that precludes dynamic simulation runs in
the event there are fatal errors in the model data.
This API routine was first introduced in release 33.10.0 and 34.2.0.
Batch command syntax:
BAT_SET_DISABLE_RUN STATUS
Python command syntax:
ierr = set_disable_run(status)
ierr, status = set_disable_run()
Fortran command syntax:
CALL SET_DISABLE_RUN(STATUS, ICODE, IERR)
Where:
Integer STATUS
option setting (input; if batch command or ICODE is 0 or negative;
unchanged by default) (if ICODE is positive).
STATUS = 0
Do not disable dynamic simulation run if
there is fatal data error
STATUS = 1
Disable dynamic simulation run if there is fa-
tal data error
Integer ICODE
operation mode of the API (no default allowed).
ICODE = 0
set the option setting to the value specified in
STATUS
ICODE > 0
return the current value of the option setting
in STATUS
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
pre-requisite requirements for API are not met

---

## SET_FREQ_RELAY_V_THRESH

**Python syntax**: `ierr = set_freq_relay_v_thresh(frelvthresh)`

This API is used to set voltage threshold for use in frequency relay models.
This API routine was first introduced in release 34.6.0.
Batch command syntax:
BAT_SET_FREQ_RELAY_V_THRESH  FRELVTHRESH
Python command syntax:
ierr = set_freq_relay_v_thresh(frelvthresh)
ierr, frelvthresh  = set_freq_relay_v_thresh()
Fortran command syntax:
CALL SET_FREQ_RELAY_V_THRESH(FRELVTHRESH, ICODE, IERR)
Where:
Real FRELVTHRESH
(input; Voltage threshold for use in frequency relay models: if batch
command or ICODE is 0 or negative; unchanged by default if ICODE
is positive. This value can be used in frequency relay models as the
minimum PU voltage for frequency measurement.).
Integer ICODE
operation mode of API (no default allowed).
ICODE = 0
set the option setting to the value specified in
FRelVThresh.
ICODE = 1
return the current value of the option setting
in FRelVThresh.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API not met

---

## SET_GENANG

**Python syntax**: `ierr = set_genang(status, angle)`

This API routine is obsolete. It has been replaced by the API routine  set_genang_2 .
Use this API to enable or disable the simulation option setting that scans for generators for which the angle
differs from the angular average by more than a specified threshold.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SET_GENANG  STATUS  ANGLE
Python command syntax:
ierr = set_genang(status, angle)
ierr, status,angle = set_genang()
Fortran command syntax:
CALL SET_GENANG(STATUS, ANGLE, ICODE, IERR)
Where:
Integer STATUS
option setting (input; if batch command or ICODE is 0 or negative;
unchanged by default) (if ICODE is positive).
STATUS = 1
enable scanning for generators exceeding an-
gle threshold.
STATUS = 0
disable scanning option.
Real ANGLE
deviation threshold (input; if batch command or ICODE is 0 or nega-
tive; unchanged by default) (if ICODE is positive).
Integer ICODE
operation mode of the API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
STATUS and the threshold to the value speci-
fied in ANGLE.
ICODE > 0
return the current value of the option setting
in STATUS and the threshold in ANGLE.
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid angle threshold--must be >0.0 and
<360.0
IERR = 2
prerequisite requirements for API are not met

---

## SET_GENANG_2

**Python syntax**: `ierr = set_genang_2(status, angle, mbase)`

This API routine is obsolete. It has been replaced by the API routine  set_genang_3 .
Use this API to enable or disable the simulation option setting that scans for generators for which the angle
differs from the angular average by more than a specified threshold. Scanning, if enabled, will be done for
all machines whose machine MVA is greater than the specified value
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SET_GENANG_2  STATUS  ANGLE    MBASE
Python command syntax:
ierr = set_genang_2(status, angle, mbase)
ierr, status,angle,mbase = set_genang_2()
Fortran command syntax:
CALL SET_GENANG_2(STATUS, ANGLE, MBASE, ICODE, IERR)
Where:
Integer STATUS
option setting (input; if batch command or ICODE is 0 or negative;
unchanged by default) (if ICODE is positive).
STATUS = 1
enable scanning for generators exceeding an-
gle threshold.
STATUS = 0
disable scanning option.
Real ANGLE
deviation threshold (input; if batch command or ICODE is 0 or nega-
tive; unchanged by default) (if ICODE is positive).
Real MBASE
machine size (MVA) (input; if batch command or ICODE is 0 or nega-
tive; unchanged by default) (if ICODE is positive). All machines whose
MVAR ratings are above this threshold will be scanned).
Integer ICODE
operation mode of the API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
STATUS and the threshold values specified in
ANGLE and MBASE.
ICODE > 0
return the current value of the option setting
in STATUS and the threshold values in ANGLE
and MBASE
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid angle threshold--must be >0.0 and
<360.0
IERR = 2
invalid angle threshold--must be >= 0.0
IERR = 3
prerequisite requirements for API are not met

---

## SET_GENANG_3

**Python syntax**: `ierr = set_genang_3(status, angle, mbase, trip)`

Use this API to enable or disable the simulation option setting that scans for generators for which the angle
differs from the angular average by more than a specified threshold. Scanning, if enabled, will be done for
all machines whose machine MVA is greater than the specified value
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SET_GENANG_3  STATUS ANGLE MBASE TRIP
Python command syntax:
ierr = set_genang_3(status, angle, mbase, trip)
ierr, status, angle, mbase, trip = set_genang_3()
Fortran command syntax:
CALL SET_GENANG_3(STATUS, ANGLE, MBASE, TRIP, ICODE, IERR)
Where:
Integer STATUS
value of the option setting (input; if batch command or ICODE is 0 or
negative; unchanged by default) (if ICODE is positive).
STATUS = 1
enable scanning for generators exceeding an-
gle threshold.
STATUS = 0
disable scanning option.
Real ANGLE
value of the deviation threshold (input; if batch command or ICODE is
0 or negative; unchanged by default) (if ICODE is positive).
Real MBASE
machine size (MVA) (input; if batch command or ICODE is 0 or nega-
tive; unchanged by default) (if ICODE is positive). All machines whose
MVAR ratings are above this threshold will be scanned).
Integer TRIP
monitor trip flag (input; if batch command or ICODE is 0 or nega-
tive; unchanged by default) (if ICODE is positive). All machines whose
MVAR ratings are above this threshold will be scanned).
TRIP = 1
trip generators
TRIP = 0
monitor generators only
Integer ICODE
operation mode of the API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
STATUS and the threshold values specified in
ANGLE, MBASE and TRIP
ICODE > 0
return the current value of the option setting
in STATUS and the threshold values in ANGLE,
MBASE and TRIP
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid angle threshold--must be >0.0 and
<360.0
IERR = 2
invalid angle threshold--must be >= 0.0
IERR = 3
prerequisite requirements for API are not met

---

## SET_GENANG_SUBSYS_FLAG

**Python syntax**: `ierr = set_genang_subsys_flag(all, sid)`

Use this API api for get/set the flag that is used for the subsystem defintion for performing scan for gen-
erators exceeding angle threshold. When the subsystem flag is set, the API will also flag those buses con-
tained in subsystem SID.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SET_GENANG_SUBSYS_FLAG  ALL SID
Python command syntax:
ierr = set_genang_subsys_flag(all, sid)
ierr, all = set_genang_subsys_flag()
Fortran command syntax:
CALL SET_GENANG_SUBSYS_FLAG(ALL, SID, ICODE, IERR)
Where:
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ICODE
operation mode of the API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
ALL
ICODE > 0
return the current value of the option setting
in ALL
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid ALL value
IERR = 2
invalid SID value
IERR = 3
prerequisite requirements for API are not met

---

## SET_GENPWR

**Python syntax**: `ierr = set_genpwr(status, power)`

Use this API to enable or disable the simulation option setting that scans for generators for which the me-
chanical power differs from its electrical power by more than a specified threshold.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SET_GENPWR  STATUS  POWER
Python command syntax:
ierr = set_genpwr(status, power)
ierr, status,power = set_genpwr()
Fortran command syntax:
CALL SET_GENPWR(STATUS, POWER, ICODE, IERR)
Where:
Integer STATUS
option setting (input; if batch command or ICODE is 0 or negative;
unchanged by default) (if ICODE is positive).
STATUS = 1
enable scanning for generators exceeding
power unbalance threshold
STATUS = 0
disable scanning option
Real POWER
power unbalance threshold (input; if batch command or ICODE is 0
or negative; unchanged by default) (if ICODE is positive).
Integer ICODE
operation mode of the API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
STATUS and the threshold values specified in
POWER
ICODE > 0
return the current value of the option setting
in STATUS and the threshold values in POWER
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid power unbalance threshold - must be
>0.0 and <10.0
IERR = 2
prerequisite requirements for API are not met

---

## SET_GENSPDEV

**Python syntax**: `ierr = set_genspdev(status, speed, trip)`

Use this API to enable or disable the simulation option setting that scans for generators for which the
speed deviation is more than a specified threshold.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SET_GENSPDEV  STATUS SPEED TRIP
Python command syntax:
ierr = set_genspdev(status, speed, trip)
ierr, status, speed, trip = set_genspdev()
Fortran command syntax:
CALL SET_GENSPDEV(STATUS, SPEED, TRIP, ICODE, IERR)
Where:
Integer STATUS
option setting (input; if batch command or ICODE is 0 or negative;
unchanged by default) (if ICODE is positive).
STATUS = 1
enable scanning for generator speeds exceed-
ing speed deviation threshold
STATUS = 0
disable scanning option
Real SPEED
speed deviation threshold (input; if batch command or ICODE is 0 or
negative; unchanged by default) (if ICODE is positive).
Integer TRIP
monitor trip flag (input; if batch command or ICODE is 0 or nega-
tive; unchanged by default) (if ICODE is positive). All machines whose
MVAR ratings are above this threshold will be scanned).
TRIP = 1
trip generators
TRIP = 0
monitor generators only
Integer ICODE
operation mode of the API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
STATUS and the threshold values specified in
SPEED and TRIP
ICODE > 0
return the current value of the option setting
in STATUS and the threshold values in SPEED
and TRIP
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid speed deviation threshold - must be
>0.0
IERR = 2
prerequisite requirements for API are not met

---

## SET_GENSPDEV_SUBSYS_FLAG

**Python syntax**: `ierr = set_genspdev_subsys_flag(all, sid)`

Use this API api for get/set the flag that is used for the subsystem defintion for performing scans for gener-
ators for which the speed deviation is more than a specified threshold.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SET_GENSPDEV_SUBSYS_FLAG  ALL SID
Python command syntax:
ierr = set_genspdev_subsys_flag(all, sid)
ierr, all = set_genspdev_subsys_flag()
Fortran command syntax:
CALL SET_GENSPDEV_SUBSYS_FLAG(ALL, SID, ICODE, IERR)
Where:
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ICODE
operation mode of the API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
ALL
ICODE > 0
return the current value of the option setting
in ALL
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid ALL value
IERR = 2
invalid SID value
IERR = 3
prerequisite requirements for API are not met

---

## SET_LOAD_MODEL_THRESH

**Python syntax**: `ierr = set_load_model_thresh(lmwthresh, lpqthresh, lvtthresh)`

This API is used to set the MW, P over Q, and load bus voltage thresholds for load models.
This API routine was first introduced in release 34.6.0.
Batch command syntax:
BAT_SET_LOAD_MODEL_THRESH  LMWTHRESH LPQTHRESH LVTTHRESH
Python command syntax:
ierr = set_load_model_thresh(lmwthresh, lpqthresh, lvtthresh)
ierr, lmwthresh, lpqthresh, lvtthresh = set_load_model_thresh()
Fortran command syntax:
CALL SET_LOAD_MODEL_THRESH(LMWTHRESH, LPQTHRESH, LVTTHRESH, ICODE, IERR)
Where:
Real LMWTHRESH
(input; MW threshold for applying load models: if batch command
or ICODE is 0 or negative; unchanged by default if ICODE is positive.
This threshold can be used in load models to decide whether the load
model should be applied or not.).
Real LPQTHRESH
(input; P by Q (absolute value) threshold for applying load models: if
batch command or ICODE is 0 or negative; unchanged by default if
ICODE is positive. This threshold can be used in load models to decide
whether the load model should be applied or not.).
Real LVTTHRESH
(input; pu load bus voltage threshold for applying load models: if
batch command or ICODE is 0 or negative; unchanged by default if
ICODE is positive. This threshold can be used in load models to decide
whether the load model should be applied or not.).
Integer ICODE
operation mode of API (no default allowed).
ICODE = 0
set the option setting to the value specified in
LMWThresh, LPQThresh, and LVtThresh.
ICODE = 1
return the current value of the option setting
in LMWThresh, LPQThresh, and LVtThresh.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API not met

---

## SET_MODEL_DEBUG_OUTPUT_FLAG

**Python syntax**: `ierr = set_model_debug_output_flag(status)`

Use this API to enable or disable the simulation option setting for dynamic model debug output.
This API routine was first introduced in release 33.12.0 and 34.5.0.
Batch command syntax:
BAT_SET_MODEL_DEBUG_OUTPUT_FLAG  STATUS
Python command syntax:
ierr = set_model_debug_output_flag(status)
ierr, status = set_model_debug_output_flag()
Fortran command syntax:
CALL SET_MODEL_DEBUG_OUTPUT_FLAG(STATUS, ICODE, IERR)
Where:
Integer STATUS
option setting (input; if Batch command or for Python if specified as
an argument, or for Fortran if ICODE is 0; no default allowed).
STATUS = 0
disable dynamic model debug output
STATUS = 1
enable dynamic model debug output
Integer ICODE
operation mode of the API (no default allowed).
ICODE = 0
set the option setting to the value specified in
STATUS
ICODE = 1
return the current value of the option setting
in STATUS
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## SET_NETFRQ

**Python syntax**: `ierr = set_netfrq(status)`

Use this API to enable or disable the simulation option setting that models the frequency dependence of
network parameters.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SET_NETFRQ  STATUS
Python command syntax:
ierr = set_netfrq(status)
ierr, status = set_netfrq()
Fortran command syntax:
CALL SET_NETFRQ(STATUS, ICODE, IERR)
Where:
Integer STATUS
option setting (input; if batch command or ICODE is 0 or negative;
unchanged by default) (if ICODE is positive).
STATUS = 0
disable network frequency dependence
STATUS = 1
enable network frequency dependence
Integer ICODE
operation mode of the API (no default allowed).
ICODE = 0
set the option setting to the value specified in
STATUS
ICODE > 0
return the current value of the option setting
in STATUS
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## SET_NEXT_CHANNEL

**Python syntax**: `ierr = set_next_channel(ival)`

Use this API to assign the next available channel index value.
This API routine was first introduced in release 31.0.2.
Batch command syntax:
BAT_SET_NEXT_CHANNEL  IVAL
Python command syntax:
ierr = set_next_channel(ival)
Fortran command syntax:
CALL SET_NEXT_CHANNEL(IVAL, IERR)
Where:
Integer IVAL
value to assign as the next available channel index (input).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid channel index
IERR = 2
index is beyond the maximum allowed
IERR = 3
prerequisite requirements for API are not met

---

## SET_NEXT_ICON

**Python syntax**: `ierr = set_next_icon(ival)`

Use this API to assign the next available ICON index value.
This API routine was first introduced in release 31.0.2.
Batch command syntax:
BAT_SET_NEXT_ICON  IVAL
Python command syntax:
ierr = set_next_icon(ival)
Fortran command syntax:
CALL SET_NEXT_ICON(IVAL, IERR)
Where:
Integer IVAL
value to assign as the next available ICON index (input).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid ICON index
IERR = 2
index is beyond the maximum allowed
IERR = 3
prerequisite requirements for API are not met

---

## SET_NEXT_VAR

**Python syntax**: `ierr = set_next_var(ival)`

Use this API to assign the next available VAR index value.
This API routine was first introduced in release 31.0.2.
Batch command syntax:
BAT_SET_NEXT_VAR  IVAL
Python command syntax:
ierr = set_next_var(ival)
Fortran command syntax:
CALL SET_NEXT_VAR(IVAL, IERR)
Where:
Integer IVAL
value to assign as the next available VAR index (input).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid VAR index
IERR = 2
index is beyond the maximum allowed
IERR = 3
prerequisite requirements for API are not met

---

## SET_OSSCAN

**Python syntax**: `ierr = set_osscan(status, trip)`

Use this API to enable or disable the simulation option setting that scans for out-of-step conditions using a
generic relay.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SET_OSSCAN  STATUS  TRIP
Python command syntax:
ierr = set_osscan(status, trip)
ierr, status,trip = set_osscan()
Fortran command syntax:
CALL SET_OSSCAN(STATUS, TRIP, ICODE, IERR)
Where:
Integer STATUS
option setting (input; if batch command or ICODE is 0 or negative;
unchanged by default) (if ICODE is positive).
STATUS = 0
disable out-of-step scanning
STATUS = 1
enable out-of-step scanning
Integer TRIP
monitor trip flag (input; unchanged).
TRIP = 0
monitor only
TRIP = 1
trip out-of-step circuits
Integer ICODE
operation mode of the API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
STATUS and the trip flag to the value specified
in TRIP.
ICODE > 0
return the current value of the option setting
in STATUS and the trip flag in TRIP.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## SET_OSSCAN_2

**Python syntax**: `ierr = set_osscan_2(status, trip, exclxfmr)`

This API routine is obsolete. It has been replaced by the API routine  SET_OSSCAN_2 .
Use this API to enable or disable the simulation option setting that scans for out-of-step conditions using a
generic relay.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SET_OSSCAN_2  STATUS  TRIP  EXCLXFMR
Python command syntax:
ierr = set_osscan_2(status, trip, exclxfmr)
ierr, status,trip,exclxfmr = set_osscan_2()
Fortran command syntax:
CALL SET_OSSCAN_2(STATUS, TRIP, EXCLXFMR, ICODE, IERR)
Where:
Integer STATUS
option setting (input; if batch command or ICODE is 0 or negative;
unchanged by default) (if ICODE is positive).
STATUS = 0
disable out-of-step scanning
STATUS = 1
enable out-of-step scanning
Integer TRIP
monitor or trip flag (input; unchanged).
TRIP = 0
monitor only
TRIP = 1
trip out-of-step circuits
Integer EXCLXFMR
flag to include or exclude transformer for out-of-step check (input; no
default allowed).
EXCLXFMR = 1
exclude transformer in out-of-step scan
EXCLXFMR = 0
do not exclude (i.e., include) transformer in
out-of-step scan
Integer ICODE
operation mode of the API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
STATUS, TRIP, and EXCLXFMR.
ICODE > 0
return the current value of the option setting
in STATUS, TRIP, and EXCLXFMR.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## SET_OSSCAN_SUBSYS_FLAG

**Python syntax**: `ierr = set_osscan_subsys_flag(all, sid)`

Use this API api for get/set the flag that is used for the subsystem defintion for performing scans for out-of-
step conditions using a generic relay.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SET_OSSCAN_SUBSYS_FLAG  ALL SID
Python command syntax:
ierr = set_osscan_subsys_flag(all, sid)
ierr, all = set_osscan_subsys_flag()
Fortran command syntax:
CALL SET_OSSCAN_SUBSYS_FLAG(ALL, SID, ICODE, IERR)
Where:
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID.
ALL = 1
process all buses.
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ICODE
indicates the operation mode of the API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
ALL
ICODE > 0
return the current value of the option setting
in ALL
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid ALL value
IERR = 2
invalid SID value
IERR = 3
prerequisite requirements for API are not met

---

## SET_RELANG

**Python syntax**: `ierr = set_relang(switch, ibusex, id)`

Use this API to enable or disable the simulation option setting that expresses the ANGLE array relative to a
designated reference angle.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SET_RELANG  SWITCH  IBUSEX  'ID'
Python command syntax:
ierr = set_relang(switch, ibusex, id)
ierr, switch,ibusex,id = set_relang()
Fortran command syntax:
CALL SET_RELANG(SWITCH, IBUSEX, ID, ICODE, IERR)
Where:
Integer SWITCH
option setting (input; if batch command or ICODE is 0 or negative;
unchanged by default) (if ICODE is positive).
SWITCH = 0
disable relative angle calculation (use ab-
solute angles)
SWITCH = 1
enable relative angle calculation
Integer IBUSEX
relative angle calculation to be applied (input; if batch command or
ICODE is 0 or negative; unchanged by default) (if ICODE is positive).
IBUSEX > 0
use machine ID at bus IBUSEX as the refer-
ence machine
IBUSEX = 0
use system average angle
IBUSEX = -1
use system weighted average angle
Character*2 ID
machine identifier (input; if batch command or ICODE is 0 or nega-
tive; '1' by default) (if ICODE is positive).
Integer ICODE
operation mode of the API (no default allowed).
ICODE < 0
set the option setting to the value specified in
SWITCH and the relative angle parameters to
the values specified in IBUSEX and ID.
ICODE > 0
return the current value of the option setting
in SWITCH and the relative angle parameters
in IBUSEX and ID.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid IBUSEX value
IERR = 2
bus not found
IERR = 3
machine not found
IERR = 4
prerequisite requirements for API are not met

---

## SET_RELSCN

**Python syntax**: `ierr = set_relscn(status)`

Use this API to enable or disable the simulation option setting that scans branches using a generic branch
relay.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SET_RELSCN  STATUS
Python command syntax:
ierr = set_relscn(status)
ierr, status = set_relscn()
Fortran command syntax:
CALL SET_RELSCN(STATUS, ICODE, IERR)
Where:
Integer STATUS
option setting (input; if batch command or ICODE is 0 or negative;
unchanged by default) (if ICODE is positive).
STATUS = 0
disable relay scanning
STATUS = 1
enable relay scanning
Integer ICODE
operation mode of the API (no default allowed).
ICODE < 0
set the option setting to the value specified in
STATUS
ICODE > 0
return the current value of the option setting
in STATUS
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## SET_RELSCN_SUBSYS_FLAG

**Python syntax**: `ierr = set_relscn_subsys_flag(all, sid)`

Use this API api for get/set the flag that is used for the subsystem defintion for performing scans of branch-
es using a generic branch relay.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SET_RELSCN_SUBSYS_FLAG  ALL SID
Python command syntax:
ierr = set_relscn_subsys_flag(all, sid)
ierr, all = set_relscn_subsys_flag()
Fortran command syntax:
CALL SET_RELSCN_SUBSYS_FLAG(ALL, SID, ICODE, IERR)
Where:
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID.
ALL = 1
process all buses.
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ICODE
indicates the operation mode of the API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
ALL
ICODE > 0
return the current value of the option setting
in ALL
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid ALL value
IERR = 2
invalid SID value
IERR = 3
prerequisite requirements for API are not met

---

## SET_VLTSCN

**Python syntax**: `ierr = set_vltscn(status, vhi, vlo)`

Use this API to enable or disable the simulation option setting that scans buses for high or low values of
voltage magnitude.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SET_VLTSCN  STATUS  VHI  VLO
Python command syntax:
ierr = set_vltscn(status, vhi, vlo)
ierr, status,vhi,vlo = set_vltscn()
Fortran command syntax:
CALL SET_VLTSCN(STATUS, VHI, VLO, ICODE, IERR)
Where:
Integer STATUS
option setting (input; if batch command or ICODE is 0 or negative;
unchanged by default) (if ICODE is positive).
STATUS = 1
enable voltage scanning
STATUS = 1
disable voltage scanning
Real VHI
high voltage threshold (input; if batch command or ICODE is 0 or
negative; unchanged by default) (if ICODE is positive).
Real VLO
low voltage threshold (input; if batch command or ICODE is 0 or neg-
ative; unchanged by default) (if ICODE is positive).
Integer ICODE
operation mode of the API (no default allowed).
ICODE < 0
set the option setting to the value specified in
STATUS and the voltage limits to VHI and VLO.
ICODE > 0
return the current value of the option setting
in STATUS and the voltage limits in VHI and
VLO.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid specification of VHI and VLO
IERR = 2
prerequisite requirements for API are not met

---

## SET_VLTSCN_SUBSYS_FLAG

**Python syntax**: `ierr = set_vltscn_subsys_flag(all, sid)`

Use this API api for get/set the flag that is used for the subsystem definition for performing scans of buses
for high or low voltage magnitudes.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SET_VLTSCN_SUBSYS_FLAG  ALL SID
Python command syntax:
ierr = set_vltscn_subsys_flag(all, sid)
ierr, all = set_vltscn_subsys_flag()
Fortran command syntax:
CALL SET_VLTSCN_SUBSYS_FLAG(ALL, SID, ICODE, IERR)
Where:
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID.
ALL = 1
process all buses.
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ICODE
indicates the operation mode of the API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
ALL
ICODE > 0
return the current value of the option setting
in ALL
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid ALL value
IERR = 2
invalid SID value
IERR = 3
prerequisite requirements for API are not met

---

## SET_VOLTAGE_DIP_CHECK

**Python syntax**: `ierr = set_voltage_dip_check(vdpchk, vdpthr, vdpdur)`

This API is used to enable or disable the simulation option setting which scans buses for voltage dip (back-
swing).
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_SET_VOLTAGE_DIP_CHECK  VDPCHK   VDPTHR   VDPDUR
Python command syntax:
ierr = set_voltage_dip_check(vdpchk, vdpthr, vdpdur)
ierr, vdpchk, vdpthr, vdpdur = set_voltage_dip_check()
Fortran command syntax:
CALL SET_VOLTAGE_DIP_CHECK(VDPCHK, VDPTHR, VDPDUR, ICODE, IERR)
Where:
Integer VDPCHK
(input; flag to set voltage dip check: if command or ICODE is 0 or
negative; unchanged).
VDPCHK = 0
disable voltage dip check
VDPCHK = 1
enable voltage dip check
Real VDPTHR
(input; voltage dip threshold in per unit: if batch command or ICODE
is 0 or negative; unchanged by default. if ICODE is positive. If the
voltage swings-back below this threshold a timer is imitated to check
for the dip duration).
Real VDPDUR
(input; voltage dip duration in seconds: if batch command or ICODE
is 0 or negative; unchanged).
Integer ICODE
operation mode of API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
VDPCHK, VDPTHR, and VDPDUR.
ICODE > 0
return the current value of the option setting
in VDPCHK, VDPTHR, and VDPDUR.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API not met

---

## SET_VOLTAGE_REC_CHECK

**Python syntax**: `ierr = set_voltage_rec_check(vprchk, vsrchk, vprthr, vprtim, vsrthr,`

This API is used to enable or disable the simulation option setting which scans buses for voltage recovery
(primary and secondary recovery).
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_SET_VOLTAGE_REC_CHECK  VPRCHK   VSRCHK   VPRTHR   VPRTIM   VSRTHR
VSRTIM
Python command syntax:
ierr = set_voltage_rec_check(vprchk, vsrchk, vprthr, vprtim, vsrthr,
vsrtim)
ierr, vprchk, vsrchk, vprthr, vprtim, vsrthr, vsrtim =
set_voltage_rec_check()
Fortran command syntax:
CALL SET_VOLTAGE_REC_CHECK(VPRCHK, VSRCHK, VPRTHR, VPRTIM, VSRTHR, VSRTIM,
ICODE, IERR)
Where:
Integer VPRCHK
(input; flag to set voltage primary recovery check: if batch command
or ICODE is 0 or negative; unchanged).
VPRCHK = 0
disable primary recovery check
VPRCHK = 1
enable primary recovery check
Integer VSRCHK
(input; flag to set voltage secondary recovery check: if batch com-
mand or ICODE is 0 or negative; unchanged).
VSRCHK = 0
disable secondary recovery check
VSRCHK = 1
enable secondary recovery check
Real VPRTHR
(input; voltage primary recovery threshold in per unit: if batch com-
mand or ICODE is 0 or negative; unchanged).
Real VPRTIM
(input; voltage primary recovery time in seconds: if batch command
or ICODE is 0 or negative; unchanged).
Real VSRTHR
(input; voltage secondary recovery threshold in per unit: if batch
command or ICODE is 0 or negative; unchanged).
Real VSRTIM
(input; voltage secondary recovery time in seconds: if batch com-
mand or ICODE is 0 or negative; unchanged).
Integer ICODE
operation mode of API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
VPRCHK, VSRCHK, VPRTHR, VPRTIM, VSRTHR
and VSRTIM.
ICODE > 0
return the current value of the option set-
ting in VPRCHK, VSRCHK, VPRTHR, VPRTIM,
VSRTHR and VSRTIM.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid specification of VPRTHR and VSRTHR
IERR = 2
invalid specification of VPRTIM and VSRTIM
IERR = 3
prerequisite requirements for API not met

---

## SET_VOLT_VIOL_SUBSYS_FLAG

**Python syntax**: `ierr = set_volt_viol_subsys_flag(all)`

This API is used to set the flag to denote the bus subsystem to be used for voltage violation (voltage recov-
ery and voltage dip) checks.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SET_VOLT_VIOL_SUBSYS_FLAG  ALL
Python command syntax:
ierr = set_volt_viol_subsys_flag(all)
ierr, all = set_volt_viol_subsys_flag()
Fortran command syntax:
CALL SET_VOLT_VIOL_SUBSYS_FLAG(ALL, ICODE, IERR)
Where:
Integer ALL
flag to set the subsystem definition for performing voltage viola-
tion check (input; if batch command or ICODE is 0 or negative; un-
changed by default) (if ICODE is positive).
ALL = 0
Use existing bus subsystem definition
ALL = 1
Do voltage violation check on all buses
Integer ICODE
Indicates the operation mode of API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
ALL
ICODE > 0
return the current value of the option setting
in ALL
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
Invalid ALL value
IERR = 2
prerequisite requirements for API not met

---

## SET_ZSORCE_RECONCILE_FLAG

**Python syntax**: `ierr = set_zsorce_reconcile_flag(status)`

Use this API to enable or disable the simulation option setting for automatic ZSORCE reconciliation.
This API routine was first introduced in release 33.10.0 and 34.2.0.
Batch command syntax:
BAT_SET_ZSORCE_RECONCILE_FLAG  STATUS
Python command syntax:
ierr = set_zsorce_reconcile_flag(status)
ierr, status = set_zsorce_reconcile_flag()
Fortran command syntax:
CALL SET_ZSORCE_RECONCILE_FLAG(STATUS, ICODE, IERR)
Where:
Integer STATUS
option setting (input; if Batch command or for Python if specified as
an argument, or for Fortran if ICODE is 0; no default allowed).
STATUS = 0
disable ZSORCE reconciliation
STATUS = 1
enable ZSORCE reconciliation
Integer ICODE
operation mode of the API (no default allowed).
ICODE = 0
set the option setting to the value specified in
STATUS
ICODE = 1
return the current value of the option setting
in STATUS
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## SIZE_DS

**Python syntax**: `ierr = size_ds()`

Use this API to obtain a summary of utilization in the general purpose dynamics data storage arrays as well
as in the various model connection and allocation tables contained in dynamics working memory.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_SIZE_DS
Python command syntax:
ierr = size_ds()
Fortran command syntax:
CALL SIZE_DS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## SNAP

**Python syntax**: `ierr = snap(status, sfile)`

Use this API to save PSSE dynamics working memory into a Snapshot file.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SNAP STATUS(1)..STATUS(5) SFILE
Python command syntax:
ierr = snap(status, sfile)
Fortran command syntax:
CALL SNAPNW(STATUS, SFILE, IERR)
Where:
Integer STATUS (5)
array of 5 elements specifying save options. For each entry, -1 may
be specified to indicate that the number of elements of the corre-
sponding array(s) to save in the Snapshot File is 1 through the next
available - 1(input).
STATUS(1)
number of CONs to save (next available-1 by
default)
STATUS(2)
number of STATEs to save (next available-1
by default)
STATUS(3)
number of VARs to save (next available-1 by
default)
STATUS(4)
number of ICONs to save (next available-1 by
default)
STATUS(5)
number of channels to save (next available-1
by default)
Character*260 SFILE
snapshot file; '*' to use the most recently accessed snapshot file in
the current execution of PSSE (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid STATUS value
IERR = 2
error opening SFILE
IERR = 3
error writing to SFILE
IERR = 4
prerequisite requirements for API are not met

---

## STRT

**Python syntax**: `ierr = strt(option, outfile)`

This API routine is obsolete. It has been replaced by the API routine  strt_2 .
Use this API to initialize a PSSE dynamic simulation for state-space simulations (i.e., in preparation for ac-
tivity RUN) and to specify the channel output file into which the output channel values are to be recorded
during the dynamic simulation.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_STRT  OPTION  OUTFILE
Python command syntax:
ierr = strt(option, outfile)
Fortran command syntax:
CALL STRTAPI(OPTION, OUTFILE, IERR)
Where:
Integer OPTION
network solution convergence monitor option (input; 0 by default).
OPTION = 0
print the convergence monitor only if it is en-
abled via the CM interrupt control code.
OPTION = 1
automatically print the convergence monitor.
Character*260 OUTFILE
name of the channel output file (blank to bypass recording of the
output channel values in a Channel Output File) (input; blank by de-
fault).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
generators are not converted
IERR = 2
invalid OPTION value
IERR = 3
Prior initialization modified the loads--pick up
original converted case
IERR = 4
error opening OUTFILE
IERR = 5
prerequisite requirements for API are not met

---

## STRT_2

**Python syntax**: `ierr = strt_2(options, outfile)`

This API routine is the second release of the dynamic simulation initialization function. Use this API routine
to initialize a PSSE dynamic simulation for state-space simulations (i.e., in preparation for activity RUN) and
to specify the channel output file into which the output channel values are to be recorded during the dy-
namic simulation.
This API routine was first introduced in release 33.9.0 and 34.2.0.
Batch command syntax:
BAT_STRT_2  OPTIONS  OUTFILE
Python command syntax:
ierr = strt_2(options, outfile)
Fortran command syntax:
CALL STRT_2(OPTIONS, OUTFILE, IERR)
Where:
Integer OPTIONS (2)
array of 2 elements specifying simulation initialization options(in-
put).
OPTIONS(1)
Network solution convergence monitor op-
tion
OPTIONS(1) = 0
bypass printing of the network solution con-
vergence monitor
OPTIONS(1) = 1
print the network solution convergence mon-
itor
OPTIONS(2)
Missing machine model netting option.
OPTIONS(2) = 0
treat as a fatal error
OPTIONS(2) = 1
net machine power
Character*260 OUTFILE
channel output file (blank to bypass recording of the output channel
values in a channel output file) (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
generators are not converted
IERR = 2
invalid OPTIONS value
IERR = 3
prior initialization modified the loads - pick up
original converted case
IERR = 4
error opening OUTFILE
IERR = 5
prerequisite requirements for API are not met

---

## SWSLIST

**Python syntax**: `ierr = swslist(sid, all, status)`

Use this API to list switched shunt models connected to subsystem buses along with their storage locations
in the dynamics data arrays.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_SWSLIST SID ALL STATUS
Python command syntax:
ierr = swslist(sid, all, status)
Fortran command syntax:
CALL SWSLIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
subsystem identifier. Valid subsystem identifiers range from 0 to 11.
Subsystem SID must have been previously defined (input; 0 by de-
fault).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS
active/bypassed flag (input; 0 by default).
STATUS = 0
active and bypassed models
STATUS = 1
active models only
STATUS = 2
bypassed models only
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## TRIG_VOLT_VIOLATION_CHECK

**Python syntax**: `ierr = trig_volt_violation_check(status)`

This API is used to trigger voltage violation (voltage recovery, voltage dip) checks.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_TRIG_VOLT_VIOLATION_CHECK  STATUS
Python command syntax:
ierr = trig_volt_violation_check(status)
ierr, status = trig_volt_violation_check()
Fortran command syntax:
CALL TRIG_VOLT_VIOLATION_CHECK(STATUS, ICODE, IERR)
Where:
Integer STATUS
option setting (input).
STATUS = 0
disable voltage violation check
STATUS = 1
trigger voltage violation
Integer ICODE
operation mode of the API (no default allowed).
ICODE <= 0
set the option setting to the value specified in
STATUS
ICODE > 0
return the current value of the option setting
in STATUS
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API not met

---

## WNLIST

**Python syntax**: `ierr = wnlist(sid, all, status)`

Use this API to list wind models connected to subsystem buses along with their storage locations in the dy-
namics data arrays.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_WNLIST SID ALL STATUS
Python command syntax:
ierr = wnlist(sid, all, status)
Fortran command syntax:
CALL WNLIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
subsystem identifier. Valid subsystem identifiers range from 0 to 11.
Subsystem SID must have been previously defined (input; 0 by de-
fault).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID.
ALL = 1
process all buses.
Integer STATUS (2)
array of 2 elements specifying API options(input).
STATUS(1)
active/bypassed flag (0 by default)
STATUS(1) = 0
active and bypassed models
STATUS(1) = 1
active models only
STATUS(1) = 2
bypassed models only
STATUS(2)
wind model type (1 by default)
STATUS(2) = 1
all wind models
STATUS(2) = 2
wind generator models
STATUS(2) = 3
wind electrical models
STATUS(2) = 4
wind mechanical models
STATUS(2) = 5
wind pitch models
STATUS(2) = 6
wind aerodynamic models
STATUS(2) = 7
wind gust models
STATUS(2) = 8
wind auxiliary signal models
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## Dynamic Simulation Output Channel Operation

**Python syntax**: `ierr = change_channel(chnarg,adrarg, idnarg)`

8.2. Output Channel Operations
Output Channel Operations contains API routines that deals with managing channel output operations, and
with assigning quantities to output channels.
8.2.1. Dynamic Simulation Output Channel Operation
CHANGE_CHANNEL
Use this API to change the channel address and the channel identifier of a specified output channel.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_CHANGE_CHANNEL  CHNARG  ADRARG  IDNARG
Python command syntax:
ierr = change_channel(chnarg,adrarg, idnarg)
Fortran command syntax:
CALL CHANGE_CHANNEL(CHNARG, ADRARG, IDNARG, IERR)
Where:
Integer CHNARG
channel number for which the channel address and/or channel iden-
tifier has to be changed (input; no default allowed).
Integer ADRARG
channel address (input; unchanged).
Character*32 IDNARG
channel identifier (input; unchanged).
Integer IERR
error code (output).
IERR = -1
warnings - one or more of: - channel number
is larger than NCHAN
IERR = 0
no error
IERR = 1
invalid channel number
IERR = 2
channel number is at or beyond the next
available channel
IERR = 3
invalid channel address
IERR = 4
prerequisite requirements for API are not met
CHSB
Use this API to specify, on a subsystem basis, the simulation variables to monitor during dynamic simula-
tion runs (activity CHSB).
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_CHSB  SID  ALL  STATUS(1)..STATUS(6)
Python command syntax:
ierr = chsb(sid, all, status)
Fortran command syntax:
CALL CHSBNW(SID, ALL, STATUS, IERR)
Where:
Integer SID
valid area, bus, owner, or zone subsystem identifier. Valid subsystem
identifiers range from 0 to 11. Area, bus, owner, or zone subsystem
SID must have been previously defined (input; 0 by default).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 1
process all buses
ALL = 0
process only buses in subsystem SID
Integer STATUS (6)
array of 6 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
starting VAR index, or -1 for the next avail-
able (next available by default)
STATUS(3)
starting ICON index, or -1 for the next avail-
able (next available by default)
STATUS(4)
used to indicate the type of quantities to be
placed in channels (1 by default)
STATUS(4) = 1
machine, bus, load, branch quantities by bus
subsystem
STATUS(4) = 2
tie quantity by area subsystem
STATUS(4) = 3
tie quantity by zone subsystem
STATUS(4) = 4
power totals for an area subsystem
STATUS(4) = 5
power totals for a zone subsystem
STATUS(4) = 6
power totals for an owner subsystem
STATUS(4) = 7
power totals for all buses
STATUS(4) = 8
machine angle statistics
STATUS(5)
quantity code (1 by default). If STATUS(4) =
4, 5, 6, 7 or 8 then STATUS(5) is ignored)
If STATUS(4) = 1:
STATUS(5) = 1
ANGLE, machine relative rotor angle (de-
grees).
STATUS(5) = 2
PELEC, machine electrical power (pu on
SBASE).
STATUS(5) = 3
QELEC, machine reactive power.
STATUS(5) = 4
ETERM, machine terminal voltage (pu).
STATUS(5) = 5
EFD, generator main field voltage (pu).
STATUS(5) = 6
PMECH, turbine mechanical power (pu on
MBASE).
STATUS(5) = 7
SPEED, machine speed deviation from nomi-
nal (pu).
STATUS(5) = 8
XADIFD, machine field current (pu).
STATUS(5) = 9
ECOMP, voltage regulator compensated volt-
age (pu).
STATUS(5) = 10
VOTHSG, stabilizer output signal (pu).
STATUS(5) = 11
VREF, voltage regulator voltage setpoint
(pu).
STATUS(5) = 12
BSFREQ, bus pu frequency deviations.
STATUS(5) = 13
VOLT, bus pu voltages (complex).
STATUS(5) = 14
voltage and angle
STATUS(5) = 15
flow (P).
STATUS(5) = 16
flow (P and Q).
STATUS(5) = 17
flow (MVA).
STATUS(5) = 18
apparent impedance (R and X).
STATUS(5) = 21
ITERM.
STATUS(5) = 22
machine apparent impedance
STATUS(5) = 23
VUEL, minimum excitation limiter output
signal (pu).
STATUS(5) = 24
VOEL, maximum excitation limiter output
signal (pu).
STATUS(5) = 25
PLOAD.
STATUS(5) = 26
QLOAD.
STATUS(5) = 27
GREF, turbine governor reference.
STATUS(5) = 28
LCREF, turbine load control reference.
STATUS(5) = 29
WVLCTY, wind velocity (m/s).
STATUS(5) = 30
WTRBSP, wind turbine rotor speed deviation
(pu).
STATUS(5) = 31
WPITCH, pitch angle (degrees).
STATUS(5) = 32
WAEROT, aerodynamic torque (pu on
MBASE).
STATUS(5) = 33
WROTRV, rotor voltage (pu on MBASE).
STATUS(5) = 34
WROTRI, rotor current (pu on MBASE).
STATUS(5) = 35
WPCMND, active power command from
wind control (pu on MBASE).
STATUS(5) = 36
WQCMND, reactive power command from
wind control (pu on MBASE).
STATUS(5) = 37
WAUXSG, output of wind auxiliary control
(pu on MBASE).
STATUS(6)
out-of-service equipment option (0 by de-
fault)
STATUS(6) = 0
omit out-of-service equipment
STATUS(6) = 1
include out-of-service equipment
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
invalid STATUS value
IERR = 4
have just assigned channel n, which is the
highest channel number
IERR = 5
trying to assign locations beyond the end of
the VAR or ICON array
IERR = 6
machine angle statistics are already assigned
to channels
IERR = 7
n monitoring models specified--pointer table
full
IERR = 8
next channel is greater than the maximum al-
lowed channel number
IERR = 9
prerequisite requirements for API are not met
CRT_PLOT_CHANNEL
Use this API to assign one of the main simulation output channels to a designated CRT plot channel.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CRT_PLOT_CHANNEL  CRTCHAN  CHANNEL  CMIN  CMAX
Python command syntax:
ierr = crt_plot_channel(crtchan, channel, cmin, cmax)
Fortran command syntax:
CALL CRT_PLOT_CHANNEL(CRTCHAN, CHANNEL, CMIN, CMAX, IERR)
Where:
Integer CRTCHAN
CRT plot channel number (1 through 6) (input; no default allowed).
Integer CHANNEL
number of the main simulation channel to be assigned to CRT chan-
nel number CRTCHAN (must be between 1 and the number of out-
put channels allowed at the present size level of PSSE), or 0 to disable
CRT plot channel CRTCHAN (input; unchanged).
Real CMIN
minimum plotting scale value for this CRT plot channel (input; un-
changed).
Real CMAX
maximum plotting scale value for this CRT plot channel (input; un-
changed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
error occurred
IERR = 1
invalid CRTCHAN value
IERR = 2
invalid CHANNEL value
IERR = 3
CMIN is not less than CMAX
IERR = 4
prerequisite requirements for API are not met
IERR = -1
warnings - one or more of: - CHANNEL is larg-
er than NCHAN
DELETE_ALL_PLOT_CHANNELS
Use this API to delete all the plot channels in the working case. Use of this API will reset the number of plot
channels to zero and the next channel to one.
This API routine was first introduced in release 32.2.1.
Batch command syntax:
BAT_DELETE_ALL_PLOT_CHANNELS
Python command syntax:
ierr = delete_all_plot_channels()
Fortran command syntax:
CALL DELETE_ALL_PLOT_CHANNELS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met
DMPC
Use this API to replicate the output channel specifications from dynamics working memory in the form of a
response file suitable for transferring them to another snapshot that models essentially the same system.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DMPC OPTIONS(1)..OPTIONS(4) OUT OFILE
Python command syntax:
ierr = dmpc(options, out, ofile)
Fortran command syntax:
CALL DMPCAPI(OPTIONS, OUT, OFILE, IERR)
Where:
Integer OPTIONS (4)
array of 4 elements specifying (input).
OPTIONS(1)
channel selection code (1 by default)
OPTIONS(1) = 0
skip channels containing STATEs or VARs not
associated with channel monitoring models
OPTIONS(1) = 1
include all channels
OPTIONS(2)
starting channel code (-1 by default)
OPTIONS(2) < 0
start at next available channel
OPTIONS(2) = 0
keep existing channel numbers
OPTIONS(2) > 0
starting channel number
OPTIONS(3)
starting VAR code for channel monitoring
models (-1 by default)
OPTIONS(3) < 0
start at next available VAR
OPTIONS(3) = 0
keep existing VAR indices
OPTIONS(3) > 0
starting VAR index
OPTIONS(4)
starting ICON code for channel monitoring
models (-1 by default)
OPTIONS(4) < 0
start at next available ICON
OPTIONS(4) = 0
keep existing ICON indices
OPTIONS(4) > 0
starting ICON index
Integer OUT
destination selection (input; 1 by default).
OUT = 0
direct output to a data file specified by OFILE
OUT = 1
direct output to the current report device
Character*260 OFILE
name of the file to which data records are to be written (when OUT is
0) (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPTIONS(1) value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
starting VAR index is greater than the largest
VAR index allowed
IERR = 4
starting ICON index is greater than the largest
ICON index allowed
IERR = 5
invalid OUT value
IERR = 6
error opening file OFILE
IERR = 7
prerequisite requirements for API are not met
LIST_CHANNEL_MODELS
Use this API to tabulate the output channel monitoring models referenced in the dynamic model.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_LIST_CHANNEL_MODELS STATUS
Python command syntax:
ierr = list_channel_models(status)
Fortran command syntax:
CALL LIST_CHANNEL_MODELS(STATUS, IERR)
Where:
Integer STATUS
category of channel monitoring models to be listed (input; 0 by de-
fault).
STATUS = 0
all output channel monitoring models
STATUS = 1
only models monitoring equipment that ex-
ists in the power flow working case
STATUS = 2
only models monitoring equipment that is
not present in the power flow working case
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid STATUS value
IERR = 2
prerequisite requirements for API are not met
REMOVE_UNUSED_CHAN_MODELS
Use this API to delete from the output channel monitoring model table those model references indicating
equipment that is not present in the power flow working case.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_REMOVE_UNUSED_CHAN_MODELS
Python command syntax:
ierr = remove_unused_chan_models()
Fortran command syntax:
CALL REMOVE_UNUSED_CHAN_MODELS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met
SCANCHANNELS
Scan Channels
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_SCANCHANNELS NSCANTYPE NNUMCHANNSTOOUTPUT NCHANNMIN NCHANNMAX
NNUMQUANTFILTERS NFILTERS(1)..NFILTERS(NNUMQUANTFILTERS) FTIMEMIN
FTIMEMAX FBANDMIN FBANDMAX SFILTERMASK SFILENAME
Python command syntax:
scanchannels(nscantype, nnumchannstooutput, nchannmin, nchannmax,
nnumquantfilters, nfilters, ftimemin, ftimemax, fbandmin, fbandmax,
sfiltermask, sfilename)
Fortran command syntax:
CALL SCANCHANNELS(NSCANTYPE, NNUMCHANNSTOOUTPUT, NCHANNMIN, NCHANNMAX,
NNUMQUANTFILTERS, NFILTERS, FTIMEMIN, FTIMEMAX, FBANDMIN, FBANDMAX,
SFILTERMASK, SFILENAME)
Where:
Integer NSCANTYPE
(input).
Integer NNUMCHANNSTOOUTPUT
(input).
Integer NCHANNMIN
(input).
Integer NCHANNMAX
(input).
Integer NNUMQUANTFILTERS
(input).
Integer NFILTERS (nNumQuantFil-
ters)
Integer Array with Filter Quanitity Types (input).
Real FTIMEMIN
(input).
Real FTIMEMAX
(input).
Real FBANDMIN
(input).
Real FBANDMAX
(input).
character*8 SFILTERMASK
Channel Identifier Mask (input).
character*260 SFILENAME
The filename or filepath to the respective .out or .outx file (input).

---

## Assign Machine Quantities to Output Channels

**Python syntax**: `ierr = machine_app_r_x_channel(status, id, ident)`

MACHINE_APP_R_X_CHANNEL
Use this API to add a pair of output channels containing the apparent impedance of the system, as seen
from the terminals of a specified machine, along with a corresponding call to the GENTMZ monitoring
model.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_MACHINE_APP_R_X_CHANNEL  STATUS(1)..STATUS(4)  'ID'  'IDENT(1)'
'IDENT(2)'
Python command syntax:
ierr = machine_app_r_x_channel(status, id, ident)
Fortran command syntax:
CALL MACHINE_APP_R_X_CHANNEL(STATUS, ID, IDENT, IERR)
Where:
Integer STATUS (4)
array of 4 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
starting VAR index, or -1 for the next avail-
able (next available by default)
STATUS(3)
starting ICON index, or -1 for the next avail-
able (next available by default)
STATUS(4)
number of the bus to which the machine
for which the apparent impedance is to be
placed in channels is connected (no default
allowed)
Character*2 ID
machine identifier (input; '1' by default).
Character*32 IDENT (2)
two identifiers to be assigned to the two channels. If a blank channel
identifier is specified, the API generates an appropriate channel iden-
tifier (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
starting VAR index is greater than the largest
VAR index allowed
IERR = 4
starting ICON index is greater than the largest
ICON index allowed
IERR = 5
model GENTMZ needs 2 VARs but the last one
exceeds the largest VAR index allowed
IERR = 6
model GENTMZ needs 2 ICONs but the last
one exceeds the largest ICON index allowed
IERR = 7
the maximum number of channel monitoring
models has already been specified
IERR = 8
model GENTMZ needs 2 channels but the last
one exceeds the largest channel number al-
lowed
IERR = 9
bus not found
IERR = 10
machine not found
IERR = 11
prerequisite requirements for API are not met
MACHINE_ARRAY_CHANNEL
Use this API to add an output channel containing a plant related model variable of a designated type for a
specified machine.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_MACHINE_ARRAY_CHANNEL  STATUS(1)..STATUS(3)  'ID'  'IDENT'
Python command syntax:
ierr = machine_array_channel(status, id, ident)
Fortran command syntax:
CALL MACHINE_ARRAY_CHANNEL(STATUS, ID, IDENT, IERR)
Where:
Integer STATUS (3)
array of 3 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
used to indicate the quantity to be placed in
an channel (1 by default)
STATUS(2) = 1
ANGLE, machine relative rotor angle (de-
grees)
STATUS(2) = 2
PELEC, machine electrical power (pu on
SBASE)
STATUS(2) = 3
QELEC, machine reactive power
STATUS(2) = 4
ETERM, machine terminal voltage (pu)
STATUS(2) = 5
EFD, generator main field voltage (pu)
STATUS(2) = 6
PMECH, turbine mechanical power (pu on
MBASE)
STATUS(2) = 7
SPEED, machine speed deviation from nomi-
nal (pu)
STATUS(2) = 8
XADIFD, machine field current (pu)
STATUS(2) = 9
ECOMP, voltage regulator compensated volt-
age (pu)
STATUS(2) = 10
VOTHSG, stabilizer output signal (pu)
STATUS(2) = 11
VREF, voltage regulator voltage setpoint (pu)
STATUS(2) = 12
VUEL, minimum excitation limiter output sig-
nal (pu)
STATUS(2) = 13
VOEL, maximum excitation limiter output
signal (pu)
STATUS(2) = 14
GREF, turbine governor reference
STATUS(2) = 15
LCREF, turbine load control reference
STATUS(2) = 16
WVLCTY, wind velocity (m/s)
STATUS(2) = 17
WTRBSP, wind turbine rotor speed deviation
(pu)
STATUS(2) = 18
WPITCH, pitch angle (degrees)
STATUS(2) = 19
WAEROT, aerodynamic torque (pu on MBASE)
STATUS(2) = 20
WROTRV, rotor voltage (pu on MBASE)
STATUS(2) = 21
WROTRI, rotor current (pu on MBASE)
STATUS(2) = 22
WPCMND, active power command from wind
control (pu on MBASE)
STATUS(2) = 23
WQCMND, reactive power command from
wind control (pu on MBASE)
STATUS(2) = 24
WAUXSG, output of wind auxiliary control
(pu on MBASE)
STATUS(3)
number of the bus to which the machine
for which the quantity is to be placed in an
channel is connected (no default allowed)
Character*2 ID
machine identifier (input; '1' by default).
Character*32 IDENT
identifier to be assigned to the channel. If a blank channel identifier
is specified, the API generates an appropriate channel identifier (in-
put; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
bus not found
IERR = 4
machine not found
IERR = 5
prerequisite requirements for API are not met
MACHINE_ITERM_CHANNEL
Use this API to add an output channel containing the terminal current of a specified machine, along with a
corresponding call to the GENTMC monitoring model.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_MACHINE_ITERM_CHANNEL  STATUS(1)..STATUS(4)  'ID'  'IDENT'
Python command syntax:
ierr = machine_iterm_channel(status, id, ident)
Fortran command syntax:
CALL MACHINE_ITERM_CHANNEL(STATUS, ID, IDENT, IERR)
Where:
Integer STATUS (4)
array of 4 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
starting VAR index, or -1 for the next avail-
able (next available by default)
STATUS(3)
starting ICON index, or -1 for the next avail-
able (next available by default)
STATUS(4)
number of the bus to which the machine for
which the terminal current is to be placed in
an channel is connected (no default allowed)
Character*2 ID
machine identifier (input; '1' by default).
Character*32 IDENT
identifier to be assigned to the channel. If a blank channel identifier
is specified, the API generates an appropriate channel identifier (in-
put; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
starting VAR index is greater than the largest
VAR index allowed
IERR = 4
starting ICON index is greater than the largest
ICON index allowed
IERR = 5
model GENTMC needs 2 VARs but the last one
exceeds the largest VAR index allowed
IERR = 6
model GENTMC needs 2 ICONs but the last
one exceeds the largest ICON index allowed
IERR = 7
the maximum number of channel monitoring
models has already been specified
IERR = 8
bus not found
IERR = 9
machine not found
IERR = 10
prerequisite requirements for API are not met

---

## Assign Branch Quantities to Output Channels

**Python syntax**: `ierr = branch_app_r_x_channel(status, id, ident)`

BRANCH_APP_R_X_CHANNEL
Use this API to add a pair of output channels containing the apparent impedance, as seen at the from bus
of a specified branch, along with a corresponding call to the RELAY2 monitoring model.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_BRANCH_APP_R_X_CHANNEL  STATUS(1)..STATUS(5)  'ID'  'IDENT(1)'
'IDENT(2)'
Python command syntax:
ierr = branch_app_r_x_channel(status, id, ident)
Fortran command syntax:
CALL BRANCH_APP_R_X_CHANNEL(STATUS, ID, IDENT, IERR)
Where:
Integer STATUS (5)
array of 5 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
starting VAR index, or -1 for the next avail-
able (next available by default)
STATUS(3)
starting ICON index, or -1 for the next avail-
able (next available by default)
STATUS(4)
number of the from bus of the branch for
which apparent impedance is to be placed in
channels (no default allowed)
STATUS(5)
number of the to bus of the branch for which
apparent impedance is to be placed in chan-
nels (no default allowed)
Character*2 ID
circuit identifier (input; '1' by default).
Character*32 IDENT (2)
two identifiers to be assigned to the two channels. If a blank channel
identifier is specified, the API generates an appropriate channel iden-
tifier (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
starting VAR index is greater than the largest
VAR index allowed
IERR = 4
starting ICON index is greater than the largest
ICON index allowed
IERR = 5
model RELAY2 needs 3 ICONs but the last one
exceeds the largest ICON index allowed
IERR = 6
the maximum number of channel monitoring
models has already been specified
IERR = 7
model RELAY2 needs 2 VARs but the last one
exceeds the largest VAR index allowed
IERR = 8
model RELAY2 needs 2 channels but the last
one exceeds the largest channel number al-
lowed
IERR = 9
bus not found
IERR = 10
branch not found
IERR = 11
prerequisite requirements for API are not met
BRANCH_MVA_CHANNEL
Use this API to add an output channel containing the MVA flow at the from bus of a specified branch,
along with a corresponding call to the FLOW1 monitoring model.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_BRANCH_MVA_CHANNEL  STATUS(1)..STATUS(5)  'ID'  'IDENT'
Python command syntax:
ierr = branch_mva_channel(status, id, ident)
Fortran command syntax:
CALL BRANCH_MVA_CHANNEL(STATUS, ID, IDENT, IERR)
Where:
Integer STATUS (5)
array of 5 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
starting VAR index, or -1 for the next avail-
able (next available by default)
STATUS(3)
starting ICON index, or -1 for the next avail-
able (next available by default)
STATUS(4)
number of the from bus of the branch for
which MVA flow is to be placed in an channel
(no default allowed)
STATUS(5)
number of the to bus of the branch for which
MVA is to be placed in an channel (no default
allowed)
Character*2 ID
circuit identifier (input; '1' by default).
Character*32 IDENT
identifier to be assigned to the channel. If a blank channel identifier
is specified, the API generates an appropriate channel identifier (in-
put; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
starting VAR index is greater than the largest
VAR index allowed
IERR = 4
starting ICON index is greater than the largest
ICON index allowed
IERR = 5
model FLOW1 needs 3 ICONs but the last one
exceeds the largest ICON index allowed
IERR = 6
the maximum number of channel monitoring
models has already been specified
IERR = 7
bus not found
IERR = 8
branch not found
IERR = 9
prerequisite requirements for API are not met
BRANCH_P_AND_Q_CHANNEL
Use this API to add a pair of output channels containing the active and reactive power flow at the from bus
of a specified branch, along with a corresponding call to the FLOW1 monitoring model.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_BRANCH_P_AND_Q_CHANNEL  STATUS(1)..STATUS(5)  'ID'  'IDENT(1)'
'IDENT(2)'
Python command syntax:
ierr = branch_p_and_q_channel(status, id, ident)
Fortran command syntax:
CALL BRANCH_P_AND_Q_CHANNEL(STATUS, ID, IDENT, IERR)
Where:
Integer STATUS (5)
array of 5 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
starting VAR index, or -1 for the next avail-
able (next available by default)
STATUS(3)
starting ICON index, or -1 for the next avail-
able (next available by default)
STATUS(4)
number of the from bus of the branch for
which active and reactive power flows are to
be placed in channels (no default allowed)
STATUS(5)
number of the to bus of the branch for which
active and reactive power flows are to be
placed in channels (no default allowed)
Character*2 ID
circuit identifier (input; '1' by default).
Character*32 IDENT (2)
two identifiers to be assigned to the two channels. If a blank channel
identifier is specified, the API generates an appropriate channel iden-
tifier (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
starting VAR index is greater than the largest
VAR index allowed
IERR = 4
starting ICON index is greater than the largest
ICON index allowed
IERR = 5
model FLOW1 needs 3 ICONs but the last one
exceeds the largest ICON index allowed
IERR = 6
the maximum number of channel monitoring
models has already been specified
IERR = 7
model FLOW1 needs 2 VARs but the last one
exceeds the largest VAR index allowed
IERR = 8
model FLOW1 needs 2 channels but the last
one exceeds the largest channel number al-
lowed
IERR = 9
bus not found
IERR = 10
branch not found
IERR = 11
prerequisite requirements for API are not met
BRANCH_P_CHANNEL
Use this API to add an output channel containing the active power flow at the from bus of a specified
branch, along with a corresponding call to the FLOW1 monitoring model.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_BRANCH_P_CHANNEL  STATUS(1)..STATUS(5)  'ID'  'IDENT'
Python command syntax:
ierr = branch_p_channel(status, id, ident)
Fortran command syntax:
CALL BRANCH_P_CHANNEL(STATUS, ID, IDENT, IERR)
Where:
Integer STATUS (5)
array of 5 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
starting VAR index, or -1 for the next avail-
able (next available by default)
STATUS(3)
starting ICON index, or -1 for the next avail-
able (next available by default)
STATUS(4)
number of the from bus of the branch for
which active power flow is to be placed in an
channel (no default allowed)
STATUS(5)
number of the to bus of the branch for which
active power flow is to be placed in an chan-
nel (no default allowed)
Character*2 ID
circuit identifier (input; '1' by default).
Character*32 IDENT
identifier to be assigned to the channel. If a blank channel identifier
is specified, the API generates an appropriate channel identifier (in-
put; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
starting VAR index is greater than the largest
VAR index allowed
IERR = 4
starting ICON index is greater than the largest
ICON index allowed
IERR = 5
model FLOW1 needs 3 ICONs but the last one
exceeds the largest ICON index allowed
IERR = 6
the maximum number of channel monitoring
models has already been specified
IERR = 7
bus not found
IERR = 8
branch not found
IERR = 9
prerequisite requirements for API are not met
THREE_WND_APP_R_X_CHANNEL
Use this API to add a pair of output channels containing the apparent impedance as seen at the from bus
of a specified three-winding transformer, along with a corresponding call to the RELAY3 monitoring model.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_THREE_WND_APP_R_X_CHANNEL  STATUS(1)..STATUS(6)  'ID'  'IDENT(1)'
'IDENT(2)'
Python command syntax:
ierr = three_wnd_app_r_x_channel(status, id, ident)
Fortran command syntax:
CALL THREE_WINDING_APP_R_X_CHANNEL(STATUS, ID, IDENT, IERR)
Where:
Integer STATUS (6)
array of 6 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
starting VAR index, or -1 for the next avail-
able (next available by default)
STATUS(3)
starting ICON index, or -1 for the next avail-
able (next available by default)
STATUS(4)
number of the from bus of the three-winding
transformer for which apparent impedance is
to be placed in channels (no default allowed)
STATUS(5)
number of one of the to buses of the three-
winding transformer for which apparent im-
pedance is to be placed in channels (no de-
fault allowed)
STATUS(6)
number of the third bus of the three-winding
transformer for which apparent impedance is
to be placed in channels (no default allowed)
Character*2 ID
circuit identifier (input; '1' by default).
Character*32 IDENT (2)
two identifiers to be assigned to the two channels. If a blank channel
identifier is specified, the API generates an appropriate channel iden-
tifier (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
starting VAR index is greater than the largest
VAR index allowed
IERR = 4
starting ICON index is greater than the largest
ICON index allowed
IERR = 5
model RELAY3 needs 4 ICONs but the last one
exceeds the largest ICON index allowed
IERR = 6
the maximum number of channel monitoring
models has already been specified
IERR = 7
model RELAY3 needs 2 VARs but the last one
exceeds the largest VAR index allowed
IERR = 8
model RELAY3 needs 2 channels but the last
one exceeds the largest channel number al-
lowed
IERR = 9
bus not found
IERR = 10
branch not found
IERR = 11
prerequisite requirements for API are not met
THREE_WND_MVA_CHANNEL
Use this API to add an output channel containing the MVA flow at the from bus of a specified three-wind-
ing transformer, along with a corresponding call to the FLOW3 monitoring model.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_THREE_WND_MVA_CHANNEL  STATUS(1)..STATUS(6)  'ID'  'IDENT'
Python command syntax:
ierr = three_wnd_mva_channel(status, id, ident)
Fortran command syntax:
CALL THREE_WINDING_MVA_CHANNEL(STATUS, ID, IDENT, IERR)
Where:
Integer STATUS (6)
array of 6 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
starting VAR index, or -1 for the next avail-
able (next available by default)
STATUS(3)
starting ICON index, or -1 for the next avail-
able (next available by default)
STATUS(4)
number of the from bus of the three-wind-
ing transformer for which MVA flow is to be
placed in an channel (no default allowed)
STATUS(5)
number of one of the to buses of the three-
winding transformer for which MVA flow is
to be placed in an channel (no default al-
lowed)
STATUS(6)
number of the third bus of the three-wind-
ing transformer for which MVA flow is to be
placed in an channel (no default allowed)
Character*2 ID
circuit identifier (input; '1' by default).
Character*32 IDENT
identifier to be assigned to the channel. If a blank channel identifier
is specified, the API generates an appropriate channel identifier (in-
put; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
starting VAR index is greater than the largest
VAR index allowed
IERR = 4
starting ICON index is greater than the largest
ICON index allowed
IERR = 5
model FLOW3 needs 4 ICONs but the last one
exceeds the largest ICON index allowed
IERR = 6
the maximum number of channel monitoring
models has already been specified
IERR = 7
bus not found
IERR = 8
branch not found
IERR = 9
prerequisite requirements for API are not met
THREE_WND_P_AND_Q_CHANNEL
Use this API to add a pair of output channels containing the active and reactive power flow at the from bus
of a specified three-winding transformer, along with a corresponding call to the FLOW3 monitoring model.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_THREE_WND_P_AND_Q_CHANNEL  STATUS(1)..STATUS(6)  'ID'  'IDENT(1)'
'IDENT(2)'
Python command syntax:
ierr = three_wnd_p_and_q_channel(status, id, ident)
Fortran command syntax:
CALL THREE_WINDING_P_AND_Q_CHANNEL(STATUS, ID, IDENT, IERR)
Where:
Integer STATUS (6)
array of 6 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
starting VAR index, or -1 for the next avail-
able (next available by default)
STATUS(3)
starting ICON index, or -1 for the next avail-
able (next available by default)
STATUS(4)
number of the from bus of the three-wind-
ing transformer for which active and reactive
power flows are to be placed in channels (no
default allowed)
STATUS(5)
number of one of the to buses of the three-
winding transformer for which active and re-
active power flows are to be placed in chan-
nels (no default allowed)
STATUS(6)
number of the third bus of the three-wind-
ing transformer for which active and reactive
power flows are to be placed in channels (no
default allowed)
Character*2 ID
circuit identifier (input; '1' by default).
Character*32 IDENT (2)
two identifiers to be assigned to the two channels. If a blank channel
identifier is specified, the API generates an appropriate channel iden-
tifier (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
starting VAR index is greater than the largest
VAR index allowed
IERR = 4
starting ICON index is greater than the largest
ICON index allowed
IERR = 5
model FLOW3 needs 4 ICONs but the last one
exceeds the largest ICON index allowed
IERR = 6
the maximum number of channel monitoring
models has already been specified
IERR = 7
model FLOW3 needs 2 VARs but the last one
exceeds the largest VAR index allowed
IERR = 8
model FLOW3 needs 2 channels but the last
one exceeds the largest channel number al-
lowed
IERR = 9
bus not found
IERR = 10
branch not found
IERR = 11
prerequisite requirements for API are not met
THREE_WND_P_CHANNEL
Use this API to add an output channel containing the active power flow at the from bus of a specified
three-winding transformer, along with a corresponding call to the FLOW3 monitoring model.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_THREE_WND_P_CHANNEL  STATUS(1)..STATUS(6)  'ID'  'IDENT'
Python command syntax:
ierr = three_wnd_p_channel(status, id, ident)
Fortran command syntax:
CALL THREE_WINDING_P_CHANNEL(STATUS, ID, IDENT, IERR)
Where:
Integer STATUS (6)
array of 6 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
starting VAR index, or -1 for the next avail-
able (next available by default)
STATUS(3)
starting ICON index, or -1 for the next avail-
able (next available by default)
STATUS(4)
number of the from bus of the three-winding
transformer for which active power flow is to
be placed in an channel (no default allowed)
STATUS(5)
number of one of the to buses of the three-
winding transformer for which active power
flow is to be placed in an channel (no default
allowed)
STATUS(6)
number of the third bus of the three-winding
transformer for which active power flow is to
be placed in an channel (no default allowed)
Character*2 ID
circuit identifier (input; '1' by default).
Character*32 IDENT
identifier to be assigned to the channel. If a blank channel identifier
is specified, the API generates an appropriate channel identifier (in-
put; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
starting VAR index is greater than the largest
VAR index allowed
IERR = 4
starting ICON index is greater than the largest
ICON index allowed
IERR = 5
model FLOW3 needs 4 ICONs but the last one
exceeds the largest ICON index allowed
IERR = 6
the maximum number of channel monitoring
models has already been specified
IERR = 7
bus not found
IERR = 8
branch not found
IERR = 9
prerequisite requirements for API are not met

---

## Assign Other Quantities to Output Channels

**Python syntax**: `ierr = bus_frequency_channel(status, ident)`

BUS_FREQUENCY_CHANNEL
Use this API to add an output channel containing the per unit frequency deviation at a specified bus.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_BUS_FREQUENCY_CHANNEL  STATUS(1)  STATUS(2)  'IDENT'
Python command syntax:
ierr = bus_frequency_channel(status, ident)
Fortran command syntax:
CALL BUS_FREQUENCY_CHANNEL(STATUS, IDENT, IERR)
Where:
Integer STATUS (2)
array of 2 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
number of the bus for which frequency de-
viation is to be placed in an channel is con-
nected (no default allowed)
Character*32 IDENT
identifier to be assigned to the channel. If a blank channel identifier
is specified, the API generates an appropriate channel identifier (in-
put; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
bus not found
IERR = 4
prerequisite requirements for API are not met
STATE_CHANNEL
Use this API to add an output channel containing the value of a specified STATE.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_STATE_CHANNEL  STATUS(1)  STATUS(2)  'IDENT'
Python command syntax:
ierr = state_channel(status, ident)
Fortran command syntax:
CALL STATE_CHANNEL(STATUS, IDENT, IERR)
Where:
Integer STATUS (2)
array of 2 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
index of the STATE for which the value is to
be placed in an channel (no default allowed)
Character*32 IDENT
identifier to be assigned to the channel. If a blank channel identifier
is specified, the API generates an appropriate channel identifier (in-
put; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
invalid STATE index
IERR = 4
prerequisite requirements for API are not met
VAR_CHANNEL
Use this API to add an output channel containing the value of a specified VAR.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_VAR_CHANNEL  STATUS(1)  STATUS(2)  'IDENT'
Python command syntax:
ierr = var_channel(status, ident)
Fortran command syntax:
CALL VAR_CHANNEL(STATUS, IDENT, IERR)
Where:
Integer STATUS (2)
array of 2 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
index of the VAR for which the value is to be
placed in an channel (no default allowed)
Character*32 IDENT
identifier to be assigned to the channel. If a blank channel identifier
is specified, the API generates an appropriate channel identifier (in-
put; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
invalid VAR index
IERR = 4
prerequisite requirements for API are not met
VOLTAGE_AND_ANGLE_CHANNEL
Use this API to add a pair of output channels containing the voltage magnitude in per unit and phase angle
in degrees of a specified bus, along with a corresponding call to the VOLMAG monitoring model.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_VOLTAGE_AND_ANGLE_CHANNEL  STATUS(1)..STATUS(4)  'IDENT(1)'
'IDENT(2)'
Python command syntax:
ierr = voltage_and_angle_channel(status, ident)
Fortran command syntax:
CALL VOLTAGE_AND_ANGLE_CHANNEL(STATUS, IDENT, IERR)
Where:
Integer STATUS (4)
array of 4 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
starting VAR index, or -1 for the next avail-
able (next available by default)
STATUS(3)
starting ICON index, or -1 for the next avail-
able (next available by default)
STATUS(4)
number of the bus for which voltage mag-
nitude and phase angle are to be placed in
channels (no default allowed)
Character*32 IDENT (2)
two identifiers to be assigned to the two channels. If a blank channel
identifier is specified, the API generates an appropriate channel iden-
tifier (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
starting VAR index is greater than the largest
VAR index allowed
IERR = 4
starting ICON index is greater than the largest
ICON index allowed
IERR = 5
the maximum number of channel monitoring
models has already been specified
IERR = 6
bus not found
IERR = 7
model VOLMAG needs 2 VARs but the last one
exceeds the largest VAR index allowed
IERR = 8
model VOLMAG needs 2 channels but the last
one exceeds the largest channel number al-
lowed
IERR = 9
prerequisite requirements for API are not met
VOLTAGE_CHANNEL
Use this API to add an output channel containing the voltage magnitude in per unit of a specified bus,
along with a corresponding call to the VOLMAG monitoring model.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_VOLTAGE_CHANNEL  STATUS(1)..STATUS(4)  'IDENT'
Python command syntax:
ierr = voltage_channel(status, ident)
Fortran command syntax:
CALL VOLTAGE_CHANNEL(STATUS, IDENT, IERR)
Where:
Integer STATUS (4)
array of 4 elements specifying (input).
STATUS(1)
starting channel index, or -1 for the next
available (next available by default)
STATUS(2)
starting VAR index, or -1 for the next avail-
able (next available by default)
STATUS(3)
starting ICON index, or -1 for the next avail-
able (next available by default)
STATUS(4)
number of the bus for which voltage magni-
tude is to be placed in an channel (no default
allowed)
Character*32 IDENT
identifier to be assigned to the channel. If a blank channel identifier
is specified, the API generates an appropriate channel identifier (in-
put; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid STATUS value
IERR = 2
starting channel number is greater than the
largest channel number allowed
IERR = 3
starting VAR index is greater than the largest
VAR index allowed
IERR = 4
starting ICON index is greater than the largest
ICON index allowed
IERR = 5
the maximum number of channel monitoring
models has already been specified
IERR = 6
bus not found
IERR = 7
prerequisite requirements for API are not met

---

## ADD_PLANT_MODEL

**Python syntax**: `ierr = add_plant_model(ibus, id, mtype, name, ibus2, id2, nicn, idata,`

8.3. Plant Related Models
Use this API to add a plant related model of a designated type to a specified machine. If a model of the des-
ignated type already exists at the machine, it is replaced.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_ADD_PLANT_MODEL  IBUS  'ID'  MTYPE  'NAME'  IBUS2 'ID2'  NICN  IDATA
CHDATA  NCON  RDATA
Python command syntax:
ierr = add_plant_model(ibus, id, mtype, name, ibus2, id2, nicn, idata,
chdata, ncon, rdata)
Fortran command syntax:
CALL ADD_PLANT_MODEL(IBUS, ID, MTYPE, NAME, IBUS2, ID2, NICN, IDATA,
CHDATA, NCON, RDATA, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; blank by default).
Integer MTYPE
model type (input; 1 by default).
MTYPE = 1
generator model.
MTYPE = 2
compensator model.
MTYPE = 3
stabilizer model.
MTYPE = 4
minimum excitation limiter model.
MTYPE = 5
maximum excitation limiter model.
MTYPE = 6
excitation system model.
MTYPE = 7
turbine-governor model.
MTYPE = 8
turbine-load controller model
MTYPE = 9
stator current limiter model
MTYPE = 10
power factor/var controller model
Character*16 NAME
model name (input; no default allowed).
Integer IBUS2
bus number of the second machine if this is a two machine model, or
0 for a single machine model (input; 0 by default).
Character*2 ID2
machine identifier of the second machine if this is a two machine
model, or ' ' for a single machine model (input; blank by default).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
machine model connection tables full--use
pack plant model tables function
IERR = 2
plant model tables are corrupt
IERR = 3
invalid MTYPE value
IERR = 4
unknown model NAME
IERR = 5
model is not consistent with MTYPE
IERR = 6
# CONs specified is not the number expected
IERR = 7
# ICONs specified is not the number expected
IERR = 8
second machine not found where one is re-
quired
IERR = 9
same machine specified as the first and sec-
ond machines
IERR = 10
maximum number of array elements exceed-
ed
IERR = 11
bus not found
IERR = 12
machine not found
IERR = 13
prerequisite requirements for API are not met

---

## CHANGE_PLMOD_CHRICN

**Python syntax**: `ierr = change_plmod_chricn(ibus, id, name, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of a designated
plant related model at a specified machine. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_PLMOD_CHRICN  IBUS  'ID'  'NAME'  J  'CHDATA'
Python command syntax:
ierr = change_plmod_chricn(ibus, id, name, j, chdata)
Fortran command syntax:
CALL CHANGE_PLMOD_CHRICN(IBUS, ID, NAME, J, CHDATA, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a plant-related model
IERR = 3
no <model type> model at this machine
IERR = 4
the <model type> model at this machine is
aaa not NAME
IERR = 5
no input ICONs used in model NAME
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
bus not found
IERR = 8
machine not found
IERR = 9
prerequisite requirements for API are not met

---

## CHANGE_PLMOD_CON

**Python syntax**: `ierr = change_plmod_con(ibus, id, name, j, rdata)`

Use this API to change the value of a CON of a designated plant related model at a specified machine.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_PLMOD_CON  IBUS  'ID'  'NAME'  J  RDATA
Python command syntax:
ierr = change_plmod_con(ibus, id, name, j, rdata)
Fortran command syntax:
CALL CHANGE_PLMOD_CON(IBUS, ID, NAME, J, RDATA, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a plant-related model
IERR = 3
no <model type> model at this machine
IERR = 4
the <model type> model at this machine is
aaa not NAME
IERR = 5
no CONs used in model NAME
IERR = 6
CON number outside of the CON range of this
model
IERR = 7
bus not found
IERR = 8
machine not found
IERR = 9
prerequisite requirements for API are not met

---

## CHANGE_PLMOD_DATA

**Python syntax**: `ierr = change_plmod_data(ibus,id,mtype,name,j,rdata,i,idata,chdata)`

This API routine is obsolete. It has been replaced by the API routines CHANGE_PLMOD_CON,
CHANGE_PLMOD_ICON,  and CHANGE_PLMOD_CHRICN .
Use this API to change the value of an ICON and/or CON of a plant related model of a designated type at a
specified machine.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_CHANGE_PLMOD_DATA  IBUS  'ID'  MTYPE  'NAME'  J  RDATA  I  IDATA
'CHDATA'
Python command syntax:
ierr = change_plmod_data(ibus,id,mtype,name,j,rdata,i,idata,chdata)
Fortran command syntax:
CALL CHANGE_PLMOD_DATA(IBUS,ID,MTYPE,NAME,J,RDATA,I,IDATA,CHDATA,IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Integer MTYPE
model type (input; 1 by default).
MTYPE = 1
generator model.
MTYPE = 2
compensator model.
MTYPE = 3
stabilizer model.
MTYPE = 4
minimum excitation limiter model.
MTYPE = 5
maximum excitation limiter model.
MTYPE = 6
excitation system model.
MTYPE = 7
turbine-governor model.
MTYPE = 8
turbine-load controller model.
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model, or 0 for no CON change (1 for CON(J), 2 for
CON(J+1), etc.) (input; 0 by default).
Real RDATA
new CON value (input; unchanged).
Integer I
ICON number to change relative to the start of the block of ICONs as-
signed to this model, or 0 for no ICON change (1 for ICON(I), 2 for
ICON(I+1), etc.) (input; 0 by default).
Integer IDATA
new integer ICON value (input; unchanged by default). When a char-
acter value is intended for an ICON value, the IDATA entry is ignored
and the integer ICON is set to 0).
Character*12 CHDATA
new character ICON value (no default allowed if the character ICON is
to be changed). When an integer value is intended for an ICON value,
the CHDATA entry must be either defaulted or specified as either '$$'
or ' '; the character ICON is set to '$$' (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid MTYPE value
IERR = 2
unknown model NAME
IERR = 3
no model of type MTYPE at this machine
IERR = 4
type MTYPE model at this machine is aaa not
xxx
IERR = 5
CON number exceeds the number of CONs
used by the model
IERR = 6
ICON number exceeds the number of ICONs
used by the model
IERR = 7
neither the CON nor ICON number is positive
IERR = 8
bus not found
IERR = 9
machine not found
IERR = 10
prerequisite requirements for API are not met

---

## CHANGE_PLMOD_ICON

**Python syntax**: `ierr = change_plmod_icon(ibus, id, name, j, idata)`

Use this API to change the value of an integer ICON of a designated plant related model at a specified ma-
chine. The corresponding character CHRICN is set to '$$'.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_PLMOD_ICON  IBUS  'ID'  'NAME'  J  IDATA
Python command syntax:
ierr = change_plmod_icon(ibus, id, name, j, idata)
Fortran command syntax:
CALL CHANGE_PLMOD_ICON(IBUS, ID, NAME, J, IDATA, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Integer IDATA
new integer ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a plant-related model
IERR = 3
no <model type> model at this machine
IERR = 4
the <model type> model at this machine is
aaa not NAME
IERR = 5
no input ICONs used in model NAME
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
bus not found
IERR = 8
machine not found
IERR = 9
prerequisite requirements for API are not met

---

## CHANGE_PLMOD_VAR

**Python syntax**: `ierr = change_plmod_var(ibus, id, name, j, rdata)`

Use this API to change the value of a VAR of a designated plant related model at a specified machine.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CHANGE_PLMOD_VAR  IBUS  'ID'  'NAME'  J  RDATA
Python command syntax:
ierr = change_plmod_var(ibus, id, name, j, rdata)
Fortran command syntax:
CALL CHANGE_PLMOD_VAR(IBUS, ID, NAME, J, RDATA, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(J), 2 for VAR(J+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a plant-related model
IERR = 3
no <model type> model at this machine
IERR = 4
the <model type> model at this machine is
aaa not NAME
IERR = 5
no VARs used in model NAME
IERR = 6
VAR number outside of the VAR range of this
model
IERR = 7
bus not found
IERR = 8
machine not found
IERR = 9
prerequisite requirements for API are not met

---

## GMB_ADD_PLANT_MODEL

**Python syntax**: `ierr = gmb_add_plant_model(ibus, id, name, ibus2, id2, nicn, idata,`

Use this API to add a plant related GMB model to a specified machine. If a model of the designated type al-
ready exists at the machine, it is replaced.
This API routine was first introduced in release 32.0.2.
Batch command syntax:
BAT_GMB_ADD_PLANT_MODEL  IBUS  'ID'  'NAME'  IBUS2 'ID2'  NICN  IDATA
CHDATA  NCON  RDATA
Python command syntax:
ierr = gmb_add_plant_model(ibus, id, name, ibus2, id2, nicn, idata,
chdata, ncon, rdata)
Fortran command syntax:
CALL GMB_ADD_PLANT_MODEL(IBUS, ID, NAME, IBUS2, ID2, NICN, IDATA, CHDATA,
NCON, RDATA, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer IBUS2
bus number of the second machine if this is a two machine model, or
0 for a single machine model (input; 0 by default).
Character*2 ID2
machine identifier of the second machine if this is a two machine
model, or ' ' for a single machine model (input; blank by default).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
machine model connection tables full--use
pack plant model tables function
IERR = 2
plant model tables are corrupt
IERR = 3
unlicensed GMB model
IERR = 4
error reading GMB model
IERR = 5
GMB model is not a plant type model
IERR = 6
# CONs specified is not the number expected
IERR = 7
# ICONs specified is not the number expected
IERR = 8
second machine not found where one is re-
quired
IERR = 9
same machine specified as the first and sec-
ond machines
IERR = 10
maximum number of array elements exceed-
ed
IERR = 11
number of user-defined models exceeds max-
imum allowed
IERR = 12
bus not found
IERR = 13
machine not found
IERR = 14
prerequisite requirements for API are not met

---

## PLMOD_CONSISTENCY

**Python syntax**: `ierr = plmod_consistency()`

Use this API to check consistency among the plant related models referenced at each machine.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_PLMOD_CONSISTENCY
Python command syntax:
ierr = plmod_consistency()
Fortran command syntax:
CALL PLMOD_CONSISTENCY(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## PLMOD_PACK

**Python syntax**: `ierr = plmod_pack()`

Use this API to remove entries that are marked as unused from the plant model connection tables and the
plant model array allocation tables. It packs the entries remaining in these tables at the front of the various
arrays.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_PLMOD_PACK
Python command syntax:
ierr = plmod_pack()
Fortran command syntax:
CALL PLMOD_PACK(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## PLMOD_REMOVE

**Python syntax**: `ierr = plmod_remove(ibus, id, mtype)`

Use this API to remove a plant related model of a designated type from a specified machine.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_PLMOD_REMOVE  IBUS  'ID'  MTYPE
Python command syntax:
ierr = plmod_remove(ibus, id, mtype)
Fortran command syntax:
CALL PLMOD_REMOVE(IBUS, ID, MTYPE, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; blank by default).
Integer MTYPE
model type (input; 1 by default).
MTYPE = 1
generator model
MTYPE = 2
compensator model
MTYPE = 3
stabilizer model
MTYPE = 4
minimum excitation limiter model
MTYPE = 5
maximum excitation limiter model
MTYPE = 6
excitation system model
MTYPE = 7
turbine-governor model
MTYPE = 8
turbine-load controller model
MTYPE = 9
stator current limiter model
MTYPE = 10
power factor/var controller model
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid MTYPE value
IERR = 2
no model of type MTYPE at this machine
IERR = 3
bus not found
IERR = 4
machine not found
IERR = 5
prerequisite requirements for API are not met

---

## PLMOD_STATUS

**Python syntax**: `ierr = plmod_status(ibus, id, mtype, status)`

Use this API to change the status of a plant related model of a designated type at a specified machine.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_PLMOD_STATUS  IBUS  'ID'  MTYPE  STATUS
Python command syntax:
ierr = plmod_status(ibus, id, mtype, status)
Fortran command syntax:
CALL PLMOD_STATUS(IBUS, ID, MTYPE, STATUS, IERR)
Where:
Integer IBUS
plant bus number (input; no default allowed).
Character*2 ID
machine identifier (input; blank by default).
Integer MTYPE
model type (input; 1 by default).
MTYPE = 1
generator model
MTYPE = 2
compensator model
MTYPE = 3
stabilizer model
MTYPE = 4
minimum excitation limiter model
MTYPE = 5
maximum excitation limiter model
MTYPE = 6
excitation system model
MTYPE = 7
turbine-governor model
MTYPE = 8
turbine-load controller model
MTYPE = 9
stator current limiter model
MTYPE = 10
power factor/var controller model
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid MTYPE value
IERR = 2
no model of type MTYPE at this machine
IERR = 3
invalid STATUS value
IERR = 4
bus not found
IERR = 5
machine not found
IERR = 6
prerequisite requirements for API are not met

---

## PLMOD_UNCONNECTED

**Python syntax**: `ierr = plmod_unconnected(opt)`

Use this API to list or remove from dynamics working memory those plant related models that are assigned
to machines that are not present in the current power flow working case (unconnected).
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_PLMOD_UNCONNECTED  OPT
Python command syntax:
ierr = plmod_unconnected(opt)
Fortran command syntax:
CALL PLMOD_UNCONNECTED(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list unconnected plant models
OPT = 1
remove unconnected plant models
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## PLMOD_USER

**Python syntax**: `ierr = plmod_user(opt)`

Use this API to list user-written plant model definitions or to remove user-written plant model definitions
that are not assigned to any machines (unused) from the user model definition tables.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_PLMOD_USER  OPT
Python command syntax:
ierr = plmod_user(opt)
Fortran command syntax:
CALL PLMOD_USER(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list user-written plant model definitions
OPT = 1
remove unused user-written plant model def-
initions
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## ADD_WIND_MODEL

**Python syntax**: `ierr = add_wind_model(ibus, id, mtype, name, nicn, idata, chdata, ncon,`

8.4. Wind Related Models
Use this API to add a renewable related model of a designated type to a specified renewable machine. If a
model of the designated type already exists at the machine, it is replaced.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_ADD_WIND_MODEL  IBUS  'ID'  MTYPE  'NAME'  NICN  IDATA  CHDATA  NCON
RDATA
Python command syntax:
ierr = add_wind_model(ibus, id, mtype, name, nicn, idata, chdata, ncon,
rdata)
Fortran command syntax:
CALL ADD_WIND_MODEL(IBUS, ID, MTYPE, NAME, NICN, IDATA, CHDATA, NCON,
RDATA, IERR)
Where:
Integer IBUS
renewable machine bus number (input; no default allowed).
Character*2 ID
renewable machine identifier (input; blank by default).
Integer MTYPE
model type (input; 1 by default).MTYPE = 1 wind generator model).
MTYPE = 2
renewable electrical control model
MTYPE = 3
renewable mechanical system model
MTYPE = 4
renewable pitch control model
MTYPE = 5
renewable aerodynamic model
MTYPE = 6
renewable gust model
MTYPE = 7
renewable auxiliary control model
MTYPE = 8
renewable torque control model
MTYPE = 9
renewable weak grid control model
MTYPE = 10
renewable paux control model
Character*16 NAME
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
renewable machine model connection tables
full--use pack renewable model tables func-
tion
IERR = 2
renewable model tables are corrupt
IERR = 3
invalid MTYPE value
IERR = 4
unknown model NAME
IERR = 5
model is not consistent with MTYPE
IERR = 6
# CONs specified is not the number expected
IERR = 7
# ICONs specified is not the number expected
IERR = 8
maximum number of array elements exceed-
ed
IERR = 9
machine is not designated as a renewable
machine in power flow
IERR = 10
bus not found
IERR = 11
machine not found
IERR = 12
prerequisite requirements for API are not met

---

## CHANGE_WNMOD_CHRICN

**Python syntax**: `ierr = change_wnmod_chricn(ibus, id, name, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of a designated
renewable related model at a specified renewable machine. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_CHANGE_WNMOD_CHRICN  IBUS  'ID'  'NAME'  J  'CHDATA'
Python command syntax:
ierr = change_wnmod_chricn(ibus, id, name, j, chdata)
Fortran command syntax:
CALL CHANGE_WNMOD_CHRICN(IBUS, ID, NAME, J, CHDATA, IERR)
Where:
Integer IBUS
renewable machine bus number (input; no default allowed).
Character*2 ID
renewable machine identifier (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a renewable machine
model
IERR = 3
no <model type> model at this machine
IERR = 4
the <model type> model at this machine is
aaa not NAME
IERR = 5
no input ICONs used in model NAME
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
machine is not designated as a renewable
machine in power flow
IERR = 8
bus not found
IERR = 9
machine not found
IERR = 10
prerequisite requirements for API are not met

---

## CHANGE_WNMOD_CON

**Python syntax**: `ierr = change_wnmod_con(ibus, id, name, j, rdata)`

Use this API to change the value of a CON of a designated renewable machine related model at a specified
renewable machine.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_CHANGE_WNMOD_CON  IBUS  'ID'  'NAME'  J  RDATA
Python command syntax:
ierr = change_wnmod_con(ibus, id, name, j, rdata)
Fortran command syntax:
CALL CHANGE_WNMOD_CON(IBUS, ID, NAME, J, RDATA, IERR)
Where:
Integer IBUS
renewable machine bus number (input; no default allowed).
Character*2 ID
renewable machine identifier (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a renewable machine
model
IERR = 3
no <model type> model at this machine
IERR = 4
the <model type> model at this machine is
aaa not NAME
IERR = 5
no input CONs used in model NAME
IERR = 6
CON number outside of the CON range of this
model
IERR = 7
machine is not designated as a renewable
machine in power flow
IERR = 8
bus not found
IERR = 9
machine not found
IERR = 10
prerequisite requirements for API are not met

---

## CHANGE_WNMOD_ICON

**Python syntax**: `ierr = change_wnmod_icon(ibus, id, name, j, idata)`

Use this API to change the value of an integer ICON of a designated renewable machine related model at a
specified renewable machine. The corresponding character CHRICN is set to '$$'.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_CHANGE_WNMOD_ICON  IBUS  'ID'  'NAME'  J  IDATA
Python command syntax:
ierr = change_wnmod_icon(ibus, id, name, j, idata)
Fortran command syntax:
CALL CHANGE_WNMOD_ICON(IBUS, ID, NAME, J, IDATA, IERR)
Where:
Integer IBUS
renewable machine bus number (input; no default allowed).
Character*2 ID
renewable machine identifier (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Integer IDATA
new integer ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a renewable machine
model
IERR = 3
no <model type> model at this machine
IERR = 4
the <model type> model at this machine is
aaa not NAME
IERR = 5
no input ICONs used in model NAME
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
machine is not designated as a renewable
machine in power flow
IERR = 8
bus not found
IERR = 9
machine not found
IERR = 10
prerequisite requirements for API are not met

---

## CHANGE_WNMOD_VAR

**Python syntax**: `ierr = change_wnmod_var(ibus, id, name, j, rdata)`

Use this API to change the value of a VAR of a designated renewable machine related model at a specified
renewable machine.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CHANGE_WNMOD_VAR  IBUS  'ID'  'NAME'  J  RDATA
Python command syntax:
ierr = change_wnmod_var(ibus, id, name, j, rdata)
Fortran command syntax:
CALL CHANGE_WNMOD_VAR(IBUS, ID, NAME, J, RDATA, IERR)
Where:
Integer IBUS
renewable machine bus number (input; no default allowed).
Character*2 ID
renewable machine identifier (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(J), 2 for VAR(J+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a renewable machine
model
IERR = 3
no <model type> model at this machine
IERR = 4
the <model type> model at this machine is
aaa not NAME
IERR = 5
no input VARs used in model NAME
IERR = 6
VAR number outside of the VAR range of this
model
IERR = 7
machine is not designated as a renewable
machine in power flow
IERR = 8
bus not found
IERR = 9
machine not found
IERR = 10
prerequisite requirements for API are not met

---

## WNMOD_CONSISTENCY

**Python syntax**: `ierr = wnmod_consistency()`

Use this API to check consistency among the renewable machine related models referenced at each ma-
chine.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_WNMOD_CONSISTENCY
Python command syntax:
ierr = wnmod_consistency()
Fortran command syntax:
CALL WNMOD_CONSISTENCY(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## WNMOD_PACK

**Python syntax**: `ierr = wnmod_pack()`

Use this API to remove entries that are marked as unused from the wind model connection tables and the
renewable machine model array allocation tables. It packs the entries remaining in these tables at the front
of the various arrays.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_WNMOD_PACK
Python command syntax:
ierr = wnmod_pack()
Fortran command syntax:
CALL WNMOD_PACK(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## WNMOD_REMOVE

**Python syntax**: `ierr = wnmod_remove(ibus, id, mtype)`

Use this API to remove a renewable machine related model of a designated type from a specified renew-
able machine.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_WNMOD_REMOVE  IBUS  'ID'  MTYPE
Python command syntax:
ierr = wnmod_remove(ibus, id, mtype)
Fortran command syntax:
CALL WNMOD_REMOVE(IBUS, ID, MTYPE, IERR)
Where:
Integer IBUS
renewable machine bus number (input; no default allowed).
Character*2 ID
renewable machine identifier (input; blank by default).
Integer MTYPE
model type (input; 1 by default).
MTYPE = 1
renewable generator model
MTYPE = 2
renewable electrical control model
MTYPE = 3
renewable mechanical system model
MTYPE = 4
renewable pitch control model
MTYPE = 5
renewable aerodynamic model
MTYPE = 6
renewable gust model
MTYPE = 7
renewable auxiliary control model
MTYPE = 8
renewable torque control model
MTYPE = 9
renewable weak grid control model
MTYPE = 10
renewable paux control model
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid MTYPE value
IERR = 2
no model of type MTYPE at this machine
IERR = 3
machine is not designated as a renewable
machine in power flow
IERR = 4
bus not found
IERR = 5
machine not found
IERR = 6
prerequisite requirements for API are not met

---

## WNMOD_STATUS

**Python syntax**: `ierr = wnmod_status(ibus, id, mtype, status)`

Use this API to change the status of a renewable machine related model of a designated type at a specified
renewable machine.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_WNMOD_STATUS  IBUS  'ID'  MTYPE  STATUS
Python command syntax:
ierr = wnmod_status(ibus, id, mtype, status)
Fortran command syntax:
CALL WNMOD_STATUS(IBUS, ID, MTYPE, STATUS, IERR)
Where:
Integer IBUS
renewable machine bus number (input; no default allowed).
Character*2 ID
renewable machine identifier (input; blank by default).
Integer MTYPE
model type (input; 1 by default).
MTYPE = 1
renewable generator model
MTYPE = 2
renewable electrical control model
MTYPE = 3
renewable mechanical system model
MTYPE = 4
renewable pitch control model
MTYPE = 5
renewable aerodynamic model
MTYPE = 6
renewable gust model
MTYPE = 7
renewable auxiliary control model
MTYPE = 8
renewable torque control model
MTYPE = 9
renewable weak grid control model
MTYPE = 10
renewable paux control model
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid MTYPE value
IERR = 2
no model of type MTYPE at this machine
IERR = 3
invalid STATUS value
IERR = 4
machine is not designated as a renewable
machine in power flow
IERR = 5
bus not found
IERR = 6
machine not found
IERR = 7
prerequisite requirements for API are not met

---

## WNMOD_UNCONNECTED

**Python syntax**: `ierr = wnmod_unconnected(opt)`

Use this API to list or remove from dynamics working memory those renewable machine related models
that are assigned to renewable machines that are not present in the current power flow working case (un-
connected).
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_WNMOD_UNCONNECTED  OPT
Python command syntax:
ierr = wnmod_unconnected(opt)
Fortran command syntax:
CALL WNMOD_UNCONNECTED(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list unconnected renewable machine models
OPT = 1
remove unconnected renewable machine
models
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## WNMOD_USER

**Python syntax**: `ierr = wnmod_user(opt)`

Use this API to list user-written renewable machine model definitions or to remove user-written renewable
machine model definitions that are not assigned to any renewable machines (unused) from the user model
definition tables.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_WNMOD_USER  OPT
Python command syntax:
ierr = wnmod_user(opt)
Fortran command syntax:
CALL WNMOD_USER(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list user-written renewable machine model
definitions
OPT = 1
remove unused user-written renewable ma-
chine model definitions
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## ADD_LOAD_MODEL

**Python syntax**: `ierr = add_load_model(ibus, id, mtype, ltype, name, nicn, idata, chdata,`

8.5. Load Related Models
Use this API to add a load related model of a designated type to a specified load or subsystem. If a model of
the designated type already exists at the load or subsystem, it is replaced.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_ADD_LOAD_MODEL  IBUS  'ID'  MTYPE  LTYPE  'NAME'  NICN  IDATA   CHDATA
NCON  RDATA
Python command syntax:
ierr = add_load_model(ibus, id, mtype, ltype, name, nicn, idata, chdata,
ncon, rdata)
Fortran command syntax:
CALL ADD_LOAD_MODEL(IBUS, ID, MTYPE, LTYPE, NAME, NICN, IDATA, CHDATA,
NCON, RDATA, IERR)
Where:
Integer IBUS
bus, owner, zone or area number. Ignored when MTYPE is 4 (when
MTYPE is less than 4) (input; no default allowed).
Character*2 ID
load identifier, or "*" to apply the model to all loads in the subsystem
(input; blank by default).
Integer MTYPE
subsystem type (input; 0 by default).
MTYPE = 0
bus model
MTYPE = 1
owner model
MTYPE = 2
zone model
MTYPE = 3
area model
MTYPE = 4
all model
Integer LTYPE
load model type (input; 1 by default).
LTYPE = 1
load characteristic model
LTYPE = 2
load relay model
Character*16 NAME
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
load model connection tables full--use pack
load model tables function
IERR = 2
invalid MTYPE value
IERR = 3
invalid LTYPE value
IERR = 4
unknown model NAME
IERR = 5
model is not consistent with LTYPE
IERR = 6
model is not consistent with MTYPE
IERR = 7
# CONs specified is not the number expected
IERR = 8
# ICONs specified is not the number expected
IERR = 9
maximum number of array elements exceed-
ed
IERR = 10
type MTYPE load model table is full
IERR = 11
no loads with the specified load identifier
IERR = 12
invalid area/owner/zone number
IERR = 13
no loads with the specified load identifier for
specified subsystem
IERR = 14
no loads at bus
IERR = 15
bus not found
IERR = 16
load not found
IERR = 17
prerequisite requirements for API are not met

---

## CHANGE_LDMOD_CHRICN

**Python syntax**: `ierr = change_ldmod_chricn(ibus, id, name, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of a load related
model at a specified load or subsystem. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_LDMOD_CHRICN  IBUS  'ID'  'NAME'  J  'CHDATA'
Python command syntax:
ierr = change_ldmod_chricn(ibus, id, name, j, chdata)
Fortran command syntax:
CALL CHANGE_LDMOD_CHRICN(IBUS, ID, NAME, J, CHDATA, IERR)
Where:
Integer IBUS
bus, owner, zone or area number. Ignored when an all type load
model is specified (unless an all type load model is specified) (input;
no default allowed).
Character*2 ID
load identifier, or "*" if the model is applied to all loads in the subsys-
tem (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a load-related model
IERR = 3
no <subsystem type> type <load type> model
for this id in tables for <subsystem type> IBUS
IERR = 4
no all type <load type> model for this id in ta-
bles
IERR = 5
<subsystem type> <load type> model for this
id for <subsystem type> IBUS is aaa not xxx
IERR = 6
all type <load type> model for this id is aaa
not xxx
IERR = 7
no input ICONs used in model NAME
IERR = 8
ICON number outside of the ICON range of
this model
IERR = 9
prerequisite requirements for API are not met

---

## CHANGE_LDMOD_CON

**Python syntax**: `ierr = change_ldmod_con(ibus, id, name, j, rdata)`

Use this API to change the value of a CON of a load related model at a specified load or subsystem.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_LDMOD_CON  IBUS  'ID'  'NAME'  J  RDATA
Python command syntax:
ierr = change_ldmod_con(ibus, id, name, j, rdata)
Fortran command syntax:
CALL CHANGE_LDMOD_CON(IBUS, ID, NAME, J, RDATA, IERR)
Where:
Integer IBUS
bus, owner, zone or area number. Ignored when an all type load
model is specified (unless an all type load model is specified) (input;
no default allowed).
Character*2 ID
load identifier, or "*" if the model is applied to all loads in the subsys-
tem (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a load-related model
IERR = 3
no <subsystem type> type <load type> model
for this id in tables for <subsystem type> IBUS
IERR = 4
no all type <load type> model for this id in ta-
bles
IERR = 5
<subsystem type> <load type> model for this
id for <subsystem type> IBUS is aaa not xxx
IERR = 6
all type <load type> model for this id is aaa
not xxx
IERR = 7
no CONs used in model NAME
IERR = 8
CON number outside of the CON range of this
model
IERR = 9
prerequisite requirements for API are not met

---

## CHANGE_LDMOD_DATA

**Python syntax**: `ierr = change_ldmod_data(ibus,id,mtype,ltype,name,j,rdata,i,idata,chdata)`

This API routine is obsolete. It has been replaced by the API routines CHANGE_LDMOD_CON,  CHANGE_LD-
MOD_ICON,  and CHANGE_LDMOD_CHRICN .
Use this API to change the value of an ICON and/or CON of a load related model of a designated type at a
specified load or subsystem.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_CHANGE_LDMOD_DATA  IBUS  'ID'  MTYPE  LTYPE  'NAME'  J  RDATA  I
IDATA  'CHDATA'
Python command syntax:
ierr = change_ldmod_data(ibus,id,mtype,ltype,name,j,rdata,i,idata,chdata)
Fortran command syntax:
CALL CHANGE_LDMOD_DATA(IBUS, ID, MTYPE, LTYPE, NAME, J, RDATA, I, IDATA,
CHDATA, IERR)
Where:
Integer IBUS
bus, owner, zone or area number. Ignored when MTYPE is 4 (when
MTYPE is less than 4) (input; no default allowed).
Character*2 ID
load identifier, or "*" if the model is applied to all loads in the subsys-
tem (input; blank by default).
Integer MTYPE
subsystem type (input; 0 by default).
MTYPE = 0
bus model
MTYPE = 1
owner model
MTYPE = 2
zone model
MTYPE = 3
area model
MTYPE = 4
all model
Integer LTYPE
load model type (input; 1 by default).
LTYPE = 1
load characteristic model
LTYPE = 2
load relay model
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model, or 0 for no CON change (1 for CON(J), 2 for
CON(J+1), etc.) (input; 0 by default).
Real RDATA
new CON value (input; unchanged).
Integer I
ICON number to change relative to the start of the block of ICONs as-
signed to this model, or 0 for no ICON change (1 for ICON(I), 2 for
ICON(I+1), etc.) (input; 0 by default).
Integer IDATA
new integer ICON value (input; unchanged by default). When a char-
acter value is intended for an ICON value, the IDATA entry is ignored
and the integer ICON is set to 0).
Character*12 CHDATA
new character ICON value (no default allowed if the character ICON is
to be changed). When an integer value is intended for an ICON value,
the CHDATA entry must be either defaulted or specified as either '$$'
or ' '; the character ICON is set to '$$' (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid MTYPE value
IERR = 2
invalid LTYPE value
IERR = 3
unknown model NAME
IERR = 4
no all type LTYPE model for this id in tables
IERR = 5
no STYPE type LTYPE model for this id in ta-
bles for MTYPE IBUS
IERR = 6
all type LTYPE model for this id is aaa not xxx
IERR = 7
MTYPE type LTYPE model for this id for
MTYPE IBUS is aaa not xxx
IERR = 8
CON number exceeds the number of CONs
used by the model
IERR = 9
ICON number exceeds the number of input
ICONs used by the model
IERR = 10
neither the CON nor ICON number is positive
IERR = 11
prerequisite requirements for API are not met

---

## CHANGE_LDMOD_ICON

**Python syntax**: `ierr = change_ldmod_icon(ibus, id, name, j, idata)`

Use this API to change the value of an integer ICON of a load related model at a specified load or subsys-
tem. The corresponding character CHRICN is set to '$$'.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_LDMOD_ICON  IBUS  'ID'  'NAME'  J  IDATA
Python command syntax:
ierr = change_ldmod_icon(ibus, id, name, j, idata)
Fortran command syntax:
CALL CHANGE_LDMOD_ICON(IBUS, ID, NAME, J, IDATA, IERR)
Where:
Integer IBUS
bus, owner, zone or area number. Ignored when an all type load
model is specified (unless an all type load model is specified) (input;
no default allowed).
Character*2 ID
load identifier, or "*" if the model is applied to all loads in the subsys-
tem (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Integer IDATA
new integer ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a load-related model
IERR = 3
no <subsystem type> type <load type> model
for this id in tables for <subsystem type> IBUS
IERR = 4
no all type <load type> model for this id in ta-
bles
IERR = 5
<subsystem type> <load type> model for this
id for <subsystem type> IBUS is aaa not xxx
IERR = 6
all type <load type> model for this id is aaa
not xxx
IERR = 7
no input ICONs used in model NAME
IERR = 8
ICON number outside of the ICON range of
this model
IERR = 9
prerequisite requirements for API are not met

---

## CHANGE_LDMOD_VAR

**Python syntax**: `ierr = change_ldmod_var(ibus, id, name, j, rdata)`

Use this API to change the value of a VAR of a load related model at a specified load or subsystem.
This API can be used only for bus based load models. It cannot be used for changing VARs of owner, zone,
area, and "all" type load models.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CHANGE_LDMOD_VAR  IBUS  'ID'  'NAME'  J  RDATA
Python command syntax:
ierr = change_ldmod_var(ibus, id, name, j, rdata)
Fortran command syntax:
CALL CHANGE_LDMOD_VAR(IBUS, ID, NAME, J, RDATA, IERR)
Where:
Integer IBUS
load bus number (input).
Character*2 ID
load identifier, or "*" if the model is applied to all loads in the subsys-
tem (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(J), 2 for VAR(J+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a load-related model
IERR = 3
no <subsystem type> type <load type> model
for this id in tables for <subsystem type> IBUS
IERR = 4
no "all" type <load type> model for this id in
tables
IERR = 5
<subsystem type> <load type> model for this
id for <subsystem type> IBUS is aaa not xxx
IERR = 6
"all" type <load type> model for this id is aaa
not xxx
IERR = 7
no VARs used in model NAME
IERR = 8
VAR number outside of the VAR range of this
model
IERR = 9
VARs of only bus based (load type) models
can be changed using this API
IERR = 10
prerequisite requirements for API are not met

---

## LDMODC_PACK

**Python syntax**: `ierr = ldmodc_pack()`

Use this API to remove entries that are marked as unused from the load component model connection ta-
bles. It packs the entries remaining in these tables at the front of the various arrays.
This API routine was first introduced in release 35.5.
Batch command syntax:
BAT_LDMODC_PACK
Python command syntax:
ierr = ldmodc_pack()
Fortran command syntax:
CALL LDMODC_PACK(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## LDMODC_REMOVE

**Python syntax**: `ierr = ldmodc_remove(stype, ibus, ltypname, id, ltype)`

Use this API to remove a load component related model of a designated type from a specified load or sub-
system.
This API routine was first introduced in release 35.5.
Batch command syntax:
BAT_LDMODC_REMOVE STYPE IBUS 'LTYPNAME' 'ID' LTYPE
Python command syntax:
ierr = ldmodc_remove(stype, ibus, ltypname, id, ltype)
Fortran command syntax:
CALL LDMODC_REMOVE(STYPE, IBUS, LTYPNAME, ID, LTYPE, IERR)
Where:
Integer STYPE
subsystem type (input; 0 by default).
STYPE = 0
bus model.
STYPE = 1
owner model.
STYPE = 2
zone model.
STYPE = 3
area model.
STYPE = 4
all model.
Integer IBUS
bus, owner, zone or area number. Ignored when MTYPE is 4 (when
MTYPE is less than 4) (input; no default allowed).
Character*12 LTYPNAME
load type, or " " if the model is not applied to applied to "Load
Type"subsystem (input; blank by default).
Character*2 ID
load identifier, or "*" if the model is applied to all loads in the subsys-
tem (input; blank by default).
Integer LTYPE
load model type (input; 1 by default).
LTYPE = 11
load main component model
LTYPE = 12
load distribution component model
LTYPE = 21
Component # 1 load Individual component
model
LTYPE = 22
Component # 2 load Individual component
model
LTYPE = 23
Component # 3 load Individual component
model
LTYPE = 24
Component # 4 load Individual component
model
LTYPE = 25
Component # 5 load Individual component
model
LTYPE = 26
Component # 6 load Individual component
model
LTYPE = 27
Component # 7 load Individual component
model
LTYPE = 28
Component # 8 load Individual component
model
LTYPE = 29
Component # 9 load Individual component
model
LTYPE = 30
Component # 10 load Individual component
model
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid number specified for IBUS
IERR = 2
invalid LTYPE value
IERR = 3
invalid STYPE value
IERR = 4
no all type LTYPE model for load id
IERR = 5
no STYPE type LTYPE model for load id for
MTYPE IBUS
IERR = 6
no all type LTYPE model at component # for
load id
IERR = 7
no STYPE type LTYPE model at component #
for load id for MTYPE IBUS
IERR = 8
prerequisite requirements for API are not met

---

## LDMODC_STATUS

**Python syntax**: `ierr = ldmodc_status(mtype, ibus, ltypname, id, ltype, status)`

Use this API to change the status of a load related model of a designated type for all subsystem loads at
which it is applied.
This API routine was first introduced in release 35.5.
Batch command syntax:
BAT_LDMODC_STATUS MTYPE IBUS 'LTYPNAME' 'ID' LTYPE STATUS
Python command syntax:
ierr = ldmodc_status(mtype, ibus, ltypname, id, ltype, status)
Fortran command syntax:
CALL LDMODC_STATUS(MTYPE, IBUS, LTYPNAME, ID, LTYPE, STATUS, IERR)
Where:
Integer MTYPE
subsystem type (input; 0 by default).
MTYPE = 0
bus model
MTYPE = 1
owner model
MTYPE = 2
zone model
MTYPE = 3
area model
MTYPE = 4
all model
Integer IBUS
bus, owner, zone or area number. Ignored when MTYPE is 4 (when
MTYPE is less than 4) (input; no default allowed).
Character*12 LTYPNAME
load type, or " " if the model is not applied to applied to "Load
Type"subsystem (input; blank by default).
Character*2 ID
load identifier, or "*" if the model is applied to all loads in the subsys-
tem (input; blank by default).
Integer LTYPE
load model type (input; no default allowed).
LTYPE = 11
load main component model
LTYPE = 12
load distribution component model
LTYPE = 21
Component # 1 load Individual component
model
LTYPE = 22
Component # 2 load Individual component
model
LTYPE = 23
Component # 3 load Individual component
model
LTYPE = 24
Component # 4 load Individual component
model
LTYPE = 25
Component # 5 load Individual component
model
LTYPE = 26
Component # 6 load Individual component
model
LTYPE = 27
Component # 7 load Individual component
model
LTYPE = 28
Component # 8 load Individual component
model
LTYPE = 29
Component # 9 load Individual component
model
LTYPE = 30
Component # 10 load Individual component
model
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid number specified for IBUS
IERR = 2
invalid LTYPE value
IERR = 3
invalid MTYPE value
IERR = 4
no all type LTYPE model for this id in tables
IERR = 5
no MTYPE type LTYPE model for this id in ta-
bles for MTYPE IBUS
IERR = 6
invalid STATUS value
IERR = 7
prerequisite requirements for API are not met

---

## LDMODC_UNCONNECTED

**Python syntax**: `ierr = ldmodc_unconnected(opt)`

Use this API to list or remove from dynamics working memory those load Component models that are as-
signed to loads that are not present in the current power flow working case (unconnected).
This API routine was first introduced in release 35.5.
Batch command syntax:
BAT_LDMODC_UNCONNECTED OPT
Python command syntax:
ierr = ldmodc_unconnected(opt)
Fortran command syntax:
CALL LDMODC_UNCONNECTED(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list unconnected load component models
OPT = 1
remove unconnected load component mod-
els
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## LDMODC_USER

**Python syntax**: `ierr = ldmodc_user(opt)`

Use this API to list user-written load component model definitions or to remove user-written load model
definitions that are not assigned to any loads (unused) from the user model definition tables.
This API routine was first introduced in release 35.5.
Batch command syntax:
BAT_LDMODC_USER OPT
Python command syntax:
ierr = ldmodc_user(opt)
Fortran command syntax:
CALL LDMODC_USER(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list user-written load model definitions
OPT = 1
remove unused user-written load model defi-
nitions
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## LDMOD_PACK

**Python syntax**: `ierr = ldmod_pack()`

Use this API to remove entries that are marked as unused from the load model connection tables and the
load model array allocation tables. It packs the entries remaining in these tables at the front of the various
arrays.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_LDMOD_PACK
Python command syntax:
ierr = ldmod_pack()
Fortran command syntax:
CALL LDMOD_PACK(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## LDMOD_REMOVE

**Python syntax**: `ierr = ldmod_remove(mtype, ibus, id, ltype)`

Use this API to remove a load related model of a designated type from a specified load or subsystem.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_LDMOD_REMOVE  MTYPE  IBUS  'ID'  LTYPE
Python command syntax:
ierr = ldmod_remove(mtype, ibus, id, ltype)
Fortran command syntax:
CALL LDMOD_REMOVE(MTYPE, IBUS, ID, LTYPE, IERR)
Where:
Integer MTYPE
subsystem type (input; 0 by default).
MTYPE = 0
bus model.
MTYPE = 1
owner model.
MTYPE = 2
zone model.
MTYPE = 3
area model.
MTYPE = 4
all model.
Integer IBUS
bus, owner, zone or area number. Ignored when MTYPE is 4 (when
MTYPE is less than 4) (input; no default allowed).
Character*2 ID
load identifier, or "*" if the model is applied to all loads in the subsys-
tem (input; blank by default).
Integer LTYPE
load model type (input; 1 by default).
LTYPE = 1
load characteristic model
LTYPE = 2
load relay model
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid number specified for IBUS
IERR = 2
invalid LTYPE value
IERR = 3
invalid MTYPE value
IERR = 4
no all type LTYPE model for this id in tables
IERR = 5
no MTYPE type LTYPE model for this id in ta-
bles for MTYPE IBUS
IERR = 6
prerequisite requirements for API are not met

---

## LDMOD_STATUS

**Python syntax**: `ierr = ldmod_status(mtype, ibus, id, ltype, status)`

Use this API to change the status of a load related model of a designated type for all subsystem loads at
which it is applied.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_LDMOD_STATUS  MTYPE  IBUS  'ID'  LTYPE  STATUS
Python command syntax:
ierr = ldmod_status(mtype, ibus, id, ltype, status)
Fortran command syntax:
CALL LDMOD_STATUS(MTYPE, IBUS, ID, LTYPE, STATUS, IERR)
Where:
Integer MTYPE
subsystem type (input; 0 by default).
MTYPE = 0
bus model
MTYPE = 1
owner model
MTYPE = 2
zone model
MTYPE = 3
area model
MTYPE = 4
all model
Integer IBUS
bus, owner, zone or area number. Ignored when MTYPE is 4 (when
MTYPE is less than 4) (input; no default allowed).
Character*2 ID
load identifier, or "*" if the model is applied to all loads in the subsys-
tem (input; blank by default).
Integer LTYPE
load model type (input; 1 by default).
LTYPE = 1
load characteristic model
LTYPE = 2
load relay model
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid number specified for IBUS
IERR = 2
invalid LTYPE value
IERR = 3
invalid MTYPE value
IERR = 4
no all type LTYPE model for this id in tables
IERR = 5
no MTYPE type LTYPE model for this id in ta-
bles for MTYPE IBUS
IERR = 6
invalid STATUS value
IERR = 7
prerequisite requirements for API are not met

---

## LDMOD_STATUS2

**Python syntax**: `ierr = ldmod_status2(ibus, id, ltype, status)`

Use this API to change the status of a load related model of a designated type at a specified load.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_LDMOD_STATUS2  IBUS  'ID'  LTYPE  STATUS
Python command syntax:
ierr = ldmod_status2(ibus, id, ltype, status)
Fortran command syntax:
CALL LDMOD_STATUS2(IBUS, ID, LTYPE, STATUS, IERR)
Where:
Integer IBUS
load bus number (input; no default allowed).
Character*2 ID
load identifier (input; '1' by default).
Integer LTYPE
load model type (input; 1 by default).
LTYPE = 1
load characteristic model
LTYPE = 2
load relay model
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid LTYPE value
IERR = 2
invalid STATUS value
IERR = 3
no LTYPE model at this load
IERR = 4
bus not found
IERR = 5
load not found
IERR = 6
prerequisite requirements for API are not met

---

## LDMOD_UNCONNECTED

**Python syntax**: `ierr = ldmod_unconnected(opt)`

Use this API to list or remove from dynamics working memory those load related models that are assigned
to loads that are not present in the current power flow working case (unconnected).
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_LDMOD_UNCONNECTED  OPT
Python command syntax:
ierr = ldmod_unconnected(opt)
Fortran command syntax:
CALL LDMOD_UNCONNECTED(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list unconnected load models
OPT = 1
remove unconnected load models
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## LDMOD_USER

**Python syntax**: `ierr = ldmod_user(opt)`

Use this API to list user-written load model definitions or to remove user-written load model definitions
that are not assigned to any loads (unused) from the user model definition tables.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_LDMOD_USER  OPT
Python command syntax:
ierr = ldmod_user(opt)
Fortran command syntax:
CALL LDMOD_USER(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list user-written load model definitions
OPT = 1
remove unused user-written load model defi-
nitions
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## ADD_LOADC_MODEL

**Python syntax**: `ierr = add_loadc_model(ibus, ltypname, id, name, mcomp, nicn, idata,`

8.6. Load Component Models
Use this API to add a load component model of a designated type to a specified load or subsystem. If a
component model of the designated type already exists at the load or subsystem, it is replaced.
This API routine was first introduced in release 35.5.
Batch command syntax:
BAT_ADD_LOADC_CMODEL IBUS 'LTYPNAME' 'ID' 'NAME' MCOMP NICN IDATA CHDATA
NCON RDATA
Python command syntax:
ierr = add_loadc_model(ibus, ltypname, id, name, mcomp, nicn, idata,
chdata, ncon, rdata)
Fortran command syntax:
CALL ADD_LOADC_MODEL(IBUS, LTYPNAME, ID, NAME, MCOMP, NICN, IDATA, CHDATA,
NCON, RDATA, IERR)
Where:
Integer IBUS
bus, owner, zone or area number. Ignored when an all type load
model is specified (unless an all type load model is specified) (input;
no default allowed).
Character*12 LTYPNAME
load type, or " " if the model is not applied to applied to "Load
Type"subsystem (input; blank by default).
Character*2 ID
load identifier, or "*" if the model is applied to all loads in the subsys-
tem (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer MCOMP
Model Component number (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
load model connection tables full--use pack
load model tables function
IERR = 2
model NAME is not a load component model
IERR = 3
invalid Load Model <NAME>(5th and 6th
chacaracters in Model Name must be BL/OW/
ZN/AR/AL/LT)
IERR = 4
invalid Component number Mcomp for <load
type> Model <NAME> for <subsystem> IBUS,
load id <ID>
IERR = 5
invalid Component number Mcomp for <load
type> Model <NAME> for <subsystem type>
IBUS, load id <ID>
IERR = 6
unknown model NAME
IERR = 7
model NAME is not a load component model
IERR = 8
model NAME is not a <STYPE> model
IERR = 9
# CONs specified is not the number expected
IERR = 10
# ICONs specified is not the number expected
IERR = 11
maximum number of array elements exceed-
ed
IERR = 12
<STYPE> type load model table is full
IERR = 13
no loads with the specified load identifier
IERR = 14
invalid area or owner or zone number
IERR = 15
no loads with the specified load identifier
IERR = 16
no loads at bus
IERR = 17
bus not found
IERR = 18
load not found
IERR = 19
prerequisite requirements for API are not met

---

## CHANGE_LDMODC_CDESC

**Python syntax**: `ierr = change_ldmodc_cdesc(ibus, ltypname,id, name, mcomp, desc)`

Use this API to change the value of a Model Description of a load component model at a specified load or
subsystem).
This API routine was first introduced in release 35.5.
Batch command syntax:
BAT_CHANGE_LDMODC_CDESC  IBUS  'LTYPENAME' 'ID'  'NAME' MCOMP 'DESC'
Python command syntax:
ierr = change_ldmodc_cdesc(ibus, ltypname,id, name, mcomp, desc)
Fortran command syntax:
CALL CHANGE_LDMODC_CDESC(IBUS, LTYPNAME, ID, NAME, MCOMP, DESC, IERR)
Where:
Integer IBUS
bus, owner, zone or area number. Ignored when an all type load
model is specified (unless an all type load model is specified) (input;
no default allowed).
Character*12 LTYPNAME
load type, or " " if the model is not applied to applied to "Load
Type"subsystem (input; blank by default).
Character*2 ID
load identifier, or "*" if the model is applied to all loads in the subsys-
tem (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer MCOMP
Model Individual Component number (input; no default allowed).
Mcomp = 21
Component # 1 load Individual component
model
Mcomp = 22
Component # 2 load Individual component
model
Mcomp = 23
Component # 3 load Individual component
model
Mcomp = 24
Component # 4 load Individual component
model
Mcomp = 25
Component # 5 load Individual component
model
Mcomp = 26
Component # 6 load Individual component
model
Mcomp = 27
Component # 7 load Individual component
model
Mcomp = 28
Component # 8 load Individual component
model
Mcomp = 29
Component # 9 load Individual component
model
Mcomp = 30
Component # 10 load Individual component
model
Character*32 DESC
component model description (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a load component model
IERR = 3
no <subsystem type> type <load type> model
for load at <subsystem type> IBUS load id ID
Component number Mcomp
IERR = 4
no All type <load type> model for load id ID
Component number Mcomp
IERR = 5
<subsystem type> <load type> model for this
id for <subsystem type> IBUS component
number Mcomp is aaa not xxx
IERR = 6
all type <load type> model for this id compo-
nent number Mcomp is aaa not xxx
IERR = 7
Model <NAME> applied to load <subsystem
type> IBUS load id <ID> is a <load type> mod-
el; component description does not apply to
this model type
IERR = 8
Model <NAME> applied to load id <ID> is a
<load type> model; component description
does not apply to this model type
IERR = 9
invalid Component number Mcomp for <load
type> Model <NAME> for <subsystem> IBUS,
load id <ID>
IERR = 10
invalid Component number Mcomp for <load
type> Model <NAME> for <subsystem type>
IBUS, load id <ID>
IERR = 11
invalid Load Model <NAME>(5th and 6th
chacaracters in Model Name must be BL/OW/
ZN/AR/AL/LT)
IERR = 12
prerequisite requirements for API are not met

---

## CHANGE_LDMODC_CHRICN

**Python syntax**: `ierr = change_ldmodc_chricn(ibus, ltypname,id, name, mcomp, j, chdata)`

Use this API to change the value of a CHRICN of a load component model at a specified load or subsystem).
This API routine was first introduced in release 35.5.
Batch command syntax:
BAT_CHANGE_LDMODC_CHRICN IBUS 'LTYPNAME' 'ID' 'NAME' MCOMP J CHDATA
Python command syntax:
ierr = change_ldmodc_chricn(ibus, ltypname,id, name, mcomp, j, chdata)
Fortran command syntax:
CALL CHANGE_LDMODC_CHRICN(IBUS, LTYPNAME, ID, NAME, MCOMP, J, CHDATA,
IERR)
Where:
Integer IBUS
bus, owner, zone or area number. Ignored when an all type load
model is specified (unless an all type load model is specified) (input;
no default allowed).
Character*12 LTYPNAME
load type, or " " if the model is not applied to applied to "Load
Type"subsystem (input; blank by default).
Character*2 ID
load identifier, or "*" if the model is applied to all loads in the subsys-
tem (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer MCOMP
Model Component number (input; no default allowed).
Mcomp = 11
load main component model
Mcomp = 12
load distribution component model
Mcomp = 21
Component # 1 load Individual component
model
Mcomp = 22
Component # 2 load Individual component
model
Mcomp = 23
Component # 3 load Individual component
model
Mcomp = 24
Component # 4 load Individual component
model
Mcomp = 25
Component # 5 load Individual component
model
Mcomp = 26
Component # 6 load Individual component
model
Mcomp = 27
Component # 7 load Individual component
model
Mcomp = 28
Component # 8 load Individual component
model
Mcomp = 29
Component # 9 load Individual component
model
Mcomp = 30
Component # 10 load Individual component
model
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(M), 2 for ICON(M+1), etc.) (input;
no default allowed).
Character*12 CHDATA
new character ICON value (enter within quotes) (input; blank by de-
fault).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a load component model
IERR = 3
no <subsystem type> type <load type> model
for this id in tables for <subsystem type> IBUS
IERR = 4
no all type <load type> model for this id in ta-
bles
IERR = 5
<subsystem type> <load type> model for this
id for <subsystem type> IBUS is aaa not xxx
IERR = 6
all type <load type> model for this id is aaa
not xxx
IERR = 7
no ICONs used in model NAME
IERR = 8
ICON number outside of the ICON range of
this model
IERR = 9
invalid Component number Mcomp for <load
type> Model <NAME> for <subsystem> IBUS,
load id <ID>
IERR = 10
invalid Component number Mcomp for <load
type> Model <NAME> for <subsystem type>
IBUS, load id <ID>
IERR = 11
invalid Load Model <NAME>(5th and 6th
chacaracters in Model Name must be BL/OW/
ZN/AR/AL/LT)
IERR = 12
prerequisite requirements for API are not met

---

## CHANGE_LDMODC_CON

**Python syntax**: `ierr = change_ldmodc_con(ibus, ltypname,id, name, mcomp, j, rdata)`

Use this API to change the value of a CON of a load component model at a specified load or subsystem.
This API routine was first introduced in release 35.5.
Batch command syntax:
BAT_CHANGE_LDMODC_CON IBUS 'LTYPNAME' 'ID' 'NAME' MCOMP J RDATA
Python command syntax:
ierr = change_ldmodc_con(ibus, ltypname,id, name, mcomp, j, rdata)
Fortran command syntax:
CALL CHANGE_LDMODC_CON(IBUS, LTYPNAME, ID, NAME, MCOMP, J, RDATA, IERR)
Where:
Integer IBUS
bus, owner, zone or area number. Ignored when an all type load
model is specified (unless an all type load model is specified) (input;
no default allowed).
Character*12 LTYPNAME
load type, or " " if the model is not applied to applied to "Load
Type"subsystem (input; blank by default).
Character*2 ID
load identifier, or "*" if the model is applied to all loads in the subsys-
tem (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer MCOMP
Model Component number (input; no default allowed).
Mcomp = 11
load main component model
Mcomp = 12
load distribution component model
Mcomp = 21
Component # 1 load Individual component
model
Mcomp = 22
Component # 2 load Individual component
model
Mcomp = 23
Component # 3 load Individual component
model
Mcomp = 24
Component # 4 load Individual component
model
Mcomp = 25
Component # 5 load Individual component
model
Mcomp = 26
Component # 6 load Individual component
model
Mcomp = 27
Component # 7 load Individual component
model
Mcomp = 28
Component # 8 load Individual component
model
Mcomp = 29
Component # 9 load Individual component
model
Mcomp = 30
Component # 10 load Individual component
model
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a load component model
IERR = 3
no <subsystem type> type <load type> model
for this id in tables for <subsystem type> IBUS
IERR = 4
no all type <load type> model for this id in ta-
bles
IERR = 5
<subsystem type> <load type> model for this
id for <subsystem type> IBUS is aaa not xxx
IERR = 6
all type <load type> model for this id is aaa
not xxx
IERR = 7
no CONs used in model NAME
IERR = 8
CON number outside of the CON range of this
model
IERR = 9
invalid Component number Mcomp for <load
type> Model <NAME> for <subsystem> IBUS,
load id <ID>
IERR = 10
invalid Component number Mcomp for <load
type> Model <NAME> for <subsystem type>
IBUS, load id <ID>
IERR = 11
invalid Load Model <NAME>(5th and 6th
chacaracters in Model Name must be BL/OW/
ZN/AR/AL/LT)
IERR = 12
prerequisite requirements for API are not met

---

## CHANGE_LDMODC_ICON

**Python syntax**: `ierr = change_ldmodc_icon(ibus, ltypname,id, name, mcomp, j, idata)`

Use this API to change the value of a ICON of a load component model at a specified load or subsystem.
This API routine was first introduced in release 35.5.
Batch command syntax:
BAT_CHANGE_LDMODC_ICON  IBUS  'LTYPENAME' 'ID'  'NAME' MCOMP J  IDATA
Python command syntax:
ierr = change_ldmodc_icon(ibus, ltypname,id, name, mcomp, j, idata)
Fortran command syntax:
CALL CHANGE_LDMODC_ICON(IBUS, LTYPNAME, ID, NAME, MCOMP, J, IDATA, IERR)
Where:
Integer IBUS
bus, owner, zone or area number. Ignored when an all type load
model is specified (unless an all type load model is specified) (input;
no default allowed).
Character*12 LTYPNAME
load type, or " " if the model is not applied to applied to "Load
Type"subsystem (input; blank by default).
Character*2 ID
load identifier, or "*" if the model is applied to all loads in the subsys-
tem (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer MCOMP
Model Component number (input; no default allowed).
Mcomp = 11
load main component model
Mcomp = 12
load distribution component model
Mcomp = 21
Component # 1 load Individual component
model
Mcomp = 22
Component # 2 load Individual component
model
Mcomp = 23
Component # 3 load Individual component
model
Mcomp = 24
Component # 4 load Individual component
model
Mcomp = 25
Component # 5 load Individual component
model
Mcomp = 26
Component # 6 load Individual component
model
Mcomp = 27
Component # 7 load Individual component
model
Mcomp = 28
Component # 8 load Individual component
model
Mcomp = 29
Component # 9 load Individual component
model
Mcomp = 30
Component # 10 load Individual component
model
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(M), 2 for ICON(M+1), etc.) (input;
no default allowed).
Integer IDATA
new ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a load component model
IERR = 3
no <subsystem type> type <load type> model
for this id in tables for <subsystem type> IBUS
IERR = 4
no all type <load type> model for this id in ta-
bles
IERR = 5
<subsystem type> <load type> model for this
id for <subsystem type> IBUS is aaa not xxx
IERR = 6
all type <load type> model for this id is aaa
not xxx
IERR = 7
no ICONs used in model NAME
IERR = 8
ICON number outside of the ICON range of
this model
IERR = 9
invalid Component number Mcomp for <load
type> Model <NAME> for <subsystem> IBUS,
load id <ID>
IERR = 10
invalid Component number Mcomp for <load
type> Model <NAME> for <subsystem type>
IBUS, load id <ID>
IERR = 11
invalid Load Model <NAME>(5th and 6th
chacaracters in Model Name must be BL/OW/
ZN/AR/AL/LT)
IERR = 12
prerequisite requirements for API are not met

---

## CHANGE_LDMODC_VAR

**Python syntax**: `ierr = change_ldmodc_var(ibus, ltypname,id, name, mcomp, j, rdata)`

Use this API to change the value of a VAR of a load component model at a specified load or subsystem.
This API routine was first introduced in release 35.5.
Batch command syntax:
BAT_CHANGE_LDMODC_VAR IBUS 'LTYPNAME' 'ID' 'NAME' MCOMP J RDATA
Python command syntax:
ierr = change_ldmodc_var(ibus, ltypname,id, name, mcomp, j, rdata)
Fortran command syntax:
CALL CHANGE_LDMODC_VAR(IBUS, LTYPNAME, ID, NAME, MCOMP, J, RDATA, IERR)
Where:
Integer IBUS
bus, owner, zone or area number. Ignored when an all type load
model is specified (unless an all type load model is specified) (input;
no default allowed).
Character*12 LTYPNAME
load type, or " " if the model is not applied to applied to "Load
Type"subsystem (input; blank by default).
Character*2 ID
load identifier, or "*" if the model is applied to all loads in the subsys-
tem (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer MCOMP
Model Component number (input; no default allowed).
Mcomp = 11
load main component model
Mcomp = 12
load distribution component model
Mcomp = 21
Component # 1 load Individual component
model
Mcomp = 22
Component # 2 load Individual component
model
Mcomp = 23
Component # 3 load Individual component
model
Mcomp = 24
Component # 4 load Individual component
model
Mcomp = 25
Component # 5 load Individual component
model
Mcomp = 26
Component # 6 load Individual component
model
Mcomp = 27
Component # 7 load Individual component
model
Mcomp = 28
Component # 8 load Individual component
model
Mcomp = 29
Component # 9 load Individual component
model
Mcomp = 30
Component # 10 load Individual component
model
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(L), 2 for VAR(L+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
model NAME is not a load component model
IERR = 3
no <subsystem type> type <load type> model
for this id in tables for <subsystem type> IBUS
IERR = 4
no all type <load type> model for this id in ta-
bles
IERR = 5
<subsystem type> <load type> model for this
id for <subsystem type> IBUS is aaa not xxx
IERR = 6
all type <load type> model for this id is aaa
not xxx
IERR = 7
no VARs used in model NAME
IERR = 8
VAR number outside of the VAR range of this
model
IERR = 9
invalid Component number Mcomp for <load
type> Model <NAME> for <subsystem> IBUS,
load id <ID>
IERR = 10
invalid Component number Mcomp for <load
type> Model <NAME> for <subsystem type>
IBUS, load id <ID>
IERR = 11
invalid Load Model <NAME>(5th and 6th
chacaracters in Model Name must be BL/OW/
ZN/AR/AL/LT)
IERR = 12
VARs of only bus based (load type) models
can be changed using this API
IERR = 13
prerequisite requirements for API are not met

---

## ADD_RELAY_MODEL

**Python syntax**: `ierr = add_relay_model(ibus,jbus,id,rs,name,nicn,idata,chdata,ncon,rdata)`

8.7. Line Relay Models
Use this API to add a line relay model in the designated relay slot of the from bus end of a specified branch.
If a model already exists in the designated relay slot at the from bus end of the branch, it is replaced.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_ADD_RELAY_MODEL  IBUS  JBUS  'ID'  RS  'NAME'  NICN  IDATA  CHDATA
NCON  RDATA
Python command syntax:
ierr = add_relay_model(ibus,jbus,id,rs,name,nicn,idata,chdata,ncon,rdata)
Fortran command syntax:
CALL ADD_RELAY_MODEL(IBUS, JBUS, ID, RS, NAME, NICN, IDATA, CHDATA, NCON,
RDATA, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; blank by default).
Integer RS
relay slot (1 or 2) (input; 1 by default).
Character*16 NAME
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RS value
IERR = 2
unknown model NAME
IERR = 3
model is not a line relay model
IERR = 4
# CONs specified is not the number expected
IERR = 5
# ICONs specified is not the number expected
IERR = 6
maximum number of array elements exceed-
ed
IERR = 7
line relay model connection tables full--use
pack line relay model tables function
IERR = 8
line relay model tables are corrupt
IERR = 9
bus not found
IERR = 10
branch not found
IERR = 11
prerequisite requirements for API are not met

---

## CHANGE_RLMOD_CHRICN

**Python syntax**: `ierr = change_rlmod_chricn(ibus, jbus, id, rs, name, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the line re-
lay model in the designated relay slot of the from bus end of a specified branch. The corresponding integer
ICON is set to 0.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_RLMOD_CHRICN  IBUS  JBUS  'ID'  RS  'NAME'  J  'CHDATA'
Python command syntax:
ierr = change_rlmod_chricn(ibus, jbus, id, rs, name, j, chdata)
Fortran command syntax:
CALL CHANGE_RLMOD_CHRICN(IBUS,JBUS,ID,RS,NAME,J,CHDATA,IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; blank by default).
Integer RS
relay slot (1 or 2) (input; 1 by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RS value
IERR = 2
unknown model NAME
IERR = 3
no relay model on this branch at the bus IBUS
end
IERR = 4
relay model at bus IBUS end is aaa not xxx
IERR = 5
no input ICONs used in model NAME
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
bus not found
IERR = 8
branch not found
IERR = 9
prerequisite requirements for API are not met

---

## CHANGE_RLMOD_CON

**Python syntax**: `ierr = change_rlmod_con(ibus, jbus, id, rs, name, j, rdata)`

Use this API to change the value of a CON of the line relay model in the designated relay slot of the from
bus end of a specified branch.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_RLMOD_CON  IBUS  JBUS  'ID'  RS  'NAME'  J  RDATA
Python command syntax:
ierr = change_rlmod_con(ibus, jbus, id, rs, name, j, rdata)
Fortran command syntax:
CALL CHANGE_RLMOD_CON(IBUS, JBUS, ID, RS, NAME, J, RDATA, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; blank by default).
Integer RS
relay slot (1 or 2) (input; 1 by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RS value
IERR = 2
unknown model NAME
IERR = 3
no relay model on this branch at the bus IBUS
end
IERR = 4
relay model at bus IBUS end is aaa not xxx
IERR = 5
no CONs used in model NAME
IERR = 6
CON number outside of the CON range of this
model
IERR = 7
bus not found
IERR = 8
branch not found
IERR = 9
prerequisite requirements for API are not met

---

## CHANGE_RLMOD_DATA

**Python syntax**: `ierr = change_rlmod_data(ibus,jbus,id,rs,name,j,rdata,i,idata,chdata)`

This API routine is obsolete. It has been replaced by the API routines CHANGE_RLMOD_CON,
CHANGE_RLMOD_ICON,  and CHANGE_RLMOD_CHRICN .
Use this API to change the value of an ICON and/or CON of the line relay model in the designated relay slot
of the from bus end of a specified branch.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_CHANGE_RLMOD_DATA  IBUS  JBUS  'ID'  RS  'NAME'  J  RDATA  I  IDATA
'CHDATA'
Python command syntax:
ierr = change_rlmod_data(ibus,jbus,id,rs,name,j,rdata,i,idata,chdata)
Fortran command syntax:
CALL CHANGE_RLMOD_DATA(IBUS, JBUS, ID, RS, NAME, J, RDATA, I, IDATA,
CHDATA, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; blank by default).
Integer RS
relay slot (1 or 2) (input; 1 by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model, or 0 for no CON change (1 for CON(J), 2 for
CON(J+1), etc.) (input; 0 by default).
Real RDATA
new CON value (input; unchanged).
Integer I
ICON number to change relative to the start of the block of ICONs as-
signed to this model, or 0 for no ICON change (1 for ICON(I), 2 for
ICON(I+1), etc.) (input; 0 by default).
Integer IDATA
new integer ICON value (input; unchanged by default). When a char-
acter value is intended for an ICON value, the IDATA entry is ignored
and the integer ICON is set to 0).
Character*12 CHDATA
new character ICON value (no default allowed if the character ICON is
to be changed). When an integer value is intended for an ICON value,
the CHDATA entry must be either defaulted or specified as either '$$'
or ' '; the character ICON is set to '$$' (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RS value
IERR = 2
unknown model NAME
IERR = 3
no relay model on this branch at the bus IBUS
end
IERR = 4
relay model at bus IBUS end is aaa not xxx
IERR = 5
CON number exceeds the number of CONs
used by the model
IERR = 6
ICON number exceeds the number of ICONs
used by the model
IERR = 7
neither the CON nor ICON number is positive
IERR = 8
bus not found
IERR = 9
branch not found
IERR = 10
prerequisite requirements for API are not met

---

## CHANGE_RLMOD_ICON

**Python syntax**: `ierr = change_rlmod_icon(ibus, jbus, id, rs, name, j, idata)`

Use this API to change the value of an integer ICON of the line relay model in the designated relay slot of
the from bus end of a specified branch. The corresponding character CHRICN is set to '$$'.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_RLMOD_ICON  IBUS  JBUS  'ID'  RS  'NAME'  J  IDATA
Python command syntax:
ierr = change_rlmod_icon(ibus, jbus, id, rs, name, j, idata)
Fortran command syntax:
CALL CHANGE_RLMOD_ICON(IBUS, JBUS, ID, RS, NAME, J, IDATA, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; blank by default).
Integer RS
relay slot (1 or 2) (input; 1 by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Integer IDATA
new integer ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RS value
IERR = 2
unknown model NAME
IERR = 3
no relay model on this branch at the bus IBUS
end
IERR = 4
relay model at bus IBUS end is aaa not xxx
IERR = 5
no input ICONs used in model NAME
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
bus not found
IERR = 8
branch not found
IERR = 9
prerequisite requirements for API are not met

---

## CHANGE_RLMOD_VAR

**Python syntax**: `ierr = change_rlmod_var(ibus, jbus, id, rs, name, j, rdata)`

Use this API to change the value of a VAR of the line relay model in the designated relay slot of the from
bus end of a specified branch.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CHANGE_RLMOD_VAR  IBUS  JBUS  'ID'  RS  'NAME'  J  RDATA
Python command syntax:
ierr = change_rlmod_var(ibus, jbus, id, rs, name, j, rdata)
Fortran command syntax:
CALL CHANGE_RLMOD_VAR(IBUS, JBUS, ID, RS, NAME, J, RDATA, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; blank by default).
Integer RS
relay slot (1 or 2) (input; 1 by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(J), 2 for VAR(J+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RS value
IERR = 2
unknown model NAME
IERR = 3
no relay model on this branch at the bus IBUS
end
IERR = 4
relay model at bus IBUS end is aaa not xxx
IERR = 5
no VARs used in model NAME
IERR = 6
VAR number outside of the VAR range of this
model
IERR = 7
bus not found
IERR = 8
branch not found
IERR = 9
prerequisite requirements for API are not met

---

## RLMOD_PACK

**Python syntax**: `ierr = rlmod_pack()`

Use this API to remove entries that are marked as unused from the line relay model connection tables and
the line relay model array allocation tables. It packs the entries remaining in these tables at the front of the
various arrays.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_RLMOD_PACK
Python command syntax:
ierr = rlmod_pack()
Fortran command syntax:
CALL RLMOD_PACK(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## RLMOD_REMOVE

**Python syntax**: `ierr = rlmod_remove(ibus, jbus, id, rs)`

Use this API to remove the line relay model in the designated relay slot of the from bus end of a specified
branch.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_RLMOD_REMOVE  IBUS  JBUS 'ID'  RS
Python command syntax:
ierr = rlmod_remove(ibus, jbus, id, rs)
Fortran command syntax:
CALL RLMOD_REMOVE(IBUS, JBUS, ID, RS, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; '1' by default).
Integer RS
relay slot (1 or 2) (input; 1 by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RS value
IERR = 2
no relay model on this branch at the bus IBUS
end
IERR = 3
bus not found
IERR = 4
branch not found
IERR = 5
prerequisite requirements for API are not met

---

## RLMOD_STATUS

**Python syntax**: `ierr = rlmod_status(ibus, jbus, id, rs, status)`

Use this API to change the status of the line relay model in the designated relay slot of the from bus end of
a specified branch.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_RLMOD_STATUS  IBUS  JBUS  'ID'  RS  STATUS
Python command syntax:
ierr = rlmod_status(ibus, jbus, id, rs, status)
Fortran command syntax:
CALL RLMOD_STATUS(IBUS, JBUS, ID, RS, STATUS, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; '1' by default).
Integer RS
relay slot (1 or 2) (input; 1 by default).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid RS value
IERR = 2
no relay model on this branch at the bus IBUS
end
IERR = 3
invalid STATUS value
IERR = 4
bus not found
IERR = 5
branch not found
IERR = 6
prerequisite requirements for API are not met

---

## RLMOD_UNCONNECTED

**Python syntax**: `ierr = rlmod_unconnected(opt)`

Use this API to list or remove from dynamics working memory those line relay models that are assigned to
branches that are not present in the current power flow working case (unconnected).
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_RLMOD_UNCONNECTED  OPT
Python command syntax:
ierr = rlmod_unconnected(opt)
Fortran command syntax:
CALL RLMOD_UNCONNECTED(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list unconnected line relay models
OPT = 1
remove unconnected line relay models
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## RLMOD_USER

**Python syntax**: `ierr = rlmod_user(opt)`

Use this API to list user-written line relay model definitions or to remove user-written line relay model defi-
nitions that are not assigned to any branches (unused) from the user model definition tables.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_RLMOD_USER  OPT
Python command syntax:
ierr = rlmod_user(opt)
Fortran command syntax:
CALL RLMOD_USER(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list user-written line relay definitions
OPT = 1
remove unused user-written line relay defini-
tions
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## ADD_MTDCLINE_MODEL

**Python syntax**: `ierr = add_mtdcline_model(dc, model, nicn, idata, chdata, ncon, rdata)`

8.8. DC Line Related Models
Use this API to add a multi-terminal dc line model to the specified multi-terminal dc line. If a model already
exists at the multi-terminal dc line, it is replaced.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_ADD_MTDCLINE_MODEL  DC  'MODEL'  NICN  IDATA  CHDATA  NCON  RDATA
IERR
Python command syntax:
ierr = add_mtdcline_model(dc, model, nicn, idata, chdata, ncon, rdata)
Fortran command syntax:
CALL ADD_MTDCLINE_MODEL(NUM, MODEL, NICN, IDATA, CHDATA, NCON, RDATA,
IERR)
CALL ADD_MTDCLINE_MODEL_I(NUM, MODEL, NICN, IDATA, CHDATA, NCON, RDATA,
IERR)
CALL ADD_MTDCLINE_MODEL_C(NAME, MODEL, NICN, IDATA, CHDATA, NCON, RDATA,
IERR)
Where:
Integer or Character*12 DC
quoted name of the multi-terminal dc line to which the model is to
be added; if an unquoted integer value is specified, the API converts
it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the mul-
ti-terminal dc line to which the model is to be added (input; no de-
fault allowed).
Character*12 NAME
name of the multi-terminal dc line to which the model is to be added
(input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
multi-terminal dc line model connection ta-
bles full--use pack dc line model tables func-
tion
IERR = 3
unknown model name
IERR = 4
model is not a multi-terminal dc line model
IERR = 5
# CONs specified is not the number expected
IERR = 6
# ICONs specified is not the number expected
IERR = 7
maximum number of array elements exceed-
ed
IERR = 8
prerequisite requirements for API are not met

---

## ADD_TTDCLINE_MODEL

**Python syntax**: `ierr = add_ttdcline_model(dc, model, nicn, idata, chdata, ncon, rdata)`

Use this API to add a two-terminal dc line model to the specified two-terminal dc line. If a model already
exists at the two-terminal dc line, it is replaced.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_ADD_TTDCLINE_MODEL  DC  'MODEL'  NICN  IDATA  CHDATA  NCON  RDATA
IERR
Python command syntax:
ierr = add_ttdcline_model(dc, model, nicn, idata, chdata, ncon, rdata)
Fortran command syntax:
CALL ADD_TTDCLINE_MODEL(NUM, MODEL, NICN, IDATA, CHDATA, NCON, RDATA,
IERR)
CALL ADD_TTDCLINE_MODEL_I(NUM, MODEL, NICN, IDATA, CHDATA, NCON, RDATA,
IERR)
CALL ADD_TTDCLINE_MODEL_C(NAME, MODEL, NICN, IDATA, CHDATA, NCON, RDATA,
IERR)
Where:
Integer or Character*12 DC
quoted name of the two-terminal dc line to which the model is to be
added; if an unquoted integer value is specified, the API converts it to
a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the two-
terminal dc line to which the model is to be added (input; no default
allowed).
Character*12 NAME
name of the two-terminal dc line to which the model is to be added
(input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
two-terminal dc line model connection tables
full--use pack dc line model tables function
IERR = 3
unknown model name
IERR = 4
model is not a two-terminal dc line model
IERR = 5
# CONs specified is not the number expected
IERR = 6
# ICONs specified is not the number expected
IERR = 7
maximum number of array elements exceed-
ed
IERR = 8
prerequisite requirements for API are not met

---

## ADD_VSDCLINE_MODEL

**Python syntax**: `ierr = add_vsdcline_model(dcname,model,nicn,idata,chdata,ncon,rdata)`

Use this API to add a VSC dc line model to the specified VSC dc line. If a model already exists at the VSC dc
line, it is replaced.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_ADD_VSDCLINE_MODEL  'DCNAME'  'MODEL'  NICN  IDATA  CHDATA  NCON
RDATA  IERR
Python command syntax:
ierr = add_vsdcline_model(dcname,model,nicn,idata,chdata,ncon,rdata)
Fortran command syntax:
CALL ADD_VSDCLINE_MODEL(DCNAME,MODEL,NICN,IDATA,CHDATA,NCON,RDATA,IERR)
Where:
Character*12 DCNAME
VSC dc line name (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
VSC dc line model connection tables full--use
pack dc line model tables function
IERR = 3
unknown model name
IERR = 4
model is not a VSC dc line model
IERR = 5
# CONs specified is not the number expected
IERR = 6
# ICONs specified is not the number expected
IERR = 7
maximum number of array elements exceed-
ed
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_MTDCLMOD_CHRICN

**Python syntax**: `ierr = change_mtdclmod_chricn(dc, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the multi-ter-
minal dc line model of a specified multi-terminal dc line. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_MTDCLMOD_CHRICN  DC  'MODEL'  J  'CHDATA'
Python command syntax:
ierr = change_mtdclmod_chricn(dc, model, j, chdata)
Fortran command syntax:
CALL CHANGE_MTDCLMOD_CHRICN(NUM, MODEL, J, CHDATA, IERR)
CALL CHANGE_MTDCLMOD_CHRICN_I(NUM, MODEL, J, CHDATA, IERR)
CALL CHANGE_MTDCLMOD_CHRICN_C(NAME, MODEL, J, CHDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the multi-terminal dc line for which model data is to
be changed; if an unquoted integer value is specified, the API con-
verts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the mul-
ti-terminal dc line for which model data is to be changed (input; no
default allowed).
Character*12 NAME
name of the multi-terminal dc line for which model data is to be
changed (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
unknown model name
IERR = 3
no model at this dc line
IERR = 4
model at this dc line is aaa not xxx
IERR = 5
no input ICONs used in model
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_MTDCLMOD_CON

**Python syntax**: `ierr = change_mtdclmod_con(dc, model, j, rdata)`

Use this API to change the value of a CON of the multi-terminal dc line model of a specified multi-terminal
dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_MTDCLMOD_CON  DC  'MODEL'  J  RDATA
Python command syntax:
ierr = change_mtdclmod_con(dc, model, j, rdata)
Fortran command syntax:
CALL CHANGE_MTDCLMOD_CON(NUM, MODEL, J, RDATA, IERR)
CALL CHANGE_MTDCLMOD_CON_I(NUM, MODEL, J, RDATA, IERR)
CALL CHANGE_MTDCLMOD_CON_C(NAME, MODEL, J, RDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the multi-terminal dc line for which model data is to
be changed; if an unquoted integer value is specified, the API con-
verts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the mul-
ti-terminal dc line for which model data is to be changed (input; no
default allowed).
Character*12 NAME
name of the multi-terminal dc line for which model data is to be
changed (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
unknown model name
IERR = 3
no model at this dc line
IERR = 4
model at this dc line is aaa not xxx
IERR = 5
no CONs used in model
IERR = 6
CON number outside of the CON range of this
model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_MTDCLMOD_DATA

**Python syntax**: `ierr = change_mtdclmod_data(dc, name, j, rdata, i, idata, chdata)`

This API routine is obsolete. It has been replaced by the API routines CHANGE_MTDCLMOD_CON,
CHANGE_MTDCLMOD_ICON,  and CHANGE_MTDCLMOD_CHRICN .
Use this API to change the value of an ICON and/or CON of the multi-terminal dc line model of a specified
multi-terminal dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_MTDCLMOD_DATA  DC  'NAME'  J  RDATA  I  IDATA  'CHDATA'
Python command syntax:
ierr = change_mtdclmod_data(dc, name, j, rdata, i, idata, chdata)
Fortran command syntax:
CALL CHANGE_MTDCLMOD_DATA(DC, NAME, J, RDATA, I, IDATA, CHDATA, IERR)
Where:
Integer DC
multi-terminal dc line number (input; no default allowed).
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model, or 0 for no CON change (1 for CON(J), 2 for
CON(J+1), etc.) (input; 0 by default).
Real RDATA
new CON value (input; unchanged).
Integer I
ICON number to change relative to the start of the block of ICONs as-
signed to this model, or 0 for no ICON change (1 for ICON(I), 2 for
ICON(I+1), etc.) (input; 0 by default).
Integer IDATA
new integer ICON value (input; unchanged by default). When a char-
acter value is intended for an ICON value, the IDATA entry is ignored
and the integer ICON is set to 0).
Character*12 CHDATA
new character ICON value (no default allowed if the character ICON is
to be changed). When an integer value is intended for an ICON value,
the CHDATA entry must be either defaulted or specified as either '$$'
or ' '; the character ICON is set to '$$' (input; blank by default).
Integer IERR
error code (output).
IERR = 1
dc line not found
IERR = 2
unknown model name
IERR = 3
no model at this dc line
IERR = 4
model at this dc line is aaa not xxx
IERR = 5
no CONs used in model; or
IERR = 5
no input ICONs used in model
IERR = 6
CON number outside of the CON range of this
model; or
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_MTDCLMOD_ICON

**Python syntax**: `ierr = change_mtdclmod_icon(dc, model, j, idata)`

Use this API to change the value of an integer ICON of the multi-terminal dc line model of a specified mul-
ti-terminal dc line. The corresponding character CHRICN is set to '$$'.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_MTDCLMOD_ICON  DC  'MODEL'  J  IDATA
Python command syntax:
ierr = change_mtdclmod_icon(dc, model, j, idata)
Fortran command syntax:
CALL CHANGE_MTDCLMOD_ICON(NUM, MODEL, J, IDATA, IERR)
CALL CHANGE_MTDCLMOD_ICON_I(NUM, MODEL, J, IDATA, IERR)
CALL CHANGE_MTDCLMOD_ICON_C(NAME, MODEL, J, IDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the multi-terminal dc line for which model data is to
be changed; if an unquoted integer value is specified, the API con-
verts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the mul-
ti-terminal dc line for which model data is to be changed (input; no
default allowed).
Character*12 NAME
name of the multi-terminal dc line for which model data is to be
changed (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Integer IDATA
new integer ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
unknown model name
IERR = 3
no model at this dc line
IERR = 4
model at this dc line is aaa not xxx
IERR = 5
no input ICONs used in model
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_MTDCLMOD_VAR

**Python syntax**: `ierr = change_mtdclmod_var(dc, model, j, rdata)`

Use this API to change the value of a VAR of the multi-terminal dc line model of a specified multi-terminal
dc line.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CHANGE_MTDCLMOD_VAR  DC  'MODEL'  J  RDATA
Python command syntax:
ierr = change_mtdclmod_var(dc, model, j, rdata)
Fortran command syntax:
CALL CHANGE_MTDCLMOD_VAR(NUM, MODEL, J, RDATA, IERR)
CALL CHANGE_MTDCLMOD_VAR_I(NUM, MODEL, J, RDATA, IERR)
CALL CHANGE_MTDCLMOD_VAR_C(NAME, MODEL, J, RDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the multi-terminal dc line for which model data is to
be changed; if an unquoted integer value is specified, the API con-
verts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the mul-
ti-terminal dc line for which model data is to be changed (input; no
default allowed).
Character*12 NAME
name of the multi-terminal dc line for which model data is to be
changed (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(J), 2 for VAR(J+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
unknown model name
IERR = 3
no model at this dc line
IERR = 4
model at this dc line is aaa not xxx
IERR = 5
no VARs used in model
IERR = 6
VAR number outside of the VAR range of this
model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_TTDCLMOD_CHRICN

**Python syntax**: `ierr = change_ttdclmod_chricn(dc, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the two-ter-
minal dc line model of a specified two-terminal dc line. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_TTDCLMOD_CHRICN  DC  'MODEL'  J  'CHDATA'
Python command syntax:
ierr = change_ttdclmod_chricn(dc, model, j, chdata)
Fortran command syntax:
CALL CHANGE_TTDCLMOD_CHRICN(NUM, MODEL, J, CHDATA, IERR)
CALL CHANGE_TTDCLMOD_CHRICN_I(NUM, MODEL, J, CHDATA, IERR)
CALL CHANGE_TTDCLMOD_CHRICN_C(NAME, MODEL, J, CHDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the two-terminal dc line for which model data is to
be changed; if an unquoted integer value is specified, the API con-
verts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the two-
terminal dc line for which model data is to be changed (input; no de-
fault allowed).
Character*12 NAME
name of the two-terminal dc line for which model data is to be
changed (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
unknown model name
IERR = 3
no model at this dc line
IERR = 4
model at this dc line is aaa not xxx
IERR = 5
no input ICONs used in model
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_TTDCLMOD_CON

**Python syntax**: `ierr = change_ttdclmod_con(dc, model, j, rdata)`

Use this API to change the value of a CON of the two-terminal dc line model of a specified two-terminal dc
line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_TTDCLMOD_CON  DC  'MODEL'  J  RDATA
Python command syntax:
ierr = change_ttdclmod_con(dc, model, j, rdata)
Fortran command syntax:
CALL CHANGE_TTDCLMOD_CON(NUM, MODEL, J, RDATA, IERR)
CALL CHANGE_TTDCLMOD_CON_I(NUM, MODEL, J, RDATA, IERR)
CALL CHANGE_TTDCLMOD_CON_C(NAME, MODEL, J, RDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the two-terminal dc line for which model data is to
be changed; if an unquoted integer value is specified, the API con-
verts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the two-
terminal dc line for which model data is to be changed (input; no de-
fault allowed).
Character*12 NAME
name of the two-terminal dc line for which model data is to be
changed (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
unknown model name
IERR = 3
no model at this dc line
IERR = 4
model at this dc line is aaa not xxx
IERR = 5
no CONs used in model
IERR = 6
CON number outside of the CON range of this
model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_TTDCLMOD_DATA

**Python syntax**: `ierr = change_ttdclmod_data(idc, name, j, rdata, i, idata, chdata)`

This API routine is obsolete. It has been replaced by the API routines CHANGE_TTDCLMOD_CON,
CHANGE_TTDCLMOD_ICON,  and CHANGE_TTDCLMOD_CHRICN .
Use this API to change the value of an ICON and/or CON of the two-terminal dc line model of a specified
two-terminal dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_TTDCLMOD_DATA  IDC  'NAME'  J  RDATA  I  IDATA  'CHDATA'
Python command syntax:
ierr = change_ttdclmod_data(idc, name, j, rdata, i, idata, chdata)
Fortran command syntax:
CALL CHANGE_TTDCLMOD_DATA(IDC, NAME, J, RDATA, I, IDATA, CHDATA, IERR)
Where:
Integer IDC
two-terminal dc line number (input; no default allowed).
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model, or 0 for no CON change (1 for CON(J), 2 for
CON(J+1), etc.) (input; 0 by default).
Real RDATA
new CON value (input; unchanged).
Integer I
ICON number to change relative to the start of the block of ICONs as-
signed to this model, or 0 for no ICON change (1 for ICON(I), 2 for
ICON(I+1), etc.) (input; 0 by default).
Integer IDATA
new integer ICON value (input; unchanged by default). When a char-
acter value is intended for an ICON value, the IDATA entry is ignored
and the integer ICON is set to 0).
Character*12 CHDATA
new character ICON value (no default allowed if the character ICON is
to be changed). When an integer value is intended for an ICON value,
the CHDATA entry must be either defaulted or specified as either '$$'
or ' '; the character ICON is set to '$$' (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
unknown model name
IERR = 3
no model at this dc line
IERR = 4
model at this dc line is aaa not xxx
IERR = 5
no CONs used in model; or
IERR = 5
no input ICONs used in model
IERR = 6
CON number outside of the CON range of this
model; or
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_TTDCLMOD_ICON

**Python syntax**: `ierr = change_ttdclmod_icon(dc, model, j, idata)`

Use this API to change the value of an integer ICON of the two-terminal dc line model of a specified two-
terminal dc line. The corresponding character CHRICN is set to '$$'.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_TTDCLMOD_ICON  DC  'MODEL'  J  IDATA
Python command syntax:
ierr = change_ttdclmod_icon(dc, model, j, idata)
Fortran command syntax:
CALL CHANGE_TTDCLMOD_ICON(NUM, MODEL, J, IDATA, IERR)
CALL CHANGE_TTDCLMOD_ICON_I(NUM, MODEL, J, IDATA, IERR)
CALL CHANGE_TTDCLMOD_ICON_C(NAME, MODEL, J, IDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the two-terminal dc line for which model data is to
be changed; if an unquoted integer value is specified, the API con-
verts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the two-
terminal dc line for which model data is to be changed (input; no de-
fault allowed).
Character*12 NAME
name of the two-terminal dc line for which model data is to be
changed (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Integer IDATA
new integer ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
unknown model name
IERR = 3
no model at this dc line
IERR = 4
model at this dc line is aaa not xxx
IERR = 5
no input ICONs used in model
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_TTDCLMOD_VAR

**Python syntax**: `ierr = change_ttdclmod_var(dc, model, j, rdata)`

Use this API to change the value of a VAR of the two-terminal dc line model of a specified two-terminal dc
line.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CHANGE_TTDCLMOD_VAR  DC  'MODEL'  J  RDATA
Python command syntax:
ierr = change_ttdclmod_var(dc, model, j, rdata)
Fortran command syntax:
CALL CHANGE_TTDCLMOD_VAR(NUM, MODEL, J, RDATA, IERR)
CALL CHANGE_TTDCLMOD_VAR_I(NUM, MODEL, J, RDATA, IERR)
CALL CHANGE_TTDCLMOD_VAR_C(NAME, MODEL, J, RDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the two-terminal dc line for which model data is to
be changed; if an unquoted integer value is specified, the API con-
verts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the two-
terminal dc line for which model data is to be changed (input; no de-
fault allowed).
Character*12 NAME
name of the two-terminal dc line for which model data is to be
changed (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(J), 2 for VAR(J+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
unknown model name
IERR = 3
no model at this dc line
IERR = 4
model at this dc line is aaa not xxx
IERR = 5
no VARs used in model
IERR = 6
VAR number outside of the VAR range of this
model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_VSDCLMOD_CHRICN

**Python syntax**: `ierr = change_vsdclmod_chricn(dcname, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the VSC dc
line model of a specified VSC dc line. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_VSDCLMOD_CHRICN  'DCNAME'  'MODEL'  J  'CHDATA'
Python command syntax:
ierr = change_vsdclmod_chricn(dcname, model, j, chdata)
Fortran command syntax:
CALL CHANGE_VSDCLMOD_CHRICN(DCNAME, MODEL, J, CHDATA, IERR)
Where:
Character*12 DCNAME
VSC dc line name (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
unknown model name
IERR = 3
no model at this dc line
IERR = 4
model at this dc line is aaa not xxx
IERR = 5
no input ICONs used in model
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_VSDCLMOD_CON

**Python syntax**: `ierr = change_vsdclmod_con(dcname, model, j, rdata)`

Use this API to change the value of a CON of the VSC dc line model of a specified VSC dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_VSDCLMOD_CON  'DCNAME'  'MODEL'  J  RDATA
Python command syntax:
ierr = change_vsdclmod_con(dcname, model, j, rdata)
Fortran command syntax:
CALL CHANGE_VSDCLMOD_CON(DCNAME, MODEL, J, RDATA, IERR)
Where:
Character*12 DCNAME
VSC dc line name (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
VSC dc line not found
IERR = 2
unknown model name
IERR = 3
no model at this dc line
IERR = 4
model at this dc line is aaa not xxx
IERR = 5
no CONs used in model
IERR = 6
CON number outside of the CON range of this
model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_VSDCLMOD_DATA

**Python syntax**: `ierr = change_vsdclmod_data(vsdcnm,name,j,rdata,i,idata,chdata)`

This API routine is obsolete. It has been replaced by the API routines CHANGE_VSDCLMOD_CON,
CHANGE_VSDCLMOD_ICON,  and CHANGE_VSDCLMOD_CHRICN .
Use this API to change the value of an ICON and/or CON of the VSC dc line model of a specified VSC dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_VSDCLMOD_DATA  'VSDCNM'  'NAME'  J  RDATA  I  IDATA  'CHDATA'
Python command syntax:
ierr = change_vsdclmod_data(vsdcnm,name,j,rdata,i,idata,chdata)
Fortran command syntax:
CALL CHANGE_VSDCLMOD_DATA(VSDCNM,NAME,J,RDATA,I,IDATA,CHDATA,IERR)
Where:
Character*12 VSDCNM
VSC dc line name (input; no default allowed).
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model, or 0 for no CON change (1 for CON(J), 2 for
CON(J+1), etc.) (input; 0 by default).
Real RDATA
new CON value (input; unchanged).
Integer I
ICON number to change relative to the start of the block of ICONs as-
signed to this model, or 0 for no ICON change (1 for ICON(I), 2 for
ICON(I+1), etc.) (input; 0 by default).
Integer IDATA
new integer ICON value (input; unchanged by default). When a char-
acter value is intended for an ICON value, the IDATA entry is ignored
and the integer ICON is set to 0).
Character*12 CHDATA
new character ICON value (no default allowed if the character ICON is
to be changed). When an integer value is intended for an ICON value,
the CHDATA entry must be either defaulted or specified as either '$$'
or ' '; the character ICON is set to '$$' (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
unknown model name
IERR = 3
no model at this dc line
IERR = 4
model at this dc line is aaa not xxx
IERR = 5
no CONs used in model; or
IERR = 5
no input ICONs used in model
IERR = 6
CON number outside of the CON range of this
model; or
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_VSDCLMOD_ICON

**Python syntax**: `ierr = change_vsdclmod_icon(dcname, model, j, idata)`

Use this API to change the value of an integer ICON of the VSC dc line model of a specified VSC dc line. The
corresponding character CHRICN is set to '$$'.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_VSDCLMOD_ICON  'DCNAME'  'MODEL'  J  IDATA
Python command syntax:
ierr = change_vsdclmod_icon(dcname, model, j, idata)
Fortran command syntax:
CALL CHANGE_VSDCLMOD_ICON(DCNAME, MODEL, J, IDATA, IERR)
Where:
Character*12 DCNAME
VSC dc line name (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Integer IDATA
new integer ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
unknown model name
IERR = 3
no model at this dc line
IERR = 4
model at this dc line is aaa not xxx
IERR = 5
no input ICONs used in model
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_VSDCLMOD_VAR

**Python syntax**: `ierr = change_vsdclmod_var(dcname, model, j, rdata)`

Use this API to change the value of a VAR of the VSC dc line model of a specified VSC dc line.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CHANGE_VSDCLMOD_VAR  'DCNAME'  'MODEL'  J  RDATA
Python command syntax:
ierr = change_vsdclmod_var(dcname, model, j, rdata)
Fortran command syntax:
CALL CHANGE_VSDCLMOD_VAR(DCNAME, MODEL, J, RDATA, IERR)
Where:
Character*12 DCNAME
VSC dc line name (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(J), 2 for VAR(J+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
VSC dc line not found
IERR = 2
unknown model name
IERR = 3
no model at this dc line
IERR = 4
model at this dc line is aaa not xxx
IERR = 5
no VARs used in model
IERR = 6
VAR number outside of the VAR range of this
model
IERR = 7
prerequisite requirements for API are not met

---

## DCLMOD_PACK

**Python syntax**: `ierr = dclmod_pack()`

Use this API to remove entries that are marked as unused from the dc line model connection tables and the
dc line array allocation tables. It packs the entries remaining in these tables at the front of the various ar-
rays.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DCLMOD_PACK
Python command syntax:
ierr = dclmod_pack()
Fortran command syntax:
CALL DCLMOD_PACK(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## DCLMOD_UNCONNECTED

**Python syntax**: `ierr = dclmod_unconnected(opt)`

Use this API to list or remove from dynamics working memory those dc line models that are assigned to dc
lines that are not present in the current power flow working case (unconnected).
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DCLMOD_UNCONNECTED  OPT
Python command syntax:
ierr = dclmod_unconnected(opt)
Fortran command syntax:
CALL DCLMOD_UNCONNECTED(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list unconnected dc line models
OPT = 1
remove unconnected dc line models
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## DCLMOD_USER

**Python syntax**: `ierr = dclmod_user(opt)`

Use this API to list user-written dc line model definitions or to remove user-written dc line model defini-
tions that are not assigned to any dc lines (unused) from the user model definition tables.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DCLMOD_USER  OPT
Python command syntax:
ierr = dclmod_user(opt)
Fortran command syntax:
CALL DCLMOD_USER(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list user-written dc line model definitions.
OPT = 1
remove unused user-written dc line model
definitions.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## MTDCLMOD_REMOVE

**Python syntax**: `ierr = mtdclmod_remove(dc)`

Use this API to remove the multi-terminal dc line model from a specified multi-terminal dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_MTDCLMOD_REMOVE  DC
Python command syntax:
ierr = mtdclmod_remove(dc)
Fortran command syntax:
CALL MTDCLMOD_REMOVE(NUM, IERR)
CALL MTDCLMOD_REMOVE_I(NUM, IERR)
CALL MTDCLMOD_REMOVE_C(NAME, IERR)
Where:
Integer or Character*12 DC
quoted name of the multi-terminal dc line for which the model is to
be removed; if an unquoted integer value is specified, the API con-
verts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the mul-
ti-terminal dc line for which the model is to be removed (input; no
default allowed).
Character*12 NAME
name of the multi-terminal dc line for which the model is to be re-
moved (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
no model at this dc line
IERR = 3
prerequisite requirements for API are not met

---

## MTDCLMOD_STATUS

**Python syntax**: `ierr = mtdclmod_status(dc, status)`

Use this API to change the status of the multi-terminal dc line model at a specified multi-terminal dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_MTDCLMOD_STATUS  DC  STATUS
Python command syntax:
ierr = mtdclmod_status(dc, status)
Fortran command syntax:
CALL MTDCLMOD_STATUS(NUM, STATUS, IERR)
CALL MTDCLMOD_STATUS_I(NUM, STATUS, IERR)
CALL MTDCLMOD_STATUS_C(NAME, STATUS, IERR)
Where:
Integer or Character*12 DC
quoted name of the multi-terminal dc line for which the model sta-
tus is to be changed; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the mul-
ti-terminal dc line for which the model status is to be changed (input;
no default allowed).
Character*12 NAME
name of the multi-terminal dc line for which the model status is to be
changed (input; no default allowed).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
no model at this dc line
IERR = 3
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## TTDCLMOD_REMOVE

**Python syntax**: `ierr = ttdclmod_remove(dc)`

Use this API to remove the two-terminal dc line model from a specified two-terminal dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_TTDCLMOD_REMOVE  DC
Python command syntax:
ierr = ttdclmod_remove(dc)
Fortran command syntax:
CALL TTDCLMOD_REMOVE(NUM, IERR)
CALL TTDCLMOD_REMOVE_I(NUM, IERR)
CALL TTDCLMOD_REMOVE_C(NAME, IERR)
Where:
Integer or Character*12 DC
quoted name of the two-terminal dc line for which the model is to be
removed; if an unquoted integer value is specified, the API converts it
to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the two-
terminal dc line for which the model is to be removed (input; no de-
fault allowed).
Character*12 NAME
name of the two-terminal dc line for which the model is to be re-
moved (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
no model at this dc line
IERR = 3
prerequisite requirements for API are not met

---

## TTDCLMOD_STATUS

**Python syntax**: `ierr = ttdclmod_status(dc, status)`

Use this API to change the status of the two-terminal dc line model at a specified two-terminal end line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_TTDCLMOD_STATUS  DC  STATUS
Python command syntax:
ierr = ttdclmod_status(dc, status)
Fortran command syntax:
CALL TTDCLMOD_STATUS(NUM, STATUS, IERR)
CALL TTDCLMOD_STATUS_I(NUM, STATUS, IERR)
CALL TTDCLMOD_STATUS_C(NAME, STATUS, IERR)
Where:
Integer or Character*12 DC
quoted name of the two-terminal dc line for which the model status
is to be changed; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the two-
terminal dc line for which the model status is to be changed (input;
no default allowed).
Character*12 NAME
name of the two-terminal dc line for which the model status is to be
changed (input; no default allowed).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
no model at this dc line
IERR = 3
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## VSDCLMOD_REMOVE

**Python syntax**: `ierr = vsdclmod_remove(dcname)`

Use this API to remove the VSC dc line model from a specified VSC dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_VSDCLMOD_REMOVE  'DCNAME'
Python command syntax:
ierr = vsdclmod_remove(dcname)
Fortran command syntax:
CALL VSDCLMOD_REMOVE(DCNAME, IERR)
Where:
Character*12 DCNAME
VSC dc line name (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
VSC dc line not found
IERR = 2
no model at this VSC dc line
IERR = 3
prerequisite requirements for API are not met

---

## VSDCLMOD_STATUS

**Python syntax**: `ierr = vsdclmod_status(dcname, status)`

Use this API to change the status of the VSC dc line model at a specified VSC dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_VSDCLMOD_STATUS  'DCNAME'  STATUS
Python command syntax:
ierr = vsdclmod_status(dcname, status)
Fortran command syntax:
CALL VSDCLMOD_STATUS(DCNAME, STATUS, IERR)
Where:
Character*12 DCNAME
VSC dc line name (input; no default allowed).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
VSC dc line not found
IERR = 2
no model at this VSC dc line
IERR = 3
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## ADD_FACTS_DEVICE_MODEL

**Python syntax**: `ierr = add_facts_device_model(fd, model, nicn, idata, chdata, ncon, rdata)`

8.9. FACTS Device Models
Use this API to add a FACTS device model to the specified FACTS device. If a model already exists at the
FACTS device, it is replaced.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_ADD_FACTS_DEVICE_MODEL  FD  'MODEL'  NICN  IDATA  CHDATA  NCON  RDATA
IERR
Python command syntax:
ierr = add_facts_device_model(fd, model, nicn, idata, chdata, ncon, rdata)
Fortran command syntax:
CALL ADD_FACTS_DEVICE_MODEL(NUM, MODEL, NICN, IDATA, CHDATA, NCON, RDATA,
IERR)
CALL ADD_FACTS_DEVICE_MODEL_I(NUM, MODEL, NICN, IDATA, CHDATA, NCON,
RDATA, IERR)
CALL ADD_FACTS_DEVICE_MODEL_C(NAME, MODEL, NICN, IDATA, CHDATA, NCON,
RDATA, IERR)
Where:
Integer or Character*12 FD
quoted name of the FACTS device to which the model is to be added;
if an unquoted integer value is specified, the API converts it to a left-
justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the FACTS
device to which the model is to be added (input; no default allowed).
Character*12 NAME
name of the FACTS device to which the model is to be added (input;
no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
unknown model name
IERR = 3
model is not a FACTS device model
IERR = 4
# CONs specified is not the number expected
IERR = 5
# ICONs specified is not the number expected
IERR = 6
maximum number of array elements exceed-
ed
IERR = 7
FACTS device model connection tables full;
use pack FACTS device model tables function
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_FCTMOD_CHRICN

**Python syntax**: `ierr = change_fctmod_chricn(fd, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the FACTS
device model of a specified FACTS device. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_FCTMOD_CHRICN  FD  'MODEL'  J  'CHDATA'
Python command syntax:
ierr = change_fctmod_chricn(fd, model, j, chdata)
Fortran command syntax:
CALL CHANGE_FCTMOD_CHRICN(NUM, MODEL, J, CHDATA, IERR)
CALL CHANGE_FCTMOD_CHRICN_I(NUM, MODEL, J, CHDATA, IERR)
CALL CHANGE_FCTMOD_CHRICN_C(NAME, MODEL, J, CHDATA, IERR)
Where:
Integer or Character*12 FD
quoted name of the FACTS device for which model data is to be
changed; if an unquoted integer value is specified, the API converts it
to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the FAC-
TS device for which model data is to be changed (input; no default al-
lowed).
Character*12 NAME
name of the FACTS device for which model data is to be changed (in-
put; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
unknown model name
IERR = 3
no model at this FACTS device
IERR = 4
model at this FACTS device is aaa not xxx
IERR = 5
no input ICONs used in model
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_FCTMOD_CON

**Python syntax**: `ierr = change_fctmod_con(fd, model, j, rdata)`

Use this API to change the value of a CON of the FACTS device model of a specified FACTS device.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_FCTMOD_CON  FD  'MODEL'  J  RDATA
Python command syntax:
ierr = change_fctmod_con(fd, model, j, rdata)
Fortran command syntax:
CALL CHANGE_FCTMOD_CON(NUM, MODEL, J, RDATA, IERR)
CALL CHANGE_FCTMOD_CON_I(NUM, MODEL, J, RDATA, IERR)
CALL CHANGE_FCTMOD_CON_C(NAME, MODEL, J, RDATA, IERR)
Where:
Integer or Character*12 FD
quoted name of the FACTS device for which model data is to be
changed; if an unquoted integer value is specified, the API converts it
to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the FAC-
TS device for which model data is to be changed (input; no default al-
lowed).
Character*12 NAME
name of the FACTS device for which model data is to be changed (in-
put; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
unknown model name
IERR = 3
no model at this FACTS device
IERR = 4
model at this FACTS device is aaa not xxx
IERR = 5
no CONs used in model
IERR = 6
CON number outside of the CON range of this
model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_FCTMOD_DATA

**Python syntax**: `ierr = change_fctmod_data(fd,  name,  j,  rdata,  i,  idata,  chdata)`

This API routine is obsolete. It has been replaced by the API routines CHANGE_FCTMOD_CON,  CHANGE_FCT-
MOD_ICON,  and CHANGE_FCTMOD_CHRICN .
Use this API to change the value of an ICON and/or CON of the FACTS device model of a specified FACTS de-
vice.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_FCTMOD_DATA  FD  'NAME'  J  RDATA  I  IDATA  'CHDATA'
Python command syntax:
ierr = change_fctmod_data(fd,  name,  j,  rdata,  i,  idata,  chdata)
Fortran command syntax:
CALL CHANGE_FCTMOD_DATA(FD, NAME, J, RDATA, I, IDATA, CHDATA, IERR)
Where:
Integer FD
FACTS device number (input; no default allowed).
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model, or 0 for no CON change (1 for CON(J), 2 for
CON(J+1), etc.) (input; 0 by default).
Real RDATA
new CON value (input; unchanged).
Integer I
ICON number to change relative to the start of the block of ICONs as-
signed to this model, or 0 for no ICON change (1 for ICON(I), 2 for
ICON(I+1), etc.) (input; 0 by default).
Integer IDATA
new integer ICON value (input; unchanged by default). When a char-
acter value is intended for an ICON value, the IDATA entry is ignored
and the integer ICON is set to 0).
Character*12 CHDATA
new character ICON value (no default allowed if the character ICON is
to be changed). When an integer value is intended for an ICON value,
the CHDATA entry must be either defaulted or specified as either '$$'
or ' '; the character ICON is set to '$$' (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
unknown model name
IERR = 3
no model at this FACTS device
IERR = 4
model at this FACTS device is aaa not xxx
IERR = 5
no CONs used in model
IERR = 5
no input ICONs used in model
IERR = 6
CON number outside of the CON range of this
model
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_FCTMOD_ICON

**Python syntax**: `ierr = change_fctmod_icon(fd, model, j, idata)`

Use this API to change the value of an integer ICON of the FACTS device model of a specified FACTS device.
The corresponding character CHRICN is set to '$$'.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_FCTMOD_ICON  FD  'MODEL'  J  IDATA
Python command syntax:
ierr = change_fctmod_icon(fd, model, j, idata)
Fortran command syntax:
CALL CHANGE_FCTMOD_ICON(NUM, MODEL, J, IDATA, IERR)
CALL CHANGE_FCTMOD_ICON_I(NUM, MODEL, J, IDATA, IERR)
CALL CHANGE_FCTMOD_ICON_C(NAME, MODEL, J, IDATA, IERR)
Where:
Integer or Character*12 FD
quoted name of the FACTS device for which model data is to be
changed; if an unquoted integer value is specified, the API converts it
to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the FAC-
TS device for which model data is to be changed (input; no default al-
lowed).
Character*12 NAME
name of the FACTS device for which model data is to be changed (in-
put; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Integer IDATA
new integer ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
unknown model name
IERR = 3
no model at this FACTS device
IERR = 4
model at this FACTS device is aaa not xxx
IERR = 5
no input ICONs used in model
IERR = 6
ICON number outside of the ICON range of
this model
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_FCTMOD_VAR

**Python syntax**: `ierr = change_fctmod_var(fd, model, j, rdata)`

Use this API to change the value of a VAR of the FACTS device model of a specified FACTS device.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CHANGE_FCTMOD_VAR  FD  'MODEL'  J  RDATA
Python command syntax:
ierr = change_fctmod_var(fd, model, j, rdata)
Fortran command syntax:
CALL CHANGE_FCTMOD_VAR(NUM, MODEL, J, RDATA, IERR)
CALL CHANGE_FCTMOD_VAR_I(NUM, MODEL, J, RDATA, IERR)
CALL CHANGE_FCTMOD_VAR_C(NAME, MODEL, J, RDATA, IERR)
Where:
Integer or Character*12 FD
quoted name of the FACTS device for which model data is to be
changed; if an unquoted integer value is specified, the API converts it
to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the FAC-
TS device for which model data is to be changed (input; no default al-
lowed).
Character*12 NAME
name of the FACTS device for which model data is to be changed (in-
put; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(J), 2 for VAR(J+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
unknown model name
IERR = 3
no model at this FACTS device
IERR = 4
model at this FACTS device is aaa not xxx
IERR = 5
no VARs used in model
IERR = 6
VAR number outside of the VAR range of this
model
IERR = 7
prerequisite requirements for API are not met

---

## FCTMOD_PACK

**Python syntax**: `ierr = fctmod_pack()`

Use this API to remove entries that are marked as unused from the FACTS device model connection tables
and the FACTS device model array allocation tables. It packs the entries remaining in these tables at the
front of the various arrays.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_FCTMOD_PACK
Python command syntax:
ierr = fctmod_pack()
Fortran command syntax:
CALL FCTMOD_PACK(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## FCTMOD_REMOVE

**Python syntax**: `ierr = fctmod_remove(fd)`

Use this API to remove the FACTS device model from a specified FACTS device.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_FCTMOD_REMOVE  FD
Python command syntax:
ierr = fctmod_remove(fd)
Fortran command syntax:
CALL FCTMOD_REMOVE(NUM, IERR)
CALL FCTMOD_REMOVE_I(NUM, IERR)
CALL FCTMOD_REMOVE_C(NAME, IERR)
Where:
Integer or Character*12 FD
quoted name of the FACTS device for which the model is to be re-
moved; if an unquoted integer value is specified, the API converts it
to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the FAC-
TS device for which the model is to be removed (input; no default al-
lowed).
Character*12 NAME
name of the FACTS device for which the model is to be removed (in-
put; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
no model at this FACTS device
IERR = 3
prerequisite requirements for API are not met

---

## FCTMOD_STATUS

**Python syntax**: `ierr = fctmod_status(fd, status)`

Use this API to change the status of the FACTS device model at a specified FACTS device.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_FCTMOD_STATUS  FD  STATUS
Python command syntax:
ierr = fctmod_status(fd, status)
Fortran command syntax:
CALL FCTMOD_STATUS(NUM, STATUS, IERR)
CALL FCTMOD_STATUS_I(NUM, STATUS, IERR)
CALL FCTMOD_STATUS_C(NAME, STATUS, IERR)
Where:
Integer or Character*12 FD
quoted name of the FACTS device for which the model status is to be
changed; if an unquoted integer value is specified, the API converts it
to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the FACTS
device for which the model status is to be changed (input; no default
allowed).
Character*12 NAME
name of the FACTS device for which the model status is to be
changed (input; no default allowed).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
no model at this FACTS device
IERR = 3
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## FCTMOD_UNCONNECTED

**Python syntax**: `ierr = fctmod_unconnected(opt)`

Use this API to list or remove from dynamics working memory those FACTS device models that are assigned
to FACTS device that are not present in the current power flow working case (unconnected).
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_FCTMOD_UNCONNECTED  OPT
Python command syntax:
ierr = fctmod_unconnected(opt)
Fortran command syntax:
CALL FCTMOD_UNCONNECTED(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list unconnected FACTS device models
OPT = 1
remove unconnected FACTS device models
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## FCTMOD_USER

**Python syntax**: `ierr = fctmod_user(opt)`

Use this API to list user-written FACTS device model definitions or to remove user-written FACTS device
model definitions that are not assigned to any FACTS devices (unused) from the user model definition ta-
bles.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_FCTMOD_USER  OPT
Python command syntax:
ierr = fctmod_user(opt)
Fortran command syntax:
CALL FCTMOD_USER(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list user-written FACTS device model defini-
tions
OPT = 1
remove unused user-written FACTS device
model definitions
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## GMB_ADD_FACTS_DEV_MODEL

**Python syntax**: `ierr = gmb_add_facts_dev_model(fd,model,nicn,idata,chdata,ncon,rdata)`

Use this API to add a GMB FACTS device model to the specified FACTS device. If a model already exists at
the FACTS device, it is replaced.
This API routine was first introduced in release 32.0.2.
Batch command syntax:
BAT_GMB_ADD_FACTS_DEV_MODEL  FD  'MODEL'  NICN  IDATA  CHDATA  NCON  RDATA
IERR
Python command syntax:
ierr = gmb_add_facts_dev_model(fd,model,nicn,idata,chdata,ncon,rdata)
Fortran command syntax:
CALL GMB_ADD_FACTS_DEV_MODEL(FD,MODEL,NICN,IDATA,CHDATA,NCON,RDATA, IERR)
Where:
Character*12 FD
quoted name of the FACTS device to which the model is to be added;
if an unquoted integer value is specified, the API converts it to a left-
justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the FACTS
device to which the model is to be added (input; no default allowed).
Character*12 NAME
name of the FACTS device to which the model is to be added (input;
no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
error reading GMB model name
IERR = 3
model is not a FACTS device model
IERR = 4
# CONs specified is not the number expected
IERR = 5
# ICONs specified is not the number expected
IERR = 6
maximum number of array elements exceed-
ed
IERR = 7
FACTS device model connection tables full;
use pack FACTS device model tables function
IERR = 8
unlicensed GMB model name
IERR = 9
number of user-defined models exceeds max-
imum allowed
IERR = 10
prerequisite requirements for API are not met

---

## ADD_SWSHUNT_MODEL

**Python syntax**: `ierr = add_swshunt_model(ibus,model,nicn,idata,chdata,ncon,rdata)`

8.10. Switched Shunt Models
This API routine is obsolete. It has been replaced by the API routine  add_swshunt_model_2 .
Use this API to add a switched shunt model to the specified switched shunt device. If a model already ex-
ists at the switched shunt, it is replaced.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_ADD_SWSHUNT_MODEL  IBUS  'MODEL'  NICN  IDATA  CHDATA  NCON  RDATA
IERR
Python command syntax:
ierr = add_swshunt_model(ibus,model,nicn,idata,chdata,ncon,rdata)
Fortran command syntax:
CALL ADD_SWSHUNT_MODEL(IBUS,MODEL,NICN,IDATA,CHDATA,NCON,RDATA,IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
model is not a switched shunt model
IERR = 3
# CONs specified is not the number expected
IERR = 4
# ICONs specified is not the number expected
IERR = 5
maximum number of array elements exceed-
ed
IERR = 6
switched shunt model connection tables full--
use pack switched shunt model tables func-
tion
IERR = 7
bus not found
IERR = 8
switched shunt not found
IERR = 9
prerequisite requirements for API are not met

---

## ADD_SWSHUNT_MODEL_2

**Python syntax**: `ierr = add_swshunt_model_2(ibus,id,model,nicn,idata,chdata,ncon,rdata)`

Use this API to add a switched shunt model to the specified switched shunt device. If a model already ex-
ists at the switched shunt, it is replaced.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_ADD_SWSHUNT_MODEL_2  IBUS  ID  'MODEL'  NICN  IDATA  CHDATA  NCON
RDATA  IERR
Python command syntax:
ierr = add_swshunt_model_2(ibus,id,model,nicn,idata,chdata,ncon,rdata)
Fortran command syntax:
CALL ADD_SWSHUNT_MODEL_2(IBUS,ID,MODEL,NICN,IDATA,CHDATA,NCON,RDATA,IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*2 ID
switched shunt identifier (input; blank by default).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
model is not a switched shunt model
IERR = 3
# CONs specified is not the number expected
IERR = 4
# ICONs specified is not the number expected
IERR = 5
maximum number of array elements exceed-
ed
IERR = 6
switched shunt model connection tables full--
use pack switched shunt model tables func-
tion
IERR = 7
bus not found
IERR = 8
switched shunt not found
IERR = 9
prerequisite requirements for API are not met

---

## CHANGE_SWSMOD_CHRICN

**Python syntax**: `ierr = change_swsmod_chricn(ibus, model, j, chdata)`

This API routine is obsolete. It has been replaced by the API routine  change_swsmod_chricn_2 .
Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the switched
shunt model of a specified switched shunt device. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_CHANGE_SWSMOD_CHRICN  IBUS  'MODEL'  J  'CHDATA'
Python command syntax:
ierr = change_swsmod_chricn(ibus, model, j, chdata)
Fortran command syntax:
CALL CHANGE_SWSMOD_CHRICN(IBUS, MODEL, J, CHDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no model at this switched shunt device
IERR = 3
model at this switched shunt is aaa not xxx
IERR = 4
no input ICONs used in model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
switched shunt not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_SWSMOD_CHRICN_2

**Python syntax**: `ierr = change_swsmod_chricn_2(ibus, id, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the switched
shunt model of a specified switched shunt device. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CHANGE_SWSMOD_CHRICN_2  IBUS  ID  'MODEL'  J  'CHDATA'
Python command syntax:
ierr = change_swsmod_chricn_2(ibus, id, model, j, chdata)
Fortran command syntax:
CALL CHANGE_SWSMOD_CHRICN_2(IBUS, ID, MODEL, J, CHDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*2 ID
switched shunt identifier (input; blank by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no model at this switched shunt device
IERR = 3
model at this switched shunt is aaa not xxx
IERR = 4
no input ICONs used in model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
switched shunt not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_SWSMOD_CON

**Python syntax**: `ierr = change_swsmod_con(ibus, model, j, rdata)`

This API routine is obsolete. It has been replaced by the API routine  change_swsmod_con_2 .
Use this API to change the value of a CON of the switched shunt model of a specified switched shunt de-
vice.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_CHANGE_SWSMOD_CON  IBUS  'MODEL'  J  RDATA
Python command syntax:
ierr = change_swsmod_con(ibus, model, j, rdata)
Fortran command syntax:
CALL CHANGE_SWSMOD_CON(IBUS, MODEL, J, RDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no model at this switched shunt device
IERR = 3
model at this switched shunt is aaa not xxx
IERR = 4
no input CONs used in model
IERR = 5
CON number outside of the CON range of this
model
IERR = 6
bus not found
IERR = 7
switched shunt not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_SWSMOD_CON_2

**Python syntax**: `ierr = change_swsmod_con_2(ibus, id, model, j, rdata)`

Use this API to change the value of a CON of the switched shunt model of a specified switched shunt de-
vice.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CHANGE_SWSMOD_CON_2  IBUS  ID  'MODEL'  J  RDATA
Python command syntax:
ierr = change_swsmod_con_2(ibus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_SWSMOD_CON_2(IBUS, ID, MODEL, J, RDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*2 ID
switched shunt identifier (input; blank by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no model at this switched shunt device
IERR = 3
model at this switched shunt is aaa not xxx
IERR = 4
no input CONs used in model
IERR = 5
CON number outside of the CON range of this
model
IERR = 6
bus not found
IERR = 7
switched shunt not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_SWSMOD_ICON

**Python syntax**: `ierr = change_swsmod_icon(ibus, model, j, idata)`

This API routine is obsolete. It has been replaced by the API routine  change_swsmod_icon_2 .
Use this API to change the value of an integer ICON (i.e., an element of the ICON array) of the switched
shunt model of a specified switched shunt device. The corresponding character CHRICN is set to '$$'.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_CHANGE_SWSMOD_ICON  IBUS  'MODEL'  J  IDATA
Python command syntax:
ierr = change_swsmod_icon(ibus, model, j, idata)
Fortran command syntax:
CALL CHANGE_SWSMOD_ICON(IBUS, MODEL, J, IDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Integer IDATA
new integer ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no model at this switched shunt device
IERR = 3
model at this switched shunt is aaa not xxx
IERR = 4
no input ICONs used in model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
switched shunt not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_SWSMOD_ICON_2

**Python syntax**: `ierr = change_swsmod_icon_2(ibus, id, model, j, idata)`

Use this API to change the value of an integer ICON (i.e., an element of the ICON array) of the switched
shunt model of a specified switched shunt device. The corresponding character CHRICN is set to '$$'.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CHANGE_SWSMOD_ICON_2  IBUS  ID  'MODEL'  J  IDATA
Python command syntax:
ierr = change_swsmod_icon_2(ibus, id, model, j, idata)
Fortran command syntax:
CALL CHANGE_SWSMOD_ICON_2(IBUS, ID, MODEL, J, IDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*2 ID
switched shunt identifier (input; blank by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Integer IDATA
new integer ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no model at this switched shunt device
IERR = 3
model at this switched shunt is aaa not xxx
IERR = 4
no input ICONs used in model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
switched shunt not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_SWSMOD_VAR

**Python syntax**: `ierr = change_swsmod_var(ibus, model, j, rdata)`

This API routine is obsolete. It has been replaced by the API routine  change_swsmod_var_2 .
Use this API to change the value of a VAR of the switched shunt model of a specified switched shunt de-
vice.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CHANGE_SWSMOD_VAR  IBUS  'MODEL'  J  RDATA
Python command syntax:
ierr = change_swsmod_var(ibus, model, j, rdata)
Fortran command syntax:
CALL CHANGE_SWSMOD_VAR(IBUS, MODEL, J, RDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(J), 2 for VAR(J+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no model at this switched shunt device
IERR = 3
model at this switched shunt is aaa not xxx
IERR = 4
no input VARs used in model
IERR = 5
VAR number outside of the VAR range of this
model
IERR = 6
bus not found
IERR = 7
switched shunt not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_SWSMOD_VAR_2

**Python syntax**: `ierr = change_swsmod_var_2(ibus, id, model, j, rdata)`

Use this API to change the value of a VAR of the switched shunt model of a specified switched shunt de-
vice.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CHANGE_SWSMOD_VAR_2  IBUS  ID  'MODEL'  J  RDATA
Python command syntax:
ierr = change_swsmod_var_2(ibus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_SWSMOD_VAR_2(IBUS, ID, MODEL, J, RDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*2 ID
switched shunt identifier (input; blank by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(J), 2 for VAR(J+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no model at this switched shunt device
IERR = 3
model at this switched shunt is aaa not xxx
IERR = 4
no input VARs used in model
IERR = 5
VAR number outside of the VAR range of this
model
IERR = 6
bus not found
IERR = 7
switched shunt not found
IERR = 8
prerequisite requirements for API are not met

---

## GMB_ADD_SWSHUNT_MODEL

**Python syntax**: `ierr = gmb_add_swshunt_model(ibus,model,nicn,idata,chdata,ncon,rdata)`

This API routine is obsolete. It has been replaced by the API routine  gmb_add_swshunt_model_2 .
Use this API to add a GMB switched shunt model to the specified switched shunt device. If a model already
exists at the switched shunt, it is replaced.
This API routine was first introduced in release 32.0.2.
Batch command syntax:
BAT_GMB_ADD_SWSHUNT_MODEL  IBUS  'MODEL'  NICN  IDATA  CHDATA  NCON  RDATA
IERR
Python command syntax:
ierr = gmb_add_swshunt_model(ibus,model,nicn,idata,chdata,ncon,rdata)
Fortran command syntax:
CALL GMB_ADD_SWSHUNT_MODEL(IBUS,MODEL,NICN,IDATA,CHDATA,NCON,RDATA,IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
error reading GMB model name
IERR = 2
model is not a switched shunt model
IERR = 3
# CONs specified is not the number expected
IERR = 4
# ICONs specified is not the number expected
IERR = 5
maximum number of array elements exceed-
ed
IERR = 6
switched shunt model connection tables full--
use pack switched shunt model tables func-
tion
IERR = 7
unlicensed GMB model name
IERR = 8
number of user-defined models exceeds max-
imum allowed
IERR = 9
bus not found
IERR = 10
switched shunt not found
IERR = 11
prerequisite requirements for API are not met

---

## GMB_ADD_SWSHUNT_MODEL_2

**Python syntax**: `ierr = gmb_add_swshunt_model_2(ibus,id,model,nicn,idata,chdata,ncon,rdata)`

Use this API to add a GMB switched shunt model to the specified switched shunt device. If a model already
exists at the switched shunt, it is replaced.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_GMB_ADD_SWSHUNT_MODEL_2  IBUS  ID  'MODEL'  NICN  IDATA  CHDATA  NCON
RDATA  IERR
Python command syntax:
ierr = gmb_add_swshunt_model_2(ibus,id,model,nicn,idata,chdata,ncon,rdata)
Fortran command syntax:
CALL
GMB_ADD_SWSHUNT_MODEL_2(IBUS,ID,MODEL,NICN,IDATA,CHDATA,NCON,RDATA,IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*2 ID
switched shunt identifier (input; blank by default).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
error reading GMB model name
IERR = 2
model is not a switched shunt model
IERR = 3
# CONs specified is not the number expected
IERR = 4
# ICONs specified is not the number expected
IERR = 5
maximum number of array elements exceed-
ed
IERR = 6
switched shunt model connection tables full--
use pack switched shunt model tables func-
tion
IERR = 7
unlicensed GMB model name
IERR = 8
number of user-defined models exceeds max-
imum allowed
IERR = 9
bus not found
IERR = 10
switched shunt not found
IERR = 11
prerequisite requirements for API are not met

---

## SWSMOD_PACK

**Python syntax**: `ierr = swsmod_pack()`

Use this API to remove entries that are marked as unused from the switched shunt model connection ta-
bles and the switched shunt model array allocation tables. It packs the entries remaining in these tables at
the front of the various arrays.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_SWSMOD_PACK
Python command syntax:
ierr = swsmod_pack()
Fortran command syntax:
CALL SWSMOD_PACK(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## SWSMOD_REMOVE

**Python syntax**: `ierr = swsmod_remove(ibus)`

This API routine is obsolete. It has been replaced by the API routine  swsmod_remove_2 .
Use this API to remove the switched shunt model from a specified switched shunt.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_SWSMOD_REMOVE  IBUS
Python command syntax:
ierr = swsmod_remove(ibus)
Fortran command syntax:
CALL SWSMOD_REMOVE(IBUS, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no model at this switched shunt device
IERR = 2
bus not found
IERR = 3
switched shunt not found
IERR = 4
prerequisite requirements for API are not met

---

## SWSMOD_REMOVE_2

**Python syntax**: `ierr = swsmod_remove_2(ibus,id)`

Use this API to remove the switched shunt model from a specified switched shunt.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SWSMOD_REMOVE_2  IBUS  ID
Python command syntax:
ierr = swsmod_remove_2(ibus,id)
Fortran command syntax:
CALL SWSMOD_REMOVE_2(IBUS, ID, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*2 ID
switched shunt identifier (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no model at this switched shunt device
IERR = 2
bus not found
IERR = 3
switched shunt not found
IERR = 4
prerequisite requirements for API are not met

---

## SWSMOD_STATUS

**Python syntax**: `ierr = swsmod_status(ibus, status)`

This API routine is obsolete. It has been replaced by the API routine  swsmod_status_2 .
Use this API to change the status of the switched shunt model at a specified switched shunt device.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_SWSMOD_STATUS  IBUS  STATUS
Python command syntax:
ierr = swsmod_status(ibus, status)
Fortran command syntax:
CALL SWSMOD_STATUS(IBUS, STATUS, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service.
STATUS = 1
in-service.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no model at this switched shunt device
IERR = 2
invalid STATUS value
IERR = 3
bus not found
IERR = 4
switched shunt not found
IERR = 5
prerequisite requirements for API are not met

---

## SWSMOD_STATUS_2

**Python syntax**: `ierr = swsmod_status_2(ibus, id, status)`

Use this API to change the status of the switched shunt model at a specified switched shunt device.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SWSMOD_STATUS_2  IBUS  ID  STATUS
Python command syntax:
ierr = swsmod_status_2(ibus, id, status)
Fortran command syntax:
CALL SWSMOD_STATUS_2(IBUS, ID, STATUS, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*2 ID
switched shunt identifier (input; blank by default).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service.
STATUS = 1
in-service.
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no model at this switched shunt device
IERR = 2
invalid STATUS value
IERR = 3
bus not found
IERR = 4
switched shunt not found
IERR = 5
prerequisite requirements for API are not met

---

## SWSMOD_UNCONNECTED

**Python syntax**: `ierr = swsmod_unconnected(opt)`

Use this API to list or remove from dynamics working memory those switched shunt models that are as-
signed to switched shunt that are not present in the current power flow working case (unconnected).
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_SWSMOD_UNCONNECTED  OPT
Python command syntax:
ierr = swsmod_unconnected(opt)
Fortran command syntax:
CALL SWSMOD_UNCONNECTED(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list unconnected switched shunt models
OPT = 1
remove unconnected switched shunt models
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## SWSMOD_USER

**Python syntax**: `ierr = swsmod_user(opt)`

Use this API to list user-written switched shunt model definitions or to remove user-written switched shunt
model definitions that are not assigned to any switched shunt devices (unused) from the user model defin-
ition tables.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_SWSMOD_USER  OPT
Python command syntax:
ierr = swsmod_user(opt)
Fortran command syntax:
CALL SWSMOD_USER(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list user-written switched shunt model defini-
tions
OPT = 1
remove unused user-written switched shunt
model definitions
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## ADD_INDMAC_MODEL

**Python syntax**: `ierr = add_indmac_model(ibus, id, name, nicn, idata, chdata, ncon, rdata)`

8.11. Induction Machine Models
Use this API to add an induction machine model to a specified machine. If a model of the designated type
already exists at the machine, it is replaced.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_ADD_INDMAC_MODEL  IBUS  'ID'  'NAME'  NICN  IDATA  CHDATA  NCON  RDATA
Python command syntax:
ierr = add_indmac_model(ibus, id, name, nicn, idata, chdata, ncon, rdata)
Fortran command syntax:
CALL ADD_INDMAC_MODEL(IBUS, ID, NAME, NICN, IDATA, CHDATA, NCON, RDATA,
IERR)
Where:
Integer IBUS
induction machine bus number (input; no default allowed).
Character*2 ID
induction machine identifier (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
Induction machine model connection tables
full--use pack induction machine model ta-
bles function
IERR = 2
Induction machine model tables are corrupt
IERR = 3
unknown model NAME
IERR = 4
model is not an induction machine model
IERR = 5
# CONs specified is not the number expected
IERR = 6
# ICONs specified is not the number expected
IERR = 7
maximum number of array elements exceed-
ed
IERR = 8
bus not found
IERR = 9
machine not found
IERR = 10
prerequisite requirements for API are not met

---

## CHANGE_IMMOD_CHRICN

**Python syntax**: `ierr = change_immod_chricn(ibus, id, name, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of an induction
machine model at a specified machine. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_IMMOD_CHRICN  IBUS  'ID'  'NAME'  J  'CHDATA'
Python command syntax:
ierr = change_immod_chricn(ibus, id, name, j, chdata)
Fortran command syntax:
CALL CHANGE_IMMOD_CHRICN(IBUS, ID, NAME, J, CHDATA, IERR)
Where:
Integer IBUS
induction machine bus number (input; no default allowed).
Character*2 ID
induction machine identifier (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
No model at this induction machine
IERR = 3
model at this machine is aaa not NAME
IERR = 4
no input ICONs used in model NAME
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
machine not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_IMMOD_CON

**Python syntax**: `ierr = change_immod_con(ibus, id, name, j, rdata)`

Use this API to change the value of a CON of a designated induction machine model at a specified ma-
chine.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_IMMOD_CON  IBUS  'ID'  'NAME'  J  RDATA
Python command syntax:
ierr = change_immod_con(ibus, id, name, j, rdata)
Fortran command syntax:
CALL CHANGE_IMMOD_CON(IBUS, ID, NAME, J, RDATA, IERR)
Where:
Integer IBUS
induction machine bus number (input; no default allowed).
Character*2 ID
induction machine identifier (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
No model at this induction machine
IERR = 3
model at this machine is aaa not NAME
IERR = 4
no input ICONs used in model NAME
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
machine not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_IMMOD_ICON

**Python syntax**: `ierr = change_immod_icon(ibus, id, name, j, idata)`

Use this API to change the value of an integer ICON of a designated induction machine model at a specified
machine. The corresponding character CHRICN is set to '$$'.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_IMMOD_ICON  IBUS  'ID'  'NAME'  J  IDATA
Python command syntax:
ierr = change_immod_icon(ibus, id, name, j, idata)
Fortran command syntax:
CALL CHANGE_IMMOD_ICON(IBUS, ID, NAME, J, IDATA, IERR)
Where:
Integer IBUS
induction machine bus number (input; no default allowed).
Character*2 ID
induction machine identifier (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Integer IDATA
new integer ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
No model at this induction machine
IERR = 3
model at this machine is aaa not NAME
IERR = 4
no input CONs used in model NAME
IERR = 5
CON number outside of the CON range of this
model
IERR = 6
bus not found
IERR = 7
machine not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_IMMOD_VAR

**Python syntax**: `ierr = change_immod_var(ibus, id, name, j, rdata)`

Use this API to change the value of a VAR of a designated induction machine model at a specified machine.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_IMMOD_VAR  IBUS  'ID'  'NAME'  J  RDATA
Python command syntax:
ierr = change_immod_var(ibus, id, name, j, rdata)
Fortran command syntax:
CALL CHANGE_IMMOD_VAR(IBUS, ID, NAME, J, RDATA, IERR)
Where:
Integer IBUS
induction machine bus number (input; no default allowed).
Character*2 ID
induction machine identifier (input; blank by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(J), 2 for VAR(J+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model NAME
IERR = 2
No model at this induction machine
IERR = 3
model at this machine is aaa not NAME
IERR = 4
no input VARs used in model NAME
IERR = 5
VAR number outside of the VAR range of this
model
IERR = 6
bus not found
IERR = 7
machine not found
IERR = 8
prerequisite requirements for API are not met

---

## IMMOD_PACK

**Python syntax**: `ierr = immod_pack()`

Use this API to remove entries that are marked as unused from the induction machine model contables. It
packs the entries remaining in these tables at the front of the various arrays.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_IMMOD_PACK
Python command syntax:
ierr = immod_pack()
Fortran command syntax:
CALL IMMOD_PACK(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## IMMOD_REMOVE

**Python syntax**: `ierr = immod_remove(ibus, id)`

Use this API to remove an induction machine model of a designated type from a specified machine.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_IMMOD_REMOVE  IBUS  'ID'
Python command syntax:
ierr = immod_remove(ibus, id)
Fortran command syntax:
CALL IMMOD_REMOVE(IBUS, ID, IERR)
Where:
Integer IBUS
induction machine bus number (input; no default allowed).
Character*2 ID
induction machine identifier (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no induction machine model at this machine
IERR = 2
bus not found
IERR = 3
machine not found
IERR = 4
prerequisite requirements for API are not met

---

## IMMOD_STATUS

**Python syntax**: `ierr = immod_status(ibus, id, status)`

Use this API to change the status of an induction machine model at a specified machine.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_IMMOD_STATUS  IBUS  'ID'  STATUS
Python command syntax:
ierr = immod_status(ibus, id, status)
Fortran command syntax:
CALL IMMOD_STATUS(IBUS, ID, STATUS, IERR)
Where:
Integer IBUS
induction machine bus number (input; no default allowed).
Character*2 ID
induction machine identifier (input; blank by default).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no induction machine model at this machine
IERR = 2
invalid STATUS value
IERR = 3
bus not found
IERR = 4
machine not found
IERR = 5
prerequisite requirements for API are not met

---

## IMMOD_UNCONNECTED

**Python syntax**: `ierr = immod_unconnected(opt)`

Use this API to list or remove from dynamics working memory those induction machine models that are as-
signed to machines that are not present in the current power flow working case (unconnected).
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_IMMOD_UNCONNECTED  OPT
Python command syntax:
ierr = immod_unconnected(opt)
Fortran command syntax:
CALL IMMOD_UNCONNECTED(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list unconnected induction machine models
OPT = 1
remove unconnected induction machine
models
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## IMMOD_USER

**Python syntax**: `ierr = immod_user(opt)`

Use this API to list user-written induction machine model definitions or to remove user-written induction
machine model definitions that are not assigned to any machines (unused) from the user model definition
tables.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_IMMOD_USER  OPT
Python command syntax:
ierr = immod_user(opt)
Fortran command syntax:
CALL IMMOD_USER(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list user-written induction machine model de-
finitions
OPT = 1
remove unused user-written induction ma-
chine model definitions
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## ADD_CCT2DCO_MODEL

**Python syntax**: `ierr = add_cct2dco_model(dc, model, nicn, idata, chdata, ncon, rdata)`

8.12. CCT Models
Use this API to add an "other" type model attached to a 2-terminal dc line. If another model exists, it is re-
placed.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_ADD_CCT2DCO_MODEL  DC  'MODEL'  NICN  IDATA  CHDATA  NCON  RDATA
Python command syntax:
ierr = add_cct2dco_model(dc, model, nicn, idata, chdata, ncon, rdata)
Fortran command syntax:
CALL ADD_CCT2DCO_MODEL(DC, MODEL, NICN, IDATA, CHDATA, NCON, RDATA, IERR)
Where:
Character*12 DC
quoted name of the two-terminal dc line for which model data is to
be changed (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
model is not a 2-terminal dc line "other" type
model
IERR = 3
# CONs specified is not the number expected
IERR = 4
# ICONs specified is not the number expected
IERR = 5
maximum number of array elements exceed-
ed
IERR = 6
CCT model connection tables full-use pack
CCT model tables function
IERR = 7
dc line not found
IERR = 8
prerequisite requirements for API are not met

---

## ADD_CCT2WTD_MODEL

**Python syntax**: `ierr = add_cct2wtd_model(ibus,jbus,id,model,nicn,idata,chdata,ncon,rdata)`

Use this API to add a 2-winding transformer device model to the specified 2-winding transformer. If a mod-
el already exists at the 2-winding transformer, it is replaced.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_ADD_CCT2WTD_MODEL  IBUS  JBUS  'ID'  'MODEL'  NICN  IDATA  CHDATA
NCON  RDATA
Python command syntax:
ierr = add_cct2wtd_model(ibus,jbus,id,model,nicn,idata,chdata,ncon,rdata)
Fortran command syntax:
CALL ADD_CCT2WTD_MODEL(IBUS, JBUS, ID, MODEL, NICN, IDATA, CHDATA, NCON,
RDATA, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
model is not a 2-winding transformer device
model
IERR = 3
# CONs specified is not the number expected
IERR = 4
# ICONs specified is not the number expected
IERR = 5
maximum number of array elements exceed-
ed
IERR = 6
CCT model connection tables full-use pack
CCT model tables function
IERR = 7
branch is not a transformer
IERR = 8
bus not found
IERR = 9
2-winding transformer not found
IERR = 10
prerequisite requirements for API are not met

---

## ADD_CCT3WTD_MODEL

**Python syntax**: `ierr = add_cct3wtd_model(ibus, jbus, kbus, id, model, nicn, idata, chdata,`

Use this API to add a 3-winding transformer device model to the specified 3-winding transformer. If a mod-
el already exists at the 3-winding transformer, it is replaced.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_ADD_CCT3WTD_MODEL  IBUS JBUS KBUS ID MODEL NICN IDATA CHDATA NCON
RDATA
Python command syntax:
ierr = add_cct3wtd_model(ibus, jbus, kbus, id, model, nicn, idata, chdata,
ncon, rdata)
Fortran command syntax:
CALL ADD_CCT3WTD_MODEL(IBUS, JBUS, KBUS, ID, MODEL, NICN, IDATA, CHDATA,
NCON, RDATA, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Integer KBUS
third bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
model is not a 3-winding transformer device
model
IERR = 3
# CONs specified is not the number expected
IERR = 4
# ICONs specified is not the number expected
IERR = 5
maximum number of array elements exceed-
ed
IERR = 6
CCT model connection tables full-use pack
CCT model tables function
IERR = 7
branch is not a transformer
IERR = 8
bus not found
IERR = 9
3-winding transformer not found
IERR = 10
prerequisite requirements for API are not met

---

## ADD_CCTBRND_MODEL

**Python syntax**: `ierr = add_cctbrnd_model(ibus,jbus,id,model,nicn,idata,chdata,ncon,rdata)`

Use this API to add a branch device model to the specified branch. If a model already exists at the branch, it
is replaced.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_ADD_CCTBRND_MODEL  IBUS  JBUS  'ID'  'MODEL'  NICN  IDATA  CHDATA
NCON  RDATA
Python command syntax:
ierr = add_cctbrnd_model(ibus,jbus,id,model,nicn,idata,chdata,ncon,rdata)
Fortran command syntax:
CALL ADD_CCTBRND_MODEL(IBUS, JBUS, ID, MODEL, NICN, IDATA, CHDATA, NCON,
RDATA, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
model is not a branch device model
IERR = 3
# CONs specified is not the number expected
IERR = 4
# ICONs specified is not the number expected
IERR = 5
maximum number of array elements exceed-
ed
IERR = 6
CCT model connection tables full-use pack
CCT model tables function
IERR = 7
branch is a transformer
IERR = 8
bus not found
IERR = 9
branch not found
IERR = 10
prerequisite requirements for API are not met

---

## ADD_CCTBRNO_MODEL

**Python syntax**: `ierr = add_cctbrno_model(ibus, jbus, id, model, nicn, idata, chdata, ncon,`

Use this API to add a branch "other" model to the specified branch. If a model already exists at the branch,
it is replaced.
This API routine was first introduced in release 33.6.0.
Batch command syntax:
BAT_ADD_CCTBRNO_MODEL  IBUS JBUS ID MODEL NICN IDATA(1)..IDATA(NICN)
CHDATA(1)..CHDATA(NICN) NCON RDATA(1)..RDATA(NCON)
Python command syntax:
ierr = add_cctbrno_model(ibus, jbus, id, model, nicn, idata, chdata, ncon,
rdata)
Fortran command syntax:
CALL ADD_CCTBRNO_MODEL(IBUS, JBUS, ID, MODEL, NICN, IDATA, CHDATA, NCON,
RDATA, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
model is not a branch device model
IERR = 3
# CONs specified is not the number expected
IERR = 4
# ICONs specified is not the number expected
IERR = 5
maximum number of array elements exceed-
ed
IERR = 6
CCT model connection tables full-use pack
CCT model tables function
IERR = 7
branch is a transformer
IERR = 8
bus not found
IERR = 9
branch not found
IERR = 10
prerequisite requirements for API are not met

---

## ADD_CCTBUSO_MODEL

**Python syntax**: `ierr = add_cctbuso_model(ibus, model, nicn, idata, chdata, ncon, rdata)`

Use this API to add an "other" type model attached to a bus. If another model exists, it is replaced.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_ADD_CCTBUSO_MODEL  IBUS  'MODEL'  NICN  IDATA  CHDATA  NCON  RDATA
Python command syntax:
ierr = add_cctbuso_model(ibus, model, nicn, idata, chdata, ncon, rdata)
Fortran command syntax:
CALL ADD_CCTBUSO_MODEL(IBUS, MODEL, NICN, IDATA, CHDATA, NCON, RDATA,
IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
model is not a bus "other" type model
IERR = 3
# CONs specified is not the number expected
IERR = 4
# ICONs specified is not the number expected
IERR = 5
maximum number of array elements exceed-
ed
IERR = 6
CCT model connection tables full-use pack
CCT model tables function
IERR = 7
bus not found
IERR = 8
prerequisite requirements for API are not met

---

## ADD_CCTMCNO_MODEL

**Python syntax**: `ierr = add_cctmcno_model(ibus, id, model, nicn, idata, chdata, ncon,`

Use this API to add a machine other model to the specified machine. If another model exists, it is replaced.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_ADD_CCTMCNO_MODEL  IBUS  'ID'  'MODEL'  NICN  IDATA  CHDATA  NCON
RDATA
Python command syntax:
ierr = add_cctmcno_model(ibus, id, model, nicn, idata, chdata, ncon,
rdata)
Fortran command syntax:
CALL ADD_CCTMCNO_MODEL(IBUS, ID, MODEL, NICN, IDATA, CHDATA, NCON, RDATA,
IERR)
Where:
Integer IBUS
machine bus number (input; no default allowed).
Character*2 ID
machine identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
model is not a machine protection model
IERR = 3
# CONs specified is not the number expected
IERR = 4
# ICONs specified is not the number expected
IERR = 5
maximum number of array elements exceed-
ed
IERR = 6
CCT model connection tables full-use pack
CCT model tables function
IERR = 7
bus not found
IERR = 8
machine not found
IERR = 9
prerequisite requirements for API are not met

---

## ADD_CCTMCNP_MODEL

**Python syntax**: `ierr = add_cctmcnp_model(ibus, id, model, nicn, idata, chdata, ncon,`

Use this API to add a machine protection model to the specified machine. If another model exists, it is re-
placed.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_ADD_CCTMCNP_MODEL  IBUS  'ID'  'MODEL'  NICN  IDATA  CHDATA  NCON
RDATA
Python command syntax:
ierr = add_cctmcnp_model(ibus, id, model, nicn, idata, chdata, ncon,
rdata)
Fortran command syntax:
CALL ADD_CCTMCNP_MODEL(IBUS, ID, MODEL, NICN, IDATA, CHDATA, NCON, RDATA,
IERR)
Where:
Integer IBUS
machine bus number (input; no default allowed).
Character*2 ID
machine identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
model is not a machine protection model
IERR = 3
# CONs specified is not the number expected
IERR = 4
# ICONs specified is not the number expected
IERR = 5
maximum number of array elements exceed-
ed
IERR = 6
CCT model connection tables full-use pack
CCT model tables function
IERR = 7
bus not found
IERR = 8
machine not found
IERR = 9
prerequisite requirements for API are not met

---

## ADD_CCTMSCO_MODEL

**Python syntax**: `ierr = add_cctmsco_model(model, mins,  nicn, idata, chdata, ncon, rdata)`

Use this API to add a miscellaneous "other" type model with the specified model instance. If another model
exists with the same model instance, it is replaced.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_ADD_CCTMSCO_MODEL  'MODEL'  MINS NICN  IDATA  CHDATA  NCON  RDATA
Python command syntax:
ierr = add_cctmsco_model(model, mins,  nicn, idata, chdata, ncon, rdata)
Fortran command syntax:
CALL ADD_CCTMSCO_MODEL(MODEL, MINS, NICN, IDATA, CHDATA, NCON, RDATA,
IERR)
Where:
Character*16 MODEL
model name (input; no default allowed).
Integer MINS
model instance (>0) (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
model is not a bus "other" type model
IERR = 3
# CONs specified is not the number expected
IERR = 4
# ICONs specified is not the number expected
IERR = 5
maximum number of array elements exceed-
ed
IERR = 6
CCT model connection tables full-use pack
CCT model tables function
IERR = 7
invalid model instance
IERR = 8
prerequisite requirements for API are not met

---

## ADD_CCTSWSO_MODEL

**Python syntax**: `ierr = add_cctswso_model(ibus, model, nicn, idata, chdata, ncon, rdata)`

This API routine is obsolete. It has been replaced by the API routine  add_cctswso_model_2 .
Use this API to add a switched shunt "other" model to the specified bus. If a model already exists at the bus,
it is replaced.
This API routine was first introduced in release 33.8.0.
Batch command syntax:
BAT_ADD_CCTSWSO_MODEL  IBUS MODEL NICN IDATA(1)..IDATA(NICN)
CHDATA(1)..CHDATA(NICN) NCON RDATA(1)..RDATA(NCON)
Python command syntax:
ierr = add_cctswso_model(ibus, model, nicn, idata, chdata, ncon, rdata)
Fortran command syntax:
CALL ADD_CCTSWSO_MODEL(IBUS, MODEL, NICN, IDATA, CHDATA, NCON, RDATA,
IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
model is not a switched shunt other model
IERR = 3
# CONs specified is not the number expected
IERR = 4
# ICONs specified is not the number expected
IERR = 5
maximum number of array elements exceed-
ed
IERR = 6
CCT model connection tables full-use pack
CCT model tables function
IERR = 7
bus not found
IERR = 8
switched shunt not found
IERR = 9
prerequisite requirements for API are not met

---

## ADD_CCTSWSO_MODEL_2

**Python syntax**: `ierr = add_cctswso_model_2(ibus, id, model, nicn, idata, chdata, ncon,`

Use this API to add a switched shunt "other" model to the specified bus. If a model already exists at the bus,
it is replaced.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_ADD_CCTSWSO_MODEL_2  IBUS ID MODEL NICN IDATA(1)..IDATA(NICN)
CHDATA(1)..CHDATA(NICN) NCON RDATA(1)..RDATA(NCON)
Python command syntax:
ierr = add_cctswso_model_2(ibus, id, model, nicn, idata, chdata, ncon,
rdata)
Fortran command syntax:
CALL ADD_CCTSWSO_MODEL_2(IBUS, ID, MODEL, NICN, IDATA, CHDATA, NCON,
RDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*2 ID
switched shunt identifier (input; blank by default).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
model is not a switched shunt other model
IERR = 3
# CONs specified is not the number expected
IERR = 4
# ICONs specified is not the number expected
IERR = 5
maximum number of array elements exceed-
ed
IERR = 6
CCT model connection tables full-use pack
CCT model tables function
IERR = 7
bus not found
IERR = 8
switched shunt not found
IERR = 9
prerequisite requirements for API are not met

---

## CCT2DCOMOD_REMOVE

**Python syntax**: `ierr = cct2dcomod_remove(dc, model)`

Use this API to remove an "other" type model attached to a 2-terminal dc line.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCT2DCOMOD_REMOVE  DC  MODEL
Python command syntax:
ierr = cct2dcomod_remove(dc, model)
Fortran command syntax:
CALL CCT2DCOMOD_REMOVE(DC, MODEL, IERR)
Where:
Character*12 DC
quoted name of the two-terminal dc line for which model data is to
be changed (input; no default allowed).
Character*16 MODEL
name of the model to be removed (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no "other" model at this dc line
IERR = 2
dc line not found
IERR = 3
prerequisite requirements for API are not met

---

## CCT2DCOMOD_STATUS

**Python syntax**: `ierr = cct2dcomod_status(dc, model, status)`

Use this API to change status of an "other" type model attached to a 2-terminal dc line.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCT2DCOMOD_STATUS  DC  MODEL  STATUS
Python command syntax:
ierr = cct2dcomod_status(dc, model, status)
Fortran command syntax:
CALL CCT2DCOMOD_STATUS(DC, MODEL, STATUS, IERR)
Where:
Character*12 DC
quoted name of the two-terminal dc line for which model data is to
be changed (input; no default allowed).
Character*16 MODEL
name of the model whose status is to be changed (input; no default
allowed).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no "other" model at this dc line
IERR = 2
invalid STATUS value
IERR = 3
dc line not found
IERR = 4
prerequisite requirements for API are not met

---

## CCT2DCO_LIST

**Python syntax**: `ierr = cct2dco_list(sid, all, status)`

Use this API to list "other" type models attached to 2-terminal dc lines.
This API routine was first introduced in release 33.12.0 and 34.1.0.
Batch command syntax:
BAT_CCT2DCO_LIST SID ALL STATUS
Python command syntax:
ierr = cct2dco_list(sid, all, status)
Fortran command syntax:
CALL CCT2DCO_LIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0 to
11. Subsystem SID must have been previously defined (0 by default).
(input).
Integer ALL
all buses or specified subsystem flag (1 by default) (input).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS
active/bypassed flag (input; 0 by default).
STATUS = 0
active and bypassed models
STATUS = 1
active models only
STATUS = 2
bypassed models only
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## CCT2WTDMOD_REMOVE

**Python syntax**: `ierr = cct2wtdmod_remove(ibus, jbus, id)`

Use this API to remove a 2-winding transformer device model attached to the specified 2-winding trans-
former.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCT2WTDMOD_REMOVE   IBUS  JBUS  'ID'
Python command syntax:
ierr = cct2wtdmod_remove(ibus, jbus, id)
Fortran command syntax:
CALL CCT2WTDMOD_REMOVE(IBUS, JBUS, ID, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no 2-winding transformer device model on
this branch
IERR = 2
bus not found
IERR = 3
2-winding transformer not found
IERR = 4
prerequisite requirements for API are not met

---

## CCT2WTDMOD_STATUS

**Python syntax**: `ierr = cct2wtdmod_status(ibus, jbus, id, status)`

Use this API to change the status of a 2-winding transformer device model attached to the specified 2-
winding transformer.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCT2WTDMOD_STATUS   IBUS  JBUS  'ID'  STATUS
Python command syntax:
ierr = cct2wtdmod_status(ibus, jbus, id, status)
Fortran command syntax:
CALL CCT2WTDMOD_STATUS(IBUS, JBUS, ID, STATUS, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no 2-winding transformer device model on
this branch
IERR = 2
invalid STATUS value
IERR = 3
bus not found
IERR = 4
2-winding transformer not found
IERR = 5
prerequisite requirements for API are not met

---

## CCT2WTD_LIST

**Python syntax**: `ierr = cct2wtd_list(sid, all, status)`

Use this API to list "other" type models attached to 2-winding transformers.
This API routine was first introduced in release 33.12.0 and 34.1.0.
Batch command syntax:
BAT_CCT2WTD_LIST SID ALL STATUS
Python command syntax:
ierr = cct2wtd_list(sid, all, status)
Fortran command syntax:
CALL CCT2WTD_LIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0 to
11. Subsystem SID must have been previously defined (0 by default).
(input).
Integer ALL
all buses or specified subsystem flag (1 by default) (input).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS
active/bypassed flag (input; 0 by default).
STATUS = 0
active and bypassed models
STATUS = 1
active models only
STATUS = 2
bypassed models only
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## CCT3WTDMOD_REMOVE

**Python syntax**: `ierr = cct3wtdmod_remove(ibus, jbus, kbus, id)`

Use this API to remove a 3-winding transformer device model attached to the specified 3-winding trans-
former.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCT3WTDMOD_REMOVE  IBUS  JBUS  KBUS 'ID'
Python command syntax:
ierr = cct3wtdmod_remove(ibus, jbus, kbus, id)
Fortran command syntax:
CALL CCT3WTDMOD_REMOVE(IBUS, JBUS, KBUS, ID, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Integer KBUS
third bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no 3-winding transformer device model on
this branch
IERR = 2
bus not found
IERR = 3
3-winding transformer not found
IERR = 4
prerequisite requirements for API are not met

---

## CCT3WTDMOD_STATUS

**Python syntax**: `ierr = cct3wtdmod_status(ibus, jbus, kbus, id, status)`

Use this API to change the status of a 3-winding transformer device model attached to the specified 3-
winding transformer.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCT3WTDMOD_STATUS  IBUS  JBUS  KBUS 'ID'  STATUS
Python command syntax:
ierr = cct3wtdmod_status(ibus, jbus, kbus, id, status)
Fortran command syntax:
CALL CCT3WTDMOD_STATUS(IBUS, JBUS, KBUS, ID, STATUS, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Integer KBUS
third bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no 3-winding transformer device model on
this branch
IERR = 2
invalid STATUS value
IERR = 3
bus not found
IERR = 4
3-winding transformer not found
IERR = 5
prerequisite requirements for API are not met

---

## CCT3WTD_LIST

**Python syntax**: `ierr = cct3wtd_list(sid, all, status)`

Use this API to list "other" type models attached to 3-winding transformers.
This API routine was first introduced in release 33.12.0 and 34.1.0.
Batch command syntax:
BAT_CCT3WTD_LIST SID ALL STATUS
Python command syntax:
ierr = cct3wtd_list(sid, all, status)
Fortran command syntax:
CALL CCT3WTD_LIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0 to
11. Subsystem SID must have been previously defined (0 by default).
(input).
Integer ALL
all buses or specified subsystem flag (1 by default) (input).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS
active/bypassed flag (input; 0 by default).
STATUS = 0
active and bypassed models
STATUS = 1
active models only
STATUS = 2
bypassed models only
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## CCTBRNDMOD_REMOVE

**Python syntax**: `ierr = cctbrndmod_remove(ibus, jbus, id)`

Use this API to remove a branch device model attached to the specified branch.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCTBRNMOD_REMOVE  IBUS JBUS ID
Python command syntax:
ierr = cctbrndmod_remove(ibus, jbus, id)
Fortran command syntax:
CALL CCTBRNDMOD_REMOVE(IBUS, JBUS, ID, IERR)
Where:
Integer IBUS
from bus number (input; Not Allowed).
Integer JBUS
to bus number (input; Not Allowed).
Character*2 ID
circuit identifier (input; Not Allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no branch device model on the branch
IERR = 2
bus not found
IERR = 3
branch not found
IERR = 4
prerequisite requirements for API are not met

---

## CCTBRNDMOD_STATUS

**Python syntax**: `ierr = cctbrndmod_status(ibus, jbus, id, status)`

Use this API to change the status of a branch device model attached to the specified branch.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCTBRNDMOD_STATUS  IBUS  JBUS  'ID'  STATUS
Python command syntax:
ierr = cctbrndmod_status(ibus, jbus, id, status)
Fortran command syntax:
CALL CCTBRNDMOD_STATUS(IBUS, JBUS, ID, STATUS, IERR)
Where:
Integer IBUS
from bus number (input).
Integer JBUS
to bus number (input; Not Allowed).
Character*2 ID
circuit identifier (input).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no branch device model on this branch
IERR = 2
invalid STATUS value
IERR = 3
bus not found
IERR = 4
branch not found
IERR = 5
prerequisite requirements for API are not met

---

## CCTBRND_LIST

**Python syntax**: `ierr = cctbrnd_list(sid, all, status)`

Use this API to list device type models attached to branches.
This API routine was first introduced in release 33.12.0 and 34.1.0.
Batch command syntax:
BAT_CCTBRND_LIST SID ALL STATUS
Python command syntax:
ierr = cctbrnd_list(sid, all, status)
Fortran command syntax:
CALL CCTBRND_LIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0 to
11. Subsystem SID must have been previously defined (0 by default).
(input).
Integer ALL
all buses or specified subsystem flag (1 by default) (input).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS
active/bypassed flag (input; 0 by default).
STATUS = 0
active and bypassed models
STATUS = 1
active models only
STATUS = 2
bypassed models only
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## CCTBRNOMOD_REMOVE

**Python syntax**: `ierr = cctbrnomod_remove(ibus, jbus, id, model)`

Use this API to remove a branch "other" model attached to the specified branch.
This API routine was first introduced in release 33.6.0.
Batch command syntax:
BAT_CCTBRNOMOD_REMOVE  IBUS JBUS ID MODEL
Python command syntax:
ierr = cctbrnomod_remove(ibus, jbus, id, model)
Fortran command syntax:
CALL CCTBRNOMOD_REMOVE(IBUS, JBUS, ID, MODEL, IERR)
Where:
Integer IBUS
from bus number (input; Not Allowed).
Integer JBUS
to bus number (input; Not Allowed).
Character*2 ID
circuit identifier (input; Not Allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no branch other model on the branch
IERR = 2
bus not found
IERR = 3
branch not found
IERR = 4
prerequisite requirements for API are not met

---

## CCTBRNOMOD_STATUS

**Python syntax**: `ierr = cctbrnomod_status(ibus, jbus, id, model, status)`

Use this API to change the status of a branch "other" model attached to the specified branch.
This API routine was first introduced in release 33.6.0.
Batch command syntax:
BAT_CCTBRNOMOD_STATUS  IBUS JBUS ID MODEL STATUS
Python command syntax:
ierr = cctbrnomod_status(ibus, jbus, id, model, status)
Fortran command syntax:
CALL CCTBRNOMOD_STATUS(IBUS, JBUS, ID, MODEL, STATUS, IERR)
Where:
Integer IBUS
from bus number (input).
Integer JBUS
to bus number (input; Not Allowed).
Character*2 ID
circuit identifier (input).
Character*16 MODEL
model name (input; no default allowed).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no branch other model on this branch
IERR = 2
invalid STATUS value
IERR = 3
bus not found
IERR = 4
branch not found
IERR = 5
prerequisite requirements for API are not met

---

## CCTBRNO_LIST

**Python syntax**: `ierr = cctbrno_list(sid, all, status)`

Use this API to list "other" type models attached to branches.
This API routine was first introduced in release 33.12.0 and 34.1.0.
Batch command syntax:
BAT_CCTBRNO_LIST SID ALL STATUS
Python command syntax:
ierr = cctbrno_list(sid, all, status)
Fortran command syntax:
CALL CCTBRNO_LIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0 to
11. Subsystem SID must have been previously defined (0 by default).
(input).
Integer ALL
all buses or specified subsystem flag (1 by default) (input).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS
active/bypassed flag (input; 0 by default).
STATUS = 0
active and bypassed models
STATUS = 1
active models only
STATUS = 2
bypassed models only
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## CCTBUSOMOD_REMOVE

**Python syntax**: `ierr = cctbusomod_remove(ibus, model)`

Use this API to remove an "other" type model attached to a bus.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCTBUSOMOD_REMOVE  IBUS  MODEL
Python command syntax:
ierr = cctbusomod_remove(ibus, model)
Fortran command syntax:
CALL CCTBUSOMOD_REMOVE(IBUS, MODEL, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*16 MODEL
name of the model to be removed (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no bus other model
IERR = 2
bus not found
IERR = 3
prerequisite requirements for API are not met

---

## CCTBUSOMOD_STATUS

**Python syntax**: `ierr = cctbusomod_status(ibus, model, status)`

Use this API to change status of an "other" type model attached to a bus.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCTBUSOMOD_STATUS  IBUS  MODEL  STATUS
Python command syntax:
ierr = cctbusomod_status(ibus, model, status)
Fortran command syntax:
CALL CCTBUSOMOD_STATUS(IBUS, MODEL, STATUS, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*16 MODEL
name of the model whose status is to be changed (input; no default
allowed).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no bus other model at this bus
IERR = 2
invalid STATUS value
IERR = 3
bus not found
IERR = 4
prerequisite requirements for API are not met

---

## CCTBUSO_LIST

**Python syntax**: `ierr = cctbuso_list(sid, all, status)`

Use this API to list "other" type models attached to buses.
This API routine was first introduced in release 33.12.0 and 34.1.0.
Batch command syntax:
BAT_CCTBUSO_LIST SID ALL STATUS
Python command syntax:
ierr = cctbuso_list(sid, all, status)
Fortran command syntax:
CALL CCTBUSO_LIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0 to
11. Subsystem SID must have been previously defined (0 by default).
(input).
Integer ALL
all buses or specified subsystem flag (1 by default) (input).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS
active/bypassed flag (input; 0 by default).
STATUS = 0
active and bypassed models
STATUS = 1
active models only
STATUS = 2
bypassed models only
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## CCTMCNOMOD_REMOVE

**Python syntax**: `ierr = cctmcnomod_remove(ibus, id, model)`

Use this API to remove a machine "other" model attached to the specified machine.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCTMCNOMOD_REMOVE  IBUS  'ID'  'MODEL'
Python command syntax:
ierr = cctmcnomod_remove(ibus, id, model)
Fortran command syntax:
CALL CCTMCNOMOD_REMOVE(IBUS, ID, MODEL, IERR)
Where:
Integer IBUS
machine bus number (input; no default allowed).
Character*2 ID
machine identifier (input; no default allowed).
Character*16 MODEL
name of the model to be removed (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no machine protection model at this machine
IERR = 2
bus not found
IERR = 3
machine not found
IERR = 4
prerequisite requirements for API are not met

---

## CCTMCNOMOD_STATUS

**Python syntax**: `ierr = cctmcnomod_status(ibus, id, model, status)`

Use this API to change status of a machine "other" model attached to the specified machine.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCTMCNOMOD_STATUS  IBUS  'ID'  MODEL  STATUS
Python command syntax:
ierr = cctmcnomod_status(ibus, id, model, status)
Fortran command syntax:
CALL CCTMCNOMOD_STATUS(IBUS, ID, MODEL, STATUS, IERR)
Where:
Integer IBUS
machine bus number (input; no default allowed).
Character*2 ID
machine identifier (input; no default allowed).
Character*16 MODEL
name of the model whose status is to be changed (input; no default
allowed).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no machine other model at this machine
IERR = 2
invalid STATUS value
IERR = 3
bus not found
IERR = 4
machine not found
IERR = 5
prerequisite requirements for API are not met

---

## CCTMCNO_LIST

**Python syntax**: `ierr = cctmcno_list(sid, all, status)`

Use this API to list "other" type models attached to machines.
This API routine was first introduced in release 33.12.0 and 34.1.0.
Batch command syntax:
BAT_CCTMCNO_LIST SID ALL STATUS
Python command syntax:
ierr = cctmcno_list(sid, all, status)
Fortran command syntax:
CALL CCTMCNO_LIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0 to
11. Subsystem SID must have been previously defined (0 by default).
(input).
Integer ALL
all buses or specified subsystem flag (1 by default) (input).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS
active/bypassed flag (input; 0 by default).
STATUS = 0
active and bypassed models
STATUS = 1
active models only
STATUS = 2
bypassed models only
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## CCTMCNPMOD_REMOVE

**Python syntax**: `ierr = cctmcnpmod_remove(ibus, id, model)`

Use this API to remove a machine protection model attached to the specified machine.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCTMCNPMOD_REMOVE  IBUS  'ID'  'MODEL'
Python command syntax:
ierr = cctmcnpmod_remove(ibus, id, model)
Fortran command syntax:
CALL CCTMCNPMOD_REMOVE(IBUS, ID, MODEL, IERR)
Where:
Integer IBUS
machine bus number (input; no default allowed).
Character*2 ID
machine identifier (input; no default allowed).
Character*16 MODEL
name of the model to be removed (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no machine protection model at this machine
IERR = 2
bus not found
IERR = 3
machine not found
IERR = 4
prerequisite requirements for API are not met

---

## CCTMCNPMOD_STATUS

**Python syntax**: `ierr = cctmcnpmod_status(ibus, id, model, status)`

Use this API to change status of a machine protection model attached to the specified machine.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCTMCNPMOD_STATUS  IBUS  'ID'  MODEL  STATUS
Python command syntax:
ierr = cctmcnpmod_status(ibus, id, model, status)
Fortran command syntax:
CALL CCTMCNPMOD_STATUS(IBUS, ID, MODEL, STATUS, IERR)
Where:
Integer IBUS
machine bus number (input; no default allowed).
Character*2 ID
machine identifier (input; no default allowed).
Character*16 MODEL
name of the model whose status is to be changed (input; no default
allowed).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no machine protection model at this machine
IERR = 2
invalid STATUS value
IERR = 3
bus not found
IERR = 4
machine not found
IERR = 5
prerequisite requirements for API are not met

---

## CCTMCNP_LIST

**Python syntax**: `ierr = cctmcnp_list(sid, all, status)`

Use this API to list protection models attached to machines.
This API routine was first introduced in release 33.12.0 and 34.1.0.
Batch command syntax:
BAT_CCTMCNP_LIST SID ALL STATUS
Python command syntax:
ierr = cctmcnp_list(sid, all, status)
Fortran command syntax:
CALL CCTMCNP_LIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0 to
11. Subsystem SID must have been previously defined (0 by default).
(input).
Integer ALL
all buses or specified subsystem flag (1 by default) (input).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS
active/bypassed flag (input; 0 by default).
STATUS = 0
active and bypassed models
STATUS = 1
active models only
STATUS = 2
bypassed models only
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## CCTMOD_PACK

**Python syntax**: `ierr = cctmod_pack()`

Use this API to pack CCT model definition tables.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCTMOD_PACK
Python command syntax:
ierr = cctmod_pack()
Fortran command syntax:
CALL CCTMOD_PACK(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## CCTMOD_USER

**Python syntax**: `ierr = cctmod_user(opt)`

Use this API to list or remove user-written CCT model definitions.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCTMOD_USER   OPT
Python command syntax:
ierr = cctmod_user(opt)
Fortran command syntax:
CALL CCTMOD_USER(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list user-written model definitions
OPT = 1
remove unused user-written model defini-
tions
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## CCTMSCOMOD_REMOVE

**Python syntax**: `ierr = cctmscomod_remove(mins)`

Use this API to remove a miscellaneous "other" type model with the specified model instance.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCTMSCOMOD_REMOVE  MINS
Python command syntax:
ierr = cctmscomod_remove(mins)
Fortran command syntax:
CALL CCTMSCOMOD_REMOVE(MINS, IERR)
Where:
Integer MINS
model instance (>0) (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no bus other model with this model instance
at this bus
IERR = 2
invalid model instance
IERR = 3
prerequisite requirements for API are not met

---

## CCTMSCOMOD_STATUS

**Python syntax**: `ierr = cctmscomod_status(mins, status)`

Use this API to change status of a miscellaneous "other" type model with the specified model instance.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CCTMSCOMOD_STATUS  MINS  STATUS
Python command syntax:
ierr = cctmscomod_status(mins, status)
Fortran command syntax:
CALL CCTMSCOMOD_STATUS(MINS, STATUS, IERR)
Where:
Integer MINS
model instance (>0) (input; no default allowed).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no miscellaneous other model with this mod-
el instance
IERR = 2
invalid STATUS value
IERR = 3
invalid model instance
IERR = 4
prerequisite requirements for API are not met

---

## CCTMSCO_LIST

**Python syntax**: `ierr = cctmsco_list(sid, all, status)`

Use this API to list miscellaneous "other" type models.
This API routine was first introduced in release 33.12.0 and 34.1.0.
Batch command syntax:
BAT_CCTMSCO_LIST SID ALL STATUS
Python command syntax:
ierr = cctmsco_list(sid, all, status)
Fortran command syntax:
CALL CCTMSCO_LIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0 to
11. Subsystem SID must have been previously defined (0 by default).
(input).
Integer ALL
all buses or specified subsystem flag (1 by default) (input).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS
active/bypassed flag (input; 0 by default).
STATUS = 0
active and bypassed models
STATUS = 1
active models only
STATUS = 2
bypassed models only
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## CCTSWSOMOD_REMOVE

**Python syntax**: `ierr = cctswsomod_remove(ibus, model)`

This API routine is obsolete. It has been replaced by the API routine  cctswsomod_remove_2 .
Use this API to remove an "other" type model attached to a switched shunt.
This API routine was first introduced in release 33.8.0.
Batch command syntax:
BAT_CCTSWSOMOD_REMOVE  IBUS MODEL
Python command syntax:
ierr = cctswsomod_remove(ibus, model)
Fortran command syntax:
CALL CCTSWSOMOD_REMOVE(IBUS, MODEL, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*16 MODEL
name of the model to be removed (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no bus other model
IERR = 2
bus not found
IERR = 3
prerequisite requirements for API are not met

---

## CCTSWSOMOD_REMOVE_2

**Python syntax**: `ierr = cctswsomod_remove_2(ibus, id, model)`

Use this API to remove an "other" type model attached to a switched shunt.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CCTSWSOMOD_REMOVE_2  IBUS ID MODEL
Python command syntax:
ierr = cctswsomod_remove_2(ibus, id, model)
Fortran command syntax:
CALL CCTSWSOMOD_REMOVE_2(IBUS, ID, MODEL, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*2 ID
switched shunt identifier (input; blank by default).
Character*16 MODEL
name of the model to be removed (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no bus other model
IERR = 2
bus not found
IERR = 3
prerequisite requirements for API are not met

---

## CCTSWSOMOD_STATUS

**Python syntax**: `ierr = cctswsomod_status(ibus, model, status)`

This API routine is obsolete. It has been replaced by the API routine  cctswsomod_status_2 .
Use this API to change status of an "other" type model attached to a switched shunt.
This API routine was first introduced in release 33.8.0.
Batch command syntax:
BAT_CCTSWSOMOD_STATUS  IBUS MODEL STATUS
Python command syntax:
ierr = cctswsomod_status(ibus, model, status)
Fortran command syntax:
CALL CCTSWSOMOD_STATUS(IBUS, MODEL, STATUS, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*16 MODEL
name of the model whose status is to be changed (input; no default
allowed).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no bus other model at this bus
IERR = 2
invalid STATUS value
IERR = 3
bus not found
IERR = 4
prerequisite requirements for API are not met

---

## CCTSWSOMOD_STATUS_2

**Python syntax**: `ierr = cctswsomod_status_2(ibus, id, model, status)`

Use this API to change status of an "other" type model attached to a switched shunt.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CCTSWSOMOD_STATUS_2  IBUS ID MODEL STATUS
Python command syntax:
ierr = cctswsomod_status_2(ibus, id, model, status)
Fortran command syntax:
CALL CCTSWSOMOD_STATUS_2(IBUS, ID, MODEL, STATUS, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*2 ID
switched shunt identifier (input; blank by default).
Character*16 MODEL
name of the model whose status is to be changed (input; no default
allowed).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
no bus other model at this bus
IERR = 2
invalid STATUS value
IERR = 3
bus not found
IERR = 4
prerequisite requirements for API are not met

---

## CCTSWSO_LIST

**Python syntax**: `ierr = cctswso_list(sid, all, status)`

Use this API to list "other" type models attached to switched shunts.
This API routine was first introduced in release 33.12.0 and 34.1.0.
Batch command syntax:
BAT_CCTSWSO_LIST SID ALL STATUS
Python command syntax:
ierr = cctswso_list(sid, all, status)
Fortran command syntax:
CALL CCTSWSO_LIST(SID, ALL, STATUS, IERR)
Where:
Integer SID
valid subsystem identifier. Valid subsystem identifiers range from 0 to
11. Subsystem SID must have been previously defined (0 by default).
(input).
Integer ALL
all buses or specified subsystem flag (1 by default) (input).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS
active/bypassed flag (input; 0 by default).
STATUS = 0
active and bypassed models
STATUS = 1
active models only
STATUS = 2
bypassed models only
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
invalid STATUS value
IERR = 4
prerequisite requirements for API are not met

---

## CHANGE_CCT2DCOMOD_CHRICN

**Python syntax**: `ierr = change_cct2dcomod_chricn(dc, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the "other"
type model attached to a specified 2-terminal dc line. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCT2DCOMOD_CHRICN  DC  'MODEL' J  CHDATA
Python command syntax:
ierr = change_cct2dcomod_chricn(dc, model, j, chdata)
Fortran command syntax:
CALL CHANGE_CCT2DCOMOD_CHRICN(DC, MODEL, J, CHDATA,  IERR)
Where:
Character*12 DC
quoted name of the two-terminal dc line for which model data is to
be changed (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
dc line not found
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCT2DCOMOD_CON

**Python syntax**: `ierr = change_cct2dcomod_con(dc, model, j, rdata)`

Use this API to change the value of a real constant (CON) of the "other" type model attached to a specified
2-terminal dc line.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCT2DCOMOD_CON  DC  'MODEL'  J  RDATA
Python command syntax:
ierr = change_cct2dcomod_con(dc, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCT2DCOMOD_CON(DC, MODEL, J, RDATA,  IERR)
Where:
Character*12 DC
quoted name of the two-terminal dc line for which model data is to
be changed (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change (J is relative to the start of the block of CONs
assigned to this model, e,g., 1 for first CON(K), 2 for CON(K+1), etc.)
(input; no default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no CONs used in the model
IERR = 5
CON number outside of the CON range of this
model
IERR = 6
dc line not found
IERR = 6
prerequisite requirements for API are not met

---

## CHANGE_CCT2DCOMOD_ICON

**Python syntax**: `ierr = change_cct2dcomod_icon(dc, model, j, idata)`

Use this API to change the value of an integer ICON of the "other" type model attached to a specified 2-ter-
minal dc line.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCT2DCOMOD_ICON  DC  'MODEL'  J  IDATA
Python command syntax:
ierr = change_cct2dcomod_icon(dc, model, j, idata)
Fortran command syntax:
CALL CHANGE_CCT2DCOMOD_ICON(DC, MODEL, J, IDATA,  IERR)
Where:
Character*12 DC
quoted name of the two-terminal dc line for which model data is to
be changed (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Integer IDATA
new ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
dc line not found
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCT2DCOMOD_VAR

**Python syntax**: `ierr = change_cct2dcomod_var(dc, model, j, rdata)`

Use this API to change the value of VAR of the "other" type model attached to a specified 2-terminal dc line.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCT2DCOMOD_VAR  DC  'MODEL'  J  RDATA
Python command syntax:
ierr = change_cct2dcomod_var(dc, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCT2DCOMOD_VAR(DC, MODEL, J, RDATA,  IERR)
Where:
Character*12 DC
quoted name of the two-terminal dc line for which model data is to
be changed (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change (J is relative to the start of the block of VARs
assigned to this model, e,g., 1 for first VAR(L), 2 for VAR(L+1), etc.)
(input; no default allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no VARs used in the model
IERR = 5
VAR number outside of the VAR range of this
model
IERR = 6
dc line not found
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCT2WTDMOD_CHRICN

**Python syntax**: `ierr = change_cct2wtdmod_chricn(ibus, jbus, id, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the 2-wind-
ing transformer device model of a specified branch. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCT2WTDMOD_CHRICN  IBUS  JBUS  'ID'  'MODEL'  J  CHDATA
Python command syntax:
ierr = change_cct2wtdmod_chricn(ibus, jbus, id, model, j, chdata)
Fortran command syntax:
CALL CHANGE_CCT2WTDMOD_CHRICN(IBUS, JBUS, ID, MODEL, J, CHDATA,  IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCT2WTDMOD_CON

**Python syntax**: `ierr = change_cct2wtdmod_con(ibus, jbus, id, model, j, rdata)`

Use this API to change the value of a real constant (CON) of the 2-winding transformer device model of a
specified branch.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCT2WTDMOD_CON  IBUS  JBUS  'ID'  'MODEL'  J  RDATA
Python command syntax:
ierr = change_cct2wtdmod_con(ibus, jbus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCT2WTDMOD_CON(IBUS, JBUS, ID, MODEL, J, RDATA,  IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change (J is relative to the start of the block of CONs
assigned to this model, e,g., 1 for first CON(K), 2 for CON(K+1), etc.)
(input; no default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no CONs used in the model
IERR = 5
CON number outside of the CON range of this
model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCT2WTDMOD_ICON

**Python syntax**: `ierr = change_cct2wtdmod_icon(ibus, jbus, id, model, j, idata)`

Use this API to change the value of an integer ICON of the 2-winding transformer device model of a speci-
fied branch.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCT2WTDMOD_ICON  IBUS  JBUS  'ID'  'MODEL'  J  IDATA
Python command syntax:
ierr = change_cct2wtdmod_icon(ibus, jbus, id, model, j, idata)
Fortran command syntax:
CALL CHANGE_CCT2WTDMOD_ICON(IBUS, JBUS, ID, MODEL, J, IDATA,  IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Integer IDATA
new ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCT2WTDMOD_VAR

**Python syntax**: `ierr = change_cct2wtdmod_var(ibus, jbus, id, model, j, rdata)`

Use this API to change the value of VAR of the 2-winding transformer device model of a specified branch.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCT2WTDMOD_VAR  IBUS  JBUS  'ID'  'MODEL'  J  RDATA
Python command syntax:
ierr = change_cct2wtdmod_var(ibus, jbus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCT2WTDMOD_VAR(IBUS, JBUS, ID, MODEL, J, RDATA,  IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change (J is relative to the start of the block of VARs
assigned to this model, e,g., 1 for first VAR(L), 2 for VAR(L+1), etc.)
(input; no default allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no VARs used in the model
IERR = 5
VAR number outside of the VAR range of this
model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCT3WTDMOD_CHRICN

**Python syntax**: `ierr = change_cct3wtdmod_chricn(ibus, jbus, kbus, id, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the 3-wind-
ing transformer device model of a specified branch. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCT3WTDMOD_CHRICN  IBUS  JBUS  KBUS 'ID'  'MODEL'  J  CHDATA
Python command syntax:
ierr = change_cct3wtdmod_chricn(ibus, jbus, kbus, id, model, j, chdata)
Fortran command syntax:
CALL CHANGE_CCT3WTDMOD_CHRICN(IBUS, JBUS, KBUS, ID, MODEL, J, CHDATA,
IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Integer KBUS
third bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCT3WTDMOD_CON

**Python syntax**: `ierr = change_cct3wtdmod_con(ibus, jbus, kbus, id, model, j, rdata)`

Use this API to change the value of a real constant (CON) of the 3-winding transformer device model of a
specified branch.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCT3WTDMOD_CON  IBUS  JBUS  KBUS 'ID'  'MODEL'  J  RDATA
Python command syntax:
ierr = change_cct3wtdmod_con(ibus, jbus, kbus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCT3WTDMOD_CON(IBUS, JBUS, KBUS, ID, MODEL, J, RDATA,  IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Integer KBUS
third bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change (J is relative to the start of the block of CONs
assigned to this model, e,g., 1 for first CON(K), 2 for CON(K+1), etc.)
(input; no default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no CONs used in the model
IERR = 5
CON number outside of the CON range of this
model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCT3WTDMOD_ICON

**Python syntax**: `ierr = change_cct3wtdmod_icon(ibus, jbus, kbus, id, model, j, idata)`

Use this API to change the value of an integer ICON of the 3-winding transformer device model of a speci-
fied branch.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCT3WTDMOD_ICON  IBUS  JBUS  KBUS 'ID'  'MODEL'  J  IDATA
Python command syntax:
ierr = change_cct3wtdmod_icon(ibus, jbus, kbus, id, model, j, idata)
Fortran command syntax:
CALL CHANGE_CCT3WTDMOD_ICON(IBUS, JBUS, KBUS, ID, MODEL, J, IDATA,  IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Integer KBUS
third bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Integer IDATA
new ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCT3WTDMOD_VAR

**Python syntax**: `ierr = change_cct3wtdmod_var(ibus, jbus, kbus, id, model, j, rdata)`

Use this API to change the value of VAR of the 3-winding transformer device model of a specified branch.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCT3WTDMOD_VAR  IBUS  JBUS  KBUS 'ID'  'MODEL'  J  RDATA
Python command syntax:
ierr = change_cct3wtdmod_var(ibus, jbus, kbus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCT3WTDMOD_VAR(IBUS, JBUS, KBUS, ID, MODEL, J, RDATA,  IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Integer KBUS
third bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change (J is relative to the start of the block of VARs
assigned to this model, e,g., 1 for first VAR(L), 2 for VAR(L+1), etc.)
(input; no default allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no VARs used in the model
IERR = 5
VAR number outside of the VAR range of this
model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTBRNDMOD_CHRICN

**Python syntax**: `ierr = change_cctbrndmod_chricn(ibus, jbus, id, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the branch
device model of a specified branch. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTBRNDMOD_CHRICN  IBUS  JBUS  'ID'  'MODEL'  J  CHDATA
Python command syntax:
ierr = change_cctbrndmod_chricn(ibus, jbus, id, model, j, chdata)
Fortran command syntax:
CALL CHANGE_CCTBRNDMOD_CHRICN(IBUS, JBUS, ID, MODEL, J, CHDATA,  IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTBRNDMOD_CON

**Python syntax**: `ierr = change_cctbrndmod_con(ibus, jbus, id, model, j, rdata)`

Use this API to change the value of a real constant (CON) of the branch device model of a specified branch.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTBRNDMOD_CON  IBUS  JBUS  'ID'  'MODEL'  J  RDATA
Python command syntax:
ierr = change_cctbrndmod_con(ibus, jbus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTBRNDMOD_CON(IBUS, JBUS, ID, MODEL, J, RDATA,  IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change (J is relative to the start of the block of CONs
assigned to this model, e,g., 1 for first CON(K), 2 for CON(K+1), etc.)
(input; no default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no CONs used in the model
IERR = 5
CON number outside of the CON range of this
model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTBRNDMOD_ICON

**Python syntax**: `ierr = change_cctbrndmod_icon(ibus, jbus, id, model, j, idata)`

Use this API to change the value of an integer ICON of the branch device model of a specified branch.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTBRNDMOD_ICON  IBUS  JBUS  'ID'  'MODEL'  J  IDATA
Python command syntax:
ierr = change_cctbrndmod_icon(ibus, jbus, id, model, j, idata)
Fortran command syntax:
CALL CHANGE_CCTBRNDMOD_ICON(IBUS, JBUS, ID, MODEL, J, IDATA,  IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Integer IDATA
new ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTBRNDMOD_VAR

**Python syntax**: `ierr = change_cctbrndmod_var(ibus, jbus, id, model, j, rdata)`

Use this API to change the value of VAR of the branch device model of a specified branch.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTBRNDMOD_VAR  IBUS  JBUS  'ID'  'MODEL'  J  RDATA
Python command syntax:
ierr = change_cctbrndmod_var(ibus, jbus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTBRNDMOD_VAR(IBUS, JBUS, ID, MODEL, J, RDATA,  IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change (J is relative to the start of the block of VARs
assigned to this model, e,g., 1 for first VAR(L), 2 for VAR(L+1), etc.)
(input; no default allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no VARs used in the model
IERR = 5
VAR number outside of the VAR range of this
model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTBRNOMOD_CHRICN

**Python syntax**: `ierr = change_cctbrnomod_chricn(ibus, jbus, id, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the branch
"other" model of a specified branch. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 33.6.0.
Batch command syntax:
BAT_CHANGE_CCTBRNOMOD_CHRICN  IBUS JBUS ID MODEL J CHDATA
Python command syntax:
ierr = change_cctbrnomod_chricn(ibus, jbus, id, model, j, chdata)
Fortran command syntax:
CALL CHANGE_CCTBRNOMOD_CHRICN(IBUS, JBUS, ID, MODEL, J, CHDATA, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTBRNOMOD_CON

**Python syntax**: `ierr = change_cctbrnomod_con(ibus, jbus, id, model, j, rdata)`

Use this API to change the value of a real constant (CON) of the branch "other" model of a specified
branch.
This API routine was first introduced in release 33.6.0.
Batch command syntax:
BAT_CHANGE_CCTBRNOMOD_CON  IBUS JBUS ID MODEL J RDATA
Python command syntax:
ierr = change_cctbrnomod_con(ibus, jbus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTBRNOMOD_CON(IBUS, JBUS, ID, MODEL, J, RDATA, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change (J is relative to the start of the block of CONs
assigned to this model, e,g., 1 for first CON(K), 2 for CON(K+1), etc.)
(input; no default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no CONs used in the model
IERR = 5
CON number outside of the CON range of this
model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTBRNOMOD_ICON

**Python syntax**: `ierr = change_cctbrnomod_icon(ibus, jbus, id, model, j, idata)`

Use this API to change the value of an integer ICON of the branch "other" model of a specified branch.
This API routine was first introduced in release 33.6.0.
Batch command syntax:
BAT_CHANGE_CCTBRNOMOD_ICON  IBUS JBUS ID MODEL J IDATA
Python command syntax:
ierr = change_cctbrnomod_icon(ibus, jbus, id, model, j, idata)
Fortran command syntax:
CALL CHANGE_CCTBRNOMOD_ICON(IBUS, JBUS, ID, MODEL, J, IDATA, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Integer IDATA
new ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTBRNOMOD_VAR

**Python syntax**: `ierr = change_cctbrnomod_var(ibus, jbus, id, model, j, rdata)`

Use this API to change the value of VAR of the branch "other" model of a specified branch.
This API routine was first introduced in release 33.6.0.
Batch command syntax:
BAT_CHANGE_CCTBRNOMOD_VAR  IBUS JBUS ID MODEL J RDATA
Python command syntax:
ierr = change_cctbrnomod_var(ibus, jbus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTBRNOMOD_VAR(IBUS, JBUS, ID, MODEL, J, RDATA, IERR)
Where:
Integer IBUS
from bus number (input; no default allowed).
Integer JBUS
to bus number (input; no default allowed).
Character*2 ID
circuit identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change (J is relative to the start of the block of VARs
assigned to this model, e,g., 1 for first VAR(L), 2 for VAR(L+1), etc.)
(input; no default allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no VARs used in the model
IERR = 5
VAR number outside of the VAR range of this
model
IERR = 6
bus not found
IERR = 7
branch not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTBUSOMOD_CHRICN

**Python syntax**: `ierr = change_cctbusomod_chricn(ibus, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the "other"
type model attached to a specified bus. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTBUSOMOD_CHRICN  IBUS  'MODEL' J  CHDATA
Python command syntax:
ierr = change_cctbusomod_chricn(ibus, model, j, chdata)
Fortran command syntax:
CALL CHANGE_CCTBUSOMOD_CHRICN(IBUS, MODEL, J, CHDATA,  IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCTBUSOMOD_CON

**Python syntax**: `ierr = change_cctbusomod_con(ibus, model, j, rdata)`

Use this API to change the value of a real constant (CON) of the "other" type model attached to a specified
bus.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTBUSOMOD_CON  IBUS  'MODEL'  J  RDATA
Python command syntax:
ierr = change_cctbusomod_con(ibus, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTBUSOMOD_CON(IBUS, MODEL, J, RDATA,  IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change (J is relative to the start of the block of CONs
assigned to this model, e,g., 1 for first CON(K), 2 for CON(K+1), etc.)
(input; no default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no CONs used in the model
IERR = 5
CON number outside of the CON range of this
model
IERR = 6
bus not found
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCTBUSOMOD_ICON

**Python syntax**: `ierr = change_cctbusomod_icon(ibus, model, j, idata)`

Use this API to change the value of an integer ICON of the "other" type model attached to a specified bus.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTBUSOMOD_ICON  IBUS  'MODEL'  J  IDATA
Python command syntax:
ierr = change_cctbusomod_icon(ibus, model, j, idata)
Fortran command syntax:
CALL CHANGE_CCTBUSOMOD_ICON(IBUS, MODEL, J, IDATA,  IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Integer IDATA
new ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCTBUSOMOD_VAR

**Python syntax**: `ierr = change_cctbusomod_var(ibus, model, j, rdata)`

Use this API to change the value of VAR of the "other" type model attached to a specified bus.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTBUSOMOD_VAR  IBUS  'MODEL'  J  RDATA
Python command syntax:
ierr = change_cctbusomod_var(ibus, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTBUSOMOD_VAR(IBUS, MODEL, J, RDATA,  IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change (J is relative to the start of the block of VARs
assigned to this model, e,g., 1 for first VAR(L), 2 for VAR(L+1), etc.)
(input; no default allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no VARs used in the model
IERR = 5
VAR number outside of the VAR range of this
model
IERR = 6
bus not found
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCTMCNOMOD_CHRICN

**Python syntax**: `ierr = change_cctmcnomod_chricn(ibus, id, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the machine
"other" model for a specified machine. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTMCNOMOD_CHRICN  IBUS  'ID'  'MODEL' J  CHDATA
Python command syntax:
ierr = change_cctmcnomod_chricn(ibus, id, model, j, chdata)
Fortran command syntax:
CALL CHANGE_CCTMCNOMOD_CHRICN(IBUS, ID, MODEL, J, CHDATA,  IERR)
Where:
Integer IBUS
machine bus number (input; no default allowed).
Character*2 ID
machine identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
machine not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTMCNOMOD_CON

**Python syntax**: `ierr = change_cctmcnomod_con(ibus, id, model, j, rdata)`

Use this API to change the value of a real constant (CON) of the machine "other" model for a specified ma-
chine.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTMCNOMOD_CON  IBUS  'ID'  'MODEL'  J  RDATA
Python command syntax:
ierr = change_cctmcnomod_con(ibus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTMCNOMOD_CON(IBUS, ID, MODEL, J, RDATA,  IERR)
Where:
Integer IBUS
machine bus number (input; no default allowed).
Character*2 ID
machine identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change (J is relative to the start of the block of CONs
assigned to this model, e,g., 1 for first CON(K), 2 for CON(K+1), etc.)
(input; no default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no CONs used in the model
IERR = 5
CON number outside of the CON range of this
model
IERR = 6
bus not found
IERR = 7
machine not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTMCNOMOD_ICON

**Python syntax**: `ierr = change_cctmcnomod_icon(ibus, id, model, j, idata)`

Use this API to change the value of an integer ICON of the machine "other" model for a specified machine.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTMCNOMOD_ICON  IBUS  'ID'  'MODEL'  J  IDATA
Python command syntax:
ierr = change_cctmcnomod_icon(ibus, id, model, j, idata)
Fortran command syntax:
CALL CHANGE_CCTMCNOMOD_ICON(IBUS, ID, MODEL, J, IDATA,  IERR)
Where:
Integer IBUS
machine bus number (input; no default allowed).
Character*2 ID
machine identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Integer IDATA
new ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
machine not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTMCNOMOD_VAR

**Python syntax**: `ierr = change_cctmcnomod_var(ibus, id, model, j, rdata)`

Use this API to change the value of VAR of the machine "other" model for a specified machine.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTMCNOMOD_VAR  IBUS  'ID'  'MODEL'  J  RDATA
Python command syntax:
ierr = change_cctmcnomod_var(ibus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTMCNOMOD_VAR(IBUS, ID, MODEL, J, RDATA,  IERR)
Where:
Integer IBUS
machine bus number (input; no default allowed).
Character*2 ID
machine identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change (J is relative to the start of the block of VARs
assigned to this model, e,g., 1 for first VAR(L), 2 for VAR(L+1), etc.)
(input; no default allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no VARs used in the model
IERR = 5
VAR number outside of the VAR range of this
model
IERR = 6
bus not found
IERR = 7
machine not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTMCNPMOD_CHRICN

**Python syntax**: `ierr = change_cctmcnpmod_chricn(ibus, id, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the machine
protection model of a specified machine. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTMCNPMOD_CHRICN  IBUS  'ID'  'MODEL' J  CHDATA
Python command syntax:
ierr = change_cctmcnpmod_chricn(ibus, id, model, j, chdata)
Fortran command syntax:
CALL CHANGE_CCTMCNPMOD_CHRICN(IBUS, ID, MODEL, J, CHDATA,  IERR)
Where:
Integer IBUS
machine bus number (input; no default allowed).
Character*2 ID
machine identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
machine not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTMCNPMOD_CON

**Python syntax**: `ierr = change_cctmcnpmod_con(ibus, id, model, j, rdata)`

Use this API to change the value of a real constant (CON) of the machine protection model of a specified
machine.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTMCNPMOD_CON  IBUS  'ID'  'MODEL'  J  RDATA
Python command syntax:
ierr = change_cctmcnpmod_con(ibus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTMCNPMOD_CON(IBUS, ID, MODEL, J, RDATA,  IERR)
Where:
Integer IBUS
machine bus number (input; no default allowed).
Character*2 ID
machine identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change (J is relative to the start of the block of CONs
assigned to this model, e,g., 1 for first CON(K), 2 for CON(K+1), etc.)
(input; no default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no CONs used in the model
IERR = 5
CON number outside of the CON range of this
model
IERR = 6
bus not found
IERR = 7
machine not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTMCNPMOD_ICON

**Python syntax**: `ierr = change_cctmcnpmod_icon(ibus, id, model, j, idata)`

Use this API to change the value of an integer ICON of the machine protection model of a specified ma-
chine.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTMCNPMOD_ICON  IBUS  'ID'  'MODEL'  J  IDATA
Python command syntax:
ierr = change_cctmcnpmod_icon(ibus, id, model, j, idata)
Fortran command syntax:
CALL CHANGE_CCTMCNPMOD_ICON(IBUS, ID, MODEL, J, IDATA,  IERR)
Where:
Integer IBUS
machine bus number (input; no default allowed).
Character*2 ID
machine identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Integer IDATA
new ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
machine not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTMCNPMOD_VAR

**Python syntax**: `ierr = change_cctmcnpmod_var(ibus, id, model, j, rdata)`

Use this API to change the value of VAR of the machine protection model of a specified machine.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTMCNPMOD_VAR  IBUS  'ID'  'MODEL'  J  RDATA
Python command syntax:
ierr = change_cctmcnpmod_var(ibus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTMCNPMOD_VAR(IBUS, ID, MODEL, J, RDATA,  IERR)
Where:
Integer IBUS
machine bus number (input; no default allowed).
Character*2 ID
machine identifier (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change (J is relative to the start of the block of VARs
assigned to this model, e,g., 1 for first VAR(L), 2 for VAR(L+1), etc.)
(input; no default allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no VARs used in the model
IERR = 5
VAR number outside of the VAR range of this
model
IERR = 6
bus not found
IERR = 7
machine not found
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_CCTMSCOMOD_CHRICN

**Python syntax**: `ierr = change_cctmscomod_chricn(model, mins, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the miscella-
neous "other" type model with the specified model instance. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTMSCOMOD_CHRICN  MODEL MINS J CHDATA
Python command syntax:
ierr = change_cctmscomod_chricn(model, mins, j, chdata)
Fortran command syntax:
CALL CHANGE_CCTMSCOMOD_CHRICN(MODEL, MINS, J, CHDATA,  IERR)
Where:
Character*16 MODEL
model name (input; no default allowed).
Integer MINS
model instance (>0) (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model aaa with
model instance xxx
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
invalid model instance value
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCTMSCOMOD_CON

**Python syntax**: `ierr = change_cctmscomod_con(model, mins, j, rdata)`

Use this API to change the value of a real constant (CON) of the miscellaneous "other" type model with the
specified model instance.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTMSCOMOD_CON  'MODEL'  MINS J  RDATA
Python command syntax:
ierr = change_cctmscomod_con(model, mins, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTMSCOMOD_CON(MODEL, MINS, J, RDATA,  IERR)
Where:
Character*16 MODEL
model name (input; no default allowed).
Integer MINS
model instance (>0) (input; no default allowed).
Integer J
CON number to change (J is relative to the start of the block of CONs
assigned to this model, e,g., 1 for first CON(K), 2 for CON(K+1), etc.)
(input; no default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model aaa with
model instance xxx
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no CONs used in the model
IERR = 5
CON number outside of the CON range of this
model
IERR = 6
invalid model instance value
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCTMSCOMOD_ICON

**Python syntax**: `ierr = change_cctmscomod_icon(model, mins, j, idata)`

Use this API to change the value of an integer ICON of the miscellaneous "other" type model with the speci-
fied model instance.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTMSCOMOD_ICON  'MODEL'  MINS J  IDATA
Python command syntax:
ierr = change_cctmscomod_icon(model, mins, j, idata)
Fortran command syntax:
CALL CHANGE_CCTMSCOMOD_ICON(MODEL, MINS, J, IDATA,  IERR)
Where:
Character*16 MODEL
model name (input; no default allowed).
Integer MINS
model instance (>0) (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Integer IDATA
new ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model aaa with
model instance xxx
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
invalid model instance value
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCTMSCOMOD_VAR

**Python syntax**: `ierr = change_cctmscomod_var(model, mins, j, rdata)`

Use this API to change the value of VAR of the miscellaneous "other" type model with the specified model
instance.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_CHANGE_CCTMSCOMOD_VAR  'MODEL'  MINS J  RDATA
Python command syntax:
ierr = change_cctmscomod_var(model, mins, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTMSCOMOD_VAR(MODEL, MINS, J, RDATA,  IERR)
Where:
Character*16 MODEL
model name (input; no default allowed).
Integer MINS
model instance (>0) (input; no default allowed).
Integer J
VAR number to change (J is relative to the start of the block of VARs
assigned to this model, e,g., 1 for first VAR(L), 2 for VAR(L+1), etc.)
(input; no default allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model aaa with
model instance xxx
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no VARs used in the model
IERR = 5
VAR number outside of the VAR range of this
model
IERR = 6
invalid model instance value
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCTSWSOMOD_CHRICN

**Python syntax**: `ierr = change_cctswsomod_chricn(ibus, model, j, chdata)`

This API routine is obsolete. It has been replaced by the API routine  change_cctswsomod_chricn_2 .
Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the "other"
type model attached to a specified switched shunt. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 33.8.0.
Batch command syntax:
BAT_CHANGE_CCTSWSOMOD_CHRICN  IBUS MODEL J CHDATA
Python command syntax:
ierr = change_cctswsomod_chricn(ibus, model, j, chdata)
Fortran command syntax:
CALL CHANGE_CCTSWSOMOD_CHRICN(IBUS, MODEL, J, CHDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCTSWSOMOD_CHRICN_2

**Python syntax**: `ierr = change_cctswsomod_chricn_2(ibus, id, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of the "other"
type model attached to a specified switched shunt. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CHANGE_CCTSWSOMOD_CHRICN_2  IBUS ID MODEL J CHDATA
Python command syntax:
ierr = change_cctswsomod_chricn_2(ibus, id, model, j, chdata)
Fortran command syntax:
CALL CHANGE_CCTSWSOMOD_CHRICN_2(IBUS, ID, MODEL, J, CHDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*2 ID
switched shunt identifier (input; blank by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCTSWSOMOD_CON

**Python syntax**: `ierr = change_cctswsomod_con(ibus, model, j, rdata)`

This API routine is obsolete. It has been replaced by the API routine  change_cctswsomod_con_2 .
Use this API to change the value of a real constant (CON) of the "other" type model attached to a specified
switched shunt.
This API routine was first introduced in release 33.8.0.
Batch command syntax:
BAT_CHANGE_CCTSWSOMOD_CON  IBUS MODEL J RDATA
Python command syntax:
ierr = change_cctswsomod_con(ibus, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTSWSOMOD_CON(IBUS, MODEL, J, RDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change (J is relative to the start of the block of CONs
assigned to this model, e,g., 1 for first CON(K), 2 for CON(K+1), etc.)
(input; no default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no CONs used in the model
IERR = 5
CON number outside of the CON range of this
model
IERR = 6
bus not found
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCTSWSOMOD_CON_2

**Python syntax**: `ierr = change_cctswsomod_con_2(ibus, id, model, j, rdata)`

Use this API to change the value of a real constant (CON) of the "other" type model attached to a specified
switched shunt.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CHANGE_CCTSWSOMOD_CON_2  IBUS ID MODEL J RDATA
Python command syntax:
ierr = change_cctswsomod_con_2(ibus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTSWSOMOD_CON_2(IBUS, ID, MODEL, J, RDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*2 ID
switched shunt identifier (input; blank by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change (J is relative to the start of the block of CONs
assigned to this model, e,g., 1 for first CON(K), 2 for CON(K+1), etc.)
(input; no default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no CONs used in the model
IERR = 5
CON number outside of the CON range of this
model
IERR = 6
bus not found
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCTSWSOMOD_ICON

**Python syntax**: `ierr = change_cctswsomod_icon(ibus, model, j, idata)`

This API routine is obsolete. It has been replaced by the API routine  change_cctswsomod_icon_2 .
Use this API to change the value of an integer ICON of the "other" type model attached to a specified
switched shunt.
This API routine was first introduced in release 33.8.0.
Batch command syntax:
BAT_CHANGE_CCTSWSOMOD_ICON  IBUS MODEL J IDATA
Python command syntax:
ierr = change_cctswsomod_icon(ibus, model, j, idata)
Fortran command syntax:
CALL CHANGE_CCTSWSOMOD_ICON(IBUS, MODEL, J, IDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Integer IDATA
new ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCTSWSOMOD_ICON_2

**Python syntax**: `ierr = change_cctswsomod_icon_2(ibus, id, model, j, idata)`

Use this API to change the value of an integer ICON of the "other" type model attached to a specified
switched shunt.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CHANGE_CCTSWSOMOD_ICON_2  IBUS ID MODEL J IDATA
Python command syntax:
ierr = change_cctswsomod_icon_2(ibus, id, model, j, idata)
Fortran command syntax:
CALL CHANGE_CCTSWSOMOD_ICON_2(IBUS, ID, MODEL, J, IDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*2 ID
switched shunt identifier (input; blank by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change (J is relative to the start of the block of
ICONs assigned to this model, e,g., 1 for first ICON(M), 2 for ICON(M
+1), etc.) (input; no default allowed).
Integer IDATA
new ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no ICONs used in the model
IERR = 5
ICON number outside of the ICON range of
this model
IERR = 6
bus not found
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCTSWSOMOD_VAR

**Python syntax**: `ierr = change_cctswsomod_var(ibus, model, j, rdata)`

This API routine is obsolete. It has been replaced by the API routine  change_cctswsomod_var_2 .
Use this API to change the value of VAR of the "other" type model attached to a specified switched shunt.
This API routine was first introduced in release 33.8.0.
Batch command syntax:
BAT_CHANGE_CCTSWSOMOD_VAR  IBUS MODEL J RDATA
Python command syntax:
ierr = change_cctswsomod_var(ibus, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTSWSOMOD_VAR(IBUS, MODEL, J, RDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change (J is relative to the start of the block of VARs
assigned to this model, e,g., 1 for first VAR(L), 2 for VAR(L+1), etc.)
(input; no default allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no VARs used in the model
IERR = 5
VAR number outside of the VAR range of this
model
IERR = 6
bus not found
IERR = 7
prerequisite requirements for API are not met

---

## CHANGE_CCTSWSOMOD_VAR_2

**Python syntax**: `ierr = change_cctswsomod_var_2(ibus, id, model, j, rdata)`

Use this API to change the value of VAR of the "other" type model attached to a specified switched shunt.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CHANGE_CCTSWSOMOD_VAR_2  IBUS ID MODEL J RDATA
Python command syntax:
ierr = change_cctswsomod_var_2(ibus, id, model, j, rdata)
Fortran command syntax:
CALL CHANGE_CCTSWSOMOD_VAR_2(IBUS, ID, MODEL, J, RDATA, IERR)
Where:
Integer IBUS
switched shunt bus number (input; no default allowed).
Character*2 ID
switched shunt identifier (input; blank by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change (J is relative to the start of the block of VARs
assigned to this model, e,g., 1 for first VAR(L), 2 for VAR(L+1), etc.)
(input; no default allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
unknown model name
IERR = 2
no CCT table entry for the model
IERR = 3
model names do not match - model is aaa not
xxx
IERR = 4
no VARs used in the model
IERR = 5
VAR number outside of the VAR range of this
model
IERR = 6
bus not found
IERR = 7
prerequisite requirements for API are not met

---

## ADD_FCTSAUXSIGNAL_MODEL

**Python syntax**: `ierr = add_fctsauxsignal_model(fd, isgndx, model, nicn, idata, chdata,`

8.13. Auxiliary Signal Models
Auxiliary Signal Model APIs handle the models that inject supplementary signals into dc lines and FACTS
devices (auxiliary signal models).
8.13.1. ADD_FCTSAUXSIGNAL_MODEL
Use this API to add a FACTS device auxiliary signal model at the specified injection point of the designated
FACTS device. If a model already exists at the specified injection point of the FACTS device, it is replaced.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_ADD_FCTSAUXSIGNAL_MODEL  FD  ISGNDX  'MODEL'  NICN  IDATA  CHDATA
NCON  RDATA  IERR
Python command syntax:
ierr = add_fctsauxsignal_model(fd, isgndx, model, nicn, idata, chdata,
ncon, rdata)
Fortran command syntax:
CALL ADD_FCTSAUXSIGNAL_MODEL(NUM, ISGNDX, MODEL, NICN, IDATA, CHDATA,
NCON, RDATA, IERR)
CALL ADD_FCTSAUXSIGNAL_MODEL_I(NUM, ISGNDX, MODEL, NICN, IDATA, CHDATA,
NCON, RDATA, IERR)
CALL ADD_FCTSAUXSIGNAL_MODEL_C(NAME, ISGNDX, MODEL, NICN, IDATA, CHDATA,
NCON, RDATA, IERR)
Where:
Integer or Character*12 FD
quoted name of the FACTS device receiving the of the auxiliary signal
model; if an unquoted integer value is specified, the API converts it to
a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the FACTS
device receiving the of the auxiliary signal model (input; no default
allowed).
Character*12 NAME
name of the FACTS device receiving the of the auxiliary signal model
(input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
invalid ISGNDX value for a FACTS device
IERR = 3
unknown model name
IERR = 4
model is not an auxiliary signal model
IERR = 5
# CONs specified is not the number expected
IERR = 6
# ICONs specified is not the number expected
IERR = 7
maximum number of array elements exceed-
ed
IERR = 8
auxiliary signal model connection tables full--
use pack auxiliary signal model tables func-
tion
IERR = 9
this auxiliary signal may be used only with
two-terminal dc lines
IERR = 10
prerequisite requirements for API are not met

---

## ADD_MTDCAUXSIGNAL_MODEL

**Python syntax**: `ierr = add_mtdcauxsignal_model(dc, isgndx, model, nicn, idata, chdata,`

Use this API to add a multi-terminal dc line auxiliary signal model at the specified auxiliary signal index of
the designated multi-terminal dc line. If a model already exists at the specified auxiliary signal index of the
multi-terminal dc line, it is replaced.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_ADD_MTDCAUXSIGNAL_MODEL  DC  ISGNDX  'MODEL'  NICN  IDATA  CHDATA
NCON  RDATA  IERR
Python command syntax:
ierr = add_mtdcauxsignal_model(dc, isgndx, model, nicn, idata, chdata,
ncon, rdata)
Fortran command syntax:
CALL ADD_MTDCAUXSIGNAL_MODEL(NUM, ISGNDX, MODEL, NICN, IDATA, CHDATA,
NCON, RDATA, IERR)
CALL ADD_MTDCAUXSIGNAL_MODEL_I(NUM, ISGNDX, MODEL, NICN, IDATA, CHDATA,
NCON, RDATA, IERR)
CALL ADD_MTDCAUXSIGNAL_MODEL_C(NAME, ISGNDX, MODEL, NICN, IDATA, CHDATA,
NCON, RDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the multi-terminal dc line receiving the of the aux-
iliary signal model; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the mul-
ti-terminal dc line receiving the of the auxiliary signal model (input;
no default allowed).
Character*12 NAME
name of the multi-terminal dc line receiving the of the auxiliary sig-
nal model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a multi-terminal dc
line
IERR = 3
unknown model name
IERR = 4
model is not an auxiliary signal model
IERR = 5
# CONs specified is not the number expected
IERR = 6
# ICONs specified is not the number expected
IERR = 7
maximum number of array elements exceed-
ed
IERR = 8
auxiliary signal model connection tables full--
use pack auxiliary signal model tables func-
tion
IERR = 9
this auxiliary signal may be used only with
two-terminal dc lines
IERR = 10
prerequisite requirements for API are not met

---

## ADD_TTDCAUXSIGNAL_MODEL

**Python syntax**: `ierr = add_ttdcauxsignal_model(dc, isgndx, model, nicn, idata, chdata,`

Use this API to add a two-terminal dc line auxiliary signal model at the specified injection point of the des-
ignated two-terminal dc line. If a model already exists at the specified injection point of the two-terminal
dc line, it is replaced.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_ADD_TTDCAUXSIGNAL_MODEL  DC  ISGNDX  'MODEL'  NICN  IDATA  CHDATA
NCON  RDATA  IERR
Python command syntax:
ierr = add_ttdcauxsignal_model(dc, isgndx, model, nicn, idata, chdata,
ncon, rdata)
Fortran command syntax:
CALL ADD_TTDCAUXSIGNAL_MODEL(NUM, ISGNDX, MODEL, NICN, IDATA, CHDATA,
NCON, RDATA, IERR)
CALL ADD_TTDCAUXSIGNAL_MODEL_I(NUM, ISGNDX, MODEL, NICN, IDATA, CHDATA,
NCON, RDATA, IERR)
CALL ADD_TTDCAUXSIGNAL_MODEL_C(NAME, ISGNDX, MODEL, NICN, IDATA, CHDATA,
NCON, RDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the two-terminal dc line receiving the of the auxil-
iary signal model; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the two-
terminal dc line receiving the of the auxiliary signal model (input; no
default allowed).
Character*12 NAME
name of the two-terminal dc line receiving the of the auxiliary signal
model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a two-terminal dc
line
IERR = 3
unknown model name
IERR = 4
model is not an auxiliary signal model
IERR = 5
# CONs specified is not the number expected
IERR = 6
# ICONs specified is not the number expected
IERR = 7
maximum number of array elements exceed-
ed
IERR = 8
auxiliary signal model connection tables full--
use pack auxiliary signal model tables func-
tion
IERR = 10
prerequisite requirements for API are not met

---

## ADD_VSDCAUXSIGNAL_MODEL

**Python syntax**: `ierr = add_vsdcauxsignal_model(dcname, isgndx, model, nicn, idata, chdata,`

Use this API to add a VSC dc line auxiliary signal model at the specified injection point of the designated
VSC dc line. If a model already exists at the specified injection point of the VSC dc line, it is replaced.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_ADD_VSDCAUXSIGNAL_MODEL  'DCNAME'  ISGNDX  'MODEL'  NICN  IDATA
CHDATA  NCON  RDATA  IERR
Python command syntax:
ierr = add_vsdcauxsignal_model(dcname, isgndx, model, nicn, idata, chdata,
ncon, rdata)
Fortran command syntax:
CALL ADD_VSDCAUXSIGNAL_MODEL(DCNAME, ISGNDX, MODEL, NICN, IDATA, CHDATA,
NCON, RDATA, IERR)
Where:
Character*12 DCNAME
name of the VSC dc line receiving the of the auxiliary signal model
(input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer NICN
number of ICONs required by the model (input; no default allowed).
Integer IDATA (NICN)
ICON data (input; 0 by default). When a character value is intended
for an ICON value, the corresponding IDATA entry is ignored and the
integer ICON is set to 0).
Character*12 CHDATA (NICN)
character ICON data (no default allowed for an ICON for which a
character value is to be specified). When an integer value is intended
for an ICON value, the corresponding CHDATA entry must be either
defaulted or specified as either '$$' or ' '; the character ICON is set to
'$$' (input; blank by default).
Integer NCON
number of CONs required by the model (input; no default allowed).
Real RDATA (NCON)
CON data (input; 0.0).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a VSC dc line
IERR = 3
unknown model name
IERR = 4
model is not an auxiliary signal model
IERR = 5
# CONs specified is not the number expected
IERR = 6
# ICONs specified is not the number expected
IERR = 7
maximum number of array elements exceed-
ed
IERR = 8
auxiliary signal model connection tables full--
use pack auxiliary signal model tables func-
tion
IERR = 9
this auxiliary signal may be used only with
two-terminal dc lines
IERR = 10
prerequisite requirements for API are not met

---

## AUXMOD_PACK

**Python syntax**: `ierr = auxmod_pack()`

Use this API to remove entries that are marked as unused from the auxiliary signal model connection tables
and the auxiliary signal array allocation tables. It packs the entries remaining in these tables at the front of
the various arrays.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_AUXMOD_PACK
Python command syntax:
ierr = auxmod_pack()
Fortran command syntax:
CALL AUXMOD_PACK(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met

---

## AUXMOD_UNCONNECTED

**Python syntax**: `ierr = auxmod_unconnected(opt)`

Use this API to list or remove from dynamics working memory those auxiliary signal models that are as-
signed to dc lines or FACTS devices that are not present in the current power flow working case (uncon-
nected).
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_AUXMOD_UNCONNECTED  OPT
Python command syntax:
ierr = auxmod_unconnected(opt)
Fortran command syntax:
CALL AUXMOD_UNCONNECTED(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list unconnected auxiliary signal models
OPT = 1
remove unconnected auxiliary signal models
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## AUXMOD_USER

**Python syntax**: `ierr = auxmod_user(opt)`

Use this API to list user-written auxiliary signal model definitions or to remove user-written auxiliary signal
model definitions that are not assigned to any dc lines or FACTS devices (unused) from the user model def-
inition tables.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_AUXMOD_USER  OPT
Python command syntax:
ierr = auxmod_user(opt)
Fortran command syntax:
CALL AUXMOD_USER(OPT, IERR)
Where:
Integer OPT
option code (input; 0 by default).
OPT = 0
list user-written auxiliary signal model defini-
tions
OPT = 1
remove unused user-written auxiliary signal
model definitions
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
invalid OPT value
IERR = 2
prerequisite requirements for API are not met

---

## CHANGE_FCTSAUXMOD_CHRICN

**Python syntax**: `ierr = change_fctsauxmod_chricn(fd, isgndx, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of an auxiliary
signal model of a specified FACTS device. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_FCTSAUXMOD_CHRICN  FD  ISGNDX  'MODEL'  J  'CHDATA'
Python command syntax:
ierr = change_fctsauxmod_chricn(fd, isgndx, model, j, chdata)
Fortran command syntax:
CALL CHANGE_FCTSAUXMOD_CHRICN(NUM, ISGNDX, MODEL, J, CHDATA, IERR)
CALL CHANGE_FCTSAUXMOD_CHRICN_I(NUM, ISGNDX, MODEL, J, CHDATA, IERR)
CALL CHANGE_FCTSAUXMOD_CHRICN_C(NAME, ISGNDX, MODEL, J, CHDATA, IERR)
Where:
Integer or Character*12 FD
quoted name of the FACTS device receiving the of the auxiliary signal
model; if an unquoted integer value is specified, the API converts it to
a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the FACTS
device receiving the of the auxiliary signal model (input; no default
allowed).
Character*12 NAME
name of the FACTS device receiving the of the auxiliary signal model
(input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
invalid ISGNDX value for a FACTS device
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
FACTS device
IERR = 5
model at this index for this FACTS device is
aaa not xxx
IERR = 6
no input ICONs used in model
IERR = 7
ICON number outside of the ICON range of
this model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_FCTSAUXMOD_CON

**Python syntax**: `ierr = change_fctsauxmod_con(fd, isgndx, model, j, rdata)`

Use this API to change the value of a CON of an auxiliary signal model of a specified FACTS device.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_FCTSAUXMOD_CON  FD  ISGNDX  'MODEL'  J  RDATA
Python command syntax:
ierr = change_fctsauxmod_con(fd, isgndx, model, j, rdata)
Fortran command syntax:
CALL CHANGE_FCTSAUXMOD_CON(NUM, ISGNDX, MODEL, J, RDATA, IERR)
CALL CHANGE_FCTSAUXMOD_CON_I(NUM, ISGNDX, MODEL, J, RDATA, IERR)
CALL CHANGE_FCTSAUXMOD_CON_C(NAME, ISGNDX, MODEL, J, RDATA, IERR)
Where:
Integer or Character*12 FD
quoted name of the FACTS device receiving the of the auxiliary signal
model; if an unquoted integer value is specified, the API converts it to
a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the FACTS
device receiving the of the auxiliary signal model (input; no default
allowed).
Character*12 NAME
name of the FACTS device receiving the of the auxiliary signal model
(input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
invalid ISGNDX value for a FACTS device
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
FACTS device
IERR = 5
model at this index for this FACTS device is
aaa not xxx
IERR = 6
no CONs used in model
IERR = 7
CON number outside of the CON range of this
model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_FCTSAUXMOD_DATA

**Python syntax**: `ierr = change_fctsauxmod_data(fd, isgndx, name, j, rdata, i, idata,`

This API routine is obsolete. It has been replaced by the API routines CHANGE_FCTSAUXMOD_CON,
CHANGE_FCTSAUXMOD_ICON,  and CHANGE_FCTSAUXMOD_CHRICN .
Use this API to change the value of an ICON and/or CON of an auxiliary signal model of a specified FACTS
device.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_FCTSAUXMOD_DATA  FD  ISGNDX  'NAME'  J  RDATA  I  IDATA
'CHDATA'
Python command syntax:
ierr = change_fctsauxmod_data(fd, isgndx, name, j, rdata, i, idata,
chdata)
Fortran command syntax:
CALL CHANGE_FCTSAUXMOD_DATA(FD, ISGNDX, NAME, J, RDATA, I, IDATA, CHDATA,
IERR)
Where:
Integer FD
number of the FACTS device receiving the of the auxiliary signal
model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model, or 0 for no CON change (1 for CON(J), 2 for
CON(J+1), etc.) (input; 0 by default).
Real RDATA
new CON value (input; unchanged).
Integer I
ICON number to change relative to the start of the block of ICONs as-
signed to this model, or 0 for no ICON change (1 for ICON(I), 2 for
ICON(I+1), etc.) (input; 0 by default).
Integer IDATA
new integer ICON value (input; unchanged by default). When a char-
acter value is intended for an ICON value, the IDATA entry is ignored
and the integer ICON is set to 0).
Character*12 CHDATA
new character ICON value (no default allowed if the character ICON is
to be changed). When an integer value is intended for an ICON value,
the CHDATA entry must be either defaulted or specified as either '$$'
or ' '; the character ICON is set to '$$' (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
invalid ISGNDX value for a FACTS device
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
FACTS device
IERR = 5
model at this index for this FACTS device is
aaa not xxx
IERR = 6
no CONs used in model; or
IERR = 6
no input ICONs used in model; or
IERR = 7
CON number outside of the CON range of this
model; or
IERR = 7
ICON number outside of the ICON range of
this model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_FCTSAUXMOD_ICON

**Python syntax**: `ierr = change_fctsauxmod_icon(fd, isgndx, model, j, idata)`

Use this API to change the value of an integer ICON of an auxiliary signal model of a specified FACTS de-
vice. The corresponding character CHRICN is set to '$$'.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_FCTSAUXMOD_ICON  FD  ISGNDX  'MODEL'  J  IDATA
Python command syntax:
ierr = change_fctsauxmod_icon(fd, isgndx, model, j, idata)
Fortran command syntax:
CALL CHANGE_FCTSAUXMOD_ICON(NUM, ISGNDX, MODEL, J, IDATA, IERR)
CALL CHANGE_FCTSAUXMOD_ICON_I(NUM, ISGNDX, MODEL, J, IDATA, IERR)
CALL CHANGE_FCTSAUXMOD_ICON_C(NAME, ISGNDX, MODEL, J, IDATA, IERR)
Where:
Integer or Character*12 FD
quoted name of the FACTS device receiving the of the auxiliary signal
model; if an unquoted integer value is specified, the API converts it to
a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the FACTS
device receiving the of the auxiliary signal model (input; no default
allowed).
Character*12 NAME
name of the FACTS device receiving the of the auxiliary signal model
(input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Integer IDATA
new integer ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 2
FACTS device not found
IERR = 3
invalid ISGNDX value for a FACTS device
IERR = 4
unknown model name
IERR = 5
no auxiliary signal model at this index for this
FACTS device
IERR = 6
model at this index for this FACTS device is
aaa not xxx
IERR = 7
no input ICONs used in model
IERR = 8
ICON number outside of the ICON range of
this model
IERR = 9
prerequisite requirements for API are not met

---

## CHANGE_FCTSAUXMOD_VAR

**Python syntax**: `ierr = change_fctsauxmod_var(fd, isgndx, model, j, rdata)`

Use this API to change the value of a VAR of an auxiliary signal model of a specified FACTS device.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CHANGE_FCTSAUXMOD_VAR  FD  ISGNDX  'MODEL'  J  RDATA
Python command syntax:
ierr = change_fctsauxmod_var(fd, isgndx, model, j, rdata)
Fortran command syntax:
CALL CHANGE_FCTSAUXMOD_VAR(NUM, ISGNDX, MODEL, J, RDATA, IERR)
CALL CHANGE_FCTSAUXMOD_VAR_I(NUM, ISGNDX, MODEL, J, RDATA, IERR)
CALL CHANGE_FCTSAUXMOD_VAR_C(NAME, ISGNDX, MODEL, J, RDATA, IERR)
Where:
Integer or Character*12 FD
quoted name of the FACTS device receiving the of the auxiliary signal
model; if an unquoted integer value is specified, the API converts it to
a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the FACTS
device receiving the of the auxiliary signal model (input; no default
allowed).
Character*12 NAME
name of the FACTS device receiving the of the auxiliary signal model
(input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(J), 2 for VAR(J+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
invalid ISGNDX value for a FACTS device
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
FACTS device
IERR = 5
model at this index for this FACTS device is
aaa not xxx
IERR = 6
no VARs used in model
IERR = 7
VAR number outside of the VAR range of this
model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_MTDCAUXMOD_CHRICN

**Python syntax**: `ierr = change_mtdcauxmod_chricn(dc, isgndx, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of an auxiliary
signal model of a specified multi-terminal dc line. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_MTDCAUXMOD_CHRICN  DC  ISGNDX  'MODEL'  J  'CHDATA'
Python command syntax:
ierr = change_mtdcauxmod_chricn(dc, isgndx, model, j, chdata)
Fortran command syntax:
CALL CHANGE_MTDCAUXMOD_CHRICN(NUM, ISGNDX, MODEL, J, CHDATA, IERR)
CALL CHANGE_MTDCAUXMOD_CHRICN_I(NUM, ISGNDX, MODEL, J, CHDATA, IERR)
CALL CHANGE_MTDCAUXMOD_CHRICN_C(NAME, ISGNDX, MODEL, J, CHDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the multi-terminal dc line receiving the of the aux-
iliary signal model; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the mul-
ti-terminal dc line receiving the of the auxiliary signal model (input;
no default allowed).
Character*12 NAME
name of the multi-terminal dc line receiving the of the auxiliary sig-
nal model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a multi-terminal dc
line
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
multi-terminal dc line
IERR = 5
model at this index for this multi-terminal dc
line is aaa not xxx
IERR = 6
no input ICONs used in model
IERR = 7
ICON number outside of the ICON range of
this model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_MTDCAUXMOD_CON

**Python syntax**: `ierr = change_mtdcauxmod_con(dc, isgndx, model, j, rdata)`

Use this API to change the value of a CON of an auxiliary signal model of a specified multi-terminal dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_MTDCAUXMOD_CON  DC  ISGNDX  'MODEL'  J  RDATA
Python command syntax:
ierr = change_mtdcauxmod_con(dc, isgndx, model, j, rdata)
Fortran command syntax:
CALL CHANGE_MTDCAUXMOD_CON(NUM, ISGNDX, MODEL, J, RDATA, IERR)
CALL CHANGE_MTDCAUXMOD_CON_I(NUM, ISGNDX, MODEL, J, RDATA, IERR)
CALL CHANGE_MTDCAUXMOD_CON_C(NAME, ISGNDX, MODEL, J, RDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the multi-terminal dc line receiving the of the aux-
iliary signal model; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the mul-
ti-terminal dc line receiving the of the auxiliary signal model (input;
no default allowed).
Character*12 NAME
name of the multi-terminal dc line receiving the of the auxiliary sig-
nal model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a multi-terminal dc
line
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
multi-terminal dc line
IERR = 5
model at this index for this multi-terminal dc
line is aaa not xxx
IERR = 6
no CONs used in model
IERR = 7
CON number outside of the CON range of this
model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_MTDCAUXMOD_DATA

**Python syntax**: `ierr = change_mtdcauxmod_data(dc,isgndx,name,j,rdata,i,idata,chdata)`

This API routine is obsolete. It has been replaced by the API routines CHANGE_MTDCAUXMOD_CON,
CHANGE_MTDCAUXMOD_ICON,  and CHANGE_MTDCAUXMOD_CHRICN .
Use this API to change the value of an ICON and/or CON of an auxiliary signal model of a specified mul-
ti-terminal dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_MTDCAUXMOD_DATA  DC  ISGNDX  'NAME'  J  RDATA  I  IDATA
'CHDATA'
Python command syntax:
ierr = change_mtdcauxmod_data(dc,isgndx,name,j,rdata,i,idata,chdata)
Fortran command syntax:
CALL CHANGE_MTDCAUXMOD_DATA(DC, ISGNDX, NAME, J, RDATA, I, IDATA, CHDATA,
IERR)
Where:
Integer DC
number of the multi-terminal dc line receiving the of the auxiliary
signal model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model, or 0 for no CON change (1 for CON(J), 2 for
CON(J+1), etc.) (input; 0 by default).
Real RDATA
new CON value (input; unchanged).
Integer I
ICON number to change relative to the start of the block of ICONs as-
signed to this model, or 0 for no ICON change (1 for ICON(I), 2 for
ICON(I+1), etc.) (input; 0 by default).
Integer IDATA
new integer ICON value (input; unchanged by default). When a char-
acter value is intended for an ICON value, the IDATA entry is ignored
and the integer ICON is set to 0).
Character*12 CHDATA
new character ICON value (no default allowed if the character ICON is
to be changed). When an integer value is intended for an ICON value,
the CHDATA entry must be either defaulted or specified as either '$$'
or ' '; the character ICON is set to '$$' (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a multi-terminal dc
line
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
multi-terminal dc line
IERR = 5
model at this index for this multi-terminal dc
line is aaa not xxx
IERR = 6
no CONs used in model; or
IERR = 6
no input ICONs used in model; or
IERR = 7
CON number outside of the CON range of this
model; or
IERR = 7
ICON number outside of the ICON range of
this model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_MTDCAUXMOD_ICON

**Python syntax**: `ierr = change_mtdcauxmod_icon(dc, isgndx, model, j, idata)`

Use this API to change the value of an integer ICON of an auxiliary signal model of a specified multi-termi-
nal dc line. The corresponding character CHRICN is set to '$$'.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_MTDCAUXMOD_ICON  DC  ISGNDX  'MODEL'  J  IDATA
Python command syntax:
ierr = change_mtdcauxmod_icon(dc, isgndx, model, j, idata)
Fortran command syntax:
CALL CHANGE_MTDCAUXMOD_ICON(NUM, ISGNDX, MODEL, J, IDATA, IERR)
CALL CHANGE_MTDCAUXMOD_ICON_I(NUM, ISGNDX, MODEL, J, IDATA, IERR)
CALL CHANGE_MTDCAUXMOD_ICON_C(NAME, ISGNDX, MODEL, J, IDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the multi-terminal dc line receiving the of the aux-
iliary signal model; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the mul-
ti-terminal dc line receiving the of the auxiliary signal model (input;
no default allowed).
Character*12 NAME
name of the multi-terminal dc line receiving the of the auxiliary sig-
nal model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Integer IDATA
new integer ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a multi-terminal dc
line
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
multi-terminal dc line
IERR = 5
model at this index for this multi-terminal dc
line is aaa not xxx
IERR = 6
no input ICONs used in model
IERR = 7
ICON number outside of the ICON range of
this model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_MTDCAUXMOD_VAR

**Python syntax**: `ierr = change_mtdcauxmod_var(dc, isgndx, model, j, rdata)`

Use this API to change the value of a VAR of an auxiliary signal model of a specified multi-terminal dc line.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CHANGE_MTDCAUXMOD_VAR  DC  ISGNDX  'MODEL'  J  RDATA
Python command syntax:
ierr = change_mtdcauxmod_var(dc, isgndx, model, j, rdata)
Fortran command syntax:
CALL CHANGE_MTDCAUXMOD_VAR(NUM, ISGNDX, MODEL, J, RDATA, IERR)
CALL CHANGE_MTDCAUXMOD_VAR_I(NUM, ISGNDX, MODEL, J, RDATA, IERR)
CALL CHANGE_MTDCAUXMOD_VAR_C(NAME, ISGNDX, MODEL, J, RDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the multi-terminal dc line receiving the of the aux-
iliary signal model; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the mul-
ti-terminal dc line receiving the of the auxiliary signal model (input;
no default allowed).
Character*12 NAME
name of the multi-terminal dc line receiving the of the auxiliary sig-
nal model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(J), 2 for VAR(J+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a multi-terminal dc
line
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
multi-terminal dc line
IERR = 5
model at this index for this multi-terminal dc
line is aaa not xxx
IERR = 6
no VARs used in model
IERR = 7
VAR number outside of the VAR range of this
model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_TTDCAUXMOD_CHRICN

**Python syntax**: `ierr = change_ttdcauxmod_chricn(dc, isgndx, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of an auxiliary
signal model of a specified two-terminal dc line. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_TTDCAUXMOD_CHRICN  DC  ISGNDX  'MODEL'  J  'CHDATA'
Python command syntax:
ierr = change_ttdcauxmod_chricn(dc, isgndx, model, j, chdata)
Fortran command syntax:
CALL CHANGE_TTDCAUXMOD_CHRICN(NUM, ISGNDX, MODEL, J, CHDATA, IERR)
CALL CHANGE_TTDCAUXMOD_CHRICN_I(NUM, ISGNDX, MODEL, J, CHDATA, IERR)
CALL CHANGE_TTDCAUXMOD_CHRICN_C(NAME, ISGNDX, MODEL, J, CHDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the two-terminal dc line receiving the of the auxil-
iary signal model; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the two-
terminal dc line receiving the of the auxiliary signal model (input; no
default allowed).
Character*12 NAME
name of the two-terminal dc line receiving the of the auxiliary signal
model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a two-terminal dc
line
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
two-terminal dc line
IERR = 5
model at this index for this two-terminal dc
line is aaa not xxx
IERR = 6
no input ICONs used in model
IERR = 7
ICON number outside of the ICON range of
this model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_TTDCAUXMOD_CON

**Python syntax**: `ierr = change_ttdcauxmod_con(dc, isgndx, model, j, rdata)`

Use this API to change the value of a CON of an auxiliary signal model of a specified two-terminal dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_TTDCAUXMOD_CON  DC  ISGNDX  'MODEL'  J  RDATA
Python command syntax:
ierr = change_ttdcauxmod_con(dc, isgndx, model, j, rdata)
Fortran command syntax:
CALL CHANGE_TTDCAUXMOD_CON( NUM, ISGNDX, MODEL, J, RDATA, IERR)
CALL CHANGE_TTDCAUXMOD_CON_I(NUM, ISGNDX, MODEL, J, RDATA, IERR)
CALL CHANGE_TTDCAUXMOD_CON_C(NAME, ISGNDX, MODEL, J, RDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the two-terminal dc line receiving the of the auxil-
iary signal model; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the two-
terminal dc line receiving the of the auxiliary signal model (input; no
default allowed).
Character*12 NAME
name of the two-terminal dc line receiving the of the auxiliary signal
model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a two-terminal dc
line
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
two-terminal dc line
IERR = 5
model at this index for this two-terminal dc
line is aaa not xxx
IERR = 6
no CONs used in model
IERR = 7
CON number outside of the CON range of this
model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_TTDCAUXMOD_DATA

**Python syntax**: `ierr = change_ttdcauxmod_data(dc,isgndx,name,j,rdata,i,idata,chdata)`

This API routine is obsolete. It has been replaced by the API routines CHANGE_TTDCAUXMOD_CON,
CHANGE_TTDCAUXMOD_ICON,  and CHANGE_TTDCAUXMOD_CHRICN .
Use this API to change the value of an ICON and/or CON of an auxiliary signal model of a specified two-ter-
minal dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_TTDCAUXMOD_DATA  DC  ISGNDX  'NAME'  J  RDATA  I  IDATA
'CHDATA'
Python command syntax:
ierr = change_ttdcauxmod_data(dc,isgndx,name,j,rdata,i,idata,chdata)
Fortran command syntax:
CALL CHANGE_TTDCAUXMOD_DATA(DC, ISGNDX, NAME, J, RDATA, I, IDATA, CHDATA,
IERR)
Where:
Integer DC
number of the two-terminal dc line receiving the of the auxiliary sig-
nal model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model, or 0 for no CON change (1 for CON(J), 2 for
CON(J+1), etc.) (input; 0 by default).
Real RDATA
new CON value (input; unchanged).
Integer I
ICON number to change relative to the start of the block of ICONs as-
signed to this model, or 0 for no ICON change (1 for ICON(I), 2 for
ICON(I+1), etc.) (input; 0 by default).
Integer IDATA
new integer ICON value (input; unchanged by default). When a char-
acter value is intended for an ICON value, the IDATA entry is ignored
and the integer ICON is set to 0).
Character*12 CHDATA
new character ICON value (no default allowed if the character ICON is
to be changed). When an integer value is intended for an ICON value,
the CHDATA entry must be either defaulted or specified as either '$$'
or ' '; the character ICON is set to '$$' (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a two-terminal dc
line
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
two-terminal dc line
IERR = 5
model at this index for this two-terminal dc
line is aaa not xxx
IERR = 6
no CONs used in model
IERR = 6
no input ICONs used in model
IERR = 7
CON number outside of the CON range of this
model
IERR = 7
ICON number outside of the ICON range of
this model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_TTDCAUXMOD_ICON

**Python syntax**: `ierr = change_ttdcauxmod_icon(dc, isgndx, model, j, idata)`

Use this API to change the value of an integer ICON of an auxiliary signal model of a specified two-terminal
dc line. The corresponding character CHRICN is set to '$$'.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_TTDCAUXMOD_ICON  DC  ISGNDX  'MODEL'  J  IDATA
Python command syntax:
ierr = change_ttdcauxmod_icon(dc, isgndx, model, j, idata)
Fortran command syntax:
CALL CHANGE_TTDCAUXMOD_ICON(NUM, ISGNDX, MODEL, J, IDATA, IERR)
CALL CHANGE_TTDCAUXMOD_ICON_I(NUM, ISGNDX, MODEL, J, IDATA, IERR)
CALL CHANGE_TTDCAUXMOD_ICON_C(NAME, ISGNDX, MODEL, J, IDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the two-terminal dc line receiving the of the auxil-
iary signal model; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the two-
terminal dc line receiving the of the auxiliary signal model (input; no
default allowed).
Character*12 NAME
name of the two-terminal dc line receiving the of the auxiliary signal
model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Integer IDATA
new integer ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a two-terminal dc
line
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
two-terminal dc line
IERR = 5
model at this index for this two-terminal dc
line is aaa not xxx
IERR = 6
no input ICONs used in model
IERR = 7
ICON number outside of the ICON range of
this model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_TTDCAUXMOD_VAR

**Python syntax**: `ierr = change_ttdcauxmod_var(dc, isgndx, model, j, rdata)`

Use this API to change the value of a VAR of an auxiliary signal model of a specified two-terminal dc line.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CHANGE_TTDCAUXMOD_VAR  DC  ISGNDX  'MODEL'  J  RDATA
Python command syntax:
ierr = change_ttdcauxmod_var(dc, isgndx, model, j, rdata)
Fortran command syntax:
CALL CHANGE_TTDCAUXMOD_VAR(NUM, ISGNDX, MODEL, J, RDATA, IERR)
CALL CHANGE_TTDCAUXMOD_VAR_I(NUM, ISGNDX, MODEL, J, RDATA, IERR)
CALL CHANGE_TTDCAUXMOD_VAR_C(NAME, ISGNDX, MODEL, J, RDATA, IERR)
Where:
Integer or Character*12 DC
quoted name of the two-terminal dc line receiving the of the auxil-
iary signal model; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the two-
terminal dc line receiving the of the auxiliary signal model (input; no
default allowed).
Character*12 NAME
name of the two-terminal dc line receiving the of the auxiliary signal
model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(J), 2 for VAR(J+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a two-terminal dc
line
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
two-terminal dc line
IERR = 5
model at this index for this two-terminal dc
line is aaa not xxx
IERR = 6
no VARs used in model
IERR = 7
VAR number outside of the VAR range of this
model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_VSDCAUXMOD_CHRICN

**Python syntax**: `ierr = change_vsdcauxmod_chricn(dcname, isgndx, model, j, chdata)`

Use this API to change the value of a character ICON (i.e., an element of the CHRICN array) of an auxiliary
signal model of a specified VSC dc line. The corresponding integer ICON is set to 0.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_VSDCAUXMOD_CHRICN  'DCNAME'  ISGNDX  'MODEL'  J  'CHDATA'
Python command syntax:
ierr = change_vsdcauxmod_chricn(dcname, isgndx, model, j, chdata)
Fortran command syntax:
CALL CHANGE_VSDCAUXMOD_CHRICN(DCNAME,ISGNDX,MODEL,J,CHDATA,IERR)
Where:
Character*12 DCNAME
name of the VSC dc line receiving the of the auxiliary signal model
(input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Character*12 CHDATA
new character ICON value (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a VSC dc line
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
VSC dc line
IERR = 5
model at this index for this VSC dc line is aaa
not xxx
IERR = 6
no input ICONs used in model
IERR = 7
ICON number outside of the ICON range of
this model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_VSDCAUXMOD_CON

**Python syntax**: `ierr = change_vsdcauxmod_con(dcname, isgndx, model, j, rdata)`

Use this API to change the value of a CON of an auxiliary signal model of a specified VSC dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_VSDCAUXMOD_CON  'DCNAME'  ISGNDX  'MODEL'  J  RDATA
Python command syntax:
ierr = change_vsdcauxmod_con(dcname, isgndx, model, j, rdata)
Fortran command syntax:
CALL CHANGE_VSDCAUXMOD_CON(DCNAME, ISGNDX, MODEL, J, RDATA, IERR)
Where:
Character*12 DCNAME
name of the VSC dc line receiving the of the auxiliary signal model
(input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model (1 for CON(J), 2 for CON(J+1), etc.) (input; no
default allowed).
Real RDATA
new CON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a VSC dc line
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
VSC dc line
IERR = 5
model at this index for this VSC dc line is aaa
not xxx
IERR = 6
no CONs used in model
IERR = 7
CON number outside of the CON range of this
model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_VSDCAUXMOD_DATA

**Python syntax**: `ierr = change_vsdcauxmod_data(dcname,isgndx,name,j,rdata,i,idata,chdata)`

This API routine is obsolete. It has been replaced by the API routines CHANGE_VSDCAUXMOD_CON,
CHANGE_VSDCAUXMOD_ICON,  and CHANGE_VSDCAUXMOD_CHRICN .
Use this API to change the value of an ICON and/or CON of an auxiliary signal model of a specified VSC dc
line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_VSDCAUXMOD_DATA  'DCNAME'  ISGNDX  'NAME'  J  RDATA  I  IDATA
'CHDATA'
Python command syntax:
ierr = change_vsdcauxmod_data(dcname,isgndx,name,j,rdata,i,idata,chdata)
Fortran command syntax:
CALL CHANGE_VSDCAUXMOD_DATA(DCNAME, ISGNDX, NAME, J, RDATA, I, IDATA,
CHDATA, IERR)
Where:
Character*12 DCNAME
name of the VSC dc line receiving the of the auxiliary signal model
(input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 NAME
model name (input; no default allowed).
Integer J
CON number to change relative to the start of the block of CONs as-
signed to this model, or 0 for no CON change (1 for CON(J), 2 for
CON(J+1), etc.) (input; 0 by default).
Real RDATA
new CON value (input; unchanged).
Integer I
ICON number to change relative to the start of the block of ICONs as-
signed to this model, or 0 for no ICON change (1 for ICON(I), 2 for
ICON(I+1), etc.) (input; 0 by default).
Integer IDATA
new integer ICON value (input; unchanged by default). When a char-
acter value is intended for an ICON value, the IDATA entry is ignored
and the integer ICON is set to 0).
Character*12 CHDATA
new character ICON value (no default allowed if the character ICON is
to be changed). When an integer value is intended for an ICON value,
the CHDATA entry must be either defaulted or specified as either '$$'
or ' '; the character ICON is set to '$$' (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a VSC dc line
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
VSC dc line
IERR = 5
model at this index for this VSC dc line is aaa
not xxx
IERR = 6
no CONs used in model
IERR = 6
no input ICONs used in model
IERR = 7
CON number outside of the CON range of this
model
IERR = 7
ICON number outside of the ICON range of
this model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_VSDCAUXMOD_ICON

**Python syntax**: `ierr = change_vsdcauxmod_icon(dcname, isgndx, model, j, idata)`

Use this API to change the value of an integer ICON of an auxiliary signal model of a specified VSC dc line.
The corresponding character CHRICN is set to '$$'.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CHANGE_VSDCAUXMOD_ICON  'DCNAME'  ISGNDX  'MODEL'  J  IDATA
Python command syntax:
ierr = change_vsdcauxmod_icon(dcname, isgndx, model, j, idata)
Fortran command syntax:
CALL CHANGE_VSDCAUXMOD_ICON(DCNAME, ISGNDX, MODEL, J, IDATA, IERR)
Where:
Character*12 DCNAME
name of the VSC dc line receiving the of the auxiliary signal model
(input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
ICON number to change relative to the start of the block of ICONs as-
signed to this model (1 for ICON(I), 2 for ICON(I+1), etc.) (input; no
default allowed).
Integer IDATA
new integer ICON value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a VSC dc line
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
VSC dc line
IERR = 5
model at this index for this VSC dc line is aaa
not xxx
IERR = 6
no input ICONs used in model
IERR = 7
ICON number outside of the ICON range of
this model
IERR = 8
prerequisite requirements for API are not met

---

## CHANGE_VSDCAUXMOD_VAR

**Python syntax**: `ierr = change_vsdcauxmod_var(dcname, isgndx, model, j, rdata)`

Use this API to change the value of a VAR of an auxiliary signal model of a specified VSC dc line.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CHANGE_VSDCAUXMOD_VAR  'DCNAME'  ISGNDX  'MODEL'  J  RDATA
Python command syntax:
ierr = change_vsdcauxmod_var(dcname, isgndx, model, j, rdata)
Fortran command syntax:
CALL CHANGE_VSDCAUXMOD_VAR(DCNAME, ISGNDX, MODEL, J, RDATA, IERR)
Where:
Character*12 DCNAME
name of the VSC dc line receiving the of the auxiliary signal model
(input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Character*16 MODEL
model name (input; no default allowed).
Integer J
VAR number to change relative to the start of the block of VARs as-
signed to this model (1 for VAR(J), 2 for VAR(J+1), etc.) (input; no de-
fault allowed).
Real RDATA
new VAR value (input; unchanged).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a VSC dc line
IERR = 3
unknown model name
IERR = 4
no auxiliary signal model at this index for this
VSC dc line
IERR = 5
model at this index for this VSC dc line is aaa
not xxx
IERR = 6
no VARs used in model
IERR = 7
VAR number outside of the VAR range of this
model
IERR = 8
prerequisite requirements for API are not met

---

## FCTSAUXMOD_REMOVE

**Python syntax**: `ierr = fctsauxmod_remove(fd, isgndx)`

Use this API to remove an auxiliary signal model from the specified injection point of a designated FACTS
device.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_FCTSAUXMOD_REMOVE  FD  ISGNDX
Python command syntax:
ierr = fctsauxmod_remove(fd, isgndx)
Fortran command syntax:
CALL FCTSAUXMOD_REMOVE(NUM, ISGNDX, IERR)
CALL FCTSAUXMOD_REMOVE_I(NUM, ISGNDX, IERR)
CALL FCTSAUXMOD_REMOVE_C(NAME, ISGNDX, IERR)
Where:
Integer or Character*12 FD
quoted name of the FACTS device receiving the of the auxiliary signal
model; if an unquoted integer value is specified, the API converts it to
a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the FACTS
device receiving the of the auxiliary signal model (input; no default
allowed).
Character*12 NAME
name of the FACTS device receiving the of the auxiliary signal model
(input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
invalid ISGNDX value for a FACTS device
IERR = 3
no auxiliary signal model at this index for this
FACTS device
IERR = 4
prerequisite requirements for API are not met

---

## FCTSAUXMOD_STATUS

**Python syntax**: `ierr = fctsauxmod_status(fd, isgndx, status)`

Use this API to change the status of the auxiliary signal model at the specified injection point of a designat-
ed FACTS device.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_FCTSAUXMOD_STATUS  FD  ISGNDX  STATUS
Python command syntax:
ierr = fctsauxmod_status(fd, isgndx, status)
Fortran command syntax:
CALL FCTSAUXMOD_STATUS(NUM
, ISGNDX, STATUS, IERR)
CALL FCTSAUXMOD_STATUS_I(NUM, ISGNDX, STATUS, IERR)
CALL FCTSAUXMOD_STATUS_C(NAME, ISGNDX, STATUS, IERR)
Where:
Integer or Character*12 FD
quoted name of the FACTS device receiving the of the auxiliary signal
model; if an unquoted integer value is specified, the API converts it to
a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the FACTS
device receiving the of the auxiliary signal model (input; no default
allowed).
Character*12 NAME
name of the FACTS device receiving the of the auxiliary signal model
(input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
FACTS device not found
IERR = 2
invalid ISGNDX value for a FACTS device
IERR = 3
no auxiliary signal model at this index for this
FACTS device
IERR = 4
invalid STATUS value
IERR = 5
prerequisite requirements for API are not met

---

## MTDCAUXMOD_REMOVE

**Python syntax**: `ierr = mtdcauxmod_remove(dc, isgndx)`

Use this API to remove an auxiliary signal model from the specified auxiliary signal index of the designated
multi-terminal dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_MTDCAUXMOD_REMOVE  DC  ISGNDX
Python command syntax:
ierr = mtdcauxmod_remove(dc, isgndx)
Fortran command syntax:
CALL MTDCAUXMOD_REMOVE(NUM, ISGNDX, IERR)
CALL MTDCAUXMOD_REMOVE_I(NUM, ISGNDX, IERR)
CALL MTDCAUXMOD_REMOVE_C(NAME, ISGNDX, IERR)
Where:
Integer or Character*12 DC
quoted name of the multi-terminal dc line receiving the of the aux-
iliary signal model; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the mul-
ti-terminal dc line receiving the of the auxiliary signal model (input;
no default allowed).
Character*12 NAME
name of the multi-terminal dc line receiving the of the auxiliary sig-
nal model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a multi-terminal dc
line
IERR = 3
no auxiliary signal model at this index for this
multi-terminal dc line
IERR = 4
prerequisite requirements for API are not met

---

## MTDCAUXMOD_STATUS

**Python syntax**: `ierr = mtdcauxmod_status(dc, isgndx, status)`

Use this API to change the status of the auxiliary signal model at the specified auxiliary signal index of the
designated multi-terminal dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_MTDCAUXMOD_STATUS  DC  ISGNDX  STATUS
Python command syntax:
ierr = mtdcauxmod_status(dc, isgndx, status)
Fortran command syntax:
CALL MTDCAUXMOD_STATUS(NUM, ISGNDX, STATUS, IERR)
CALL MTDCAUXMOD_STATUS_I(NUM, ISGNDX, STATUS, IERR)
CALL MTDCAUXMOD_STATUS_C(NAME, ISGNDX, STATUS, IERR)
Where:
Integer or Character*12 DC
quoted name of the multi-terminal dc line receiving the of the aux-
iliary signal model; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the mul-
ti-terminal dc line receiving the of the auxiliary signal model (input;
no default allowed).
Character*12 NAME
name of the multi-terminal dc line receiving the of the auxiliary sig-
nal model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a multi-terminal dc
line
IERR = 3
no auxiliary signal model at this index for this
multi-terminal dc line
IERR = 4
invalid STATUS value
IERR = 5
prerequisite requirements for API are not met

---

## TTDCAUXMOD_REMOVE

**Python syntax**: `ierr = ttdcauxmod_remove(dc, isgndx)`

Use this API to remove an auxiliary signal model from the specified injection point of the designated two-
terminal dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_TTDCAUXMOD_REMOVE  DC  ISGNDX
Python command syntax:
ierr = ttdcauxmod_remove(dc, isgndx)
Fortran command syntax:
CALL TTDCAUXMOD_REMOVE(NUM, ISGNDX, IERR)
CALL TTDCAUXMOD_REMOVE_I(NUM, ISGNDX, IERR)
CALL TTDCAUXMOD_REMOVE_C(NAME, ISGNDX, IERR)
Where:
Integer or Character*12 DC
quoted name of the two-terminal dc line receiving the of the auxil-
iary signal model; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the two-
terminal dc line receiving the of the auxiliary signal model (input; no
default allowed).
Character*12 NAME
name of the two-terminal dc line receiving the of the auxiliary signal
model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a two-terminal dc
line
IERR = 3
no auxiliary signal model at this index for this
two-terminal dc line
IERR = 4
prerequisite requirements for API are not met

---

## TTDCAUXMOD_STATUS

**Python syntax**: `ierr = ttdcauxmod_status(dc, isgndx, status)`

Use this API to change the status of the auxiliary signal model at the specified injection point of the desig-
nated two-terminal dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_TTDCAUXMOD_STATUS  DC  ISGNDX  STATUS
Python command syntax:
ierr = ttdcauxmod_status(dc, isgndx, status)
Fortran command syntax:
CALL TTDCAUXMOD_STATUS(NUM, ISGNDX, STATUS, IERR)
CALL TTDCAUXMOD_STATUS_I(NUM, ISGNDX, STATUS, IERR)
CALL TTDCAUXMOD_STATUS_C(NAME, ISGNDX, STATUS, IERR)
Where:
Integer or Character*12 DC
quoted name of the two-terminal dc line receiving the of the auxil-
iary signal model; if an unquoted integer value is specified, the API
converts it to a left-justified name (input; no default allowed).
Integer NUM
number (which the API converts to a left-justified name) of the two-
terminal dc line receiving the of the auxiliary signal model (input; no
default allowed).
Character*12 NAME
name of the two-terminal dc line receiving the of the auxiliary signal
model (input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 2
dc line not found
IERR = 3
invalid ISGNDX value for a two-terminal dc
line
IERR = 4
no auxiliary signal model at this index for this
two-terminal dc line
IERR = 5
invalid STATUS value
IERR = 6
prerequisite requirements for API are not met

---

## VSDCAUXMOD_REMOVE

**Python syntax**: `ierr = vsdcauxmod_remove(dcname, isgndx)`

Use this API to remove an auxiliary signal model from the specified injection point of the designated VSC
dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_VSDCAUXMOD_REMOVE  'DCNAME'  ISGNDX
Python command syntax:
ierr = vsdcauxmod_remove(dcname, isgndx)
Fortran command syntax:
CALL VSDCAUXMOD_REMOVE(DCNAME, ISGNDX, IERR)
Where:
Character*12 DCNAME
name of the VSC dc line receiving the of the auxiliary signal model
(input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
dc line not found
IERR = 2
invalid ISGNDX value for a VSC dc line
IERR = 3
no auxiliary signal model at this index for this
VSC dc line
IERR = 4
prerequisite requirements for API are not met

---

## VSDCAUXMOD_STATUS

**Python syntax**: `ierr = vsdcauxmod_status(dcname, isgndx, status)`

Use this API to change the status of the auxiliary signal model at the specified injection point of the desig-
nated VSC dc line.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_VSDCAUXMOD_STATUS  'DCNAME'  ISGNDX  STATUS
Python command syntax:
ierr = vsdcauxmod_status(dcname, isgndx, status)
Fortran command syntax:
CALL VSDCAUXMOD_STATUS(DCNAME, ISGNDX, STATUS, IERR)
Where:
Character*12 DCNAME
name of the VSC dc line receiving the of the auxiliary signal model
(input; no default allowed).
Integer ISGNDX
auxiliary signal injection point number, or the auxiliary signal index
(input; 1 by default).
Integer STATUS
new model status (input; 1 by default).
STATUS = 0
out-of-service
STATUS = 1
in-service
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
VSC dc line not found
IERR = 2
invalid ISGNDX value for a VSC dc line
IERR = 3
no auxiliary signal model at this index for this
VSC dc line
IERR = 4
invalid STATUS value
IERR = 5
prerequisite requirements for API are not met

---

## DIST_3PHASE_BUS_FAULT

**Python syntax**: `ierr = dist_3phase_bus_fault(ibus, node, units, basekv, values)`

8.14. Set Disturbance
Set Disturbance, contains API routines for applying and removing disturbances during dynamics simulations.
Use this API to apply a three phase fault at a bus during dynamic simulations.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_DIST_3PHASE_BUS_FAULT  IBUS  NODE  UNITS  BASEKV  VALUES(1)  VALUES(2)
Python command syntax:
ierr = dist_3phase_bus_fault(ibus, node, units, basekv, values)
Fortran command syntax:
CALL DIST_3PHASE_BUS_FAULT(IBUS, NODE, UNITS, BASEKV, VALUES, IERR)
Where:
Integer IBUS
bus number of the bus at which the fault is to be placed (input; no
default allowed).
Integer NODE
node number of a substation node connected to the specified bus;
this defines the bus section to be faulted. If 0 is specified for a bus in
a substation, the 'parent' bus is faulted; 0 must be specified for a bus
that is not in a substation (input; 0 by default).
Integer UNITS
units in which fault admittance or impedance is specified in VALUES
(input; 1 by default).
UNITS = 1
admittance in MVA
UNITS = 2
admittance in mhos
UNITS = 3
impedance in ohms
Real BASEKV
base voltage in kV used to calculate the per unit fault admittance if
UNITS is 2 or 3; ignored if UNITS is 1. If BASEKV is specified as 0.0,
the base voltage of bus IBUS is used (input; 0.0).
Real VALUES (2)
array of 2 elements specifying (input).
VALUES(1)
real component of the complex fault admit-
tance or impedance according to the value
specified for UNITS (0.0 by default)
VALUES(2)
reactive component of the complex fault ad-
mittance or impedance according to the val-
ue specified for UNITS (-2.0E11 by default)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
STRT or MSTR has not been successfully exe-
cuted
IERR = 2
fixed bus shunt table is full
IERR = 3
bus is out-of-service
IERR = 4
invalid UNITS value
IERR = 5
invalid BASEKV value (<0.0)
IERR = 6
both BASEKV and the base voltage of bus
IBUS are 0.0
IERR = 7
invalid bus number
IERR = 8
bus not found
IERR = 9
invalid node number
IERR = 10
bus does not belong to a substation
IERR = 11
node not found in the substation of this bus
IERR = 12
node is not connected to any bus section of
this bus
IERR = 13
prerequisite requirements for API are not met

---

## DIST_3WIND_CLOSE

**Python syntax**: `ierr = dist_3wind_close(ibus, jbus, kbus, id)`

Use this API to set a three-winding transformer to in-service during dynamic simulations.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DIST_3WIND_CLOSE  IBUS  JBUS  KBUS  'ID'
Python command syntax:
ierr = dist_3wind_close(ibus, jbus, kbus, id)
Fortran command syntax:
CALL DIST_3WIND_CLOSEAPI(IBUS, JBUS, KBUS, ID, IERR)
Where:
Integer IBUS
bus number of one of the buses (input; no default allowed).
Integer JBUS
bus number of one of the other buses (input; no default allowed).
Integer KBUS
bus number of the third bus (input; no default allowed).
Character*2 ID
circuit identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
STRT or MSTR has not been successfully exe-
cuted
IERR = 2
bus not found
IERR = 3
three-winding transformer not found
IERR = 4
three-winding transformer is already in-ser-
vice
IERR = 5
bus is out-of-service
IERR = 6
prerequisite requirements for API are not met

---

## DIST_3WIND_FAULT

**Python syntax**: `ierr = dist_3wind_fault(ibus,jbus,kbus,id,units,basekv,values)`

Use this API to apply a fault at the IBUS end of a three-winding transformer during dynamic simulations.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DIST_3WIND_FAULT  IBUS  JBUS  KBUS  'ID'  UNITS  BASEKV  VALUES(1)
VALUES(2)
Python command syntax:
ierr = dist_3wind_fault(ibus,jbus,kbus,id,units,basekv,values)
Fortran command syntax:
CALL DIST_3WIND_FAULTAPI(IBUS,JBUS,KBUS,ID,UNITS,BASEKV,VALUES,IERR)
Where:
Integer IBUS
bus number of the bus at which the fault is to be placed (input; no
default allowed).
Integer JBUS
bus number of one of the other buses (input; no default allowed).
Integer KBUS
bus number of the third bus (input; no default allowed).
Character*2 ID
circuit identifier (input; '1' by default).
Integer UNITS
units in which fault admittance or impedance is specified in VALUES
(input; 1 by default).
UNITS = 1
admittance in MVA
UNITS = 2
admittance in mhos
UNITS = 3
impedance in ohms
Real BASEKV
base voltage in kV used to calculate the per unit fault admittance if
UNITS is 2 or 3; ignored if UNITS is 1. If BASEKV is specified as 0.0,
the base voltage of bus IBUS is used (input; 0.0).
Real VALUES (2)
array of 2 elements specifying (input).
VALUES(1)
real component of the complex fault admit-
tance or impedance according to the value
specified for UNITS (0.0 by default)
VALUES(2)
reactive component of the complex fault ad-
mittance or impedance according to the val-
ue specified for UNITS (-2.0E11 by default)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
STRT or MSTR has not been successfully exe-
cuted
IERR = 2
bus not found
IERR = 3
three-winding transformer not found
IERR = 4
three-winding transformer winding is out-of-
service
IERR = 5
invalid UNITS value
IERR = 6
invalid BASEKV value (<0.0)
IERR = 7
both BASEKV and the base voltage of bus
IBUS are 0.0
IERR = 8
prerequisite requirements for API are not met

---

## DIST_3WIND_TRIP

**Python syntax**: `ierr = dist_3wind_trip(ibus, jbus, kbus, id)`

Use this API to set a three-winding transformer to out-of-service during dynamic simulations.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DIST_3WIND_TRIP  IBUS  JBUS  KBUS  'ID'
Python command syntax:
ierr = dist_3wind_trip(ibus, jbus, kbus, id)
Fortran command syntax:
CALL DIST_3WIND_TRIPAPI(IBUS, JBUS, KBUS, ID, IERR)
Where:
Integer IBUS
bus number of one of the buses (input; no default allowed).
Integer JBUS
bus number of one of the other buses (input; no default allowed).
Integer KBUS
bus number of the third bus (input; no default allowed).
Character*2 ID
circuit identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
STRT or MSTR has not been successfully exe-
cuted
IERR = 2
bus not found
IERR = 3
three-winding transformer not found
IERR = 4
three-winding transformer is already out-of-
service
IERR = 5
prerequisite requirements for API are not met

---

## DIST_BRANCH_CLOSE

**Python syntax**: `ierr = dist_branch_close(ibus, jbus, id)`

Use this API to set a non-transformer branch or a two-winding transformer to in-service during dynamic
simulations.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DIST_BRANCH_CLOSE  IBUS  JBUS  'ID'
Python command syntax:
ierr = dist_branch_close(ibus, jbus, id)
Fortran command syntax:
CALL DIST_BRANCH_CLOSEAPI(IBUS, JBUS, ID, IERR)
Where:
Integer IBUS
bus number of one of the buses (input; no default allowed).
Integer JBUS
bus number of the other bus (input; no default allowed).
Character*2 ID
circuit identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
STRT or MSTR has not been successfully exe-
cuted
IERR = 2
bus not found
IERR = 3
branch not found
IERR = 4
branch is already in-service
IERR = 5
bus is out-of-service
IERR = 6
prerequisite requirements for API are not met

---

## DIST_BRANCH_FAULT

**Python syntax**: `ierr = dist_branch_fault(ibus, jbus, id, units, basekv, values)`

Use this API to apply a fault at the IBUS end of a non-transformer branch or a two-winding transformer dur-
ing dynamic simulations.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DIST_BRANCH_FAULT  IBUS  JBUS  'ID'  UNITS  BASEKV  VALUES(1)
VALUES(2)
Python command syntax:
ierr = dist_branch_fault(ibus, jbus, id, units, basekv, values)
Fortran command syntax:
CALL DIST_BRANCH_FAULTAPI(IBUS,JBUS,ID,UNITS,BASEKV,VALUES,IERR)
Where:
Integer IBUS
bus number of the bus at which the fault is to be placed (input; no
default allowed).
Integer JBUS
bus number of the other bus (input; no default allowed).
Character*2 ID
circuit identifier (input; '1' by default).
Integer UNITS
units in which fault admittance or impedance is specified in VALUES
(input; 1 by default).
UNITS = 1
admittance in MVA
UNITS = 2
admittance in mhos
UNITS = 3
impedance in ohms
Real BASEKV
base voltage in kV used to calculate the per unit fault admittance if
UNITS is 2 or 3; ignored if UNITS is 1. If BASEKV is specified as 0.0,
the base voltage of bus IBUS is used (input; 0.0).
Real VALUES (2)
array of 2 elements specifying (input).
VALUES(1)
real component of the complex fault admit-
tance or impedance according to the value
specified for UNITS (0.0 by default)
VALUES(2)
reactive component of the complex fault ad-
mittance or impedance according to the val-
ue specified for UNITS (-2.0E11 by default)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
STRT or MSTR has not been successfully exe-
cuted
IERR = 2
bus not found
IERR = 3
branch not found
IERR = 4
branch is out-of-service
IERR = 5
invalid UNITS value
IERR = 6
invalid BASEKV value (<0.0)
IERR = 7
both BASEKV and the base voltage of bus
IBUS are 0.0
IERR = 8
prerequisite requirements for API are not met

---

## DIST_BRANCH_TRIP

**Python syntax**: `ierr = dist_branch_trip(ibus, jbus, id)`

Use this API to set a non-transformer branch or a two-winding transformer to out-of-service during dynam-
ic simulations.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DIST_BRANCH_TRIP  IBUS  JBUS  'ID'
Python command syntax:
ierr = dist_branch_trip(ibus, jbus, id)
Fortran command syntax:
CALL DIST_BRANCH_TRIPAPI(IBUS, JBUS, ID, IERR)
Where:
Integer IBUS
bus number of one of the buses (input; no default allowed).
Integer JBUS
bus number of the other bus (input; no default allowed).
Character*2 ID
circuit identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
STRT or MSTR has not been successfully exe-
cuted
IERR = 2
bus not found
IERR = 3
branch not found
IERR = 4
branch is already out-of-service
IERR = 5
prerequisite requirements for API are not met

---

## DIST_BUS_FAULT

**Python syntax**: `ierr = dist_bus_fault(ibus, units, basekv, values)`

This API routine is obsolete. It has been replaced by the API routine  dist_3phase_bus_fault .
Use this API to apply a fault at a bus during dynamic simulations.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DIST_BUS_FAULT  IBUS  UNITS  BASEKV  VALUES(1)  VALUES(2)
Python command syntax:
ierr = dist_bus_fault(ibus, units, basekv, values)
Fortran command syntax:
CALL DIST_BUS_FAULTAPI(IBUS, UNITS, BASEKV, VALUES, IERR)
Where:
Integer IBUS
bus number of the bus at which the fault is to be placed (input; no
default allowed).
Integer UNITS
units in which fault admittance or impedance is specified in VALUES
(input; 1 by default).
UNITS = 1
admittance in MVA
UNITS = 2
admittance in mhos
UNITS = 3
impedance in ohms
Real BASEKV
base voltage in kV used to calculate the per unit fault admittance if
UNITS is 2 or 3; ignored if UNITS is 1. If BASEKV is specified as 0.0,
the base voltage of bus IBUS is used (input; 0.0).
Real VALUES (2)
array of 2 elements specifying (input).
VALUES(1)
real component of the complex fault admit-
tance or impedance according to the value
specified for UNITS (0.0 by default)
VALUES(2)
reactive component of the complex fault ad-
mittance or impedance according to the val-
ue specified for UNITS (-2.0E11 by default)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
as in DIST_3PHASE_BUS_FAULT

---

## DIST_BUS_FAULT_2

**Python syntax**: `ierr = dist_bus_fault_2(units, basekv, options, values)`

This API routine is obsolete. It has been replaced by the API routine  dist_bus_fault_3 .
Use this API to apply a fault at a bus during dynamic simulations.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_DIST_BUS_FAULT_2  UNITS BASEKV OPTIONS(1)..OPTIONS(4)
VALUES(1)..VALUES(6)
Python command syntax:
ierr = dist_bus_fault_2(units, basekv, options, values)
Fortran command syntax:
CALL DIST_BUS_FAULT_2(UNITS, BASEKV, OPTIONS, VALUES, IERR)
Where:
Integer UNITS
units in which fault admittance or impedance is specified in VALUES
(input; 1 by default).
UNITS = 1
admittance in MVA
UNITS = 2
admittance in mhos
UNITS = 3
impedance in ohms
Real BASEKV
base voltage in kV used to calculate the per unit fault admittance if
UNITS is 2 or 3; ignored if UNITS is 1. If BASEKV is specified as 0.0,
the base voltage of bus IBUS is used (input; 0.0).
Integer OPTIONS (4)
array of 4 elements specifying options and values. The first element
of OPTIONS defines the option to be used in the construction of the
sequence admittance matrices; the remaining entries define the fault
to be applied(input).
OPTIONS(1)
transformer impedance correction option (1
by default)
OPTIONS(1) = 0
do not apply to zero sequence
OPTIONS(1) = 1
apply to zero sequence
OPTIONS(2)
unbalanced type (1 by default)
OPTIONS(2) = 1
line-to-ground fault
OPTIONS(2) = 2
line-to-line or line-to-line-to-ground fault
OPTIONS(3)
bus to be faulted (no default allowed)
OPTIONS(4)
exceptional phase (1 by default)
OPTIONS(4) = 1
phase A
OPTIONS(4) = 2
phase B
OPTIONS(4) = 3
phase C
Real VALUES (6)
array of 6 elements specifying values used to define the fault. The
first two elements of VALUES define the fault admittance or imped-
ance to be used in the simulation; the remaining entries are used to
define the fault if phase voltages are to be calculated during the sim-
ulation.(input).
VALUES(1)
real component of the complex fault admit-
tance or impedance according to the value
specified for UNITS (0.0 by default)
VALUES(2)
reactive component of the complex fault ad-
mittance or impedance according to the val-
ue specified for UNITS (-2.0E11 by default)
VALUES(3)
resistance of the complex L-G (if OPTIONS(3)
is 1) or L-L (if OPTIONS(2) is 2) fault imped-
ance in pu (0.0 by default)
VALUES(4)
reactance of the complex L-G (if OPTIONS(3)
is 1) or L-L (if OPTIONS(2) is 2) fault imped-
ance in pu (0.0 by default)
VALUES(5)
resistance of the complex L-G fault imped-
ance in pu (if OPTIONS(2) is 2) (0.0 by de-
fault)
VALUES(6)
reactance of the complex L-G fault imped-
ance in pu (if OPTIONS(2) is 2) (0.0 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
as in DIST_BUS_FAULT_3

---

## DIST_BUS_FAULT_3

**Python syntax**: `ierr = dist_bus_fault_3(units, basekv, options, values)`

Use this API to apply an unbalanced fault at a bus during dynamic simulations.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_DIST_BUS_FAULT_3  UNITS BASEKV OPTIONS(1)..OPTIONS(5)
VALUES(1)..VALUES(6)
Python command syntax:
ierr = dist_bus_fault_3(units, basekv, options, values)
Fortran command syntax:
CALL DIST_BUS_FAULT_3(UNITS, BASEKV, OPTIONS, VALUES, IERR)
Where:
Integer UNITS
units in which fault admittance or impedance is specified in VALUES
(input; 1 by default).
UNITS = 1
admittance in MVA
UNITS = 2
admittance in mhos
UNITS = 3
impedance in ohms
Real BASEKV
base voltage in kV used to calculate the per unit fault admittance if
UNITS is 2 or 3; ignored if UNITS is 1. If BASEKV is specified as 0.0,
the base voltage of bus IBUS is used (input; 0.0).
Integer OPTIONS (5)
array of 5 elements specifying options and values. The first element
of OPTIONS defines the option to be used in the construction of the
sequence admittance matrices; the remaining entries define the fault
to be applied(input).
OPTIONS(1)
transformer impedance correction option (1
by default)
OPTIONS(1) = 0
do not apply to zero sequence
OPTIONS(1) = 1
apply to zero sequence
OPTIONS(2)
unbalanced type (1 by default)
OPTIONS(2) = 1
line-to-ground fault
OPTIONS(2) = 2
line-to-line or line-to-line-to-ground fault
OPTIONS(3)
bus to be faulted (no default allowed)
OPTIONS(4)
node number of a substation node connect-
ed to the specified bus; this defines the bus
section to be faulted. If 0 is specified for a
bus in a substation, the 'parent' bus is fault-
ed; 0 must be specified for a bus that is not
in a substation (0 by default)
OPTIONS(5)
exceptional phase (1 by default)
OPTIONS(5) = 1
phase A
OPTIONS(5) = 2
phase B
OPTIONS(5) = 3
phase C
Real VALUES (6)
array of 6 elements specifying values used to define the fault. The
first two elements of VALUES define the fault admittance or imped-
ance to be used in the simulation; the remaining entries are used to
define the fault if phase voltages are to be calculated during the sim-
ulation.(input).
VALUES(1)
real component of the complex fault admit-
tance or impedance according to the value
specified for UNITS (0.0 by default)
VALUES(2)
reactive component of the complex fault ad-
mittance or impedance according to the val-
ue specified for UNITS (-2.0E11 by default)
VALUES(3)
resistance of the complex L-G (if OPTIONS(3)
is 1) or L-L (if OPTIONS(2) is 2) fault imped-
ance in pu (0.0 by default)
VALUES(4)
reactance of the complex L-G (if OPTIONS(3)
is 1) or L-L (if OPTIONS(2) is 2) fault imped-
ance in pu (0.0 by default)
VALUES(5)
resistance of the complex L-G fault imped-
ance in pu (if OPTIONS(2) is 2) (0.0 by de-
fault)
VALUES(6)
reactance of the complex L-G fault imped-
ance in pu (if OPTIONS(2) is 2) (0.0 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
STRT or MSTR has not been successfully exe-
cuted
IERR = 2
fixed bus shunt table is full
IERR = 3
bus is out-of-service
IERR = 4
invalid UNITS value
IERR = 5
invalid BASEKV value (<0.0)
IERR = 6
both BASEKV and the base voltage of bus
IBUS are 0.0
IERR = 7
invalid bus number
IERR = 8
bus not found
IERR = 9
invalid node number
IERR = 10
bus does not belong to a substation
IERR = 11
node not found in the substation of this bus
IERR = 12
node is not connected to any bus section of
this bus
IERR = 13
prerequisite requirements for API are not met

---

## DIST_BUS_TRIP

**Python syntax**: `ierr = dist_bus_trip(ibus)`

Use this API to disconnect a bus during dynamic simulations.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DIST_BUS_TRIP  IBUS
Python command syntax:
ierr = dist_bus_trip(ibus)
Fortran command syntax:
CALL DIST_BUS_TRIPAPI(IBUS, IERR)
Where:
Integer IBUS
bus number of the bus to be disconnected (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
STRT or MSTR not successfully executed
IERR = 2
bus not found
IERR = 3
bus is already disconnected
IERR = 4
prerequisite requirements for API are not met

---

## DIST_CLEAR_FAULT

**Python syntax**: `ierr = dist_clear_fault(fault)`

Use this API to clear a fault during dynamic simulations. The fault must have previously been applied using
one of the following APIs:
- DIST_3WIND_FAULT
- DIST_BRANCH_FAULT
- DIST_BUS_FAULT_3
- DIST_SCMU_FAULT_3
- DIST_SPCB_FAULT_2
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DIST_CLEAR_FAULT  FAULT
Python command syntax:
ierr = dist_clear_fault(fault)
Fortran command syntax:
CALL DIST_CLEAR_FAULTAPI(FAULT, IERR)
Where:
Integer FAULT
index in the fault memory tables of the fault to be cleared (input; 1
by default). Faults are stored in the fault memory tables in the order
in which they are applied; the index assigned to a fault is the next
available location in the tables. Each time a fault is cleared using this
API, the fault memory tables are compressed. Thus, if there are three
faults active, the most recently applied fault will have index number
3).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
STRT or MSTR not successfully executed
IERR = 2
bus not found
IERR = 3
branch not found
IERR = 4
three-winding transformer not found
IERR = 5
fixed bus shunt not found
IERR = 6
no faults in the fault memory tables
IERR = 7
invalid bus number
IERR = 8
bus not found
IERR = 9
invalid node number
IERR = 10
bus does not belong to a substation
IERR = 11
node not found in the substation of this bus
IERR = 12
node is not connected to any bus section of
this bus
IERR = 13
invalid FAULT value
IERR = 14
prerequisite requirements for API are not met

---

## DIST_MACHINE_TRIP

**Python syntax**: `ierr = dist_machine_trip(ibus,id)`

Use this API to set a machine to out-of-service during dynamic simulations.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DIST_MACHINE_TRIP  IBUS  'ID'
Python command syntax:
ierr = dist_machine_trip(ibus,id)
Fortran command syntax:
CALL DIST_MACHINE_TRIPAPI(IBUS, ID, IERR)
Where:
Integer IBUS
bus number of machine to be tripped (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
STRT or MSTR not successfully executed
IERR = 2
bus not found
IERR = 3
machine not found
IERR = 4
machine is already out-of-service
IERR = 5
prerequisite requirements for API are not met

---

## DIST_SCMU_FAULT

**Python syntax**: `ierr = dist_scmu_fault(options, values)`

This API routine is obsolete. It has been replaced by the API routine  dist_scmu_fault_2 .
Use this API to calculate an unbalanced fault and apply the equivalent positive sequence fault admittance
at a bus during dynamic simulations.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DIST_SCMU_FAULT  OPTIONS(1)..OPTIONS(4)  VALUES(1)..VALUES(4)
Python command syntax:
ierr = dist_scmu_fault(options, values)
Fortran command syntax:
CALL DIST_SCMU_FAULTAPI(OPTIONS, VALUES, IERR)
Where:
Integer OPTIONS (4)
array of 4 elements specifying options and values. The first two ele-
ments of OPTIONS define options to be used in the construction of
the sequence admittance matrices; the remaining entries define the
fault to be applied(input).
OPTIONS(1)
dc line and FACTS device option (0 by de-
fault)
OPTIONS(1) = 0
block and ignore
OPTIONS(1) = 1
convert to constant admittance load
OPTIONS(2)
transformer impedance correction option (1
by default)
OPTIONS(2) = 0
do not apply to zero sequence
OPTIONS(2) = 1
apply to zero sequence
OPTIONS(3)
unbalanced type (1 by default)
OPTIONS(3) = 1
line-to-ground fault
OPTIONS(3) = 2
line-to-line or line-to-line-to-ground fault
OPTIONS(4)
bus to be faulted (no default allowed)
Real VALUES (4)
array of 4 elements specifying values used to define the fault. They
are dependent on the value specified for OPTIONS(3)(input).
VALUES(1)
resistance of the complex L-G (if OPTIONS(3)
is 1) or L-L (if OPTIONS(3) is 2) fault imped-
ance in pu (0.0 by default)
VALUES(2)
reactance of the complex L-G (if OPTIONS(3)
is 1) or L-L (if OPTIONS(3) is 2) fault imped-
ance in pu (0.0 by default)
VALUES(3)
resistance of the complex L-G fault imped-
ance in pu (if OPTIONS(3) is 2) (0.0 by de-
fault)
VALUES(4)
reactance of the complex L-G fault imped-
ance in pu (if OPTIONS(3) is 2) (0.0 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
STRT or MSTR not successfully executed
IERR = 2
fixed bus shunt table is full
IERR = 3
error encountered in executing SCMUAPI
IERR = 4
prerequisite requirements for API are not met

---

## DIST_SCMU_FAULT_2

**Python syntax**: `ierr = dist_scmu_fault_2(options, values)`

This API routine is obsolete. It has been replaced by the API routine  dist_scmu_fault_3 .
Use this API to calculate an unbalanced fault and apply the equivalent positive sequence fault admittance
at a bus during dynamic simulations.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_DIST_SCMU_FAULT_2  OPTIONS(1)..OPTIONS(5) VALUES(1)..VALUES(4)
Python command syntax:
ierr = dist_scmu_fault_2(options, values)
Fortran command syntax:
CALL DIST_SCMU_FAULT_2(OPTIONS, VALUES, IERR)
Where:
Integer OPTIONS (5)
array of 5 elements specifying options and values. The first two ele-
ments of OPTIONS define options to be used in the construction of
the sequence admittance matrices; the remaining entries define the
fault to be applied(input).
OPTIONS(1)
dc line and FACTS device option (0 by de-
fault)
OPTIONS(1) = 0
block and ignore
OPTIONS(1) = 1
convert to constant admittance load
OPTIONS(2)
transformer impedance correction option (1
by default)
OPTIONS(2) = 0
do not apply to zero sequence
OPTIONS(2) = 1
apply to zero sequence
OPTIONS(3)
unbalanced type (1 by default)
OPTIONS(3) = 1
line-to-ground fault
OPTIONS(3) = 2
line-to-line or line-to-line-to-ground fault
OPTIONS(4)
bus to be faulted (no default allowed)
OPTIONS(5)
exceptional phase (1 by default)
OPTIONS(5) = 1
phase A
OPTIONS(5) = 2
phase B
OPTIONS(5) = 3
phase C
Real VALUES (4)
array of 4 elements specifying values used to define the fault. They
are dependent on the value specified for OPTIONS(3)(input).
VALUES(1)
resistance of the complex L-G (if OPTIONS(3)
is 1) or L-L (if OPTIONS(3) is 2) fault imped-
ance in pu (0.0 by default)
VALUES(2)
reactance of the complex L-G (if OPTIONS(3)
is 1) or L-L (if OPTIONS(3) is 2) fault imped-
ance in pu (0.0 by default)
VALUES(3)
resistance of the complex L-G fault imped-
ance in pu (if OPTIONS(3) is 2) (0.0 by de-
fault)
VALUES(4)
reactance of the complex L-G fault imped-
ance in pu (if OPTIONS(3) is 2) (0.0 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
as in DIST_SCMU_FAULT_3

---

## DIST_SCMU_FAULT_3

**Python syntax**: `ierr = dist_scmu_fault_3(options, values)`

Use this API to calculate an unbalanced fault and apply the equivalent positive sequence fault admittance
at a bus during dynamic simulations.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_DIST_SCMU_FAULT_3  OPTIONS(1)..OPTIONS(6) VALUES(1)..VALUES(4)
Python command syntax:
ierr = dist_scmu_fault_3(options, values)
Fortran command syntax:
CALL DIST_SCMU_FAULT_3(OPTIONS, VALUES, IERR)
Where:
Integer OPTIONS (6)
array of 6 elements specifying options and values. The first two ele-
ments of OPTIONS define options to be used in the construction of
the sequence admittance matrices; the remaining entries define the
fault to be applied(input).
OPTIONS(1)
dc line and FACTS device option (0 by de-
fault)
OPTIONS(1) = 0
block and ignore
OPTIONS(1) = 1
convert to constant admittance load
OPTIONS(2)
transformer impedance correction option (1
by default)
OPTIONS(2) = 0
do not apply to zero sequence
OPTIONS(2) = 1
apply to zero sequence
OPTIONS(3)
unbalanced type (1 by default)
OPTIONS(3) = 1
line-to-ground fault
OPTIONS(3) = 2
line-to-line or line-to-line-to-ground fault
OPTIONS(4)
bus to be faulted (no default allowed)
OPTIONS(5)
node number of a substation node connect-
ed to the specified bus; this defines the bus
section to be faulted. If 0 is specified for a
bus in a substation, the 'parent' bus is fault-
ed; 0 must be specified for a bus that is not
in a substation (0 by default)
OPTIONS(6)
exceptional phase
OPTIONS(6) = 1
phase A
OPTIONS(6) = 2
phase B
OPTIONS(6) = 3
phase C
Real VALUES (4)
array of 4 elements specifying values used to define the fault. They
are dependent on the value specified for OPTIONS(3)(input).
VALUES(1)
resistance of the complex L-G (if OPTIONS(3)
is 1) or L-L (if OPTIONS(3) is 2) fault imped-
ance in pu (0.0 by default)
VALUES(2)
reactance of the complex L-G (if OPTIONS(3)
is 1) or L-L (if OPTIONS(3) is 2) fault imped-
ance in pu (0.0 by default)
VALUES(3)
resistance of the complex L-G fault imped-
ance in pu (if OPTIONS(3) is 2) (0.0 by de-
fault)
VALUES(4)
reactance of the complex L-G fault imped-
ance in pu (if OPTIONS(3) is 2) (0.0 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
STRT or MSTR not successfully executed
IERR = 2
fixed bus shunt table is full
IERR = 3
error encountered in executing SCMU_2
IERR = 4
prerequisite requirements for API are not met
IERR = 7
invalid bus number
IERR = 8
bus not found
IERR = 9
invalid node number
IERR = 10
bus does not belong to a substation
IERR = 11
node not found in the substation of this bus
IERR = 12
node is not connected to any bus section of
this bus

---

## DIST_SPCB_FAULT

**Python syntax**: `ierr = dist_spcb_fault(ibus, jbus, id, options, values)`

This API routine is obsolete. It has been replaced by the API routine  dist_spcb_fault_2 .
Use this API to calculate a branch unbalance and apply the equivalent positive sequence pi model at a
branch during dynamic simulations.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_DIST_SPCB_FAULT  IBUS  JBUS  'ID'  OPTIONS(1)..OPTIONS(6)
VALUES(1)..VALUES(5)
Python command syntax:
ierr = dist_spcb_fault(ibus, jbus, id, options, values)
Fortran command syntax:
CALL DIST_SPCB_FAULTAPI(IBUS, JBUS, ID, OPTIONS, VALUES, IERR)
Where:
Integer IBUS
from bus of branch to be subjected to unbalance (input; no default
allowed).
Integer JBUS
to bus of branch to be subjected to unbalance (input; no default al-
lowed).
Character*2 ID
circuit identifier of branch to be subjected to unbalance (input; '1' by
default).
Integer OPTIONS (6)
array of 6 elements specifying unbalance options(input).
OPTIONS(1)
unbalance code (1 by default)
OPTIONS(1) = 1
one phase open
OPTIONS(1) = 2
two phases open
OPTIONS(1) = 3
in-line fault
OPTIONS(1) = 4
one breaker open
OPTIONS(2)
path to ground code (used when OPTIONS(1)
is 1 or 4) (0 by default)
OPTIONS(2) = 0
no path to ground
OPTIONS(2) = 1
include a path to ground
OPTIONS(3)
type of in-line fault code (used when OP-
TIONS(1) is 3) (1 by default)
OPTIONS(3) = 1
line-to-ground fault
OPTIONS(3) = 2
line-to-line-to-ground fault
OPTIONS(3) = 3
three phase fault
OPTIONS(4)
open end code (used when OPTIONS(1) is 4)
(1 by default)
OPTIONS(4) = 0
breaker at bus JBUS is open
OPTIONS(4) = 1
breaker at bus IBUS is open
OPTIONS(5)
dc line and FACTS device option (0 by de-
fault)
OPTIONS(5) = 0
block and ignore
OPTIONS(5) = 1
convert to constant admittance load
OPTIONS(6)
transformer impedance correction option (1
by default)
OPTIONS(6) = 0
do not apply to zero sequence
OPTIONS(6) = 1
apply to zero sequence
Real VALUES (5)
array of 5 elements specifying unbalance parameters(input).
VALUES(1)
fault location as fraction of line from bus
IBUS; 0.0 < VALUES(1) < 1.0 (used when OP-
TIONS(1) is 1 or 4 and OPTIONS(2) is 1; or
when OPTIONS(1) is 3) (0.5 by default)
VALUES(2)
Rl-g (used when OPTIONS(1) is 1 or 4 and
OPTIONS(2) is 1; or when OPTIONS(1) is 3
and OPTIONS(3) is 1 or 2) (0.0 by default)
VALUES(3)
Xl-g (used when OPTIONS(1) is 1 or 4 and
OPTIONS(2) is 1; or when OPTIONS(1) is 3
and OPTIONS(3) is 1 or 2) (0.0 by default)
VALUES(4)
Rl-l used when OPTIONS(1) is 3 and OP-
TIONS(3) is 2) (0.0 by default)
VALUES(5)
Xl-l (used when OPTIONS(1) is 3 and OP-
TIONS(3) is 2) (0.0 by default)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
STRT or MSTR has not been successfully exe-
cuted
IERR = 2
bus not found
IERR = 3
branch not found
IERR = 4
branch is out-of-service
IERR = 5
error encountered in executing SPCBAPI
IERR = 6
prerequisite requirements for API are not met

---

## DIST_SPCB_FAULT_2

**Python syntax**: `ierr = dist_spcb_fault_2(ibus, jbus, id, options, values)`

Use this API routine to run the second release of the dynamics branch unbalance function. Use this API rou-
tine to calculate a branch unbalance and apply the equivalent positive sequence pi model at a branch dur-
ing dynamic simulations.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_DIST_SPCB_FAULT_2  IBUS  JBUS  'ID'  OPTIONS(1)..OPTIONS(7)
VALUES(1)..VALUES(5)
Python command syntax:
ierr = dist_spcb_fault_2(ibus, jbus, id, options, values)
Fortran command syntax:
CALL DIST_SPCB_FAULT_2(IBUS, JBUS, ID, OPTIONS, VALUES, IERR)
Where:
Integer IBUS
from bus of branch to be subjected to unbalance (input; no default
allowed).
Integer JBUS
to bus of branch to be subjected to unbalance (input; no default al-
lowed).
Character*2 ID
circuit identifier of branch to be subjected to unbalance (input; '1' by
default).
Integer OPTIONS (7)
array of 7 elements specifying unbalance options(input).
OPTIONS(1)
unbalance code (1 by default)
OPTIONS(1) = 1
one phase open
OPTIONS(1) = 2
two phases open
OPTIONS(1) = 3
in-line fault
OPTIONS(1) = 4
one breaker open
OPTIONS(2)
path to ground code (used when OPTIONS(1)
is 1 or 4) (0 by default)
OPTIONS(2) = 0
no path to ground
OPTIONS(2) = 1
include a path to ground
OPTIONS(3)
type of in-line fault code (used when OP-
TIONS(1) is 3) (1 by default)
OPTIONS(3) = 1
line-to-ground fault
OPTIONS(3) = 2
line-to-line-to-ground fault
OPTIONS(3) = 3
three phase fault
OPTIONS(4)
open end code (used when OPTIONS(1) is 4)
(1 by default)
OPTIONS(4) = 0
breaker at bus JBUS is open
OPTIONS(4) = 1
breaker at bus IBUS is open
OPTIONS(5)
dc line and FACTS device option (0 by de-
fault)
OPTIONS(5) = 0
block and ignore
OPTIONS(5) = 1
convert to constant admittance load
OPTIONS(6)
transformer impedance correction option (1
by default)
OPTIONS(6) = 0
do not apply to zero sequence
OPTIONS(6) = 1
apply to zero sequence
OPTIONS(7)
fault analysis generator reactance option (0
by default)
OPTIONS(7) = 0
use subtransient reactance
OPTIONS(7) = 1
use transient reactance
OPTIONS(7) = 2
use synchronous reactance
Real VALUES (5)
array of 5 elements specifying unbalance parameters(input).
VALUES(1)
fault location as fraction of line from bus
IBUS; 0.0 < VALUES(1) < 1.0 (used when OP-
TIONS(1) is 1 or 4 and OPTIONS(2) is 1; or
when OPTIONS(1) is 3) (0.5 by default)
VALUES(2)
Rl-g (used when OPTIONS(1) is 1 or 4 and
OPTIONS(2) is 1; or when OPTIONS(1) is 3
and OPTIONS(3) is 1 or 2) (0.0 by default)
VALUES(3)
Xl-g (used when OPTIONS(1) is 1 or 4 and
OPTIONS(2) is 1; or when OPTIONS(1) is 3
and OPTIONS(3) is 1 or 2) (0.0 by default)
VALUES(4)
Rl-l used when OPTIONS(1) is 3 and OP-
TIONS(3) is 2) (0.0 by default)
VALUES(5)
Xl-l (used when OPTIONS(1) is 3 and OP-
TIONS(3) is 2) (0.0 by default)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
STRT or MSTR has not been successfully exe-
cuted
IERR = 2
bus not found
IERR = 3
branch not found
IERR = 4
branch is out-of-service
IERR = 5
error encountered in executing SPCBAPI
IERR = 6
prerequisite requirements for API are not met

---

## DIST_DEF_3PHASE_BUS_FAULT

**Python syntax**: `ierr = dist_def_3phase_bus_fault(ibus, node, units, basekv, values,`

8.15. Set Disturbance Definition
Set Disturbance Definition, contains API routines for Critical Clearing Time Calculation.
Use this API to define a three phase fault at a bus in dynamic simulations.
This API routine was first introduced in release 35.5.0.
Batch command syntax:
BAT_DIST_DEF_3PHASE_BUS_FAULT IBUS NODE UNITS BASEKV VALUES(1) VALUES(2)
DISTTIME
Python command syntax:
ierr = dist_def_3phase_bus_fault(ibus, node, units, basekv, values,
disttime)
Fortran command syntax:
CALL DIST_DEF_3PHASE_BUS_FAULT(IBUS, NODE, UNITS, BASEKV, VALUES,
DISTTIME, IERR)
Where:
Integer IBUS
bus number of the bus at which the fault is to be placed (input; no
default allowed).
Integer NODE
node number of a substation node connected to the specified bus;
this defines the bus section to be faulted. If 0 is specified for a bus in
a substation, the 'parent' bus is faulted; 0 must be specified for a bus
that is not in a substation (input; 0 by default).
Integer UNITS
units in which fault admittance or impedance is specified in VALUES
(input; 1 by default).
UNITS = 1
admittance in MVA
UNITS = 2
admittance in mhos
UNITS = 3
impedance in ohms
Real BASEKV
base voltage in kV used to calculate the per unit fault admittance if
UNITS is 2 or 3; ignored if UNITS is 1. If BASEKV is specified as 0.0,
the base voltage of bus IBUS is used (input; 0.0).
Real VALUES (2)
array of 2 elements specifying (input).
VALUES(1)
real component of the complex fault admit-
tance or impedance according to the value
specified for UNITS (0.0 by default)
VALUES(2)
reactive component of the complex fault ad-
mittance or impedance according to the val-
ue specified for UNITS (-2.0E11 by default)
Real DISTTIME
Time at which the fault is applied in seconds (input; 1.0).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid DISTTIME value
IERR = 2
fixed bus shunt table is full
IERR = 3
bus is out-of-service
IERR = 4
invalid UNITS value
IERR = 5
invalid BASEKV value (<0.0)
IERR = 6
both BASEKV and the base voltage of bus
IBUS are 0.0
IERR = 7
invalid bus number
IERR = 8
bus not found
IERR = 9
invalid node number
IERR = 10
bus does not belong to a substation
IERR = 11
node not found in the substation of this bus
IERR = 12
node is not connected to any bus section of
this bus
IERR = 13
prerequisite requirements for API are not met

---

## DIST_DEF_3WIND_FAULT

**Python syntax**: `ierr = dist_def_3wind_fault(ibus,jbus,kbus,id,units,basekv,values,`

Use this API to define a fault at the IBUS end of a three-winding transformer in dynamic simulations.
This API routine was first introduced in release 35.5.0.
Batch command syntax:
BAT_DIST_DEF_3WIND_FAULT IBUS JBUS KBUS 'ID' UNITS BASEKV VALUES(1)
VALUES(2) DISTTIME
Python command syntax:
ierr = dist_def_3wind_fault(ibus,jbus,kbus,id,units,basekv,values,
disttime)
Fortran command syntax:
CALL
DIST_DEF_3WIND_FAULTAPI(IBUS,JBUS,KBUS,ID,UNITS,BASEKV,VALUES,DISTTIME,IERR)
Where:
Integer IBUS
bus number of the bus at which the fault is to be placed (input; no
default allowed).
Integer JBUS
bus number of one of the other buses (input; no default allowed).
Integer KBUS
bus number of the third bus (input; no default allowed).
Character*2 ID
circuit identifier (input; '1' by default).
Integer UNITS
units in which fault admittance or impedance is specified in VALUES
(input; 1 by default).
UNITS = 1
admittance in MVA
UNITS = 2
admittance in mhos
UNITS = 3
impedance in ohms
Real BASEKV
base voltage in kV used to calculate the per unit fault admittance if
UNITS is 2 or 3; ignored if UNITS is 1. If BASEKV is specified as 0.0,
the base voltage of bus IBUS is used (input; 0.0).
Real VALUES (2)
array of 2 elements specifying (input).
VALUES(1)
real component of the complex fault admit-
tance or impedance according to the value
specified for UNITS (0.0 by default)
VALUES(2)
reactive component of the complex fault ad-
mittance or impedance according to the val-
ue specified for UNITS (-2.0E11 by default)
Real DISTTIME
Time at which the fault is applied in seconds (input; 1.0).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid DISTTIME value
IERR = 2
bus not found
IERR = 3
three-winding transformer not found
IERR = 4
three-winding transformer winding is out-of-
service
IERR = 5
invalid UNITS value
IERR = 6
invalid BASEKV value (<0.0)
IERR = 7
both BASEKV and the base voltage of bus
IBUS are 0.0
IERR = 8
prerequisite requirements for API are not met

---

## DIST_DEF_BRANCH_FAULT

**Python syntax**: `ierr = dist_def_branch_fault(ibus, jbus, id, units, basekv, values,`

Use this API to define a fault at the IBUS end of a non-transformer branch or a two-winding transformer in
dynamic simulations.
This API routine was first introduced in release 35.5.0.
Batch command syntax:
BAT_DIST_DEF_BRANCH_FAULT IBUS JBUS 'ID' UNITS BASEKV VALUES(1) VALUES(2)
DISTTIME
Python command syntax:
ierr = dist_def_branch_fault(ibus, jbus, id, units, basekv, values,
disttime)
Fortran command syntax:
CALL
DIST_DEF_BRANCH_FAULTAPI(IBUS,JBUS,ID,UNITS,BASEKV,VALUES,DISTTIME,IERR)
Where:
Integer IBUS
bus number of the bus at which the fault is to be placed (input; no
default allowed).
Integer JBUS
bus number of the other bus (input; no default allowed).
Character*2 ID
circuit identifier (input; '1' by default).
Integer UNITS
units in which fault admittance or impedance is specified in VALUES
(input; 1 by default).
UNITS = 1
admittance in MVA
UNITS = 2
admittance in mhos
UNITS = 3
impedance in ohms
Real BASEKV
base voltage in kV used to calculate the per unit fault admittance if
UNITS is 2 or 3; ignored if UNITS is 1. If BASEKV is specified as 0.0,
the base voltage of bus IBUS is used (input; 0.0).
Real VALUES (2)
array of 2 elements specifying (input).
VALUES(1)
real component of the complex fault admit-
tance or impedance according to the value
specified for UNITS (0.0 by default)
VALUES(2)
reactive component of the complex fault ad-
mittance or impedance according to the val-
ue specified for UNITS (-2.0E11 by default)
Real DISTTIME
Time at which the fault is applied in seconds (input; 1.0).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid DISTTIME value
IERR = 2
bus not found
IERR = 3
branch not found
IERR = 4
branch is out-of-service
IERR = 5
invalid UNITS value
IERR = 6
invalid BASEKV value (<0.0)
IERR = 7
both BASEKV and the base voltage of bus
IBUS are 0.0
IERR = 8
prerequisite requirements for API are not met

---

## DIST_DEF_SCMU_FAULT_3

**Python syntax**: `ierr = dist_def_scmu_fault_3(options, values, disttime)`

Use this API to define an unbalanced fault at a bus in dynamic simulations.
This API routine was first introduced in release 35.5.0.
Batch command syntax:
BAT_DIST_DEF_SCMU_FAULT_3 OPTIONS(1)..OPTIONS(6) VALUES(1)..VALUES(4)
DISTTIME
Python command syntax:
ierr = dist_def_scmu_fault_3(options, values, disttime)
Fortran command syntax:
CALL DIST_DEF_SCMU_FAULT_3(OPTIONS, VALUES, DISTTIME, IERR)
Where:
Integer OPTIONS (6)
array of 6 elements specifying options and values. The first two ele-
ments of OPTIONS define options to be used in the construction of
the sequence admittance matrices; the remaining entries define the
fault to be applied(input).
OPTIONS(1)
dc line and FACTS device option (0 by de-
fault)
OPTIONS(1) = 0
block and ignore
OPTIONS(1) = 1
convert to constant admittance load
OPTIONS(2)
transformer impedance correction option (1
by default)
OPTIONS(2) = 0
do not apply to zero sequence
OPTIONS(2) = 1
apply to zero sequence
OPTIONS(3)
unbalanced type (1 by default)
OPTIONS(3) = 1
line-to-ground fault
OPTIONS(3) = 2
line-to-line or line-to-line-to-ground fault
OPTIONS(4)
bus to be faulted (no default allowed)
OPTIONS(5)
node number of a substation node connect-
ed to the specified bus; this defines the bus
section to be faulted. If 0 is specified for a
bus in a substation, the 'parent' bus is fault-
ed; 0 must be specified for a bus that is not
in a substation (0 by default)
OPTIONS(6)
exceptional phase
OPTIONS(6) = 1
phase A
OPTIONS(6) = 2
phase B
OPTIONS(6) = 3
phase C
Real VALUES (4)
array of 4 elements specifying values used to define the fault. They
are dependent on the value specified for OPTIONS(3)(input).
VALUES(1)
resistance of the complex L-G (if OPTIONS(3)
is 1) or L-L (if OPTIONS(3) is 2) fault imped-
ance in pu (0.0 by default)
VALUES(2)
reactance of the complex L-G (if OPTIONS(3)
is 1) or L-L (if OPTIONS(3) is 2) fault imped-
ance in pu (0.0 by default)
VALUES(3)
resistance of the complex L-G fault imped-
ance in pu (if OPTIONS(3) is 2) (0.0 by de-
fault)
VALUES(4)
reactance of the complex L-G fault imped-
ance in pu (if OPTIONS(3) is 2) (0.0 by de-
fault)
Real DISTTIME
Time at which the fault is applied in seconds (input; 1.0).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid DISTTIME value
IERR = 4
prerequisite requirements for API are not met
IERR = 7
invalid bus number
IERR = 8
bus not found
IERR = 9
invalid node number
IERR = 10
bus does not belong to a substation
IERR = 11
node not found in the substation of this bus
IERR = 12
node is not connected to any bus section of
this bus

---

## DIST_DEF_SPCB_FAULT_2

**Python syntax**: `ierr = dist_def_spcb_fault_2(ibus, jbus, id, options, values, disttime)`

Use this API routine to define a branch unbalance in dynamic simulations.
This API routine was first introduced in release 35.5.0.
Batch command syntax:
BAT_DIST_DEF_SPCB_FAULT_2 IBUS JBUS 'ID' OPTIONS(1)..OPTIONS(7)
VALUES(1)..VALUES(5) DISTTIME
Python command syntax:
ierr = dist_def_spcb_fault_2(ibus, jbus, id, options, values, disttime)
Fortran command syntax:
CALL DIST_DEF_SPCB_FAULT_2(IBUS, JBUS, ID, OPTIONS, VALUES, DISTTIME,
IERR)
Where:
Integer IBUS
from bus of branch to be subjected to unbalance (input; no default
allowed).
Integer JBUS
to bus of branch to be subjected to unbalance (input; no default al-
lowed).
Character*2 ID
circuit identifier of branch to be subjected to unbalance (input; '1' by
default).
Integer OPTIONS (7)
array of 7 elements specifying unbalance options(input).
OPTIONS(1)
unbalance code (1 by default)
OPTIONS(1) = 1
one phase open
OPTIONS(1) = 2
two phases open
OPTIONS(1) = 3
in-line fault
OPTIONS(1) = 4
one breaker open
OPTIONS(2)
path to ground code (used when OPTIONS(1)
is 1 or 4) (0 by default)
OPTIONS(2) = 0
no path to ground
OPTIONS(2) = 1
include a path to ground
OPTIONS(3)
type of in-line fault code (used when OP-
TIONS(1) is 3) (1 by default)
OPTIONS(3) = 1
line-to-ground fault
OPTIONS(3) = 2
line-to-line-to-ground fault
OPTIONS(3) = 3
three phase fault
OPTIONS(4)
open end code (used when OPTIONS(1) is 4)
(1 by default)
OPTIONS(4) = 0
breaker at bus JBUS is open
OPTIONS(4) = 1
breaker at bus IBUS is open
OPTIONS(5)
dc line and FACTS device option (0 by de-
fault)
OPTIONS(5) = 0
block and ignore
OPTIONS(5) = 1
convert to constant admittance load
OPTIONS(6)
transformer impedance correction option (1
by default)
OPTIONS(6) = 0
do not apply to zero sequence
OPTIONS(6) = 1
apply to zero sequence
OPTIONS(7)
fault analysis generator reactance option (0
by default)
OPTIONS(7) = 0
use subtransient reactance
OPTIONS(7) = 1
use transient reactance
OPTIONS(7) = 2
use synchronous reactance
Real VALUES (5)
array of 5 elements specifying unbalance parameters(input).
VALUES(1)
fault location as fraction of line from bus
IBUS; 0.0 < VALUES(1) < 1.0 (used when OP-
TIONS(1) is 1 or 4 and OPTIONS(2) is 1; or
when OPTIONS(1) is 3) (0.5 by default)
VALUES(2)
Rl-g (used when OPTIONS(1) is 1 or 4 and
OPTIONS(2) is 1; or when OPTIONS(1) is 3
and OPTIONS(3) is 1 or 2) (0.0 by default)
VALUES(3)
Xl-g (used when OPTIONS(1) is 1 or 4 and
OPTIONS(2) is 1; or when OPTIONS(1) is 3
and OPTIONS(3) is 1 or 2) (0.0 by default)
VALUES(4)
Rl-l used when OPTIONS(1) is 3 and OP-
TIONS(3) is 2) (0.0 by default)
VALUES(5)
Xl-l (used when OPTIONS(1) is 3 and OP-
TIONS(3) is 2) (0.0 by default)
Real DISTTIME
Time at which the fault is applied in seconds (input; 1.0).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid DISTTIME value
IERR = 2
bus not found
IERR = 3
branch not found
IERR = 4
branch is out-of-service
IERR = 5
error encountered in executing SPCBAPI
IERR = 6
prerequisite requirements for API are not met
Chapter 9
Subsystem Definition
This chapter defines API routines that control subsystems. There are four kinds of subsystems in PSS®E: area
subsystems, bus subsystems, owner subsystems, and zone subsystems. Area subsystems are a set of areas,
bus subsystems are a set of buses, etc.
Many PSS®E API routines accept a subsystem definition to limit the scope of operation of the routine. Most
such use bus subsystems. Bus subsystems can be defined in terms of areas, zones, and/or owners; but a
bus subsystem defined by areas, for example, is not an area subsystem, which is a set of areas, not a set
of buses in an area.

---

