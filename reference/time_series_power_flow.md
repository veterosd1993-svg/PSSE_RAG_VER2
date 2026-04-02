# Chapter 7. Time Series Power Flow

Total functions: 18

---

## IMPOSEPROFILE

**Python syntax**: `ierr = imposeprofile(profilename,options,chaarg, dfaxfile, infile)`

7.1. Time Series Power Flow Operation
Use this API to impose generation/load at the given time point on profile curves.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_IMPOSEPROFILE PROFILENAME OPTIONS(1) OPTIONS(2)  CHAARG DFAXFILE
INFILE
Python command syntax:
ierr = imposeprofile(profilename,options,chaarg, dfaxfile, infile)
Fortran command syntax:
CALL IMPOSEPROFILE(PROFILENAME, OPTIONS,CHAARG, DFAXFILE, INFILE, IERR)
Where:
integer PROFILENAME
Is the name of the profile (input).
Integer OPTIONS (2)
array of elements specifying integer options(input).
OPTIONS(1)
time point (1 by default)
OPTIONS(2)
generation dispatch flag
OPTIONS(2) = 0
disable generation dispatch
OPTIONS(2) = 1
enable generation dispatch
character*32 CHAARG
generation dispatch system (input; blank by default).
character*260 DFAXFILE
name of the Distribution Factor Data file (input; no default allowed).
(input; blank by default).
character*260 INFILE
name of the Unit Inertia and Governor Data File (input; blank by de-
fault). (input; blank by default).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Invalid OPTIONS
IERR = 2
Generators are converted
IERR = 3
Topology error: bus(es) with bus type code
and series element status inconsistencies
IERR = 4
buses in island(s) without a swing bus; use
activity TREE
IERR = 5
No profile curve sets defined
IERR = 6
Profile curve set not found
IERR = 7
No profile curves defined in profile curve set
IERR = 8
Time point not found in the profile curve set
IERR = 9
Profiles not defined
IERR = 10
Dispatch system not defined
IERR = 11
Too many islands in base case
IERR = 21
file DFXFILE is not in the form of a PSSE 25 or
later DFAX file; run DFAX
IERR = 22
monitored elements exceed limit when
adding multi-section line members
IERR = 52
Error opening Distribution Factor Data File
IERR = 54
Error opening Unit Inertia and Governor Data
File
IERR = 56
Prerequisite requirements for API are not met

---

## TSPF

**Python syntax**: `ierr = tspf(profile, starttime, endtime, tol, optacc, label, dfxfile,`

