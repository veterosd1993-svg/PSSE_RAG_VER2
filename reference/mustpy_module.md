# Chapter 23. MUSTPY Module

Total functions: 268

---

## ACCDEFAULTS

**Python syntax**: `ierr = accdefaults(options, values)`

23.1. MUST Analysis Functions
These API routines are recordable and perform system analysis functions.
Use this function to enter a set of default AC Contingency options for later use in an the AC contingency
analysis
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_ACCDEFAULTS  OPTSI(1)..OPTS(10) VALUES(1)..VALUES(3)
Python command syntax:
ierr = accdefaults(options, values)
Fortran command syntax:
CALL MAPI_ACCDEFAULTS(OPTIONS, VALUES, IERR)
Where:
Integer OPTIONS (11)
array of 11 elements specifying calculation options(input).
OPTIONS(1)
AC LF method (2 by default)
OPTIONS(1) = 1
AC Newton
OPTIONS(1) = 2
AC Decoupled
OPTIONS(2)
Apply non-divergent LF (0 by default)
OPTIONS(2) = 0
never
OPTIONS(2) = 1
always
OPTIONS(2) = 2
only if regular diverged
OPTIONS(3)
Transformer Tap (0 by default)
OPTIONS(3) = 0
disabled
OPTIONS(3) = 1
enable stepping, No Direct
OPTIONS(4)
Phase Shifter (0 by default)
OPTIONS(4) = 0
disabled
OPTIONS(4) = 1
enabled
OPTIONS(5)
Switchable Shunts (1 by default)
OPTIONS(5) = 0
disabled
OPTIONS(5) = 1
enabled
OPTIONS(6)
Area Interchange (0 by default)
OPTIONS(6) = 0
disabled
OPTIONS(6) = 1
Tie lines only
OPTIONS(6) = 2
Tie lines and loads
OPTIONS(7)
DC Tap (1 by default)
OPTIONS(7) = 0
Locked
OPTIONS(7) = 1
On
OPTIONS(8)
Iter. to begin Var limiting (0 by default)
OPTIONS(8) = 0
Hot Start: apply var limits immediately
OPTIONS(8) = 99
Automatic:
OPTIONS(9)
Load Flow Iterations Limit (20 by default)
OPTIONS(9) > n
Terminate calculation after n iterations
OPTIONS(10)
Use Flat Start for Load Flow Solution (0 by
default)
OPTIONS(10) = 0
hot
OPTIONS(10) = 1
flat
OPTIONS(11)
Iteration to freeze adjustments (15 by de-
fault)
OPTIONS(11) > n
Freeze adjustments after n iterations
Real VALUES (5)
array of 5 elements specifying reporting parameters(input).
VALUES(1)
Minimum contingency case flow change cut-
off (0.0 by default)
VALUES(2)
Minimum voltage contingency change cutoff
in per-unit (0.0 by default)
VALUES(3)
Real and Reactive Power Tolerance (0.6 by
default)
VALUES(4)
Reactive Adjustments DeAcceleration Factor
(1.0 by default)
VALUES(5)
Low Voltage break point (pu) for load scaling
(0.7 by default)
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Integer option value is missing
IERR = 3
Float option value is missing

---

## ACCONTBYCONT

**Python syntax**: `ierr = accontbycont(sel, selopt1, selopt2, rpttype, options, num)`

Use this function to generate an AC contingency report by contingency options
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_ACCONTBYCONT SEL SELOPT1 SELOPT2 RPTTYPE OPTIONS(1)..OPTIONS(6)
NUM(1)..NUM(4)
Python command syntax:
ierr = accontbycont(sel, selopt1, selopt2, rpttype, options, num)
Fortran command syntax:
CALL MAPI_ACCONTBYCONT(SEL, SELOPT1, SELOPT2, RPTTYPE, OPTIONS, NUM, IERR)
Where:
Integer SEL
Indicate how to filter the contingencies for this report (input; no de-
fault allowed).
'1'
Report contingencies by Category
'2'
Report contingencies by Range
'3'
Report contingencies below severity index
'4'
Report contingencies above severity index
Integer SELOPT1
Option used in conjunction with SEL when SEL=(1 or 2) to specify fil-
ter criteria (input; no default allowed).
SELOPT1 = n
If SEL = 2 (by Range) then n = lower contin-
gency number in desired range. If SEL = 1 (by
Category) then enter one of the following:
SELOPT1 = 1
Show ALL contingencies
SELOPT1 = 2
Show contingencies with Violations
SELOPT1 = 3
Show contingencies without Violations
SELOPT1 = 4
Show ACTIVE contingencies
SELOPT1 = 5
Show EXCLUDED contingencies
SELOPT1 = 6
Show DISABLED contingencies
SELOPT1 = 7
Show SINGLE BRANCH contingencies
SELOPT1 = 8
Show COMPLEX contingencies
SELOPT1 = 9
Show contingencies with Islands
SELOPT1 = 10
Show IMBALANCED contingencies
SELOPT1 = 11
Show contingencies with Generation
SELOPT1 = 12
Show contingencies with Load
SELOPT1 = 13
Show CONVERGED contingencies
SELOPT1 = 14
Show NOT CONVERGED contingencies
Integer SELOPT2
Only used if SEL = 2 (by Range) (input).
SELOPT2 = n
Upper contingency number in desired range
Integer RPTTYPE
Type of contingency report (input; no default allowed).
'1'
Selected Contingencies with Violations
'2'
Summary List of Selected Contingencies
'3'
AC Contingency Summary of Selected Contin-
gencies
'4'
Details for Selected Contingencies
Integer OPTIONS (6)
array of 6 elements specifying report options(input).
OPTIONS(1)
Report loading above cutoff (0 by default)
OPTIONS(1) = 0
No
OPTIONS(1) = 1
Yes
OPTIONS(2)
Report Low Voltage (0 by default)
OPTIONS(2) = 0
No
OPTIONS(2) = 1
Yes
OPTIONS(3)
Report High Voltage (0 by default)
OPTIONS(3) = 0
No
OPTIONS(3) = 1
Yes
OPTIONS(4)
Include Contingent Events (0 by default)
OPTIONS(4) = 0
No
OPTIONS(4) = 1
Yes
OPTIONS(5)
Include Islands Report (0 by default)
OPTIONS(5) = 0
No
OPTIONS(5) = 1
Yes
OPTIONS(6)
Include Dispatch Data (0 by default)
OPTIONS(6) = 0
No
OPTIONS(6) = 1
Yes
Real NUM (4)
array of 4 elements specifying criteria to be used in conjunction with
SEL and OPTIONS (input).
NUM(1)
Used with SEL=3 or 4 (by Severity Index) (0
by default)
NUM(1) = x
x = Severity index for selected contingencies
NUM(2)
Used with OPTIONS(1) = 1 (Report loading
above cutoff) (0 by default)
NUM(2) = y
y = Cutoff (%) for reporting loading
NUM(3)
Used with OPTIONS(2) = 1 (Report Low Volt-
age ) (0 by default)
NUM(3) = vL
vL = Low Voltage Margin (PU)
NUM(4)
Used with OPTIONS(3) = 1 (Report High Volt-
age ) (0 by default)
NUM(4) = vH
vH = High Voltage Margin (PU)
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Entry is missing or invalid

---

## ACCONTBYMONEL

**Python syntax**: `ierr = accontbymonel(sel, selopt1, selopt2, monels, rpttype, num)`

Use this function to generate an AC contingency report by monitored elements
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_ACCONTBYMONEL SEL SELOPT1 SELOPT2 MONELS RPTTYPE NUM(1)..NUM(4)
Python command syntax:
ierr = accontbymonel(sel, selopt1, selopt2, monels, rpttype, num)
Fortran command syntax:
CALL MAPI_ACCONTBYMONEL(SEL, SELOPT1, SELOPT2, MONELS, RPTTYPE, NUM, IERR)
Where:
Integer SEL
Indicate how to filter the contingencies for this report (input; no de-
fault allowed).
'1'
Report contingencies by Category
'2'
Report contingencies by Range
'3'
Report contingencies below severity index
'4'
Report contingencies above severity index
Integer SELOPT1
Option used in conjunction with SEL when SEL=(1 or 2) to specify fil-
ter criteria (input; no default allowed).
SELOPT1 = n
If SEL = 2 (by Range) then n = lower contin-
gency number in desired range. If SEL = 1 (by
Category) then enter one of the following:
SELOPT1 = 1
Show ALL contingencies
SELOPT1 = 2
Show contingencies with Violations
SELOPT1 = 3
Show contingencies without Violations
SELOPT1 = 4
Show ACTIVE contingencies
SELOPT1 = 5
Show EXCLUDED contingencies
SELOPT1 = 6
Show DISABLED contingencies
SELOPT1 = 7
Show SINGLE BRANCH contingencies
SELOPT1 = 8
Show COMPLEX contingencies
SELOPT1 = 9
Show contingencies with Islands
SELOPT1 = 10
Show IMBALANCED contingencies
SELOPT1 = 11
Show contingencies with Generation
SELOPT1 = 12
Show contingencies with Load
SELOPT1 = 13
Show CONVERGED contingencies
SELOPT1 = 14
Show NOT CONVERGED contingencies
Integer SELOPT2
Only used if SEL = 2 (by Range) (input).
SELOPT2 = n
Upper contingency number in desired range
Integer MONELS
Monitored elements for report (input; no default allowed).
'1'
Branches
'2'
Interfaces
'3'
Flowgates
'4'
Voltage Buses
Integer RPTTYPE
Type of contingency report (input; no default allowed).
'1'
List of Monitored Elements
'2'
List of Violations above Cutoff
'3'
Summary of Frequency of Violations
Real NUM (4)
array of 4 elements specifying criteria to be used in conjunction with
SEL and RPTTYPE (input).
NUM(1)
Used with SEL=3 or 4 (by Severity Index) (0
by default)
NUM(1) = x
x = Severity index for selected contingencies
NUM(2)
Used with RPTTYPE = 2 (Violations above cut-
off) (100 by default)
NUM(2) = y
y = Cutoff (%) for reporting loading
NUM(3)
Used with RPTTYPE = 2 and MONELS = 4
(Voltage Bus Low Voltage Margin) (0 by de-
fault)
NUM(3) = vL
vL = Low Voltage Margin (PU)
NUM(4)
Used with RPTTYPE = 2 and MONELS = 4
(Voltage Bus High Voltage Margin) (0 by de-
fault)
NUM(4) = vH
vH = High Voltage Margin (PU)
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Entry is missing or invalid
IERR = 3
Not available for flowgates

---

## ACCSOLVE

**Python syntax**: `ierr = accsolve(options, values)`

Use this function to run the AC contingency analysis solution with the specified calculation options
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_ACCSOLVE  OPTSI(1)..OPTS(10) VALUES(1)..VALUES(3)
Python command syntax:
ierr = accsolve(options, values)
Fortran command syntax:
CALL MAPI_ACCSOLVE(OPTIONS, VALUES, IERR)
Where:
Integer OPTIONS (11)
array of 11 elements specifying calculation options(input).
OPTIONS(1)
AC LF method (2 by default)
OPTIONS(1) = 1
AC Newton
OPTIONS(1) = 2
AC Decoupled
OPTIONS(2)
Apply non-divergent LF (0 by default)
OPTIONS(2) = 0
never
OPTIONS(2) = 1
always
OPTIONS(2) = 2
only if regular diverged
OPTIONS(3)
Transformer Tap (0 by default)
OPTIONS(3) = 0
disabled
OPTIONS(3) = 1
enable stepping, No Direct
OPTIONS(4)
Phase Shifter (0 by default)
OPTIONS(4) = 0
disabled
OPTIONS(4) = 1
enabled
OPTIONS(5)
Switchable Shunts (1 by default)
OPTIONS(5) = 0
disabled
OPTIONS(5) = 1
enabled
OPTIONS(6)
Area Interchange (0 by default)
OPTIONS(6) = 0
disabled
OPTIONS(6) = 1
Tie lines only
OPTIONS(6) = 2
Tie lines and loads
OPTIONS(7)
DC Tap (1 by default)
OPTIONS(7) = 0
Locked
OPTIONS(7) = 1
On
OPTIONS(8)
Iter. to begin Var limiting (0 by default)
OPTIONS(8) = 0
Hot Start: apply var limits immediately
OPTIONS(8) = 99
Automatic:
OPTIONS(9)
Load Flow Iterations Limit (20 by default)
OPTIONS(9) > n
Terminate calculation after n iterations
OPTIONS(10)
Use Flat Start for Load Flow Solution (0 by
default)
OPTIONS(10) = 0
hot
OPTIONS(10) = 1
flat
OPTIONS(11)
Iteration to freeze adjustments (15 by de-
fault)
OPTIONS(11) > n
Freeze adjustments after n iterations
Real VALUES (5)
array of 5 elements specifying reporting parameters(input).
VALUES(1)
Minimum contingency case flow change cut-
off (0.0 by default)
VALUES(2)
Minimum voltage contingency change cutoff
in percent (0.0 by default)
VALUES(3)
Real and Reactive Power Tolerance (0.6 by
default)
VALUES(4)
Reactive Adjustments DeAcceleration Factor
(1.0 by default)
VALUES(5)
Low Voltage break point (pu) for load scaling
(0.7 by default)
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Integer option value is missing
IERR = 3
Float option value is missing

---

## ACLFDC

**Python syntax**: `ierr = aclfdc(options, values)`

Use this function to execute an AC load flow solution using the Fast Decoupled Method and the specified
calculation options
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_ACLFDC  OPTSI(1)..OPTS(10) VALUES(1)..VALUES(3)
Python command syntax:
ierr = aclfdc(options, values)
Fortran command syntax:
CALL MAPI_ACLFDC(OPTIONS, VALUES, IERR)
Where:
Integer OPTIONS (10)
array of 10 elements specifying calculation options(input).
OPTIONS(1)
Base Case Load Flow (4 by default)
OPTIONS(1) = 0
DC
OPTIONS(1) = 1
AC Newton
OPTIONS(1) = 2
AC Decoupled
OPTIONS(1) = 3
EMS
OPTIONS(1) = 4
Do Not Solve
OPTIONS(2)
Transformer Tap (0 by default)
OPTIONS(2) = 0
disabled
OPTIONS(2) = 1
enable stepping, No Direct
OPTIONS(3)
Phase Shifter (0 by default)
OPTIONS(3) = 0
disabled
OPTIONS(3) = 1
enabled
OPTIONS(4)
Switchable Shunts (1 by default)
OPTIONS(4) = 0
disabled
OPTIONS(4) = 1
enabled
OPTIONS(5)
Area Interchange (0 by default)
OPTIONS(5) = 0
disabled
OPTIONS(5) = 1
Tie lines only
OPTIONS(5) = 2
Tie lines and loads
OPTIONS(6)
DC Tap (1 by default)
OPTIONS(6) = 0
Locked
OPTIONS(6) = 1
On
OPTIONS(7)
Iter. to begin Var limiting (0 by default)
OPTIONS(7) = 0
Hot Start: apply var limits immediately
OPTIONS(7) = 99
Automatic:
OPTIONS(8)
Load Flow Iterations Limit (20 by default)
OPTIONS(8) > n
Terminate calculation after n iterations
OPTIONS(9)
Use Flat Start for Load Flow Solution (0 by
default)
OPTIONS(9) = 0
hot
OPTIONS(9) = 1
flat
OPTIONS(10)
Iteration to freeze adjustments (15 by de-
fault)
OPTIONS(10) > n
Freeze adjustments after n iterations
Real VALUES (3)
array of 3 elements specifying reporting parameters(input).
VALUES(1)
Real and Reactive Power Tolerance (0.1 by
default)
VALUES(2)
Reactive Adjustments DeAcceleration Factor
(1.0 by default)
VALUES(3)
Low Voltage break point (pu) for load scaling
(0.7 by default)
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Integer option value is missing
IERR = 3
Float option value is missing

---

## ACLFNS

**Python syntax**: `ierr = aclfns(options, values)`

Use this function to execute an AC load flow solution using the Full Newton Method and the specified cal-
culation options
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_ACLFNS  OPTSI(1)..OPTS(10) VALUES(1)..VALUES(3)
Python command syntax:
ierr = aclfns(options, values)
Fortran command syntax:
CALL MAPI_ACLFNS(OPTIONS, VALUES, IERR)
Where:
Integer OPTIONS (10)
array of 10 elements specifying calculation options(input).
OPTIONS(1)
Base Case Load Flow (4 by default)
OPTIONS(1) = 0
DC
OPTIONS(1) = 1
AC Newton
OPTIONS(1) = 2
AC Decoupled
OPTIONS(1) = 3
EMS
OPTIONS(1) = 4
Do Not Solve
OPTIONS(2)
Transformer Tap (0 by default)
OPTIONS(2) = 0
disabled
OPTIONS(2) = 1
enable stepping, No Direct
OPTIONS(3)
Phase Shifter (0 by default)
OPTIONS(3) = 0
disabled
OPTIONS(3) = 1
enabled
OPTIONS(4)
Switchable Shunts (1 by default)
OPTIONS(4) = 0
disabled
OPTIONS(4) = 1
enabled
OPTIONS(5)
Area Interchange (0 by default)
OPTIONS(5) = 0
disabled
OPTIONS(5) = 1
Tie lines only
OPTIONS(5) = 2
Tie lines and loads
OPTIONS(6)
DC Tap (1 by default)
OPTIONS(6) = 0
Locked
OPTIONS(6) = 1
On
OPTIONS(7)
Iter. to begin Var limiting (0 by default)
OPTIONS(7) = 0
Hot Start: apply var limits immediately
OPTIONS(7) = 99
Automatic:
OPTIONS(8)
Load Flow Iterations Limit (20 by default)
OPTIONS(8) > n
Terminate calculation after n iterations
OPTIONS(9)
Use Flat Start for Load Flow Solution (0 by
default)
OPTIONS(9) = 0
hot
OPTIONS(9) = 1
flat
OPTIONS(10)
Iteration to freeze adjustments (15 by de-
fault)
OPTIONS(10) > n
Freeze adjustments after n iterations
Real VALUES (3)
array of 3 elements specifying reporting parameters(input).
VALUES(1)
Real and Reactive Power Tolerance (0.1 by
default)
VALUES(2)
Reactive Adjustments DeAcceleration Factor
(1.0 by default)
VALUES(3)
Low Voltage break point (pu) for load scaling
(0.7 by default)
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Integer option value is missing
IERR = 3
Float option value is missing

---

## ACSOLVE_LFD

**Python syntax**: `ierr = acsolve_lfd(dflag)`

Use this function to execute an AC load flow solution using the Fast Decoupled Method.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_ACSOLVE_LFD  DFLAG
Python command syntax:
ierr = acsolve_lfd(dflag)
Fortran command syntax:
CALL MAPI_ACSOLVE_LFD(DFLAG, IERR)
Where:
Integer DFLAG
This argument is not used and kept only for backward compatibility.
(input).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## ACSOLVE_LFN

**Python syntax**: `ierr = acsolve_lfn(dflag)`

Use this function to execute an AC load flow solution using the Full Newton Method.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_ACSOLVE_LFN  DFLAG
Python command syntax:
ierr = acsolve_lfn(dflag)
Fortran command syntax:
CALL MAPI_ACSOLVE_LFN(DFLAG, IERR)
Where:
Integer DFLAG
This argument is not used and kept only for backward compatibility.
(input).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## ACTIVITYACCONT

**Python syntax**: `ierr = activityaccont()`

