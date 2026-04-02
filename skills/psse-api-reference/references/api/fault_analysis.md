# Chapter 4. Fault Analysis

Total functions: 57

---

## ANSI

**Python syntax**: `ierr = ansi(options, values, inarg, busary, vltary, cptary, filarg)`

4.1. Fault Analysis Operation
This API routine is obsolete. It has been replaced by the API routine  ansi_2 .
Use this API to calculate fault currents according to the ANSI standard (activity ANSI). To designate fault
specification data as part of the API's calling sequence, INARG must be positive; to designate fault specifi-
cation data in an ANSI Fault Specification Data input file, INARG must be zero and the filename specified as
FILARG.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_ANSI  OPTIONS(1)..OPTIONS(3)  VALUES(1)..VALUES(4)
INARG  BUSARY(1)..BUSARY(INARG)  VLTARY(1)..VLTARY(INARG)
CPTARY(1)..CPTARY(INARG)  FILARG
Python command syntax:
ierr = ansi(options, values, inarg, busary, vltary, cptary, filarg)
Fortran command syntax:
CALL ANSIAPI(OPTIONS, VALUES, INARG, BUSARY, VLTARY, CPTARY, FILARG, IERR)
Where:
Integer OPTIONS (3)
array of 3 elements specifying solution and reporting options(input).
OPTIONS(1)
transformer impedance correction option (1
by default)
OPTIONS(1) = 0
do not apply to zero sequence
OPTIONS(1) = 1
apply to zero sequence
OPTIONS(2)
set of ANSI decrement factors to use (1 by
default)
OPTIONS(2) = 0
account for dc decrement only (use ANSI ta-
ble 3)
OPTIONS(2) = 1
account for ac and dc decrements (use ANSI
tables 1 and 2)
OPTIONS(3)
option (0 by default)
OPTIONS(3) = 0
summary output using ANSI X only, report
format (blank delimited output fields)
OPTIONS(3) = 1
summary output using ANSI X only, spread-
sheet input format (comma delimited output
fields)
OPTIONS(3) = 2
detailed output using ANSI X only
OPTIONS(3) = 3
detailed output using ANSI R and X
OPTIONS(3) = 4
summary output using ANSI R and X, report
format (blank delimited output fields)
OPTIONS(3) = 5
summary output using ANSI R and X, spread-
sheet input format (comma delimited output
fields)
Real VALUES (4)
array of 4 elements specifying divisors for calculating resistances of
network elements where resistance is zero in the working case(in-
put).
VALUES(1)
used for branches in the positive sequence
network (40.0 by default)
VALUES(2)
used for machines in the positive sequence
network (80.0 by default)
VALUES(3)
used for branches in the zero sequence net-
work (40.0 by default)
VALUES(4)
used for machines in the zero sequence net-
work (80.0 by default)
Integer INARG
fault specification option (input; 0 by default).
INARG = 0
fault specifications specified in input file.
INARG > 0
fault specifications specified in calling se-
quence.
Integer BUSARY (INARG)
a list of faulted buses; ignored if INARG is 0 (if INARG > 0) (input; no
default allowed).
Real VLTARY (INARG)
a list of maximum operating voltages in pu; ignored if INARG is 0 (in-
put; 1.0).
Real CPTARY (INARG)
a list of contact parting times in seconds; ignored if INARG is 0 (input;
1 cycle).
Character*260 FILARG
filename of ANSI Fault Specification Data File; ignored if INARG > 0 (if
INARG is 0) (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid OPTIONS value
IERR = 2
invalid VALUES value
IERR = 3
invalid INARG value
IERR = 4
fault analysis is invalid due to the presence of
in-service induction machines that are in the
"stalled" or "tripped" state
IERR = 5
bus type code and series element status in-
consistencies
IERR = 6
error opening file FILARG
IERR = 7
prerequisite requirements for API are not met

---

## ANSI_2

**Python syntax**: `ierr = ansi_2(options, values, inarg, busary, vltary, cptary, filarg)`

This API routine is obsolete. It has been replaced by the API routine  ansi_3 .
This API routine executes the second release of the ANSI fault calculation function. Use this API routine to
calculate fault currents according to the ANSI standard (activity ANSI). To designate fault specification da-
ta as part of the API's calling sequence, INARG must be positive; to designate fault specification data in an
ANSI Fault Specification Data input file, INARG must be zero and the filename specified as FILARG.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_ANSI_2  OPTIONS(1)..OPTIONS(5)  VALUES(1)..VALUES(4)
INARG  BUSARY(1)..BUSARY(INARG)  VLTARY(1)..VLTARY(INARG)
CPTARY(1)..CPTARY(INARG)  FILARG
Python command syntax:
ierr = ansi_2(options, values, inarg, busary, vltary, cptary, filarg)
Fortran command syntax:
CALL ANSI_2(OPTIONS,VALUES,INARG,BUSARY,VLTARY,CPTARY,FILARG,IERR)
Where:
Integer OPTIONS (5)
array of 5 elements specifying solution and reporting options(input).
OPTIONS(1)
fault analysis generator reactance option (0
by default)
OPTIONS(1) = 0
use subtransient reactance
OPTIONS(1) = 1
use transient reactance
OPTIONS(1) = 2
use synchronous reactance
OPTIONS(2)
transformer impedance correction option (1
by default)
OPTIONS(2) = 0
do not apply to zero sequence
OPTIONS(2) = 1
apply to zero sequence
OPTIONS(3)
set of ANSI decrement factors to use (1 by
default)
OPTIONS(3) = 0
account for dc decrement only (use ANSI ta-
ble 3)
OPTIONS(3) = 1
account for ac and dc decrements (use ANSI
tables 1 and 2)
OPTIONS(4)
option (0 by default)
OPTIONS(4) = 0
summary output using ANSI X only, report
format (blank delimited output fields)
OPTIONS(4) = 1
summary output using ANSI X only, spread-
sheet input format (comma delimited output
fields)
OPTIONS(4) = 2
detailed output using ANSI X only
OPTIONS(4) = 3
detailed output using ANSI R and X
OPTIONS(4) = 4
summary output using ANSI R and X, report
format (blank delimited output fields)
OPTIONS(4) = 5
summary output using ANSI R and X, spread-
sheet input format (comma delimited output
fields)
OPTIONS(5)
breaker rating option (0 by default)
OPTIONS(5) = 0
IEEE total current basis
OPTIONS(5) = 1
IEEE symmetrical current basis
Real VALUES (4)
array of 4 elements specifying divisors for calculating resistances of
network elements where resistance is zero in the working case(in-
put).
VALUES(1)
used for branches in the positive sequence
network (40.0 by default)
VALUES(2)
used for machines in the positive sequence
network (80.0 by default)
VALUES(3)
used for branches in the zero sequence net-
work (40.0 by default)
VALUES(4)
used for machines in the zero sequence net-
work (80.0 by default)
Integer INARG
fault specification option (input; 0 by default).
INARG = 0
fault specifications specified in input file.
INARG > 0
fault specifications specified in calling se-
quence.
Integer BUSARY (INARG)
a list of faulted buses; ignored if INARG is 0 (if INARG > 0) (input; no
default allowed).
Real VLTARY (INARG)
a list of maximum operating voltages in pu; ignored if INARG is 0 (in-
put; 1.0).
Real CPTARY (INARG)
a list of contact parting times in seconds; ignored if INARG is 0 (input;
1 cycle).
Character*260 FILARG
filename of ANSI Fault Specification Data File; ignored if INARG > 0 (if
INARG is 0) (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid OPTIONS value
IERR = 2
invalid VALUES value
IERR = 3
invalid INARG value
IERR = 4
fault analysis is invalid due to the presence of
in-service induction machines that are in the
"stalled" or "tripped" state
IERR = 5
bus type code and series element status in-
consistencies
IERR = 6
error opening file FILARG
IERR = 7
prerequisite requirements for API are not met

---

## ANSI_3

**Python syntax**: `ierr = ansi_3(options, values, inarg, busary, nodary, vltary, cptary,`

This API routine executes the third release of the ANSI fault calculation function. Use this API routine to cal-
culate fault currents according to the ANSI standard (activity ANSI). To designate fault specification data as
part of the API's calling sequence, INARG must be positive; to designate fault specification data in an ANSI
Fault Specification Data input file, INARG must be zero and the filename specified as FILARG.
This API routine was first introduced in release 34.2.0.
Batch command syntax:
BAT_ANSI_3  OPTIONS(1)..OPTIONS(5)  VALUES(1)..VALUES(4)
INARG  BUSARY(1)..BUSARY(INARG)  NODARY(1)..NODARY(INARG)
VLTARY(1)..VLTARY(INARG)  CPTARY(1)..CPTARY(INARG)  FILARG
Python command syntax:
ierr = ansi_3(options, values, inarg, busary, nodary, vltary, cptary,
filarg)
Fortran command syntax:
CALL ANSI_3(OPTIONS,VALUES,INARG,BUSARY,NODARY,VLTARY,CPTARY,FILARG,IERR)
Where:
Integer OPTIONS (5)
array of 5 elements specifying solution and reporting options(input).
OPTIONS(1)
fault analysis generator reactance option (0
by default)
OPTIONS(1) = 0
use subtransient reactance
OPTIONS(1) = 1
use transient reactance
OPTIONS(1) = 2
use synchronous reactance
OPTIONS(2)
transformer impedance correction option (1
by default)
OPTIONS(2) = 0
do not apply to zero sequence
OPTIONS(2) = 1
apply to zero sequence
OPTIONS(3)
set of ANSI decrement factors to use (1 by
default)
OPTIONS(3) = 0
account for dc decrement only (use ANSI ta-
ble 3)
OPTIONS(3) = 1
account for ac and dc decrements (use ANSI
tables 1 and 2)
OPTIONS(4)
option (0 by default)
OPTIONS(4) = 0
summary output using ANSI X only, report
format (blank delimited output fields)
OPTIONS(4) = 1
summary output using ANSI X only, spread-
sheet input format (comma delimited output
fields)
OPTIONS(4) = 2
detailed output using ANSI X only
OPTIONS(4) = 3
detailed output using ANSI R and X
OPTIONS(4) = 4
summary output using ANSI R and X, report
format (blank delimited output fields)
OPTIONS(4) = 5
summary output using ANSI R and X, spread-
sheet input format (comma delimited output
fields)
OPTIONS(5)
breaker rating option (0 by default)
OPTIONS(5) = 0
IEEE total current basis
OPTIONS(5) = 1
IEEE symmetrical current basis
Real VALUES (4)
array of 4 elements specifying divisors for calculating resistances of
network elements where resistance is zero in the working case(in-
put).
VALUES(1)
used for branches in the positive sequence
network (40.0 by default)
VALUES(2)
used for machines in the positive sequence
network (80.0 by default)
VALUES(3)
used for branches in the zero sequence net-
work (40.0 by default)
VALUES(4)
used for machines in the zero sequence net-
work (80.0 by default)
Integer INARG
fault specification option (input; 0 by default).
INARG = 0
fault specifications specified in input file.
INARG > 0
fault specifications specified in calling se-
quence.
Integer BUSARY (INARG)
a list of faulted buses; ignored if INARG is 0 (if INARG > 0) (input; no
default allowed).
Integer NODARY (INARG)
a list of node numbers whose bus sections are to be faulted; ignored
if INARG is 0 (if INARG > 0) (input; 0 by default).
Real VLTARY (INARG)
a list of maximum operating voltages in pu; ignored if INARG is 0 (in-
put; 1.0).
Real CPTARY (INARG)
a list of contact parting times in seconds; ignored if INARG is 0 (input;
1 cycle).
Character*260 FILARG
filename of ANSI Fault Specification Data File; ignored if INARG > 0 (if
INARG is 0) (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid OPTIONS value
IERR = 2
invalid VALUES value
IERR = 3
invalid INARG value
IERR = 4
fault analysis is invalid due to the presence of
in-service induction machines that are in the
"stalled" or "tripped" state
IERR = 5
bus type code and series element status in-
consistencies
IERR = 6
error opening file FILARG
IERR = 7
prerequisite requirements for API are not met

---

## ASCC

**Python syntax**: `ierr = ascc(sid, all, status, relfile, fcdfile)`

This API routine is obsolete. It has been replaced by the API routine  ASCC_1A .
This API is used to apply a series of faults at various locations in the working case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_ASCC  SID  ALL  STATUS(1)..STATUS(10)  RELFILE  FCDFILE
Python command syntax:
ierr = ascc(sid, all, status, relfile, fcdfile)
Fortran command syntax:
CALL ASCCNW(SID, ALL, STATUS, RELFILE, FCDFILE, IERR)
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
Integer STATUS (10)
array of 10 elements specifying integer options(input).
STATUS(1)
Three phase and line-to-ground fault (alias is
flt3phlg) (0 by default)
STATUS(1) = 0
three phase faults only
STATUS(1) = 1
three phase and line-to-ground faults
STATUS(2)
line-out faults (alias is linout) (0 by default)
STATUS(2) = 0
omit
STATUS(2) = 1
include
STATUS(3)
line-end faults (alias is linend) (0 by default)
STATUS(3) = 0
omit
STATUS(3) = 1
include
STATUS(4)
flat conditions option (alias is flatop) (0 by
default)
STATUS(4) = 0
pre-fault conditions taken from working case
STATUS(4) = 1
impose flat conditions as pre-fault condition
STATUS(5)
double-precision fault calculation option
(alias is nouse1) (ignored, but must be speci-
fied as 0 or 1; 0 by default; double precision
always used)
STATUS(6)
report option (alias is rptop) (1 by default)
STATUS(6) = 1
full output at home bus and N levels away
STATUS(6) = 2
full output at home bus, summary N levels
away
STATUS(6) = 3
fault current summary table
STATUS(7)
number of levels back for contributions if
STATUS(6) = 1 or 2. STATUS(7) > 0 (alias is
rptlvl) (0 by default)
STATUS(8)
branch quantity code for line to ground
faults (alias is brnop) (0 by default)
STATUS(8) = 0
A phase
STATUS(8) = 1
3 * IO
STATUS(8) = 2
both
STATUS(9)
dc line and FACTS device option (alias is
dcload) (0 by default)
STATUS(9) = 0
blocked
STATUS(9) = 1
represent as load
STATUS(10)
transformer impedance correction option
(alias is zcorec) (1 by default)
STATUS(10) = 0
do not apply to zero sequence
STATUS(10) = 1
apply to zero sequence
Character*260 RELFILE
Relay Data (.rel) file (input; blank by default).
Character*260 FCDFILE
Fault Control (.fcd) file (input; blank by default).
Integer IERR
error code (output).

---

## ASCC_1A

**Python syntax**: `ierr = ascc_1a(sid, all, status, relfile, fcdfile)`

This API routine is obsolete. It has been replaced by the API routine  ASCC_2 .
This API is used to apply a series of faults at various locations in the working case.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_ASCC_1A  SID  ALL  STATUS(1)..STATUS(10)  RELFILE  FCDFILE
Python command syntax:
ierr = ascc_1a(sid, all, status, relfile, fcdfile)
Fortran command syntax:
CALL ASCC_1A(SID, ALL, STATUS, RELFILE, FCDFILE, IERR)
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
Integer STATUS (10)
array of 10 elements specifying integer options(input).
STATUS(1)
Three phase and line-to-ground fault (alias is
flt3phlg) (0 by default)
STATUS(1) = 0
three phase faults only
STATUS(1) = 1
three phase and line-to-ground faults
STATUS(2)
line-out faults (alias is linout) (0 by default)
STATUS(2) = 0
omit
STATUS(2) = 1
include
STATUS(3)
line-end faults (alias is linend) (0 by default)
STATUS(3) = 0
omit
STATUS(3) = 1
include
STATUS(4)
flat conditions option (alias is flatop) (0 by
default)
STATUS(4) = 0
pre-fault conditions taken from working case
STATUS(4) = 1
impose flat conditions as pre-fault condition
STATUS(5)
fault analysis generator reactance option;
ignored if generators are already "convert-
ed" (alias is genxop) (0 by default)
STATUS(5) = 0
use subtransient reactance
STATUS(5) = 1
use transient reactance
STATUS(5) = 2
use synchronous reactance
STATUS(6)
option (alias is rptop) (1 by default)
STATUS(6) = 1
full output at home bus and N levels away
STATUS(6) = 2
full output at home bus, summary N levels
away
STATUS(6) = 3
fault current summary table
STATUS(7)
number of levels back for contributions if
STATUS(6) = 1 or 2. STATUS(7) > 0 (alias is
rptlvl) (0 by default)
STATUS(8)
branch quantity code for line to ground
faults (alias is brnop) (0 by default)
STATUS(8) = 0
A phase
STATUS(8) = 1
3 * IO
STATUS(8) = 2
both
STATUS(9)
dc line and FACTS device option (alias is
dcload) (0 by default)
STATUS(9) = 0
blocked
STATUS(9) = 1
represent as load
STATUS(10)
transformer impedance correction option
(alias is zcorec) (1 by default)
STATUS(10) = 0
do not apply to zero sequence
STATUS(10) = 1
apply to zero sequence
Character*260 RELFILE
Relay Data (.rel) file (input; blank by default).
Character*260 FCDFILE
Fault Control (.fcd) file (input; blank by default).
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
line end fault is invalid; bus table is full
IERR = 5
fault analysis is invalid due to the presence of
in-service induction machines that are in the
"stalled" or "tripped" state
IERR = 6
bus type code and series element status in-
consistencies
IERR = 7
error opening RELFILE
IERR = 8
error opening FCDFILE
IERR = 9
prerequisite requirements for API are not met

---

## ASCC_2

**Python syntax**: `ierr = ascc_2(sid, all, status, relfile, fcdfile, scfile)`

This API routine is obsolete. It has been replaced by the API routine  ASCC_3 .
This API is used to apply a series of faults at various locations in the working case.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_ASCC_2  SID ALL STATUS(1)..STATUS(13) RELFILE FCDFILE SCFILE
Python command syntax:
ierr = ascc_2(sid, all, status, relfile, fcdfile, scfile)
Fortran command syntax:
CALL ASCC2(SID, ALL, STATUS, RELFILE, FCDFILE, SCFILE, IERR)
Where:
Integer SID
a valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or selected subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS (13)
array of 13 elements specifying integer options(input).
STATUS(1)
line-to-ground faults (alias is fltlg) (0 by de-
fault)
STATUS(1) = 0
omit
STATUS(1) = 1
include
STATUS(2)
line-out faults (alias is linout) (0 by default)
STATUS(2) = 0
omit
STATUS(2) = 1
include
STATUS(3)
line-end faults (alias is linend) (0 by default)
STATUS(3) = 0
omit
STATUS(3) = 1
include
STATUS(4)
flat conditions option (alias is flatop) (0 by
default)
STATUS(4) = 0
pre-fault conditions taken from working case
STATUS(4) = 1
impose flat conditions as pre-fault condition
STATUS(5)
double-precision fault calculation option
(alias is nouse1) (ignored, but must be speci-
fied as 0 or 1; 0 by default; double precision
always used)
STATUS(6)
report option (alias is rptop) (1 by default)
STATUS(6) = 1
total fault currents
STATUS(6) = 2
fault contributions to N levels away
STATUS(6) = 3
total fault currents and fault contributions to
N levels away
STATUS(7)
number of levels back for contributions (alias
is rptlvl) (0 by default)
STATUS(7) >= 0
used if STATUS(6) = 2 or 3
STATUS(8)
branch quantity code (alias is nouse2) (ig-
nored, but must be specified as 0 or 1; 0 by
default)
STATUS(9)
dc line and FACTS device option (alias is
dcload) (0 by default)
STATUS(9) = 0
blocked
STATUS(9) = 1
represent as load
STATUS(10)
zero sequence transformer impedance cor-
rection option (alias is zcorec) (0 by default)
STATUS(10) = 0
ignore
STATUS(10) = 1
apply
STATUS(11)
three phase faults (alias is flt3ph) (0 by de-
fault)
STATUS(11) = 0
omit
STATUS(11) = 1
include
STATUS(12)
line-line-to-ground faults (alias is fltllg) (0 by
default)
STATUS(12) = 0
omit
STATUS(12) = 1
include
STATUS(13)
line-to-line faults (alias is fltll) (0 by default)
STATUS(13) = 0
omit
STATUS(13) = 1
include
Character*260 RELFILE
Relay Data (.rel) file (input; blank by default).
Character*260 FCDFILE
Fault Control (.fcd) file (input; blank by default).
Character*260 SCFILE
ASCC_2 Results (.sc) file (input; blank by default).
scfile =
temporary file created
scfile = nooutput
no file created
Integer IERR
error code (output).

---

## ASCC_3

**Python syntax**: `ierr = ascc_3(sid, all, status, values, relfile, fcdfile, scfile)`

This API is used to apply a series of faults at various locations in the working case.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_ASCC_3  SID ALL STATUS(1)..STATUS(17) VALUES(1) RELFILE FCDFILE SCFILE
Python command syntax:
ierr = ascc_3(sid, all, status, values, relfile, fcdfile, scfile)
Fortran command syntax:
CALL ASCC3(SID, ALL, STATUS, VALUES, RELFILE, FCDFILE, SCFILE, IERR)
Where:
Integer SID
a valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or selected subsystem flag (input; 1 by default).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer STATUS (17)
array of 17 elements specifying integer options(input).
STATUS(1)
line-to-ground faults (alias is fltlg) (0 by de-
fault)
STATUS(1) = 0
omit
STATUS(1) = 1
include
STATUS(2)
line-out faults (alias is linout) (0 by default)
STATUS(2) = 0
omit
STATUS(2) = 1
include
STATUS(3)
line-end faults (alias is linend) (0 by default)
STATUS(3) = 0
omit
STATUS(3) = 1
include
STATUS(4)
bus voltage option (alias is voltop) (0 by de-
fault)
STATUS(4) = 0
use bus voltages from power flow solution
STATUS(4) = 1
set all bus voltages at specified value and at
0 deg
STATUS(4) = 2
set faulted bus voltage at specified value and
at 0 deg
STATUS(5)
fault analysis generator reactance option;
ignored if generators are already "convert-
ed" (alias is genxop) (0 by default)
STATUS(5) = 0
use subtransient reactance
STATUS(5) = 1
use transient reactance
STATUS(5) = 2
use synchronous reactance
STATUS(6)
report option (alias is rptop) (1 by default)
STATUS(6) = 0
fault current summary table
STATUS(6) = 1
total fault currents
STATUS(6) = 2
fault contributions to N levels away
STATUS(6) = 3
total fault currents and fault contributions to
N levels away
STATUS(7)
number of levels back for contributions (alias
is rptlvl) (0 by default)
STATUS(7) >= 0
used if STATUS(6) = 2 or 3
STATUS(8)
transformer tap ratios and phase shift angles
option (alias is tpunty) (0 by default)
STATUS(8) = 0
leave tap ratios and phase shift angles un-
changed
STATUS(8) = 1
set tap ratios to 1.0 pu and phase shift an-
gles to 0
STATUS(8) = 2
set tap ratios to 1.0 pu and phase shift an-
gles unchanged
STATUS(8) = 3
set tap ratios unchanged and phase shift an-
gles to 0
STATUS(9)
dc line and FACTS device option (alias is
dcload) (0 by default)
STATUS(9) = 0
blocked
STATUS(9) = 1
represent as load
STATUS(10)
zero sequence transformer impedance cor-
rection option (alias is zcorec) (1 by default)
STATUS(10) = 0
ignore
STATUS(10) = 1
apply
STATUS(11)
three phase faults (alias is flt3ph) (0 by de-
fault)
STATUS(11) = 0
omit
STATUS(11) = 1
include
STATUS(12)
line-line-to-ground faults (alias is fltllg) (0 by
default)
STATUS(12) = 0
omit
STATUS(12) = 1
include
STATUS(13)
line-to-line faults (alias is fltll) (0 by default)
STATUS(13) = 0
omit
STATUS(13) = 1
include
STATUS(14)
line charging option (alias is lnchrg) (0 by de-
fault)
STATUS(14) = 0
leave unchanged
STATUS(14) = 1
set to 0.0 in the positive and negative se-
quences
STATUS(14) = 2
set to 0.0 in all sequences
STATUS(15)
line, fixed and switched shunts, and magne-
tizing admittance option (alias is shntop) (0
by default)
STATUS(15) = 0
leave unchanged
STATUS(15) = 1
set to 0.0 in the positive and negative se-
quences
STATUS(15) = 2
set to 0.0 in all sequences
STATUS(16)
load option (alias is loadop) (0 by default)
STATUS(16) = 0
leave unchanged
STATUS(16) = 1
set to 0.0 in the positive and negative se-
quences
STATUS(16) = 2
set to 0.0 in all sequences
STATUS(17)
synchronous and asynchronous machines
power option (alias is machpq) (0 by default)
STATUS(17) = 0
use real and reactive power outputs from
power flow solution
STATUS(17) = 1
set real and reactive power outputs to 0.0
Real VALUES (1)
array of 1 elements specifying real values(input).
VALUES(1)
User specified pu bus voltage value (Used
when STATUS (4) = 1 or 2) (alias is volts)
Character*260 RELFILE
Relay Data (.rel) file (input; blank by default).
Character*260 FCDFILE
Fault Control (.fcd) file (input; blank by default).
Character*260 SCFILE
Results (.sc) file (input; blank by default).
scfile =
temporary file created
scfile = nooutput
no file created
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
line end fault invalid; bus table is full
IERR = 5
error opening RELFILE
IERR = 6
error opening FCDFILE
IERR = 7
prerequisite requirements for function not
met
IERR = 8
no faults specified
IERR = 9
error opening SCFILE
IERR = 10
SCFILE error
IERR = 11
bus SC results not available
IERR = 12
branch SC results not available
IERR = 13
three winding transformer SC results not
available
IERR = 14
incorrect SCFILE
IERR = 15
SCFILE not allowed
IERR = 16
fault analysis invalid
IERR = 17
invalid VALUES value
IERR = 18
SC result file size exceeded. Define smaller
size bus subsystems and re-run if SCFILE is re-
quired.
IERR = 19
topology error - bus(es) with bus type code
and series element status inconsistencies

---

## ASCC_SCFILE

**Python syntax**: `ierr = ascc_scfile(scfile)`

This API reads ASCC short circuit results from SCFILE and produces same ASCC output report that was gen-
erated when SCFILE was created. SCFILE is read into PSSE memory to enable displaying ASCC results onto
slider diagrams. For this API to work properly, it is required that working case in PSSE memory should be
the same Saved case that was used when creating the SCFILE.
This API routine was first introduced in release 32.0.2.
Batch command syntax:
BAT_ASCC_SCFILE  SCFILE
Python command syntax:
ierr = ascc_scfile(scfile)
Fortran command syntax:
CALL ASCC_SCFILE(SCFILE,IERR)
Where:
Character*260 SCFILE
Activity ASCC Results (.sc) file (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 7
prerequisite requirements for function not
met
IERR = 9
error opening SCFILE
IERR = 10
SCFILE error
IERR = 11
bus SC results not available
IERR = 12
branch SC results not available
IERR = 13
three winding transformer SC results not
available
IERR = 14
incorrect SCFILE
IERR = 15
SCFILE not allowed

---

## BKDY

**Python syntax**: `ierr = bkdy(sid, all, apiopt, lvlbak, flttim, bfile, ffile)`

Use this API to calculate and report circuit breaker interrupting duty for 3-phase faults at all buses in a spec-
ified subsystem of the working case (activity BKDY).
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_BKDY  SID  ALL  APIOPT  LVLBAK  FLTTIM  BFILE  FFILE
Python command syntax:
ierr = bkdy(sid, all, apiopt, lvlbak, flttim, bfile, ffile)
Fortran command syntax:
CALL BKDYNW(SID, ALL, APIOPT, LVLBAK, FLTTIM, BFILE, FFILE, IERR)
Where:
Integer SID
a valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 1
process all buses.
ALL = 0
process only buses in subsystem SID.
Integer APIOPT
mode of operation in the API (input; 1 by default).
APIOPT = 1
fault applications specified in subsystem.
APIOPT = 2
fault applications specified in FFILE.
Integer LVLBAK
number of levels back for contributions (input; 0 by default).
LVLBAK < 0
fault currents only.
LVLBAK = 0
fault currents and local contributions.
LVLBAK > 0
fault currents and local contributions, plus
contributions LVLBAK levels back.
Real FLTTIM
default fault duty time. FLTTIM >= 0.0 (input; 0.0).
Character*260 BFILE
Breaker Duty Data file (input; no default allowed).
Character*260 FFILE
Fault Specification Data file (if APIOPT is 2) (input; no default al-
lowed).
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
invalid APIOPT value
IERR = 4
invalid FLTTIM value
IERR = 5
BFILE is blank
IERR = 6
FFILE is blank
IERR = 7
generators are not converted
IERR = 8
fixed bus shunt table is full
IERR = 9
error opening BFILE or FFILE
IERR = 10
prerequisite requirements for API are not met

---

## CHECK_SEQUENCE_DATA

**Python syntax**: `ierr = check_sequence_data(sid, all, opt)`

Use this API routine to perform data checks on the selected categories of sequence data for all buses in the
working case or for all buses in a specified subsystem.
This API routine was first introduced in release 33.1.0.
Batch command syntax:
BAT_CHECK_SEQUENCE_DATA SID ALL OPT
Python command syntax:
ierr = check_sequence_data(sid, all, opt)
Fortran command syntax:
CALL CHECK_SEQUENCE_DATA(SID, ALL, OPT, IERR)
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
Integer OPT
sequence data category to be checked (input; 0 by default).
OPT = 0
all data categories
OPT = 1
load data
OPT = 2
generator unit data
OPT = 3
induction machine data
OPT = 4
fixed bus shunt data
OPT = 5
switched shunt data
OPT = 6
non-transformer branch data
OPT = 7
two-winding transformer data
OPT = 8
three-winding transformer data
OPT = 9
zero sequence mutual data
OPT = 10
non-conforming source table data
OPT = 11
non-conforming source machine data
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
IERR = 5
prerequisite requirements for API are not met

---

## FLAT

**Python syntax**: `ierr = flat(options, values)`

This API routine is obsolete. It has been replaced by the API routine  flat_2 .
Use this API to specify various levels of flat conditions in preparation for fault analysis calculations (activity
FLAT).
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_FLAT  OPTIONS(1)..OPTIONS(4)  VALUES(1)  VALUES(2)
Python command syntax:
ierr = flat(options, values)
Fortran command syntax:
CALL FLATAPI(OPTIONS, VALUES, IERR)
Where:
Integer OPTIONS (4)
array of 4 elements specifying boundary condition options(input).
OPTIONS(1)
flat option (0 by default)
OPTIONS(1) = 0
only change voltages (activity FLAT)
OPTIONS(1) = 1
set classical fault analysis conditions (activity
FLAT,CL)
OPTIONS(1) = 2
set conditions in preparation for IEC standard
909 calculations (activity FLAT,IEC)
OPTIONS(2)
tap ratio treatment flag (ignored if OP-
TIONS(1) is 0) (0 by default)
OPTIONS(2) = 0
leave tap ratios unchanged
OPTIONS(2) = 1
set tap ratios to 1.0
OPTIONS(3)
charging treatment flag (ignored if OP-
TIONS(1) is 0) (0 by default)
OPTIONS(3) = 0
leave charging unchanged
OPTIONS(3) = 1
set charging to 0.0
OPTIONS(4)
shunt treatment flag (ignored if OPTIONS(1)
is 0) (0 by default)
OPTIONS(4) = 0
leave shunts unchanged
OPTIONS(4) = 1
set line shunts to 0.0 in the positive (and
hence negative) sequence, and fixed and
switched shunts to 0.0 in all three sequence
networks
OPTIONS(4) = 2
set line shunts, fixed shunts, and switched
shunts to 0.0 in all sequence networks, and
negative and zero sequence shunt loads to
0.0
Real VALUES (2)
array of 2 elements specifying boundary condition values (ignored
unless OPTIONS(1) is 2)(input).
VALUES(1)
voltage magnitude for all buses, or 0.0 to use
present voltage magnitudes (0.0 by default)
VALUES(2)
generator power factor, or 0.0 to leave gen-
erator Mvar unchanged (0.0 by default)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid OPTIONS value
IERR = 2
invalid VALUES value
IERR = 3
prerequisite requirements for API are not met

---

## FLAT_2

**Python syntax**: `ierr = flat_2(options, values)`

This API routine is the second release of the flat conditions function. Use this API routine to specify various
levels of flat conditions in preparation for fault analysis calculations (activity FLAT)
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_FLAT_2  OPTIONS(1)..OPTIONS(8)  VALUES(1)  VALUES(2)
Python command syntax:
ierr = flat_2(options, values)
Fortran command syntax:
CALL FLAT_2(OPTIONS, VALUES, IERR)
Where:
Integer OPTIONS (8)
array of 8 elements specifying boundary condition options(input).
OPTIONS(1)
flat option (0 by default)
OPTIONS(1) = 0
only change voltages (activity FLAT)
OPTIONS(1) = 1
set classical fault analysis conditions (activity
FLAT,CL)
OPTIONS(1) = 2
set conditions in preparation for IEC standard
909 calculations (activity FLAT,IEC)
OPTIONS(2)
tap ratio treatment flag (ignored if OP-
TIONS(1) is 0) (0 by default)
OPTIONS(2) = 0
leave tap ratios unchanged
OPTIONS(2) = 1
set tap ratios to 1.0
OPTIONS(3)
charging treatment flag (ignored if OP-
TIONS(1) is 0) (0 by default)
OPTIONS(3) = 0
leave charging unchanged
OPTIONS(3) = 1
set charging to 0.0
OPTIONS(4)
fixed bus shunt treatment flag (ignored if OP-
TIONS(1) is 0) (0 by default)
OPTIONS(4) = 0
leave fixed bus shunts unchanged
OPTIONS(4) = 1
set fixed bus shunts to 0.0 in the positive
(and hence negative) sequence
OPTIONS(4) = 2
set fixed bus shunts to 0.0 in all sequence
networks
OPTIONS(5)
switched shunt treatment flag (ignored if OP-
TIONS(1) is 0) (0 by default)
OPTIONS(5) = 0
leave switched shunts unchanged
OPTIONS(5) = 1
set switched shunts to 0.0 in all sequence
networks
OPTIONS(6)
line shunt treatment flag (ignored if OP-
TIONS(1) is 0) (0 by default)
OPTIONS(6) = 0
leave line shunts unchanged
OPTIONS(6) = 1
set line shunts to 0.0 in the positive (and
hence negative) sequence
OPTIONS(6) = 2
set line shunts to 0.0 in all sequence net-
works
OPTIONS(7)
transformer magnetizing admittance treat-
ment flag (ignored if OPTIONS(1) is 0) (0 by
default)
OPTIONS(7) = 0
leave transformer magnetizing admittances
unchanged
OPTIONS(7) = 1
set transformer magnetizing admittances to
0.0 in the positive (and hence negative) se-
quence
OPTIONS(8)
load treatment flag; this option applies to
the constant power, current, and admittance
load characteristic data (specified on Load
Data records in the Power Flow Raw Data
File), and to the exceptional negative and
zero sequence load data (specified on Load
Data records in the Sequence Data File) (ig-
nored if OPTIONS(1) is 0) (0 by default)
OPTIONS(8) = 0
leave loads unchanged
OPTIONS(8) = 1
set the constant power, current and admit-
tance load to 0.0 in all sequence networks;
model (GNEG + j BNEG) in the negative se-
quence, and (GZERO + j BZERO) in the zero
sequence
OPTIONS(8) = 2
set the constant power, current and admit-
tance load to 0.0 in all sequence networks,
and (GNEG + j BNEG) to 0.0 in the negative
sequence; model (GZERO + j BZERO) in the
zero sequence
OPTIONS(8) = 3
set the constant power, current and admit-
tance load to 0.0 in all sequence networks,
(GNEG + j BNEG) to 0.0 in the negative se-
quence, and (GZERO + j BZERO) to 0.0 in the
zero sequence
Real VALUES (2)
array of 2 elements specifying boundary condition values (ignored
unless OPTIONS(1) is 2)(input).
VALUES(1)
voltage magnitude for all buses, or 0.0 to use
present voltage magnitudes (0.0 by default)
VALUES(2)
generator power factor, or 0.0 to leave gen-
erator Mvar unchanged (0.0 by default)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid OPTIONS value
IERR = 2
invalid VALUES value
IERR = 3
prerequisite requirements for API are not met

---

## IECS

**Python syntax**: `ierr = iecs(sid, all, status, brktim, iecfile, fcdfile)`

This API routine is obsolete. It has been replaced by the API routine  iecs_2 .
Use this API to apply a series of faults at various locations in the working case to compute short circuit cur-
rents according to IEC 60909 standard.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_IECS  SID ALL STATUS(1)..STATUS(8) BRKTIM IECFILE FCDFILE
Python command syntax:
ierr = iecs(sid, all, status, brktim, iecfile, fcdfile)
Fortran command syntax:
CALL IECSAPI(SID, ALL, STATUS, BRKTIM, IECFILE, FCDFILE, IERR)
Where:
Integer SID
a valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 1
process all buses
ALL = 0
process only buses in subsystem SID
Integer STATUS (8)
array of 8 elements specifying integer options(input).
STATUS(1)
three phase faults (alias is flt3ph) (0 by de-
fault)
STATUS(1) = 0
omit
STATUS(1) = 1
include
STATUS(2)
line-to-ground faults (alias is fltlg) (0 by de-
fault)
STATUS(2) = 0
omit
STATUS(2) = 1
include
STATUS(3)
line-line-to-ground faults (alias is fltllg) (0 by
default)
STATUS(3) = 0
omit
STATUS(3) = 1
include
STATUS(4)
line-to-line faults (alias is fltll) (0 by default)
STATUS(4) = 0
omit
STATUS(4) = 1
include
STATUS(5)
report option (alias is rptop) (1 by default)
STATUS(5) = 1
total fault currents
STATUS(5) = 2
fault contributions to N levels away
STATUS(5) = 3
total fault currents and fault contributions to
N levels away
STATUS(6)
number of levels back for contributions (alias
is rptlvl) (0 by default)
STATUS(6) >= 0
used if STATUS(5) = 2 or 3
STATUS(7)
location of fault (alias is fltloc) (0 by default)
STATUS(7) = 1
fault at network bus
STATUS(7) = 2
fault at LV bus of Power Station Unit (PSU)
STATUS(7) = 3
fault at auxiliary transformer (connected to
PSU) LV bus
STATUS(8)
report total fault currents in descending or-
der of magnitude (AMPS) (0 by default)
STATUS(8) = 0
do not order
STATUS(8) = 1
descending order
Real BRKTIM
breaker contact parting time in seconds (input; 5/BaseFrequency).
Character*260 IECFILE
IEC Fault Calculation Data (.iec) file (input; blank by default).
Character*260 FCDFILE
Fault Control (.fcd) file (input; blank by default).
Integer IERR
error code (output).

---

## IECS_2

**Python syntax**: `ierr = iecs_2(sid, all, status, brktim, iecfile, fcdfile, scfile)`

This API routine is obsolete. It has been replaced by the API routine  iecs_3 .
This API executes the second release of the IEC short circuit calculations function. This API is used to apply
a series of faults at various locations in the working case to compute short circuit currents according to IEC
60909 standard.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_IECS_2  SID ALL STATUS(1)..STATUS(14) BRKTIM IECFILE FCDFILE SCFILE
Python command syntax:
ierr = iecs_2(sid, all, status, brktim, iecfile, fcdfile, scfile)
Fortran command syntax:
CALL IECSAPI2(SID, ALL, STATUS, BRKTIM, IECFILE, FCDFILE, SCFILE, IERR)
Where:
Integer SID
a valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 1
process all buses
ALL = 0
process only buses in subsystem SID
Integer STATUS (14)
array of 14 elements specifying integer options(input).
STATUS(1)
three phase faults (alias is flt3ph) (0 by de-
fault)
STATUS(1) = 0
omit
STATUS(1) = 1
include
STATUS(2)
line-to-ground faults (alias is fltlg) (0 by de-
fault)
STATUS(2) = 0
omit
STATUS(2) = 1
include
STATUS(3)
line-line-to-ground faults (alias is fltllg) (0 by
default)
STATUS(3) = 0
omit
STATUS(3) = 1
include
STATUS(4)
line-to-line faults (alias is fltll) (0 by default)
STATUS(4) = 0
omit
STATUS(4) = 1
include
STATUS(5)
report option (alias is rptop) (1 by default)
STATUS(5) = 1
total fault currents
STATUS(5) = 2
fault contributions to N levels away
STATUS(5) = 3
total fault currents and fault contributions to
N levels away
STATUS(6)
number of levels back for contributions (alias
is rptlvl) (0 by default)
STATUS(6) >= 0
used if STATUS(5) = 2 or 3
STATUS(7)
location of fault (alias is fltloc) (1 by default)
STATUS(7) = 1
fault at network bus
STATUS(7) = 2
fault at LV bus of Power Station Unit (PSU)
STATUS(7) = 3
fault at auxiliary transformer (connected to
PSU) LV bus
STATUS(8)
line-out faults (alias is linout) (0 by default)
STATUS(8) = 0
omit
STATUS(8) = 1
include
STATUS(9)
line-end faults (alias is linend) (0 by default)
STATUS(9) = 0
omit
STATUS(9) = 1
include
STATUS(10)
transformer tap ratios and phase angles op-
tion (alias is tpunty) (0 by default)
STATUS(10) = 0
leave tap ratios and phase angles unchanged
STATUS(10) = 1
set tap ratios 1.0 pu and phase angles to 0.0
deg
STATUS(11)
line charging option (alias is lnchrg) (1 by de-
fault)
STATUS(11) = 1
set to 0.0 in positive and negative sequences
STATUS(11) = 2
set to 0.0 in all sequences
STATUS(11) = 3
leave line charging unchanged
STATUS(12)
loads, fixed and switched shunts and and
magnetizing admittance option (alias is shn-
top) (1 by default)
STATUS(12) = 1
set to 0.0 in the positive and negative se-
quences
STATUS(12) = 2
set to 0.0 in all sequences
STATUS(12) = 3
leave unchanged
STATUS(13)
dc line and FACTS device option (alias is
dcload) (0 by default)
STATUS(13) = 0
blocked
STATUS(13) = 1
represent as load
STATUS(14)
zero sequence transformer impedance cor-
rection option (alias is zcorec) (0 by default)
STATUS(14) = 0
ignore
STATUS(14) = 1
apply
Real BRKTIM
breaker contact parting time in seconds (input; 5/BaseFrequency).
Character*260 IECFILE
IEC Fault Calculation Data (.iec) file (input; blank by default).
Character*260 FCDFILE
Fault Control (.fcd) file (input; blank by default).
Character*260 SCFILE
Results (.sc) file (input; blank by default).
scfile =
temporary file created
scfile = nooutput
no file created
Integer IERR
error code (output).

---

## IECS_3

**Python syntax**: `ierr = iecs_3(sid, all, status, values, iecfile, fcdfile, scfile)`

This API routine is obsolete. It has been replaced by the API routine  iecs_4 .
This API executes the third release of the IEC short circuit calculations function. This API is used to apply a
series of faults at various locations in the working case to compute short circuit currents according to IEC
60909 standard.
This API routine was first introduced in release 32.0.5.
Batch command syntax:
BAT_IECS_3  SID ALL STATUS(1)..STATUS(15) VALUES(1) VALUES(2) IECFILE
FCDFILE SCFILE
Python command syntax:
ierr = iecs_3(sid, all, status, values, iecfile, fcdfile, scfile)
Fortran command syntax:
CALL IECSAPI3(SID, ALL, STATUS, VALUES, IECFILE, FCDFILE, SCFILE, IERR)
Where:
Integer SID
a valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 1
process all buses
ALL = 0
process only buses in subsystem SID
Integer STATUS (15)
array of 15 elements specifying integer options(input).
STATUS(1)
three phase faults (alias is flt3ph) (0 by de-
fault)
STATUS(1) = 0
omit
STATUS(1) = 1
include
STATUS(2)
line-to-ground faults (alias is fltlg) (0 by de-
fault)
STATUS(2) = 0
omit
STATUS(2) = 1
include
STATUS(3)
line-line-to-ground faults (alias is fltllg) (0 by
default)
STATUS(3) = 0
omit
STATUS(3) = 1
include
STATUS(4)
line-to-line faults (alias is fltll) (0 by default)
STATUS(4) = 0
omit
STATUS(4) = 1
include
STATUS(5)
report option (alias is rptop) (1 by default)
STATUS(5) = 1
total fault currents
STATUS(5) = 2
fault contributions to N levels away
STATUS(5) = 3
total fault currents and fault contributions to
N levels away
STATUS(6)
number of levels back for contributions (alias
is rptlvl) (0 by default)
STATUS(6) >= 0
used if STATUS(5) = 2 or 3
STATUS(7)
location of fault (alias is fltloc) (1 by default)
STATUS(7) = 1
fault at network bus
STATUS(7) = 2
fault at LV bus of Power Station Unit (PSU)
STATUS(7) = 3
fault at auxiliary transformer (connected to
PSU) LV bus
STATUS(8)
line-out faults (alias is linout) (0 by default)
STATUS(8) = 0
omit
STATUS(8) = 1
include
STATUS(9)
line-end faults (alias is linend) (0 by default)
STATUS(9) = 0
omit
STATUS(9) = 1
include
STATUS(10)
transformer tap ratios and phase angles op-
tion (alias is tpunty) (0 by default)
STATUS(10) = 0
leave tap ratios and phase angles unchanged
STATUS(10) = 1
set tap ratios 1.0 pu and phase angles to 0.0
deg
STATUS(11)
line charging option (alias is lnchrg) (1 by de-
fault)
STATUS(11) = 1
set to 0.0 in positive and negative sequences
STATUS(11) = 2
set to 0.0 in all sequences
STATUS(11) = 3
leave line charging unchanged
STATUS(12)
loads, fixed and switched shunts and and
magnetizing admittance option (alias is shn-
top) (1 by default)
STATUS(12) = 1
set to 0.0 in the positive and negative se-
quences
STATUS(12) = 2
set to 0.0 in all sequences
STATUS(12) = 3
leave unchanged
STATUS(13)
dc line and FACTS device option (alias is
dcload) (0 by default)
STATUS(13) = 0
blocked
STATUS(13) = 1
represent as load
STATUS(14)
zero sequence transformer impedance cor-
rection option (alias is zcorec) (0 by default)
STATUS(14) = 0
ignore
STATUS(14) = 1
apply
STATUS(15)
option for Voltage Factor C (alias is cfactor)
(1 by default)
STATUS(15) = 1
Voltage Factor C for maximum fault currents
(default)
STATUS(15) = 2
Voltage Factor C for minimum fault currents
STATUS(15) = 3
Voltage Factor C as specified by 'vfactorc' val-
ue
Real VALUES (2)
array of 2 elements specifying real values(input).
VALUES(1)
breaker contact parting time in seconds
(alias is brktim) (5/base Frequency by de-
fault)
VALUES(2)
user specified voltage factor c (alias is ucfac-
tor) (1.0 by default) This is used only when
STATUS(15)=3)
Character*260 IECFILE
IEC Fault Calculation Data (.iec) file (input; blank by default).
Character*260 FCDFILE
Fault Control (.fcd) file (input; blank by default).
Character*260 SCFILE
Results (.sc) file (input; blank by default).
scfile =
temporary file created
scfile = nooutput
no file created
Integer IERR
error code (output).

---

## IECS_4

**Python syntax**: `ierr = iecs_4(sid, all, status, values, iecfile, fcdfile, scfile)`

This API executes the fourth release of the IEC short circuit calculations function. This API is used to apply
a series of faults at various locations in the working case to compute short circuit currents according to IEC
60909 standard.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_IECS_4  SID ALL STATUS(1)..STATUS(17) VALUES(1) VALUES(2) IECFILE
FCDFILE SCFILE
Python command syntax:
ierr = iecs_4(sid, all, status, values, iecfile, fcdfile, scfile)
Fortran command syntax:
CALL IECSAPI4(SID, ALL, STATUS, VALUES, IECFILE, FCDFILE, SCFILE, IERR)
Where:
Integer SID
a valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; 1 by default).
ALL = 1
process all buses
ALL = 0
process only buses in subsystem SID
Integer STATUS (17)
array of 17 elements specifying integer options(input).
STATUS(1)
three phase faults (alias is flt3ph) (0 by de-
fault)
STATUS(1) = 0
omit
STATUS(1) = 1
include
STATUS(2)
line-to-ground faults (alias is fltlg) (0 by de-
fault)
STATUS(2) = 0
omit
STATUS(2) = 1
include
STATUS(3)
line-line-to-ground faults (alias is fltllg) (0 by
default)
STATUS(3) = 0
omit
STATUS(3) = 1
include
STATUS(4)
line-to-line faults (alias is fltll) (0 by default)
STATUS(4) = 0
omit
STATUS(4) = 1
include
STATUS(5)
report option (alias is rptop) (1 by default)
STATUS(5) = 0
fault current summary table
STATUS(5) = 1
total fault currents
STATUS(5) = 2
fault contributions to N levels away
STATUS(5) = 3
total fault currents and fault contributions to
N levels away
STATUS(6)
number of levels back for contributions (alias
is rptlvl) (0 by default)
STATUS(6) >= 0
used if STATUS(5) = 2 or 3
STATUS(7)
location of fault (alias is fltloc) (0 by default)
STATUS(7) = 0
fault at network bus
STATUS(7) = 1
fault at LV bus of Power Station Unit (PSU)
STATUS(7) = 2
fault at auxiliary transformer (connected to
PSU) LV bus
STATUS(8)
line-out faults (alias is linout) (0 by default)
STATUS(8) = 0
omit
STATUS(8) = 1
include
STATUS(9)
line-end faults (alias is linend) (0 by default)
STATUS(9) = 0
omit
STATUS(9) = 1
include
STATUS(10)
transformer tap ratios and phase shift angles
option (alias is tpunty) (0 by default)
STATUS(10) = 0
leave tap ratios and phase shift angles un-
changed
STATUS(10) = 1
set tap ratios to 1.0 pu and phase shift an-
gles to 0 deg
STATUS(10) = 2
set tap ratios to 1.0 pu and phase shift an-
gles unchanged
STATUS(10) = 3
set tap ratios unchanged and phase shift an-
gles to 0 deg
STATUS(11)
line charging option (alias is lnchrg) (1 by de-
fault)
STATUS(11) = 0
leave unchanged
STATUS(11) = 1
set to 0.0 in the positive and negative se-
quences
STATUS(11) = 2
set to 0.0 in all sequences
STATUS(12)
line, fixed and switched shunts, and magne-
tizing admittance option (alias is shntop) (1
by default)
STATUS(12) = 0
leave unchanged
STATUS(12) = 1
set to 0.0 in the positive and negative se-
quences
STATUS(12) = 2
set to 0.0 in all sequences
STATUS(13)
dc line and FACTS device option (alias is
dcload) (0 by default)
STATUS(13) = 0
blocked
STATUS(13) = 1
represent as load
STATUS(14)
zero sequence transformer impedance cor-
rection option (alias is zcorec) (0 by default)
STATUS(14) = 0
ignore
STATUS(14) = 1
apply
STATUS(15)
option for Voltage Factor C (alias is cfactor)
(0 by default)
STATUS(15) = 0
Voltage Factor C for maximum fault currents
STATUS(15) = 1
Voltage Factor C for minimum fault currents
STATUS(15) = 2
Voltage Factor C as specified by 'ucfactor' val-
ue for maximum fault current calculations
STATUS(15) = 3
Voltage Factor C as specified by 'ucfactor' val-
ue for minimum fault current calculations
STATUS(16)
load option (alias is loadop) (1 by default)
STATUS(16) = 0
leave unchanged
STATUS(16) = 1
set to 0.0 in the positive and negative se-
quences
STATUS(16) = 2
set to 0.0 in all sequences
STATUS(17)
fault analysis generator reactance option;
ignored if generators are already "convert-
ed" (alias is genxop) (0 by default)
STATUS(17) = 0
use subtransient reactance
STATUS(17) = 1
use transient reactance
STATUS(17) = 2
use synchronous reactance
Real VALUES (2)
array of 2 elements specifying real values(input).
VALUES(1)
breaker contact parting time in seconds
(alias is brktim) (5/base Frequency by de-
fault)
VALUES(2)
user specified voltage factor c (alias is ucfac-
tor) (1.0 by default) This is used only when
STATUS(15)=2 or 3)
Character*260 IECFILE
IEC Fault Calculation Data (.iec) file (input; blank by default).
Character*260 FCDFILE
Fault Control (.fcd) file (input; blank by default).
Character*260 SCFILE
Results (.sc) file (input; blank by default).
scfile =
temporary file created
scfile = nooutput
no file created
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
invalid VALUES value
IERR = 5
no faults specified
IERR = 6
error opening IECFILE
IERR = 7
error opening FCDFILE
IERR = 8
prerequisite requirements for API are not met
IERR = 9
error opening SCFILE
IERR = 10
SCFILE error
IERR = 11
bus SC results not available
IERR = 12
branch SC results not available
IERR = 13
three winding transformer SC results not
available
IERR = 14
incorrect SCFILE
IERR = 15
SCFILE not allowed

---

## IECS_SCFILE

**Python syntax**: `ierr = iecs_scfile(scfile)`

This API reads IECS short circuit results from SCFILE and produces same IECS output report that was gener-
ated when SCFILE was created. SCFILE is read into PSSE memory to enable displaying IECS results onto slid-
er diagrams. For this API to work properly, it is required that working case in PSSE memory should be the
same Saved case that was used when creating the SCFILE.
This API routine was first introduced in release 32.0.3.
Batch command syntax:
BAT_IECS_SCFILE  SCFILE
Python command syntax:
ierr = iecs_scfile(scfile)
Fortran command syntax:
CALL IECS_SCFILE(SCFILE,IERR)
Where:
Character*260 SCFILE
IEC Results (.sc) file (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 7
prerequisite requirements for function not
met
IERR = 9
error opening SCFILE
IERR = 10
SCFILE error
IERR = 11
bus SC results not available
IERR = 12
branch SC results not available
IERR = 13
three winding transformer SC results not
available
IERR = 14
incorrect SCFILE
IERR = 15
SCFILE not allowed

---

## NEWSEQ

**Python syntax**: `ierr = newseq()`

Use this API to initialize the fault analysis data arrays, set them to default values, and set the flag indicating
that sequence data is present in the working case.
This API routine was first introduced in release 29.0.0.
Batch command syntax:
BAT_NEWSEQ
Python command syntax:
ierr = newseq()
Fortran command syntax:
CALL NEWSEQ(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## SCEQ

**Python syntax**: `ierr = sceq(sid, all, status, thresh, rfile, sfile)`

Use this API to construct network equivalents of the positive and zero sequence networks and calculates
source impedances at equivalent source nodes for all three sequences in preparation for the unbalanced
fault analysis activities of PSSE.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SCEQ  SID  ALL  STATUS  THRESH  RFILE  SFILE
Python command syntax:
ierr = sceq(sid, all, status, thresh, rfile, sfile)
Fortran command syntax:
CALL SCEQNW(SID, ALL, STATUS, THRESH, RFILE, SFILE, IERR)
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
transformer impedance correction option (input; 1 by default).
STATUS = 0
do not apply to zero sequence
STATUS = 1
apply to zero sequence
Real THRESH
equivalent branch threshold tolerance (input; 10.0).
Character*260 RFILE
power flow raw data file; blank for none (input; blank by default).
Character*260 SFILE
sequence data file; blank for none (input; blank by default).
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
case is not subject to classical assumptions
IERR = 5
generators are not converted
IERR = 6
error writing the working case to a temporary
file
IERR = 7
no buses being retained
IERR = 8
no buses being processed for equivalence
IERR = 9
too many branches in the equivalent
IERR = 10
bus type codes other than 1, 2, 4, 5 and 6
present
IERR = 11
substations present in subsystem to be equiv-
alenced
IERR = 12
error opening RFILE or SFILE
IERR = 13
error opening temporary file
IERR = 14
prerequisite requirements for API are not met

---

## SCGR

**Python syntax**: `ierr = scgr(sid, all, apiopt, status)`

This API routine is obsolete. It has been replaced by the API routine  ascc_2 .
This API no longer performs any action. Usage in previous releases described below. Use this API routine to
calculate three phase and line-to-ground fault solutions. Results may be programmatically accessed via the
internally accessible fetch routines SCGTXT, SCGBUS, SCGBRN, and SCG3WN.
Usage is:
- invoke SCGR API with APIOPT = 0;
- multiple calls to fetch routines;
- optionally, repeat of above steps for different fault and/or different pre-fault conditions;
- final invocation of SCGR API with APIOPT = 1.
This API routine was first introduced in release 29.0.0.
Batch command syntax:
BAT_SCGR SID ALL APIOPT STATUS(1)..STATUS(8)
Python command syntax:
ierr = scgr(sid, all, apiopt, status)
Fortran command syntax:
CALL SCGRAPI(SID, ALL, APIOPT, STATUS, IERR)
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
Integer APIOPT
mode of operation of SCGRAPI (input; 0 by default).
APIOPT = 0
apply fault calculations and fill arrays used by
fetch routines
APIOPT = 1
deallocate arrays used by fetch routines
Integer STATUS (8)
array of 8 elements specifying fault and options(input).
STATUS(1)
fault type (0 by default)
STATUS(1) = 0
three-phase
STATUS(1) = 1
line-to-ground
STATUS(2)
L-G fault (ignored if STATUS(1) is 0) (0 by de-
fault)
STATUS(2) = 0
A phase
STATUS(2) = 1
3 * I0
STATUS(3)
fault location (0 by default)
STATUS(3) = 0
all buses in subsystem
STATUS(3) > 0
bus number of the subsystem bus to be fault-
ed
STATUS(4)
flat conditions option (0 by default)
STATUS(4) = 0
working case conditions
STATUS(4) = 1
flat conditions
STATUS(5)
double-precision fault calculation option (ig-
nored, but must be specified as 0 or 1; 0 by
default; double precision always used)
STATUS(6)
dc line and FACTS device option (ignored if
STATUS(4) is 1) (0 by default)
STATUS(6) = 0
block
STATUS(6) = 1
represent as load
STATUS(7)
transformer impedance correction option (ig-
nored if STATUS(1) is 0 or STATUS(4) is 1 (1
by default)
STATUS(7) = 0
do not apply to zero sequence
STATUS(7) = 1
apply to zero sequence
STATUS(8)
branch results option (0 by default)
STATUS(8) = 0
currents
STATUS(8) = 1
apparent impedances
Integer IERR
error code (output).
IERR = 1
SCGR is obsolete; use "Fault>Automatic se-
quencing fault calculation (ASCC).." (API rou-
tine ASCC_2)
IERR = 8
prerequisite requirements for API are not met

---

## SCMU

**Python syntax**: `ierr = scmu(apiopt, options, rval, cktarg)`

This API routine is obsolete. It has been replaced by the API routine  scmu_2 .
Use this API to calculate simultaneous unbalances. It must be called once with APIOPT set to 1, once for
each of the simultaneous faults to be applied with APIOPT set to 2, and once with APIOPT set to 3.
This API routine was first introduced in release 29.0.0.
Batch command syntax:
BAT_SCMU  APIOPT  OPTIONS(1)..OPTIONS(7)  RVAL(1)..RVAL(5)  CKTARG
Python command syntax:
ierr = scmu(apiopt, options, rval, cktarg)
Fortran command syntax:
CALL SCMUAPI(APIOPT, OPTIONS, RVAL, CKTARG, IERR)
Where:
Integer APIOPT
mode of operation (input; no default allowed).
APIOPT = 1
Initialize; automatically runs activity SEQD if
the sequence network setup option setting is
enabled.
APIOPT = 2
Specify an unbalance to be applied; must be
called once for each simultaneous unbalance
to be imposed.
APIOPT = 3
Solve in the presence of the specified unbal-
ances and terminate.
APIOPT = 4
Remove specified unbalances (cancels any
unbalances specified by any preceding
APIOPT 2 references, and leaves memory as
it is immediately following an APIOPT 1 refer-
ence).
Integer OPTIONS (7)
array of 7 elements specifying options and input values to be used
in the current calculation phase. It is ignored when APIOPT is 3 or 4.
When APIOPT is 1, OPTIONS(1), OPTIONS(2) and OPTIONS(3) define
options to be used in the construction of the sequence admittance
matrices. These values are used only when the sequence network
setup option is enabled, and activity SEQD is to be automatically exe-
cuted.(input).
OPTIONS(1)
Specify it per additional conditions as below.
When APIOPT=1, dc line and FACTS device option, 0 by default.
OPTIONS(1) = 0
Block and ignore
OPTIONS(1) = 1
Convert to constant admittance load
When APIOPT=2, define the type of unbalance to be applied, no
default allowed
OPTIONS(1) = 1
First line-to-ground fault
OPTIONS(1) = 2
Second line-to-ground fault
OPTIONS(1) = 3
First line-to-line or line-to-line-to-ground
fault
OPTIONS(1) = 4
Second line-to-line or line-to-line-to-ground
fault
OPTIONS(1) = 5
One phase closed
OPTIONS(1) = 6
Two phases closed
OPTIONS(1) = 7
Three-phase fault (uses fault types 2 and 4)
OPTIONS(1) = 8
Branch unbalance with one end opened
OPTIONS(1) = 9
Branch unbalance with both ends closed
OPTIONS(2)
Specify it per additional conditions as below.
When APIOPT=1, transformer impedance correction option, 1
by default.
OPTIONS(2) = 0
Do not apply to zero sequence
OPTIONS(2) = 1
Apply to zero sequence
When APIOPT=2 and OPTIONS(1)=1 or 2 (LG), no default al-
lowed.
OPTIONS(2) = None
Bus to be faulted
When APIOPT=2 and OPTIONS(1)=3 or 4 (LLG), no default al-
lowed.
OPTIONS(2) = None
Bus to be faulted
When APIOPT=2 and OPTIONS(1)=5 (1 phase closed), no default
allowed.
OPTIONS(2) = None
One of the buses to be connected by the
phase closed unbalance
When APIOPT=2 and OPTIONS(1)=6 (2 phases closed), no de-
fault allowed.
OPTIONS(2) = None
One of the buses to be connected by the
phase closed unbalance
When APIOPT=2 and OPTIONS(1)=7 (3PH), no default allowed.
OPTIONS(2) = None
Bus to be faulted
When APIOPT=2 and OPTIONS(1)=8 (one end open), no default
allowed.
OPTIONS(2) = None
One of the buses connected by the branch
to be faulted
When APIOPT=2 and OPTIONS(1)=9 (both ends closed), no de-
fault allowed.
OPTIONS(2) = None
One of the buses connected by the branch
to be faulted
OPTIONS(3)
Specify it per additional conditions as below.
When APIOPT=1, fault analysis generator reactance option, ig-
nored if generators are already "converted", 0 by default.
OPTIONS(3) = 0
Use subtransient reactance
OPTIONS(3) = 1
Use transient reactance
OPTIONS(3) = 2
Use synchronous reactance
When APIOPT=2 and OPTIONS(1)=1 or 2 (LG), faulted phase, 1
by default.
OPTIONS(3) = 1
Phase A
OPTIONS(3) = 2
Phase B
OPTIONS(3) = 3
Phase C
When APIOPT=2 and OPTIONS(1)=3 or 4 (LLG), excluded phase,
1 by default.
OPTIONS(3) = 1
Phase A
OPTIONS(3) = 2
Phase B
OPTIONS(3) = 3
Phase C
When APIOPT=2 and OPTIONS(1)=5 (1 phase closed), no default
allowed.
OPTIONS(3) = None
The other bus to be connected by the phase
closed unbalance
When APIOPT=2 and OPTIONS(1)=6 (2 phases closed), no de-
fault allowed.
OPTIONS(3) = None
The other bus to be connected by the phase
closed unbalance
When APIOPT=2 and OPTIONS(1)=8 (one end open), no default
allowed.
OPTIONS(3) = None
Another bus connected by the branch to be
faulted
When APIOPT=2 and OPTIONS(1)=9 (both ends closed), no de-
fault allowed.
OPTIONS(3) = None
The other bus connected by the branch to
be faulted
OPTIONS(4)
Specify it per additional conditions as below.
When APIOPT=2 and OPTIONS(1)=5 (1 phase closed), phase to
be closed, 1 by default.
OPTIONS(4) = 1
Phase A
OPTIONS(4) = 2
Phase B
OPTIONS(4) = 3
Phase C
When APIOPT=2 and OPTIONS(1)=6 (2 phases closed), excluded
phase, 1 by default.
OPTIONS(4) = 1
Phase A
OPTIONS(4) = 2
Phase B
OPTIONS(4) = 3
Phase C
When APIOPT=2 and OPTIONS(1)=8 (one end open), 0 by de-
fault.
OPTIONS(4) = None
Third bus connected by the three-winding
transformer to be faulted, or zero for a two
terminal branch
When APIOPT=2 and OPTIONS(1)=9 (both ends closed), type of
in-line fault to be applied (1 by default).
OPTIONS(4) = 1
Line-to-ground
OPTIONS(4) = 2
Line-to-line or line-to-line-to-ground fault
OPTIONS(4) = 3
Three-phase
OPTIONS(5)
Specify it per additional conditions as below.
When APIOPT=2 and OPTIONS(1)=8 (one end open), type of in-
line fault to be applied (1 by default).
OPTIONS(5) = 1
Line-to-ground
OPTIONS(5) = 2
Line-to-line or line-to-line-to-ground fault
OPTIONS(5) = 3
Three-phase
When APIOPT=2, OPTIONS(1)=9 (both ends closed) and OP-
TIONS(4)=1, faulted phase (1 by default).
OPTIONS(5) = 1
Phase A
OPTIONS(5) = 2
Phase B
OPTIONS(5) = 3
Phase C
When APIOPT=2, OPTIONS(1)=9 (both ends closed) and OP-
TIONS(4)=2, excluded phase (1 by default).
OPTIONS(5) = 1
Phase A
OPTIONS(5) = 2
Phase B
OPTIONS(5) = 3
Phase C
OPTIONS(6)
Specify it per additional conditions as below.
When APIOPT=2, OPTIONS(1)=8 (one end open) and OP-
TIONS(5)=1, faulted phase (1 by default).
OPTIONS(6) = 1
Phase A
OPTIONS(6) = 2
Phase B
OPTIONS(6) = 3
Phase C
When APIOPT=2, OPTIONS(1)=8 (one end open) and OP-
TIONS(5)=2, excluded phase (1 by default).
OPTIONS(6) = 1
Phase A
OPTIONS(6) = 2
Phase B
OPTIONS(6) = 3
Phase C
OPTIONS(7)
Specify it per additional conditions as below.
When APIOPT=2, OPTIONS(1)=8 (one end open), OPTIONS(2) by
default.
OPTIONS(7) = None
Opened end bus (must be identical to one of
OPTIONS(2), OPTIONS(3), or, if it is non-ze-
ro, OPTIONS(4))
Real RVAL (5)
array of 5 elements specifying input values used to define the current
fault; ignored except when APIOPT is 2. The elements of RVAL are de-
pendent on the value specified for OPTIONS(1).(input).
RVAL(1)
Specify it per additional conditions as below.
When APIOPT=2, OPTIONS(1)=1 or 2 (LG), 0.0 by default.
RVAL(1) = None
Resistance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=3 or 4 (LLG), 0.0 by default.
RVAL(1) = None
Resistance of the complex L-L fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=5 (1 phase closed), 0.0 by de-
fault.
RVAL(1) = None
Resistance of the complex phase impedance
in pu
When APIOPT=2, OPTIONS(1)=6 (2 phases closed), 0.0 by de-
fault.
RVAL(1) = None
Resistance of the complex phase impedance
in pu
When APIOPT=2, OPTIONS(1)=8 (one end open), OPTIONS(5)=1,
0.0 by default.
RVAL(1) = None
Resistance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=8 (one end open), OPTIONS(5)=2,
0.0 by default.
RVAL(1) = None
Resistance of the complex L-L fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=9 (both ends closed), OP-
TIONS(4)=1, 0.0 by default.
RVAL(1) = None
Resistance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=9 (both ends closed), OP-
TIONS(4)=2, 0.0 by default.
RVAL(1) = None
Resistance of the complex L-L fault imped-
ance in pu
RVAL(2)
Specify it per additional conditions as below.
When APIOPT=2, OPTIONS(1)=1 or 2 (LG), 0.0 by default.
RVAL(2) = None
Reactance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=3 or 4 (LLG), 0.0 by default.
RVAL(2) = None
Reactance of the complex L-L fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=5 (1 phase closed), 0.0 by de-
fault.
RVAL(2) = None
Reactance of the complex phase impedance
in pu
When APIOPT=2, OPTIONS(1)=6 (2 phases closed), 0.0 by de-
fault.
RVAL(2) = None
Reactance of the complex phase impedance
in pu
When APIOPT=2, OPTIONS(1)=8 (one end open), OPTIONS(5)=1,
0.0 by default.
RVAL(2) = None
Reactance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=8 (one end open), OPTIONS(5)=2,
0.0 by default.
RVAL(2) = None
Reactance of the complex L-L fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=9 (both ends closed), OP-
TIONS(4)=1, 0.0 by default.
RVAL(2) = None
Reactance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=9 (both ends closed), OP-
TIONS(4)=2, 0.0 by default.
RVAL(2) = None
Reactance of the complex L-L fault imped-
ance in pu
RVAL(3)
Specify it per additional conditions as below.
When APIOPT=2, OPTIONS(1)=3 or 4 (LLG), 0.0 by default.
RVAL(3) = None
Resistance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=8 (one end open), OPTIONS(5)=2,
0.0 by default.
RVAL(3) = None
Resistance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=9 (both ends closed), OP-
TIONS(4)=2, 0.0 by default.
RVAL(3) = None
Resistance of the complex L-G fault imped-
ance in pu
RVAL(4)
Specify it per additional conditions as below.
When APIOPT=2, OPTIONS(1)=3 or 4 (LLG), 0.0 by default.
RVAL(4) = None
Reactance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=8 (one end open), OPTIONS(5)=2,
0.0 by default.
RVAL(4) = None
Reactance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=9 (both ends closed), OP-
TIONS(4)=2, 0.0 by default.
RVAL(4) = None
Reactance of the complex L-G fault imped-
ance in pu
RVAL(5)
Specify it per additional conditions as below.
When APIOPT=2, OPTIONS(1)=8 (one end open), 1.0 by default.
RVAL(5) = None
fault location from closed end bus in pu of
total line length; must be 1.0 if the branch is
a transformer
When APIOPT=2, OPTIONS(1)=9 (both ends closed), 0.5 by de-
fault.
RVAL(5) = None
fault location from bus OPTIONS(2) in pu of
total line length
Character*2 CKTARG
circuit identifier of branch to be faulted; ignored except when APIOPT
is 2 and OPTIONS(1) is 8 or 9 (input; '1' by default).
Integer IERR
error code (output).

---

## SCMU_2

**Python syntax**: `ierr = scmu_2(apiopt, options, rval, cktarg)`

Use this API to calculate simultaneous unbalances. It must be called once with APIOPT set to 1, once for
each of the simultaneous faults to be applied with APIOPT set to 2, and once with APIOPT set to 3.
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_SCMU_2  APIOPT  OPTIONS(1)..OPTIONS(7)  RVAL(1)..RVAL(5)  CKTARG
Python command syntax:
ierr = scmu_2(apiopt, options, rval, cktarg)
Fortran command syntax:
CALL SCMU_2(APIOPT, OPTIONS, RVAL, CKTARG, IERR)
Where:
Integer APIOPT
mode of operation (input; no default allowed).
APIOPT = 1
Initialize; automatically runs activity SEQD if
the sequence network setup option setting is
enabled.
APIOPT = 2
Specify an unbalance to be applied; must be
called once for each simultaneous unbalance
to be imposed.
APIOPT = 3
Solve in the presence of the specified unbal-
ances and terminate.
APIOPT = 4
Remove specified unbalances (cancels any
unbalances specified by any preceding
APIOPT 2 references, and leaves memory as
it is immediately following an APIOPT 1 refer-
ence).
Integer OPTIONS (7)
array of 7 elements specifying options and input values to be used
in the current calculation phase. It is ignored when APIOPT is 3 or 4.
When APIOPT is 1, OPTIONS(1), OPTIONS(2) and OPTIONS(3) define
options to be used in the construction of the sequence admittance
matrices. These values are used only when the sequence network
setup option is enabled, and activity SEQD is to be automatically exe-
cuted.(input).
OPTIONS(1)
Specify it per additional conditions as below.
When APIOPT=1, dc line and FACTS device option, 0 by default.
OPTIONS(1) = 0
Block and ignore
OPTIONS(1) = 1
Convert to constant admittance load
When APIOPT=2, define the type of unbalance to be applied, no
default allowed
OPTIONS(1) = 1
First line-to-ground fault
OPTIONS(1) = 2
Second line-to-ground fault
OPTIONS(1) = 3
First line-to-line or line-to-line-to-ground
fault
OPTIONS(1) = 4
Second line-to-line or line-to-line-to-ground
fault
OPTIONS(1) = 5
One phase closed
OPTIONS(1) = 6
Two phases closed
OPTIONS(1) = 7
Three-phase fault (uses fault types 2 and 4)
OPTIONS(1) = 8
Branch unbalance with one end opened
OPTIONS(1) = 9
Branch unbalance with both ends closed
OPTIONS(2)
Specify it per additional conditions as below.
When APIOPT=1, transformer impedance correction option, 1
by default.
OPTIONS(2) = 0
Do not apply to zero sequence
OPTIONS(2) = 1
Apply to zero sequence
When APIOPT=2 and OPTIONS(1)=1 or 2 (LG), no default al-
lowed.
OPTIONS(2) = None
Bus to be faulted
When APIOPT=2 and OPTIONS(1)=3 or 4 (LLG), no default al-
lowed.
OPTIONS(2) = None
Bus to be faulted
When APIOPT=2 and OPTIONS(1)=5 (1 phase closed), no default
allowed.
OPTIONS(2) = None
One of the buses to be connected by the
phase closed unbalance
When APIOPT=2 and OPTIONS(1)=6 (2 phases closed), no de-
fault allowed.
OPTIONS(2) = None
One of the buses to be connected by the
phase closed unbalance
When APIOPT=2 and OPTIONS(1)=7 (3PH), no default allowed.
OPTIONS(2) = None
Bus to be faulted
When APIOPT=2 and OPTIONS(1)=8 (one end open), no default
allowed.
OPTIONS(2) = None
One of the buses connected by the branch
to be faulted
When APIOPT=2 and OPTIONS(1)=9 (both ends closed), no de-
fault allowed.
OPTIONS(2) = None
One of the buses connected by the branch
to be faulted
OPTIONS(3)
Specify it per additional conditions as below.
When APIOPT=1, fault analysis generator reactance option, ig-
nored if generators are already "converted", 0 by default.
OPTIONS(3) = 0
Use subtransient reactance
OPTIONS(3) = 1
Use transient reactance
OPTIONS(3) = 2
Use synchronous reactance
When APIOPT=2 and OPTIONS(1)=1 or 2 (LG), 0 by default.
OPTIONS(3) = None
Number of node whose bus section is to be
faulted
When APIOPT=2 and OPTIONS(1)=3 or 4 (LLG), 0 by default.
OPTIONS(3) = None
Number of node whose bus section is to be
faulted
When APIOPT=2 and OPTIONS(1)=5 (1 phase closed), 0 by de-
fault.
OPTIONS(3) = None
Number of node whose bus section is to be
connected
When APIOPT=2 and OPTIONS(1)=6 (2 phases closed), 0 by de-
fault.
OPTIONS(3) = None
Number of node whose bus section is to be
connected
When APIOPT=2 and OPTIONS(1)=7 (3PH), 0 by default.
OPTIONS(3) = None
Number of node whose bus section is to be
faulted
When APIOPT=2 and OPTIONS(1)=8 (one end open), no default
allowed.
OPTIONS(3) = None
Another bus connected by the branch to be
faulted
When APIOPT=2 and OPTIONS(1)=9 (both ends closed), no de-
fault allowed.
OPTIONS(3) = None
The other bus connected by the branch to
be faulted
OPTIONS(4)
Specify it per additional conditions as below.
When APIOPT=2 and OPTIONS(1)=1 or 2 (LG), faulted phase, 1
by default.
OPTIONS(4) = 1
Phase A
OPTIONS(4) = 2
Phase B
OPTIONS(4) = 3
Phase C
When APIOPT=2 and OPTIONS(1)=3 or 4 (LLG), excluded phase,
1 by default.
OPTIONS(4) = 1
Phase A
OPTIONS(4) = 2
Phase B
OPTIONS(4) = 3
Phase C
When APIOPT=2 and OPTIONS(1)=5 (1 phase closed), no default
allowed.
OPTIONS(4) = None
The other bus to be connected by the phase
closed unbalance
When APIOPT=2 and OPTIONS(1)=6 (2 phases closed), no de-
fault allowed.
OPTIONS(4) = None
The other bus to be connected by the phase
closed unbalance
When APIOPT=2 and OPTIONS(1)=8 (one end open), 0 by de-
fault.
OPTIONS(4) = None
Third bus connected by the three-winding
transformer to be faulted, or zero for a two
terminal branch
When APIOPT=2 and OPTIONS(1)=9 (both ends closed), type of
in-line fault to be applied (1 by default).
OPTIONS(4) = 1
Line-to-ground
OPTIONS(4) = 2
Line-to-line or line-to-line-to-ground fault
OPTIONS(4) = 3
Three-phase
OPTIONS(5)
Specify it per additional conditions as below.
When APIOPT=2 and OPTIONS(1)=5 (1 phase closed), 0 by de-
fault.
OPTIONS(5) = None
Number of node whose bus section is to be
connected
When APIOPT=2 and OPTIONS(1)=6 (2 phases closed), 0 by de-
fault.
OPTIONS(5) = None
Number of node whose bus section is to be
connected
When APIOPT=2 and OPTIONS(1)=8 (one end open), type of in-
line fault to be applied (1 by default).
OPTIONS(5) = 1
Line-to-ground
OPTIONS(5) = 2
Line-to-line or line-to-line-to-ground fault
OPTIONS(5) = 3
Three-phase
When APIOPT=2, OPTIONS(1)=9 (both ends closed) and OP-
TIONS(4)=1, faulted phase (1 by default).
OPTIONS(5) = 1
Phase A
OPTIONS(5) = 2
Phase B
OPTIONS(5) = 3
Phase C
When APIOPT=2, OPTIONS(1)=9 (both ends closed) and OP-
TIONS(4)=2, excluded phase (1 by default).
OPTIONS(5) = 1
Phase A
OPTIONS(5) = 2
Phase B
OPTIONS(5) = 3
Phase C
OPTIONS(6)
Specify it per additional conditions as below.
When APIOPT=2 and OPTIONS(1)=5 (1 phase closed), phase to
be closed, 1 by default.
OPTIONS(6) = 1
Phase A
OPTIONS(6) = 2
Phase B
OPTIONS(6) = 3
Phase C
When APIOPT=2 and OPTIONS(1)=6 (2 phases closed), excluded
phase, 1 by default.
OPTIONS(6) = 1
Phase A
OPTIONS(6) = 2
Phase B
OPTIONS(6) = 3
Phase C
When APIOPT=2, OPTIONS(1)=8 (one end open) and OP-
TIONS(5)=1, faulted phase (1 by default).
OPTIONS(6) = 1
Phase A
OPTIONS(6) = 2
Phase B
OPTIONS(6) = 3
Phase C
When APIOPT=2, OPTIONS(1)=8 (one end open) and OP-
TIONS(5)=2, excluded phase (1 by default).
OPTIONS(6) = 1
Phase A
OPTIONS(6) = 2
Phase B
OPTIONS(6) = 3
Phase C
OPTIONS(7)
Specify it per additional conditions as below.
When APIOPT=2, OPTIONS(1)=8 (one end open), OPTIONS(2) by
default.
OPTIONS(7) = None
Opened end bus (must be identical to one of
OPTIONS(2), OPTIONS(3), or, if it is non-ze-
ro, OPTIONS(4))
Real RVAL (5)
array of 5 elements specifying input values used to define the current
fault; ignored except when APIOPT is 2. The elements of RVAL are de-
pendent on the value specified for OPTIONS(1).(input).
RVAL(1)
Specify it per additional conditions as below.
When APIOPT=2, OPTIONS(1)=1 or 2 (LG), 0.0 by default.
RVAL(1) = None
Resistance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=3 or 4 (LLG), 0.0 by default.
RVAL(1) = None
Resistance of the complex L-L fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=5 (1 phase closed), 0.0 by de-
fault.
RVAL(1) = None
Resistance of the complex phase impedance
in pu
When APIOPT=2, OPTIONS(1)=6 (2 phases closed), 0.0 by de-
fault.
RVAL(1) = None
Resistance of the complex phase impedance
in pu
When APIOPT=2, OPTIONS(1)=8 (one end open), OPTIONS(5)=1,
0.0 by default.
RVAL(1) = None
Resistance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=8 (one end open), OPTIONS(5)=2,
0.0 by default.
RVAL(1) = None
Resistance of the complex L-L fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=9 (both ends closed), OP-
TIONS(4)=1, 0.0 by default.
RVAL(1) = None
Resistance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=9 (both ends closed), OP-
TIONS(4)=2, 0.0 by default.
RVAL(1) = None
Resistance of the complex L-L fault imped-
ance in pu
RVAL(2)
Specify it per additional conditions as below.
When APIOPT=2, OPTIONS(1)=1 or 2 (LG), 0.0 by default.
RVAL(2) = None
Reactance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=3 or 4 (LLG), 0.0 by default.
RVAL(2) = None
Reactance of the complex L-L fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=5 (1 phase closed), 0.0 by de-
fault.
RVAL(2) = None
Reactance of the complex phase impedance
in pu
When APIOPT=2, OPTIONS(1)=6 (2 phases closed), 0.0 by de-
fault.
RVAL(2) = None
Reactance of the complex phase impedance
in pu
When APIOPT=2, OPTIONS(1)=8 (one end open), OPTIONS(5)=1,
0.0 by default.
RVAL(2) = None
Reactance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=8 (one end open), OPTIONS(5)=2,
0.0 by default.
RVAL(2) = None
Reactance of the complex L-L fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=9 (both ends closed), OP-
TIONS(4)=1, 0.0 by default.
RVAL(2) = None
Reactance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=9 (both ends closed), OP-
TIONS(4)=2, 0.0 by default.
RVAL(2) = None
Reactance of the complex L-L fault imped-
ance in pu
RVAL(3)
Specify it per additional conditions as below.
When APIOPT=2, OPTIONS(1)=3 or 4 (LLG), 0.0 by default.
RVAL(3) = None
Resistance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=8 (one end open), OPTIONS(5)=2,
0.0 by default.
RVAL(3) = None
Resistance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=9 (both ends closed), OP-
TIONS(4)=2, 0.0 by default.
RVAL(3) = None
Resistance of the complex L-G fault imped-
ance in pu
RVAL(4)
Specify it per additional conditions as below.
When APIOPT=2, OPTIONS(1)=3 or 4 (LLG), 0.0 by default.
RVAL(4) = None
Reactance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=8 (one end open), OPTIONS(5)=2,
0.0 by default.
RVAL(4) = None
Reactance of the complex L-G fault imped-
ance in pu
When APIOPT=2, OPTIONS(1)=9 (both ends closed), OP-
TIONS(4)=2, 0.0 by default.
RVAL(4) = None
Reactance of the complex L-G fault imped-
ance in pu
RVAL(5)
Specify it per additional conditions as below.
When APIOPT=2, OPTIONS(1)=8 (one end open), 1.0 by default.
RVAL(5) = None
fault location from closed end bus in pu of
total line length; must be 1.0 if the branch is
a transformer
When APIOPT=2, OPTIONS(1)=9 (both ends closed), 0.5 by de-
fault.
RVAL(5) = None
fault location from bus OPTIONS(2) in pu of
total line length
Character*2 CKTARG
circuit identifier of branch to be faulted; ignored except when APIOPT
is 2 and OPTIONS(1) is 8 or 9 (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
unexpected APIOPT value
IERR = 2
invalid APIOPT value
IERR = 3
invalid unbalance type
IERR = 4
bus not found
IERR = 5
bus is out-of-service
IERR = 6
invalid phase value
IERR = 7
branch not found
IERR = 8
three-winding transformer not found
IERR = 9
invalid open end bus
IERR = 10
invalid distance factor
IERR = 11
terminated due to invalid fault specification
or application
IERR = 12
SEQD results are not compatible with the
working case
IERR = 13
fault analysis is invalid due to the presence of
in-service induction machines that are in the
"stalled" or "tripped" state
IERR = 14
bus type code and series element status in-
consistencies
IERR = 15
invalid OPTIONS value (from SEQD)
IERR = 16
prerequisite requirements for API are not met

---

## SCOP

**Python syntax**: `ierr = scop(sid, all, units, apiopt)`

Use this API to tabulate unbalanced fault solution output. It gives fault currents arriving at a bus. It must be
preceded by the execution of activity SCMU, either interactively, from a response file, or via Python. It must
then be referenced using one of the following procedures: (a) One reference with APIOPT=1, followed by
any number of references with APIOPT=2, followed by one reference with APIOPT=3. (b) One reference
with APIOPT=0. This automatically combines the processing of one APIOPT 1 reference, followed by one
APIOPT 2 reference, followed by one APIOPT 3 reference.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SCOP SID ALL UNITS APIOPT
Python command syntax:
ierr = scop(sid, all, units, apiopt)
Fortran command syntax:
CALL SCOPAPI(SID, ALL, UNITS, APIOPT, IERR)
Where:
Integer SID
a valid subsystem identifier; used only when APIOPT is 0 or 2 and ALL
is 0. Valid subsystem identifiers range from 0 to 11. Subsystem SID
must have been previously defined (input; 0 by default).
Integer ALL
all buses or specified subsystem flag; used only when APIOPT is 0 or
2 (input; 1 by default).
ALL = 0
process only buses in subsystem SID
ALL = 1
process all buses
Integer UNITS
branch quantity flag; used only when APIOPT is 0 or 2 (input; 1 by
default).
UNITS = 1
currents
UNITS = 2
apparent impedances
UNITS = 3
apparent admittances
Integer APIOPT
mode of operation (input; 0 by default).
APIOPT = 0
initialize for short circuit output, produce the
output, and run post-processing clean up
APIOPT = 1
initialize for short circuit output
APIOPT = 2
produce output
APIOPT = 3
post-processing clean up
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
invalid UNITS value
IERR = 4
invalid APIOPT value
IERR = 5
unexpected APIOPT value
IERR = 6
SCMU results error; one of the these oc-
curred: No SCMU results file is open; SCMU
results are not compatible with the working
case; Error reading the SCMU results file
IERR = 7
prerequisite requirements for API are not met

---

## SEQD

**Python syntax**: `ierr = seqd(options)`

This API routine is obsolete. It has been replaced by the API routine  seqd_2 .
Use this API to factorize the sequence matrices in preparation for unbalanced fault calculations.
This API routine was first introduced in release 29.0.0.
Batch command syntax:
BAT_SEQD  OPTIONS(1)  OPTIONS(2)
Python command syntax:
ierr = seqd(options)
Fortran command syntax:
CALL SEQDAPI(OPTIONS, IERR)
Where:
Integer OPTIONS (2)
array of 2 elements specifying options to be used in constructing the
sequence matrices(input).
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
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid OPTIONS value
IERR = 2
prerequisite requirements for API are not met

---

## SEQD_2

**Python syntax**: `ierr = seqd_2(options)`

Use this API routine to factorize the sequence matrices in preparation for unbalanced fault calculations SC-
MU and SPCB.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SEQD_2  OPTIONS(1)  OPTIONS(2)  OPTIONS(3)
Python command syntax:
ierr = seqd_2(options)
Fortran command syntax:
CALL SEQD_2(OPTIONS, IERR)
Where:
Integer OPTIONS (3)
array of 3 elements specifying options to be used in constructing the
sequence matrices(input).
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
fault analysis generator reactance option;
ignored if generators are already "convert-
ed" (0 by default)
OPTIONS(3) = 0
use subtransient reactance
OPTIONS(3) = 1
use transient reactance
OPTIONS(3) = 2
use synchronous reactance
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid OPTIONS value
IERR = 2
fault analysis is invalid due to the presence of
in-service induction machines that are in the
"stalled" or "tripped" state
IERR = 3
bus type code and series element status in-
consistencies
IERR = 4
prerequisite requirements for API are not met

---

## SEQUENCE_NETWORK_SETUP

**Python syntax**: `ierr = sequence_network_setup(ival)`

Use this API to specify or return the option to enable or disable automatic fault analysis sequence network
setup.
This API routine was first introduced in release 29.0.0.
Batch command syntax:
BAT_SEQUENCE_NETWORK_SETUP IVAL
Python command syntax:
ierr = sequence_network_setup(ival)
ierr, ival = sequence_network_setup()
Fortran command syntax:
CALL SEQUENCE_NETWORK_SETUP_API(IVAL, IOCODE, IERR)
Where:
Integer IVAL
value of the option setting (input; if Batch command, or for Python if
specified as an argument, or for Fortran if IOCODE is 0, 0 by default;
else output).
IVAL = 0
SCMU assumes SEQD has already been exe-
cuted.
IVAL = 1
SCMU always executes activity SEQD.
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
no error occurred
IERR = 1
invalid IVAL value
IERR = 2
invalid IOCODE value
IERR = 3
prerequisite requirements for API are not met

---

## SQEX

**Python syntax**: `ierr = sqex(sid, all)`

Use this API to tabulate all fault analysis data pertaining to a specified bus.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SQEX SID ALL
Python command syntax:
ierr = sqex(sid, all)
Fortran command syntax:
CALL SQEXNW(SID, ALL, IERR)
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
Fault Analysis Operation APIs contains API routines corresponding to the operational functions of PSS®E Fault
Analysis.

---

## MBIDNCS

**Python syntax**: `ierr = mbidncs(name, namnew)`

4.2. Fault Analysis Data
Fault Analysis, or Short Circuit, Data Changing APIs contains API routines specific to adding, modifying and
deleting short circuit data.
Note that, except for the SEQ_MUTUAL_DATA API, the SEQ_ APIs always modify data of an existing element.
4.2.1. MBIDNCS
Use this API to change the table name of the specified non-conventional source fault contribution table in
the working case.
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_MBIDNCS  'NAME'  'NAMNEW'
Python command syntax:
ierr = mbidncs(name, namnew)
Fortran command syntax:
CALL MBIDNCS(NAME, NAMNEW, IERR)
Where:
Character*12 NAME
name of the NCSFCC table for which the NCSFCC table name is to be
changed (input; no default allowed).
Character*12 NAMNEW
new name to be assigned to the NCSFCC table (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
NCSFCC table NAME not found
IERR = 2
NCSFCC table NEWNAM already exists
IERR = 3
a non-blank new identifier must be specified
IERR = 4
prerequisite requirements for API are not met

---

## SEQ_3_WIND_GROUNDING_DATA

**Python syntax**: `ierr = seq_3_wind_grounding_data(ibus, jbus, kbus, ckt, intgar, realar)`

Use this API to modify the zero sequence grounding data of an existing three-winding transformer in the
working case (see PSSE Program Operation Manual, Zero Sequence Transformer Data).
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SEQ_3_WIND_GROUNDING_DATA  IBUS  JBUS  KBUS  'CKT'  INTGAR(1)
REALAR(1)  REALAR(2)
Python command syntax:
ierr = seq_3_wind_grounding_data(ibus, jbus, kbus, ckt, intgar, realar)
Fortran command syntax:
CALL SEQ_3_WINDING_GROUNDING_API_2(IBUS,JBUS,KBUS,CKT,INTGAR,REALAR,IERR)
Where:
Integer IBUS
bus number of one of the buses (input; no default allowed).
Integer JBUS
bus number one of the other buses (input; no default allowed).
Integer KBUS
bus number of the third bus (input; no default allowed).
Character*2 CKT
transformer circuit identifier (input; '1' by default).
Integer INTGAR (1)
array of 1 elements specifying one element (defaulted data items are
unchanged)(input).
INTGAR(1)
CC, connection code
Real REALAR (2)
array of 2 elements specifying (defaulted data items are un-
changed)(input).
REALAR(1)
RG, zero sequence grounding resistance
REALAR(2)
XG, zero sequence grounding reactance
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
circuit identifier is more than two characters
IERR = 3
three-winding transformer not found
IERR = 4
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - Invalid winding con-
nection code. - Connection code is such that
more than one winding requires a grounding
impedance

---

## SEQ_3_WIND_WINDING_DATA

**Python syntax**: `ierr = seq_3_wind_winding_data(ibus, jbus, kbus, ckt, warg, realar)`

Use this API to modify the zero sequence impedance data of one winding of an existing three-winding
transformer in the working case (see PSSE Program Operation Manual, Zero Sequence Transformer Data).
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SEQ_3_WIND_WINDING_DATA  IBUS  JBUS  KBUS  'CKT'  WARG  REALAR(1)
REALAR(2)
Python command syntax:
ierr = seq_3_wind_winding_data(ibus, jbus, kbus, ckt, warg, realar)
Fortran command syntax:
CALL SEQ_THREE_WINDING_WINDING_API_2(IBUS,JBUS,KBUS,CKT,WARG,REALAR,IERR)
Where:
Integer IBUS
bus number of one of the buses (input; no default allowed).
Integer JBUS
bus number one of the other buses (input; no default allowed).
Integer KBUS
bus number of the third bus (input; no default allowed).
Character*2 CKT
transformer circuit identifier (input; '1' by default).
Integer WARG
winding number (1, 2 or 3) (input; no default allowed).
Real REALAR (2)
array of 2 elements specifying (defaulted data items are un-
changed)(input).
REALAR(1)
Ri, zero sequence winding resistance
REALAR(2)
Xi, zero sequence winding reactance
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
circuit identifier is more than two characters
IERR = 3
three-winding transformer not found
IERR = 4
invalid winding number
IERR = 5
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - None

---

## SEQ_BRANCH_DATA

**Python syntax**: `ierr = seq_branch_data(ibus, jbus, ckt, realar)`

This API routine is obsolete. It has been replaced by the API routine  seq_branch_data_3 .
Use this API to modify the zero sequence data of an existing non-transformer branch in the working case
(see PSSE Program Operation Manual, Zero Sequence Non-Transformer Branch Data).
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SEQ_BRANCH_DATA  IBUS  JBUS  'CKT'  REALAR(1)..REALAR(7)
Python command syntax:
ierr = seq_branch_data(ibus, jbus, ckt, realar)
Fortran command syntax:
CALL SEQ_BRANCH_API_2(IBUS, JBUS, CKT, REALAR, IERR)
Where:
Integer IBUS
bus number of from bus (input; no default allowed).
Integer JBUS
bus number of to bus (input; no default allowed).
Character*2 CKT
circuit identifier (input; '1' by default).
Real REALAR (7)
array of 7 elements specifying (defaulted data items are un-
changed)(input).
REALAR(1)
RLINZ, zero sequence branch resistance
REALAR(2)
XLINZ, zero sequence branch reactance
REALAR(3)
BCHZ, zero sequence total line charging
REALAR(4)
GI, zero sequence active line shunt at bus
IBUS end
REALAR(5)
BI, zero sequence reactive line shunt at bus
IBUS end
REALAR(6)
GJ, zero sequence active line shunt at bus
JBUS end
REALAR(7)
BJ, zero sequence reactive line shunt at bus
JBUS end
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
circuit identifier is more than two characters
IERR = 3
circuit identifier may not start with &
IERR = 4
branch not found
IERR = 5
branch exists but it is a two-winding trans-
former
IERR = 6
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - branch is treated as a
zero impedance line but its zero sequence im-
pedance is non-zero

---

## SEQ_BRANCH_DATA_3

**Python syntax**: `ierr = seq_branch_data_3(ibus, jbus, ckt, intgar, realar)`

Use this API to modify the zero sequence data of an existing non-transformer branch in the working case
(see PSSE Program Operation Manual, Zero Sequence Non-Transformer Branch Data).
This API routine was first introduced in release 33.1.0.
Batch command syntax:
BAT_SEQ_BRANCH_DATA_3  IBUS JBUS CKT INTGAR REALAR(1)..REALAR(8)
Python command syntax:
ierr = seq_branch_data_3(ibus, jbus, ckt, intgar, realar)
Fortran command syntax:
CALL SEQ_BRANCH_API_3(IBUS, JBUS, CKT, INTGAR, REALAR, IERR)
Where:
Integer IBUS
bus number of from bus (input; no default allowed).
Integer JBUS
bus number of to bus (input; no default allowed).
Character*2 CKT
circuit identifier (input; '1' by default).
Integer INTGAR (1)
array of 1 elements specifying MOV-protected series capacitor
flag(input).
INTGAR(1)
MOV-protected series capacitor flag
INTGAR(1) = 0
not a MOV-protected branch
INTGAR(1) = 1
MOV-protected series capacitor with MOV
protection enabled
INTGAR(1) = 2
MOV-protected series capacitor with MOV
protection disabled
INTGAR(1) = 3
spark gap protection enabled
Real REALAR (8)
array of 8 elements specifying (defaulted data items are un-
changed)(input).
REALAR(1)
RLINZ, zero sequence branch resistance
REALAR(2)
XLINZ, zero sequence branch reactance
REALAR(3)
BCHZ, zero sequence total line charging
REALAR(4)
GI, zero sequence active line shunt at bus
IBUS end
REALAR(5)
BI, zero sequence reactive line shunt at bus
IBUS end
REALAR(6)
GJ, zero sequence active line shunt at bus
JBUS end
REALAR(7)
BJ, zero sequence reactive line shunt at bus
JBUS end
REALAR(8)
MOVI, mov protected current level in kA
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
circuit identifier is more than two characters
IERR = 3
circuit identifier may not start with &
IERR = 4
branch not found
IERR = 5
branch exists but it is a two-winding trans-
former
IERR = 6
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - branch is treated as a
zero impedance line but its zero sequence im-
pedance is non-zero

---

## SEQ_BUS_DATA

**Python syntax**: `ierr = seq_bus_data(ibus, realar)`

Bus load sequence data is now accessible as load sequence data.
Use this API routine to modify the sequence data of an existing bus in the working case (see PSSE Program
Operation Manual, Negative Sequence Shunt Load Data and Zero Sequence Shunt Load Data).
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SEQ_BUS_DATA  IBUS  REALAR(1)..REALAR(4)
Python command syntax:
ierr = seq_bus_data(ibus, realar)
Fortran command syntax:
CALL SEQ_BUS_API_2(IBUS, REALAR, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Real REALAR (4)
array of 4 elements specifying (defaulted data items are un-
changed)(input).
REALAR(1)
GNEG, negative sequence shunt admittance
active component
REALAR(2)
BNEG, negative sequence shunt admittance
reactive component
REALAR(3)
GZERO, zero sequence shunt admittance ac-
tive component
REALAR(4)
BZERO, zero sequence shunt admittance re-
active component
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
the SEQ_BUS_DATA API routine is obsolete
IERR = 2
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - None

---

## SEQ_FIXED_SHUNT_DATA

**Python syntax**: `ierr = seq_fixed_shunt_data(ibus, id, realar)`

Use this API to modify the zero sequence data of an existing fixed bus shunt in the working case (see PSSE
Program Operation Manual, Zero Sequence Fixed Shunt Data).
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_SEQ_FIXED_SHUNT_DATA  IBUS  'ID'  REALAR(1)  REALAR(2)
Python command syntax:
ierr = seq_fixed_shunt_data(ibus, id, realar)
Fortran command syntax:
CALL SEQ_FIXED_SHUNT_API(IBUS, ID, REALAR, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
shunt identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying (defaulted data items are un-
changed)(input).
REALAR(1)
GSZERO, active power component of fixed
shunt zero sequence admittance (conduc-
tance)
REALAR(2)
BSZERO, reactive power component of fixed
shunt zero sequence admittance (suscep-
tance)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
shunt identifier is more than two characters
IERR = 3
fixed shunt not found
IERR = 4
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - Admittance compo-
nents with different signs in the positive and
zero sequences

---

## SEQ_INDUCTION_MACH_DATA

**Python syntax**: `ierr = seq_induction_mach_data(ibus, id, intgar, realar)`

This API routine is obsolete. It has been replaced by the API routine  seq_induction_mach_data_2 .
Use this API routine to modify the sequence data of an existing induction machine in the working case (see
PSSE Program Operation Manual, Induction Machine Impedance Data).
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SEQ_INDUCTION_MACH_DATA  IBUS  'ID'  INTGAR(1)  INTGAR(2)
REALAR(1)..REALAR(6)
Python command syntax:
ierr = seq_induction_mach_data(ibus, id, intgar, realar)
Fortran command syntax:
CALL SEQ_INDUCTION_MACH_API(IBUS, ID, INTGAR, REALAR, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Integer INTGAR (2)
array of 2 elements specifying (defaulted data items are un-
changed)(input).
INTGAR(1)
CZG, code indicating the units in which the
zero sequence grounding impedance is spec-
ified
INTGAR(1) = 1
for per unit
INTGAR(1) = 2
for ohms
INTGAR(2)
CGR, grounding code (0 = ungrounded; 1 =
grounded) (0 by default)
Real REALAR (6)
array of 6 elements specifying (defaulted data items are un-
changed)(input).
REALAR(1)
ILK2IR, ratio of positive sequence locked ro-
tor current to rated current
REALAR(2)
ROVERX, ratio of positive sequence resis-
tance to reactance
REALAR(3)
R0, machine zero sequence fault analysis re-
sistance
REALAR(4)
X0, machine zero sequence fault analysis re-
actance
REALAR(5)
RG, machine zero sequence grounding resis-
tance
REALAR(6)
XG, machine zero sequence grounding reac-
tance
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
machine identifier is more than two charac-
ters
IERR = 3
induction machine not found
IERR = 4
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - Invalid CZG data val-
ue. - invalid grounding code. - CZG is 2 but
the bus has no base voltage specified

---

## SEQ_INDUCTION_MACH_DATA_2

**Python syntax**: `ierr = seq_induction_mach_data_2(ibus, id, intgar, realar)`

Use this API routine to modify the sequence data of an existing induction machine in the working case (see
PSSE Program Operation Manual, Induction Machine Impedance Data).
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SEQ_INDUCTION_MACH_DATA_2  IBUS ID INTGAR(1)..INTGAR(2)
REALAR(1)..REALAR(10)
Python command syntax:
ierr = seq_induction_mach_data_2(ibus, id, intgar, realar)
Fortran command syntax:
CALL SEQ_INDUCTION_MACH_API_2(IBUS, ID, INTGAR, REALAR, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Integer INTGAR (2)
array of 2 elements specifying (defaulted data items are un-
changed)(input).
INTGAR(1)
CZG, code indicating the units in which the
zero sequence grounding impedance is spec-
ified
INTGAR(1) = 1
for per unit
INTGAR(1) = 2
for ohms
INTGAR(2)
CGR, grounding code (0 = ungrounded; 1 =
grounded) (0 by default)
Real REALAR (10)
array of 10 elements specifying (defaulted data items are un-
changed)(input).
REALAR(1)
ILK2IR, ratio of positive sequence locked ro-
tor current to rated current
REALAR(2)
ROVERX, ratio of positive sequence resis-
tance to reactance
REALAR(3)
R0, machine zero sequence fault analysis re-
sistance
REALAR(4)
X0, machine zero sequence fault analysis re-
actance
REALAR(5)
RG, machine zero sequence grounding resis-
tance
REALAR(6)
XG, machine zero sequence grounding reac-
tance
REALAR(7)
RT, ratio of locked rotor current to rated cur-
rent (transient)
REALAR(8)
XT, ratio of Rpos to Xpos (these two used to
set IMZPSN)(transient)
REALAR(9)
RN, ratio of locked rotor current to rated cur-
rent (negative sequence)
REALAR(10)
XN, ratio of Rpos to Xpos (these two used to
set IMZPSN)(negative sequence)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
machine identifier is more than two charac-
ters
IERR = 3
induction machine not found
IERR = 4
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - Invalid CZG data val-
ue. - invalid grounding code. - CZG is 2 but
the bus has no base voltage specified

---

## SEQ_LOAD_DATA

**Python syntax**: `ierr = seq_load_data(ibus, id, intgar, realar)`

Use this API routine to modify the sequence data of an existing load in the working case (see PSSE Program
Operation Manual, Load Data).
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SEQ_LOAD_DATA  IBUS  'ID'  INTGAR(1)  REALAR(1)..REALAR(4)
Python command syntax:
ierr = seq_load_data(ibus, id, intgar, realar)
Fortran command syntax:
CALL SEQ_LOAD_API(IBUS, ID, INTGAR, REALAR, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
load identifier (input; '1' by default).
Integer INTGAR (1)
array of 1 elements specifying one element(input).
INTGAR(1)
CGR, load grounding code (0 = ungrounded;
1 = grounded) (0 by default)
Real REALAR (4)
array of 4 elements specifying (input).
REALAR(1)
GNEG, negative sequence active power load
component; entered as admittance in MW at
1.0 per unit voltage (0.0 by default)
REALAR(2)
BNEG, negative sequence reactive power
load component; BNEG is negative for an
inductive load and positive for a capacitive
load; entered as admittance in MVar at 1.0
per unit voltage (0.0 by default)
REALAR(3)
GZERO, zero sequence active power load
component; entered as admittance in MW at
1.0 per unit voltage (0.0 by default)
REALAR(4)
BZERO, zero sequence reactive power load
component; BZERO is negative for an induc-
tive load and positive for a capacitive load;
entered as admittance in MVar at 1.0 per
unit voltage (0.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
load identifier is more than two characters
IERR = 3
load not found
IERR = 4
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - invalid grounding
code

---

## SEQ_MACHINE_DATA

**Python syntax**: `ierr = seq_machine_data(ibus, id, realar)`

This API routine is obsolete. It has been replaced by the API routine  seq_machine_data_3 .
Use this API routine to modify the sequence data of an existing machine in the working case (see PSSE
Program Operation Manual, Positive Sequence Generator Impedance Data, Negative Sequence Generator
Impedance Data and Zero Sequence Generator Impedance Data).
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SEQ_MACHINE_DATA  IBUS  'ID'  REALAR(1)..REALAR(6)
Python command syntax:
ierr = seq_machine_data(ibus, id, realar)
Fortran command syntax:
CALL SEQ_MACHINE_API_2(IBUS, ID, REALAR, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Real REALAR (6)
array of 6 elements specifying (defaulted data items are un-
changed)(input).
REALAR(1)
ZRPOS, machine positive sequence fault
analysis resistance
REALAR(2)
ZXPOS, machine positive sequence fault
analysis reactance
REALAR(3)
ZRNEG, machine negative sequence fault
analysis resistance
REALAR(4)
ZXNEG, machine negative sequence fault
analysis reactance
REALAR(5)
RZERO, machine zero sequence fault analysis
resistance
REALAR(6)
XZERO, machine zero sequence fault analysis
reactance
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
machine identifier is more than two charac-
ters
IERR = 3
machine not found
IERR = 4
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - Machine impedance
is (0.0,0.0)

---

## SEQ_MACHINE_DATA_3

**Python syntax**: `ierr = seq_machine_data_3(ibus, id, intgar, realar)`

This API routine is obsolete. It has been replaced by the API routine  seq_machine_data_4 .
Use this API routine to modify the sequence data of an existing machine in the working case (see PSSE
Program Operation Manual, Positive Sequence Generator Impedance Data, Negative Sequence Generator
Impedance Data and Zero Sequence Generator Impedance Data).
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SEQ_MACHINE_DATA_3  IBUS  'ID'  INTGAR(1)  REALAR(1)..REALAR(10)
Python command syntax:
ierr = seq_machine_data_3(ibus, id, intgar, realar)
Fortran command syntax:
CALL SEQ_MACHINE_API_3(IBUS, ID, INTGAR, REALAR, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Integer INTGAR (1)
array of 1 elements specifying one element (defaulted data items are
unchanged)(input).
INTGAR(1)
CZG, code indicating the units in which the
zero sequence grounding impedance is spec-
ified
INTGAR(1) = 1
for per unit
INTGAR(1) = 2
for ohms
Real REALAR (10)
array of 10 elements specifying (defaulted data items are un-
changed)(input).
REALAR(1)
RPOS, machine positive sequence fault analy-
sis resistance
REALAR(2)
X", machine positive sequence fault analysis
subtransient reactance
REALAR(3)
RNEG, machine negative sequence fault
analysis resistance
REALAR(4)
XNEG, machine negative sequence fault
analysis reactance
REALAR(5)
RZERO, machine zero sequence fault analysis
resistance
REALAR(6)
XZERO, machine zero sequence fault analysis
reactance
REALAR(7)
X', machine positive sequence fault analysis
transient reactance
REALAR(8)
Xs, machine positive sequence fault analysis
synchronous reactance
REALAR(9)
RG, machine zero sequence grounding resis-
tance
REALAR(10)
XG, machine zero sequence grounding reac-
tance
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
machine identifier is more than two charac-
ters
IERR = 3
machine not found
IERR = 4
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - Grounding imped-
ance units code indicates input in ohms but
no base voltage has been specified for the
bus. - Invalid grounding impedance units
code. - Invalid grounding impedance units
code. - Invalid positive sequence reactance
value. - Negative sequence impedance is
(0.0,0.0). - Zero sequence impedance is
(0.0,0.0)

---

## SEQ_MACHINE_DATA_4

**Python syntax**: `ierr = seq_machine_data_4(ibus, id, intgar, realar)`

Use this API routine to modify the sequence data of an existing machine in the working case (see PSSE
Program Operation Manual, Positive Sequence Generator Impedance Data, Negative Sequence Generator
Impedance Data and Zero Sequence Generator Impedance Data).
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SEQ_MACHINE_DATA_4  IBUS ID INTGAR REALAR(1)..REALAR(11)
Python command syntax:
ierr = seq_machine_data_4(ibus, id, intgar, realar)
Fortran command syntax:
CALL SEQ_MACHINE_API_4(IBUS, ID, INTGAR, REALAR, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Integer INTGAR (1)
array of 1 elements specifying one element (defaulted data items are
unchanged)(input).
INTGAR(1)
CZG, code indicating the units in which the
zero sequence grounding impedance is spec-
ified
INTGAR(1) = 1
for per unit
INTGAR(1) = 2
for ohms
Real REALAR (11)
array of 11 elements specifying (defaulted data items are un-
changed)(input).
REALAR(1)
RPOS, machine positive sequence fault analy-
sis resistance
REALAR(2)
X", machine positive sequence fault analysis
subtransient reactance
REALAR(3)
RNEG, machine negative sequence fault
analysis resistance
REALAR(4)
XNEG, machine negative sequence fault
analysis reactance
REALAR(5)
RZERO, machine zero sequence fault analysis
resistance
REALAR(6)
XZERO, machine zero sequence fault analysis
reactance
REALAR(7)
X', machine positive sequence fault analysis
transient reactance
REALAR(8)
Xs, machine positive sequence fault analysis
synchronous reactance
REALAR(9)
RG, machine zero sequence grounding resis-
tance
REALAR(10)
XG, machine zero sequence grounding reac-
tance
REALAR(11)
RFDG, machine reference angle in degrees
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
machine identifier is more than two charac-
ters
IERR = 3
machine not found
IERR = 4
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - Grounding imped-
ance units code indicates input in ohms but
no base voltage has been specified for the
bus. - Invalid grounding impedance units
code. - Invalid grounding impedance units
code. - Invalid positive sequence reactance
value. - Negative sequence impedance is
(0.0,0.0). - Zero sequence impedance is
(0.0,0.0)

---

## SEQ_MACHINE_NCS_DATA

**Python syntax**: `ierr = seq_machine_ncs_data(ibus, id, intgar, realar, namear)`

Use this API routine to modify a machine's existing non-conventional source fault current contribution
(NCSFCC) data or to add NCSFCC data to an existing machine in the working case.
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_SEQ_MACHINE_NCS_DATA  IBUS ID INTGAR REALAR(1) REALAR(2) REALAR(3)
NAMEAR(1) NAMEAR(2)
Python command syntax:
ierr = seq_machine_ncs_data(ibus, id, intgar, realar, namear)
Fortran command syntax:
CALL SEQ_MACHINE_NCS_DATA(IBUS, ID, INTGAR, REALAR, NAMEAR, IERR)
Where:
Integer IBUS
bus number (input).
Character*2 ID
machine identifier (input; '1' by default).
Integer INTGAR
characteristic type; 0 for none, 1 for time dependent, 2 for voltage
dependent (input; 0 by default).
real REALAR (3)
array of 3 elements specifying Real Options(input).
REALAR(1)
IFMAX, per unit total current magnitude al-
lowed during a fault (1.3 by default)
REALAR(2)
DBVMIN, per unit dead-band minimum volt-
age at POI (0.9 by default)
REALAR(3)
DBVMAX, per unit dead-band maximum volt-
age at POI (1.1 by default)
character*12 NAMEAR (2)
array of 2 elements specifying Specifies the names of the non-con-
ventional source fault contribution (NCSFCC) tables(input).
NAMEAR(1)
positive sequence table name ( by default)
NAMEAR(2)
negative sequence table name ( by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
machine identifier is more than two charac-
ters
IERR = 3
machine not found
IERR = 4
no table specified for the positive sequence
IERR = 5
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - Invalid characteristic
type flag. - Table not found. - Machine and ta-
ble characteristic type mismatch. - IFMAX is
less than 1.0. - DBVMAX is less than DBVMIN.

---

## SEQ_MACHINE_NCS_DATA_PURG

**Python syntax**: `ierr = seq_machine_ncs_data_purg(ibus, id)`

Use this API routine to delete a machine's existing non-conventional source fault current contribution
(NCSFCC) data.
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_SEQ_MACHINE_NCS_DATA_PURG  IBUS ID
Python command syntax:
ierr = seq_machine_ncs_data_purg(ibus, id)
Fortran command syntax:
CALL SEQ_MACHINE_NCS_DATA_PURG(IBUS, ID, IERR)
Where:
Integer IBUS
bus number (input).
Character*2 ID
machine identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
machine identifier is more than two charac-
ters
IERR = 3
machine not found
IERR = 4
no non-conventional source data specified for
this machine

---

## SEQ_MUTUAL_DATA

**Python syntax**: `ierr = seq_mutual_data(ibus, jbus, ckt1, kbus, lbus, ckt2, realar)`

Use this API to modify existing zero sequence mutual impedance data in the working case or to add a new
zero sequence mutual coupling to the working case (see PSSE Program Operation Manual, Zero Sequence
Mutual Impedance Data).
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SEQ_MUTUAL_DATA  IBUS  JBUS  'CKT1'  KBUS  LBUS  'CKT2'
REALAR(1)..REALAR(6)
Python command syntax:
ierr = seq_mutual_data(ibus, jbus, ckt1, kbus, lbus, ckt2, realar)
Fortran command syntax:
CALL SEQ_MUTUAL_API_2(IBUS, JBUS, CKT1, KBUS, LBUS, CKT2, REALAR, IERR)
Where:
Integer IBUS
bus number of the from bus of the first branch (input; no default al-
lowed).
Integer JBUS
bus number of the to bus of the first branch (input; no default al-
lowed).
Character*2 CKT1
first branch circuit identifier (input; '1' by default).
Integer KBUS
bus number of the from bus of the second branch (input; no default
allowed).
Integer LBUS
bus number of the to bus of the second branch to bus (input; no de-
fault allowed).
Character*2 CKT2
second branch circuit identifier (input; '1' by default).
Real REALAR (6)
array of 6 elements specifying (input).
REALAR(1)
RM, branch-to-branch mutual resistance (0.0
by default)
REALAR(2)
XM, branch-to-branch mutual reactance (0.0
by default)
REALAR(3)
BIJ1, B factor at IBUS end of the first branch
(0.0 by default)
REALAR(4)
BIJ2, B factor at JBUS end of the first branch
(1.0 by default)
REALAR(5)
BKL1, B factor at KBUS end of the second
branch (0.0 by default)
REALAR(6)
BKL2, B factor at LBUS end of the second
branch (1.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
circuit identifier is more than two characters
IERR = 3
circuit identifier may not start with &
IERR = 4
branch not found
IERR = 5
mutual couples a branch to itself
IERR = 6
branch is a transformer
IERR = 7
branch is a zero impedance line
IERR = 8
mutual coupling table is full
IERR = 9
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - Invalid B factor (<0.0
or >1.0). - B1 is not less than B2

---

## SEQ_NCS_FLT_CNTRB_CHNG

**Python syntax**: `ierr = seq_ncs_flt_cntrb_chng(ibus, id, points, realar, cplxar)`

This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SEQ_NCS_FLT_CNTRB_CHNG  IBUS ID POINTS REALAR(1)..REALAR(POINTS)
CPLXAR(1)..CPLXAR(POINTS)
Python command syntax:
ierr = seq_ncs_flt_cntrb_chng(ibus, id, points, realar, cplxar)
Fortran command syntax:
CALL SEQ_NCS_FLT_CNTRB_CHNG(IBUS, ID, POINTS, REALAR, CPLXAR, IERR)
Where:
Integer IBUS
bus number (input).
Character*2 ID
machine identifier (input; '1' by default).
Integer POINTS
number of data points (input; no default allowed).
Real REALAR
Array of 'POINTS' values specifying Ti in seconds, in strictly ascending
order of Ti (input; no default allowed).
Complex CPLXAR
Array of 'POINTS' values specifying CiP and CiQ (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred

---

## SEQ_NCS_FLT_CNTRB_DATA

**Python syntax**: `ierr = seq_ncs_flt_cntrb_data(ibus, id, points, realar, cplxar)`

This API routine is obsolete. It has been replaced by the API routines SEQ_NCS_TABLE_DATA and SE-
Q_MACHINE_NCS_DATA .
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SEQ_NCS_FLT_CNTRB_DATA  IBUS ID POINTS REALAR(1)..REALAR(POINTS)
CPLXAR(1)..CPLXAR(POINTS)
Python command syntax:
ierr = seq_ncs_flt_cntrb_data(ibus, id, points, realar, cplxar)
Fortran command syntax:
CALL SEQ_NCS_FLT_CNTRB_DATA(IBUS, ID, POINTS, REALAR, CPLXAR, IERR)
Where:
Integer IBUS
bus number (input).
Character*2 ID
machine identifier (input; '1' by default).
Integer POINTS
number of data points (input; no default allowed).
Real REALAR
Array of 'POINTS' values specifying Ti in seconds, in strictly ascending
order of Ti (input; no default allowed).
Complex CPLXAR
Array of 'POINTS' values specifying CiP and CiQ (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred

---

## SEQ_NCS_FLT_CNTRB_PURG

**Python syntax**: `ierr = seq_ncs_flt_cntrb_purg(ibus, id)`

This API routine is obsolete. It has been replaced by the API routine  SEQ_MACHINE_NCS_DATA_PURG .
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SEQ_NCS_FLT_CNTRB_PURG  IBUS ID
Python command syntax:
ierr = seq_ncs_flt_cntrb_purg(ibus, id)
Fortran command syntax:
CALL SEQ_NCS_FLT_CNTRB_PURG(IBUS, ID, IERR)
Where:
Integer IBUS
bus number (input).
Character*2 ID
machine identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
machine identifier is more than two charac-
ters
IERR = 3
machine not found
IERR = 4
Non-Conventional Source data not found
IERR = 5
prerequisite requirements for API are not met

---

## SEQ_NCS_TABLE_DATA

**Python syntax**: `ierr = seq_ncs_table_data(name, points, typarg, realar, cplxar)`

Use this API to modify the data of an existing non-conventional source fault contribution table in the work-
ing case or to add a new non-conventional source fault contribution table to the working case.
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_SEQ_NCS_TABLE_DATA  'NAME'  POINTS  TYPARG  REALAR(1)..REALAR(POINTS)
CPLXAR(1)..CPLXAR(POINTS)
Python command syntax:
ierr = seq_ncs_table_data(name, points, typarg, realar, cplxar)
Fortran command syntax:
CALL SEQ_NCS_TABLE_DATA(NAME, POINTS, TYPARG, REALAR, CPLXAR, IERR)
Where:
character*12 NAME
table name (input; no default allowed).
Integer POINTS
number of points specified in table 'NAME' (1 through 20) (input; no
default allowed).
Integer TYPARG
characteristic type; 1 for time dependent, 2 for voltage dependent
(input; 1 by default).
Real REALAR (POINTS)
array of 'POINTS' values specifying Ti in seconds or Vi in per unit, in
strictly ascending order of Ti or Vi (input).
Complex CPLXAR (POINTS)
array of 'POINTS' values specifying CiP and CiQ (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
blank table name is invalid
IERR = 2
invalid POINTS value
IERR = 3
table does not have at least 1 point
IERR = 4
maximum number of tables are already in the
case
IERR = 5
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - invalid characteristic
type flag - point is beyond the previous end of
table - Ti or Vi is negative - Ci is (0.0,0.0) - Ti
or Vi values are not in increasing order

---

## SEQ_NCS_TABLE_ONEPT

**Python syntax**: `ierr = seq_ncs_table_onept(name, tptold, tpt, cipq)`

Use this API to modify the one data point of an existing non-conventional source fault contribution table in
the working case or to add a new one data point to non-conventional source fault contribution table to the
working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_SEQ_NCS_TABLE_ONEPT 'NAME' TPTOLD TPT CIPQ
Python command syntax:
ierr = seq_ncs_table_onept(name, tptold, tpt, cipq)
Fortran command syntax:
CALL SEQ_NCS_TABLE_ONEPT(NAME, TPTOLD, TPT, CIPQ, IERR)
Where:
character*12 NAME
table name (input; no default allowed).
Real TPTOLD
Existing Table point specifying Ti in seconds or Vi in per unit. Table
data at this point is added or changed. When TPTOLD is specified and
found, TPT and CIPQ values specified will be used to change exist-
ing data. When TPTOLD is zero and TPT greater than 0, TPT and CIPQ
values specified will be used to add new data point to existing data.
Specify TPTOLD=TPT to change just CIPQ data at that point. (input; no
default allowed).
Real TPT
New Table point specifying Ti in seconds or Vi in per unit. (input; no
default allowed).
Complex CIPQ
Value specifying CiP and CiQ (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
blank table name is invalid
IERR = 2
maximum number of points in table are al-
ready in the case
IERR = 3
Ti or Vi is invalid
IERR = 4
Ci is (0.0,0.0), but NCS fault current contribu-
tion cannot be zero
IERR = 5
prerequisite requirements for API are not met

---

## SEQ_NCS_TABLE_PURG

**Python syntax**: `ierr = seq_ncs_table_purg(name)`

Use this API to delete an existing non-conventional source fault contribution table from the working case.
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_SEQ_NCS_TABLE_PURG  'NAME'
Python command syntax:
ierr = seq_ncs_table_purg(name)
Fortran command syntax:
CALL SEQ_NCS_TABLE_PURG(NAME, IERR)
Where:
character*12 NAME
table name (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
table not found
IERR = 2
prerequisite requirements for API are not met

---

## SEQ_NCS_TABLE_PURG_ONEPT

**Python syntax**: `ierr = seq_ncs_table_purg_onept(name, tpt)`

Use this API to delete specified data point in an existing non-conventional source fault contribution table.
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_SEQ_NCS_TABLE_PURG_ONEPT 'NAME' TPT
Python command syntax:
ierr = seq_ncs_table_purg_onept(name, tpt)
Fortran command syntax:
CALL SEQ_NCS_TABLE_PURG_ONEPT(NAME, TPT, IERR)
Where:
character*12 NAME
table name (input).
Real TPT
Table Time or Voltage at a point in data table where Ti, Ci or Vi, Ci da-
ta is purged (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
table not found
IERR = 2
prerequisite requirements for API are not met
IERR = 3
table point is not valid
IERR = 4
table has no points
IERR = 3
table point does not exist

---

## SEQ_NCS_TABLE_TYPE

**Python syntax**: `ierr, ttyp = seq_ncs_table_type(name)`

Use this API to get NCS table type.
This API routine was first introduced in release 35.2.0.
Python command syntax:
ierr, ttyp = seq_ncs_table_type(name)
Fortran command syntax:
CALL SEQ_NCS_TABLE_TYPE(NAME, TTYP, IERR)
Where:
character*12 NAME
table name (input).
Integer TTYP
Table Type (1=Time-Current, 2=Voltage-Current (output).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
table not found
IERR = 2
prerequisite requirements for API are not met

---

## SEQ_SWITCHED_SHUNT_DATA

**Python syntax**: `ierr, realaro = seq_switched_shunt_data(ibus, realari)`

This API routine is obsolete. It has been replaced by the API routine  SEQ_SWITCHED_SHUNT_DATA_3 .
Use this API to modify the zero sequence data of an existing switched shunt in the working case (see PSSE
Program Operation Manual, Zero Sequence Switched Shunt Data).
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SEQ_SWITCHED_SHUNT_DATA  IBUS  REALAR(1)..REALAR(8)
Python command syntax:
ierr, realaro = seq_switched_shunt_data(ibus, realari)
Fortran command syntax:
CALL SEQ_SWITCHED_SHUNT_API_2(IBUS, REALAR, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Real REALAR (9)
(first eight are input values; last value is output) (defaulted data
items are unchanged) (input (output).).
Real REALARI (8)
array of 8 elements specifying corresponding to values REALAR(1)
through REALAR(8) as described above(input).
REALARI(1)
BZ1, zero sequence increment in MVAR per
step for block 1
REALARI(2)
BZ2, zero sequence increment in MVAR per
step for block 2
REALARI(3)
BZ3, zero sequence increment in MVAR per
step for block 3
REALARI(4)
BZ4, zero sequence increment in MVAR per
step for block 4
REALARI(5)
BZ5, zero sequence increment in MVAR per
step for block 5
REALARI(6)
BZ6, zero sequence increment in MVAR per
step for block 6
REALARI(7)
BZ7, zero sequence increment in MVAR per
step for block 7
REALARI(8)
BZ8, zero sequence increment in MVAR per
step for block 8
Real REALARO (1)
array of 1 elements specifying one element corresponding to value
REALAR(9) as described above(output).
REALARO(1)
present zero sequence switched shunt admit-
tance in MVAR (returned)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
no switched shunt at bus
IERR = 3
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - Block has N zero and
B non-zero. - Block has admittances with dif-
ferent signs in positive and zero sequences

---

## SEQ_SWITCHED_SHUNT_DATA_3

**Python syntax**: `ierr, realaro = seq_switched_shunt_data_3(ibus, id, realari)`

Use this API to modify the zero sequence data of an existing switched shunt in the working case (see PSSE
Program Operation Manual, Zero Sequence Switched Shunt Data).
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SEQ_SWITCHED_SHUNT_DATA_3  IBUS  'ID', REALAR(1)..REALAR(8)
Python command syntax:
ierr, realaro = seq_switched_shunt_data_3(ibus, id, realari)
Fortran command syntax:
CALL SEQ_SWITCHED_SHUNT_API_3(IBUS, ID, REALAR, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
character*2 ID
Switched shunt identifier (input; 1 by default).
Real REALAR (9)
(first eight are input values; last value is output) (defaulted data
items are unchanged) (input (output).).
Real REALARI (8)
array of 8 elements specifying corresponding to values REALAR(1)
through REALAR(8) as described above(input).
REALARI(1)
BZ1, zero sequence increment in MVAR per
step for block 1
REALARI(2)
BZ2, zero sequence increment in MVAR per
step for block 2
REALARI(3)
BZ3, zero sequence increment in MVAR per
step for block 3
REALARI(4)
BZ4, zero sequence increment in MVAR per
step for block 4
REALARI(5)
BZ5, zero sequence increment in MVAR per
step for block 5
REALARI(6)
BZ6, zero sequence increment in MVAR per
step for block 6
REALARI(7)
BZ7, zero sequence increment in MVAR per
step for block 7
REALARI(8)
BZ8, zero sequence increment in MVAR per
step for block 8
Real REALARO (1)
array of 1 elements specifying one element corresponding to value
REALAR(9) as described above(output).
REALARO(1)
present zero sequence switched shunt admit-
tance in MVAR (returned)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
shunt identifier is more than two characters
IERR = 2
switched shunt not found
IERR = 3
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - Block has N zero and
B non-zero. - Block has admittances with dif-
ferent signs in positive and zero sequences

---

## SEQ_THREE_WINDING_DATA

**Python syntax**: `ierr = seq_three_winding_data(ibus, jbus, kbus, ckt, intgar, realar)`

This API routine is obsolete. It has been replaced by the API routine  seq_three_winding_data_3 .
Use this API to modify the zero sequence data of an existing three-winding transformer in the working
case.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SEQ_THREE_WINDING_DATA  IBUS  JBUS  KBUS  'CKT'  INTGAR(1)
REALAR(1)..REALAR(8)
Python command syntax:
ierr = seq_three_winding_data(ibus, jbus, kbus, ckt, intgar, realar)
Fortran command syntax:
CALL SEQ_THREE_WINDING_API(IBUS, JBUS, KBUS, CKT, INTGAR, REALAR, IERR,
NERR)
Where:
Integer IBUS
bus number of one of the buses (input).
Integer JBUS
bus number one of the other buses (input).
Integer KBUS
bus number of the third bus (input).
Character*2 CKT
transformer circuit identifier (input).
Integer INTGAR (1)
array of 1 elements specifying one element(input).
INTGAR(1)
CC, connection code
Real REALAR (8)
array of 8 elements specifying (input).
REALAR(1)
RG, zero sequence grounding resistance
REALAR(2)
XG, zero sequence grounding reactance
REALAR(3)
R1, zero sequence winding one resistance
REALAR(4)
X1, zero sequence winding one reactance
REALAR(5)
R2, zero sequence winding two resistance
REALAR(6)
X2, zero sequence winding two reactance
REALAR(7)
R3, zero sequence winding three resistance
REALAR(8)
X3, zero sequence winding three reactance
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
error occurred
IERR = 1
bus not found
IERR = 2
circuit identifier is more than two characters
IERR = 3
three-winding transformer not found
IERR = 4
prerequisite requirements for API are not met
IERR = -1
warnings - one or more of: - Invalid wind-
ing connection code. - Connection code is
such that more than one winding requires a
grounding impedance
Integer NERR
number of entries in PBUF02 containing error messages (output).

---

## SEQ_THREE_WINDING_DATA_3

**Python syntax**: `ierr = seq_three_winding_data_3(ibus, jbus, kbus, ckt, intgar, realar)`

Use this API to modify the zero sequence data of an existing three-winding transformer in the working
case.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SEQ_THREE_WINDING_DATA_3  IBUS  JBUS  KBUS  'CKT'
INTGAR(1)..INTGAR(3)  REALAR(1)..REALAR(14)
Python command syntax:
ierr = seq_three_winding_data_3(ibus, jbus, kbus, ckt, intgar, realar)
Fortran command syntax:
CALL SEQ_THREE_WINDING_API_3(IBUS, JBUS, KBUS, CKT, INTGAR, REALAR, IERR)
Where:
Integer IBUS
bus number of one of the buses (input).
Integer JBUS
bus number one of the other buses (input).
Integer KBUS
bus number of the third bus (input).
Character*2 CKT
transformer circuit identifier (input).
Integer INTGAR (3)
array of 3 elements specifying (defaulted data items are un-
changed)(input).
INTGAR(1)
CZ0, non-grounding impedance data I/O
code
INTGAR(2)
CZG, grounding impedance data I/O code
INTGAR(3)
CC, connection code
Real REALAR (14)
array of 14 elements specifying (defaulted data items are un-
changed)(input).
REALAR(1)
RG1, grounding resistance on winding 1 for
an impedance grounded transformer
REALAR(2)
XG1, grounding reactance on winding 1 for
an impedance grounded transformer
REALAR(3)
R01, winding 1, or winding 1 bus to winding
2 bus, leakage resistance
REALAR(4)
X01, winding 1, or winding 1 bus to winding
2 bus, leakage reactance
REALAR(5)
RG2, grounding resistance on winding 2 for
an impedance grounded transformer
REALAR(6)
XG2, grounding reactance on winding 2 for
an impedance grounded transformer
REALAR(7)
R02, winding 2, or winding 2 bus to winding
3 bus, leakage resistance
REALAR(8)
X02, winding 2, or winding 2 bus to winding
3 bus, leakage reactance
REALAR(9)
RG3, grounding resistance on winding 3 for
an impedance grounded transformer
REALAR(10)
XG3, grounding reactance on winding 3 for
an impedance grounded transformer
REALAR(11)
R03, winding 3, or winding 3 bus to winding
1 bus, leakage resistance
REALAR(12)
X03, winding 3, or winding 3 bus to winding
1 bus, leakage reactance
REALAR(13)
RN, common neutral grounding resistance
REALAR(14)
XN, common neutral grounding reactance
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
error occurred
IERR = 1
bus not found
IERR = 2
circuit identifier is more than two characters
IERR = 3
three-winding transformer not found
IERR = 4
CZG is 3 but at least one endpoint bus has no
base voltage specified
IERR = 5
invalid CZ0 or CZG value
IERR = 6
prerequisite requirements for API are not met
IERR = -1
warnings - one or more of: - Invalid winding
connection code. - Invalid CZ0 or CZG data
value. - CZ0 or CZG is not 1 with connection
code 1 through 9 or a three-digit connection
code. - CZG data value is 3 but at least one
endpoint bus has no base voltage specified. -
Non-zero neutral impedance specified but at
least one endpoint bus has no base or nom-
inal voltage specified. - A non-zero value is
specified for an impedance that is not used
with the specified connection code. - A val-
ue of zero is specified for an impedance that
is used with the specified connection code.
- Both ZGn and Z0n are used with the speci-
fied connection code and both are (0.0,0.0).
- Connection code is 17 or 18 but at least one
endpoint bus has no base or nominal voltage
specified

---

## SEQ_TWO_WINDING_DATA

**Python syntax**: `ierr = seq_two_winding_data(ibus, jbus, ckt, intgar, realar)`

This API routine is obsolete. It has been replaced by the API routine  seq_two_winding_data_3 .
Use this API to modify the zero sequence data of an existing two-winding transformer in the working case
(see PSSE Program Operation Manual, Zero Sequence Transformer Data).
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_SEQ_TWO_WINDING_DATA  IBUS  JBUS  'CKT'  INTGAR(1)
REALAR(1)..REALAR(6)
Python command syntax:
ierr = seq_two_winding_data(ibus, jbus, ckt, intgar, realar)
Fortran command syntax:
CALL SEQ_TWO_WINDING_API_2(IBUS, JBUS, CKT, INTGAR, REALAR, IERR)
Where:
Integer IBUS
bus number of from bus (input; no default allowed).
Integer JBUS
bus number of to bus (input; no default allowed).
Character*2 CKT
circuit identifier (input; '1' by default).
Integer INTGAR (1)
array of 1 elements specifying one element (defaulted data items are
unchanged)(input).
INTGAR(1)
CC, connection code (1 through 8)
Real REALAR (6)
array of 6 elements specifying (defaulted data items are un-
changed)(input).
REALAR(1)
RG, grounding resistance if connection code
< 8; winding 1 side resistance to ground if CC
= 8
REALAR(2)
XG, grounding reactance if connection code
< 8; winding 1 side reactance to ground if CC
= 8
REALAR(3)
R1, zero sequence transformer resistance
REALAR(4)
X1, zero sequence transformer reactance
REALAR(5)
RG2, winding 2 side resistance to ground if
CC = 8; 0.0 otherwise
REALAR(6)
XG2, winding 2 side reactance to ground if
CC = 8; 0.0 otherwise
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
circuit identifier is more than two characters
IERR = 3
circuit identifier may not start with &, * or @
IERR = 4
branch not found
IERR = 5
branch exists but it is a non-transformer
branch
IERR = 6
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - Invalid winding con-
nection code. - Zero sequence impedance
is (0.0,0.0). - Non-zero winding 2 imped-
ance to ground not used with the specified
connection code. - Winding n impedance to
ground is (0.0,0.0) with connection code 8. -
Grounding impedance is (0.0,0.0) with con-
nection code 9. - A specified series imped-
ance is (0.0,0.0) with connection code 9

---

## SEQ_TWO_WINDING_DATA_3

**Python syntax**: `ierr = seq_two_winding_data_3(ibus, jbus, ckt, intgar, realar)`

Use this API to modify the zero sequence data of an existing two-winding transformer in the working case
(see PSSE Program Operation Manual, Zero Sequence Transformer Data).
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SEQ_TWO_WINDING_DATA_3  IBUS  JBUS  'CKT'  INTGAR(1)..INTGAR(3)
REALAR(1)..REALAR(10)
Python command syntax:
ierr = seq_two_winding_data_3(ibus, jbus, ckt, intgar, realar)
Fortran command syntax:
CALL SEQ_TWO_WINDING_API_3(IBUS, JBUS, CKT, INTGAR, REALAR, IERR)
Where:
Integer IBUS
bus number of from bus (input; no default allowed).
Integer JBUS
bus number of to bus (input; no default allowed).
Character*2 CKT
circuit identifier (input; '1' by default).
Integer INTGAR (3)
array of 3 elements specifying (defaulted data items are un-
changed)(input).
INTGAR(1)
CC, connection code
INTGAR(2)
CZ0, leakage impedance data I/O code
INTGAR(3)
CZG, grounding impedance data I/O code
Real REALAR (10)
array of 10 elements specifying (defaulted data items are un-
changed)(input).
REALAR(1)
RG1, grounding resistance at the winding 1
bus for an impedance grounded transformer
REALAR(2)
XG1, grounding reactance at the winding 1
bus for an impedance grounded transformer
REALAR(3)
R01, zero sequence leakage resistance con-
nected to the winding 1 bus
REALAR(4)
X01, zero sequence leakage reactance con-
nected to the winding 1 bus
REALAR(5)
RG2, grounding resistance at the winding 2
bus for an impedance grounded transformer
REALAR(6)
XG2, grounding reactance at the winding 2
bus for an impedance grounded transformer
REALAR(7)
R02, zero sequence leakage resistance con-
nected to the winding 2 bus
REALAR(8)
X02, zero sequence leakage reactance con-
nected to the winding 2 bus
REALAR(9)
RN, common neutral grounding resistance
REALAR(10)
XN, common neutral grounding reactance
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
circuit identifier is more than two characters
IERR = 3
circuit identifier may not start with &, * or @
IERR = 4
branch not found
IERR = 5
branch exists but it is a non-transformer
branch
IERR = 6
CZG is 3 but at least one endpoint bus has no
base voltage specified
IERR = 7
invalid CZ0 or CZG value
IERR = 8
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - Invalid winding con-
nection code. - Z01 is set to its positive se-
quence value. - A non-zero value is specified
for an impedance that is not used with the
specified connection code.. - A value of ze-
ro is specified for an impedance that is used
with the specified connection code. - Invalid
CZ0 or CZG data value. - CZ0 or CZG is not 1
with connection code 1 through 9. - CZG da-
ta value is 3 but at least one endpoint bus has
no base voltage specified. - Non-zero neu-
tral impedance specified but at least one end-
point bus has no base or nominal voltage
specified. - Connection code is 18 through 22
but at least one endpoint bus has no base or
nominal voltage specified
Chapter 5
Harmonics
This chapter describes the API routines used in PSS®E Harmonics.

---