Use this API to run the time series power flow solution.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_TSPF PROFILE STARTTIME ENDTIME TOL OPTACC(1)..OPTACC(11) LABEL DFXFILE
ACCFILE INLFILE ZIPFILE
Python command syntax:
ierr = tspf(profile, starttime, endtime, tol, optacc, label, dfxfile,
accfile, inlfile, zipfile)
Fortran command syntax:
CALL TSPFAPI(PROFILE,STARTTIME, ENDTIME, TOL, OPTACC, LABEL, DFXFILE,
ACCFILE, INLFILE, ZIPFILE, IERR)
Where:
integer PROFILE
Profile Name. (input; no default allowed).
Integer STARTTIME
Start time point. when start time point is less than 0, all time points
are simulated (input; -1, by default).
Integer ENDTIME
end time point. when end time is less than start time, only start time
point is simulated (input; -1, by default).
Real TOL
Is the mismatch tolerance. (input; Newton solution convergence tol-
erance, TOLN, by default).
Integer OPTACC (11)
array of elements specifying solution options. The values are as fol-
lows:(input).
OPTACC(1)
tap adjustment flag (tap adjustment option
setting by default)
OPTACC(1) = 0
disable
OPTACC(1) = 1
enable stepping adjustment
OPTACC(1) = 2
enable direct adjustment
OPTACC(2)
area interchange adjustment flag (area inter-
change adjustment option setting by default)
OPTACC(2) = 0
disable
OPTACC(2) = 1
enable using tie line flows only in calculating
area interchange
OPTACC(2) = 2
enable using tie line flows and loads in calcu-
lating area interchange
OPTACC(3)
phase shift adjustment flag (phase shift ad-
justment option setting by default)
OPTACC(3) = 0
disable
OPTACC(3) = 1
enable
OPTACC(4)
dc tap adjustment flag (dc tap adjustment
option setting by default)
OPTACC(4) = 0
disable
OPTACC(4) = 1
enable
OPTACC(5)
switched shunt adjustment flag (switched
shunt adjustment option setting by default)
OPTACC(5) = 0
disable
OPTACC(5) = 1
enable
OPTACC(5) = 2
enable continuous mode, disable discrete
mode
OPTACC(6)
solution method flag (0 by default)
OPTACC(6) = 0
FDNS
OPTACC(6) = 1
FNSL
OPTACC(6) = 2
optimized FDNS
OPTACC(7)
non-divergent solution flag (non-divergent
solution option setting by default)
OPTACC(7) = 0
disable
OPTACC(7) = 1
enable
OPTACC(8)
induction motor treatment flag (applied
when an induction motor fails to solve due to
low terminal bus voltage)
OPTACC(8) = 0
stall
OPTACC(8) = 1
trip
OPTACC(9)
induction machine failure flag (0 by default)
OPTACC(9) = 0
treat contingency as non-converged if any in-
duction machines are placed in the "stalled"
or "tripped" state
OPTACC(9) = 1
treat contingency as solved if it converges,
even if any induction machines are placed in
the "stalled" or "tripped" state
OPTACC(10)
dispatch mode (0 by default)
OPTACC(10) = 0
disable
OPTACC(10) = 1
subsystem machines (reserve)
OPTACC(10) = 2
subsystem machines (pmax)
OPTACC(10) = 3
subsystem machines (inertia)
OPTACC(10) = 4
subsystem machines (governor droop)
OPTACC(11)
ZIP archive flag (0 by default)
OPTACC(11) = 0
do not write a ZIP archive file
OPTACC(11) = 1
write a ZIP archive using the file specified as
ZIPFILE
Character*32 LABEL
Is the name of the generation dispatch subsystem (blank by default,
no default allowed if OPTIONS(10) is not 0). (input).
Character*260 DFXFILE
Is the name of the Distribution Factor Data file (input; no default al-
lowed).
Character*260 ACCFILE
Is the name of the Contingency Solution Output file (input; no de-
fault allowed).
Character*260 INLFILE
Is the name of the Unit Inertia and Governor Data File (input; blank
by default).
Character*260 ZIPFILE
Is the name of the ZIP Archive Output File (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid TOL value
IERR = 2
invalid OPTIONS value
IERR = 3
generators are converted
IERR = 4
generation dispatch subsystem is not defined
IERR = 5
buses with bus type code and series element
status inconsistencies
IERR = 6
buses in island(s) without a swing bus; use
activity TREE
IERR = 7
too many islands in base case
IERR = 8
no Distribution Factor Data File specified
IERR = 9
no TSPF Output File specified
IERR = 10
no ZIP Archive Output File specified
IERR = 11
No profile curve sets defined
IERR = 12
Profile curve set not found
IERR = 13
No profile curves defined in profile curve set
IERR = 14
Time point not found in the profile curve set
IERR = 15
No profile data defined
IERR = 21
file DFXFILE is not in the form of a PSSE 25 or
later DFAX file; run DFAX
IERR = 22
monitored elements exceed limit when
adding multi-section line members
IERR = 51
error opening TSPF Solution Output File
IERR = 52
error opening Distribution Factor Data File
IERR = 54
error opening Unit Inertia and Governor Data
File
IERR = 55
error opening ZIP Archive Output File
IERR = 56
prerequisite requirements for API are not met.

---

## TSPF_OUTPUT_PMATRIX

**Python syntax**: `ierr = tspf_output_pmatrix(profile,optacc)`

Use this API to output the profile curves within one profile set in the matrix format.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_TSPF_OUTPUT_PMATRIX PROFILE OPTACC(1)..OPTACC(2)
Python command syntax:
ierr = tspf_output_pmatrix(profile,optacc)
Fortran command syntax:
CALL TSPF_OUTPUT_PMATRIX(PROFILE, OPTACC, IERR)
Where:
integer PROFILE
Profile Name. (input; no default allowed).
Integer OPTACC (2)
array of elements specifying profile output options(input).
OPTACC(1)
Start time point. when start time point is less
than 0, all time points are simulated (-1, by
default)
OPTACC(2)
end time point. when end time is less than
start time, only start time point is simulated
(1 by default)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
No profile curve sets defined
IERR = 2
Profile curve set not found
IERR = 3
No profile curves defined in profile curve set
IERR = 4
Time point not found in the profile curve set
IERR = 56
prerequisite requirements for API are not met.

---

## TSPF_OUTPUT_PMATRIX_2

**Python syntax**: `ierr = tspf_output_pmatrix_2(profile,optacc)`

Use this API to output the profile curves within one profile set in the matrix format.
This API routine was first introduced in release 35.4.2.
Batch command syntax:
BAT_TSPF_OUTPUT_PMATRIX_2 PROFILE OPTACC(1)..OPTACC(3)
Python command syntax:
ierr = tspf_output_pmatrix_2(profile,optacc)
Fortran command syntax:
CALL TSPF_OUTPUT_PMATRIX_2(PROFILE, OPTACC, IERR)
Where:
integer PROFILE
Profile Name. (input; no default allowed).
Integer OPTACC (3)
array of elements specifying profile output options(input).
OPTACC(1)
Start time point. when start time point is less
than 0, all time points are simulated (-1, by
default)
OPTACC(2)
end time point. when end time is less than
start time, only start time point is simulated
(1 by default)
OPTACC(3)
profile curve selection (0 by default)
OPTACC(3) = 0
report all profile curves in the given profile
set
OPTACC(3) = 1
report profile curves assigned to elements in
the given profile set
OPTACC(3) = 2
report profile curves assigned to elements
with non-schedule mode in the given profile
set
OPTACC(3) = 3
report profile curves assigned to elements
with schedule mode in the given profile set
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
No profile curve sets defined
IERR = 2
Profile curve set not found
IERR = 3
No profile curves defined in profile curve set
IERR = 4
Time point not found in the profile curve set
IERR = 56
prerequisite requirements for API are not met.
Time Series Power Flow Operation APIs contains API routines corresponding to the operational functions of
the Time Series Power Flow features of PSS®E.

---

## PURGE_TSPF_CHANNEL

**Python syntax**: `ierr = purge_tspf_channel(element, field)`

7.2. Time Series Power Flow Data
Use this API to delete all Time Series Power Flow profiles for an element.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_PURGE_TSPF_CHANNEL ELEMENT FIELD IERR
Python command syntax:
ierr = purge_tspf_channel(element, field)
Fortran command syntax:
CALL PURGE_TSPF_CHANNEL(ELEMENT, FIELD, IERR)
Where:
Character*160 ELEMENT
Name of the element that profiles will be deleted. (input; no default
allowed).
Character*32 FIELD
data quantity to be deleted (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Error while deleting profiles

---

## PURGE_TSPF_CHANNEL_ALL

**Python syntax**: `ierr = purg_tspf_channel_all(element)`

Use this API to remover all time series power flow channels for a selected element.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_PURGE_TSPF_CHANNEL_ALL ELEMENT
Python command syntax:
ierr = purg_tspf_channel_all(element)
Fortran command syntax:
CALL PURGE_TSPF_CHANNEL_ALL(ELEMENT,IERR)
Where:
Character*32 ELEMENT
element to be monitored (input; no default allowed).
Integer IERR
error code (output).
IERR = 1
element not found
IERR = 2
Unrecognized data type of the element
IERR = 3
element and data type not found
IERR = 4
prerequisite requirements for API are not met

---

## PURGE_TSPF_PROFILE

**Python syntax**: `ierr = purge_tspf_profile(name)`

Use this API to delete Time Series Power Flow profile by profile name.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_PURGE_TSPF_PROFILE NAME IERR
Python command syntax:
ierr = purge_tspf_profile(name)
Fortran command syntax:
CALL PURGE_TSPF_PROFILE(NAME,IERR)
Where:
Character*160 NAME
Unique name of the profile data (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Error while deleting profile

---

## PURGE_TSPF_PROFILECURVE

**Python syntax**: `ierr = purge_tspf_profilecurve(curvesetid,curvecol)`

Use this API to delete Time Series Power Flow profile curve by curvesetid and curvecol and index.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_PURGE_TSPF_PROFILECRUVE CURVESETID CURVECOL IERR
Python command syntax:
ierr = purge_tspf_profilecurve(curvesetid,curvecol)
Fortran command syntax:
CALL PURGE_TSPF_PROFILECURVE(CURVESETID,CURVECOL,IERR)
Where:
Integer CURVESETID
Profile Curve Number (input; no default allowed).
Integer CURVECOL
Profile Curve Collumn (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
The profile curve not found
IERR = 2
The profile curve not found
IERR = 3
Prerequisite requirements for API are not met

---

## PURGE_TSPF_PROFILECURVESET

**Python syntax**: `ierr = purge_tspf_profilecurveset(curvesetid)`

Use this API to delete Time Series Power Flow profile curve set by profile curvesetid.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_PURGE_TSPF_PROFILECURVESET CURVESETID IERR
Python command syntax:
ierr = purge_tspf_profilecurveset(curvesetid)
Fortran command syntax:
CALL PURGE_TSPF_PROFILECURVESET(CURVESETID,IERR)
Where:
Integer CURVESETID
Profile Curve Number (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Error while deleting profile curve

---

## PURGE_TSPF_PROFILEDATA

**Python syntax**: `ierr = purge_tspf_profiledata(curvesetid,curvecol, index)`

Use this API to delete Time Series Power Flow profile data by curvesetid and curvecol and index.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_PURGE_TSPF_PROFILEDATA CURVESETID CURVECOL INDEX IERR
Python command syntax:
ierr = purge_tspf_profiledata(curvesetid,curvecol, index)
Fortran command syntax:
CALL PURGE_TSPF_PROFILEDATA(CURVESETID,CURVECOL,INDEX,IERR)
Where:
Integer CURVESETID
Profile Curve Number (input; no default allowed).
Integer CURVECOL
Profile Curve Collumn (input; no default allowed).
Integer INDEX
Time point index (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Time point of the curve not found
IERR = 2
Prerequisite requirements for API are not met

---

## TSPF_CHANNEL_CHNG

**Python syntax**: `ierr = tspf_channel_chng(element,field,option)`

Use this API to select time series power flow Cchannels.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_TSPF_CHANNEL_CHNG ELEMENT FIELD OPTION
Python command syntax:
ierr = tspf_channel_chng(element,field,option)
Fortran command syntax:
CALL TSPF_CHANNEL_CHNG(ELEMENT,FIELD,OPTION,IERR)
Where:
Character*32 ELEMENT
element to be monitored (input; no default allowed).
Character*32 FIELD
data quantity to be monitored (input; no default allowed).
Integer OPTION
flag to skip the monitored element (input; 0 by default).
Integer IERR
error code (output).
IERR = 1
element not found
IERR = 2
Unrecognized data type of the element
IERR = 3
element exists
IERR = 4
status is wrong
IERR = 5
prerequisite requirements for API are not met

---

## TSPF_CHANNEL_DATA

**Python syntax**: `ierr = tspf_channel_data(element,field,option)`

Use this API to select time series power flow Cchannels.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_TSPF_CHANNEL_DATA ELEMENT FIELD OPTION
Python command syntax:
ierr = tspf_channel_data(element,field,option)
Fortran command syntax:
CALL TSPF_CHANNEL_DATA(ELEMENT,FIELD,OPTION,IERR)
Where:
Character*32 ELEMENT
element to be monitored (input; no default allowed).
Character*32 FIELD
data quantity to be monitored (input; no default allowed).
Integer OPTION
flag to skip the monitored element (input; 0 by default).
Integer IERR
error code (output).
IERR = 1
element not found
IERR = 2
Unrecognized data type of the element
IERR = 3
element table is full
IERR = 4
status is wrong
IERR = 5
prerequisite requirements for API are not met

---

## TSPF_PROFILECURVESET_CHNG

**Python syntax**: `ierr = tspf_profilecurveset_chng(curvesetid, intgar, intmult, start)`

Use this API routine to modify the data of an existing Time Series Power Flow profile curve set.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_TSPF_PROFILECURVESET_CHNG CURVESETID INTGAR(1)..INTGAR(2) INTMULT
START
Python command syntax:
ierr = tspf_profilecurveset_chng(curvesetid, intgar, intmult, start)
Fortran command syntax:
CALL TSPF_PROFILECURVESET_CHNG(CURVESETID, INTGAR, INTMULT, START, IERR)
Where:
Integer CURVESETID
Profile Curve Set Number (input; no default allowed).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
time step (1 by default)
INTGAR(2)
time interval (5 by default)
INTGAR(2) = 1
year
INTGAR(2) = 2
month
INTGAR(2) = 3
week
INTGAR(2) = 4
day
INTGAR(2) = 5
hour
INTGAR(2) = 6
minute
INTGAR(2) = 7
second
Real INTMULT
Time Interval Multiplier (input; 1.0).
Character*160 START
Start time (input; "2001-01-01 00:00:00").
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Profile curve set not found
IERR = 2
Error: invalid time step, set to 1
IERR = 3
Error: invalid time interval, set to 5
IERR = 4
profile curve set table I/O error
IERR = 5
Prerequisite requirements for API are not met

---

## TSPF_PROFILECURVESET_DATA

**Python syntax**: `ierr = tspf_profilecurveset_data(curvesetid, intgar, intmult, start)`

Use this API routine to modify the data of an existing Time Series Power Flow profile curve set, or to add a
new Time Series Power Flow profile curve set.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_TSPF_PROFILECURVESET_DATA CURVESETID INTGAR(1) INTGAR(2) INTMULT START
Python command syntax:
ierr = tspf_profilecurveset_data(curvesetid, intgar, intmult, start)
Fortran command syntax:
CALL TSPF_PROFILECURVESET_DATA(CURVESETID, INTGAR, INTMULT, START, IERR)
Where:
Integer CURVESETID
Profile Curve Set Number (input; no default allowed).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
time step (1 by default)
INTGAR(2)
time interval (5 by default)
INTGAR(2) = 1
year
INTGAR(2) = 2
month
INTGAR(2) = 3
week
INTGAR(2) = 4
day
INTGAR(2) = 5
hour
INTGAR(2) = 6
minute
INTGAR(2) = 7
second
Real INTMULT
Time Interval Multiplier (input; 1.0).
Character*160 START
Start time (input; "2001-01-01 00:00:00").
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Invalid curve set number
IERR = 2
Error: invalid time step, set to 1
IERR = 3
Error: invalid time interval, set to 5
IERR = 4
profile curve set table I/O error
IERR = 5
Prerequisite requirements for API are not met

---

## TSPF_PROFILEDATA_CHNG

**Python syntax**: `ierr = tspf_profiledata_chng(curvesetid,curvecol,index,value)`

Use this API routine to modify the data of an existing Time Series Power Flow profile curve value.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_TSPF_PROFILEDATA_CHNG CURVESETID CURVECOL INDEX VALUE IERR
Python command syntax:
ierr = tspf_profiledata_chng(curvesetid,curvecol,index,value)
Fortran command syntax:
CALL TSPF_PROFILEDATA_CHNG(CURVESETID, CURVECOL ,INDEX,VALUE,IERR)
Where:
Integer CURVESETID
Profile Curve Set Number (input; no default allowed).
Integer CURVECOL
Profile Curve Col Number (input; no default allowed).
Integer INDEX
Curve value Index (input; no default allowed).
Real VALUE
Value (input; 0.0).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
The time point of the given profile curve set
and curve number not found
IERR = 2
Profile table I/O error
IERR = 3
Prerequisite requirements for API are not met

---

## TSPF_PROFILEDATA_DATA

**Python syntax**: `ierr = tspf_profiledata_data(curvesetid,curvecol,index,value)`

Use this API routine to modify the data of an existing Time Series Power Flow profile curve value, or to add
a new Time Series Power Flow profile curve value.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_TSPF_PROFILEDATA_DATA CURVESETID CURVECOL INDEX VALUE IERR
Python command syntax:
ierr = tspf_profiledata_data(curvesetid,curvecol,index,value)
Fortran command syntax:
CALL TSPF_PROFILEDATA_DATA(CURVESETID, CURVECOL ,INDEX,VALUE,IERR)
Where:
Integer CURVESETID
Profile Curve Set Number (input; no default allowed).
Integer CURVECOL
Profile Curve Col Number (input; no default allowed).
Integer INDEX
Curve value Index (input; no default allowed).
Real VALUE
Value (input; 0.0).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Invalid input for non-optional field.
IERR = 2
Internal database error.
IERR = 3
Prerequisite requirements for API are not met

---

## TSPF_PROFILE_CHNG

**Python syntax**: `ierr = tspf_profile_chng(name, intgar, realar, element)`

Use this API routine to modify the data of an existing Time Series Power Flow profile.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_TSPF_PROFILE_CHNG NAME INTGAR(1)..INTGAR(6) REALAR(1) REALAR(2)
ELEMENT
Python command syntax:
ierr = tspf_profile_chng(name, intgar, realar, element)
Fortran command syntax:
CALL TSPF_PROFILE_CHNG(NAME, INTGAR, REALAR, ELEMENT, IERR)
Where:
Character*160 NAME
Unique name of the profile data (input; no default allowed).
Integer INTGAR (6)
array of 6 elements specifying (input).
INTGAR(1)
field (1 by default)
INTGAR(1) = 1
LOADMW
INTGAR(1) = 2
LOADWVAR
INTGAR(1) = 3
GENMW
INTGAR(1) = 4
STATUS
INTGAR(2)
status (1 by default)
INTGAR(2) = 0
Off
INTGAR(2) = 1
On
INTGAR(3)
profile Curve Set Number (1 by default)
INTGAR(4)
profile Curve column Number (1 by default)
INTGAR(5)
profile Adjustment Mode (1 by default)
INTGAR(5) = 1
Absolute
INTGAR(5) = 2
Scale
INTGAR(5) = 3
Deviation
INTGAR(5) = 3
Schedule
INTGAR(6)
enforce Machine MW Limits (0 by default)
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
Offset (0.0 by default)
REALAR(2)
Scale Factor (1.0 by default)
Character*160 ELEMENT
Name of the element which profile is applied. (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
profile not found
IERR = 2
profile table I/O error
IERR = 3
Element not found
IERR = 4
Error: invalid status, set to 1
IERR = 5
Error: invalid adjustment mode
IERR = 6
prerequisite requirements for function not
met

---

## TSPF_PROFILE_DATA

**Python syntax**: `ierr = tspf_profile_data(name, intgar, realar, element)`

Use this API routine to modify the data of an existing Time Series Power Flow profile, or to add a new Time
Series Power Flow profile.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_TSPF_PROFILE_DATA NAME INTGAR(1)..INTGAR(6) REALAR(1) REALAR(2)
ELEMENT
Python command syntax:
ierr = tspf_profile_data(name, intgar, realar, element)
Fortran command syntax:
CALL TSPF_PROFILE_DATA(NAME, INTGAR, REALAR, ELEMENT, IERR)
Where:
Character*160 NAME
Unique name of the profile data (input; no default allowed).
Integer INTGAR (6)
array of 6 elements specifying (input).
INTGAR(1)
field (1 by default)
INTGAR(1) = 1
LOADMW
INTGAR(1) = 2
LOADWVAR
INTGAR(1) = 3
GENMW
INTGAR(1) = 4
STATUS
INTGAR(2)
status (1 by default)
INTGAR(2) = 0
Off
INTGAR(2) = 1
On
INTGAR(3)
profile Curve Set Number (1 by default)
INTGAR(4)
profile Curve column Number (1 by default)
INTGAR(5)
profile Adjustment Mode (1 by default)
INTGAR(5) = 1
Absolute
INTGAR(5) = 2
Scale
INTGAR(5) = 3
Deviation
INTGAR(5) = 3
Schedule
INTGAR(6)
enforce Machine MW Limits (0 by default)
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
Offset (0.0 by default)
REALAR(2)
Scale Factor (1.0 by default)
Character*160 ELEMENT
Name of the element which profile is applied. (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Empty profile name
IERR = 2
profile table I/O error
IERR = 3
Element not found
IERR = 4
Error: invalid status, set to 1
IERR = 5
Error: invalid adjustment mode
IERR = 6
prerequisite requirements for function not
met
Time Series Power Flow Data Changing APIs contains API routines specific to adding, modifying, and deleting
Time Series Power Flow data.
Chapter 8
Dynamics Simulation
This chapter describes the API routines used in PSS®E Dynamic Simulation.
This chapter is divided into sections for General Operations, Output Channel Operations, detailed routines
for dealing with models, by type, and finally setting disturbances.

---