Use this function to initiate or startup the ACCONT Activities. This function sets up the memory allocations
required to perform the analyses listed below. Attemping to execute any of the listed analyses without first
invoking this function will not allow the analysis to proceed. You will be prompted to run this function first.
Analyses which require this function to be run first. Note that any or all of the listed analyses can be run
with a single call to ACTIVITYACCONT. It is not necessary to EXITACTIVITYACCONT as long as you are tra-
versing these listed analyses: Execution (running) of the AC contingency analysis load flow; Reading or
Saving the AC contingency analysis file (.acc); AC Constraints analyses by branches, interfaces, flowgates
or voltages; AC Contingency analyses by contingencies
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_ACTIVITYACCONT
Python command syntax:
ierr = activityaccont()
Fortran command syntax:
CALL MAPI_PREACCONTANAL(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## ACTIVITYMUST

**Python syntax**: `ierr = activitymust()`

Use this function to initiate or startup the PSSE MUST module Activities. This function sets up the memory
allocations required to perform the analyses listed below. Attemping to execute any of the listed analyses
without first invoking this function will not allow the analysis to proceed. You will be prompted to run this
function first.
Analyses which require this function to be run first. Note that any or all of the listed analyses can be run
with a single call to ACTIVITYMUST. It is not necessary to EXITACTIVITYMUST as long as you are traversing
these listed analyses:
- DC Constraints analyses by branches, interfaces or flowgates
- DC Contingency analyses by contingencies
- DC Transfer analyses
- AC Transfer limit analysis
- Transfer versus transfer sensitivities
- Generator sensitivites on study transfer
- Transaction impact analysis
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_ACTIVITYMUST
Python command syntax:
ierr = activitymust()
Fortran command syntax:
CALL MAPI_PREMUSTANAL(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Could not initiate MUST DC Analysis

---

## ACTRANSFERLIMITSTUDY

**Python syntax**: `ierr = actransferlimitstudy(dflag, sys1, sys2, transfer)`

Use this function to execute an AC Study Transfer.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_ACTRANSFERLIMITSTUDY  DFLAG SYS1 SYS2 TRANSFER
Python command syntax:
ierr = actransferlimitstudy(dflag, sys1, sys2, transfer)
Fortran command syntax:
CALL MAPI_ACTRANSFERLIMITSTUDY(DFLAG, SYS1, SYS2, TRANSFER, IERR)
Where:
Integer DFLAG
This argument is not used and kept only for backward compatibility.
(input).
Character*32 SYS1
Is a string identifying From Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SYS2
Is a string identifying To Subsystem Name to be used in the study
transfer. (input; no default allowed).
Real TRANSFER
Is the MW Transfer Level for this Study Transfer (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Subsystem(s) missing
IERR = 3
No transfer value
IERR = 4
Subsystem(s) not valid
IERR = 5
Sending subsystem already selected

---

## ADDTRANSACTION

**Python syntax**: `ierr = addtransaction(subsfr, subsin, trans)`

Use this function to add any transaction for dispatch analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_ADDTRANSACTION  SUBSFR SUBSIN TRANS
Python command syntax:
ierr = addtransaction(subsfr, subsin, trans)
Fortran command syntax:
CALL MAPI_ADDTRAN(SUBSFR, SUBSIN, TRANS, IERR)
Where:
Character*32 SUBSFR
Is a string identifying From Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SUBSIN
Is a string identifying To Subsystem Name to be used in the study
transfer. (input; no default allowed).
Real TRANS
Is the MW Transfer Level for this Study Transfer (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid SubSystem Selected
IERR = 3
From SubSystem same as TO SubSystem
IERR = 4
Subsystem label is missing.
IERR = 5
The MW transfer input is missing.

---

## APPLYSINGLECONT

**Python syntax**: `ierr = applysinglecont(contno)`

Use this function to modify the case by applying a single contingency.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_APPLYSINGLECONT  CONTNO
Python command syntax:
ierr = applysinglecont(contno)
Fortran command syntax:
CALL MAPI_APPSELCONT(CONTNO, IERR)
Where:
Integer CONTNO
Is the number of the contingency to be applied. (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Selected Contingency out of range
IERR = 3
The number of the contingency is missing

---

## AREABUBBLE

**Python syntax**: `ierr = areabubble(sys1, sys2, transfer)`

Use this function to update values for the Area Bubble Diagram.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_AREABUBBLE SYS1, SYS2, TRANSFER
Python command syntax:
ierr = areabubble(sys1, sys2, transfer)
Fortran command syntax:
CALL MAPI_UPDAREABUBL(SYS1, SYS2, TRANSFER, IERR)
Where:
Character*32 SYS1
Is a string identifying From Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SYS2
Is a string identifying To Subsystem Name to be used in the study
transfer. (input; no default allowed).
Real TRANSFER
Is the MW Transfer Level for this Study Transfer (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Subsystem(s) missing
IERR = 3
No transfer value
IERR = 4
Subsystem(s) not valid
IERR = 5
Sending subsystem already selected
IERR = 6
Overlapping systems

---

## AREAIMPACT

**Python syntax**: `ierr = areaimpact(sys1, sys2, transfer, options, cutoffs, numfrom,`

Use this function to generate the impact report between Areas, Zones and/or Subsystems
This API routine was first introduced in release 35.3.0.
Batch command syntax:
BAT_AREAIMPACT SYS1 SYS2 TRANSFER OPTIONS(1)..OPTIONS(5)
CUTOFFS(1)..CUTOFFS(3) NUMFROM LISTFROM NUMTO LISTTO
Python command syntax:
ierr = areaimpact(sys1, sys2, transfer, options, cutoffs, numfrom,
listfrom, numto, listto )
Fortran command syntax:
CALL MAPI_AZSREPORT(SYS1, SYS2, TRANSFER, OPTIONS, CUTOFFS, NUMFROM,
LISTFROM, NUMTO, LISTTO, IERR)
Where:
Character*32 SYS1
Is a string identifying From Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SYS2
Is a string identifying To Subsystem Name to be used in the study
transfer. (input; no default allowed).
Real TRANSFER
Is the MW Transfer Level for this Study Transfer (input; no default al-
lowed).
Integer OPTIONS (5)
array of 5 elements specifying calculation options(input).
OPTIONS(1)
Type of Report: (1 by default)
OPTIONS(1) = 1
Total Participation Factor (TPF)
OPTIONS(1) = 2
Interface Participation Factor (IPF)
OPTIONS(1) = 3
Detailed Report for all Tie branches (Ties)
OPTIONS(2)
Sort Order: (2 by default)
OPTIONS(2) = 1
by Number
OPTIONS(2) = 2
by Impact
OPTIONS(2) = 3
by Name
OPTIONS(3)
Contingency for impact report (0 by default)
OPTIONS(3) = 0
Base Case
OPTIONS(3) = x
x = Contingency number
OPTIONS(4)
Impacted systems group (1 by default)
OPTIONS(4) = 1
Areas
OPTIONS(4) = 2
Zones
OPTIONS(4) = 3
Subsystems
OPTIONS(5)
Neighboring systems group (1 by default)
OPTIONS(5) = 1
Areas
OPTIONS(5) = 2
Zones
OPTIONS(5) = 3
Subsystems
Real CUTOFFS (3)
array of 3 elements specifying cutoff values(input).
CUTOFFS(1)
TPF Report Cutoff (0.03 by default)
CUTOFFS(1) = x
x = Cutoff value for TPF Report
CUTOFFS(2)
IPF Report Cutoff (0.02 by default)
CUTOFFS(2) = y
y = Cutoff value for IPF Report
CUTOFFS(3)
Tie Report Cutoff (0.00 by default)
CUTOFFS(3) = z
z = Cutoff value for Tie Report
Integer NUMFROM
How many impacted systems to consider. (input; no default allowed).
Character*32 LISTFROM
Is a set of strings forming a list of Impacted Areas, Zones or Subsys-
tems consistent with OPTIONS(4) (input; no default allowed).
Integer NUMTO
How many neighboring systems to consider. (input; no default al-
lowed).
Character*32 LISTTO
Is a set of strings forming a list of Neighboring Areas, Zones or Sub-
systems consistent with OPTIONS(5) (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Entry is missing or invalid

---

## AREASINZONES

**Python syntax**: `ierr = areasinzones()`

Use this function to a report of areas in zones.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_AREASINZONES
Python command syntax:
ierr = areasinzones()
Fortran command syntax:
CALL MAPI_AREASINZONES(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## AREASLACKS

**Python syntax**: `ierr = areaslacks()`

Use this function to a report of slack buses.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_AREASLACKS
Python command syntax:
ierr = areaslacks()
Fortran command syntax:
CALL MAPI_AREASLACKS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## AREASUMMARY

**Python syntax**: `ierr = areasummary()`

Use this function to generate an area summary report.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_AREASUMMARY
Python command syntax:
ierr = areasummary()
Fortran command syntax:
CALL MAPI_AREASUMMARY(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## BRANCHSENSITIVITY

**Python syntax**: `ierr = branchsensitivity(nummonel, listml, options, refsys, impactcutoff,`

Use this function to generate the monitored elements sensitivities for specified branches
This API routine was first introduced in release 35.3.0.
Batch command syntax:
BAT_BRANCHSENSITIVITY NUMMONEL LISTML OPTIONS(1)..OPTIONS(4) REFSYS
IMPACTCUTOFF EXPSYS IMPSYS NUMTRANS LISTTRANS
Python command syntax:
ierr = branchsensitivity(nummonel, listml, options, refsys, impactcutoff,
expsys, impsys, numtrans, listtrans)
Fortran command syntax:
CALL MAPI_BRSENS(NUMMONEL, LISTML, OPTIONS, REFSYS, IMPACTCUTOFF, EXPSYS,
IMPSYS, NUMTRANS, LISTTRANS, IERR)
Where:
Integer NUMMONEL
How many monitored elements to consider. (input; no default al-
lowed).
Character*32 LISTML (3*NUM-
MONEL)
Is a set of strings forming a list of branches. Each branch consists of a
FROM bus followed by a TO bus followed by a Circuit ID. There must
be as many sets of FROM TO CktID as indicated by NUMMONEL. (in-
put; no default allowed).
Integer OPTIONS (4)
array of 4 elements specifying calculation options(input).
OPTIONS(1)
Sensitivity Report to: (1 by default)
OPTIONS(1) = 1
Reference Subsystem
OPTIONS(1) = 2
Factors for Impact Cutoff
OPTIONS(1) = 3
Subsystem Participating Buses
OPTIONS(1) = 4
Transactions
OPTIONS(2)
Contingency for impact/sensitivity reports (0
by default)
OPTIONS(2) = 0
Base Case
OPTIONS(2) = x
x = Contingency number
OPTIONS(3)
Reference subsystem config for sensitivity
analysis (1 by default)
OPTIONS(3) = 1
Importing
OPTIONS(3) = 2
Exporting
OPTIONS(4)
Transactions to consider (1 by default)
OPTIONS(4) = 1
All possible transactions
OPTIONS(4) = 2
Only selected transactions
Character*32 REFSYS
Is a string identifying the Reference Subsystem Name - to be used
with Report 1 of OPTION(1). Enter -1 for Swing Bus. (input; blank by
default).
Real IMPACTCUTOFF
Impact CutOff Value - to be used with Report 2 of OPTION(1) (input;
0 by default).
Character*32 EXPSYS
Is a string identifying the Exporting Subsystem Name - to be used
with Report 3 of OPTION(1) (input; blank by default).
Character*32 IMPSYS
Is a string identifying the Importing Subsystem Name - to be used
with Report 3 of OPTION(1) (input; blank by default).
Integer NUMTRANS
How many transactions in LISTTRANS - to be used with Report 4 of
OPTION(1). (input; no default allowed).
Character*32 LISTTRANS (2*NUM-
TRANS)
Is a set of strings forming a list of subsystem names representing
transactions with each transaction being made up of a FROM subsys-
tem and a TO subsystem. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Entry is missing or invalid

---

## BUBBLEREPORT

**Python syntax**: `ierr = bubblereport(sys1, sys2, transfer, option, cutoff)`

Use this function to generate values for a Bubble Diagram.
This API routine was first introduced in release 35.6.0.
Batch command syntax:
BAT_BUBBLEREPORT SYS1 SYS2 TRANSFER OPTION(1) OPTION(2) CUTOFF(1)
CUTOFF(2)
Python command syntax:
ierr = bubblereport(sys1, sys2, transfer, option, cutoff)
Fortran command syntax:
CALL MAPI_BUBBLEREPORT(SYS1, SYS2, TRANSFER, OPTION, CUTOFF, IERR)
Where:
Character*32 SYS1
Is a string identifying From Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SYS2
Is a string identifying To Subsystem Name to be used in the study
transfer. (input; no default allowed).
Real TRANSFER
Is the MW Transfer Level for this Study Transfer (input; no default al-
lowed).
Integer OPTION (2)
Option for the transfer solution (input; no default allowed).
real CUTOFF (2)
Cutoff values (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Subsystem(s) missing
IERR = 3
No transfer value
IERR = 4
Subsystem(s) not valid
IERR = 5
Sending subsystem already selected
IERR = 6
Overlapping systems

---

## CDETAILBRANCHES

**Python syntax**: `ierr = cdetailbranches()`

Use this function to generate a detailed report by contingencies for the selected branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CDETAILBRANCHES
Python command syntax:
ierr = cdetailbranches()
Fortran command syntax:
CALL MAPI_CNCDETAILBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CDETAILINTERFACES

**Python syntax**: `ierr = cdetailinterfaces()`

Use this function to generate a detailed report by contingencies for the selected interfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CDETAILINTERFACES
Python command syntax:
ierr = cdetailinterfaces()
Fortran command syntax:
CALL MAPI_CNCDETAILINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CDETAILVOLTAGEBUSES

**Python syntax**: `ierr = cdetailvoltagebuses()`

Use this function to generate a detailed report by contingencies for the selected voltage buses.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CDETAILVOLTAGEBUSES
Python command syntax:
ierr = cdetailvoltagebuses()
Fortran command syntax:
CALL MAPI_CNCDETAILVOLT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CHANGEPARAMS

**Python syntax**: `ierr = changeparams(menunm, parmid, newvalue)`

Use this function to change any of the option parameters used in the PSSE MUST module.
where:
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CHANGEPARAMS  MENUNM PARMID NEWVALUE
Python command syntax:
ierr = changeparams(menunm, parmid, newvalue)
Fortran command syntax:
CALL MAPI_CHANGEPARM(MENUNM, PARMID, NEWVALUE, IERR)
Where:
Character*18 MENUNM
Is a string identifying which menu contains the option parameter you
wish to change. Acceptable entries are: (input; no default allowed).
'MAINOPTIONS'
General program setting options
'LFADJOPTIONS'
Load Flow Adjustment options
'LFGENOPTIONS'
Generator Var Limits Checking options
'LFSOLOPTIONS'
AC Load Flow Solution options
'LFADVOPTIONS'
Advanced Load Flow Solution options
'CONSTROPTS'
LP/OPF Constraint/Contingency options
'MUSTOPTIONS'
MUST Run time solution options
'ACVEROPTIONS'
AC verification options
'TRANVIOLOPTS'
FCITC Violations report format options
'ACCONTOPTS'
AC Contingency analysis options
'CONTOPTS'
Contingency reporting options
'TRANIMPOPTS'
Transfer impact analysis Options
'TRGENOPTS'
Generation worst dispatch options
'VOLTAGEOPTS'
Voltage violations with respect to specified
limits
'BRANREPOPTS'
Branch violations (MW) and impact report
analysis options
'BRANAMPOPTS'
Branch violations (MVA) and impact report
analysis options
'FGATEREPOPTS'
Flowgate violations and impact report analy-
sis options
'INTRREPOPTS'
Interface violations and impact report analy-
sis options
Integer PARMID (1)
array of 1 elements specifying Is the index of the option parameter
you want to change. See below for a full list of menus and indices(in-
put).
PARMID(1)
MAINOPTIONS : General program setting op-
tions
PARMID(1) = 1
Console output lines per page
PARMID(1) = 2
File output lines per page. If >= 99999 set to
PARMID(1) = 3
Bus Input/Output by NAMES or NUMBERS (1-
NUMBERS, 2- NAMES)
PARMID(1) = 4
Line shunts in pout (1- no, 2- yes)
PARMID(1) = 5
Separator in ASC file (1- /, 2- \\, 3- ;, 4- !)
PARMID(1) = 6
Log File (1- Enabled Log File, 0- Disabled Log
File)
PARMID(2)
LFADJOPTIONS: Load Flow Adjustment op-
tions
PARMID(2) = 1
Transformer Tap (0- disabled, 1- enabled
stepping, No Direct)
PARMID(2) = 2
Phase Shifter (0- disabled, 1- enabled)
PARMID(2) = 3
Switchable Shunts (0- disabled, 1- enabled)
PARMID(2) = 4
Area Interchange (0- disabled, 1- Tie lines on-
ly, 2- Tie lines and loads)
PARMID(2) = 5
DC TAP (0- Locked, 1- On)
PARMID(3)
LFGENOPTIONS: Generator Var Limits Check-
ing options
PARMID(3) = 1
Enable Reactive Limit Checking (0- disabled,
1- enabled)
PARMID(3) = 2
Iter. to begin Var limiting (flat start), 99 for
automatic
PARMID(3) = 3
Iter. to begin Var limiting (hot start), 99 for
automatic
PARMID(4)
LFSOLOPTIONS: AC Load Flow Solution op-
tions
PARMID(4) = 1
Load Flow Iterations Limit
PARMID(4) = 2
Real and Reactive Power Tolerance
PARMID(4) = 3
Enable Non-divergent Load Flow (0- dis-
abled, 1- enabled)
PARMID(4) = 4
Use Flat Start for Load Flow Solution (0- hot,
1- flat)
PARMID(4) = 5
Reactive Adjustments DeAcceleration Factor
PARMID(4) = 6
Tap adjustments DeAcceleration Factor
PARMID(4) = 7
Low Voltage break point (pu) for load scaling
PARMID(4) = 8
Iteration to freeze adjustments
PARMID(5)
LFADVOPTIONS: Advanced Load Flow Solu-
tion options
PARMID(5) = 1
Maximum voltage magnitude change per it-
eration
PARMID(5) = 2
Number of first LF iterations to limit voltage
change
PARMID(5) = 3
Maximum Tap ratio change per iteration
PARMID(5) = 4
Voltage tolerance (PU) to activate TAP, shunt
and DC line adjustments
PARMID(5) = 5
Angle tolerance to activate phase shifters
and area interchange adjustments
PARMID(5) = 6
Maximum voltage change in blow up test
PARMID(5) = 7
Maximum angle change in blow up test (ex-
cept first iteration)
PARMID(5) = 8
Report data warnings
PARMID(6)
CONSTROPTS : LP/OPF Constraint/Contin-
gency options
PARMID(6) = 1
AC MW Mismatch Tolerance
PARMID(6) = 2
Base Case Rating (Select Rating 1-12)
PARMID(6) = 3
Base Case Percent of Rating (branches only)
PARMID(6) = 4
Contingency Case Rating (Select Rating 1-12)
PARMID(6) = 5
Contingency Case Percent of Rating (branch-
es only)
PARMID(6) = 6
Base Case Load Flow (0- DC, 1- AC Newton,
2- AC Decoupled, 3- EMS, 4- Do not solve AC,
5- PSSE Presolved)
PARMID(6) = 7
Convert branch ratings to estimated MW rat-
ings(0- No, 1- Yes)
PARMID(6) = 8
Contingency ID Reporting (1- labels, 2-
events, 3- both)
PARMID(6) = 9
Maximum Number of Contingencies to
process
PARMID(6) = 10
Line Rating Unit for AC Applications (0- Cur-
rent expressed as MVA, 1- MVA)
PARMID(7)
MUSTOPTIONS : MUST Run time solution op-
tions
PARMID(7) = 1
Phase shifter code (0- fixed, 1- const.flow
base case, 2- const.flow in cont)
PARMID(7) = 2
0- ignore base case constraints in FCITC re-
ports, 1- include
PARMID(7) = 3
Max. number of violations to report in FCITC
and Gen.Sens. Tables
PARMID(7) = 4
Default minimum distribution factor magni-
tude cutoff (PTDF&OTDF)
PARMID(7) = 5
Summary table maximum times to report the
same element (100- Unlimited)
PARMID(7) = 6
Apply Min.Distr.Factor CutOff for contin-
gency analysis (0- no, 1- yes)
PARMID(7) = 7
Apply minimum distr. factor to FCITC solution
reports (0- no, 1- yes)
PARMID(7) = 8
Minimum contingency case (pre&post) flow
change
PARMID(7) = 9
Minimum contingency case distribution fac-
tor change
PARMID(7) = 10
Minimum distribution factor for transfer sen-
sitivity analysis
PARMID(8)
ACVEROPTIONS: AC verification options
PARMID(8) = 1
AC LF method (1- Newton, 2- Decoupled)
PARMID(8) = 2
Apply non-divergent LF (0- never, 1- always,
2- only if regular diverged)
PARMID(8) = 3
Maximum number violations to verify using
AC
PARMID(8) = 4
Tolerance to check study transfer (MW)
PARMID(8) = 5
Report removed violations with FCITC report
(0- no, 1- yes)
PARMID(9)
TRANVIOLOPTS: FCITC Violations report for-
mat options
PARMID(9) = 1
FCITC format (1- two lines report, 2- wide, 3-
TLTG, 4- wide w xfer, 5- DP2Line, 6- DPWide)
PARMID(9) = 2
Report removed violations with FCITC report
(0- no, 1- yes, 2- only removed (for 1 4))
PARMID(9) = 3
Report FCITC violations (1- yes, 0- no)
PARMID(9) = 4
Report Export level(1- yes, 0- no)
PARMID(9) = 5
Report Import level(1- yes, 0- no)
PARMID(9) = 6
Report Flowgate/Interfaces flows (0- no, 1-
interface, 2- flowgate)
PARMID(10)
ACCONTOPTS : AC Contingency analysis op-
tions
PARMID(10) = 1
AC LF method (1- Newton, 2- Decoupled)
PARMID(10) = 2
Apply non-divergent LF (0- never, 1- always,
2- only if regular diverged)
PARMID(10) = 3
Minimum contingency case flow change cut-
off
PARMID(10) = 4
Minimum voltage contingency change cutoff
in percent
PARMID(11)
CONTOPTS : Contingency reporting options
PARMID(11) = 1
Report details on contingency violations (0-
no report, 1- report)
PARMID(11) = 2
Report details on contingency events (0- no
report, 1- report)
PARMID(11) = 3
Report islands details (0- no report, 1- report)
PARMID(11) = 4
Report details on dispatch events (0- no re-
port, 1- report)
PARMID(12)
TRANIMPOPTS : Transfer impact analysis Op-
tions
PARMID(12) = 1
Sort method for reporting TPF(1- by number,
2- by Impact, 3- by name)
PARMID(12) = 2
TPF (trans. participation factor) report cut off
PARMID(12) = 3
IPF (interface participation factor) report cut
off
PARMID(12) = 4
Ties (PTDF/OTDF) report cut off
PARMID(13)
TRGENOPTS : Generation worst dispatch op-
tions
PARMID(13) = 1
Specify maximum power transfer (MW) to
test
PARMID(13) = 2
Maximum number of worst scenarios to re-
port
PARMID(13) = 3
Worst dispatch subsystem (1- import, 2- ex-
port)
PARMID(13) = 4
Show all participating generators in detailed
report (0- no, 1- yes)
PARMID(13) = 5
Minimum Factor CutOff for individual gener-
ators
PARMID(13) = 6
Minimum Factor CutOff for study transfer
PARMID(14)
VOLTAGEOPTS : Voltage violations with re-
spect to specified limits
PARMID(14) = 1
Low voltage violations tolerance (Vmin-Vtol-
Low, use negative to check how close)
PARMID(14) = 2
High voltage violations tolerance (Vmax
+VtolHigh, negative - within range)
PARMID(14) = 3
Low voltage cutoff
PARMID(14) = 4
High voltage cutoff
PARMID(15)
BRANREPOPTS : Branch violations (MW) and
impact report analysis options
PARMID(15) = 1
Loading Cutoff for reporting violations for
the Current case(in %)
PARMID(15) = 2
Loading Cutoff for reporting violations for
the Initial case(in %)
PARMID(15) = 3
Check/report initial violations (0- no, 1- yes)
PARMID(15) = 4
Report order (1- bus order, 2- loading, 3- im-
pact)
PARMID(15) = 5
Apply Impact CutOff(0- no, 1- yes)
PARMID(15) = 6
Impact CutOff Value in percent
PARMID(15) = 7
Apply Loading CutOff(0- no, 1- yes)
PARMID(15) = 8
Show Study Transfer Margins(0- no, 1- yes)
PARMID(15) = 9
Subsystem for Study transfer sensitivity
analysis (1- importing, 2- exporting)
PARMID(15) = 10
Contingency for impact/sensitivity reports (0-
base case, >0- Contin.Index)
PARMID(16)
BRANAMPOPTS : Branch violations (MVA) and
impact report analysis options
PARMID(16) = 1
Loading Cutoff for reporting violations for
the Current case(in %)
PARMID(16) = 2
Loading Cutoff for reporting violations for
the Initial case(in %)
PARMID(16) = 3
Check/report initial violations (0- no, 1- yes)
PARMID(16) = 4
Report order (1- bus order, 2- loading, 3- im-
pact)
PARMID(16) = 5
Apply Impact CutOff(0- no, 1- yes)
PARMID(16) = 6
Impact CutOff Value in percent
PARMID(16) = 7
Apply Loading CutOff(0- no, 1- yes)
PARMID(16) = 8
Show Study Transfer Margins(0- no, 1- yes)
PARMID(16) = 9
Subsystem for Study transfer sensitivity
analysis (1- importing, 2- exporting)
PARMID(16) = 10
Contingency for impact/sensitivity reports (0-
base case, >0- Contin.Index)
PARMID(17)
FGATEREPOPTS: Flowgate violations and im-
pact report analysis options
PARMID(17) = 1
Loading Cutoff for reporting violations for
the Current case(in %)
PARMID(17) = 2
Loading Cutoff for reporting violations for
the Initial case(in %)
PARMID(17) = 3
Check/report initial violations (0- no, 1- yes)
PARMID(17) = 4
Report order (1- input order, 2- loading, 3-
impact)
PARMID(17) = 5
Apply Impact CutOff(0- no, 1- yes)
PARMID(17) = 6
Impact CutOff Value in percent
PARMID(17) = 7
Apply Loading CutOff(0- no, 1- yes)
PARMID(17) = 8
Show Study Transfer Margins(0- no, 1- yes)
PARMID(17) = 9
Subsystem for Study transfer sensitivity
analysis (1- importing, 2- exporting)
PARMID(18)
INTRREPOPTS : Interface violations and im-
pact report analysis options
PARMID(18) = 1
Loading Cutoff for reporting violations for
the Current case(in %)
PARMID(18) = 2
Loading Cutoff for reporting violations for
the Initial case(in %)
PARMID(18) = 3
Check/report initial violations (0- no, 1- yes)
PARMID(18) = 4
Report order (1- input order, 2- loading, 3-
impact)
PARMID(18) = 5
Apply Impact CutOff(0- no, 1- yes)
PARMID(18) = 6
Impact CutOff Value in percent
PARMID(18) = 7
Apply Loading CutOff(0- no, 1- yes)
PARMID(18) = 8
Show Study Transfer Margins(0- no, 1- yes)
PARMID(18) = 9
Subsystem for Study transfer sensitivity
analysis (1- importing, 2- exporting)
PARMID(18) = 10
Contingency for impact/sensitivity reports (0-
base case, >0- Contin.Index)
Real NEWVALUE
Is the value you want the option to be. A decimal point is not re-
quired for parameters which are integer selections. (input; no default
allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid Menu Selected - No changes made
IERR = 3
Invalid Parameter ID - No changes made
IERR = 4
New value Out of Bounds - No changes made
IERR = 5
The menu option setting is missing.
IERR = 6
The option parameter is missing.
IERR = 7
The option value is missing.

---

## CLEARMULTISTUDY

**Python syntax**: `ierr = clearmultistudy()`

The Multiple Study Transfer will continually add transfers to an existing report unless the function is
cleared.
Use this api to clear the list of Multiple Study Transfers in order to generate new reports.
This API routine was first introduced in release 35.3.0.
Batch command syntax:
BAT_CLEARMULTISTUDY
Python command syntax:
ierr = clearmultistudy()
Fortran command syntax:
CALL MAPI_CLEARTSENKNT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNALLTRANSELBRANCHES

**Python syntax**: `ierr = cnalltranselbranches()`

Use this function to display the transactions impact on ALL branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNALLTRANSELBRANCHES
Python command syntax:
ierr = cnalltranselbranches()
Fortran command syntax:
CALL MAPI_CNSTALLSELBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNALLTRANSELFLOWGATES

**Python syntax**: `ierr = cnalltranselflowgates()`

Use this function to display the transactions impact on ALL flowgates.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNALLTRANSELFLOWGATES
Python command syntax:
ierr = cnalltranselflowgates()
Fortran command syntax:
CALL MAPI_CNSTALLSELFG(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNALLTRANSELINTERFACES

**Python syntax**: `ierr = cnalltranselinterfaces()`

Use this function to display the transactions impact on ALL interfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNALLTRANSELINTERFACES
Python command syntax:
ierr = cnalltranselinterfaces()
Fortran command syntax:
CALL MAPI_CNSTALLSELINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNALLVIOLATED

**Python syntax**: `ierr = cnallviolated()`

Use this function to show all violated constraints for the selected contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNALLVIOLATED
Python command syntax:
ierr = cnallviolated()
Fortran command syntax:
CALL MAPI_CNALLVIOLBYCASE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNALLVIOLFREQ

**Python syntax**: `ierr = cnallviolfreq(frtype)`

Use this function to show the frequency of violations for the selected contingencies
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNALLVIOLFREQ  FRTYPE
Python command syntax:
ierr = cnallviolfreq(frtype)
Fortran command syntax:
CALL MAPI_ALLVIOLFREQ(FRTYPE, IERR)
Where:
Character*12 FRTYPE
Is a string identifying the frequency type (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNBASEVIOLATED

**Python syntax**: `ierr = cnbaseviolated()`

Use this function to report all base case violations.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNBASEVIOLATED
Python command syntax:
ierr = cnbaseviolated()
Fortran command syntax:
CALL MAPI_CNBASEVIOLBYCASE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNCINITSELBRANCHES

**Python syntax**: `ierr = cncinitselbranches()`

Use this function to compare INITIAL contingency flows for selected contingencies for the selected branch-
es.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNCINITSELBRANCHES
Python command syntax:
ierr = cncinitselbranches()
Fortran command syntax:
CALL MAPI_CNCINITSELBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNCINITSELINTERFACES

**Python syntax**: `ierr = cncinitselinterfaces()`

Use this function to compare INITIAL contingency flows for selected contingencies for the selected inter-
faces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNCINITSELINTERFACES
Python command syntax:
ierr = cncinitselinterfaces()
Fortran command syntax:
CALL MAPI_CNCINITSELINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNCOMPSELBRANCHES

**Python syntax**: `ierr = cncompselbranches()`

Use this function to compare INITIAL flows for selected contingencies for the selected branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNCOMPSELBRANCHES
Python command syntax:
ierr = cncompselbranches()
Fortran command syntax:
CALL MAPI_CNCOMPSELBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNCOMPSELINTERFACES

**Python syntax**: `ierr = cncompselinterfaces()`

Use this function to compare INITIAL flows for selected contingencies for the selected interfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNCOMPSELINTERFACES
Python command syntax:
ierr = cncompselinterfaces()
Fortran command syntax:
CALL MAPI_CNCOMPSELINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNCOMPSELVOLTAGEBUSES

**Python syntax**: `ierr = cncompselvoltagebuses()`

Use this function to compare INITIAL contingency flows for selected contingencies for the selected voltage
buses.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNCOMPSELVOLTAGEBUSES
Python command syntax:
ierr = cncompselvoltagebuses()
Fortran command syntax:
CALL MAPI_CNCOMPSELVOLT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNCRESULTSSELBRANCHES

**Python syntax**: `ierr = cncresultsselbranches()`

Use this function to compare RESULTING contingency flows for selected contingencies for the selected
branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNCRESULTSSELBRANCHES
Python command syntax:
ierr = cncresultsselbranches()
Fortran command syntax:
CALL MAPI_CNCRESSELBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNCRESULTSSELINTERFACES

**Python syntax**: `ierr = cncresultsselinterfaces()`

Use this function to compare RESULTING contingency flows for selected contingencies for the selected in-
terfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNCRESULTSSELINTERFACES
Python command syntax:
ierr = cncresultsselinterfaces()
Fortran command syntax:
CALL MAPI_CNCRESSELINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer is not defined

---

## CNDETAILSELFLOWGATES

**Python syntax**: `ierr = cndetailselflowgates()`

Use this function to display a detailed report of the selected flowgates.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNDETAILSELFLOWGATES
Python command syntax:
ierr = cndetailselflowgates()
Fortran command syntax:
CALL MAPI_CNDETSELFG(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNDETAILSELINTERFACES

**Python syntax**: `ierr = cndetailselinterfaces()`

Use this function to display a detailed report of the selected interfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNDETAILSELINTERFACES
Python command syntax:
ierr = cndetailselinterfaces()
Fortran command syntax:
CALL MAPI_CNDETSELINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNFACTORSSELFLOWGATES

**Python syntax**: `ierr = cnfactorsselflowgates()`

Use this function to display the OTDF variation factors for the selected flowgates.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNFACTORSSELFLOWGATES
Python command syntax:
ierr = cnfactorsselflowgates()
Fortran command syntax:
CALL MAPI_CNFACTSELFG(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNFREQSELBRANCHES

**Python syntax**: `ierr = cnfreqselbranches()`

Use this function to generate a violations frequency report for selected branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNFREQSELBRANCHES
Python command syntax:
ierr = cnfreqselbranches()
Fortran command syntax:
CALL MAPI_CNFREQSELBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNFREQSELINTERFACES

**Python syntax**: `ierr = cnfreqselinterfaces()`

Use this function to generate a violations frequency report for the selected interfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNFREQSELINTERFACES
Python command syntax:
ierr = cnfreqselinterfaces()
Fortran command syntax:
CALL MAPI_CNFREQSELINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNFREQSELVOLTAGEBUSES

**Python syntax**: `ierr = cnfreqselvoltagebuses()`

Use this function to generate a violations frequency report for the selected buses with monitored voltages.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNFREQSELVOLTAGEBUSES
Python command syntax:
ierr = cnfreqselvoltagebuses()
Fortran command syntax:
CALL MAPI_CNFREQSELVOLT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNGAPPSELBRANCHES

**Python syntax**: `ierr = cngappselbranches()`

Use this function to display the GAPP factors for the selected branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNGAPPSELBRANCHES
Python command syntax:
ierr = cngappselbranches()
Fortran command syntax:
CALL MAPI_CNGAPPSELBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNGAPPSELFLOWGATES

**Python syntax**: `ierr = cngappselflowgates()`

Use this function to display the GAPP factors for the selected flowgates.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNGAPPSELFLOWGATES
Python command syntax:
ierr = cngappselflowgates()
Fortran command syntax:
CALL MAPI_CNGAPPSELFG(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNGAPPSELINTERFACES

**Python syntax**: `ierr = cngappselinterfaces()`

Use this function to display the GAPP factors for the selected interfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNGAPPSELINTERFACES
Python command syntax:
ierr = cngappselinterfaces()
Fortran command syntax:
CALL MAPI_CNGAPPSELINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNIMPACTSELBRANCHES

**Python syntax**: `ierr = cnimpactselbranches()`

Use this function to report on constraints impacted by transfer for the selected branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNIMPACTSELBRANCHES
Python command syntax:
ierr = cnimpactselbranches()
Fortran command syntax:
CALL MAPI_CNIMPACTSELBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNIMPACTSELFLOWGATES

**Python syntax**: `ierr = cnimpactselflowgates()`

Use this function to report on constraints impacted by transfer for the selected flowgates.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNIMPACTSELFLOWGATES
Python command syntax:
ierr = cnimpactselflowgates()
Fortran command syntax:
CALL MAPI_CNIMPACTSELFG(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNIMPACTSELINTERFACES

**Python syntax**: `ierr = cnimpactselinterfaces()`

Use this function to report on constraints impacted by transfer for the selected interfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNIMPACTSELINTERFACES
Python command syntax:
ierr = cnimpactselinterfaces()
Fortran command syntax:
CALL MAPI_CNIMPACTSELINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNLISTSELBRANCHES

**Python syntax**: `ierr = cnlistselbranches()`

Use this function to generate a list of selected branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNLISTSELBRANCHES
Python command syntax:
ierr = cnlistselbranches()
Fortran command syntax:
CALL MAPI_CNLISTSELBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNLISTSELFLOWGATES

**Python syntax**: `ierr = cnlistselflowgates()`

Use this function to generate a list of selected flowgates.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNLISTSELFLOWGATES
Python command syntax:
ierr = cnlistselflowgates()
Fortran command syntax:
CALL MAPI_CNLISTSELFG(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNLISTSELINTERFACES

**Python syntax**: `ierr = cnlistselinterfaces()`

Use this function to generate a list of selected interfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNLISTSELINTERFACES
Python command syntax:
ierr = cnlistselinterfaces()
Fortran command syntax:
CALL MAPI_CNLISTSELINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNLISTSELVOLTAGEBUSES

**Python syntax**: `ierr = cnlistselvoltagebuses()`

Use this function to generate a list of selected buses with monitored voltages.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNLISTSELVOLTAGEBUSES
Python command syntax:
ierr = cnlistselvoltagebuses()
Fortran command syntax:
CALL MAPI_CNLISTSELVOLT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNOTDFSELBRANCHES

**Python syntax**: `ierr = cnotdfselbranches()`

Use this function to display the OTDF variation factors for the selected branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNOTDFSELBRANCHES
Python command syntax:
ierr = cnotdfselbranches()
Fortran command syntax:
CALL MAPI_CNOTDFSELBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNOTDFSELINTERFACES

**Python syntax**: `ierr = cnotdfselinterfaces()`

Use this function to display the OTDF variation factors for the selected interfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNOTDFSELINTERFACES
Python command syntax:
ierr = cnotdfselinterfaces()
Fortran command syntax:
CALL MAPI_CNOTDFSELINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNSELECTBRANCHBYALL

**Python syntax**: `ierr = cnselectbranchbyall()`

Use this function to select ALL branches for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTBRANCHBYALL
Python command syntax:
ierr = cnselectbranchbyall()
Fortran command syntax:
CALL MAPI_CNSELBRABYALL(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNSELECTBRANCHBYAREAS

**Python syntax**: `ierr = cnselectbranchbyareas(vlow, vhigh, nummonel, listml)`

Use this function to select branches by areas for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTBRANCHBYAREAS  VLOW VHIGH NUMMONEL LISTML(1)..LISTML(NUMMONEL)
Python command syntax:
ierr = cnselectbranchbyareas(vlow, vhigh, nummonel, listml)
Fortran command syntax:
CALL MAPI_CNSELBRABYAREAS(VLOW, VHIGH, NUMMONEL, LISTML, IERR)
Where:
Character*12 VLOW
Is the minimum voltage limit for selecting branches (input; no de-
fault allowed).
Character*12 VHIGH
Is the maximum voltage limit for selecting branches (input; no de-
fault allowed).
Integer NUMMONEL
(input; no default allowed).
Character*12 LISTML
Is a set of strings forming a list of areas. There must be as many areas
as indicated by NUMMONEL. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The minimum voltage limit for selecting
branches is missing.
IERR = 3
The maximum voltage limit for selecting
branches is missing.
IERR = 4
The number of monitored elements is miss-
ing.
IERR = 5
One area label is missing.

---

## CNSELECTBRANCHBYBRANCHES

**Python syntax**: `ierr = cnselectbranchbybranches(nummonel, listml)`

Use this function to select branches for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTBRANCHBYBRANCHES  NUMMONEL LISTML(1)..LISTML(NUMMONEL)
Python command syntax:
ierr = cnselectbranchbybranches(nummonel, listml)
Fortran command syntax:
CALL MAPI_CNSELBRABYBRANCHES(NUMMONEL, LISTML, IERR)
Where:
Integer NUMMONEL
(input; no default allowed).
Character*32 LISTML (3*NUM-
MONEL)
Is a set of strings forming a list of branches. Each branch consists of a
FROM bus followed by a TO bus followed by a Circuit ID. There must
be as many sets of FROM TO CktID as indicated by NUMMONEL. (in-
put; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of monitored elements is miss-
ing.
IERR = 3
One branch label is missing.

---

## CNSELECTBRANCHBYBUSES

**Python syntax**: `ierr = cnselectbranchbybuses(nummonel, listml)`

Use this function to select branches by buses for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTBRANCHBYBUSES  NUMMONEL LISTML(1)..LISTML(NUMMONEL)
Python command syntax:
ierr = cnselectbranchbybuses(nummonel, listml)
Fortran command syntax:
CALL MAPI_CNSELBRABYBUSES(NUMMONEL, LISTML, IERR)
Where:
Integer NUMMONEL
(input; no default allowed).
Character*12 LISTML
Is a set of strings forming a list of buses. There must be as many bus-
es as indicated by NUMMONEL. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of monitored elements is miss-
ing.
IERR = 3
One of bus labels is missing.

---

## CNSELECTBRANCHBYIMPACT

**Python syntax**: `ierr = cnselectbranchbyimpact()`

Use this function to select branches by impact for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTBRANCHBYIMPACT
Python command syntax:
ierr = cnselectbranchbyimpact()
Fortran command syntax:
CALL MAPI_CNSELBRABYIMP(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNSELECTBRANCHBYTIES

**Python syntax**: `ierr = cnselectbranchbyties(listml)`

Use this function to select branches by ties for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTBRANCHBYTIES  LISTML
Python command syntax:
ierr = cnselectbranchbyties(listml)
Fortran command syntax:
CALL MAPI_CNSELBRABYTIES(LISTML, IERR)
Where:
Character*12 LISTML
Is a set of strings forming a list of ties. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The tie line labels are missing.

---

## CNSELECTBRANCHBYVIOL

**Python syntax**: `ierr = cnselectbranchbyviol(violmeth)`

Use this function to select branches by violation for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTBRANCHBYVIOL  VIOLMETH
Python command syntax:
ierr = cnselectbranchbyviol(violmeth)
Fortran command syntax:
CALL MAPI_CNSELBRABYVIOL(VIOLMETH, IERR)
Where:
Integer VIOLMETH
Indicates which violation method to use and can be one of the fol-
lowing entries: (input; no default allowed).
VIOLMETH = 1:
Violated in the pre-shift case
VIOLMETH = 2:
Violated/limiting after adjustment
VIOLMETH = 3:
Violated in the pre-shift case OR after adjust-
ment
VIOLMETH = 4:
Violated in the pre-shift case AND after ad-
justment
VIOLMETH = 5:
Violated/binding after, but not in the pre-
shiftcase
VIOLMETH = 6:
Violated in the pre-shift case, but not after
adjustments
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Chosen Violation Method is out of range
IERR = 3
The violation method number is missing.

---

## CNSELECTBRANCHBYZONES

**Python syntax**: `ierr = cnselectbranchbyzones(vlow, vhigh, nummonel, listml)`

Use this function to select branches by zones for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTBRANCHBYZONES  VLOW VHIGH NUMMONEL LISTML(1)..LISTML(NUMMONEL)
Python command syntax:
ierr = cnselectbranchbyzones(vlow, vhigh, nummonel, listml)
Fortran command syntax:
CALL MAPI_CNSELBRABYZONES(VLOW, VHIGH, NUMMONEL, LISTML, IERR)
Where:
Character*12 VLOW
Is the minimum voltage limit for selecting branches (input; no de-
fault allowed).
Character*12 VHIGH
Is the maximum voltage limit for selecting branches (input; no de-
fault allowed).
Integer NUMMONEL
(input; no default allowed).
Character*12 LISTML
Is a set of strings forming a list of zones. There must be as many
zones as indicated by NUMMONEL. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The minimum voltage limit for selecting
branches is missing.
IERR = 3
The maximum voltage limit for selecting
branches is missing.
IERR = 4
The number of monitored elements is miss-
ing.
IERR = 5
One of the zone labels is missing.

---

## CNSELECTFGATEBYALL

**Python syntax**: `ierr = cnselectfgatebyall()`

Use this function to select ALL flowgates for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTFGATEBYALL
Python command syntax:
ierr = cnselectfgatebyall()
Fortran command syntax:
CALL MAPI_CNSELFGBYALL(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNSELECTFGATEBYCONT

**Python syntax**: `ierr = cnselectfgatebycont()`

Use this function to select Contingenct Flowgates Only for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTFGATEBYCONT
Python command syntax:
ierr = cnselectfgatebycont()
Fortran command syntax:
CALL MAPI_CNSELFGBYCONT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNSELECTFGATEBYID

**Python syntax**: `ierr = cnselectfgatebyid(nummonel, listml)`

Use this function to select flowgates by flowgate ID for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTFGATEBYID  NUMMONEL LISTML(1)..LISTML(NUMMONEL)
Python command syntax:
ierr = cnselectfgatebyid(nummonel, listml)
Fortran command syntax:
CALL MAPI_CNSELFGBYID(NUMMONEL, LISTML, IERR)
Where:
Integer NUMMONEL
Is the number of flowgates to be included in LISTML (input; no de-
fault allowed).
Character*5 LISTML
Is a set of strings forming a list of flowgate ID's. There must be as
many flowgates as indicated by NUMMONEL. (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of flowgate IDs is missing.
IERR = 3
One of the flowgate IDs is missing.

---

## CNSELECTFGATEBYIMPACT

**Python syntax**: `ierr = cnselectfgatebyimpact()`

Use this function to select flowgates by impact for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTFGATEBYIMPACT
Python command syntax:
ierr = cnselectfgatebyimpact()
Fortran command syntax:
CALL MAPI_CNSELFGBYIMP(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNSELECTFGATEBYVIOL

**Python syntax**: `ierr = cnselectfgatebyviol(violmeth)`

Use this function to select flowgates by violation for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTFGATEBYVIOL  VIOLMETH
Python command syntax:
ierr = cnselectfgatebyviol(violmeth)
Fortran command syntax:
CALL MAPI_CNSELFGBYVIOL(VIOLMETH, IERR)
Where:
Integer VIOLMETH
Indicates which violation method to use and can be one of the fol-
lowing entries: (input; no default allowed).
VIOLMETH = 1:
Violated in the pre-shift case
VIOLMETH = 2:
Violated/limiting after adjustment
VIOLMETH = 3:
Violated in the pre-shift case OR after adjust-
ment
VIOLMETH = 4:
Violated in the pre-shift case AND after ad-
justment
VIOLMETH = 5:
Violated/binding after, but not in the pre-
shiftcase
VIOLMETH = 6:
Violated in the pre-shift case, but not after
adjustments
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Chosen Violation Method is out of range
IERR = 3
The number of violation methods is missing.

---

## CNSELECTINTERBYALL

**Python syntax**: `ierr = cnselectinterbyall()`

Use this function to select ALL interfaces for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTINTERBYALL
Python command syntax:
ierr = cnselectinterbyall()
Fortran command syntax:
CALL MAPI_CNSELINTBYALL(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNSELECTINTERBYIMPACT

**Python syntax**: `ierr = cnselectinterbyimpact()`

Use this function to select interfaces by impact for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTINTERBYIMPACT
Python command syntax:
ierr = cnselectinterbyimpact()
Fortran command syntax:
CALL MAPI_CNSELINTBYIMP(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNSELECTINTERBYNAME

**Python syntax**: `ierr = cnselectinterbyname(nummonel, listml)`

Use this function to select interfaces by interface name for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTINTERBYNAME  NUMMONEL LISTML(1)..LISTML(NUMMONEL)
Python command syntax:
ierr = cnselectinterbyname(nummonel, listml)
Fortran command syntax:
CALL MAPI_CNSELINTBYNAM(NUMMONEL, LISTML, IERR)
Where:
Integer NUMMONEL
Is the number of interfaces to be included in LISTML (input; no de-
fault allowed).
Character*12 LISTML
Is a set of strings forming a list of interface names. There must be as
many interfaces as indicated by NUMMONEL. (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of monitored interfaces is miss-
ing.
IERR = 3
One of the interface labels is missing.

---

## CNSELECTINTERBYNUMBER

**Python syntax**: `ierr = cnselectinterbynumber(nummonel, listml)`

Use this function to select interfaces by interface number for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTINTERBYNUMBER  NUMMONEL LISTML(1)..LISTML(NUMMONEL)
Python command syntax:
ierr = cnselectinterbynumber(nummonel, listml)
Fortran command syntax:
CALL MAPI_CNSELINTBYNUM(NUMMONEL, LISTML, IERR)
Where:
Integer NUMMONEL
Is the number of interfaces to be included in LISTML (input; no de-
fault allowed).
Character*5 LISTML
Is a set of strings forming a list of interface numbers. There must be
as many interfaces as indicated by NUMMONEL. (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of monitored interfaces is miss-
ing.
IERR = 3
One of interface labels is missing.

---

## CNSELECTINTERBYVIOL

**Python syntax**: `ierr = cnselectinterbyviol(violmeth)`

Use this function to select interfaces by violation for a constraints analysis.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTINTERBYVIOL  VIOLMETH
Python command syntax:
ierr = cnselectinterbyviol(violmeth)
Fortran command syntax:
CALL MAPI_CNSELINTBYVIOL(VIOLMETH, IERR)
Where:
Integer VIOLMETH
Isdicates which violation method to use and can be one of the follow-
ing entries: (input; no default allowed).
VIOLMETH = 1:
Violated in the pre-shift case
VIOLMETH = 2:
Violated/limiting after adjustment
VIOLMETH = 3:
Violated in the pre-shift case OR after adjust-
ment
VIOLMETH = 4:
Violated in the pre-shift case AND after ad-
justment
VIOLMETH = 5:
Violated/binding after, but not in the pre-
shiftcase
VIOLMETH = 6:
Violated in the pre-shift case, but not after
adjustments
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Chosen Violation Method is out of range
IERR = 3
The number of violation methods is missing.

---

## CNSELECTVOLTAGEBUSESBYVIOL

**Python syntax**: `ierr = cnselectvoltagebusesbyviol(violmeth)`

Use this function to select buses with monitored voltages by violation.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTVOLTAGEBUSESBYVIOL  VIOLMETH
Python command syntax:
ierr = cnselectvoltagebusesbyviol(violmeth)
Fortran command syntax:
CALL MAPI_CNSELVOLTBYVIOL(VIOLMETH, IERR)
Where:
Integer VIOLMETH
Indicates which violation method to use and can be one of the fol-
lowing entries: (input; no default allowed).
VIOLMETH = 1:
Violated in the pre-shift case
VIOLMETH = 2:
Violated/limiting after adjustment
VIOLMETH = 3:
Violated in the pre-shift case OR after adjust-
ment
VIOLMETH = 4:
Violated in the pre-shift case AND after ad-
justment
VIOLMETH = 5:
Violated/binding after, but not in the pre-
shiftcase
VIOLMETH = 6:
Violated in the pre-shift case, but not after
adjustments
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Chosen Violation Method is out of range
IERR = 3
The number of violation methods is missing.

---

## CNSELECTVOLTBUSBYALL

**Python syntax**: `ierr = cnselectvoltbusbyall()`

Use this function to select ALL buses with monitored voltages.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTVOLTBUSBYALL
Python command syntax:
ierr = cnselectvoltbusbyall()
Fortran command syntax:
CALL MAPI_CNSELVOLTBYALL(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNSELECTVOLTBUSBYAREAS

**Python syntax**: `ierr = cnselectvoltbusbyareas(vlow, vhigh, nummonel, listml)`

Use this function to select buses with monitored voltages by areas.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTVOLTBUSBYAREAS  VLOW VHIGH NUMMONEL
LISTML(1)..LISTML(NUMMONEL)
Python command syntax:
ierr = cnselectvoltbusbyareas(vlow, vhigh, nummonel, listml)
Fortran command syntax:
CALL MAPI_CNSELVOLTBYAREAS(VLOW, VHIGH, NUMMONEL, LISTML, IERR)
Where:
Character*12 VLOW
Is the minimum voltage limit for selecting buses (input; no default al-
lowed).
Character*12 VHIGH
Is the maximum voltage limit for selecting buses (input; no default
allowed).
Integer NUMMONEL
(input; no default allowed).
Character*12 LISTML
Is a set of strings forming a list of areas. There must be as many areas
as indicated by NUMMONEL. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The minimum voltage limit for selecting bus-
es is missing.
IERR = 3
The maximum voltage limit for selecting bus-
es is missing.
IERR = 4
The number of monitored elements is miss-
ing.
IERR = 5
One area label is missing.

---

## CNSELECTVOLTBUSBYBUSES

**Python syntax**: `ierr = cnselectvoltbusbybuses(nummonel, listml)`

Use this function to select buses with monitored voltages by bus number.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTVOLTBUSBYBUSES  NUMMONEL LISTML(1)..LISTML(NUMMONEL)
Python command syntax:
ierr = cnselectvoltbusbybuses(nummonel, listml)
Fortran command syntax:
CALL MAPI_CNSELVOLTBYBUSES(NUMMONEL, LISTML, IERR)
Where:
Integer NUMMONEL
(input; no default allowed).
Character*12 LISTML
Is a set of strings forming a list of voltage buses. There must be as
many voltage buses as indicated by NUMMONEL. (input; no default
allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of voltage buses is missing.
IERR = 3
One bus label is missing.

---

## CNSELECTVOLTBUSBYZONES

**Python syntax**: `ierr = cnselectvoltbusbyzones(vlow, vhigh, nummonel, listml)`

Use this function to select buses with monitored voltages by zones.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTVOLTBUSBYZONES  VLOW VHIGH NUMMONEL
LISTML(1)..LISTML(NUMMONEL)
Python command syntax:
ierr = cnselectvoltbusbyzones(vlow, vhigh, nummonel, listml)
Fortran command syntax:
CALL MAPI_CNSELVOLTBYZONES(VLOW, VHIGH, NUMMONEL, LISTML, IERR)
Where:
Character*12 VLOW
Is the minimum voltage limit for selecting buses (input; no default al-
lowed).
Character*12 VHIGH
Is the maximum voltage limit for selecting buses (input; no default
allowed).
Integer NUMMONEL
(input; no default allowed).
Character*12 LISTML
Is a set of strings forming a list of zones. There must be as many
zones as indicated by NUMMONEL. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The minimum voltage limit for selecting bus-
es is missing.
IERR = 3
The maximum voltage limit for selecting bus-
es is missing.
IERR = 4
The number of monitored elements is miss-
ing.
IERR = 5
One zone label is missing.

---

## CNSELECTVOLTBUSESBYDEVIATION

**Python syntax**: `ierr = cnselectvoltbusesbydeviation(vlow, vhigh)`

Use this function to select branches by deviation.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSELECTVOLTBUSESBYDEVIATION  VLOW VHIGH
Python command syntax:
ierr = cnselectvoltbusesbydeviation(vlow, vhigh)
Fortran command syntax:
CALL MAPI_CNSELVOLTBYDEV(VLOW, VHIGH, IERR)
Where:
Real VLOW
Is the minimum voltage limit for selecting buses (input; no default al-
lowed).
Real VHIGH
Is the maximum voltage limit for selecting buses (input; no default
allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
VLOW outside of acceptable limits
IERR = 3
VHIGH outside of acceptable limits
IERR = 4
The minimum voltage limit for selecting bus-
es is missing.
IERR = 5
The maximum voltage limit for selecting bus-
es is missing.

---

## CNSENSUBSELBRANCHES

**Python syntax**: `ierr = cnsensubselbranches()`

Use this function to display the subsystem sensitivities for the first selected branch.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSENSUBSELBRANCHES
Python command syntax:
ierr = cnsensubselbranches()
Fortran command syntax:
CALL MAPI_CNSENSSELBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNSENSUBSELFLOWGATES

**Python syntax**: `ierr = cnsensubselflowgates()`

Use this function to display the subsystem sensitivities for the first selected flowgate.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSENSUBSELFLOWGATES
Python command syntax:
ierr = cnsensubselflowgates()
Fortran command syntax:
CALL MAPI_CNSENSSELFG(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNSENSUBSELINTERFACES

**Python syntax**: `ierr = cnsensubselinterfaces()`

Use this function to display the subsystem sensitivities for the first selected interface.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSENSUBSELINTERFACES
Python command syntax:
ierr = cnsensubselinterfaces()
Fortran command syntax:
CALL MAPI_CNSENSSELINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNSTUDYSELBRANCHES

**Python syntax**: `ierr = cnstudyselbranches(subsfr, subsin)`

Use this function to generate a sensitivity analysis for study transfer on the selected branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSTUDYSELBRANCHES  SUBSFR SUBSIN
Python command syntax:
ierr = cnstudyselbranches(subsfr, subsin)
Fortran command syntax:
CALL MAPI_CNSTUDYSELBRA(SUBSFR, SUBSIN, IERR)
Where:
Character*32 SUBSFR
Is a string identifying FROM Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SUBSIN
Is a string identifying TO Subsystem Name to be used in the study
transfer. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid SubSystem Selected
IERR = 3
FROM SubSystem same as TO SubSystem
IERR = 4
The FROM Subsystem Name is missing.
IERR = 5
The TO Subsystem Name is missing.

---

## CNSTUDYSELFLOWGATES

**Python syntax**: `ierr = cnstudyselflowgates(subsfr, subsin)`

Use this function to generate a sensitivity analysis for study transfer on the selected flowgates.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSTUDYSELFLOWGATES  SUBSFR SUBSIN
Python command syntax:
ierr = cnstudyselflowgates(subsfr, subsin)
Fortran command syntax:
CALL MAPI_CNSTUDYSELFG(SUBSFR, SUBSIN, IERR)
Where:
Character*32 SUBSFR
Is a string identifying FROM Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SUBSIN
Is a string identifying TO Subsystem Name to be used in the study
transfer. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid SubSystem Selected
IERR = 3
FROM SubSystem same as TO SubSystem
IERR = 4
The FROM Subsystem Name is missing.
IERR = 5
The TO Subsystem Name is missing.

---

## CNSTUDYSELINTERFACES

**Python syntax**: `ierr = cnstudyselinterfaces(subsfr, subsin)`

Use this function to generate a sensitivity analysis for study transfer on the selected interfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSTUDYSELINTERFACES  SUBSFR SUBSIN
Python command syntax:
ierr = cnstudyselinterfaces(subsfr, subsin)
Fortran command syntax:
CALL MAPI_CNSTUDYSELINT(SUBSFR, SUBSIN, IERR)
Where:
Character*32 SUBSFR
Is a string identifying FROM Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SUBSIN
Is a string identifying TO Subsystem Name to be used in the study
transfer. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid SubSystem Selected
IERR = 3
FROM SubSystem same as TO SubSystem
IERR = 4
The FROM Subsystem Name is missing.
IERR = 5
The TO Subsystem Name is missing.

---

## CNSUBSELBRANCHES

**Python syntax**: `ierr = cnsubselbranches(subs)`

Use this function to report on the subsystem branch factors for the selected branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSUBSELBRANCHES  SUBS
Python command syntax:
ierr = cnsubselbranches(subs)
Fortran command syntax:
CALL MAPI_CNSUBSELBRA(SUBS, IERR)
Where:
Character*32 SUBS
Is a string identifying the Subsystem Name for which to report the
branch factors. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid SubSystem Selected
IERR = 3
The Subsystem Name is missing.

---

## CNSUBSELFLOWGATES

**Python syntax**: `ierr = cnsubselflowgates(subs)`

Use this function to report on the subsystem branch factors for the selected flowgates.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSUBSELFLOWGATES  SUBS
Python command syntax:
ierr = cnsubselflowgates(subs)
Fortran command syntax:
CALL MAPI_CNSUBSELFG(SUBS, IERR)
Where:
Character*32 SUBS
Is a string identifying the Subsystem Name for which to report the
flowgate factors. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid SubSystem Selected
IERR = 3
The Subsystem Name is missing.

---

## CNSUBSELINTERFACES

**Python syntax**: `ierr = cnsubselinterfaces(subs)`

Use this function to report on the subsystem branch factors for the selected interfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSUBSELINTERFACES  SUBS
Python command syntax:
ierr = cnsubselinterfaces(subs)
Fortran command syntax:
CALL MAPI_CNSUBSELINT(SUBS, IERR)
Where:
Character*32 SUBS
Is a string identifying the Subsystem Name for which to report the in-
terface factors. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid SubSystem Selected
IERR = 3
The Subsystem Name is missing.

---

## CNSUMMARYVIOLATIONS

**Python syntax**: `ierr = cnsummaryviolations()`

Use this function to report a summary of violations.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNSUMMARYVIOLATIONS
Python command syntax:
ierr = cnsummaryviolations()
Fortran command syntax:
CALL MAPI_CNLPINFOSUM(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNTRANSACTSELBRANCHES

**Python syntax**: `ierr = cntransactselbranches(numtrans, listtr)`

Use this function to display the transactions impact on the selected branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNTRANSACTSELBRANCHES  NUMTRANS LISTTR(1)..LISTTR(NUMTRANS)
Python command syntax:
ierr = cntransactselbranches(numtrans, listtr)
Fortran command syntax:
CALL MAPI_CNTRANSELBRA(NUMTRANS, LISTTR, IERR)
Where:
Integer NUMTRANS
Is the number of transactions (input; no default allowed).
Character*32 LISTTR (2*NUM-
TRANS)
Is a set of strings forming a list of transactions. Each transaction con-
sists of a FROM Subsystem Name followed by a TO Subsystem Name.
There must be as many sets of FROM and TO subsystem names as in-
dicated by NUMTRANS. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of transactions is missing.
IERR = 3
One transaction label is missing.

---

## CNTRANSACTSELFLOWGATES

**Python syntax**: `ierr = cntransactselflowgates(numtrans, listtr)`

Use this function to display the transactions impact on the selected flowgates.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNTRANSACTSELFLOWGATES  NUMTRANS LISTTR(1)..LISTTR(NUMTRANS)
Python command syntax:
ierr = cntransactselflowgates(numtrans, listtr)
Fortran command syntax:
CALL MAPI_CNTRANSELFG(NUMTRANS, LISTTR, IERR)
Where:
Integer NUMTRANS
Is the number of transactions to be included in LISTTR (input; no de-
fault allowed).
Character*32 LISTTR (2*NUM-
TRANS)
Is a set of strings forming a list of transactions. Each transaction con-
sists of a FROM Subsystem Name followed by a TO Subsystem Name.
There must be as many sets of FROM and TO subsystem names as in-
dicated by NUMTRANS. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of transactions is missing.
IERR = 3
One transaction label is missing.

---

## CNTRANSACTSELINTERFACES

**Python syntax**: `ierr = cntransactselinterfaces(numtrans, listtr)`

Use this function to display the transactions impact on the selected interfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNTRANSACTSELINTERFACES  NUMTRANS LISTTR(1)..LISTTR(NUMTRANS)
Python command syntax:
ierr = cntransactselinterfaces(numtrans, listtr)
Fortran command syntax:
CALL MAPI_CNTRANSELINT(NUMTRANS, LISTTR, IERR)
Where:
Integer NUMTRANS
(input; no default allowed).
Character*32 LISTTR (2*NUM-
TRANS)
Is a set of strings forming a list of transactions. Each transaction con-
sists of a FROM Subsystem Name followed by a TO Subsystem Name.
There must be as many sets of FROM and TO subsystem names as in-
dicated by NUMTRANS. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of transactions is missing.
IERR = 3
One transaction label is missing.

---

## CNVARSELBRANCHES

**Python syntax**: `ierr = cnvarselbranches()`

Use this function to display the variations report for the selected branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNVARSELBRANCHES
Python command syntax:
ierr = cnvarselbranches()
Fortran command syntax:
CALL MAPI_CNVARSELBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNVARSELINTERFACES

**Python syntax**: `ierr = cnvarselinterfaces()`

Use this function to display the variations report for the selected interfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNVARSELINTERFACES
Python command syntax:
ierr = cnvarselinterfaces()
Fortran command syntax:
CALL MAPI_CNVARSELINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNVARSELVOLTAGEBUSES

**Python syntax**: `ierr = cnvarselvoltagebuses()`

Use this function to display the variations report for the selected voltage buses.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNVARSELVOLTAGEBUSES
Python command syntax:
ierr = cnvarselvoltagebuses()
Fortran command syntax:
CALL MAPI_CNVARSELVOLT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNVIOLSELBRANCHES

**Python syntax**: `ierr = cnviolselbranches()`

Use this function to generate a violations report for selected branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNVIOLSELBRANCHES
Python command syntax:
ierr = cnviolselbranches()
Fortran command syntax:
CALL MAPI_CNVIOLSELBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNVIOLSELFLOWGATES

**Python syntax**: `ierr = cnviolselflowgates()`

Use this function to generate a violations report for the selected flowgates.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNVIOLSELFLOWGATES
Python command syntax:
ierr = cnviolselflowgates()
Fortran command syntax:
CALL MAPI_CNVIOLSELFG(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNVIOLSELINTERFACES

**Python syntax**: `ierr = cnviolselinterfaces()`

Use this function to generate a violations report for the selected interfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNVIOLSELINTERFACES
Python command syntax:
ierr = cnviolselinterfaces()
Fortran command syntax:
CALL MAPI_CNVIOLSELINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## CNVIOLSELVOLTAGEBUSES

**Python syntax**: `ierr = cnviolselvoltagebuses()`

Use this function to generate a violations report for the selected buses with monitored voltages.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_CNVIOLSELVOLTAGEBUSES
Python command syntax:
ierr = cnviolselvoltagebuses()
Fortran command syntax:
CALL MAPI_CNVIOLSELVOLT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## COMPAREFCITC

**Python syntax**: `ierr = comparefcitc(mnfile, cnfile)`

Use this function to compare two FCITC reports.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_COMPAREFCITC  MNFILE CNFILE
Python command syntax:
ierr = comparefcitc(mnfile, cnfile)
Fortran command syntax:
CALL MAPI_COMPAREFCITC(MNFILE, CNFILE, IERR)
Where:
Character*260 MNFILE
(input; no default allowed).
Character*260 CNFILE
(input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
File 1 - FCITC file missing, invalid name or no
access
IERR = 3
File 2 - FCITC file missing, invalid name or no
access

---

## CONSTRDEFS

**Python syntax**: `ierr = constrdefs(options, values)`

Use this function to enter a set of default MUST Options for later use in Transfer Analysis calculations
This API routine was first introduced in release 35.3.0.
Batch command syntax:
BAT_CONSTRDEFS  OPTIONS(1)..OPTIONS(7) VALUES(1)..VALUES(3)
Python command syntax:
ierr = constrdefs(options, values)
Fortran command syntax:
CALL MAPI_CONSTRDEFS(OPTIONS, VALUES, IERR)
Where:
Integer OPTIONS (7)
array of 7 elements specifying calculation options(input).
OPTIONS(1)
Base Case Rating (Select Rating 1-12) (1 by
default)
OPTIONS(1) > n
Rating ID
OPTIONS(2)
Contingency Case Rating (Select Rating 1-12)
(2 by default)
OPTIONS(2) > n
Rating ID
OPTIONS(3)
Base Case Load Flow (4 by default)
OPTIONS(3) = 0
DC
OPTIONS(3) = 1
AC Newton
OPTIONS(3) = 2
AC Decoupled
OPTIONS(3) = 3
EMS
OPTIONS(3) = 4
Do not solve AC
OPTIONS(3) = 5
PSS/E Presolved
OPTIONS(4)
Convert branch ratings to estimated MW rat-
ings (0 by default)
OPTIONS(4) = 0
no
OPTIONS(4) = 1
yes
OPTIONS(5)
Contingency ID Reporting (3 by default)
OPTIONS(5) = 1
labels
OPTIONS(5) = 2
events
OPTIONS(5) = 3
both
OPTIONS(6)
Maximum Number of Contingencies to
process (900000 by default)
OPTIONS(6) > n
Number of Contingencies
OPTIONS(7)
Line Rating Unit for AC Applications (0 by de-
fault)
OPTIONS(7) = 0
Current expressed as MVA
OPTIONS(7) = 1
MVA
Real VALUES (3)
array of 3 elements specifying reporting parameters(input).
VALUES(1)
AC MW Mismatch Tolerance (10.0 by default)
VALUES(2)
Base Case Percent of Rating (branches only)
(100.0 by default)
VALUES(3)
Contingency Case Percent of Rating (branch-
es only) (100.0 by default)
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Integer option value is missing
IERR = 3
Float option value is missing

---

## DCCONTBYCONT

**Python syntax**: `ierr = dccontbycont(sel, selopt1, selopt2, rpttype, options, num)`

Use this function to generate a DC contingency report by contingency options
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_DCCONTBYCONT SEL SELOPT1 SELOPT2 RPTTYPE OPTIONS(1)..OPTIONS(4)
NUM(1)..NUM(2)
Python command syntax:
ierr = dccontbycont(sel, selopt1, selopt2, rpttype, options, num)
Fortran command syntax:
CALL MAPI_DCCONTBYCONT(SEL, SELOPT1, SELOPT2, RPTTYPE, OPTIONS, NUM, IERR)
Where:
Integer SEL
Indicate how to filter the contingencies for this report (input; no de-
fault allowed).
'1'
Report contingencies by Category
'2'
Report contingencies by Range
'3'
Report contingencies below severity index
'4'
Report contingencies above severity index
Integer SELOPT1
Option used in conjunction with SEL when SEL=(1 or 2) to specify fil-
ter criteria (input; no default allowed).
SELOPT1 = n
If SEL = 2 (by Range) then n = lower contin-
gency number in desired range. If SEL = 1 (by
Category) then enter one of the following:
SELOPT1 = 1
Show ALL contingencies
SELOPT1 = 2
Show contingencies with Violations
SELOPT1 = 3
Show contingencies without Violations
SELOPT1 = 4
Show ACTIVE contingencies
SELOPT1 = 5
Show EXCLUDED contingencies
SELOPT1 = 6
Show DISABLED contingencies
SELOPT1 = 7
Show SINGLE BRANCH contingencies
SELOPT1 = 8
Show COMPLEX contingencies
SELOPT1 = 9
Show contingencies with Islands
SELOPT1 = 10
Show IMBALANCED contingencies
SELOPT1 = 11
Show contingencies with Generation
SELOPT1 = 12
Show contingencies with Load
Integer SELOPT2
Only used if SEL = 2 (by Range) (input).
SELOPT2 = n
Upper contingency number in desired range
Integer RPTTYPE
Type of contingency report (input; no default allowed).
'1'
Selected Contingencies with Violations
'2'
Summary List of Selected Contingencies
'3'
Details for Selected Contingencies
Integer OPTIONS (4)
array of 4 elements specifying report options(input).
OPTIONS(1)
Report loading above cutoff (0 by default)
OPTIONS(1) = 0
No
OPTIONS(1) = 1
Yes
OPTIONS(2)
Include Contingent Events (0 by default)
OPTIONS(2) = 0
No
OPTIONS(2) = 1
Yes
OPTIONS(3)
Include Islands Report (0 by default)
OPTIONS(3) = 0
No
OPTIONS(3) = 1
Yes
OPTIONS(4)
Include Dispatch Data (0 by default)
OPTIONS(4) = 0
No
OPTIONS(4) = 1
Yes
Real NUM (2)
array of 2 elements specifying criteria to be used in conjunction with
SEL and OPTIONS (input).
NUM(1)
Used with SEL=3 or 4 (by Severity Index) (0
by default)
NUM(1) = x
x = Severity index for selected contingencies
NUM(2)
Used with OPTIONS(1) = 1 (Report loading
above cutoff) (0 by default)
NUM(2) = y
y = Cutoff (%) for reporting loading
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Entry is missing or invalid

---

## DCCONTBYMONEL

**Python syntax**: `ierr = dccontbymonel(sel, selopt1, selopt2, monels, rpttype, num)`

Use this function to generate a DC contingency report by monitored elements
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_DCCONTBYMONEL SEL SELOPT1 SELOPT2 MONELS RPTTYPE NUM(1)..NUM(2)
Python command syntax:
ierr = dccontbymonel(sel, selopt1, selopt2, monels, rpttype, num)
Fortran command syntax:
CALL MAPI_DCCONTBYMONEL(SEL, SELOPT1, SELOPT2, MONELS, RPTTYPE, NUM, IERR)
Where:
Integer SEL
Indicate how to filter the contingencies for this report (input; no de-
fault allowed).
'1'
Report contingencies by Category
'2'
Report contingencies by Range
'3'
Report contingencies below severity index
'4'
Report contingencies above severity index
Integer SELOPT1
Option used in conjunction with SEL when SEL=(1 or 2) to specify fil-
ter criteria (input; no default allowed).
SELOPT1 = n
If SEL = 2 (by Range) then n = lower contin-
gency number in desired range. If SEL = 1 (by
Category) then enter one of the following:
SELOPT1 = 1
Show ALL contingencies
SELOPT1 = 2
Show contingencies with Violations
SELOPT1 = 3
Show contingencies without Violations
SELOPT1 = 4
Show ACTIVE contingencies
SELOPT1 = 5
Show EXCLUDED contingencies
SELOPT1 = 6
Show DISABLED contingencies
SELOPT1 = 7
Show SINGLE BRANCH contingencies
SELOPT1 = 8
Show COMPLEX contingencies
SELOPT1 = 9
Show contingencies with Islands
SELOPT1 = 10
Show IMBALANCED contingencies
SELOPT1 = 11
Show contingencies with Generation
SELOPT1 = 12
Show contingencies with Load
Integer SELOPT2
Only used if SEL = 2 (by Range) (input).
SELOPT2 = n
Upper contingency number in desired range
Integer MONELS
Monitored elements for report (input; no default allowed).
'1'
Branches
'2'
Interfaces
'3'
Flowgates
Integer RPTTYPE
Type of contingency report (input; no default allowed).
'1'
List of Monitored Elements
'2'
List of Violations above Cutoff
'3'
Summary of Frequency of Violations
Real NUM (2)
array of 2 elements specifying criteria to be used in conjunction with
SEL and RPTTYPE (input).
NUM(1)
Used with SEL=3 or 4 (by Severity Index) (0
by default)
NUM(1) = x
x = Severity index for selected contingencies
NUM(2)
Used with RPTTYPE = 2 (Violations above cut-
off) (0 by default)
NUM(2) = y
y = Cutoff (%) for reporting loading
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Entry is missing or invalid

---

## DCSOLVE

**Python syntax**: `ierr = dcsolve()`

Use this function to solve the DC load flow .
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_DCSOLVE
Python command syntax:
ierr = dcsolve()
Fortran command syntax:
CALL MAPI_DCSOLVE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Initialization error

---

## DCTRANSFERLIMITSTUDY

**Python syntax**: `ierr = dctransferlimitstudy(dflag, sys1, sys2, transfer)`

Use this function to execute a DC Study Transfer.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_DCTRANSFERLIMITSTUDY  DFLAG SYS1 SYS2 TRANSFER
Python command syntax:
ierr = dctransferlimitstudy(dflag, sys1, sys2, transfer)
Fortran command syntax:
CALL MAPI_DCTRANSFERLIMITSTUDY(DFLAG, SYS1, SYS2, TRANSFER, IERR)
Where:
Integer DFLAG
This argument is not used and kept only for backward compatibility.
(input).
Character*32 SYS1
Is a string identifying From Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SYS2
Is a string identifying To Subsystem Name to be used in the study
transfer. (input; no default allowed).
Real TRANSFER
Is the MW Transfer Level for this Study Transfer (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Subsystem(s) missing
IERR = 3
No transfer value
IERR = 4
Subsystem(s) not valid
IERR = 5
Sending subsystem already selected

---

## DETAILSELCONTINGENCIES

**Python syntax**: `ierr = detailselcontingencies()`

Use this function to display details of the selected contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_DETAILSELCONTINGENCIES
Python command syntax:
ierr = detailselcontingencies()
Fortran command syntax:
CALL MAPI_DETLSELCONTS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## DETAILSELCONTINGENCIESSP

**Python syntax**: `ierr = detailselcontingenciessp(cviol, cevents, cisland, cdispatch)`

Use this function to display details report on the selected contingencies using the Selected Parameters
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_DETAILSELCONTINGENCIESSP  CVIOL CEVENTS CISLAND CDISPATCH
Python command syntax:
ierr = detailselcontingenciessp(cviol, cevents, cisland, cdispatch)
Fortran command syntax:
CALL MAPI_DETLSELCONTSSP(CVIOL, CEVENTS, CISLAND, CDISPATCH, IERR)
Where:
Integer CVIOL
Report violation details (0-no report,1 - report) (input; no default al-
lowed).
Integer CEVENTS
Report details on contingency events (0-no report,1 - report) (input;
no default allowed).
Integer CISLAND
Report islands details (0-no report,1 - report) (input; no default al-
lowed).
Integer CDISPATCH
Report details on dispatch events (0-no report,1 - report) (input; no
default allowed).
integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Report violation details is missing.
IERR = 3
Report contingency events details is missing.
IERR = 4
Report islands details is missing.
IERR = 5
Report dispatch event details is missing.

---

## DIRECT

**Python syntax**: `ierr = direct(dflag, marg, filarg)`

Use this function to capture the terminal output to a file. Also use this function to terminate capturing the
terminal output. pss must module generally writes all reports to the terminal. This function is used to redi-
rect the reports to the specified file.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_DIRECT  DFLAG MARG FILARG
Python command syntax:
ierr = direct(dflag, marg, filarg)
Fortran command syntax:
CALL MAPI_DIRECT(DFLAG, MARG, FILARG, IERR)
Where:
Integer DFLAG
This argument is not used and kept only for backward compatibility.
(input).
Character*1 MARG
Is a one character string denoting the destination of the terminal out-
put. Acceptable entries are: (input; no default allowed).
MARG = T
send output to terminal (also used to termi-
nate writing to the file)
MARG = F
send output to the specified file
MARG = X
append output to the specified file
Character*260 FILARG
Is a string identifying the full pathname of the file to which the termi-
nal output will be written. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
FILARG missing, invalid file name, or no ac-
cess
IERR = 3
Invalid file specification
IERR = 4
MARG invalid specification

---

## EXCLUDESELECTEDCONTS

**Python syntax**: `ierr = excludeselectedconts()`

Use this function to exclude the selected contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_EXCLUDESELECTEDCONTS
Python command syntax:
ierr = excludeselectedconts()
Fortran command syntax:
CALL MAPI_EXCSELCONTS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## EXECUTEACCONT

**Python syntax**: `ierr = executeaccont()`

Use this function to run the AC contingency analysis load flow.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_EXECUTEACCONT
Python command syntax:
ierr = executeaccont()
Fortran command syntax:
CALL MAPI_ACCEXE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Could not complete ACCONT Analysis

---

## EXITACTIVITYACCONT

**Python syntax**: `ierr = exitactivityaccont()`

Use this function to terminate the ACCONT Activities. This function frees up the memory allocations that
were required to perform the ACCONT analyses listed below. Analyses for which this function should be
run upon completion: Execution (running) of the AC contingency analysis load flow; Reading or Saving the
AC contingency analysis file (.acc); AC Constraints analyses by branches, interfaces, flowgates or voltages;
AC Contingency analyses by contingencies
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_EXITACTIVITYACCONT
Python command syntax:
ierr = exitactivityaccont()
Fortran command syntax:
CALL MAPI_POSTACCONTANAL(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
ACCONT Analysis has not been initialized

---

## EXITACTIVITYMUST

**Python syntax**: `ierr = exitactivitymust(exitc)`

Use this function to terminate the pss must module Activities. This function frees up the memory alloca-
tions that were required to perform the pss must module analyses listed below.
Analyses for which this function should be run upon completion:
- DC Constraints analyses by branches, interfaces or flowgates
- DC Contingency analyses by contingencies
- DC Transfer analyses
- AC Transfer limit analysis
- Transfer versus transfer sensitivities
- Generator sensitivites on study transfer
- Transaction impact analysis
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_EXITACTIVITYMUST  EXITC
Python command syntax:
ierr = exitactivitymust(exitc)
Fortran command syntax:
CALL MAPI_POSTMUSTANAL(EXITC, IERR)
Where:
Integer EXITC
Is Exit Code. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The Exit Code is missing.

---

## FCITC2LINE

**Python syntax**: `ierr = fcitc2line(maxrep)`

Use this function to generate a 2 LINE multiple fcitc report.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_FCITC2LINE  MAXREP
Python command syntax:
ierr = fcitc2line(maxrep)
Fortran command syntax:
CALL MAPI_FCITC2LIN(MAXREP, IERR)
Where:
Integer MAXREP
Maximum Number of Violations to Report (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer is not defined
IERR = 3
Maximum Number of Violations to Report is
missing.

---

## FCITCAC

**Python syntax**: `ierr = fcitcac(maxrep)`

Use this function to generate an AC multiple fcitc report.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_FCITCAC  MAXREP
Python command syntax:
ierr = fcitcac(maxrep)
Fortran command syntax:
CALL MAPI_FCITCAC(MAXREP, IERR)
Where:
Integer MAXREP
Maximum Number of Violations to Report (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Maximum Number of Violations to Report is
missing.

---

## FCITCACMULT

**Python syntax**: `ierr = fcitcacmult(nviol,nstutra,stutralist)`

This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_FCITCACMULT  NVIOL NSTUTRA STUTRALIST
Python command syntax:
ierr = fcitcacmult(nviol,nstutra,stutralist)
Fortran command syntax:
CALL MAPI_FCITCACMULT(NVIOL, NSTUTRA, STUTRALIST, IERR)
Where:
Integer NVIOL
(input; no default allowed).
Integer NSTUTRA
(input; no default allowed).
Character*32 STUTRALIST (3*NS-
TUTRA)
(input; no default allowed).
Integer IERR
error code (output).

---

## FCITCACSINGLE

**Python syntax**: `ierr = fcitcacmultiple(maxrep)`

This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_FCITCACSINGLE  MAXREP
Python command syntax:
ierr = fcitcacmultiple(maxrep)
Fortran command syntax:
CALL MAPI_FCITCACSINGLE(MAXREP, IERR)
Where:
Integer MAXREP
Maximum Number of Violations to Report (input; no default al-
lowed).
Integer IERR
error code (output).

---

## FCITCBASE

**Python syntax**: `ierr = fcitcbase(maxrep)`

Use this function to generate a BASE multiple fcitc report.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_FCITCBASE  MAXREP
Python command syntax:
ierr = fcitcbase(maxrep)
Fortran command syntax:
CALL MAPI_FCITCBASE(MAXREP, IERR)
Where:
Integer MAXREP
Maximum Number of Violations to Report (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer is not defined
IERR = 3
Maximum Number of Violations to Report is
missing.

---

## FCITCBASEMULT

**Python syntax**: `ierr = fcitcbasemult(maxrep,nstutra,stutralist)`

This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MAPI_FCITCBASEMULT   MAXREP NSTUTRA STUTRALIST
Python command syntax:
ierr = fcitcbasemult(maxrep,nstutra,stutralist)
Fortran command syntax:
CALL MAPI_FCITCBASEMULT(MAXREP, NSTUTRA, STUTRALIST, IERR)
Where:
Integer MAXREP
Maximum Number of Violations to Report (input; no default al-
lowed).
Integer NSTUTRA
(input; no default allowed).
Character*32 STUTRALIST (3*NS-
TUTRA)
(input; no default allowed).
Integer IERR
error code (output).

---

## FCITCBASESINGLE

**Python syntax**: `ierr = fcitcbasesingle(maxrep)`

This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_FCITCBASESINGLE   MAXREP
Python command syntax:
ierr = fcitcbasesingle(maxrep)
Fortran command syntax:
CALL MAPI_FCITCBASESINGLE(MAXREP, IERR)
Where:
Integer MAXREP
Maximum Number of Violations to Report (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer is not defined
IERR = 3
Maximum Number of Violations to Report is
missing.

---

## FCITCMULT

**Python syntax**: `ierr = fcitcmult(nviol,nstutra,stutralist)`

This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_FCITCMULT  NVIOL NSTUTRA STUTRALIST
Python command syntax:
ierr = fcitcmult(nviol,nstutra,stutralist)
Fortran command syntax:
CALL MAPI_FCITCMULT(NVIOL, NSTUTRA, STUTRALIST, IERR)
Where:
Integer NVIOL
(input).
Integer NSTUTRA
(input).
Character*32 STUTRALIST (3*NS-
TUTRA)
(input; no default allowed).
Integer IERR
error code (output).

---

## FCITCSINGLE

**Python syntax**: `ierr = fcitcsingle(maxrep)`

This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_FCITCSINGLE   MAXREP
Python command syntax:
ierr = fcitcsingle(maxrep)
Fortran command syntax:
CALL MAPI_FCITCSINGLE(MAXREP, IERR)
Where:
Integer MAXREP
Maximum Number of Violations to Report (input; no default al-
lowed).
Integer IERR
error code (output).

---

## FCITCSUBS

**Python syntax**: `ierr = fcitcsubs(subsfrom, substo,mwlev)`

This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_FCITCSUBS  SUBSFROM SUBSTO MWLEV
Python command syntax:
ierr = fcitcsubs(subsfrom, substo,mwlev)
Fortran command syntax:
CALL MAPI_FCITCSUBS(SUBSFROM, SUBSTO, MWLEV, IERR)
Where:
Character*32 SUBSFROM
Is a string identifying the name of the subsystem From list (input; no
default allowed).
Character*32 SUBSTO
Is a string identifying the name of the subsystem To list (input; no de-
fault allowed).
Real MWLEV
The MW transfer level (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Subsystem not found
IERR = 3
The subsystem label is missing.
IERR = 4
The MW transfer level is missing.

---

## FCITCTLTG

**Python syntax**: `ierr = fcitctltg(maxrep)`

Use this function to generate a TLTG multiple fcitc report.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_FCITCTLTG  MAXREP
Python command syntax:
ierr = fcitctltg(maxrep)
Fortran command syntax:
CALL MAPI_FCITCTLTG(MAXREP, IERR)
Where:
Integer MAXREP
Maximum Number of Violations to Report (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer is not defined
IERR = 3
The Maximum Number of Violations to Re-
port is missing.

---

## FCITCWIDE

**Python syntax**: `ierr = fcitcwide(maxrep)`

Use this function to generate a WIDE multiple fcitc report.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_FCITCWIDE  MAXREP
Python command syntax:
ierr = fcitcwide(maxrep)
Fortran command syntax:
CALL MAPI_FCITCWIDE(MAXREP, IERR)
Where:
Integer MAXREP
Maximum Number of Violations to Report (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer is not defined
IERR = 3
The Maximum Number of Violations to Re-
port is missing.

---

## FLOWGATESENSITIVITY

**Python syntax**: `ierr = flowgatesensitivity(nummonel, listml, options, refsys,`

Use this function to generate the monitored elements sensitivities for specified flowgates
This API routine was first introduced in release 35.3.0.
Batch command syntax:
BAT_FLOWGATESENSITIVITY NUMMONEL LISTML OPTIONS(1)..OPTIONS(4) REFSYS
IMPACTCUTOFF EXPSYS IMPSYS NUMTRANS LISTTRANS
Python command syntax:
ierr = flowgatesensitivity(nummonel, listml, options, refsys,
impactcutoff, expsys, impsys, numtrans, listtrans)
Fortran command syntax:
CALL MAPI_FGSENS(NUMMONEL, LISTML, OPTIONS, REFSYS, IMPACTCUTOFF, EXPSYS,
IMPSYS, NUMTRANS, LISTTRANS, IERR)
Where:
Integer NUMMONEL
How many monitored elements to consider. (input; no default al-
lowed).
Character*5 LISTML (NUMMONEL) Is a set of strings forming a list of flowgate IDs. There must be as
many flowgates as indicated by NUMMONEL. (input; no default al-
lowed).
Integer OPTIONS (4)
array of 4 elements specifying calculation options(input).
OPTIONS(1)
Sensitivity Report to: (1 by default)
OPTIONS(1) = 1
Reference Subsystem
OPTIONS(1) = 2
Factors for Impact Cutoff
OPTIONS(1) = 3
Subsystem Participating Buses
OPTIONS(1) = 4
Transactions
OPTIONS(2)
Contingency for impact/sensitivity reports (0
by default)
OPTIONS(2) = 0
Base Case
OPTIONS(2) = x
x = Contingency number
OPTIONS(3)
Reference subsystem config for sensitivity
analysis (1 by default)
OPTIONS(3) = 1
Importing
OPTIONS(3) = 2
Exporting
OPTIONS(4)
Transactions to consider (1 by default)
OPTIONS(4) = 1
All possible transactions
OPTIONS(4) = 2
Only selected transactions
Character*32 REFSYS
Is a string identifying the Reference Subsystem Name - to be used
with Report 1 of OPTION(1). Enter -1 for Swing Bus. (input; blank by
default).
Real IMPACTCUTOFF
Impact CutOff Value - to be used with Report 2 of OPTION(1) (input;
0 by default).
Character*32 EXPSYS
Is a string identifying the Exporting Subsystem Name - to be used
with Report 3 of OPTION(1) (input; blank by default).
Character*32 IMPSYS
Is a string identifying the Importing Subsystem Name - to be used
with Report 3 of OPTION(1) (input; blank by default).
Integer NUMTRANS
How many transactions in LISTTRANS - to be used with Report 4 of
OPTION(1). (input; no default allowed).
Character*32 LISTTRANS (2*NUM-
TRANS)
Is a set of strings forming a list of subsystem names representing
transactions with each transaction being made up of a FROM subsys-
tem and a TO subsystem. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Entry is missing or invalid

---

## FORGETSTUDYTRANSFER

**Python syntax**: `ierr = forgetstudytransfer()`

Use this function to remove the current Study Transfer from memory.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_FORGETSTUDYTRANSFER
Python command syntax:
ierr = forgetstudytransfer()
Fortran command syntax:
CALL MAPI_FORGETST(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## GENDETAILS

**Python syntax**: `ierr = gendetails(subs, mwlev)`

Use this function to list the details for a specific subsystem.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_GENDETAILS  SUBS MWLEV
Python command syntax:
ierr = gendetails(subs, mwlev)
Fortran command syntax:
CALL MAPI_GENDET(SUBS, MWLEV, IERR)
Where:
Character*32 SUBS
Is a string identifying the name of the subsystem to list (input; no de-
fault allowed).
Real MWLEV
The MW transfer level (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Subsystem not found
IERR = 3
The subsystem label is missing.
IERR = 4
The MW transfer level is missing.

---

## GENERATIONSENSITIVITY

**Python syntax**: `ierr = generationsensitivity(sys1, sys2, transfer, options, cutoffind,`

Use this function to calculate the generator sensitivites for a given study transfer
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_GENERATIONSENSITIVITY SYS1 SYS2 TRANSFER OPTIONS(1)..OPTIONS(4)
CUTOFFIND CUTOFFST
Python command syntax:
ierr = generationsensitivity(sys1, sys2, transfer, options, cutoffind,
cutoffst)
Fortran command syntax:
CALL MAPI_SUMGENSENS(SYS1, SYS2, TRANSFER, OPTIONS, CUTOFFIND, CUTOFFST,
IERR)
Where:
Character*32 SYS1
Is a string identifying From Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SYS2
Is a string identifying To Subsystem Name to be used in the study
transfer. (input; no default allowed).
Real TRANSFER
Is the MW Transfer Level for this Study Transfer (input; no default al-
lowed).
Integer OPTIONS (4)
array of 4 elements specifying calculation options(input).
OPTIONS(1)
Type of Report: (1 by default)
OPTIONS(1) = 1
Summary Report
OPTIONS(1) = 2
Detailed Report
OPTIONS(1) = 3
Both summary and detailed reports
OPTIONS(2)
Number of worst scenarios to report (0 by
default)
OPTIONS(2) = x
How many
OPTIONS(3)
Transfer to use for Sensitivity Analysis: (1 by
default)
OPTIONS(3) = 1
Transfer TO
OPTIONS(3) = 2
Transfer FROM
OPTIONS(4)
Report participating generators NOT adjusted
by worst dispatch (1 by default)
OPTIONS(4) = 1
No
OPTIONS(4) = 2
Yes
Real CUTOFFIND
Minimum factor cutoff for individual (input; no default allowed).
Real CUTOFFST
Minimum factor cutoff for study transfer (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer not defined
IERR = 3
Max Power Transfer outside of limits
IERR = 4
Illegal Transfer Step
IERR = 5
No Subsystems Selected
IERR = 6
Specified Subsystem not found
IERR = 7
The maximum power transfer is missing.
IERR = 8
The increment of power transfer is missing.
IERR = 9
The number of subsystems is missing.
IERR = 10
One label is missing.

---

## GENSENDETAIL

**Python syntax**: `ierr = gensendetail()`

Use this function to generate a detailed report for generator sensitivites on the current study transfer.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_GENSENDETAIL
Python command syntax:
ierr = gensendetail()
Fortran command syntax:
CALL MAPI_GENSENDET(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer Not Defined

---

## GENSENSUMMARY

**Python syntax**: `ierr = gensensummary()`

Use this function to generate a summary table for generator sensitivites on the current study transfer.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_GENSENSUMMARY
Python command syntax:
ierr = gensensummary()
Fortran command syntax:
CALL MAPI_GENSENSUM(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer Not Defined

---

## ILFDEFAULTS

**Python syntax**: `ierr = ilfdefaults(options, values)`

Use this function to enter a set of default Initial Line Flow options for later use in an AC load flow solution
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_ILFDEFAULTS  OPTSI(1)..OPTS(10) VALUES(1)..VALUES(3)
Python command syntax:
ierr = ilfdefaults(options, values)
Fortran command syntax:
CALL MAPI_ILFDEFAULTS(OPTIONS, VALUES, IERR)
Where:
Integer OPTIONS (10)
array of 10 elements specifying calculation options(input).
OPTIONS(1)
Base Case Load Flow (4 by default)
OPTIONS(1) = 0
DC
OPTIONS(1) = 1
AC Newton
OPTIONS(1) = 2
AC Decoupled
OPTIONS(1) = 3
EMS
OPTIONS(1) = 4
Do Not Solve
OPTIONS(2)
Transformer Tap (0 by default)
OPTIONS(2) = 0
disabled
OPTIONS(2) = 1
enable stepping, No Direct
OPTIONS(3)
Phase Shifter (0 by default)
OPTIONS(3) = 0
disabled
OPTIONS(3) = 1
enabled
OPTIONS(4)
Switchable Shunts (1 by default)
OPTIONS(4) = 0
disabled
OPTIONS(4) = 1
enabled
OPTIONS(5)
Area Interchange (0 by default)
OPTIONS(5) = 0
disabled
OPTIONS(5) = 1
Tie lines only
OPTIONS(5) = 2
Tie lines and loads
OPTIONS(6)
DC Tap (1 by default)
OPTIONS(6) = 0
Locked
OPTIONS(6) = 1
On
OPTIONS(7)
Iter. to begin Var limiting (0 by default)
OPTIONS(7) = 0
Hot Start: apply var limits immediately
OPTIONS(7) = 99
Automatic:
OPTIONS(8)
Load Flow Iterations Limit (20 by default)
OPTIONS(8) > n
Terminate calculation after n iterations
OPTIONS(9)
Use Flat Start for Load Flow Solution (0 by
default)
OPTIONS(9) = 0
hot
OPTIONS(9) = 1
flat
OPTIONS(10)
Iteration to freeze adjustments (15 by de-
fault)
OPTIONS(10) > n
Freeze adjustments after n iterations
Real VALUES (3)
array of 3 elements specifying reporting parameters(input).
VALUES(1)
Real and Reactive Power Tolerance (0.1 by
default)
VALUES(2)
Reactive Adjustments DeAcceleration Factor
(1.0 by default)
VALUES(3)
Low Voltage break point (pu) for load scaling
(0.7 by default)
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Integer option value is missing
IERR = 3
Float option value is missing

---

## IMPACTINTRFACEPARTFACT

**Python syntax**: `ierr = impactintrfacepartfact(frobj, toobj, numfrom, listfr, numto,`

Use this function to generate an impact study for the systems interface participation factors (IPF).
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_IMPACTINTRFACEPARTFACT  FROBJ TOOBJ NUMFROM LISTFR(1)..LISTFR(NUMFROM)
NUMTO LISTTO(1)..LISTTO(NUMTO)
Python command syntax:
ierr = impactintrfacepartfact(frobj, toobj, numfrom, listfr, numto,
listto)
Fortran command syntax:
CALL MAPI_IMPINTPF(FROBJ, TOOBJ, NUMFROM, LISTFR, NUMTO, LISTTO, IERR)
Where:
Character*12 FROBJ
Indicates the impacted system type. Valid entries can be: (input; no
default allowed).
FROBJ = AREA:
Impacted systems listed by area
FROBJ = ZONE:
Impacted systems listed by zone
FROBJ = SYST:
Impacted systems listed by subsystem
Character*12 TOOBJ
Indicates the neighboring system type. Valid entries can be: (input;
no default allowed).
TOOBJ = AREA:
Neighboring systems listed by area
TOOBJ = ZONE:
Neighboring systems listed by zone
TOOBJ = SYST:
Neighboring systems listed by subsystem
Integer NUMFROM
Is the number of impacted systems to be used in the impact study
(input; no default allowed).
Character*12 LISTFR
Is a set of strings forming a list of impacted systems. There must be
as many impacted systems as indicated by NUMFROM. (input; no de-
fault allowed).
Integer NUMTO
Is the number of neighboring systems to be used in the impact study
(input; no default allowed).
Character*12 LISTTO
Is a set of strings forming a list of neighboring systems. There must
be as many neighboring systems as indicated by NUMTO. (input; no
default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
From Category must be AREAS, ZONES or
SYSTEMS
IERR = 3
To Category must be AREAS, ZONES or
SYSTEMS
IERR = 4
No List of Systems Provided for Selected Cate-
gory
IERR = 5
No List of Opposing Systems Provided for
Selected Category
IERR = 6
The number of impacted systems is missing.
IERR = 7
The number of Opposing systems is missing.

---

## IMPACTSETBASECASE

**Python syntax**: `ierr = impactsetbasecase()`

Use this function to generate an impact study on the base case.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_IMPACTSETBASECASE
Python command syntax:
ierr = impactsetbasecase()
Fortran command syntax:
CALL MAPI_IMPSETBASECASE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## IMPACTSETCONTINGENCY

**Python syntax**: `ierr = impactsetcontingency(contnum)`

Use this function to generate an impact study on the specified contingency.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_IMPACTSETCONTINGENCY  CONTNUM
Python command syntax:
ierr = impactsetcontingency(contnum)
Fortran command syntax:
CALL MAPI_IMPSETCONTCASE(CONTNUM, IERR)
Where:
Integer CONTNUM
Is the number of contingency to be used in the impact study (input;
no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Contingency not found
IERR = 3
The contingency number is missing.

---

## IMPACTTIESPARTFACT

**Python syntax**: `ierr = impacttiespartfact(frobj, toobj, numfrom, listfr, numto, listto)`

Use this function to generate an impact study providing a detailed report for all tie branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_IMPACTTIESPARTFACT  FROBJ TOOBJ NUMFROM LISTFR(1)..LISTFR(NUMFROM)
NUMTO LISTTO(1)..LISTTO(NUMTO)
Python command syntax:
ierr = impacttiespartfact(frobj, toobj, numfrom, listfr, numto, listto)
Fortran command syntax:
CALL MAPI_IMPTIEPF(FROBJ, TOOBJ, NUMFROM, LISTFR, NUMTO, LISTTO, IERR)
Where:
Character*12 FROBJ
Indicates the impacted system type. Valid entries can be: (input; no
default allowed).
FROBJ = AREA:
Impacted systems listed by area
FROBJ = ZONE:
Impacted systems listed by zone
FROBJ = SYST:
Impacted systems listed by subsystem
Character*12 TOOBJ
Indicates the neighboring system type. Valid entries can be: (input;
no default allowed).
TOOBJ = AREA:
Neighboring systems listed by area
TOOBJ = ZONE:
Neighboring systems listed by zone
TOOBJ = SYST:
Neighboring systems listed by subsystem
Integer NUMFROM
Is the number of impacted systems to be used in the impact study
(input; no default allowed).
Character*12 LISTFR
Is a set of strings forming a list of impacted systems. There must be
as many impacted systems as indicated by NUMFROM. (input; no de-
fault allowed).
Integer NUMTO
Is the number of neighboring systems to be used in the impact study
(input; no default allowed).
Character*12 LISTTO
Is a set of strings forming a list of neighboring systems. There must
be as many neighboring systems as indicated by NUMTO. (input; no
default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
From Category must be AREAS, ZONES or
SYSTEMS
IERR = 3
To Category must be AREAS, ZONES or
SYSTEMS
IERR = 4
No List of Systems Provided for Selected Cate-
gory
IERR = 5
No List of Opposing Systems Provided for
Selected Category
IERR = 6
The number of impacted systems is missing.
IERR = 7
The number of Opposing systems is missing.

---

## IMPACTTOTALPARTFACT

**Python syntax**: `ierr = impacttotalpartfact(frobj, toobj, nummonel, listop)`

Use this function to generate an impact study for the system totals participation factor (TPF).
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_IMPACTTOTALPARTFACT  FROBJ TOOBJ NUMMONEL LISTOP(1)..LISTOP(NUMMONEL)
Python command syntax:
ierr = impacttotalpartfact(frobj, toobj, nummonel, listop)
Fortran command syntax:
CALL MAPI_IMPTOTPF(FROBJ, TOOBJ, NUMMONEL, LISTOP, IERR)
Where:
Character*12 FROBJ
Indicates the impacted system type. Valid entries can be: (input; no
default allowed).
FROBJ = AREA:
Impacted systems listed by area
FROBJ = ZONE:
Impacted systems listed by zone
FROBJ = SYST:
Impacted systems listed by subsystem
Character*12 TOOBJ
Indicates the neighboring system type. Valid entries can be: (input;
no default allowed).
TOOBJ = AREA:
Neighboring systems listed by area
TOOBJ = ZONE:
Neighboring systems listed by zone
TOOBJ = SYST:
Neighboring systems listed by subsystem
Integer NUMMONEL
(input; no default allowed).
Character*12 LISTOP
Is a set of strings forming a list of impacted systems. There must be
as many impacted systems as indicated by NUMMONEL. (input; no
default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
From Category must be AREAS, ZONES or
SYSTEMS
IERR = 3
To Category must be AREAS, ZONES or
SYSTEMS
IERR = 4
List of systems not found or not proper for
Selected Category
IERR = 5
The number of impacted systems is missing

---

## INCLUDESELECTEDCONTS

**Python syntax**: `ierr = includeselectedconts()`

Use this function to include the selected contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_INCLUDESELECTEDCONTS
Python command syntax:
ierr = includeselectedconts()
Fortran command syntax:
CALL MAPI_INCSELCONTS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## INTERFACESENSITIVITY

**Python syntax**: `ierr = interfacesensitivity(nummonel, listml, options, refsys,`

Use this function to generate the monitored elements sensitivities for specified interfaces
This API routine was first introduced in release 35.3.0.
Batch command syntax:
BAT_INTERFACESENSITIVITY NUMMONEL LISTML OPTIONS(1)..OPTIONS(4) REFSYS
IMPACTCUTOFF EXPSYS IMPSYS NUMTRANS LISTTRANS
Python command syntax:
ierr = interfacesensitivity(nummonel, listml, options, refsys,
impactcutoff, expsys, impsys, numtrans, listtrans)
Fortran command syntax:
CALL MAPI_INSENS(NUMMONEL, LISTML, OPTIONS, REFSYS, IMPACTCUTOFF, EXPSYS,
IMPSYS, NUMTRANS, LISTTRANS, IERR)
Where:
Integer NUMMONEL
How many monitored elements to consider. (input; no default al-
lowed).
Character*32 LISTML (NUM-
MONEL)
Is a set of strings forming a list of interface numbers. There must be
as many interfaces as indicated by NUMMONEL. (input; no default al-
lowed).
Integer OPTIONS (4)
array of 4 elements specifying calculation options(input).
OPTIONS(1)
Sensitivity Report to: (1 by default)
OPTIONS(1) = 1
Reference Subsystem
OPTIONS(1) = 2
Factors for Impact Cutoff
OPTIONS(1) = 3
Subsystem Participating Buses
OPTIONS(1) = 4
Transactions
OPTIONS(2)
Contingency for impact/sensitivity reports (0
by default)
OPTIONS(2) = 0
Base Case
OPTIONS(2) = x
x = Contingency number
OPTIONS(3)
Reference subsystem config for sensitivity
analysis (1 by default)
OPTIONS(3) = 1
Importing
OPTIONS(3) = 2
Exporting
OPTIONS(4)
Transactions to consider (1 by default)
OPTIONS(4) = 1
All possible transactions
OPTIONS(4) = 2
Only selected transactions
Character*32 REFSYS
Is a string identifying the Reference Subsystem Name - to be used
with Report 1 of OPTION(1). Enter -1 for Swing Bus. (input; blank by
default).
Real IMPACTCUTOFF
Impact CutOff Value - to be used with Report 2 of OPTION(1) (input;
0 by default).
Character*32 EXPSYS
Is a string identifying the Exporting Subsystem Name - to be used
with Report 3 of OPTION(1) (input; blank by default).
Character*32 IMPSYS
Is a string identifying the Importing Subsystem Name - to be used
with Report 3 of OPTION(1) (input; blank by default).
Integer NUMTRANS
How many transactions in LISTTRANS - to be used with Report 4 of
OPTION(1). (input; no default allowed).
Character*32 LISTTRANS (2*NUM-
TRANS)
Is a set of strings forming a list of subsystem names representing
transactions with each transaction being made up of a FROM subsys-
tem and a TO subsystem. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Entry is missing or invalid

---

## LISTACCONTDETAILS

**Python syntax**: `ierr = listaccontdetails()`

Use this function to provide an AC contingency details report.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LISTACCONTDETAILS
Python command syntax:
ierr = listaccontdetails()
Fortran command syntax:
CALL MAPI_ACCONTDET(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LISTACCONTSUMMARY

**Python syntax**: `ierr = listaccontsummary()`

Use this function to provide an AC contingency summary report.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LISTACCONTSUMMARY
Python command syntax:
ierr = listaccontsummary()
Fortran command syntax:
CALL MAPI_ACCONTSUM(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LISTAREAS

**Python syntax**: `ierr = listareas()`

Use this function for a quick list of all areas.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LISTAREAS
Python command syntax:
ierr = listareas()
Fortran command syntax:
CALL MAPI_AREAS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Error in obtaining list

---

## LISTBUSES

**Python syntax**: `ierr = listbuses()`

Use this function to a report of the list of buses.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LISTBUSES
Python command syntax:
ierr = listbuses()
Fortran command syntax:
CALL MAPI_BUSES(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LISTEXCLUDES

**Python syntax**: `ierr = listexcludes()`

Use this function to list the constraints or contingencies to be excluded.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LISTEXCLUDES
Python command syntax:
ierr = listexcludes()
Fortran command syntax:
CALL MAPI_LISTEXCLUDE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LISTGENERATORS

**Python syntax**: `ierr = listgenerators()`

Use this function to a report of the list of generators.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LISTGENERATORS
Python command syntax:
ierr = listgenerators()
Fortran command syntax:
CALL MAPI_GENERS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LISTPHASESHIFTERS

**Python syntax**: `ierr = listphaseshifters()`

Use this function to a report of the list of phase shifters.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LISTPHASESHIFTERS
Python command syntax:
ierr = listphaseshifters()
Fortran command syntax:
CALL MAPI_PHASESHIFT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LISTSELCONTINGENCIES

**Python syntax**: `ierr = listselcontingencies()`

Use this function to list the selected contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LISTSELCONTINGENCIES
Python command syntax:
ierr = listselcontingencies()
Fortran command syntax:
CALL MAPI_LISTSELCONTS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LISTZONES

**Python syntax**: `ierr = listzones()`

Use this function for a quick list of all zones.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LISTZONES
Python command syntax:
ierr = listzones()
Fortran command syntax:
CALL MAPI_ZONES(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LIST_BFLOW

**Python syntax**: `ierr = list_bflow()`

Use this function for a quick report of base case flows.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LIST_BFLOW
Python command syntax:
ierr = list_bflow()
Fortran command syntax:
CALL MAPI_BFLOW(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LIST_BIMPACT

**Python syntax**: `ierr = list_bimpact()`

Use this function for a quick report of base case impact on selected contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LIST_BIMPACT
Python command syntax:
ierr = list_bimpact()
Fortran command syntax:
CALL MAPI_BIMPACT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer is not defined

---

## LIST_CFLOW

**Python syntax**: `ierr = list_cflow()`

Use this function for a quick report of contingency flows for selected contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LIST_CFLOW
Python command syntax:
ierr = list_cflow()
Fortran command syntax:
CALL MAPI_CFLOW(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LIST_CIMPACT

**Python syntax**: `ierr = list_cimpact()`

Use this function for a quick report of study transfer impact on selected contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LIST_CIMPACT
Python command syntax:
ierr = list_cimpact()
Fortran command syntax:
CALL MAPI_CIMPACT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer is not defined

---

## LIST_CONTINS

**Python syntax**: `ierr = list_contins()`

Use this function for a quick list of all defined contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LIST_CONTINS
Python command syntax:
ierr = list_contins()
Fortran command syntax:
CALL MAPI_LISTCONTINS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LIST_CONTINS_WISL

**Python syntax**: `ierr = list_contins_wisl()`

Use this function for a quick list of all contingencies with island.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LIST_CONTINS_WISL
Python command syntax:
ierr = list_contins_wisl()
Fortran command syntax:
CALL MAPI_LISTCONTINS_WISL(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LIST_LODF

**Python syntax**: `ierr = list_lodf()`

Use this function for a quick report of LODF factors.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LIST_LODF
Python command syntax:
ierr = list_lodf()
Fortran command syntax:
CALL MAPI_LODF(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LIST_LODF_WISL

**Python syntax**: `ierr = list_lodf_wisl()`

Use this function for a quick report of LODF factors with island.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LIST_LODF_WISL
Python command syntax:
ierr = list_lodf_wisl()
Fortran command syntax:
CALL MAPI_LODF_WISL(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LIST_MONELS

**Python syntax**: `ierr = list_monels()`

Use this function for a quick list of all monitored elements.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LIST_MONELS
Python command syntax:
ierr = list_monels()
Fortran command syntax:
CALL MAPI_LISTMONELS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LIST_PTDF

**Python syntax**: `ierr = list_ptdf()`

Use this function for a quick report of PTDF/TDF reference bus factors on monitored elements.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LIST_PTDF
Python command syntax:
ierr = list_ptdf()
Fortran command syntax:
CALL MAPI_PTDF(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LIST_PTDFC

**Python syntax**: `ierr = list_ptdfc()`

Use this function for a quick report of ALL reference bus factors on contingency branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LIST_PTDFC
Python command syntax:
ierr = list_ptdfc()
Fortran command syntax:
CALL MAPI_PTDFC(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## LIST_SYSTEMS

**Python syntax**: `ierr = list_systems()`

Use this function for a quick list of all subsystems.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_LIST_SYSTEMS
Python command syntax:
ierr = list_systems()
Fortran command syntax:
CALL MAPI_LISTSYSTEMS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## MDETAILBRANCHES

**Python syntax**: `ierr = mdetailbranches()`

Use this function to generate a detailed report by monitored branches.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_MDETAILBRANCHES
Python command syntax:
ierr = mdetailbranches()
Fortran command syntax:
CALL MAPI_CNMDETAILBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
No branches selected

---

## MDETAILINTERFACES

**Python syntax**: `ierr = mdetailinterfaces()`

Use this function to generate a detailed report by monitored interfaces.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_MDETAILINTERFACES
Python command syntax:
ierr = mdetailinterfaces()
Fortran command syntax:
CALL MAPI_CNMDETAILINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## MDETAILVOLTAGEBUSES

**Python syntax**: `ierr = mdetailvoltagebuses()`

Use this function to generate a detailed report by monitored voltage buses.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_MDETAILVOLTAGEBUSES
Python command syntax:
ierr = mdetailvoltagebuses()
Fortran command syntax:
CALL MAPI_CNMDETAILVOLT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## MODIFYDISPATCH

**Python syntax**: `ierr = modifydispatch(trpow)`

Use this function to modify the dispatch study transaction.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_MODIFYDISPATCH  TRPOW
Python command syntax:
ierr = modifydispatch(trpow)
Fortran command syntax:
CALL MAPI_TRANDISP(TRPOW, IERR)
Where:
Real TRPOW
(input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer is not defined
IERR = 3
Transfer Level out of range (0 - 999,999)
IERR = 4
The transfer level is missing.

---

## MONELIMPACT

**Python syntax**: `ierr = monelimpact(sys1, sys2, transfer, monels, options, loadcutoff,`

Use this function to generate a monitored elements impact analysis report
This API routine was first introduced in release 35.3.0.
Batch command syntax:
BAT_MONELIMPACT SYS1 SYS2 TRANSFER MONELS OPTIONS(1)..OPTIONS(6)
LOADCUTOFF IMPACTCUTOFF
Python command syntax:
ierr = monelimpact(sys1, sys2, transfer, monels, options, loadcutoff,
impactcutoff)
Fortran command syntax:
CALL MAPI_MONELIMPACT(SYS1, SYS2, TRANSFER, MONELS, OPTIONS, LOADCUTOFF,
IMPACTCUTOFF, IERR)
Where:
Character*32 SYS1
Is a string identifying From Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SYS2
Is a string identifying To Subsystem Name to be used in the study
transfer. (input; no default allowed).
Real TRANSFER
Is the MW Transfer Level for this Study Transfer (input; no default al-
lowed).
Integer MONELS
Monitored elements for report (input; no default allowed).
'1'
Branches
'2'
Interfaces
'3'
Flowgates
Integer OPTIONS (6)
array of 6 elements specifying calculation options(input).
OPTIONS(1)
OTDF Sensitivity: (0 by default)
OPTIONS(1) = 0
no
OPTIONS(1) = 1
yes
OPTIONS(2)
Report order: (1 by default)
OPTIONS(2) = 1
bus order
OPTIONS(2) = 2
by loading
OPTIONS(2) = 3
by impact reponse
OPTIONS(3)
Apply Loading CutOff: (0 by default)
OPTIONS(3) = 0
no
OPTIONS(3) = 1
yes
OPTIONS(4)
Apply Impact CutOff: (0 by default)
OPTIONS(4) = 0
no
OPTIONS(4) = 1
yes
OPTIONS(5)
Report Transfer Limits (0 by default)
OPTIONS(5) = 0
no
OPTIONS(5) = 1
yes
OPTIONS(6)
Contingency for impact/sensitivity reports (0
by default)
OPTIONS(6) = 0
Base Case
OPTIONS(6) = x
x = Contingency number
Real LOADCUTOFF
Loading Cutoff for reporting violations; Ignored if OPTION(3) = 0 (in-
put; no default allowed).
Real IMPACTCUTOFF
Impact CutOff Value; Ignored if OPTION(4) = 0 (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Entry is missing or invalid

---

## MONSENSALLSUBBRANCHES

**Python syntax**: `ierr = monsensallsubbranches(subs)`

Use this function to report on the subsystem branch factors for the selected branches.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MONSENSALLSUBBRA  SUBS
Python command syntax:
ierr = monsensallsubbranches(subs)
Fortran command syntax:
CALL MAPI_MONSENSALLSUBBRA(SUBS, IERR)
Where:
Character*32 SUBS
Is a string identifying the Subsystem Name for which to report the
branch factors. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid SubSystem Selected
IERR = 3
The Subsystem Name is missing.

---

## MONSENSALLSUBFLOWGATES

**Python syntax**: `ierr = monsensallsubflowgates(subs)`

Use this function to report on the subsystem branch factors for the selected flowgates.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MONSENSALLSUBFG  SUBS
Python command syntax:
ierr = monsensallsubflowgates(subs)
Fortran command syntax:
CALL MAPI_MONSENSALLSUBFG(SUBS, IERR)
Where:
Character*32 SUBS
Is a string identifying the Subsystem Name for which to report the
flowgate factors. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid SubSystem Selected
IERR = 3
The Subsystem Name is missing.

---

## MONSENSALLSUBINTERFACES

**Python syntax**: `ierr = monsensallsubinterfaces(subs)`

Use this function to report on the subsystem branch factors for the selected interfaces.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MONSENSALLSUBINTER  SUBS
Python command syntax:
ierr = monsensallsubinterfaces(subs)
Fortran command syntax:
CALL MAPI_MONSENSALLSUBINT(SUBS, IERR)
Where:
Character*32 SUBS
Is a string identifying the Subsystem Name for which to report the in-
terface factors. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid SubSystem Selected
IERR = 3
The Subsystem Name is missing.

---

## MONSENSALLTRANBRANCHES

**Python syntax**: `ierr = monsensalltranbranches()`

Use this function to display the transactions impact on ALL branches.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MONSENSALLTRANBRANCHES
Python command syntax:
ierr = monsensalltranbranches()
Fortran command syntax:
CALL MAPI_MONSENSALLTRANBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## MONSENSALLTRANFLOWGATES

**Python syntax**: `ierr = monsensalltranflowgates()`

Use this function to display the transactions impact on ALL flowgates.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MONSENSALLTRANFLOWGATES
Python command syntax:
ierr = monsensalltranflowgates()
Fortran command syntax:
CALL MAPI_MONSENSALLTRANFG(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## MONSENSALLTRANINTERFACES

**Python syntax**: `ierr = monsensalltraninterfaces()`

Use this function to display the transactions impact on ALL interfaces.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MONSENSALLTRANINTERFACES
Python command syntax:
ierr = monsensalltraninterfaces()
Fortran command syntax:
CALL MAPI_MONSENSALLTRANINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## MONSENSSINGLESUBBRANCHES

**Python syntax**: `ierr = monsenssinglesubbranches()`

Use this function to display the subsystem sensitivities for the first selected branch.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MONSENSSINGLESUBBRA
Python command syntax:
ierr = monsenssinglesubbranches()
Fortran command syntax:
CALL MAPI_MONSENSSINGLESUBBRA(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## MONSENSSINGLESUBFLOWGATES

**Python syntax**: `ierr = monsenssinglesubflowgates()`

Use this function to display the subsystem sensitivities for the first selected flowgate.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MONSENSSINGLESUBFG
Python command syntax:
ierr = monsenssinglesubflowgates()
Fortran command syntax:
CALL MAPI_MONSENSSINGLESUBFG(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## MONSENSSINGLESUBINTERFACES

**Python syntax**: `ierr = monsenssinglesubinterfaces()`

Use this function to display the subsystem sensitivities for the first selected interface.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MONSENSSINGLESUBINTER
Python command syntax:
ierr = monsenssinglesubinterfaces()
Fortran command syntax:
CALL MAPI_MONSENSSINGLESUBINT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## MONSENSSUBSPARTBRANCHES

**Python syntax**: `ierr = monsenssubspartbranches(subsfr, subsin)`

Use this function to generate a sensitivity analysis for study transfer on the selected branches.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MONSENSSUBSPARTBRANCHES  SUBSFR SUBSIN
Python command syntax:
ierr = monsenssubspartbranches(subsfr, subsin)
Fortran command syntax:
CALL MAPI_MONSENSSUBSPARTBRA(SUBSFR, SUBSIN, IERR)
Where:
Character*32 SUBSFR
Is a string identifying FROM Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SUBSIN
Is a string identifying TO Subsystem Name to be used in the study
transfer. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid SubSystem Selected
IERR = 3
FROM SubSystem same as TO SubSystem
IERR = 4
The FROM Subsystem Name is missing.
IERR = 5
The TO Subsystem Name is missing.

---

## MONSENSSUBSPARTFLOWGATES

**Python syntax**: `ierr = monsenssubspartflowgates(subsfr, subsin)`

Use this function to generate a sensitivity analysis for study transfer on the selected flowgates.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MONSENSSUBSPARTFLOWGATES  SUBSFR SUBSIN
Python command syntax:
ierr = monsenssubspartflowgates(subsfr, subsin)
Fortran command syntax:
CALL MAPI_MONSENSSUBSPARTFG(SUBSFR, SUBSIN, IERR)
Where:
Character*32 SUBSFR
Is a string identifying FROM Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SUBSIN
Is a string identifying TO Subsystem Name to be used in the study
transfer. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid SubSystem Selected
IERR = 3
FROM SubSystem same as TO SubSystem
IERR = 4
The FROM Subsystem Name is missing.
IERR = 5
The TO Subsystem Name is missing.

---

## MONSENSSUBSPARTINTERFACES

**Python syntax**: `ierr = monsenssubspartinterfaces(subsfr, subsin)`

Use this function to generate a sensitivity analysis for study transfer on the selected interfaces.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MONSENSSUBSPARTINTERFACES  SUBSFR SUBSIN
Python command syntax:
ierr = monsenssubspartinterfaces(subsfr, subsin)
Fortran command syntax:
CALL MAPI_MONSENSSUBSPARTINT(SUBSFR, SUBSIN, IERR)
Where:
Character*32 SUBSFR
Is a string identifying FROM Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SUBSIN
Is a string identifying TO Subsystem Name to be used in the study
transfer. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid SubSystem Selected
IERR = 3
FROM SubSystem same as TO SubSystem
IERR = 4
The FROM Subsystem Name is missing.
IERR = 5
The TO Subsystem Name is missing.

---

## MONSENSTRANBRANCHES

**Python syntax**: `ierr = monsenstranbranches(numtrans, listtr)`

Use this function to display the transactions impact on the selected branches.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MONSENSTRANBRANCHES  NUMTRANS LISTTR(1)..LISTTR(NUMTRANS)
Python command syntax:
ierr = monsenstranbranches(numtrans, listtr)
Fortran command syntax:
CALL MAPI_MONSENSTRANBRA(NUMTRANS, LISTTR, IERR)
Where:
Integer NUMTRANS
Is the number of transactions (input; no default allowed).
Character*32 LISTTR (2*NUM-
TRANS)
Is a set of strings forming a list of transactions. Each transaction con-
sists of a FROM Subsystem Name followed by a TO Subsystem Name.
There must be as many sets of FROM and TO subsystem names as in-
dicated by NUMTRANS. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of transactions is missing.
IERR = 3
One transaction label is missing.

---

## MONSENSTRANFLOWGATES

**Python syntax**: `ierr = monsenstranflowgates(numtrans, listtr)`

Use this function to display the transactions impact on the selected flowgates.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MONSENSTRANFLOWGATES  NUMTRANS LISTTR(1)..LISTTR(NUMTRANS)
Python command syntax:
ierr = monsenstranflowgates(numtrans, listtr)
Fortran command syntax:
CALL MAPI_MONSENSTRANFG(NUMTRANS, LISTTR, IERR)
Where:
Integer NUMTRANS
Is the number of transactions to be included in LISTTR (input; no de-
fault allowed).
Character*32 LISTTR (2*NUM-
TRANS)
Is a set of strings forming a list of transactions. Each transaction con-
sists of a FROM Subsystem Name followed by a TO Subsystem Name.
There must be as many sets of FROM and TO subsystem names as in-
dicated by NUMTRANS. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of transactions is missing.
IERR = 3
One transaction label is missing.

---

## MONSENSTRANINTERFACES

**Python syntax**: `ierr = monsenstraninterfaces(numtrans, listtr)`

Use this function to display the transactions impact on the selected interfaces.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MONSENSTRANINTERFACES  NUMTRANS LISTTR(1)..LISTTR(NUMTRANS)
Python command syntax:
ierr = monsenstraninterfaces(numtrans, listtr)
Fortran command syntax:
CALL MAPI_MONSENSTRANINT(NUMTRANS, LISTTR, IERR)
Where:
Integer NUMTRANS
(input; no default allowed).
Character*32 LISTTR (2*NUM-
TRANS)
Is a set of strings forming a list of transactions. Each transaction con-
sists of a FROM Subsystem Name followed by a TO Subsystem Name.
There must be as many sets of FROM and TO subsystem names as in-
dicated by NUMTRANS. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of transactions is missing.
IERR = 3
One transaction label is missing.

---

## MULTACFCITC

**Python syntax**: `ierr = multacfcitc(numtrans, listtrans, options, actoln)`

Use this function to calculation the effects of a series of AC FCITC Transfers
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MULTACFCITC NUMTRANS LISTTRANS OPTIONS(1)..OPTIONS(5) ACTOLN
Python command syntax:
ierr = multacfcitc(numtrans, listtrans, options, actoln)
Fortran command syntax:
CALL MAPI_MULTACFCITC(NUMTRANS, LISTTRANS, OPTIONS, ACTOLN, IERR)
Where:
Integer NUMTRANS
(input; no default allowed).
Character*32 LISTTRANS (3*NUM-
TRANS)
(input; no default allowed).
Integer OPTIONS (5)
array of 5 elements specifying calculation options(input).
OPTIONS(1)
FCITC report format (2 by default)
OPTIONS(1) = 1
Standard Report
OPTIONS(1) = 2
Wide Report (Spreadsheet format)
OPTIONS(2)
Maximum number violations to verify using
AC (5 by default)
OPTIONS(2) > n
Number of DC violations to consider
OPTIONS(3)
Apply non-divergent LF (0 by default)
OPTIONS(3) = 0
never
OPTIONS(3) = 1
always
OPTIONS(3) = 2
only if regular diverged
OPTIONS(4)
AC LF method (0 by default)
OPTIONS(4) = 1
Newton
OPTIONS(4) = 2
Decoupled
OPTIONS(5)
Report removed violations with FCITC report
(0 by default)
OPTIONS(5) = 0
no
OPTIONS(5) = 1
yes
Real ACTOLN (1)
array of 1 elements specifying Tolerance to check study transfer
(MW)(input).
ACTOLN(1)
AC load flow tolerance level(MW) (10.0 by
default)
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Option is missing or invalid

---

## MULTDCFCITC

**Python syntax**: `ierr = multdcfcitc(numtrans, listtrans, options)`

Use this function to calculation the effects of a series of Linear FCITC Transfers
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_MULTDCFCITC  NUMTRANS LISTTRANS OPTIONS(1)..OPTIONS(4)
Python command syntax:
ierr = multdcfcitc(numtrans, listtrans, options)
Fortran command syntax:
CALL MAPI_MULTDCFCITC(NUMTRANS, LISTTRANS, OPTIONS, IERR)
Where:
Integer NUMTRANS
(input; no default allowed).
Character*32 LISTTRANS (3*NUM-
TRANS)
(input; no default allowed).
Integer OPTIONS (4)
array of 4 elements specifying calculation options(input).
OPTIONS(1)
FCITC report format (2 by default)
OPTIONS(1) = 1
2 Line report
OPTIONS(1) = 2
Wide Report (Spreadsheet format)
OPTIONS(1) = 3
TLTG Report
OPTIONS(1) = 4
Wide Report (Old format)
OPTIONS(2)
Maximum violations to display (5 by default)
OPTIONS(2) > n
Number of violations to present on report
OPTIONS(3)
Add separate report for basecase (0 by de-
fault)
OPTIONS(3) = 0
no
OPTIONS(3) = 1
yes
OPTIONS(4)
Report removed violations with FCITC report
(0 by default)
OPTIONS(4) = 0
no
OPTIONS(4) = 1
yes
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Option is missing or invalid

---

## MULTIPLEPARALLELTRANSFERS

**Python syntax**: `ierr = multipleparalleltransfers(sys1, sys2, transfer, maxtranlv, trstep,`

Use this function to display the impact of a selected set of parallel transfers on one study transfer FCITC.
This API routine was first introduced in release 35.3.0.
Batch command syntax:
BAT_MULTIPLEPARALLELTRANSFERS SYS1 SYS2 TRANSFER MAXTRANLV TRSTEP NUMTRANS
LISTTR(1)..LISTTR(NUMTRANS)
Python command syntax:
ierr = multipleparalleltransfers(sys1, sys2, transfer, maxtranlv, trstep,
numtrans, listtr)
Fortran command syntax:
CALL MAPI_MULTIPARAL(SYS1, SYS2, TRANSFER, MAXTRANLV, TRSTEP, NUMTRANS,
LISTTR, IERR)
Where:
Character*32 SYS1
Is a string identifying From Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SYS2
Is a string identifying To Subsystem Name to be used in the study
transfer. (input; no default allowed).
Real TRANSFER
Is the MW Transfer Level for this Study Transfer (input; no default al-
lowed).
Real MAXTRANLV
Is the maximum power transfer to be considered in this study (input;
no default allowed).
Real TRSTEP
Is the increment of power transfer for each step in this study (input;
no default allowed).
Integer NUMTRANS
How many transactions to consider. (input; no default allowed).
Character*32 LISTTR (2*NUM-
TRANS)
Is a set of strings forming a list of transactions. Each transaction con-
sists of a FROM Subsystem Name followed by a TO Subsystem Name.
There must be as many sets of FROM and TO subsystem names as in-
dicated by NUMTRANS. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer not defined
IERR = 3
Max Power Transfer outside of limits
IERR = 4
Illegal Transfer Step
IERR = 5
No Subsystems Selected
IERR = 6
Specified Subsystem not found
IERR = 7
The maximum power transfer is missing.
IERR = 8
The increment of power transfer is missing.
IERR = 9
The number of subsystems is missing.
IERR = 10
One label is missing.

---

## MULTIPLESTUDYTRANSFERS

**Python syntax**: `ierr = multiplestudytransfers(sys1, sys2, transfer, maxtranlv, trstep,`

Use this function to display the impact of one additional transaction on a whole group of study transfers.
This API routine was first introduced in release 35.3.0.
Batch command syntax:
BAT_MULTIPLESTUDYTRANSFERS SYS1 SYS2 TRANSFER MAXTRANLV TRSTEP NUMTRANS
LISTTR(1)..LISTTR(NUMTRANS)
Python command syntax:
ierr = multiplestudytransfers(sys1, sys2, transfer, maxtranlv, trstep,
numtrans, listtr)
Fortran command syntax:
CALL MAPI_MULTISTUDY(SYS1, SYS2, TRANSFER, MAXTRANLV, TRSTEP, NUMTRANS,
LISTTR, IERR)
Where:
Character*32 SYS1
Is a string identifying From Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SYS2
Is a string identifying To Subsystem Name to be used in the study
transfer. (input; no default allowed).
Real TRANSFER
Is the MW Transfer Level for this Study Transfer (input; no default al-
lowed).
Real MAXTRANLV
Is the maximum power transfer to be considered in this study (input;
no default allowed).
Real TRSTEP
Is the increment of power transfer for each step in this study (input;
no default allowed).
Integer NUMTRANS
How many transactions to consider. (input; no default allowed).
Character*32 LISTTR (2*NUM-
TRANS)
Is a set of strings forming a list of transactions. Each transaction con-
sists of a FROM Subsystem Name followed by a TO Subsystem Name.
There must be as many sets of FROM and TO subsystem names as in-
dicated by NUMTRANS. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer not defined
IERR = 3
Max Power Transfer outside of limits
IERR = 4
Illegal Transfer Step
IERR = 5
No Subsystems Selected
IERR = 6
Specified Subsystem not found
IERR = 7
The maximum power transfer is missing.
IERR = 8
The increment of power transfer is missing.
IERR = 9
The number of subsystems is missing.
IERR = 10
One label is missing.

---

## MUSTOPTDEFS

**Python syntax**: `ierr = mustoptdefs(options, values)`

Use this function to enter a set of default MUST Options for later use in Transfer Analysis calculations
This API routine was first introduced in release 35.3.0.
Batch command syntax:
BAT_MUSTOPTDEFS  OPTIONS(1)..OPTIONS(6) VALUES(1)..VALUES(4)
Python command syntax:
ierr = mustoptdefs(options, values)
Fortran command syntax:
CALL MAPI_MUSTOPTDEFS(OPTIONS, VALUES, IERR)
Where:
Integer OPTIONS (6)
array of 6 elements specifying calculation options(input).
OPTIONS(1)
Phase shifter code (0 by default)
OPTIONS(1) = 0
fixed
OPTIONS(1) = 1
const.flow base case
OPTIONS(1) = 2
const.flow in contingency
OPTIONS(2)
ignore base case constraints in FCITC reports
(1 by default)
OPTIONS(2) = 0
exclude
OPTIONS(2) = 1
include
OPTIONS(3)
Max. number of violations to report in FCITC
and Gen.Sens. Tables (50000 by default)
OPTIONS(3) > n
violations
OPTIONS(4)
Summary table maximum times to report the
same element (3 by default)
OPTIONS(4) = n
Limited
OPTIONS(4) = 100
Unlimited
OPTIONS(5)
Apply Min.Distr.Factor CutOff for contin-
gency analysis (0 by default)
OPTIONS(5) = 0
no
OPTIONS(5) = 1
yes
OPTIONS(6)
Apply minimum distr. factor to FCITC solution
reports (0 by default)
OPTIONS(6) = 0
no
OPTIONS(6) = 1
yes
Real VALUES (4)
array of 4 elements specifying reporting parameters(input).
VALUES(1)
Default minimum distribution factor mag-
nitude cutoff (PTDF and OTDF) (0.02 by de-
fault)
VALUES(2)
Minimum contingency case (pre and post)
flow change (0.0 by default)
VALUES(3)
Minimum contingency case distribution fac-
tor change (0.0 by default)
VALUES(4)
Minimum distribution factor for transfer sen-
sitivity analysis (0.0 by default)
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Integer option value is missing
IERR = 3
Float option value is missing

---

## MUSTSTART

**Python syntax**: `ierr = muststart()`

Use this function to startup pss must module from within the Python environment. This function will allo-
cate memory and initialize the pss must module environment for further commands.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_MUSTSTART
Python command syntax:
ierr = muststart()
Fortran command syntax:
CALL MAPI_INITMUST(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Failed to start pss must module

---

## MUSTSTOP

**Python syntax**: `ierr = muststop()`

Use this function to shutdown pss must module from within the Python environment.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_MUSTSTOP
Python command syntax:
ierr = muststop()
Fortran command syntax:
CALL MAPI_SHUTDOWNMUST(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## PARALLELDETAILTRANSFER

**Python syntax**: `ierr = paralleldetailtransfer(maxpowtr, sysfrom, systo, reptyp)`

Use this function to generate a detailed report on FCITC adjustments for the selected transfer.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_PARALLELDETAILTRANSFER  MAXPOWTR SYSFROM SYSTO REPTYP
Python command syntax:
ierr = paralleldetailtransfer(maxpowtr, sysfrom, systo, reptyp)
Fortran command syntax:
CALL MAPI_TSENDET(MAXPOWTR, SYSFROM, SYSTO, REPTYP, IERR)
Where:
Real MAXPOWTR
Is the maximum power transfer to be considered in this study (input;
no default allowed).
Character*32 SYSFROM
Is the subsystem From which a power transfer parallel to the current
study transfer is to be considered (input; no default allowed).
Character*32 SYSTO
Is the subsystem To which a power transfer parallel to the current
study transfer is to be considered (input; no default allowed).
Character*32 REPTYP
Is a set of strings forming a list of subsystems. There must be as
many subsystems as indicated by NUMTRANS. (input; no default al-
lowed).
REPTYP = "SUMMARY" : Provide a summary report
REPTYP = "DETAIL"
: Provide a detailed report
REPTYP = "BOTH"
: Provide both a summary report and a de-
tailed report
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer not defined
IERR = 3
Specified Subsystem not found
IERR = 4
Specified Report Type not found
IERR = 5
The maximum power transfer is missing.

---

## PARALLELFCITCSUMMARY

**Python syntax**: `ierr = parallelfcitcsummary(maxpowtr, trstep, numtrans, listtr)`

Use this function to generate a summary on FCITC adjustments for several Parallel transfers.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_PARALLELFCITCSUMMARY  MAXPOWTR TRSTEP NUMTRANS
LISTTR(1)..LISTTR(NUMTRANS)
Python command syntax:
ierr = parallelfcitcsummary(maxpowtr, trstep, numtrans, listtr)
Fortran command syntax:
CALL MAPI_TSENSUM(MAXPOWTR, TRSTEP, NUMTRANS, LISTTR, IERR)
Where:
Real MAXPOWTR
Is the maximum power transfer to be considered in this study (input;
no default allowed).
Real TRSTEP
Is the increment of power transfer for each step in this study (input;
no default allowed).
Integer NUMTRANS
(input; no default allowed).
Character*32 LISTTR (2*NUM-
TRANS)
Is a set of strings forming a list of transactions. Each transaction con-
sists of a FROM Subsystem Name followed by a TO Subsystem Name.
There must be as many sets of FROM and TO subsystem names as in-
dicated by NUMTRANS. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer not defined
IERR = 3
Max Power Transfer outside of limits
IERR = 4
Illegal Transfer Step
IERR = 5
No Subsystems Selected
IERR = 6
Specified Subsystem not found
IERR = 7
The maximum power transfer is missing.
IERR = 8
The increment of power transfer is missing.
IERR = 9
The number of subsystems is missing.
IERR = 10
One label is missing.

---

## PARALLELTRANSFERDETAIL

**Python syntax**: `ierr = paralleltransferdetail(sys1, sys2, stran, report, sysfrom, systo,`

Use this function to generate a detailed report on FCITC adjustments for a parallel transfer.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_PARALLELTRANSFERDETAIL SYS1 SYS2 STRAN REPORT SYSFROM SYSTO PTRAN
Python command syntax:
ierr = paralleltransferdetail(sys1, sys2, stran, report, sysfrom, systo,
ptran)
Fortran command syntax:
CALL MAPI_PARADETXFER(SYS1, SYS2, STRAN, REPORT, SYSFROM, SYSTO, PTRAN,
IERR)
Where:
Character*32 SYS1
Is a string identifying From Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SYS2
Is a string identifying To Subsystem Name to be used in the study
transfer. (input; no default allowed).
Real STRAN
Is the MW Transfer Level for this Study Transfer (input; no default al-
lowed).
Integer REPORT
Extent of Report (input; no default allowed).
'1'
Provide a summary report
'2'
Provide a detailed report
'3'
Provide both a summary report and a detailed
report
Character*32 SYSFROM
Is the subsystem from which a power transfer parallel to the current
study transfer is to be considered. (input; no default allowed).
Character*32 SYSTO
Is the subsystem to which a power transfer parallel to the current
study transfer is to be considered. (input; no default allowed).
Real PTRAN
Is the MW Transfer Level for the Parallel Transfer (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Study Transfer not defined
IERR = 3
Max Power Transfer outside of limits
IERR = 4
Illegal Transfer Step
IERR = 5
No Subsystems Selected
IERR = 6
Specified Subsystem not found
IERR = 7
The maximum power transfer is missing.
IERR = 8
The increment of power transfer is missing.
IERR = 9
The number of subsystems is missing.
IERR = 10
One label is missing.

---

## PRINTRPT

**Python syntax**: `ierr = printrpt(marg)`

Use this function to display a report as specified below.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_PRINTRPT  MARG
Python command syntax:
ierr = printrpt(marg)
Fortran command syntax:
CALL MAPI_PRINTRPT(MARG, IERR)
Where:
Character*20 MARG
(input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid Menu Selected - No changes made

---

## PSCASE

**Python syntax**: `ierr = pscase(dflag, csfile)`

Use this function to enter a PSSE SAV case file into pss must module.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_PSCASE  DFLAG CSFILE
Python command syntax:
ierr = pscase(dflag, csfile)
Fortran command syntax:
CALL MAPI_READSAVCASE(DFLAG, CSFILE, IERR)
Where:
Integer DFLAG
This argument is not used and kept only for backward compatibility.
(input).
Character*260 CSFILE
Is a string identifying the full pathname of the PSSE case file (.sav) to
be read. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
sav file missing, invalid name or no access
IERR = 3
No buses found

---

## RDEXCHGFILE

**Python syntax**: `ierr = rdexchgfile(dflag, exfile)`

Use this function to enter a file listing the constraints or contingencies to be excluded.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_RDEXCHGFILE  DFLAG EXFILE
Python command syntax:
ierr = rdexchgfile(dflag, exfile)
Fortran command syntax:
CALL MAPI_READEXCCHGFILE(DFLAG, EXFILE, IERR)
Where:
Integer DFLAG
This argument is not used and kept only for backward compatibility.
(input).
Character*260 EXFILE
Is a string identifying the full pathname of the excluded monitored
elements file (.exc) to be read. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Exclude file missing, invalid name or no ac-
cess
IERR = 3
Error reading exclude/change file
IERR = 4
Memory allocation error. Out of memory
IERR = 5
Exclude element(s) not recognized

---

## RDMONCONFILE

**Python syntax**: `ierr = rdmonconfile(dflag, mnfile, cnfile)`

Use this function to enter both a monitored elements file and a contingency description file. You must en-
ter a name for both files.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_RDMONCONFILE  DFLAG MNFILE CNFILE
Python command syntax:
ierr = rdmonconfile(dflag, mnfile, cnfile)
Fortran command syntax:
CALL MAPI_READMONCONFILE(DFLAG, MNFILE, CNFILE, IERR)
Where:
Integer DFLAG
This argument is not used and kept only for backward compatibility.
(input).
Character*260 MNFILE
Is a string identifying the full pathname of the monitored elements
file (.mon) to be read. (input; no default allowed).
Character*260 CNFILE
Is a string identifying the full pathname of the contingency descrip-
tion file (.con) to be read. (input; no default allowed).
Integer IERR
Is the error code (output) (output).
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Monitor file missing, invalid name or no ac-
cess
IERR = 3
Contingency file missing, invalid name or no
access
IERR = 4
Error reading Monitor/Contingency file
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Monitor file missing, invalid name or no ac-
cess
IERR = 3
Contingency file missing, invalid name or no
access
IERR = 4
No buses
IERR = 5
Setup Error

---

## RDMUSTFILES

**Python syntax**: `ierr = rdmustfiles(sbfile, mnfile, cnfile)`

Use this function to enter a subsytems definition file, a monitored elements file and a contingency descrip-
tion file. You must enter a name for all three files.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_RDMUSTFILES  SBFILE MNFILE CNFILE
Python command syntax:
ierr = rdmustfiles(sbfile, mnfile, cnfile)
Fortran command syntax:
CALL MAPI_READMUSTFILES(SBFILE, MNFILE, CNFILE, IERR)
Where:
Character*260 SBFILE
Is a string identifying the full pathname of the subsystems definition
file (.sub) to be read. (input; no default allowed).
Character*260 MNFILE
Is a string identifying the full pathname of the monitored elements
file (.mon) to be read. (input; no default allowed).
Character*260 CNFILE
Is a string identifying the full pathname of the contingency descrip-
tion file (.con) to be read. (input; no default allowed).
Integer IERR
Is the error code (output) (output).
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Subsystem file missing, invalid name or no
access
IERR = 3
Monitor file missing, invalid name or no ac-
cess
IERR = 4
Contingency file missing, invalid name or no
access
IERR = 5
Error reading SubSystem/Monitor/Contin-
gency file
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Subsystem file missing, invalid name or no
access
IERR = 3
Monitor file missing, invalid name or no ac-
cess
IERR = 4
Contingency file missing, invalid name or no
access
IERR = 5
Error reading Subsystem/Monitor/Contin-
gency file
IERR = 6
Setup Error

---

## RDSUBFILE

**Python syntax**: `ierr = rdsubfile(dflag, sbfile)`

Use this function to enter a subsystem definition file.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_RDSUBFILE  DFLAG SBFILE
Python command syntax:
ierr = rdsubfile(dflag, sbfile)
Fortran command syntax:
CALL MAPI_READSUBSYS(DFLAG, SBFILE, IERR)
Where:
Integer DFLAG
This argument is not used and kept only for backward compatibility.
(input).
Character*260 SBFILE
Is a string identifying the full pathname of the subsystem definition
file (.sub) to be read. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Subsys file missing, invalid name or no access
IERR = 3
No subsystems found

---

## READACCONTFILE

**Python syntax**: `ierr = readaccontfile(fname)`

Use this function to read an AC contingency analysis results file into the ACCONT activity.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_READACCONTFILE  FNAME
Python command syntax:
ierr = readaccontfile(fname)
Fortran command syntax:
CALL MAPI_ACCONTREAD(FNAME, IERR)
Where:
Character*260 FNAME
Is a string identifying the full pathname of the AC contingency analy-
sis results file (.acc) to be read. (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The full pathname of the AC contingency
analysis results file is missing.

---

## READRAWDATA

**Python syntax**: `ierr = readrawdata(numnam, wrfile)`

Use this function to enter a PSSE RAW case file.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_READRAWDATA  NUMNAM WRFILE
Python command syntax:
ierr = readrawdata(numnam, wrfile)
Fortran command syntax:
CALL MAPI_READRAWDATA(NUMNAM, WRFILE, IERR)
Where:
Integer NUMNAM
Set NUMNAM to read BUSES by NUMBER or NAME (input; no default
allowed).
NUMNAM = 0
read BUSES by NUMBER
NUMNAM = 1
read BUSES by NAME
Character*260 WRFILE
Is a string identifying the full pathname of the RAW case file (.raw) to
be read. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Request to read by Numbers but MUST op-
tions set to read by Names
IERR = 3
Request to read by Names but MUST options
set to read by Numbers
IERR = 4
The option to read BUSES is missing.
IERR = 5
The full pathname of the RAW case file is
missing.

---

## REAREABUS

**Python syntax**: `ierr = reareabus(busno, areano)`

Use this function to change the area assigned to a bus.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_REAREABUS  BUSNO AREANO
Python command syntax:
ierr = reareabus(busno, areano)
Fortran command syntax:
CALL MAPI_REAREA(BUSNO, AREANO, IERR)
Where:
Integer BUSNO
Number of bus to be reassigned (input; no default allowed).
Integer AREANO
Area number to which bus is to be reassigned (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Bus not found
IERR = 3
Area not found

---

## REMOVEEXCLUDES

**Python syntax**: `ierr = removeexcludes()`

Use this function to remove all excluded constraints and contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_REMOVEEXCLUDES
Python command syntax:
ierr = removeexcludes()
Fortran command syntax:
CALL MAPI_REMOVEXCLUDE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## REZONEBUS

**Python syntax**: `ierr = rezonebus(busno, zoneno)`

Use this function to change the zone assigned to a bus.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_REZONEBUS  BUSNO ZONENO
Python command syntax:
ierr = rezonebus(busno, zoneno)
Fortran command syntax:
CALL MAPI_REZONE(BUSNO, ZONENO, IERR)
Where:
Integer BUSNO
Number of bus to be reassigned (input; no default allowed).
Integer ZONENO
Zone number to which bus is to be reassigned (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Bus not found
IERR = 3
Zone not found

---

## SAVEACCONTFILE

**Python syntax**: `ierr = saveaccontfile(fname)`

Use this function to save the AC contingency analysis results to a file from the ACCONT activity.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SAVEACCONTFILE  FNAME
Python command syntax:
ierr = saveaccontfile(fname)
Fortran command syntax:
CALL MAPI_ACCONTSAVE(FNAME, IERR)
Where:
Character*260 FNAME
Is a string identifying the full pathname of the file (.acc) to which the
AC contingency analysis will be saved. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
the full pathname of the AC contingency
analysis results file is missing

---

## SAVEFLOWGATES

**Python syntax**: `ierr = saveflowgates()`

Use this function to generate a list of flowgates in a format which can be read back into MUST.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SAVEFLOWGATES
Python command syntax:
ierr = saveflowgates()
Fortran command syntax:
CALL MAPI_SAVEFGATES(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SAVESELECTEDCONTS

**Python syntax**: `ierr = saveselectedconts()`

Use this function to display the selected contingencies formatted for inclusion in a contingency definition
file.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SAVESELECTEDCONTS
Python command syntax:
ierr = saveselectedconts()
Fortran command syntax:
CALL MAPI_SAVSELCONTS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SAVESUBSYSTEMS

**Python syntax**: `ierr = savesubsystems()`

Use this function to generate a list of participating subsystems in a format which can be read back into
MUST.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SAVESUBSYSTEMS
Python command syntax:
ierr = savesubsystems()
Fortran command syntax:
CALL MAPI_SAVSUBS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SAVEXCHGFILE

**Python syntax**: `ierr = savexchgfile()`

Use this function to list all excluded constraints and contingencies in a form suitable for capturing to a file.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SAVEXCHGFILE
Python command syntax:
ierr = savexchgfile()
Fortran command syntax:
CALL MAPI_SAVEXCCHGFILE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SCEDANALYSIS

**Python syntax**: `ierr = scedanalysis(smode, merit, secur, monit, relax, ratin, cratn,`

Use this function to determine a generation pattern to minimize generation cost or remove branch over-
heating.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SCEDANALYSIS SMODE MERIT SECUR MONIT RELAX RATIN CRATN XPCNT RCONT
RPREV SCUTF SECMAR GENER LOAD PSHIFT DCLINE TOTAREA FNAME RNAME PNAME
Python command syntax:
ierr = scedanalysis(smode, merit, secur, monit, relax, ratin, cratn,
xpcnt, rcont, rprev, scutf, secmar, gener, load, pshift, dcline, totarea,
fname, rname, pname, ierr)
Fortran command syntax:
CALL MAPI_SCEDAPI(SMODE, MERIT, SECUR, MONIT, RELAX, RATIN, CRATN, XPCNT,
RCONT, RPREV, SCUTF, SECMAR, GENER, LOAD, PSHIFT, DCLINE, TOTAREA, FNAME,
RNAME, PNAME, IERR)
Where:
Integer SMODE
Enter 0 for SCED Analysis or 1 for SCBD Analysis (input; no default al-
lowed).
Integer MERIT
Enter 1 (yes) to include Merit Order or 0 (No) to ignore (input; no de-
fault allowed).
Integer SECUR
Enter 1 (yes) to include Security Constraints or 0 (No) to ignore (in-
put; no default allowed).
Integer MONIT
Enter desired Security Check: -1 to ignore; 0 for All Branches; 1 for
Monitored Branches Only (input; no default allowed).
Integer RELAX
Is the Relaxation input option (input; no default allowed).
Integer RATIN
Is the Branch Violations Rating for base case (1-12) (input; no default
allowed).
Integer CRATN
Is the option for Run Correct (input; no default allowed).
Integer XPCNT
Is the option for Run Load shedding (input; no default allowed).
Integer RCONT
Is the Branch Violations Rating for contingency case (1-12) (input; no
default allowed).
Integer RPREV
Is the option for Run Preventive case (input; no default allowed).
Real SCUTF
Is the option for Sensitivity Cutoff (input; no default allowed).
Real SECMAR
Is the Security Margin percentage(0-25) (input; no default allowed).
Integer GENER
Is the MW Controls for Generation (input; no default allowed).
Integer LOAD
Is the MW Controls for Load (input; no default allowed).
Integer PSHIFT
Is the MW Controls for Phase Shifter (input; no default allowed).
Integer DCLINE
Is the MW Controls for DC Lines (input; no default allowed).
Integer TOTAREA
Is the option for Total Area Generation Persistence (input; no default
allowed).
Character*260 FNAME
Is the full pathname of the ECDI File (input; no default allowed).
Character*260 RNAME
Is the full pathname of the BASE Result File (input).
Character*260 PNAME
Is the full pathname of the Preventive case Result File (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
SCED input option out of range (limited to 0
or 1)
IERR = 3
Merit order input option out of range (limited
to 0 or 1)
IERR = 4
Constraint option input out of range (limited
to 0 or 1)
IERR = 5
Monitor Branch input option out of range
(limited to 0 or 1)
IERR = 6
Relaxation input option out of range (limited
to 0 or 1)
IERR = 7
Base rating input option out of range (limited
to 1 through 12)
IERR = 8
Run correction input option out of range (lim-
ited to 0 or 1)
IERR = 9
Run load shedding input option out of range
(limited to 0 or 1)
IERR = 10
Contingency rating input option out of range
(limited to 1 through 12)
IERR = 11
Run preventive case input option out of range
(limited to 0 or 1)
IERR = 12
Sensitivity cutoff value out of range (limited
to 0.05 through 1.0)
IERR = 13
ECDI filename is missing
IERR = 14
Security Marge percentage out of range (lim-
ited to 0 through 25)
IERR = 15
Generation input option out of range (limited
to 0 or 1)
IERR = 16
Load input option out of range (limited to 0
or 1)
IERR = 17
Phase Shifter input option out of range (limit-
ed to 0 or 1)
IERR = 18
DC Lines input option out of range (limited to
0 or 1)
IERR = 19
Total Area Generation Persistence input op-
tion out of range (limited to 0 or 1)

---

## SELECTACTIVECONTS

**Python syntax**: `ierr = selectactiveconts()`

Use this function to select only active contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTACTIVECONTS
Python command syntax:
ierr = selectactiveconts()
Fortran command syntax:
CALL MAPI_SELCONTACTIVE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SELECTALLCONTS

**Python syntax**: `ierr = selectallconts()`

Use this function to select ALL contingencies to report.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTALLCONTS
Python command syntax:
ierr = selectallconts()
Fortran command syntax:
CALL MAPI_SELCONTALL(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SELECTCOMPLEXCONTS

**Python syntax**: `ierr = selectcomplexconts()`

Use this function to select only complex (not single branch opening) contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTCOMPLEXCONTS
Python command syntax:
ierr = selectcomplexconts()
Fortran command syntax:
CALL MAPI_SELCONTCMPLX(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SELECTCONVERGECONTS

**Python syntax**: `ierr = selectconvergeconts()`

Use this function to select only contingencies that did converge.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTCONVERGECONTS
Python command syntax:
ierr = selectconvergeconts()
Fortran command syntax:
CALL MAPI_SELCONTCONV(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SELECTDISABLEDCONTS

**Python syntax**: `ierr = selectdisabledconts()`

Use this function to select only contingencies disabled due to data errors.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTDISABLEDCONTS
Python command syntax:
ierr = selectdisabledconts()
Fortran command syntax:
CALL MAPI_SELCONTDISABLE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SELECTEXCLUDEDCONTS

**Python syntax**: `ierr = selectexcludedconts()`

Use this function to select only user excluded contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTEXCLUDEDCONTS
Python command syntax:
ierr = selectexcludedconts()
Fortran command syntax:
CALL MAPI_SELCONTEXC(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SELECTGENCONTS

**Python syntax**: `ierr = selectgenconts()`

Use this function to select only contingencies with generation adjustments.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTGENCONTS
Python command syntax:
ierr = selectgenconts()
Fortran command syntax:
CALL MAPI_SELCONTGEN(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SELECTHISEVCONTS

**Python syntax**: `ierr = selecthisevconts(sevco)`

Use this function to select only contingencies with higher severity index.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTHISEVCONTS  SEVCO
Python command syntax:
ierr = selecthisevconts(sevco)
Fortran command syntax:
CALL MAPI_SELCONTHSEV(SEVCO, IERR)
Where:
Real SEVCO
Is Severity Index. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Severity index out of range (0 - 200)
IERR = 3
Severity Index is missing.

---

## SELECTIMBALANCECONTS

**Python syntax**: `ierr = selectimbalanceconts()`

Use this function to select only imbalanced contingencies (load+gener+losses) to report.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTIMBALANCECONTS
Python command syntax:
ierr = selectimbalanceconts()
Fortran command syntax:
CALL MAPI_SELCONTIMBAL(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SELECTISLANDCONTS

**Python syntax**: `ierr = selectislandconts()`

Use this function to select only contingencies causing separations.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTISLANDCONTS
Python command syntax:
ierr = selectislandconts()
Fortran command syntax:
CALL MAPI_SELCONTISL(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SELECTLOADCONTS

**Python syntax**: `ierr = selectloadconts()`

Use this function to select only contingencies with load adjustments.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTLOADCONTS
Python command syntax:
ierr = selectloadconts()
Fortran command syntax:
CALL MAPI_SELCONTLD(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SELECTLOSEVCONTS

**Python syntax**: `ierr = selectlosevconts(sevco)`

Use this function to select only contingencies with lower severity index.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTLOSEVCONTS  SEVCO
Python command syntax:
ierr = selectlosevconts(sevco)
Fortran command syntax:
CALL MAPI_SELCONTLSEV(SEVCO, IERR)
Where:
Real SEVCO
Is severity index. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Severity index out of range (0 - 200)
IERR = 3
Severity Index is missing.

---

## SELECTNOTCONVERGECONTS

**Python syntax**: `ierr = selectnotconvergeconts()`

Use this function to select only contingencies that did not converge.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTNOTCONVERGECONTS
Python command syntax:
ierr = selectnotconvergeconts()
Fortran command syntax:
CALL MAPI_SELCONTNCONV(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SELECTNOVIOLCONTS

**Python syntax**: `ierr = selectnoviolconts()`

Use this function to select only contingencies without violations.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTNOVIOLCONTS
Python command syntax:
ierr = selectnoviolconts()
Fortran command syntax:
CALL MAPI_SELCONTNOVIOL(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SELECTSINGLEBRANCHCONTS

**Python syntax**: `ierr = selectsinglebranchconts()`

Use this function to select only single branch contingencies opening without islands.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTSINGLEBRANCHCONTS
Python command syntax:
ierr = selectsinglebranchconts()
Fortran command syntax:
CALL MAPI_SELCONTSINGLE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SELECTSPECIFICCONTS

**Python syntax**: `ierr = selectspecificconts(numconts, contlist)`

Use this function to select only specified contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTSPECIFICCONTS  NUMCONTS CONTLIST(1)..CONTLIST(NUMCONTS)
Python command syntax:
ierr = selectspecificconts(numconts, contlist)
Fortran command syntax:
CALL MAPI_SELCONTSPEC(NUMCONTS, CONTLIST, IERR)
Where:
Integer NUMCONTS
Is the number of contingencies to be included in CONTLIST (input; no
default allowed).
Integer CONTLIST
Is a set of integers forming a list of contingency numbers. There must
be as many contingencies as indicated by NUMCONTS. (input; no de-
fault allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of contingencies is missing.
IERR = 3
One label of contingencies is missing.

---

## SELECTVIOLCONTS

**Python syntax**: `ierr = selectviolconts()`

Use this function to select only contingencies with violations.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SELECTVIOLCONTS
Python command syntax:
ierr = selectviolconts()
Fortran command syntax:
CALL MAPI_SELCONTVIOL(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SETEXCLUDEDBRANCHES

**Python syntax**: `ierr = setexcludedbranches(numbra, listbra)`

Use this function to exclude branches by from bus, to bus and exclusion option.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_SETEXCLUDEDBRANCHES  NUMBRA LISTBRA(1)..LISTBRA(NUMBRA)
Python command syntax:
ierr = setexcludedbranches(numbra, listbra)
Fortran command syntax:
CALL MAPI_SETEXCLUDEDBRANCHES(NUMBRA, LISTBRA, IERR)
Where:
Integer NUMBRA
(input; no default allowed).
Character*32 LISTBRA (4*NUM-
BRA)
Is a set of strings forming a list of excluded branches. Each branch
consists of a FROM bus followed by a TO bus followed by a Circuit ID
and Exclusion Option index. There must be as many sets of FROM TO
Exclusion Option as indicated by NUMMONEL. (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of monitored elements is miss-
ing.
IERR = 3
One branch label is missing.

---

## SETEXCLUDEDCONTINGENCIES

**Python syntax**: `ierr = setexcludedcontingencies(numconts, contlist)`

Use this function to exclude contingencies by contingency ID.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_SETEXCLUDEDCONTS  NUMCONTS CONTLIST(1)..CONTLIST(NUMCONTS)
Python command syntax:
ierr = setexcludedcontingencies(numconts, contlist)
Fortran command syntax:
CALL MAPI_SETEXCLUDEDCONTS(NUMCONTS, CONTLIST, IERR)
Where:
Integer NUMCONTS
Is the number of contingencies to be included in CONTLIST (input; no
default allowed).
Integer CONTLIST
Is a set of integers forming a list of contingency numbers. There must
be as many contingencies as indicated by NUMCONTS. (input; no de-
fault allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of contingencies is missing.
IERR = 3
One of Contingency Id is missing.

---

## SETEXCLUDEDFLOWGATES

**Python syntax**: `ierr = setexcludedflowgates(numfgates, listfgates)`

Use this function to exclude flowgates by flowgate ID
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_SETEXCLUDEDFGATES  NUMFGATES LISTFGATES(1)..LISTFGATES(NUMFGATES)
Python command syntax:
ierr = setexcludedflowgates(numfgates, listfgates)
Fortran command syntax:
CALL MAPI_SETEXCLUDEDFGATES(NUMFGATES, LISTFGATES, IERR)
Where:
Integer NUMFGATES
Is the number of excluded flowgates to be included in LISTFGATES
(input; no default allowed).
Integer LISTFGATES
Is a set of integers forming a list of flowgate ID's. There must be as
many flowgates as indicated by NUMFGATES. (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of flowgate IDs is missing.
IERR = 3
One of the flowgate IDs is missing.

---

## SETEXCLUDEDINTERFACES

**Python syntax**: `ierr = setexcludedinterfaces(numinter, listinter)`

Use this function to exclude interfaces by interface ID and exclusion option
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_SETEXCLUDEDINTERS  NUMINTER LISTINTER(1)..LISTINTER(NUMINTER)
Python command syntax:
ierr = setexcludedinterfaces(numinter, listinter)
Fortran command syntax:
CALL MAPI_SETEXCLUDEDINTERS(NUMINTER, LISTINTER, IERR)
Where:
Integer NUMINTER
Is the number of excluded interfaces to be included in LISTML (input;
no default allowed).
Integer LISTINTER (2*NUMINTER)
Is a set of integers forming a list of interface ID's followed by ex-
clusion option index. There must be as many sets of interface ID to
Exclusion Option as indicated by NUMINTER. (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of interfaces is missing.
IERR = 3
One of Interface Id is missing.

---

## SETEXCLUDEDVOLTAGEBUSES

**Python syntax**: `ierr = setexcludedbuses(numbus, listbus)`

Use this function to exclude Voltage Buses by bus ID and exclusion option
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_SETEXCLUDEDBUSES  NUMBUS LISTBUS(1)..LISTBUS(NUMBUS)
Python command syntax:
ierr = setexcludedbuses(numbus, listbus)
Fortran command syntax:
CALL MAPI_SETEXCLUDEDBUSES(NUMBUS, LISTBUS, IERR)
Where:
Integer NUMBUS
Is the number of excluded voltage buses to be included in LISTML (in-
put; no default allowed).
Integer LISTBUS (2*NUMBUS)
Is a set of integers forming a list of voltage bus ID's followed by ex-
clusion option index. There must be as many sets of voltage bus ID
to Exclusion Option as indicated by NUMBUS. (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
The number of voltage bus IDs is missing.
IERR = 3
One of the voltage bus IDs is missing.

---

## SGLACFCITC

**Python syntax**: `ierr = sglacfcitc(sys1, sys2, transfer, options, actoln)`

Use this function to calculation the effects of a Single AC FCITC Transfer
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_SGLACFCITC SYS1 SYS2 TRANSFER OPTSI(1)..OPTS(5) ACTOLN
Python command syntax:
ierr = sglacfcitc(sys1, sys2, transfer, options, actoln)
Fortran command syntax:
CALL MAPI_SGLACFCITC(SYS1, SYS2, TRANSFER, OPTIONS, ACTOLN, IERR)
Where:
Character*32 SYS1
Is a string identifying From Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SYS2
Is a string identifying To Subsystem Name to be used in the study
transfer. (input; no default allowed).
Real TRANSFER
Is the MW Transfer Level for this Study Transfer (input; no default al-
lowed).
Integer OPTIONS (5)
array of 5 elements specifying calculation options(input).
OPTIONS(1)
FCITC report format (2 by default)
OPTIONS(1) = 1
Standard Report
OPTIONS(1) = 2
Wide Report (Spreadsheet format)
OPTIONS(2)
Maximum number violations to verify using
AC (5 by default)
OPTIONS(2) > n
Number of DC violations to consider
OPTIONS(3)
Apply non-divergent LF (0 by default)
OPTIONS(3) = 0
never
OPTIONS(3) = 1
always
OPTIONS(3) = 2
only if regular diverged
OPTIONS(4)
AC LF method (0 by default)
OPTIONS(4) = 1
Newton
OPTIONS(4) = 2
Decoupled
OPTIONS(5)
Report removed violations with FCITC report
(0 by default)
OPTIONS(5) = 0
no
OPTIONS(5) = 1
yes
Real ACTOLN (1)
array of 1 elements specifying Tolerance to check study transfer
(MW)(input).
ACTOLN(1)
AC load flow tolerance level(MW) (10.0 by
default)
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Option is missing or invalid

---

## SGLDCFCITC

**Python syntax**: `ierr = sgldcfcitc(sys1, sys2, transfer, options, maxtr, nummonel, listml)`

Use this function to calculation the effects of a Single Linear FCITC Transfer
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_SGLDCFCITC SYS1 SYS2 TRANSFER OPTSI(1)..OPTS(9) MAXTR, NUMMONEL,
LISTML(1)..LISTML(NUMMONEL)
Python command syntax:
ierr = sgldcfcitc(sys1, sys2, transfer, options, maxtr, nummonel, listml)
Fortran command syntax:
CALL MAPI_SGLDCFCITC(SYS1, SYS2, TRANSFER, OPTIONS, MAXTR, NUMMONEL,
LISTML, IERR)
Where:
Character*32 SYS1
Is a string identifying From Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SYS2
Is a string identifying To Subsystem Name to be used in the study
transfer. (input; no default allowed).
Real TRANSFER
Is the MW Transfer Level for this Study Transfer (input; no default al-
lowed).
Integer OPTIONS (8)
array of 8 elements specifying calculation options(input).
OPTIONS(1)
FCITC report format (2 by default)
OPTIONS(1) = 1
2 Line report
OPTIONS(1) = 2
Wide Report (Spreadsheet format)
OPTIONS(1) = 3
TLTG Report
OPTIONS(1) = 4
Wide Report (Old format)
OPTIONS(2)
Report FCITC violations (0 by default)
OPTIONS(2) = 0
no
OPTIONS(2) = 1
yes
OPTIONS(3)
Report Export level (0 by default)
OPTIONS(3) = 0
no
OPTIONS(3) = 1
yes
OPTIONS(4)
Report Import level (0 by default)
OPTIONS(4) = 0
no
OPTIONS(4) = 1
yes
OPTIONS(5)
Add subsystems adjustments detailed report
(0 by default)
OPTIONS(5) = 0
no
OPTIONS(5) = 1
yes
OPTIONS(6)
Add separate report for basecase (0 by de-
fault)
OPTIONS(6) = 0
no
OPTIONS(6) = 1
yes
OPTIONS(7)
Report removed violations with FCITC report
(0 by default)
OPTIONS(7) = 0
no
OPTIONS(7) = 1
yes
OPTIONS(8)
Report Flowgates/Interfaces flows (0 by de-
fault)
OPTIONS(8) = 0
no
OPTIONS(8) = 1
interfaces
OPTIONS(8) = 2
flowgates
Real MAXTR (1)
array of 1 elements specifying Subsystems adjustments detailed re-
port(input).
MAXTR(1)
Maximum transfer level to consider (MW). Ig-
nored if OPTION(5) = 0 (100.0 by default)
Integer NUMMONEL
Is the number of flowgates/interfaces to be included in LISTML (in-
put; no default allowed).
Character*12 LISTML
Is a set of strings forming a list of flowgate IDs or interface names.
There must be as many flowgates/interfaces as indicated in NUM-
MONEL. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Integer Option is missing or invalid
IERR = 3
Float Value is missing or invalid
IERR = 4
Flowgate/Interface not found
IERR = 5
Flowgate/Interface list missing entries

---

## SHOWPARAMS

**Python syntax**: `ierr = showparams(menunm)`

Use this function to display all of the option parameters currently in use for any given menu in pss must
module.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SHOWPARAMS  MENUNM
Python command syntax:
ierr = showparams(menunm)
Fortran command syntax:
CALL MAPI_SHOWPARMS(MENUNM, IERR)
Where:
Character*20 MENUNM
Is a string identifying which menu you wish to display. Acceptable
entries are: (input; no default allowed).
MENUNM = MAINOP-
TIONS
General program setting options
MENUNM = LFADJOP-
TIONS
Load Flow Adjustment options
MENUNM = LFGENOP-
TIONS
Generator Var Limits Checking options
MENUNM = LFSOLOP-
TIONS
AC Load Flow Solution options
MENUNM = LFADVOP-
TIONS
Advanced Load Flow Solution options
MENUNM =
CONSTROPTS
LP/OPF Constraint/Contingency options
MENUNM = MUSTOP-
TIONS
MUST Run time solution options
MENUNM = ACVEROP-
TIONS
AC verification options
MENUNM = TRAN-
VIOLOPTS
FCITC Violations report format options
MENUNM = ACCON-
TOPTS
AC Contingency analysis options
MENUNM = CONTOP-
TS
Contingency reporting options
MENUNM = TRANIM-
POPTS
Transfer impact analysis Options
MENUNM = TRGENOP-
TS
Generation worst dispatch options
MENUNM = VOLTA-
GEOPTS
Voltage violations with respect to specified
limits
MENUNM = BRANRE-
POPTS
Branch violations (MW) and impact report
analysis options
MENUNM = BRANAM-
POPTS
Branch violations (MVA) and impact report
analysis options
MENUNM = FGATERE-
POPTS
Flowgate violations and impact report analy-
sis options
MENUNM = INTRRE-
POPTS
Interface violations and impact report analy-
sis options
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Invalid Menu Selected - No changes made

---

## SUBSYSTEMS

**Python syntax**: `ierr = subsystems()`

Use this function to generate a subsystem report.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SUBSYSTEMS
Python command syntax:
ierr = subsystems()
Fortran command syntax:
CALL MAPI_SYSTEMS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SUMMARYCONTINGENCIES

**Python syntax**: `ierr = summarycontingencies()`

Use this function to display a summary of the selected contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SUMMARYCONTINGENCIES
Python command syntax:
ierr = summarycontingencies()
Fortran command syntax:
CALL MAPI_SUMSELCONTS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## SWINGBUSES

**Python syntax**: `ierr = swingbuses()`

Use this function to a report of swing buses.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_SWINGBUSES
Python command syntax:
ierr = swingbuses()
Fortran command syntax:
CALL MAPI_SWINGBUSES(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Error in obtaining list

---

## VIOLSELCONTINGENCIES

**Python syntax**: `ierr = violselcontingencies()`

Use this function to report the violations by selected contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_VIOLSELCONTINGENCIES
Python command syntax:
ierr = violselcontingencies()
Fortran command syntax:
CALL MAPI_VIOLSELCONTS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## WRITEEXCLUDES

**Python syntax**: `ierr = writeexcludes(out, ofile)`

Use this function to write all excluded constraints and contingencies.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_WRITEEXCLUDES OUT OFILE
Python command syntax:
ierr = writeexcludes(out, ofile)
Fortran command syntax:
CALL MAPI_WRITEEXCLUDES(OUT, OFILE, IERR)
Where:
Integer OUT
selection option (input; 1 by default).
OUT = 0
direct output to the data file specified by
OFILE
OUT = 1
direct output to the report window
Character*260 OFILE
name of the output file (when OUT is 0) (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
prerequisite requirements for API are not met
IERR = 2
invalid OUT value
IERR = 3
error opening OFILE

---

## WRITERAWDATA

**Python syntax**: `ierr = writerawdata(numnam, wrfile)`

Use this function to WRITE a PSSE RAW case file from the current MUST data.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_WRITERAWDATA  NUMNAM WRFILE
Python command syntax:
ierr = writerawdata(numnam, wrfile)
Fortran command syntax:
CALL MAPI_WRITERAWDATA(NUMNAM, WRFILE, IERR)
Where:
integer NUMNAM
Set NUMNAM to write BUSES by NUMBER or NAME (input; no default
allowed).
NUMNAM = 0
write BUSES by NUMBER
NUMNAM = 1
write BUSES by NAME
Character*260 WRFILE
Is a string identifying the full pathname of the RAW case file (.raw) to
be written. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Cannot write RAW file with busnamgen on
IERR = 3
The option to to write BUSES by NUMBER or
NAME is missing.
IERR = 4
The name of the output file is missing

---

## ZONEBUBBLE

**Python syntax**: `ierr = zonebubble(sys1, sys2, transfer)`

Use this function to update values for the Zone Bubble Diagram.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_ZONEBUBBLE SYS1, SYS2, TRANSFER
Python command syntax:
ierr = zonebubble(sys1, sys2, transfer)
Fortran command syntax:
CALL MAPI_UPDZONEBUBL(SYS1, SYS2, TRANSFER, IERR)
Where:
Character*32 SYS1
Is a string identifying From Subsystem Name to be used in the study
transfer. (input; no default allowed).
Character*32 SYS2
Is a string identifying To Subsystem Name to be used in the study
transfer. (input; no default allowed).
Real TRANSFER
Is the MW Transfer Level for this Study Transfer (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Subsystem(s) missing
IERR = 3
No transfer value
IERR = 4
Subsystem(s) not valid
IERR = 5
Sending subsystem already selected
IERR = 6
Overlapping systems

---

## ZONESINAREAS

**Python syntax**: `ierr = zonesinareas()`

Use this function to a report of zones in areas.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_ZONESINAREAS
Python command syntax:
ierr = zonesinareas()
Fortran command syntax:
CALL MAPI_ZONESINAREAS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## ZONESUMMARY

**Python syntax**: `ierr = zonesummary()`

Use this function to generate an zone summary report.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_ZONESUMMARY
Python command syntax:
ierr = zonesummary()
Fortran command syntax:
CALL MAPI_ZONESUMMARY(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Prerequisite requirements for function not
met

---

## GETAUTOBUBBLE

**Python syntax**: `getautobubble(numbubble, bubbleinx)`

23.2. MUST Data Retrieval
These API routines return data and results of MUST operations.
These routines do not record themselves when called with recording enabled.
23.2.1. GETAUTOBUBBLE
Use this API to return the numbers for the given area or zone.
This API routine was first introduced in release 36.0.0.
Python command syntax:
getautobubble(numbubble, bubbleinx)
Fortran command syntax:
CALL MAPI_GETAUTOBUBBLE(NUMBUBBLE, BUBBLEINX)
Where:
Integer NUMBUBBLE
(input).
Integer BUBBLEINX
(input).

---

## GETEXCLUDEDBRANCHES

**Python syntax**: `frombus, tobus, cktid, excopt = getexcludedbranches()`

Use this function to get list of exclude branches.
This API routine was first introduced in release 35.1.0.
Python command syntax:
frombus, tobus, cktid, excopt = getexcludedbranches()
Fortran command syntax:
CALL MAPI_GETEXCLUDEDBRANCHES(NUMBRA, FROMBUS, TOBUS, CKTID, EXCOPT,
NUMRETBRA)
Where:
Integer NUMBRA
declared size of output arrays
Integer FROMBUS (NUMBRA)
Is an array of Excluded Branch From Buses (output).
Integer TOBUS (NUMBRA)
Is an array of Excluded Branch To Buses (output).
Character*2 CKTID (NUMBRA)
Is an array of Excluded Branch To Circuit ID's (output).
Integer EXCOPT (NUMBRA)
Is an array of Excluded Branch To Exclusion Options (output).
Integer NUMRETBRA
number of excluded branches returned (output).

---

## GETEXCLUDEDCONTINGENCIES

**Python syntax**: `contid,numretcont = getexcludedcontingencies()`

Use this function to get list of exclude contingencies.
This API routine was first introduced in release 35.1.0.
Python command syntax:
contid,numretcont = getexcludedcontingencies()
Fortran command syntax:
CALL MAPI_GETEXCLUDEDCONTS(NUMCONT, CONTID, NUMRETCONT)
Where:
Integer NUMCONT
declared size of NAMES
Integer CONTID (NUMCONT)
Is an array of Excluded Contingency Id's (output).
Integer NUMRETCONT
number of libraries returned (output).

---

## GETEXCLUDEDFLOWGATES

**Python syntax**: `listfgates = getexcludedflowgates()`

Use this function to get list of exclude flowgates.
This API routine was first introduced in release 35.1.0.
Python command syntax:
listfgates = getexcludedflowgates()
Fortran command syntax:
CALL MAPI_GETEXCLUDEDFGATES(NUMFGATE, LISTFGATES, NUMRETFGATE)
Where:
Integer NUMFGATE
declared size of LISTFGATES
Integer LISTFGATES (NUMFGATE)
Is an array of Excluded Flowgates Id's (output).
Integer NUMRETFGATE
number of excluded flowgates returned (output).

---

## GETEXCLUDEDINTERFACES

**Python syntax**: `interfaceid, excopt = getexcludedinterfaces()`

Use this function to get list of exclude interfaces.
This API routine was first introduced in release 35.1.0.
Python command syntax:
interfaceid, excopt = getexcludedinterfaces()
Fortran command syntax:
CALL MAPI_GETEXCLUDEDINTERS(NUMINTER, INTERFACEID, EXCOPT, NUMRETINTER)
Where:
Integer NUMINTER
declared size of output arrays
Integer INTERFACEID (NUMINTER)
Is an array of Excluded Interface Id's (output).
Integer EXCOPT (NUMINTER)
Is an array of Excluded Interface Exclusion Option Index's (output).
Integer NUMRETINTER
number of libraries returned (output).

---

## GETEXCLUDEDVOLTAGEBUSES

**Python syntax**: `busid, excopt = getexcludedvoltagebuses()`

Use this function to get list of exclude voltagebuses.
This API routine was first introduced in release 35.1.0.
Python command syntax:
busid, excopt = getexcludedvoltagebuses()
Fortran command syntax:
CALL MAPI_GETEXCLUDEDBUSES(NUMBUS, BUSID, EXCOPT, NUMRETBUS)
Where:
Integer NUMBUS
declared size of output arrays
Integer BUSID (NUMBUS)
Is an array of Excluded Voltage Bus Id's (output).
Integer EXCOPT (NUMBUS)
Is an array of Excluded Voltage Bus Exclusion Option Index's (output).
Integer NUMRETBUS
number of libraries returned (output).

---

## GETFINALBALANCE

**Python syntax**: `ierr, finalbalflow  = getfinalbalance(azindex)`

Use this API to return the value of the final balance flow for the given area or zone.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, finalbalflow  = getfinalbalance(azindex)
Fortran command syntax:
CALL MAPI_GETFINALBAL(AZINDEX, FINALBALFLOW, IERR)
Where:
Integer AZINDEX
Area/Zone Number (input).
Real FINALBALFLOW
Final Balance Flow (output).
Integer IERR
error code (output).
IERR = 0
No error; Final Flow Value returned
IERR = 1
Final Balance Flow not calculated; Check pre-
requisite requirements for function
IERR = 2
Input Area/Zone Number not found

---

## GETFINALFLOW

**Python syntax**: `ierr, finalflow  = getfinalflow(azindexfrom, azindexto)`

Use this API to return the value of the final flow between two given areas or zones.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, finalflow  = getfinalflow(azindexfrom, azindexto)
Fortran command syntax:
CALL MAPI_GETFINALFLOW(AZINDEXFROM, AZINDEXTO, FINALFLOW, IERR)
Where:
Integer AZINDEXFROM
From Area/Zone Number (input).
Integer AZINDEXTO
To Area/Zone Number (input).
Real FINALFLOW
Final Flow Between From and To Areas/Zones (output).
Integer IERR
error code (output).
IERR = 0
No error; Final Flow Value returned
IERR = 1
Final Flow not calculated; Check prerequisite
requirements for function
IERR = 2
Input Area/Zone Number(s) not found
IERR = 3
Connection Between Given Input Area/Zone
Number(s) not found

---

## GETIDOFCONTINGENCYBYNAME

**Python syntax**: `ierr, id  = getidofcontingencybyname(name)`

Use this API to return the contingency id by name .
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, id  = getidofcontingencybyname(name)
Fortran command syntax:
CALL MAPI_GETIDOFCONTINGENCYBYNAME(ID, NAME, IERR)
Where:
Integer ID
Contingency id (output).
Character*12 NAME
Contingency name (input).
Integer IERR
error code (output).
IERR = 0
No error; 'ID' returned
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Contingency not found; 'ID' unchanged

---

## GETIDOFFLOWGATEBYNAME

**Python syntax**: `ierr, id  = getidofflowgatebyname(name)`

Use this API to return the flowgate id by name .
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, id  = getidofflowgatebyname(name)
Fortran command syntax:
CALL MAPI_GETIDOFFLOWGATEBYNAME(ID, NAME, IERR)
Where:
Integer ID
Flowgate id (output).
Character*12 NAME
Flowgate name (input).
Integer IERR
error code (output).
IERR = 0
No error; 'ID' returned
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Flowgate not found; 'ID' unchanged

---

## GETIDOFINTERFACEBYNAME

**Python syntax**: `ierr, id  = getidofinterfacebyname(name)`

Use this API to return the interface id by name .
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, id  = getidofinterfacebyname(name)
Fortran command syntax:
CALL MAPI_GETIDOFINTERFACEBYNAME(ID, NAME, IERR)
Where:
Integer ID
Interface id (output).
Character*12 NAME
Interface name (input).
Integer IERR
error code (output).
IERR = 0
No error; 'ID' returned
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Interface not found; 'ID' unchanged

---

## GETIDOFVOLTAGEBUSBYNAME

**Python syntax**: `ierr, id  = getidofvoltagebusbyname(name)`

Use this API to return the voltage bus id by name .
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, id  = getidofvoltagebusbyname(name)
Fortran command syntax:
CALL MAPI_GETIDOFVOLTAGEBUSBYNAME(ID, NAME, IERR)
Where:
Integer ID
Voltage bus id (output).
Character*12 NAME
Voltage bus name (input).
Integer IERR
error code (output).
IERR = 0
No error; 'ID' returned
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Voltage bus not found; 'ID' unchanged

---

## GETINITBALANCE

**Python syntax**: `ierr, initbalflow  = getinitbalance(azindex)`

Use this API to return the value of the initial balance flow for the given area or zone.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, initbalflow  = getinitbalance(azindex)
Fortran command syntax:
CALL MAPI_GETINITBAL(AZINDEX, INITBALFLOW, IERR)
Where:
Integer AZINDEX
Area/Zone Number (input).
Real INITBALFLOW
Initial Balance Flow (output).
Integer IERR
error code (output).
IERR = 0
No error; Initial Flow Value returned
IERR = 1
Initial Balance Flow not calculated; Check pre-
requisite requirements for function
IERR = 2
Input Area/Zone Number not found

---

## GETINITIALFLOW

**Python syntax**: `ierr, initialflow  = getinitialflow(azindexfrom, azindexto)`

Use this API to return the value of the initial flow between two given areas or zones.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, initialflow  = getinitialflow(azindexfrom, azindexto)
Fortran command syntax:
CALL MAPI_GETINITFLOW(AZINDEXFROM, AZINDEXTO, INITIALFLOW, IERR)
Where:
Integer AZINDEXFROM
From Area/Zone Number (input).
Integer AZINDEXTO
To Area/Zone Number (input).
Real INITIALFLOW
Initial Flow Between From and To Areas/Zones (output).
Integer IERR
error code (output).
IERR = 0
No error; Initial Flow Value returned
IERR = 1
Initial Flow not calculated; Check prerequisite
requirements for function
IERR = 2
Input Area/Zone Number(s) not found
IERR = 3
Connection Between Given Input Area/Zone
Number(s) not found

---

## GETIPFFACTOR

**Python syntax**: `ierr, ipff  = getipffactor(azindexfrom, azindexto)`

Use this API to return the IPF Factor between two given areas or zones.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ipff  = getipffactor(azindexfrom, azindexto)
Fortran command syntax:
CALL MAPI_GETIPFFACTOR(AZINDEXFROM, AZINDEXTO, IPFF, IERR)
Where:
Integer AZINDEXFROM
From Area/Zone Number (input).
Integer AZINDEXTO
To Area/Zone Number (input).
Real IPFF
IPF Factor Between From and To Areas/Zones (output).
Integer IERR
error code (output).
IERR = 0
No error; Final Flow Value returned
IERR = 1
Final Flow not calculated; Check prerequisite
requirements for function
IERR = 2
Input Area/Zone Number(s) not found
IERR = 3
Connection Between Given Input Area/Zone
Number(s) not found

---

## GETNAMEOFCONTINGENCYBYID

**Python syntax**: `ierr, name  = getnameofcontingencybyname(id)`

Use this API to return the contingency name by id .
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, name  = getnameofcontingencybyname(id)
Fortran command syntax:
CALL MAPI_GETNAMEOFCONTINGENCYBYID(ID, NAME, IERR)
Where:
Integer ID
Contingency id (input).
Character*12 NAME
Contingency name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'NAME' returned
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Contingency id is out of index; 'NAME' un-
changed

---

## GETNAMEOFFLOWGATEBYID

**Python syntax**: `ierr, name  = getnameofflowgatebyname(id)`

Use this API to return the flowgate name by id .
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, name  = getnameofflowgatebyname(id)
Fortran command syntax:
CALL MAPI_GETNAMEOFFLOWGATEBYID(ID, NAME, IERR)
Where:
Integer ID
Flowgate id (input).
Character*12 NAME
Flowgate name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'NAME' returned
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Flowgate not found; 'NAME' unchanged

---

## GETNAMEOFINTERFACEBYID

**Python syntax**: `ierr, name  = getnameofinterfacebyname(id)`

Use this API to return the interface name by id .
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, name  = getnameofinterfacebyname(id)
Fortran command syntax:
CALL MAPI_GETNAMEOFINTERFACEBYID(ID, NAME, IERR)
Where:
Integer ID
Interface id (input).
Character*12 NAME
Interface name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'NAME' returned
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Interface id is out of index; 'NAME' un-
changed

---

## GETNAMEOFVOLTAGEBUSBYID

**Python syntax**: `ierr, name  = getnameofvoltagebusbyname(id)`

Use this API to return the voltage bus name by id .
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, name  = getnameofvoltagebusbyname(id)
Fortran command syntax:
CALL MAPI_GETNAMEOFVOLTAGEBUSBYID(ID, NAME, IERR)
Where:
Integer ID
Voltage Bus id (input).
Character*12 NAME
Voltage bus name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'NAME' returned
IERR = 1
Prerequisite requirements for function not
met
IERR = 2
Voltage bus not found; 'NAME' unchanged

---

## GETNUMAUTOBUBBLE

**Python syntax**: `numbubble = getnumautobubble()`

Use this API to return the numbers for the given area or zone.
This API routine was first introduced in release 36.0.0.
Python command syntax:
numbubble = getnumautobubble()
Fortran command syntax:
CALL MAPI_GETNUMAUTOBUBBLE(NUMBUBBLE)
Where:
Integer NUMBUBBLE
Number of areas/zones in the bubble diagram (output).

---

## GETNUMOFEXCLUDEDBRANCHES

**Python syntax**: `numbra = getnumofexcludedbranches()`

Use this API to return the number of excluded branches.
This API routine was first introduced in release 35.1.0.
Python command syntax:
numbra = getnumofexcludedbranches()
Fortran command syntax:
CALL MAPI_GETNUMOFEXCBRA(NUMBRA)
Where:
Integer NUMBRA
number of excluded branches (output).

---

## GETNUMOFEXCLUDEDCONTINGENCIES

**Python syntax**: `numcont = getnumofexcludedcontingencies()`

Use this API to return the number of excluded contingencies.
This API routine was first introduced in release 35.1.0.
Python command syntax:
numcont = getnumofexcludedcontingencies()
Fortran command syntax:
CALL MAPI_GETNUMOFEXCCONT(NUMCONT)
Where:
Integer NUMCONT
number of Excluded Contingencies (output).

---

## GETNUMOFEXCLUDEDFLOWGATES

**Python syntax**: `numfgate = getnumofexcludedflowgates()`

Use this API to return the number of excluded flowgates.
This API routine was first introduced in release 35.1.0.
Python command syntax:
numfgate = getnumofexcludedflowgates()
Fortran command syntax:
CALL MAPI_GETNUMOFEXCFGATE(NUMFGATE)
Where:
Integer NUMFGATE
number of Excluded Flowgates (output).

---

## GETNUMOFEXCLUDEDINTERFACES

**Python syntax**: `numinter = getnumofexcludedinterfaces()`

Use this API to return the number of excluded interfaces.
This API routine was first introduced in release 35.1.0.
Python command syntax:
numinter = getnumofexcludedinterfaces()
Fortran command syntax:
CALL MAPI_GETNUMOFEXCINTER(NUMINTER)
Where:
Integer NUMINTER
number of Excluded Interfaces (output).

---

## GETNUMOFEXCLUDEDVOLTAGEBUSES

**Python syntax**: `numbus = getnumofexcludedvoltagebuses()`

Use this API to return the number of excluded ac voltage buses.
This API routine was first introduced in release 35.1.0.
Python command syntax:
numbus = getnumofexcludedvoltagebuses()
Fortran command syntax:
CALL MAPI_GETNUMOFEXCBUS(NUMBUS)
Where:
Integer NUMBUS
number of excluded Ac Voltage Buses (output).

---

## GETTPFBALANCE

**Python syntax**: `ierr, tpfbalflow  = gettpfbalance(azindex)`

Use this API to return the value of the TPF factor for the given area or zone .
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, tpfbalflow  = gettpfbalance(azindex)
Fortran command syntax:
CALL MAPI_GETTPFBAL(AZINDEX, TPFBALFLOW, IERR)
Where:
Integer AZINDEX
Area/Zone Number (input).
Real TPFBALFLOW
TPF Factor (output).
Integer IERR
error code (output).
IERR = 0
No error; TPF Factor returned
IERR = 1
TPF Factor not calculated; Check prerequisite
requirements for function
IERR = 2
Input Area/Zone Number not found

---

## MUSTRESULTSEXIST

**Python syntax**: `ierr = mustresultsexist()`

Use this API to if ALA/MUST bubble results exist in the ALA/MUST engine.
This API routine was first introduced in release 35.6.0.
Python command syntax:
ierr = mustresultsexist()
Fortran command syntax:
CALL MAPI_MUSTRESULTSEXIST(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
ALA/MUST results exist
IERR = 1
ALA/MUST results do NOT ssssexist
Chapter 24
PSSDYNMDL Module
This chapter defines API routines that are used for Dynamic Simulation User-written Model writing.
Please note that these routines are members of the pssdynmdl Python extension module, not psspy. They
are not recordable. They cannot be used in automation files. They can only be used for dynamics models.
For Fortran users, include in your code the module PSSDM, i.e.:
USE PSSDM

---

