# Chapter 13. Subsystem Data Retrieval

Total functions: 189

---

## GET_CHAR_LENGTH

**Python syntax**: `ierr, nchars = get_char_length(string)`

13.1. Character Data
Prior to calling any of the subsystem data retrieval APIs, space for the array that is to receive the set(s) of
data items that are to be returned must be allocated. For character data items, the number of characters
required for each array entry for the data corresponding to any of the STRING arguments of the character
data retrieval APIs (i.e., the a*Char APIs) may be obtained from the GET_CHAR_LENGTH API.
13.1.1. GET_CHAR_LENGTH
Use this API to return the number of characters required to accommodate the data corresponding to the
specified STRING entries, which can be for any of the a*Char data retrieval functions.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, nchars = get_char_length(string)
Fortran command syntax:
CALL GET_CHAR_LENGTH(NSTR, STRING, NCHARS, IERR)
Where:
Integer NSTR
number of elements in STRING and NCHARS (1 < NSTR < 50 ); no de-
fault allowed
Character STRING (NSTR)
NSTR valid strings for the a*Char data retrieval functions to be used
(input; no default allowed).
Integer NCHARS (NSTR)
NSTR entries containing the number of characters of each element of
the array associated with the corresponding STRING value (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1-50
Position of an element in the array STRING
that contains a value that is not recognized by
any of the a*Char API routines
IERR = 99
Invalid NSTR value

---

## ABUSCHAR

**Python syntax**: `ierr, carray = abuschar(sid, flag, string)`

13.2. Bus Data
The bus data family of subsystem data retrieval APIs returns arrays of data for buses in a specified subsystem.
One of the input items to each API allows the user to elect either to retrieve data for all subsystem buses, or
to restrict the array entries to data for in-service buses.
Data for subsystem buses is returned from all APIs in the bus data family in the same order: ascending bus
number order or alphabetic extended bus name order, according to the bus output option setting in effect
at the time the API is referenced.
13.2.1. ABUSCHAR
Use this API to return an array of character values for subsystem buses.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, carray = abuschar(sid, flag, string)
Fortran command syntax:
CALL GET_BUS_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service buses.
FLAG = 2
for all buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus quantities desired
(input; no default allowed).
'NAME'
Bus name (12 characters).
'EXNAME'
Extended bus name (18 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_BUS_COUNT API when it is called with the same values specified
for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of CARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_BUS_COUNT API when it is called with the same values specified
for SID and FLAG (output).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ABUSCOUNT

**Python syntax**: `ierr, buses = abuscount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the bus data family.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, buses = abuscount(sid, flag)
Fortran command syntax:
CALL GET_BUS_COUNT(SID, FLAG, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service buses.
FLAG = 2
for all buses.
Integer BUSES
number of buses in the subsystem indicated by SID that meet the
editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, BUSES returned
IERR = 1
Working case is empty; BUSES returned as 0
IERR = 2
Invalid SID value; BUSES returned as 0
IERR = 3
Invalid FLAG value; BUSES returned as 0

---

## ABUSCPLX

**Python syntax**: `ierr, xarray = abuscplx(sid, flag, string)`

Use this API to return an array of complex values for subsystem buses.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, xarray = abuscplx(sid, flag, string)
Fortran command syntax:
CALL GET_BUS_COMPLEX(SID,FLAG,NSTR,STRING,DIM,XARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service buses.
FLAG = 2
for all buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus quantities desired
(input; no default allowed).
'VOLTAGE'
Actual bus voltage, in pu, rectangular coordi-
nates
'SHUNTACT'
Actual total in-service fixed bus shunt, in MW
and Mvar
'O_SHUNTACT'
Actual total in-service fixed bus shunt, in
units determined by the power output option
setting
'SHUNTNOM'
Nominal total in-service fixed bus shunt, in
MW and Mvar at 1.0 pu voltage
'O_SHUNTNOM'
Nominal total in-service fixed bus shunt, in
units determined by the power output option
setting at 1.0 pu voltage
'SHUNTN'
Total in-service negative sequence load (pu
nominal)
'SHUNTZ'
Total in-service zero sequence load (pu nomi-
nal)
'MISMATCH'
Bus mismatch, in MW and Mvar (0.0 if bus
type code > 3)
'O_MISMATCH'
Bus mismatch, in units determined by the
power output option setting (0.0 if bus type
code > 3)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_BUS_COUNT API when it is called with the same values specified
for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of XARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_BUS_COUNT API when it is called with the same values specified
for SID and FLAG (output).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value
IERR = 7
Sequence data not in case (when STRING =
'SHUNTN' or 'SHUNTZ')

---

## ABUSINT

**Python syntax**: `ierr, iarray = abusint(sid, flag, string)`

Use this API to return an array of integer values for subsystem buses.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, iarray = abusint(sid, flag, string)
Fortran command syntax:
CALL GET_BUS_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service buses.
FLAG = 2
for all buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus quantities desired
(input; no default allowed).
'NUMBER'
Bus number
'TYPE'
Bus type code
'AREA'
Bus area number
'ZONE'
Bus zone number
'OWNER'
Bus owner number
'SECTION'
Bus section number, 0 if bus is not in a sub-
station
'STATION'
Bus substation number, 0 if bus is not in a
substation
'DUMMY'
Returns 1 if the bus is a dummy bus of a mul-
tisection line, or 0 if it is not
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_BUS_COUNT API when it is called with the same values specified
for SID and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BUSES
number of elements in each column of IARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_BUS_COUNT API when it is called with the same values specified
for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ABUSREAL

**Python syntax**: `ierr, rarray = abusreal(sid, flag, string)`

Use this API to return an array of real values for subsystem buses.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, rarray = abusreal(sid, flag, string)
Fortran command syntax:
CALL GET_BUS_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service buses.
FLAG = 2
for all buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus quantities desired
(input; no default allowed).
'BASE'
Bus base voltage, in kV
'PU'
Actual bus voltage magnitude, in pu
'KV'
Actual bus voltage magnitude, in kV (in pu if
base voltage is 0.0)
'ANGLE'
Bus voltage phase angle, in radians
'ANGLED'
Bus voltage phase angle, in degrees
'NVLMHI'
Normal high voltage limit, in pu
'NVLMLO'
Normal low voltage limit, in pu
'EVLMHI'
Emergency high voltage limit, in pu
'EVLMLO'
Emergency low voltage limit, in pu
'MISMATCH'
Bus mismatch, in MVA (0.0 if bus type code >
3)
'O_MISMATCH'
Bus mismatch, in units determined by the
power output option setting (0.0 if bus type
code > 3)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_BUS_COUNT API when it is called with the same values specified
for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of RARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_BUS_COUNT API when it is called with the same values specified
for SID and FLAG (output).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ABUSTYPES

**Python syntax**: `ierr, types = abustypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the bus data family
(aBusInt, aBusReal, aBusCplx and aBusChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = abustypes(string)
Fortran command syntax:
CALL GET_BUS_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the bus data family (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
bus data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## AGENBUSCHAR

**Python syntax**: `ierr, carray = agenbuschar(sid, flag, string)`

13.3. Plant Bus Data
The plant bus data family of subsystem data retrieval APIs returns arrays of data for buses in a specified
subsystem. One of the input items to each API allows the user to elect either to retrieve data for all subsystem
buses, or to restrict the array entries to data for a subset of buses according to their bus, plant, and/or machine
configuration and statuses
Data for subsystem buses is returned from all APIs in the plant bus data family in the same order: ascending
bus number order or alphabetic extended bus name order, according to the bus output option setting in
effect at the time the API is referenced.
13.3.1. AGENBUSCHAR
Use this API to return an array of character values for subsystem buses.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, carray = agenbuschar(sid, flag, string)
Fortran command syntax:
CALL GET_PLANT_BUS_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service plant buses (type code 2 or
3) with at least one in-service machine.
FLAG = 2
for only in-service plant buses (type code 2
or 3), including those with no in-service ma-
chines.
FLAG = 3
for all in-service buses, including those that
are not plant buses.
FLAG = 4
for all plant buses, including those with no in-
service machines.
FLAG = 5
for all buses, including those that are not
plant buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or plant quanti-
ties desired (input; no default allowed).
'NAME'
Bus name (12 characters).
'EXNAME'
Extended bus name (18 characters).
'IREGNAME'
Bus name of regulated bus (12 characters).
'IREGEXNAME'
Extended bus name of regulated bus (18
characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM must
be as least as large as the value of BUSES returned by the GET_PLAN-
T_BUS_COUNT API when it is called with the same values specified
for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of CARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_PLANT_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AGENBUSCOUNT

**Python syntax**: `ierr, buses = agenbuscount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the plant bus data family.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, buses = agenbuscount(sid, flag)
Fortran command syntax:
CALL GET_PLANT_BUS_COUNT(SID, FLAG, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service plant buses (type code 2 or
3) with at least one in-service machine.
FLAG = 2
for only in-service plant buses (type code 2
or 3), including those with no in-service ma-
chines.
FLAG = 3
for all in-service buses, including those that
are not plant buses.
FLAG = 4
for all plant buses, including those with no in-
service machines.
FLAG = 5
for all buses, including those that are not
plant buses.
Integer BUSES
number of buses in the subsystem indicated by SID that meet the
editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, BUSES returned
IERR = 1
Working case is empty; BUSES returned as 0
IERR = 2
Invalid SID value; BUSES returned as 0
IERR = 3
Invalid FLAG value; BUSES returned as 0

---

## AGENBUSCPLX

**Python syntax**: `ierr, xarray = agenbuscplx(sid, flag, string)`

Use this API to return an array of complex values for subsystem buses.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, xarray = agenbuscplx(sid, flag, string)
Fortran command syntax:
CALL GET_PLANT_BUS_COMPLEX(SID,FLAG,NSTR,STRING,DIM,XARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service plant buses (type code 2 or
3) with at least one in-service machine.
FLAG = 2
for only in-service plant buses (type code 2
or 3), including those with no in-service ma-
chines.
FLAG = 3
for all in-service buses, including those that
are not plant buses.
FLAG = 4
for all plant buses, including those with no in-
service machines.
FLAG = 5
for all buses, including those that are not
plant buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or plant quanti-
ties desired (input; no default allowed).
'VOLTAGE'
Actual bus voltage, in pu, rectangular coordi-
nates
'PQGEN'
Power output of in-service machines at this
plant (returns MW and Mvar)
'MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (re-
turns MW and Mvar)
'O_PQGEN'
Power output of in-service machines at this
plant (units determined by power output op-
tions)
'O_MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (units
determined by power output options)
Integer DIM
number of elements in each column of the array XARRAY. DIM must
be as least as large as the value of BUSES returned by the GET_PLAN-
T_BUS_COUNT API when it is called with the same values specified
for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of XARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_PLANT_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AGENBUSINT

**Python syntax**: `ierr, iarray = agenbusint(sid, flag, string)`

Use this API to return an array of integer values for subsystem buses.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, iarray = agenbusint(sid, flag, string)
Fortran command syntax:
CALL GET_PLANT_BUS_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service plant buses (type code 2 or
3) with at least one in-service machine.
FLAG = 2
for only in-service plant buses (type code 2
or 3), including those with no in-service ma-
chines.
FLAG = 3
for all in-service buses, including those that
are not plant buses.
FLAG = 4
for all plant buses, including those with no in-
service machines.
FLAG = 5
for all buses, including those that are not
plant buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or plant quanti-
ties desired (input; no default allowed).
'NUMBER'
Bus number
'STATION'
Substation number (0 if bus is not in a substa-
tion)
'SECTION'
Bus section number (0 if bus is not represent-
ed by multiple bus sections)
'TYPE'
Bus type code
'AREA'
Bus area number
'ZONE'
Bus zone number
'OWNER'
Bus owner number
'DUMMY'
Returns 1 if the bus is a dummy bus of a mul-
tisection line or 0 if it is not
'STATUS'
Inferred plant status. Returns 1 if the bus type
code is 2 or 3 and at least one in-service ma-
chine is present or 0 otherwise
'IREG'
Bus number of the regulated bus
'NREG'
Node number of the regulated node
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of BUSES returned by the GET_PLAN-
T_BUS_COUNT API when it is called with the same values specified
for SID and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BUSES
number of buses in the subsystem indicated by SID that meet the
editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AGENBUSREAL

**Python syntax**: `ierr, rarray = agenbusreal(sid, flag, string)`

Use this API to return an array of real values for subsystem buses.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, rarray = agenbusreal(sid, flag, string)
Fortran command syntax:
CALL GET_PLANT_BUS_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service plant buses (type code 2 or
3) with at least one in-service machine.
FLAG = 2
for only in-service plant buses (type code 2
or 3), including those with no in-service ma-
chines.
FLAG = 3
for all in-service buses, including those that
are not plant buses.
FLAG = 4
for all plant buses, including those with no in-
service machines.
FLAG = 5
for all buses, including those that are not
plant buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or plant quanti-
ties desired (input; no default allowed).
'BASE'
Bus base voltage in kV
'PU'
Actual bus voltage magnitude, in pu
'KV'
Actual bus voltage magnitude, in kV (in pu if
base voltage is 0.0)
'ANGLE'
Bus voltage phase angle, in radians
'ANGLED'
Bus voltage phase angle, in degrees
'PERCENT'
MVA loading as a percentage of total plant
MVA base, MBASE
'IREGBASE'
Regulated bus base voltage, in kV
'IREGPU'
Actual regulated bus voltage magnitude, in
pu
'IREGKV'
Actual regulated bus voltage magnitude, in
kV (in pu if base voltage is 0.0)
'VSPU'
Regulated bus scheduled voltage magnitude,
in pu
'VSKV'
Regulated bus scheduled voltage magnitude,
in kV (in pu if base voltage is 0.0)
'RMPCT'
Percent of total Mvar to be contributed by this
plant
'PGEN'
Active power output of in-service machines at
this plant, in MW
'QGEN'
Reactive power output of in-service machines
at this plant, in Mvar
'MVA'
abs(PGEN+jQGEN) of in-service machines at
this plant, in MVA
'PMAX'
Active power upper limit of in-service ma-
chines at this plant, in MW
'PMIN'
Active power lower limit of in-service ma-
chines at this plant, in MW
'QMAX'
Reactive power upper limit of in-service ma-
chines at this plant, in Mvar
'QMIN'
Reactive power lower limit of in-service ma-
chines at this plant, in Mvar
'MISMATCH'
Bus mismatch, in MVA (0.0 if bus type code >
3)
'O_PGEN'
Active power output of in-service machines at
this plant (units determined by power output
options)
'O_QGEN'
Reactive power output of in-service machines
at this plant (units determined by power out-
put options)
'O_MVA'
abs(PGEN+jQGEN) of in-service machines at
this plant (units determined by power output
options)
'O_PMAX'
Active power upper limit of in-service ma-
chines at this plant (units determined by pow-
er output options)
'O_PMIN'
Active power lower limit of in-service ma-
chines at this plant (units determined by pow-
er output options)
'O_QMAX'
Reactive power upper limit of in-service ma-
chines at this plant (units determined by pow-
er output options)
'O_QMIN'
Reactive power lower limit of in-service ma-
chines at this plant (units determined by pow-
er output options)
'O_MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (units
determined by power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM must
be as least as large as the value of BUSES returned by the GET_PLAN-
T_BUS_COUNT API when it is called with the same values specified
for SID and FLAG (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BUSES
number of elements in each column of RARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_PLANT_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AGENBUSTYPES

**Python syntax**: `ierr, types = agenbustypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the plant bus data
family (aGenBusInt, aGenBusReal, aGenBusCplx and aGenBusChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = agenbustypes(string)
Fortran command syntax:
CALL GET_PLANT_BUS_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the plant bus data family (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
plant bus data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## AMACHCHAR

**Python syntax**: `ierr, carray = amachchar(sid, flag, string)`

13.4. Machine Data
The machine data family of subsystem data retrieval APIs returns arrays of data for machines in a specified
subsystem. One of the input items to each API allows the user to elect either to retrieve data for all subsystem
machines, or to restrict the array entries to data for a subset of machines according to their bus, plant, and/
or machine configuration and statuses.
Data for subsystem machines is returned from all APIs in the machine data family in the same order: ascend-
ing bus number order or alphabetic extended bus name order, according to the bus output option setting
in effect at the time the API is referenced; multiple machines at the same bus are in ascending machine
identifier order.
13.4.1. AMACHCHAR
Use this API to return an array of character values for subsystem machines.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, carray = amachchar(sid, flag, string)
Fortran command syntax:
CALL GET_MACHINE_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,MACHS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem machines to include (input; 1 by
default).
FLAG = 1
for only in-service machines at in-service
plants (type code 2 or 3).
FLAG = 2
for all machines at in-service plants (type
code 2 or 3).
FLAG = 3
for only in-service machines, including those
at Type 1 and 4 buses.
FLAG = 4
for all machines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or machine
quantities desired (input; no default allowed).
'ID'
Machine identifier (2 characters).
'NAME'
Bus name (12 characters).
'EXNAME'
Extended bus name (18 characters).
'POSTBL'
Non-conventional source positive sequence
table (12 characters).
'NEGTBL'
Non-conventional source negative sequence
table (12 characters).
'DROOPNAME'
Voltage droop control name (40 characters).
'MCNAME'
machine name (40 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of MACHS returned by the
GET_MACHINE_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer MACHS
number of elements in each column of CARRAY that are set by
this API. MACHS is identical to the value of MACHS returned by the
GET_MACHINE_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AMACHCOUNT

**Python syntax**: `ierr, machs = amachcount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the machine data family.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, machs = amachcount(sid, flag)
Fortran command syntax:
CALL GET_MACHINE_COUNT(SID, FLAG, MACHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem machines to include (input; 1 by
default).
FLAG = 1
for only in-service machines at in-service
plants (type code 2 or 3).
FLAG = 2
for all machines at in-service plants (type
code 2 or 3).
FLAG = 3
for only in-service machines, including those
at type 1 and 4 buses.
FLAG = 4
for all machines.
Integer MACHS
number of machines in the subsystem indicated by SID that meet the
editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, MACHS returned
IERR = 1
Working case is empty; MACHS returned as 0
IERR = 2
Invalid SID value; MACHS returned as 0
IERR = 3
Invalid FLAG value; MACHS returned as 0

---

## AMACHCPLX

**Python syntax**: `ierr, xarray = amachcplx(sid, flag, string)`

Use this API to return an array of complex values for subsystem machines.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, xarray = amachcplx(sid, flag, string)
Fortran command syntax:
CALL GET_MACHINE_COMPLEX(SID,FLAG,NSTR,STRING,DIM,XARRAY,MACHS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem machines to include (input; 1 by
default).
FLAG = 1
for only in-service machines at in-service
plants (type code 2 or 3).
FLAG = 2
for all machines at in-service plants (type
code 2 or 3).
FLAG = 3
for only in-service machines, including those
at Type 1 and 4 buses.
FLAG = 4
for all machines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or machine
quantities desired (input; no default allowed).
'ZSORCE'
Machine impedance (ZR + j ZX)
'XTRAN'
Step-up transformer impedance (RT + j XT)
'ZPOS'
" Positive sequence fault analysis machine im-
pedance (Rpos + j X"")"
'ZNEG'
Negative sequence machine impedance
(ZRNEG + j ZXNEG)
'ZZERO'
Zero sequence machine impedance (RZERO +
j XZERO)
'ZGRND'
Grounding impedance. If the grounding im-
pedance data I/O code is 2 and the bus base
voltage is positive the impedance is returned
in ohms; otherwise it is return in per unit.
'ZGRNDPU'
Grounding impedance in per unit
'PQGEN'
Power output (MW and Mvar)
'O_PQGEN'
Power output (units determined by power
output options)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of MACHS returned by the
GET_MACHINE_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer MACHS
number of elements in each column of XARRAY that are set by
this API. MACHS is identical to the value of MACHS returned by the
GET_MACHINE_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value
IERR = 7
Sequence data not in case (when STRING =
'ZPOS', 'ZNEG', 'ZZERO', 'ZGRND' or 'ZGRND-
PU')

---

## AMACHINT

**Python syntax**: `ierr, iarray = amachint(sid, flag, string)`

Use this API to return an array of integer values for subsystem machines.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, iarray = amachint(sid, flag, string)
Fortran command syntax:
CALL GET_MACHINE_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,MACHS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem machines to include (input; 1 by
default).
FLAG = 1
for only in-service machines at in-service
plants (type code 2 or 3).
FLAG = 2
for all machines at in-service plants (type
code 2 or 3).
FLAG = 3
for only in-service machines, including those
at Type 1 and 4 buses.
FLAG = 4
for all machines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or machine
quantities desired (input; no default allowed).
'NUMBER'
Bus number
'STATION'
Bus substation number (returned as 0 if the
bus is not in a substation)
'SECTION'
Bus section number (returned as 0 if the bus
is not in a substation)
'NODE'
Number of the node to which the machine is
connected (returned as 0 if the bus is not in a
substation)
'BASFLG'
Baseloaded flag value
'STATUS'
Machine status
'WMOD'
Wind machine reactive power limits mode; 0
if the machine is not a wind machine
'OWNERS'
Number of owners
'OWN1'
First owner
'OWN2'
Second owner
'OWN3'
Third owner
'OWN4'
Fourth owner
'CZG'
Grounding impedance data input/outout (I/O)
code (1 for per unit 2 for ohms)
'NCSTYP'
Non-conventional source characteristic type
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of MACHS returned by the
GET_MACHINE_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer MACHS
number of elements in each column of IARRAY that are set by this
API. MACHS is identical to the value of MACHS returned by the
GET_MACHINE_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value
IERR = 7
Sequence data not in case (when STRING =
'CZG')

---

## AMACHREAL

**Python syntax**: `ierr, rarray = amachreal(sid, flag, string)`

Use this API to return an array of real values for subsystem machines.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, rarray = amachreal(sid, flag, string)
Fortran command syntax:
CALL GET_MACHINE_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,MACHS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem machines to include (input; 1 by
default).
FLAG = 1
for only in-service machines at in-service
plants (type code 2 or 3).
FLAG = 2
for all machines at in-service plants (type
code 2 or 3).
FLAG = 3
for only in-service machines, including those
at Type 1 and 4 buses.
FLAG = 4
for all machines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or machine
quantities desired (input; no default allowed).
'FRACT1'
First owner fraction
'FRACT2'
Second owner fraction
'FRACT3'
Third owner fraction
'FRACT4'
Fourth owner fraction
'PERCENT'
MVA loading as a percentage of machine
MVA base, MBASE
'MBASE'
Machine MVA base
'GENTAP'
Step-up transformer tap ratio
'WPF'
Power factor used in setting reactive power
limits for the wind machine when its WMOD
is 2 or 3; 1.0 if the machine is not a wind ma-
chine
'RPOS'
Positive sequence fault analysis machine re-
sistance
'XSUBTR'
Positive sequence fault analysis machine sub-
transient reactance
'XTRANS'
Positive sequence fault analysis machine tran-
sient reactance
'XSYNCH'
Positive sequence fault analysis machine syn-
chronous reactance
'PGEN'
Active power output, in MW
'QGEN'
Reactive power output, in Mvar
'MVA'
abs(PGEN+jQGEN), in MVA
'PMAX'
Active power upper limit, in MW
'PMIN'
Active power lower limit, in MW
'QMAX'
Reactive power upper limit, in Mvar
'QMIN'
Reactive power lower limit, in Mvar
'O_PGEN'
Active power output (units determined by
power output options)
'O_QGEN'
Reactive power output (units determined by
power output options)
'O_MVA'
abs(PGEN+jQGEN) (units determined by pow-
er output options)
'O_PMAX'
Active power upper limit (units determined by
power output options)
'O_PMIN'
Active power lower limit (units determined by
power output options)
'O_QMAX'
Reactive power upper limit (units determined
by power output options)
'O_QMIN'
Reactive power lower limit (units determined
by power output options)
'IFMAX'
Non-conventional source per unit maximum
total fault current magnitude
'DBVMIN'
Non-conventional source per unit dead-band
minimum voltage
'DBVMAX'
Non-conventional source per unit dead-band
maximum voltage
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of MACHS returned by the
GET_MACHINE_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer MACHS
number of elements in each column of RARRAY that are set by this
API. MACHS is identical to the value of MACHS returned by the
GET_MACHINE_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value
IERR = 7
Sequence data not in case (when STRING =
'RPOS', 'XSUBTR', 'XTRANS', or 'XSYNCH')

---

## AMACHTYPES

**Python syntax**: `ierr, types = amachtypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of speci-
fied STRING values that are valid input values to any of the data retrieval routines of the machine data fam-
ily (aMachInt, aMachReal, aMachCplx and aMachChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = amachtypes(string)
Fortran command syntax:
CALL GET_MACHINE_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the machine data family (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
machine data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## ALODBUSCHAR

**Python syntax**: `ierr, carray = alodbuschar(sid, flag, string)`

13.5. Load Bus Data
The load bus data family of subsystem data retrieval APIs returns arrays of data for buses in a specified sub-
system. One of the input items to each API allows the user to elect either to retrieve data for all subsystem
buses, or to restrict the array entries to data for a subset of buses according to their bus and/or load config-
uration and statuses.
Data for subsystem buses is returned from all APIs in the load bus data family in the same order: ascending
bus number order or alphabetic extended bus name order, according to the bus output option setting in
effect at the time the API is referenced.
13.5.1. ALODBUSCHAR
Use this API to return an array of character values for subsystem buses.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, carray = alodbuschar(sid, flag, string)
Fortran command syntax:
CALL GET_LOAD_BUS_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service load buses (type code 1, 2
or 3) with at least one in-service load.
FLAG = 2
for only in-service load buses (type code 1, 2
or 3), including those with only out-of-service
loads.
FLAG = 3
for all in-service buses, including those that
are not load buses.
FLAG = 4
for all load buses, including those with only
out-of-service loads.
FLAG = 5
for all buses, including those that are not load
buses.
FLAG = 10
for only in-service load buses (type code 1,
2 or 3) with at least one in-service scalable
load.
FLAG = 11
for only in-service load buses (type code 1, 2
or 3) with at least one scalable load, including
those with all such loads out-of-service.
FLAG = 12
for all load buses with at least one scalable
load, including those with all such loads out-
of-service.
FLAG = 20
for only in-service load buses (type code 1, 2
or 3) with at least one in-service fixed load.
FLAG = 21
for only in-service load buses (type code 1, 2
or 3) with at least one fixed load, including
those with all such loads out-of-service.
FLAG = 22
for all load buses with at least one fixed load,
including those with all such loads out-of-ser-
vice.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or load quanti-
ties desired (input; no default allowed).
'NAME'
Bus name (12 characters).
'EXNAME'
Extended bus name (18 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_LOAD_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of CARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_LOAD_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ALODBUSCOUNT

**Python syntax**: `ierr, buses = alodbuscount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the load bus data family.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, buses = alodbuscount(sid, flag)
Fortran command syntax:
CALL GET_LOAD_BUS_COUNT(SID, FLAG, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service load buses (type code 1, 2
or 3) with at least one in-service load.
FLAG = 2
for only in-service load buses (type code 1, 2
or 3), including those with only out-of-service
loads.
FLAG = 3
for all in-service buses, including those that
are not load buses.
FLAG = 4
for all load buses, including those with only
out-of-service loads.
FLAG = 5
for all buses, including those that are not load
buses.
FLAG = 10
for only in-service load buses (type code 1,
2 or 3) with at least one in-service scalable
load.
FLAG = 11
for only in-service load buses (type code 1, 2
or 3) with at least one scalable load, including
those with all such loads out-of-service.
FLAG = 12
for all load buses with at least one scalable
load, including those with all such loads out-
of-service.
FLAG = 20
for only in-service load buses (type code 1, 2
or 3) with at least one in-service fixed load.
FLAG = 21
for only in-service load buses (type code 1, 2
or 3) with at least one fixed load, including
those with all such loads out-of-service.
FLAG = 22
for all load buses with at least one fixed load,
including those with all such loads out-of-ser-
vice.
Integer BUSES
number of buses in the subsystem indicated by SID that meet the
editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, BUSES returned
IERR = 1
Working case is empty; BUSES returned as 0
IERR = 2
Invalid SID value; BUSES returned as 0
IERR = 3
Invalid FLAG value; BUSES returned as 0

---

## ALODBUSCPLX

**Python syntax**: `ierr, xarray = alodbuscplx(sid, flag, string)`

Use this API to return an array of complex values for subsystem buses.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, xarray = alodbuscplx(sid, flag, string)
Fortran command syntax:
CALL GET_LOAD_BUS_COMPLEX(SID,FLAG,NSTR,STRING,DIM,XARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service load buses (type code 1, 2
or 3) with at least one in-service load.
FLAG = 2
for only in-service load buses (type code 1, 2
or 3), including those with only out-of-service
loads.
FLAG = 3
for all in-service buses, including those that
are not load buses.
FLAG = 4
for all load buses, including those with only
out-of-service loads.
FLAG = 5
for all buses, including those that are not load
buses.
FLAG = 10
for only in-service load buses (type code 1,
2 or 3) with at least one in-service scalable
load.
FLAG = 11
for only in-service load buses (type code 1, 2
or 3) with at least one scalable load, including
those with all such loads out-of-service.
FLAG = 12
for all load buses with at least one scalable
load, including those with all such loads out-
of-service.
FLAG = 20
for only in-service load buses (type code 1, 2
or 3) with at least one in-service fixed load.
FLAG = 21
for only in-service load buses (type code 1, 2
or 3) with at least one fixed load, including
those with all such loads out-of-service.
FLAG = 22
for all load buses with at least one fixed load,
including those with all such loads out-of-ser-
vice.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or load quanti-
ties desired (input; no default allowed).
'VOLTAGE'
Actual bus voltage in pu rectangular coordi-
nates
'MVAACT'
Actual in-service constant MVA load
'MVANOM'
Nominal in-service constant MVA load at 1.0
pu voltage
'ILACT'
Actual in-service constant current load
'ILNOM'
Nominal in-service constant current load at
1.0 pu voltage
'YLACT'
Actual total in-service constant admittance
load
'YLNOM'
Nominal total in-service constant admittance
load at 1.0 pu voltage
'TOTALACT'
Actual in-service load
'TOTALNOM'
Nominal in-service load at 1.0 pu voltage
'MISMATCH'
Bus mismatch (0.0 if bus type code > 3)
'O_MVAACT'
Actual in-service constant MVA load (units de-
termined by power output options)
'O_MVANOM'
Nominal in-service constant MVA load at 1.0
pu voltage (units determined by power out-
put options)
'O_ILACT'
Actual in-service constant current load (units
determined by power output options)
'O_ILNOM'
Nominal in-service constant current load at
1.0 pu voltage (units determined by power
output options)
'O_YLACT'
Actual total in-service constant admittance
load (units determined by power output op-
tions)
'O_YLNOM'
Nominal total in-service constant admittance
load at 1.0 pu voltage (units determined by
power output options)
'O_TOTALACT'
Actual in-service load (units determined by
power output options)
'O_TOTALNOM'
Nominal in-service load at 1.0 pu voltage
(units determined by power output options)
'O_MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (units
determined by power output options)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_LOAD_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of XARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_LOAD_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ALODBUSINT

**Python syntax**: `ierr, iarray = alodbusint(sid, flag, string)`

Use this API to return an array of integer values for subsystem buses.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, iarray = alodbusint(sid, flag, string)
Fortran command syntax:
CALL GET_LOAD_BUS_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service load buses (type code 1, 2
or 3) with at least one in-service load.
FLAG = 2
for only in-service load buses (type code 1, 2
or 3), including those with only out-of-service
loads.
FLAG = 3
for all in-service buses, including those that
are not load buses.
FLAG = 4
for all load buses, including those with only
out-of-service loads.
FLAG = 5
for all buses, including those that are not load
buses.
FLAG = 10
for only in-service load buses (type code 1,
2 or 3) with at least one in-service scalable
load.
FLAG = 11
for only in-service load buses (type code 1, 2
or 3) with at least one scalable load, including
those with all such loads out-of-service.
FLAG = 12
for all load buses with at least one scalable
load, including those with all such loads out-
of-service.
FLAG = 20
for only in-service load buses (type code 1, 2
or 3) with at least one in-service fixed load.
FLAG = 21
for only in-service load buses (type code 1, 2
or 3) with at least one fixed load, including
those with all such loads out-of-service.
FLAG = 22
for all load buses with at least one fixed load,
including those with all such loads out-of-ser-
vice.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or load quanti-
ties desired (input; no default allowed).
'NUMBER'
Bus number
'STATION'
Substation number (0 if bus is not in a substa-
tion)
'SECTION'
Bus section number (0 if bus is not represent-
ed by multiple bus sections)
'TYPE'
Bus type code
'AREA'
Bus area number
'ZONE'
Bus zone number
'OWNER'
Bus owner number
'DUMMY'
Returns 1 if the bus is a dummy bus of a mul-
tisection line, or 0 if it is not
'STATUS'
Inferred load status. Returns 1 if the bus type
code is 1, 2 or 3 and at least one in-service
load is present or 0 otherwise
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_LOAD_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of IARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_LOAD_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ALODBUSREAL

**Python syntax**: `ierr, rarray = alodbusreal(sid, flag, string)`

Use this API to return an array of real values for subsystem buses.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, rarray = alodbusreal(sid, flag, string)
Fortran command syntax:
CALL GET_LOAD_BUS_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service load buses (type code 1, 2
or 3) with at least one in-service load.
FLAG = 2
for only in-service load buses (type code 1, 2
or 3), including those with only out-of-service
loads.
FLAG = 3
for all in-service buses, including those that
are not load buses.
FLAG = 4
for all load buses, including those with only
out-of-service loads.
FLAG = 5
for all buses, including those that are not load
buses.
FLAG = 10
for only in-service load buses (type code 1,
2 or 3) with at least one in-service scalable
load.
FLAG = 11
for only in-service load buses (type code 1, 2
or 3) with at least one scalable load, including
those with all such loads out-of-service.
FLAG = 12
for all load buses with at least one scalable
load, including those with all such loads out-
of-service.
FLAG = 20
for only in-service load buses (type code 1, 2
or 3) with at least one in-service fixed load.
FLAG = 21
for only in-service load buses (type code 1, 2
or 3) with at least one fixed load, including
those with all such loads out-of-service.
FLAG = 22
for all load buses with at least one fixed load,
including those with all such loads out-of-ser-
vice.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or load quanti-
ties desired (input; no default allowed).
'BASE'
Bus base voltage, in kV
'PU'
Actual bus voltage magnitude, in pu
'KV'
Actual bus voltage magnitude, in kV (in pu if
base voltage is 0.0)
'ANGLE'
Bus voltage phase angle, in radians
'ANGLED'
Bus voltage phase angle, in degrees
'MVAACT'
Actual in-service constant MVA load
'MVANOM'
Nominal in-service constant MVA load at 1.0
pu voltage
'ILACT'
Actual in-service constant current load
'ILNOM'
Nominal in-service constant current load at
1.0 pu voltage
'YLACT'
Actual total in-service constant admittance
load
'YLNOM'
Nominal total in-service constant admittance
load at 1.0 pu voltage
'TOTALACT'
Actual in-service load
'TOTALNOM'
Nominal in-service load at 1.0 pu voltage
'MISMATCH'
Bus mismatch (0.0 if bus type code > 3)
'O_MVAACT'
Actual in-service constant MVA load (units de-
termined by power output options)
'O_MVANOM'
Nominal in-service constant MVA load at 1.0
pu voltage (units determined by power out-
put options)
'O_ILACT'
Actual in-service constant current load (units
determined by power output options)
'O_ILNOM'
Nominal in-service constant current load at
1.0 pu voltage (units determined by power
output options)
'O_YLACT'
Actual total in-service constant admittance
load (units determined by power output op-
tions)
'O_YLNOM'
Nominal total in-service constant admittance
load at 1.0 pu voltage (units determined by
power output options)
'O_TOTALACT'
Actual in-service load (units determined by
power output options)
'O_TOTALNOM'
Nominal in-service load at 1.0 pu voltage
(units determined by power output options)
'O_MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (units
determined by power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_LOAD_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of RARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_LOAD_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Real RARRAY (NSTR*DIM)
(output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ALODBUSTYPES

**Python syntax**: `ierr, types = alodbustypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of speci-
fied STRING values that are valid input values to any of the data retrieval routines of the load bus data fam-
ily (aLodBusInt, aLodBusReal, aLodBusCplx and aLodBusChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = alodbustypes(string)
Fortran command syntax:
CALL GET_LOAD_BUS_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the load bus data family (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
load bus data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## ALOADCHAR

**Python syntax**: `ierr, carray = aloadchar(sid, flag, string)`

13.6. Load Data
The load data family of subsystem data retrieval APIs returns arrays of data for loads in a specified subsystem.
One of the input items to each API allows the user to elect either to retrieve data for all subsystem loads,
or to restrict the array entries to data for a subset of loads according to their bus and/or load configuration
and statuses.
Data for subsystem loads is returned from all APIs in the load data family in the same order: ascending bus
number order or alphabetic extended bus name order, according to the bus output option setting in effect
at the time the API is referenced; multiple loads at the same bus are in ascending load identifier order.
13.6.1. ALOADCHAR
Use this API to return an array of character values for subsystem loads.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, carray = aloadchar(sid, flag, string)
Fortran command syntax:
CALL GET_LOAD_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,LOADS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem loads to include (input; 1 by de-
fault).
FLAG = 1
for only in-service loads at in-service buses
(type code < 4).
FLAG = 2
for all loads at in-service buses (type code <
4).
FLAG = 3
for only in-service loads, including those at
type 4 buses.
FLAG = 4
for all loads.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or load quanti-
ties desired (input; no default allowed).
'ID'
Load identifier (2 characters).
'NAME'
Bus name (12 characters).
'EXNAME'
Extended bus name (18 characters).
'LODTYPE'
Load type description (12 characters).
'LOADNAME'
Load name description (40 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of LOADS returned by the
GET_LOAD_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer LOADS
number of elements in each column of CARRAY that are set by
this API. LOADS is identical to the value of LOADS returned by the
GET_LOAD_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ALOADCOUNT

**Python syntax**: `ierr, loads = aloadcount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the load data family.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, loads = aloadcount(sid, flag)
Fortran command syntax:
CALL GET_LOAD_COUNT(SID, FLAG, LOADS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem loads to include (input; 1 by de-
fault).
FLAG = 1
for only in-service loads at in-service buses
(type code < 4).
FLAG = 2
for all loads at in-service buses (type code <
4).
FLAG = 3
for only in-service loads, including those at
type 4 buses.
FLAG = 4
for all loads.
Integer LOADS
number of loads in the subsystem indicated by SID that meet the
editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, LOADS returned
IERR = 1
Working case is empty; LOADS returned as 0
IERR = 2
Invalid SID value; LOADS returned as 0
IERR = 3
Invalid FLAG value; LOADS returned as 0

---

## ALOADCPLX

**Python syntax**: `ierr, xarray = aloadcplx(sid, flag, string)`

Use this API to return an array of complex values for subsystem loads.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, xarray = aloadcplx(sid, flag, string)
Fortran command syntax:
CALL GET_LOAD_COMPLEX(SID,FLAG,NSTR,STRING,DIM,XARRAY,LOADS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem loads to include (input; 1 by de-
fault).
FLAG = 1
for only in-service loads at in-service buses
(type code < 4).
FLAG = 2
for all loads at in-service buses (type code <
4).
FLAG = 3
for only in-service loads, including those at
type 4 buses.
FLAG = 4
for all loads.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or load quanti-
ties desired. NOTE: In the description below, the "net" values is the
load value minus any in-service distributed generation on that load
feeder. (input; no default allowed).
'MVAACT'
Actual in-service constant MVA load (in MW
and Mvar)
'MVANOM'
Nominal in-service constant MVA load at 1.0
pu voltage (in MW and Mvar)
'ILACT'
Actual in-service constant current load (in
MW and Mvar)
'ILNOM'
Nominal in-service constant current load at
1.0 pu voltage (in MW and Mvar)
'YLACT'
Actual total in-service constant admittance
load (in MW and Mvar)
'YLNOM'
Nominal total in-service constant admittance
load at 1.0 pu voltage (in MW and Mvar)
'TOTALACT'
Actual in-service load (in MW and Mvar)
'TOTALNOM'
Nominal in-service load at 1.0 pu voltage (in
MW and Mvar)
'LDGNACT'
Actual in-service distributed generation
'LDGNNOM'
Nominal in-service distributed generation
'YNEG'
Nominal exceptional negative sequence load
(at 1.0 pu voltage)
'YZERO'
Nominal exceptional zero sequence load (at
1.0 pu voltage)
'O_MVAACT'
Actual in-service constant MVA load (units de-
termined by power output options)
'O_MVANOM'
Nominal in-service constant MVA load at 1.0
pu voltage (units determined by power out-
put options)
'O_ILACT'
Actual in-service constant current load (units
determined by power output options)
'O_ILNOM'
Nominal in-service constant current load at
1.0 pu voltage (units determined by power
output options)
'O_YLACT'
Actual total in-service constant admittance
load (units determined by power output op-
tions)
'O_YLNOM'
Nominal total in-service constant admittance
load at 1.0 pu voltage (units determined by
power output options)
'O_TOTALACT'
Actual in-service load (units determined by
power output options)
'O_TOTALNOM'
Nominal in-service load at 1.0 pu voltage
(units determined by power output options)
'O_LDGNACT'
Actual in-service distributed generation
'O_LDGNNOM'
Nominal in-service distributed generation
'O_YNEG'
Nominal exceptional negative sequence load
(at 1.0 pu voltage)
'O_YZERO'
Nominal exceptional zero sequence load (at
1.0 pu voltage)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of LOADS returned by the
GET_LOAD_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer LOADS
number of elements in each column of XARRAY that are set by
this API. LOADS is identical to the value of LOADS returned by the
GET_LOAD_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ALOADINT

**Python syntax**: `ierr, iarray = aloadint(sid, flag, string)`

Use this API to return an array of integer values for subsystem loads.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, iarray = aloadint(sid, flag, string)
Fortran command syntax:
CALL GET_LOAD_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,LOADS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem loads to include (input; 1 by de-
fault).
FLAG = 1
for only in-service loads at in-service buses
(type code < 4).
FLAG = 2
for all loads at in-service buses (type code <
4).
FLAG = 3
for only in-service loads, including those at
type 4 buses.
FLAG = 4
for all loads.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or load quanti-
ties desired (input; no default allowed).
'NUMBER'
Bus number
'STATION'
Substation number (0 if bus is not in a substa-
tion)
'SECTION'
Bus section number (0 if bus is not represent-
ed by multiple bus sections)
'NODE'
Node number (0 if bus is not in a substation)
'AREA'
Load area number
'ZONE'
Load zone number
'OWNER'
Load owner number
'STATUS'
Load status
'SCALE'
Scalable load flag
'INTRPT'
Interruptible load flag (1 for interruptible, 0
for non-interruptible)
'CGR'
Grounding code (0 for an ungrounded load, 1
for a grounded load)
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of LOADS returned by the
GET_LOAD_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer LOADS
number of elements in each column of IARRAY that are set by
this API. LOADS is identical to the value of LOADS returned by the
GET_LOAD_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value
IERR = 7
Sequence data not in case (when STRING =
'CGR')

---

## ALOADREAL

**Python syntax**: `ierr, rarray = aloadreal(sid, flag, string)`

Use this API to return an array of real values for subsystem loads.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, rarray = aloadreal(sid, flag, string)
Fortran command syntax:
CALL GET_LOAD_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,LOADS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem loads to include (input; 1 by de-
fault).
FLAG = 1
for only in-service loads at in-service buses
(type code < 4).
FLAG = 2
for all loads at in-service buses (type code <
4).
FLAG = 3
for only in-service loads, including those at
type 4 buses.
FLAG = 4
for all loads.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or load quanti-
ties desired. NOTE: In the description below, the "net" values is the
load value minus any in-service distributed generation on that load
feeder. (input; no default allowed).
'MVAACT'
Actual in-service constant MVA load, in MVA
'MVANOM'
Nominal in-service constant MVA load at 1.0
pu voltage, in MVA
'ILACT'
Actual in-service constant current load, in
MVA
'ILNOM'
Nominal in-service constant current load at
1.0 pu voltage, in MVA
'YLACT'
Actual total in-service constant admittance
load, in MVA
'YLNOM'
Nominal total in-service constant admittance
load at 1.0 pu voltage, in MVA
'TOTALACT'
Actual in-service load, in MVA
'TOTALNOM'
Nominal in-service load at 1.0 pu voltage, in
MVA
'YNEG'
Nominal negative sequence total load at 1.0
pu voltage, in MVA
'YZERO'
Nominal zero sequence total load at 1.0 pu
voltage, in MVA
'O_MVAACT'
Actual in-service constant MVA load (units de-
termined by power output options)
'O_MVANOM'
Nominal in-service constant MVA load at 1.0
pu voltage (units determined by power out-
put options)
'O_ILACT'
Actual in-service constant current load (units
determined by power output options)
'O_ILNOM'
Nominal in-service constant current load at
1.0 pu voltage (units determined by power
output options)
'O_YLACT'
Actual total in-service constant admittance
load (units determined by power output op-
tions)
'O_YLNOM'
Nominal total in-service constant admittance
load at 1.0 pu voltage (units determined by
power output options)
'O_TOTALACT'
Actual in-service load (units determined by
power output options)
'O_TOTALNOM'
Nominal in-service load at 1.0 pu voltage
(units determined by power output options)
'O_YNEG'
Nominal negative sequence total load at 1.0
pu voltage (units determined by power out-
put options)
'O_YZERO'
Nominal zero sequence total load at 1.0 pu
voltage (units determined by power output
options)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of LOADS returned by the
GET_LOAD_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer LOADS
number of elements in each column of RARRAY that are set by
this API. LOADS is identical to the value of LOADS returned by the
GET_LOAD_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value
IERR = 7
Sequence data not in case (when STRING =
'YNEG', 'O_YNEG', 'YZERO' or 'O_YZERO')

---

## ALOADTYPES

**Python syntax**: `ierr, types = aloadtypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the load data family
(aLoadInt, aLoadReal, aLoadCplx and aLoadChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = aloadtypes(string)
Fortran command syntax:
CALL GET_LOAD_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the load data family (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
load data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## AFXSHNTBUSCHAR

**Python syntax**: `ierr, carray = afxshntbuschar(sid, flag, string)`

13.7. Fixed Shunt Bus Data
The fixed shunt bus data family of subsystem data retrieval APIs returns arrays of data for buses in a specified
subsystem. One of the input items to each API allows the user to elect either to retrieve data for all subsystem
buses, or to restrict the array entries to data for a subset of buses according to their bus and/or fixed shunt
configuration and statuses.
Data for subsystem buses is returned from all APIs in the fixed shunt bus data family in the same order:
ascending bus number order or alphabetic extended bus name order, according to the bus output option
setting in effect at the time the API is referenced.
13.7.1. AFXSHNTBUSCHAR
Use this API to return an array of character values for subsystem buses.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, carray = afxshntbuschar(sid, flag, string)
Fortran command syntax:
CALL GET_SHUNT_BUS_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service fixed shunt buses (type
code 1, 2 or 3) with at least one in-service
fixed shunt.
FLAG = 2
for only in-service fixed shunt buses (type
code 1, 2 or 3), including those with only out-
of-service fixed shunts.
FLAG = 3
for all in-service buses, including those that
are not fixed shunt buses.
FLAG = 4
for all fixed shunt buses, including those with
only out-of-service fixed shunts.
FLAG = 5
for all buses, including those that are not
fixed shunt buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or fixed shunt
quantities desired (input; no default allowed).
'NAME'
Bus name (12 characters).
'EXNAME'
Extended bus name (18 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_SHUNT_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of CARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_SHUNT_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AFXSHNTBUSCOUNT

**Python syntax**: `ierr, buses = afxshntbuscount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the fixed shunt bus data family.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, buses = afxshntbuscount(sid, flag)
Fortran command syntax:
CALL GET_SHUNT_BUS_COUNT(SID, FLAG, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service fixed shunt buses (type
code 1, 2 or 3) with at least one in-service
fixed shunt.
FLAG = 2
for only in-service fixed shunt buses (type
code 1, 2 or 3), including those with only out-
of-service fixed shunts.
FLAG = 3
for all in-service buses, including those that
are not fixed shunt buses.
FLAG = 4
for all fixed shunt buses, including those with
only out-of-service fixed shunts.
FLAG = 5
for all buses, including those that are not
fixed shunt buses.
Integer BUSES
number of buses in the subsystem indicated by SID that meet the
editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, BUSES returned
IERR = 1
Working case is empty; BUSES returned as 0
IERR = 2
Invalid SID value; BUSES returned as 0
IERR = 3
Invalid FLAG value; BUSES returned as 0

---

## AFXSHNTBUSCPLX

**Python syntax**: `ierr, xarray = afxshntbuscplx(sid, flag, string)`

Use this API to return an array of complex values for subsystem buses.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, xarray = afxshntbuscplx(sid, flag, string)
Fortran command syntax:
CALL GET_SHUNT_BUS_COMPLEX(SID,FLAG,NSTR,STRING,DIM,XARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service fixed shunt buses (type
code 1, 2 or 3) with at least one in-service
fixed shunt.
FLAG = 2
for only in-service fixed shunt buses (type
code 1, 2 or 3), including those with only out-
of-service fixed shunts.
FLAG = 3
for all in-service buses, including those that
are not fixed shunt buses.
FLAG = 4
for all fixed shunt buses, including those with
only out-of-service fixed shunts.
FLAG = 5
for all buses, including those that are not
fixed shunt buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or fixed shunt
quantities desired (input; no default allowed).
'VOLTAGE'
Actual bus voltage, in pu, rectangular coordi-
nates
'PU_GBZERO'
Zero sequence total nominal in-service fixed
bus shunt, in pu
'SHUNTACT'
Total actual in-service fixed bus shunt (in MW
and Mvar)
'SHUNTNOM'
Total nominal in-service fixed bus shunt at
1.0 pu voltage (in MW and Mvar)
'GBZERO'
Zero sequence total nominal in-service fixed
bus shunt (in MW and Mvar)
'MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (in
MW and Mvar)
'O_SHUNTACT'
Total actual in-service fixed bus shunt (units
determined by power output options)
'O_SHUNTNOM'
Total nominal in-service fixed bus shunt at
1.0 pu voltage (units determined by power
output options)
'O_GBZERO'
Zero sequence total nominal in-service fixed
bus shunt (units determined by power output
options)
'O_MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (units
determined by power output options)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_SHUNT_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of XARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_SHUNT_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value
IERR = 7
Sequence data not in case; when STRING =
'PU_GBZERO', 'GBZERO' and 'O_GBZERO'

---

## AFXSHNTBUSINT

**Python syntax**: `ierr, iarray = afxshntbusint(sid, flag, string)`

Use this API to return an array of integer values for subsystem buses.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, iarray = afxshntbusint(sid, flag, string)
Fortran command syntax:
CALL GET_SHUNT_BUS_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service fixed shunt buses (type
code 1, 2 or 3) with at least one in-service
fixed shunt.
FLAG = 2
for only in-service fixed shunt buses (type
code 1, 2 or 3), including those with only out-
of-service fixed shunts.
FLAG = 3
for all in-service buses, including those that
are not fixed shunt buses.
FLAG = 4
for all fixed shunt buses, including those with
only out-of-service fixed shunts.
FLAG = 5
for all buses, including those that are not
fixed shunt buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or fixed shunt
quantities desired (input; no default allowed).
'NUMBER'
Bus number
'STATION'
Substation number (0 if bus is not in a substa-
tion)
'SECTION'
Bus section number (0 if bus is not represent-
ed by multiple bus sections)
'TYPE'
Bus type code
'AREA'
Bus area number
'ZONE'
Bus zone number
'OWNER'
Bus owner number
'DUMMY'
Returns 1 if the bus is a dummy bus of a mul-
tisection line or 0 if it is not
'STATUS'
Inferred shunt status. Returns 1 if the bus
type code is 1 2 or 3 and at least one in-ser-
vice fixed shunt is present or 0 otherwise
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_SHUNT_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of IARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_SHUNT_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AFXSHNTBUSREAL

**Python syntax**: `ierr, rarray = afxshntbusreal(sid, flag, string)`

Use this API to return an array of real values for subsystem buses.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, rarray = afxshntbusreal(sid, flag, string)
Fortran command syntax:
CALL GET_SHUNT_BUS_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service fixed shunt buses (type
code 1, 2 or 3) with at least one in-service
fixed shunt.
FLAG = 2
for only in-service fixed shunt buses (type
code 1, 2 or 3), including those with only out-
of-service fixed shunts.
FLAG = 3
for all in-service buses, including those that
are not fixed shunt buses.
FLAG = 4
for all fixed shunt buses, including those with
only out-of-service fixed shunts.
FLAG = 5
for all buses, including those that are not
fixed shunt buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or fixed shunt
quantities desired (input; no default allowed).
'BASE'
Bus base voltage, in kV
'PU'
Actual bus voltage magnitude, in pu
'KV'
Actual bus voltage magnitude, in kV (in pu if
base voltage is 0.0)
'ANGLE'
Bus voltage phase angle, in radians
'ANGLED'
Bus voltage phase angle, in degrees
'PU_GBZERO'
Zero sequence total nominal in-service fixed
bus shunt, in pu
'SHUNTACT'
Total actual in-service fixed bus shunt, in MVA
'SHUNTNOM'
Total nominal in-service fixed bus shunt at
1.0 pu voltage, in MVA
'GBZERO'
Zero sequence total nominal in-service fixed
bus shunt, in MVA
'MISMATCH'
Bus mismatch (0.0 if bus type code > 3), in
MVA
'O_SHUNTACT'
Total actual in-service fixed bus shunt (units
determined by power output options)
'O_SHUNTNOM'
Total nominal in-service fixed bus shunt at
1.0 pu voltage (units determined by power
output options)
'O_GBZERO'
Zero sequence total nominal in-service fixed
bus shunt (units determined by power output
options)
'O_MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (units
determined by power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_SHUNT_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of RARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_SHUNT_BUS_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value
IERR = 7
Sequence data not in case; when STRING =
'PU_GBZERO', 'GBZERO' and 'O_GBZERO'

---

## AFXSHNTBUSTYPES

**Python syntax**: `ierr, types = afxshntbustypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of speci-
fied STRING values that are valid input values to any of the data retrieval routines of the fixed shunt bus da-
ta family (aFxShntBusInt, aFxShntBusReal, aFxShntBusCplx and aFxShntBusChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = afxshntbustypes(string)
Fortran command syntax:
CALL GET_SHUNT_BUS_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the fixed shunt bus data family (input; no default al-
lowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
fixed shunt bus data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## AFXSHUNTCHAR

**Python syntax**: `ierr, carray = afxshuntchar(sid, flag, string)`

13.8. Fixed Shunt Data
The fixed shunt data family of subsystem data retrieval APIs returns arrays of data for fixed bus shunts in a
specified subsystem. One of the input items to each API allows the user to elect either to retrieve data for all
subsystem fixed bus shunts, or to restrict the array entries to data for a subset of fixed bus shunts according
to their bus and/or fixed shunt configuration and statuses.
Data for subsystem fixed bus shunts is returned from all APIs in the fixed shunt data family in the same order:
ascending bus number order or alphabetic extended bus name order, according to the bus output option
setting in effect at the time the API is referenced; multiple fixed shunts at the same bus are in ascending
shunt identifier order.
13.8.1. AFXSHUNTCHAR
Use this API to return an array of character values for subsystem fixed shunts.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, carray = afxshuntchar(sid, flag, string)
Fortran command syntax:
CALL GET_SHUNT_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,SHUNTS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem fixed bus shunts to include (input;
1 by default).
FLAG = 1
for only in-service fixed shunts at in-service
buses (type code < 4).
FLAG = 2
for all fixed shunts at in-service buses (type
code < 4).
FLAG = 3
for only in-service fixed shunts, including
those at type 4 buses.
FLAG = 4
for all fixed bus shunts.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or fixed shunt
quantities desired (input; no default allowed).
'ID'
Shunt identifier (2 characters).
'NAME'
Bus name (12 characters).
'EXNAME'
Extended bus name (18 characters).
'SHNAME'
Shunt name (40 characters).
Integer DIM
number of elements in each column of the array CARRAY DIM
must be as least as large as the value of SHUNTS returned by the
GET_SHUNT_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer SHUNTS
number of elements in each column of CARRAY that are set by this
API. SHUNTS is identical to the value of SHUNTS returned by the
GET_SHUNT_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AFXSHUNTCOUNT

**Python syntax**: `ierr, shunts = afxshuntcount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the fixed shunt data family.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, shunts = afxshuntcount(sid, flag)
Fortran command syntax:
CALL GET_SHUNT_COUNT(SID, FLAG, SHUNTS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem fixed bus shunts to include (input;
1 by default).
FLAG = 1
for only in-service fixed shunts at in-service
buses (type code < 4).
FLAG = 2
for all fixed shunts at in-service buses (type
code < 4).
FLAG = 3
for only in-service fixed shunts, including
those at type 4 buses.
FLAG = 4
for all fixed bus shunts.
Integer SHUNTS
number of fixed bus shunts in the subsystem indicated by SID that
meet the editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, SHUNTS returned
IERR = 1
Working case is empty; SHUNTS returned as 0
IERR = 2
Invalid SID value; SHUNTS returned as 0
IERR = 3
Invalid FLAG value; SHUNTS returned as 0

---

## AFXSHUNTCPLX

**Python syntax**: `ierr, xarray = afxshuntcplx(sid, flag, string)`

Use this API to return an array of complex values for subsystem fixed shunts.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, xarray = afxshuntcplx(sid, flag, string)
Fortran command syntax:
CALL GET_SHUNT_COMPLEX(SID,FLAG,NSTR,STRING,DIM,XARRAY,SHUNTS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem fixed bus shunts to include (input;
1 by default).
FLAG = 1
for only in-service fixed shunts at in-service
buses (type code < 4).
FLAG = 2
for all fixed shunts at in-service buses (type
code < 4).
FLAG = 3
for only in-service fixed shunts, including
those at type 4 buses.
FLAG = 4
for all fixed bus shunts.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or fixed shunt
quantities desired (input; no default allowed).
'PU_GBZERO'
Zero sequence nominal fixed bus shunt, in
per unit
'SHUNTACT'
Actual in-service fixed bus shunt (in MW and
Mvar)
'SHUNTNOM'
Nominal fixed bus shunt at 1.0 pu voltage (in
MW and Mvar)
'GBZERO'
Zero sequence nominal fixed bus shunt (in
MW and Mvar)
'O_SHUNTACT'
Actual in-service fixed bus shunt (units deter-
mined by power output options)
'O_SHUNTNOM'
Nominal fixed bus shunt at 1.0 pu voltage
(units determined by power output options)
'O_GBZERO'
Zero sequence nominal fixed bus shunt (units
determined by power output options)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of SHUNTS returned by the
GET_SHUNT_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer SHUNTS
number of elements in each column of XARRAY that are set by this
API. SHUNTS is identical to the value of SHUNTS returned by the
GET_SHUNT_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value
IERR = 7
Sequence data not in case; when STRING =
'PU_GBZERO', 'GBZERO' and 'O_GBZERO'

---

## AFXSHUNTINT

**Python syntax**: `ierr, iarray = afxshuntint(sid, flag, string)`

Use this API to return an array of integer values for subsystem fixed shunts.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, iarray = afxshuntint(sid, flag, string)
Fortran command syntax:
CALL GET_SHUNT_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,SHUNTS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem fixed bus shunts to include (input;
1 by default).
FLAG = 1
for only in-service fixed shunts at in-service
buses (type code < 4).
FLAG = 2
for all fixed shunts at in-service buses (type
code < 4).
FLAG = 3
for only in-service fixed shunts, including
those at type 4 buses.
FLAG = 4
for all fixed bus shunts.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or fixed shunt
quantities desired (input; no default allowed).
'NUMBER'
Bus number
'STATION'
Substation number (0 if bus is not in a substa-
tion)
'SECTION'
Bus section number (0 if bus is not represent-
ed by multiple bus sections)
'NODE'
Node number (0 if bus is not in a substation)
'STATUS'
Shunt status
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of SHUNTS returned by the
GET_SHUNT_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer SHUNTS
number of elements in each column of IARRAY that are set by this
API. SHUNTS is identical to the value of SHUNTS returned by the
GET_SHUNT_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AFXSHUNTREAL

**Python syntax**: `ierr, rarray = afxshuntreal(sid, flag, string)`

Use this API to return an array of real values for subsystem fixed shunts.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, rarray = afxshuntreal(sid, flag, string)
Fortran command syntax:
CALL GET_SHUNT_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,SHUNTS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem fixed bus shunts to include (input;
1 by default).
FLAG = 1
for only in-service fixed shunts at in-service
buses (type code < 4).
FLAG = 2
for all fixed shunts at in-service buses (type
code < 4).
FLAG = 3
for only in-service fixed shunts, including
those at type 4 buses.
FLAG = 4
for all fixed bus shunts.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or fixed shunt
quantities desired (input; no default allowed).
'PU_GBZERO'
Zero sequence nominal fixed bus shunt, in pu
'SHUNTACT'
Actual in-service fixed bus shunt, in MVA
'SHUNTNOM'
Nominal fixed bus shunt at 1.0 pu voltage, in
MVA
'GBZERO'
Zero sequence nominal fixed bus shunt, in
MVA
'O_SHUNTACT'
Actual in-service fixed bus shunt (units deter-
mined by power output options)
'O_SHUNTNOM'
Nominal fixed bus shunt at 1.0 pu voltage
(units determined by power output options)
'O_GBZERO'
Zero sequence nominal fixed bus shunt (units
determined by power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of SHUNTS returned by the
GET_SHUNT_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer SHUNTS
number of elements in each column of RARRAY that are set by this
API. SHUNTS is identical to the value of SHUNTS returned by the
GET_SHUNT_COUNT API when it is called with the same values speci-
fied for SID and FLAG
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value
IERR = 7
Sequence data not in case; when STRING =
'PU_GBZERO', 'GBZERO' and 'O_GBZERO'

---

## AFXSHUNTTYPES

**Python syntax**: `ierr, types = afxshunttypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the fixed shunt data
family (aFxShuntInt, aFxShuntReal, aFxShuntCplx and aFxShuntChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = afxshunttypes(string)
Fortran command syntax:
CALL GET_SHUNT_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the fixed shunt data family (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
fixed shunt data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## ASWSHUNTBUSCHAR

**Python syntax**: `ierr, carray = aswshuntbuschar(sid, flag, string)`

13.9. Switched Shunt Bus Data
The switched shunt bus data family of subsystem data retrieval APIs returns arrays of data for buses in a
specified subsystem. One of the input items to each API allows the user to elect either to retrieve data for
all subsystem buses, or to restrict the array entries to data for a subset of buses according to their bus and/
or switched shunt configuration and statuses.
Data for subsystem buses is returned from all APIs in the switched shunt bus data family in the same order:
ascending bus number order or alphabetic extended bus name order, according to the bus output option
setting in effect at the time the API is referenced.
13.9.1. ASWSHUNTBUSCHAR
Use this API to return an array of character values for subsystem buses.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, carray = aswshuntbuschar(sid, flag, string)
Fortran command syntax:
CALL
GET_SWITCHED_SHUNT_BUS_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service switched shunt buses (type
code 1, 2 or 3) with at least one in-service
switched shunt.
FLAG = 2
for only in-service switched shunt buses (type
code 1, 2 or 3), including those with only out-
of-service switched shunts.
FLAG = 3
for all in-service buses, including those that
are not switched shunt buses.
FLAG = 4
for all switched shunt buses, including those
with only out-of-service switched shunts.
FLAG = 5
for all buses, including those that are not
switched shunt buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or switched
shunt quantities desired (input; no default allowed).
'NAME'
Bus name (12 characters).
'EXNAME'
Extended bus name (18 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_SWITCHED_SHUNT_BUS_COUNT API when it is called with the
same values specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of CARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_SWITCHED_SHUNT_BUS_COUNT API when it is called with the
same values specified for SID and FLAG (output).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ASWSHUNTBUSCOUNT

**Python syntax**: `ierr, buses = aswshntbuscount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the switched shunt bus data family.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, buses = aswshntbuscount(sid, flag)
Fortran command syntax:
CALL GET_SWITCHED_SHUNT_BUS_COUNT(SID, FLAG, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service switched shunt buses (type
code 1, 2 or 3) with at least one in-service
switched shunt.
FLAG = 2
for only in-service switched shunt buses (type
code 1, 2 or 3), including those with only out-
of-service switched shunts.
FLAG = 3
for all in-service buses, including those that
are not switched shunt buses.
FLAG = 4
for all switched shunt buses, including those
with only out-of-service switched shunts.
FLAG = 5
for all buses, including those that are not
switched shunt buses.
Integer BUSES
number of buses in the subsystem indicated by SID that meet the
editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, BUSES returned
IERR = 1
Working case is empty; BUSES returned as 0
IERR = 2
Invalid SID value; BUSES returned as 0
IERR = 3
Invalid FLAG value; BUSES returned as 0

---

## ASWSHUNTBUSCPLX

**Python syntax**: `ierr, xarray = aswshntbuscplx(sid, flag, string)`

Use this API to return an array of complex values for subsystem buses.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, xarray = aswshntbuscplx(sid, flag, string)
Fortran command syntax:
CALL
GET_SWITCHED_SHUNT_BUS_COMPLEX(SID,FLAG,NSTR,STRING,DIM,XARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service switched shunt buses (type
code 1, 2 or 3) with at least one in-service
switched shunt.
FLAG = 2
for only in-service switched shunt buses (type
code 1, 2 or 3), including those with only out-
of-service switched shunts.
FLAG = 3
for all in-service buses, including those that
are not switched shunt buses.
FLAG = 4
for all switched shunt buses, including those
with only out-of-service switched shunts.
FLAG = 5
for all buses, including those that are not
switched shunt buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or switched
shunt quantities desired (input; no default allowed).
'VOLTAGE'
Actual bus voltage, in pu, rectangular coordi-
nates
'MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (in
MW and Mvar)
'O_MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (units
determined by power output option setting)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_SWITCHED_SHUNT_BUS_COUNT API when it is called with the
same values specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of XARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_SWITCHED_SHUNT_BUS_COUNT API when it is called with the
same values specified for SID and FLAG (output).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ASWSHUNTBUSINT

**Python syntax**: `ierr, iarray = aswshntbusint(sid, flag, string)`

Use this API to return an array of integer values for subsystem buses.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, iarray = aswshntbusint(sid, flag, string)
Fortran command syntax:
CALL
GET_SWITCHED_SHUNT_BUS_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service switched shunt buses (type
code 1, 2 or 3) with at least one in-service
switched shunt.
FLAG = 2
for only in-service switched shunt buses (type
code 1, 2 or 3), including those with only out-
of-service switched shunts.
FLAG = 3
for all in-service buses, including those that
are not switched shunt buses.
FLAG = 4
for all switched shunt buses, including those
with only out-of-service switched shunts.
FLAG = 5
for all buses, including those that are not
switched shunt buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or switched
shunt quantities desired (input; no default allowed).
'NUMBER'
Bus number
'STATION'
Substation number (0 if bus is not in a substa-
tion)
'SECTION'
Bus section number (0 if bus is not represent-
ed by multiple bus sections)
'TYPE'
Bus type code
'AREA'
Bus area number
'ZONE'
Bus zone number
'OWNER'
Bus owner number
'DUMMY'
Returns 1 if the bus is a dummy bus of a mul-
tisection line or 0 if it is not
'STATUS'
Inferred shunt status. Returns 1 if the bus
type code is 1 2 or 3 and at least one in-ser-
vice switched shunt is present or 0 otherwise
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_SWITCHED_SHUNT_BUS_COUNT API when it is called with the
same values specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of IARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_SWITCHED_SHUNT_BUS_COUNT API when it is called with the
same values specified for SID and FLAG (output).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ASWSHUNTBUSREAL

**Python syntax**: `ierr, rarray = afswhntbusreal(sid, flag, string)`

Use this API to return an array of real values for subsystem buses.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, rarray = afswhntbusreal(sid, flag, string)
Fortran command syntax:
CALL
GET_SWITCHED_SHUNT_BUS_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for only in-service switched shunt buses (type
code 1, 2 or 3) with at least one in-service
switched shunt.
FLAG = 2
for only in-service switched shunt buses (type
code 1, 2 or 3), including those with only out-
of-service switched shunts.
FLAG = 3
for all in-service buses, including those that
are not switched shunt buses.
FLAG = 4
for all switched shunt buses, including those
with only out-of-service switched shunts.
FLAG = 5
for all buses, including those that are not
switched shunt buses.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or switched
shunt quantities desired (input; no default allowed).
'BASE'
Bus base voltage, in kV
'PU'
Actual bus voltage magnitude, in pu
'KV'
Actual bus voltage magnitude, in kV (in pu if
base voltage is 0.0)
'ANGLE'
Bus voltage phase angle, in radians
'ANGLED'
Bus voltage phase angle, in degrees
'PU_BSWZERO'
Zero sequence total nominal in-service
switched bus shunt, in pu
'BSWACT'
Total actual in-service switched bus shunt, in
MVAR
'BSWNOM'
Total nominal in-service switched bus shunt
at 1.0 pu voltage, in MVAR
'BSWZERO'
Zero sequence total nominal in-service
switched bus shunt, in MVAR
'MISMATCH'
Bus mismatch (0.0 if bus type code > 3), in
MVA
'O_BSWACT'
Total actual in-service switched bus shunt
(units determined by power output option
setting)
'O_BSWNOM'
Total nominal in-service switched bus shunt
at 1.0 pu voltage (units determined by power
output option setting)
'O_BSWZERO'
Zero sequence total nominal in-service
switched bus shunt (units determined by
power output option setting)
'O_MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (units
determined by power output option setting)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_SWITCHED_SHUNT_BUS_COUNT API when it is called with the
same values specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of RARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_SWITCHED_SHUNT_BUS_COUNT API when it is called with the
same values specified for SID and FLAG (output).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value
IERR = 7
Sequence data not in case; when STRING =
'PU_BSWZERO', BSWBZERO' and 'O_BSWZERO'

---

## ASWSHUNTBUSTYPES

**Python syntax**: `ierr, types = aswshntbustypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the switched shunt
bus data family (aSwShntBusInt, aSwShntBusReal, aSwShntBusCplx and aSwShntBusChar).
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, types = aswshntbustypes(string)
Fortran command syntax:
CALL GET_SWITCHED_SHUNT_BUS_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the switched shunt bus data family (input; no default al-
lowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING
value for any of the data retrieval routines in
the switched shunt bus data family (1 < n <
NSTR)
IERR = 99
Invalid NSTR value

---

## ASWSHCHAR

**Python syntax**: `ierr, carray = aswshchar(sid, flag, string)`

13.10. Switched Shunt Data
The switched shunt data family of subsystem data retrieval APIs returns arrays of data for switched shunts in
a specified subsystem. One of the input items to each API allows the user to elect either to retrieve data for
all subsystem switched shunts, or to restrict the array entries to data for switched shunts at in-service buses.
Data for subsystem switched shunts is returned from all APIs in the switched shunt data family in the same
order: ascending bus number order or alphabetic extended bus name order, according to the bus output
option setting in effect at the time the API is referenced.
13.10.1. ASWSHCHAR
Use this API to return an array of character values for subsystem switched shunts.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, carray = aswshchar(sid, flag, string)
Fortran command syntax:
CALL GET_SWITCHED_SHUNT_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,SHNTS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem switched shunts to include (input;
1 by default).
FLAG = 1
for only in-service switched shunts at in-ser-
vice buses (type code < 4).
FLAG = 2
for all switched shunts at in-service buses
(type code < 4).
FLAG = 3
for only in-service switched shunts, including
those at type 4 buses.
FLAG = 4
for all switched shunts.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or switched
shunt quantities desired (input; no default allowed).
'VSCNAME'
VSC dc line name; non-blank name is re-
turned only for those switched shunts for
which the control mode, MODSW, is 4 (12
characters).
'FACTSNAME'
FACTS device name; non-blank name is re-
turned only for those switched shunts for
which the control mode, MODSW, is 6 (12
characters).
'DEVICENAME'
VSC dc line name or FACTS device name;
non-blank name is returned only for those
switched shunts for which the control mode,
MODSW, is 4 or 6 (12 characters).
'ID'
Switched shunt identifier (2 characters).
'NAME'
Bus name (12 characters).
'EXNAME'
Extended bus name (18 characters).
'IREGNAME'
Bus name of regulated bus (12 characters).
'IREGEXNAME'
Extended bus name of regulated bus (18
characters).
'SWSNAME'
name of switched shunt (40 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of SHNTS returned by the
GET_SWITCHED_SHUNT_COUNT API when it is called with the same
values specified for SID and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer SHNTS
number of elements in each column of CARRAY that are set by
this API. SHNTS is identical to the value of SHNTS returned by the
GET_SWITCHED_SHUNT_COUNT API when it is called with the same
values specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ASWSHCOUNT

**Python syntax**: `ierr, shnts = aswshcount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the switched shunt data family.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, shnts = aswshcount(sid, flag)
Fortran command syntax:
CALL GET_SWITCHED_SHUNT_COUNT(SID, FLAG, SHNTS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem switched shunts to include (input;
1 by default).
FLAG = 1
for only in-service switched shunts at in-ser-
vice buses (type code < 4).
FLAG = 2
for all switched shunts at in-service buses
(type code < 4).
FLAG = 3
for only in-service switched shunts, including
those at type 4 buses.
FLAG = 4
for all switched shunts.
Integer SHNTS
number of switched shunts in the subsystem indicated by SID that
meet the editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, SHNTS returned
IERR = 1
Working case is empty; SHNTS returned as 0
IERR = 2
Invalid SID value; SHNTS returned as 0
IERR = 3
Invalid FLAG value; SHNTS returned as 0

---

## ASWSHCPLX

**Python syntax**: `ierr, xarray = aswshcplx(sid, flag, string)`

Use this API to return an array of complex values for subsystem switched shunts.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, xarray = aswshcplx(sid, flag, string)
Fortran command syntax:
CALL GET_SWITCHED_SHUNT_COMPLEX(SID, FLAG, NSTR, STRING, DIM, XARRAY,
SHNTS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem switched shunts to include (input;
1 by default).
FLAG = 1
for only in-service switched shunts at in-ser-
vice buses (type code < 4).
FLAG = 2
for all switched shunts at in-service buses
(type code < 4).
FLAG = 3
for only in-service switched shunts, including
those at type 4 buses.
FLAG = 4
for all switched shunts.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or switched
shunt quantities desired (input; no default allowed).
'VOLTAGE'
Actual bus voltage in pu rectangular coordi-
nates
'YSWACT'
Present shunt switched on
'MISMATCH'
Bus mismatch (0.0 if bus type code > 3)
'O_YSWACT'
Present shunt switched on (units determined
by power output options)
'O_MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (units
determined by power output options)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of SHNTS returned by the
GET_SWITCHED_SHUNT_COUNT API when it is called with the same
values specified for SID and FLAG (input; no default allowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer SHNTS
number of elements in each column of XARRAY that are set by
this API. SHNTS is identical to the value of SHNTS returned by the
GET_SWITCHED_SHUNT_COUNT API when it is called with the same
values specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ASWSHINT

**Python syntax**: `ierr, iarray = aswshint(sid, flag, string)`

Use this API to return an array of integer values for subsystem switched shunts.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, iarray = aswshint(sid, flag, string)
Fortran command syntax:
CALL GET_SWITCHED_SHUNT_INTEGER(SID, FLAG, NSTR, STRING, DIM, IARRAY,
SHNTS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem switched shunts to include (input;
1 by default).
FLAG = 1
for only in-service switched shunts at in-ser-
vice buses (type code < 4).
FLAG = 2
for all switched shunts at in-service buses
(type code < 4).
FLAG = 3
for only in-service switched shunts, including
those at type 4 buses.
FLAG = 4
for all switched shunts.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or switched
shunt quantities desired (input; no default allowed).
'NUMBER'
Bus number
'STATION'
Substation number (0 if bus is not in a substa-
tion)
'SECTION'
Bus section number (0 if bus is not represent-
ed by multiple bus sections)
'NODE'
Node number (0 if bus is not in a substation)
'TYPE'
Bus type code
'AREA'
Bus area number
'ZONE'
Bus zone number
'OWNER'
Bus owner number
'DUMMY'
Returns 1 if the bus is a dummy bus of a mul-
tisection line or 0 if it is not
'MODE'
Switched shunt control mode
'STATUS'
Switched shunt status flag
'ADJMETHOD'
Switched shunt adjustment method
'IREG'
Bus number of the regulated bus
'NREG'
Node number of the regulated node
'BLOCKS'
Number of blocks
'STATUSBLOCK1'
Status of block 1
'STATUSBLOCK2'
Status of block 2
'STATUSBLOCK3'
Status of block 3
'STATUSBLOCK4'
Status of block 4
'STATUSBLOCK5'
Status of block 5
'STATUSBLOCK6'
Status of block 6
'STATUSBLOCK7'
Status of block 7
'STATUSBLOCK8'
Status of block 8
'STEPSBLOCK1'
Number of steps in block 1
'STEPSBLOCK2'
Number of steps in block 2
'STEPSBLOCK3'
Number of steps in block 3
'STEPSBLOCK4'
Number of steps in block 4
'STEPSBLOCK5'
Number of steps in block 5
'STEPSBLOCK6'
Number of steps in block 6
'STEPSBLOCK7'
Number of steps in block 7
'STEPSBLOCK8'
Number of steps in block 8
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of SHNTS returned by the
GET_SWITCHED_SHUNT_COUNT API when it is called with the same
values specified for SID and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer SHNTS
number of elements in each column of IARRAY that are set by
this API. SHNTS is identical to the value of SHNTS returned by the
GET_SWITCHED_SHUNT_COUNT API when it is called with the same
values specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ASWSHREAL

**Python syntax**: `ierr, rarray = aswshreal(sid, flag, string)`

Use this API to return an array of real values for subsystem switched shunts.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, rarray = aswshreal(sid, flag, string)
Fortran command syntax:
CALL GET_SWITCHED_SHUNT_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,SHNTS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem switched shunts to include (input;
1 by default).
FLAG = 1
for only in-service switched shunts at in-ser-
vice buses (type code < 4).
FLAG = 2
for all switched shunts at in-service buses
(type code < 4).
FLAG = 3
for only in-service switched shunts, including
those at type 4 buses.
FLAG = 4
for all switched shunts.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or switched
shunt quantities desired (input; no default allowed).
'BASE'
Bus base voltage in kV
'PU'
Actual bus voltage magnitude, in pu
'KV'
Actual bus voltage magnitude, in kV (in pu if
base voltage is 0.0)
'ANGLE'
Bus voltage phase angle, in radians
'ANGLED'
Bus voltage phase angle, in degrees
'VSWHI'
Controlled quantity upper limit
'VSWLO'
Controlled quantity lower limit
'RMPCT'
Percent of total Mvar to be contributed by this
switched shunt
'PU_BSWZERO'
Present zero sequence susceptance switched
on, in pu
'PUBZERBLOCK1'
Zero sequence pu step size in block 1
'PUBZERBLOCK2'
Zero sequence pu step size in block 2
'PUBZERBLOCK3'
Zero sequence pu step size in block 3
'PUBZERBLOCK4'
Zero sequence pu step size in block 4
'PUBZERBLOCK5'
Zero sequence pu step size in block 5
'PUBZERBLOCK6'
Zero sequence pu step size in block 6
'PUBZERBLOCK7'
Zero sequence pu step size in block 7
'PUBZERBLOCK8'
Zero sequence pu step size in block 8
'BSWNOM'
Present susceptance switched on (suscep-
tance)
'BSWMAX'
Admittance with all reactors off, all capacitors
on
'BSWMIN'
Admittance with all reactors on, all capacitors
off
'BSWACT'
Present susceptance switched on (Mvar)
'BSWZERO'
Present zero sequence susceptance switched
on
'BSTPBLOCK1'
Step size in block 1
'BSTPBLOCK2'
Step size in block 2
'BSTPBLOCK3'
Step size in block 3
'BSTPBLOCK4'
Step size in block 4
'BSTPBLOCK5'
Step size in block 5
'BSTPBLOCK6'
Step size in block 6
'BSTPBLOCK7'
Step size in block 7
'BSTPBLOCK8'
Step size in block 8
'BZERBLOCK1'
Zero sequence step size in block 1
'BZERBLOCK2'
Zero sequence step size in block 2
'BZERBLOCK3'
Zero sequence step size in block 3
'BZERBLOCK4'
Zero sequence step size in block 4
'BZERBLOCK5'
Zero sequence step size in block 5
'BZERBLOCK6'
Zero sequence step size in block 6
'BZERBLOCK7'
Zero sequence step size in block 7
'BZERBLOCK8'
Zero sequence step size in block 8
'MISMATCH'
Bus mismatch (0.0 if bus type code > 3)
'O_BSWNOM'
Present susceptance switched on (units deter-
mined by power output options)
'O_BSWMAX'
Admittance with all reactors off all capacitors
on (units determined by power output op-
tions)
'O_BSWMIN'
Admittance with all reactors on all capacitors
off (units determined by power output op-
tions)
'O_BSWACT'
Present susceptance switched on (units deter-
mined by power output options)
'O_BSWZERO'
Present zero sequence susceptance switched
on (units determined by power output op-
tions)
'O_BSTPBLOCK1'
Step size in block 1 (units determined by pow-
er output options)
'O_BSTPBLOCK2'
Step size in block 2 (units determined by pow-
er output options)
'O_BSTPBLOCK3'
Step size in block 3 (units determined by pow-
er output options)
'O_BSTPBLOCK4'
Step size in block 4 (units determined by pow-
er output options)
'O_BSTPBLOCK5'
Step size in block 5 (units determined by pow-
er output options)
'O_BSTPBLOCK6'
Step size in block 6 (units determined by pow-
er output options)
'O_BSTPBLOCK7'
Step size in block 7 (units determined by pow-
er output options)
'O_BSTPBLOCK8'
Step size in block 8 (units determined by pow-
er output options)
'O_BZERBLOCK1'
Zero sequence step size in block 1 (units de-
termined by power output options)
'O_BZERBLOCK2'
Zero sequence step size in block 2 (units de-
termined by power output options)
'O_BZERBLOCK3'
Zero sequence step size in block 3 (units de-
termined by power output options)
'O_BZERBLOCK4'
Zero sequence step size in block 4 (units de-
termined by power output options)
'O_BZERBLOCK5'
Zero sequence step size in block 5 (units de-
termined by power output options)
'O_BZERBLOCK6'
Zero sequence step size in block 6 (units de-
termined by power output options)
'O_BZERBLOCK7'
Zero sequence step size in block 7 (units de-
termined by power output options)
'O_BZERBLOCK8'
Zero sequence step size in block 8 (units de-
termined by power output options)
'O_MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (units
determined by power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of SHNTS returned by the
GET_SWITCHED_SHUNT_COUNT API when it is called with the same
values specified for SID and FLAG (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer SHNTS
number of elements in each column of RARRAY that are set by
this API. SHNTS is identical to the value of SHNTS returned by the
GET_SWITCHED_SHUNT_COUNT API when it is called with the same
values specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value
IERR = 7
Sequence data not in case (when STRING
= 'BSWZERO', 'PU_BSWZERO', 'O_BSWZE-
RO', 'BZERBLOCKn', 'PUBZERBLOCKn',
'O_BZERBLOCKn')

---

## ASWSHTYPES

**Python syntax**: `ierr, types = aswshtypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of speci-
fied STRING values that are valid input values to any of the data retrieval routines of the switched shunt da-
ta family (aSwshInt, aSwshReal, aSwshCplx and aSwshChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = aswshtypes(string)
Fortran command syntax:
CALL GET_SWITCHED_SHUNT_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the switched shunt data family (input; no default al-
lowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
switched shunt data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## AFLOWCHAR

**Python syntax**: `ierr, carray = aflowchar(sid, owner, ties, flag, string)`

13.11. Branch Flow Data
The branch flow data family of subsystem data retrieval APIs returns arrays of loading data for ac branches
in a specified subsystem. These APIs return loading data for non-transformer branches, two-winding trans-
formers, and three-winding transformers.
One of the input items to each API allows the user to elect either to retrieve data for all subsystem branches,
for subsystem tie branches, or for both subsystem and tie branches. Another input item allows the user to
elect either to retrieve data for all such branches, or to restrict the array entries to data for in-service branches.
Data for subsystem branches is returned from all APIs in the branch flow data family in the same order. Unless
otherwise restricted for tie branches, each branch appears in both directions (in all three directions for three-
winding transformers) in the arrays returned by the APIs of the branch flow data family. Branches are ordered
in ascending numerical or alphabetical order by from bus, according to the bus output option setting in effect
at the time the API is referenced. For each from bus, branches are ordered in ascending order by to bus.
Parallel branches are ordered in ascending circuit identifier order.
13.11.1. AFLOWCHAR
Use this API to return an array of character values for subsystem branches.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, carray = aflowchar(sid, owner, ties, flag, string)
Fortran command syntax:
CALL GET_BRANCH_FLOW_CHAR(SID, OWNER, TIES, FLAG, NSTR, STRING, DIM,
CARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use branch ownership.
Integer TIES
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem branches
only.
TIES = 2
for the subsystem bus end of tie branches on-
ly.
TIES = 3
for the non-subsystem bus end of tie branch-
es only.
TIES = 4
for each end of tie branches only.
TIES = 5
for each end of interior subsystem branches
and the subsystem bus end of tie branches.
TIES = 6
for each end of interior subsystem branches
and tie branches.
Integer FLAG
a flag indicating which subsystem branches to include (input; 1 by
default).
FLAG = 1
for only in-service branches.
FLAG = 2
for all branches.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the branch quantities desired
(input; no default allowed).
'ID'
Circuit identifier (2 characters).
'FROMNAME'
From bus name (12 characters).
'FROMEXNAME'
From bus extended bus name (18 characters).
'TONAME'
To bus name (three-winding transformer
name for a three-winding transformer wind-
ing) (12 characters).
'TOEXNAME'
To bus extended bus name (three-winding
transformer name and winding number for a
three-winding transformer winding) (18 char-
acters).
'NMETERNAME'
Non-metered bus name (12 characters).
'NMETEREXNAME'
Non-metered bus extended bus name (18
characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_BRANCH_FLOW_COUNT API when it is called with the same val-
ues specified for SID, OWNER, TIES and FLAG (input; no default al-
lowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of CARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_BRANCH_FLOW_COUNT API when it is called with the same val-
ues specified for SID, OWNER, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of CARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AFLOWCOUNT

**Python syntax**: `ierr, brnchs = aflowcount(sid, owner, ties, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the branch flow data family.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, brnchs = aflowcount(sid, owner, ties, flag)
Fortran command syntax:
CALL GET_BRANCH_FLOW_COUNT(SID, OWNER, TIES, FLAG, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use branch ownership.
Integer TIES
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem branches
only.
TIES = 2
for the subsystem bus end of tie branches on-
ly.
TIES = 3
for the non-subsystem bus end of tie branch-
es only.
TIES = 4
for each end of tie branches only.
TIES = 5
for each end of interior subsystem branches
and the subsystem bus end of tie branches.
TIES = 6
for each end of interior subsystem branches
and tie branches.
Integer FLAG
a flag indicating which subsystem branches to include (input; 1 by
default).
FLAG = 1
for only in-service branches.
FLAG = 2
for all branches.
Integer BRNCHS
number of array entries required for the subsystem indicated by SID
and OWNER that meet the editing criteria indicated by TIES and FLAG
(output).
Integer IERR
error code (output).
IERR = 0
No error, BRNCHS returned
IERR = 1
Working case is empty; BRNCHS returned as 0
IERR = 2
Invalid SID value; BRNCHS returned as 0
IERR = 3
Invalid OWNER value; BRNCHS returned as 0
IERR = 4
Invalid TIES value; BRNCHS returned as 0
IERR = 5
Invalid FLAG value; BRNCHS returned as 0

---

## AFLOWCPLX

**Python syntax**: `ierr, xarray = aflowcplx(sid, owner, ties, flag, string)`

Use this API to return an array of complex values for subsystem branches.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, xarray = aflowcplx(sid, owner, ties, flag, string)
Fortran command syntax:
CALL GET_BRANCH_FLOW_COMPLEX(SID, OWNER, TIES, FLAG, NSTR, STRING, DIM,
XARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use branch ownership.
Integer TIES
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem branches
only.
TIES = 2
for the subsystem bus end of tie branches on-
ly.
TIES = 3
for the non-subsystem bus end of tie branch-
es only.
TIES = 4
for each end of tie branches only.
TIES = 5
for each end of interior subsystem branches
and the subsystem bus end of tie branches.
TIES = 6
for each end of interior subsystem branches
and tie branches.
Integer FLAG
a flag indicating which subsystem branches to include (input; 1 by
default).
FLAG = 1
for only in-service branches.
FLAG = 2
for all branches.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the branch quantities desired
(input; no default allowed).
'PQ'
P + j Q flow at from bus end (in MW and
Mvar)
'PQLOSS'
Losses (in MW and Mvar)
'O_PQ'
P + j Q flow at from bus end (units deter-
mined by power output options)
'O_PQLOSS'
Losses (units determined by power output op-
tions)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_BRANCH_FLOW_COUNT API when it is called with the same val-
ues specified for SID, OWNER, TIES and FLAG (input; no default al-
lowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of XARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_BRANCH_FLOW_COUNT API when it is called with the same val-
ues specified for SID, OWNER, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of XARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AFLOWINT

**Python syntax**: `ierr, iarray = aflowint(sid, owner, ties, flag, string)`

Use this API to return an array of integer values for subsystem branches.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, iarray = aflowint(sid, owner, ties, flag, string)
Fortran command syntax:
CALL GET_BRANCH_FLOW_INTEGER(SID, OWNER, TIES, FLAG, NSTR, STRING, DIM,
IARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use branch ownership.
Integer TIES
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem branches
only.
TIES = 2
for the subsystem bus end of tie branches on-
ly.
TIES = 3
for the non-subsystem bus end of tie branch-
es only.
TIES = 4
for each end of tie branches only.
TIES = 5
for each end of interior subsystem branches
and the subsystem bus end of tie branches.
TIES = 6
for each end of interior subsystem branches
and tie branches.
Integer FLAG
a flag indicating which subsystem branches to include (input; 1 by
default).
FLAG = 1
for only in-service branches.
FLAG = 2
for all branches.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the branch quantities desired
(input; no default allowed).
'FROMNUMBER'
From bus number
'TONUMBER'
To bus number (>1000000 for a three-wind-
ing transformer winding)
'FROMSTATION'
From bus substation number (0 if bus is not
in a substation)
'TOSTATION'
To bus substation number (0 if bus is not in a
substation)
'FROMSECTION'
From bus section number (0 if bus is not rep-
resented by multiple bus sections)
'TOSECTION'
To bus section number (0 if bus is not repre-
sented by multiple bus sections)
'FROMNODE'
From bus node number (0 if bus is not in a
substation)
'TONODE'
To bus node number (0 if bus is not in a sub-
station)
'STATUS'
Branch status
'NMETERNUMBER'
Non-metered end bus number
'OWNERS'
Number of owners
'OWN1'
First owner
'OWN2'
Second owner
'OWN3'
Third owner
'OWN4'
Fourth owner
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_BRANCH_FLOW_COUNT API when it is called with the same val-
ues specified for SID, OWNER, TIES and FLAG (input; no default al-
lowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of IARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_BRANCH_FLOW_COUNT API when it is called with the same val-
ues specified for SID, OWNER, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of IARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AFLOWREAL

**Python syntax**: `ierr, rarray = aflowreal(sid, owner, ties, flag, string)`

Use this API to return an array of real values for subsystem branches.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, rarray = aflowreal(sid, owner, ties, flag, string)
Fortran command syntax:
CALL GET_BRANCH_FLOW_REAL(SID, OWNER, TIES, FLAG, NSTR, STRING, DIM,
RARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use branch ownership.
Integer TIES
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem branches
only.
TIES = 2
for the subsystem bus end of tie branches on-
ly.
TIES = 3
for the non-subsystem bus end of tie branch-
es only.
TIES = 4
for each end of tie branches only.
TIES = 5
for each end of interior subsystem branches
and the subsystem bus end of tie branches.
TIES = 6
for each end of interior subsystem branches
and tie branches.
Integer FLAG
a flag indicating which subsystem branches to include (input; 1 by
default).
FLAG = 1
for only in-service branches.
FLAG = 2
for all branches.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the branch quantities desired
(input; no default allowed).
'AMPS'
Branch current, in amps (0.0 if bus base volt-
age is 0.0)
'PUCUR'
Branch current, in pu
'PCTRATE'
Percent from bus current of default rating set
'PCTRATEA'
Percent from bus current of rating set A
'PCTRATEB'
Percent from bus current of rating set B
'PCTRATEC'
Percent from bus current of rating set C
'PCTMVARATE'
Percent from bus MVA of default rating set
'PCTMVARATEA'
Percent from bus MVA of rating set A
'PCTMVARATEB'
Percent from bus MVA of rating set B
'PCTMVARATEC'
Percent from bus MVA of rating set C
'PCTCORPRATE'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of default rat-
ing set
'PCTCORPRATEA'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set A
'PCTCORPRATEB'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set B
'PCTCORPRATEC'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set C
'FRACT1'
First owner fraction
'FRACT2'
Second owner fraction
'FRACT3'
Third owner fraction
'FRACT4'
Fourth owner fraction
'RATE'
Rating from default rating set
'RATEA'
Rating from rating set A
'RATEB'
Rating from rating set B
'RATEC'
Rating from rating set C
'P'
Active power flow, in MW
'Q'
Reactive power flow, in Mvar
'MVA'
abs(P+jQ), in MVA
'PLOSS'
Active power losses, in MW
'QLOSS'
Reactive power losses, in Mvar
'O_P'
Active power flow (units determined by pow-
er output options)
'O_Q'
Reactive power flow (units determined by
power output options)
'O_MVA'
abs(P+jQ) (units determined by power output
options)
'O_PLOSS'
Active power losses (units determined by
power output options)
'O_QLOSS'
Reactive power losses (units determined by
power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_BRANCH_FLOW_COUNT API when it is called with the same val-
ues specified for SID, OWNER, TIES and FLAG (input; no default al-
lowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of RARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_BRANCH_FLOW_COUNT API when it is called with the same val-
ues specified for SID, OWNER, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of RARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AFLOWTYPES

**Python syntax**: `ierr, types = aflowtypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the branch flow data
family (aFlowInt, aFlowReal, aFlowCplx and aFlowChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = aflowtypes(string)
Fortran command syntax:
CALL GET_BRANCH_FLOW_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the branch flow data family (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
branch flow data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## ABRNCHAR

**Python syntax**: `ierr, carray = abrnchar(sid, owner, ties, flag, entry, string)`

13.12. Branch Data
The branch data family of subsystem data retrieval APIs returns arrays of data for two-terminal ac branches in
a specified subsystem. These APIs return data for non-transformer branches and/or two-winding transform-
ers.
One of the input items to each API allows the user to elect either to retrieve data for all subsystem branches,
for subsystem tie branches, or for both subsystem and tie branches. Another input item allows the user
to elect to retrieve data for only non-transformer branches, only two-winding transformers, or both non-
transformer branches and two-winding transformers, and either to retrieve data for all such branches, or to
restrict the array entries to data for in-service branches.
Data for subsystem branches is returned from all APIs in the branch data family in the same order. One of the
input items to each API allows the user to elect that either single entry arrays (each branch appears once)
or double entry arrays (each branch appears in both directions) are to be returned. Branches are ordered in
ascending numerical or alphabetical order by from bus, according to the bus output option setting in effect
at the time the API is referenced. For each from bus, branches are ordered in ascending order by to bus.
Parallel branches are ordered in ascending circuit identifier order.
13.12.1. ABRNCHAR
Use this API to return an array of character values for subsystem branches.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, carray = abrnchar(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_BRANCH_CHAR(SID, OWNER, TIES, FLAG, ENTRY, NSTR, STRING, DIM,
CARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use branch ownership.
Integer TIES
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
TIES = 1
for interior subsystem branches only.
TIES = 2
for subsystem tie branches only.
TIES = 3
for both interior subsystem branches and tie
branches.
Integer FLAG
a flag indicating which subsystem branches to include (input; 1 by
default).
FLAG = 1
for only in-service non-transformer branches.
FLAG = 2
for all non-transformer branches.
FLAG = 3
for only in-service non-transformer branches
and two-winding transformers.
FLAG = 4
for all non-transformer branches and two-
winding transformers.
FLAG = 5
for only in-service two-winding transformers.
FLAG = 6
for all two-winding transformers.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for single entry (each branch once).
ENTRY = 2
for double entry (each branch in both direc-
tions).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the branch quantities desired
(input; no default allowed).
'ID'
Circuit identifier (2 characters).
'FROMNAME'
From bus name (12 characters).
'FROMEXNAME'
From bus extended bus name (18 characters).
'TONAME'
To bus name (three-winding transformer
name for a three-winding transformer wind-
ing) (12 characters).
'TOEXNAME'
To bus extended bus name (three-winding
transformer name and winding number for a
three-winding transformer winding) (18 char-
acters).
'METERNAME'
Metered bus name (12 characters).
'METEREXNAME'
Metered bus extended bus name (18 charac-
ters).
'NMETERNAME'
Non-metered bus name (12 characters).
'NMETEREXNAME'
Non-metered bus extended bus name (18
characters).
'BRANCHNAME'
Branch name (40 characters).
'SWDRSETNAME'
System switching device rating set name (40
characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_BRANCH_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (input; no default al-
lowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of CARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_BRANCH_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of CARRAY, is not
large enough
IERR = 9
Invalid STRING value

---

## ABRNCOUNT

**Python syntax**: `ierr, brnchs = abrncount(sid, owner, ties, flag, entry)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the branch data family.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, brnchs = abrncount(sid, owner, ties, flag, entry)
Fortran command syntax:
CALL GET_BRANCH_COUNT(SID, OWNER, TIES, FLAG, ENTRY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use branch ownership.
Integer TIES
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
TIES = 1
for interior subsystem branches only.
TIES = 2
for subsystem tie branches only.
TIES = 3
for both interior subsystem branches and tie
branches.
Integer FLAG
a flag indicating which subsystem branches to include (input; 1 by
default).
FLAG = 1
for only in-service non-transformer branches.
FLAG = 2
for all non-transformer branches.
FLAG = 3
for only in-service non-transformer branches
and two-winding transformers.
FLAG = 4
for all non-transformer branches and two-
winding transformers.
FLAG = 5
for only in-service two-winding transformers.
FLAG = 6
for all two-winding transformers.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for single entry (each branch once).
ENTRY = 2
for double entry (each branch in both direc-
tions).
Integer BRNCHS
number of array entries required for the subsystem indicated by SID
and OWNER that meet the editing criteria indicated by TIES, FLAG
and ENTRY (output).
Integer IERR
error code (output).
IERR = 0
No error, BRNCHS returned
IERR = 1
Working case is empty; BRNCHS returned as 0
IERR = 2
Invalid SID value; BRNCHS returned as 0
IERR = 3
Invalid OWNER value; BRNCHS returned as 0
IERR = 4
Invalid TIES value; BRNCHS returned as 0
IERR = 5
Invalid FLAG value; BRNCHS returned as 0
IERR = 6
Invalid ENTRY value; BRNCHS returned as 0

---

## ABRNCPLX

**Python syntax**: `ierr, xarray = abrncplx(sid, owner, ties, flag, entry, string)`

Use this API to return an array of complex values for subsystem branches.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, xarray = abrncplx(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_BRANCH_COMPLEX(SID, OWNER, TIES, FLAG, ENTRY, NSTR, STRING, DIM,
XARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use branch ownership.
Integer TIES
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
TIES = 1
for interior subsystem branches only.
TIES = 2
for subsystem tie branches only.
TIES = 3
for both interior subsystem branches and tie
branches.
Integer FLAG
a flag indicating which subsystem branches to include (input; 1 by
default).
FLAG = 1
for only in-service non-transformer branches.
FLAG = 2
for all non-transformer branches.
FLAG = 3
for only in-service non-transformer branches
and two-winding transformers.
FLAG = 4
for all non-transformer branches and two-
winding transformers.
FLAG = 5
for only in-service two-winding transformers.
FLAG = 6
for all two-winding transformers.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for single entry (each branch once).
ENTRY = 2
for double entry (each branch in both direc-
tions).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the branch quantities desired
(input; no default allowed).
'RX'
Branch impedance, in pu
'FROMSHNT'
Line shunt at from bus end, in pu
'TOSHNT'
Line shunt at to bus end, in pu
'RXZERO'
Zero sequence branch impedance, in pu
'FROMSHNTZERO'
Zero sequence line shunt at from bus end, in
pu
'TOSHNTZERO'
Zero sequence line shunt at to bus end, in pu
'PQ'
P + j Q flow at from bus end (MW and Mvar)
'PQLOSS'
Losses (MW and Mvar)
'O_PQ'
P + j Q flow at from bus end (units deter-
mined by power output options)
'O_PQLOSS'
Losses (units determined by power output op-
tions)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_BRANCH_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (input; no default al-
lowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of XARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_BRANCH_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of XARRAY, is not
large enough
IERR = 9
Invalid STRING value
IERR = 10
Sequence data not in case (when STRING =
'RXZERO', 'FROMSHNTZERO' or 'TOSHNTZE-
RO')

---

## ABRNINT

**Python syntax**: `ierr, iarray = abrnint(sid, owner, ties, flag, entry, string)`

Use this API to return an array of integer values for subsystem branches.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, iarray = abrnint(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_BRANCH_INTEGER(SID, OWNER, TIES, FLAG, ENTRY, NSTR, STRING, DIM,
IARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use branch ownership.
Integer TIES
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
TIES = 1
for interior subsystem branches only.
TIES = 2
for subsystem tie branches only.
TIES = 3
for both interior subsystem branches and tie
branches.
Integer FLAG
a flag indicating which subsystem branches to include (input; 1 by
default).
FLAG = 1
for only in-service non-transformer branches.
FLAG = 2
for all non-transformer branches.
FLAG = 3
for only in-service non-transformer branches
and two-winding transformers.
FLAG = 4
for all non-transformer branches and two-
winding transformers.
FLAG = 5
for only in-service two-winding transformers.
FLAG = 6
for all two-winding transformers.
FLAG = 7
for only in-service system switching devices.
FLAG = 8
for all system switching devices.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for single entry (each branch once).
ENTRY = 2
for double entry (each branch in both direc-
tions).
Integer NSTR
the number of elements in STRING (1 < NSTR < 50 ) (input; no de-
fault allowed).
Character STRING (NSTR)
NSTR of the following strings indicating the branch quantities desired
(input; no default allowed).
'FROMNUMBER'
From bus number
'TONUMBER'
To bus number
'FROMSTATION'
From bus substation number (0 if bus is not
in a substation)
'TOSTATION'
To bus substation number (0 if bus is not in a
substation)
'FROMSECTION'
From bus section number (0 if bus is not rep-
resented by multiple bus sections)
'TOSECTION'
To bus section number (0 if bus is not repre-
sented by multiple bus sections)
'FROMNODE'
From bus node number (0 if bus is not in a
substation)
'TONODE'
To bus node number (0 if bus is not in a sub-
station)
'STATUS'
Branch status
'NSTATUS'
Normal system switching device status
'METERNUMBER'
Metered end bus number
'NMETERNUMBER'
Non-metered end bus number
'OWNERS'
Number of owners
'OWN1'
First owner
'OWN2'
Second owner
'OWN3'
Third owner
'OWN4'
Fourth owner
'TYPE'
System switching device type (0 if branch is
not a system switching device)
'MOVTYPE'
MOV protection mode
Integer DIM
the number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_BRANCH_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (input; no default al-
lowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
the number of elements in each column of IARRAY that are set by
this API. BRNCHS is identical to the value of BRNCHS returned by the
GET_BRANCH_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY. (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of IARRAY, is not
large enough
IERR = 9
Invalid STRING value

---

## ABRNREAL

**Python syntax**: `ierr, rarray = abrnreal(sid, owner, ties, flag, entry, string)`

Use this API to return an array of real values for subsystem branches.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, rarray = abrnreal(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_BRANCH_REAL(SID, OWNER, TIES, FLAG, ENTRY, NSTR, STRING, DIM,
RARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use branch ownership.
Integer TIES
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
TIES = 1
for interior subsystem branches only.
TIES = 2
for subsystem tie branches only.
TIES = 3
for both interior subsystem branches and tie
branches.
Integer FLAG
a flag indicating which subsystem branches to include (input; 1 by
default).
FLAG = 1
for only in-service non-transformer branches.
FLAG = 2
for all non-transformer branches.
FLAG = 3
for only in-service non-transformer branches
and two-winding transformers.
FLAG = 4
for all non-transformer branches and two-
winding transformers.
FLAG = 5
for only in-service two-winding transformers.
FLAG = 6
for all two-winding transformers.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for single entry (each branch once).
ENTRY = 2
for double entry (each branch in both direc-
tions).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the branch quantities desired
(input; no default allowed).
'AMPS'
Branch current, in amps (0.0 if bus base volt-
age is 0.0)
'PUCUR'
Branch current, in pu
'PCTRATE'
Percent from bus current of default rating set
'PCTRATEA'
Percent from bus current of rating set A
'PCTRATEB'
Percent from bus current of rating set B
'PCTRATEC'
Percent from bus current of rating set C
'PCTRATE1'
Percent from bus current of rating set 1
'PCTRATE2'
Percent from bus current of rating set 2
'PCTRATE3'
Percent from bus current of rating set 3
'PCTRATE4'
Percent from bus current of rating set 4
'PCTRATE5'
Percent from bus current of rating set 5
'PCTRATE6'
Percent from bus current of rating set 6
'PCTRATE7'
Percent from bus current of rating set 7
'PCTRATE8'
Percent from bus current of rating set 8
'PCTRATE9'
Percent from bus current of rating set 9
'PCTRATE10'
Percent from bus current of rating set 10
'PCTRATE11'
Percent from bus current of rating set 11
'PCTRATE12'
Percent from bus current of rating set 12
'PCTMVARATE'
Percent from bus MVA of default rating set
'PCTMVARATEA'
Percent from bus MVA of rating set A
'PCTMVARATEB'
Percent from bus MVA of rating set B
'PCTMVARATEC'
Percent from bus MVA of rating set C
'PCTMVARATE1'
Percent from bus MVA of rating set 1
'PCTMVARATE2'
Percent from bus MVA of rating set 2
'PCTMVARATE3'
Percent from bus MVA of rating set 3
'PCTMVARATE4'
Percent from bus MVA of rating set 4
'PCTMVARATE5'
Percent from bus MVA of rating set 5
'PCTMVARATE6'
Percent from bus MVA of rating set 6
'PCTMVARATE7'
Percent from bus MVA of rating set 7
'PCTMVARATE8'
Percent from bus MVA of rating set 8
'PCTMVARATE9'
Percent from bus MVA of rating set 9
'PCTMVARATE10'
Percent from bus MVA of rating set 10
'PCTMVARATE11'
Percent from bus MVA of rating set 11
'PCTMVARATE12'
Percent from bus MVA of rating set 12
'PCTCORPRATE'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of default rat-
ing set
'PCTCORPRATEA'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set A
'PCTCORPRATEB'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set B
'PCTCORPRATEC'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set C
'PCTCRPRATE'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of default rat-
ing set
'PCTCRPRATE1'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 1
'PCTCRPRATE2'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 2
'PCTCRPRATE3'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 3
'PCTCRPRATE4'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 4
'PCTCRPRATE5'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 5
'PCTCRPRATE6'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 6
'PCTCRPRATE7'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 7
'PCTCRPRATE8'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 8
'PCTCRPRATE9'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 9
'PCTCRPRATE10'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 10
'PCTCRPRATE11'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 11
'PCTCRPRATE12'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 12
'MAXPCTRATE'
Larger of percent from/to bus current of de-
fault rating set
'MAXPCTRATEA'
Larger of percent from/to bus current of rat-
ing set A
'MAXPCTRATEB'
Larger of percent from/to bus current of rat-
ing set B
'MAXPCTRATEC'
Larger of percent from/to bus current of rat-
ing set C
'MAXPCTRATE1'
Larger of percent from/to bus current of rat-
ing set 1
'MAXPCTRATE2'
Larger of percent from/to bus current of rat-
ing set 2
'MAXPCTRATE3'
Larger of percent from/to bus current of rat-
ing set 3
'MAXPCTRATE4'
Larger of percent from/to bus current of rat-
ing set 4
'MAXPCTRATE5'
Larger of percent from/to bus current of rat-
ing set 5
'MAXPCTRATE6'
Larger of percent from/to bus current of rat-
ing set 6
'MAXPCTRATE7'
Larger of percent from/to bus current of rat-
ing set 7
'MAXPCTRATE8'
Larger of percent from/to bus current of rat-
ing set 8
'MAXPCTRATE9'
Larger of percent from/to bus current of rat-
ing set 9
'MAXPCTRATE10'
Larger of percent from/to bus current of rat-
ing set 10
'MAXPCTRATE11'
Larger of percent from/to bus current of rat-
ing set 11
'MAXPCTRATE12'
Larger of percent from/to bus current of rat-
ing set 12
'MXPCTMVARAT'
Larger of percent from/to bus MVA of default
rating set
'MXPCTMVARATA'
Larger of percent from/to bus MVA of rating
set A
'MXPCTMVARATB'
Larger of percent from/to bus MVA of rating
set B
'MXPCTMVARATC'
Larger of percent from/to bus MVA of rating
set C
'MXPCTPRATE'
Larger of percent from/to bus MVA of rating
set C
'MXPCTPRATE1'
Larger of percent from/to bus MVA of rating
set 1
'MXPCTPRATE2'
Larger of percent from/to bus MVA of rating
set 2
'MXPCTPRATE3'
Larger of percent from/to bus MVA of rating
set 3
'MXPCTPRATE4'
Larger of percent from/to bus MVA of rating
set 4
'MXPCTPRATE5'
Larger of percent from/to bus MVA of rating
set 5
'MXPCTPRATE6'
Larger of percent from/to bus MVA of rating
set 6
'MXPCTPRATE7'
Larger of percent from/to bus MVA of rating
set 7
'MXPCTPRATE8'
Larger of percent from/to bus MVA of rating
set 8
'MXPCTPRATE9'
Larger of percent from/to bus MVA of rating
set 9
'MXPCTPRATE10'
Larger of percent from/to bus MVA of rating
set 10
'MXPCTPRATE11'
Larger of percent from/to bus MVA of rating
set 11
'MXPCTPRATE12'
Larger of percent from/to bus MVA of rating
set 12
'MXPCTCRPRAT'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of de-
fault rating set
'MXPCTCRPRATA'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set A
'MXPCTCRPRATB'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set B
'MXPCTCRPRATC'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set C
'MXPCTCRPRA'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of de-
fault rating set
'MXPCTCRPRA1'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 1
'MXPCTCRPRA2'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 2
'MXPCTCRPRA3'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 3
'MXPCTCRPRA4'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 4
'MXPCTCRPRA5'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 5
'MXPCTCRPRA6'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 6
'MXPCTCRPRA7'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 7
'MXPCTCRPRA8'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 8
'MXPCTCRPRA9'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 9
'MXPCTCRPRA10'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 10
'MXPCTCRPRA11'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 11
'MXPCTCRPRA12'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 12
'FRACT1'
First owner fraction
'FRACT2'
Second owner fraction
'FRACT3'
Third owner fraction
'FRACT4'
Fourth owner fraction
'RATE'
Rating from default rating set
'RATEA'
Rating from rating set A
'RATEB'
Rating from rating set B
'RATEC'
Rating from rating set C
'RATE1'
Rating from rating set 1
'RATE2'
Rating from rating set 2
'RATE3'
Rating from rating set 3
'RATE4'
Rating from rating set 4
'RATE5'
Rating from rating set 5
'RATE6'
Rating from rating set 6
'RATE7'
Rating from rating set 7
'RATE8'
Rating from rating set 8
'RATE9'
Rating from rating set 9
'RATE10'
Rating from rating set 10
'RATE11'
Rating from rating set 11
'RATE12'
Rating from rating set 12
'LENGTH'
Line length
'CHARGING'
Total charging capacitance, in pu
'CHARGINGZERO'
Zero sequence total charging capacitance, in
pu
'MOVIRATED'
MOV Rated Current for series capacitor
branch, in kA
'P'
Active power flow at from bus end, in MW
'Q'
Reactive power flow at from bus end, in Mvar
'MVA'
abs(P+jQ) at from bus end, in MVA
'MAXMVA'
abs(P+jQ) at from bus or to bus end whichev-
er is larger, in MVA
'PLOSS'
Active power losses, in MW
'QLOSS'
Reactive power losses, in Mvar
'O_P'
Active power flow at from bus end (units de-
termined by power output options)
'O_Q'
Reactive power flow at from bus end (units
determined by power output options)
'O_MVA'
abs(P+jQ) at from bus end (units determined
by power output options)
'O_MAXMVA'
abs(P+jQ) at from bus or to bus end whichev-
er is larger (units determined by power out-
put options)
'O_PLOSS'
Active power losses (units determined by
power output options)
'O_QLOSS'
Reactive power losses (units determined by
power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_BRANCH_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (input; no default al-
lowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of RARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_BRANCH_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of RARRAY, is not
large enough
IERR = 9
Invalid STRING value
IERR = 10
Sequence data not in case (when STRING =
'CHARGINGZERO')

---

## ABRNTYPES

**Python syntax**: `ierr, types = abrntypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of speci-
fied STRING values that are valid input values to any of the data retrieval routines of the branch data family
(aBrnInt, aBrnReal, aBrnCplx and aBrnChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = abrntypes(string)
Fortran command syntax:
CALL GET_BRANCH_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the branch data family (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
branch data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## ATRNCHAR

**Python syntax**: `ierr, carray = atrnchar(sid, owner, ties, flag, entry, string)`

13.13. Two-Winding Transformer Data
The two-winding transformer data family of subsystem data retrieval APIs returns arrays of data for two-
winding transformers in a specified subsystem.
One of the input items to each API allows the user to elect either to retrieve data for all subsystem two-wind-
ing transformers, for subsystem tie two-winding transformers, or for both subsystem and tie two-winding
transformers. Another input item allows the user to elect either to retrieve data for all such transformers, or
to restrict the array entries to data for in-service transformers.
Data for subsystem two-winding transformers is returned from all APIs in the two-winding transformer da-
ta family in the same order. One of the input items to each API allows the user to elect that either single
entry arrays (each transformer appears once) or double entry arrays (each transformer appears in both di-
rections) are to be returned. Transformers are ordered in ascending numerical or alphabetical order by from
bus, according to the bus output option setting in effect at the time the API is referenced. For each from
bus, transformers are ordered in ascending order by to bus. Parallel transformers are ordered in ascending
circuit identifier order.
13.13.1. ATRNCHAR
Use this API to return an array of character values for subsystem two-winding transformers.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, carray = atrnchar(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_2WINDING_CHAR(SID, OWNER, TIES, FLAG, ENTRY, NSTR, STRING, DIM,
CARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use transformer ownership.
Integer TIES
a flag indicating which subsystem two-winding transformers to in-
clude (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem two-winding trans-
formers only.
TIES = 2
for subsystem tie two-winding transformers
only.
TIES = 3
for both interior subsystem and tie two-wind-
ing transformers.
Integer FLAG
a flag indicating which subsystem two-winding transformers to in-
clude (input; 1 by default).
FLAG = 1
for only in-service two-winding transformers.
FLAG = 2
for all two-winding transformers.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for single entry (each branch once).
ENTRY = 2
for double entry (each branch in both direc-
tions).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the transformer quantities
desired (input; no default allowed).
'ID'
Circuit identifier (2 characters).
'FROMNAME'
From bus name (12 characters).
'FROMEXNAME'
From bus extended bus name (18 characters).
'TONAME'
To bus name (three-winding transformer
name for a three-winding transformer wind-
ing) (12 characters).
'TOEXNAME'
To bus extended bus name (three-winding
transformer name and winding number for a
three-winding transformer winding) (18 char-
acters).
'METERNAME'
Metered bus name (12 characters).
'METEREXNAME'
Metered bus extended bus name (18 charac-
ters).
'NMETERNAME'
Non-metered bus name (12 characters).
'NMETEREXNAME'
Non-metered bus extended bus name (18
characters).
'ICONTNAME'
Controlled bus name (12 characters).
'ICONTEXNAME'
Controlled bus extended bus name (18 char-
acters).
'WIND1NAME'
Winding 1 bus name (12 characters).
'WIND1EXNAME'
Winding 1 bus extended bus name (18 char-
acters).
'WIND2NAME'
Winding 2 bus name (12 characters).
'WIND2EXNAME'
Winding 2 bus extended bus name (18 char-
acters).
'XFRNAME'
Transformer name (40 characters).
'VECTORGROUP'
Vector group name (12 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_2WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (input; no default al-
lowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of CARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_2WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of CARRAY, is not
large enough
IERR = 9
Invalid STRING value

---

## ATRNCOUNT

**Python syntax**: `ierr, brnchs = atrncount(sid, owner, ties, flag, entry)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the two-winding transformer data family.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, brnchs = atrncount(sid, owner, ties, flag, entry)
Fortran command syntax:
CALL GET_2WINDING_COUNT(SID,OWNER,TIES,FLAG,ENTRY,BRNCHS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use transformer ownership.
Integer TIES
a flag indicating which subsystem two-winding transformers to in-
clude (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem two-winding trans-
formers only.
TIES = 2
for subsystem tie two-winding transformers
only.
TIES = 3
for both interior subsystem and tie two-wind-
ing transformers.
Integer FLAG
a flag indicating which subsystem two-winding transformers to in-
clude (input; 1 by default).
FLAG = 1
for only in-service two-winding transformers.
FLAG = 2
for all two-winding transformers.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for single entry (each branch once).
ENTRY = 2
for double entry (each branch in both direc-
tions).
Integer BRNCHS
number of array entries required for the subsystem indicated by SID
and OWNER that meet the editing criteria indicated by TIES, FLAG
and ENTRY (output).
Integer IERR
error code (output).
IERR = 0
No error, BRNCHS returned
IERR = 1
Working case is empty; BRNCHS returned as 0
IERR = 2
Invalid SID value; BRNCHS returned as 0
IERR = 3
Invalid OWNER value; BRNCHS returned as 0
IERR = 4
Invalid TIES value; BRNCHS returned as 0
IERR = 5
Invalid FLAG value; BRNCHS returned as 0
IERR = 6
Invalid ENTRY value; BRNCHS returned as 0

---

## ATRNCPLX

**Python syntax**: `ierr, xarray = atrncplx(sid, owner, ties, flag, entry, string)`

Use this API to return an array of complex values for subsystem two-winding transformers.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, xarray = atrncplx(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_2WINDING_COMPLEX(SID, OWNER, TIES, FLAG, ENTRY, NSTR, STRING,
DIM, XARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use transformer ownership.
Integer TIES
a flag indicating which subsystem two-winding transformers to in-
clude (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem two-winding trans-
formers only.
TIES = 2
for subsystem tie two-winding transformers
only.
TIES = 3
for both interior subsystem and tie two-wind-
ing transformers.
Integer FLAG
a flag indicating which subsystem two-winding transformers to in-
clude (input; 1 by default).
FLAG = 1
for only in-service two-winding transformers.
FLAG = 2
for all two-winding transformers.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for single entry (each branch once).
ENTRY = 2
for double entry (each branch in both direc-
tions).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the transformer quantities
desired (input; no default allowed).
'RXACT'
Actual transformer impedance in pu
'RXACTCZ'
Actual transformer impedance in units gov-
erned by CZ
'RXNOM'
Nominal transformer impedance in pu
'RXNOMCZ'
Nominal transformer impedance in units gov-
erned by CZ
'YMAG'
Magnetizing admittance in pu
'YMAGCM'
Magnetizing admittance in units governed by
CM
'COMPRX'
Load drop compensation impedance in pu
'RXZERO'
Zero sequence branch impedance in pu
'ZG1'
ZGRND' Zero sequence winding 1 grounding
impedance in pu
'ZG1CZG'
Zero sequence winding 1 grounding imped-
ance in units governed by CZG
'ZG2'
'ZGRND2' Zero sequence winding 2 grounding
impedance in pu
'ZG2CZG'
Zero sequence winding 2 grounding imped-
ance in units governed by CZG
'Z01'
Zero sequence leakage impedance connected
to the winding 1 bus in pu
'Z01CZ0'
Zero sequence leakage impedance connect-
ed to the winding 1 bus in units governed by
CZ0
'Z02'
Zero sequence leakage impedance connected
to the winding 2 bus in pu
'Z02CZ0'
Zero sequence leakage impedance connect-
ed to the winding 2 bus in units governed by
CZ0
'ZNUTRL'
Zero sequence common neutral grounding
impedance in pu
'ZNUTRLCZG'
Zero sequence common neutral grounding
impedance in units governed by CZG
'PQ'
P + j Q flow at from bus end
'PQLOSS'
Losses (MW and Mvar)
'O_PQ'
P + j Q flow at from bus end (units deter-
mined by power output options)
'O_PQLOSS'
Losses (units determined by power output op-
tions)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_2WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (input; no default al-
lowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of XARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_2WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of XARRAY, is not
large enough
IERR = 9
Invalid STRING value
IERR = 10
Sequence data not in case (when STRING =
'RXZERO', 'ZGRND', 'ZGRND2', 'ZG1', 'ZG1CZG',
'ZG2', 'ZG2CZG', 'Z01', 'Z01CZ0', 'Z02',
'Z02CZ0', 'ZNUTRL', or 'ZNUTRLCZG')

---

## ATRNINT

**Python syntax**: `ierr, iarray = atrnint(sid, owner, ties, flag, entry, string)`

Use this API to return an array of integer values for subsystem two-winding transformers.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, iarray = atrnint(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_2WINDING_INTEGER(SID, OWNER, TIES, FLAG, ENTRY, NSTR, STRING,
DIM, IARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use transformer ownership.
Integer TIES
a flag indicating which subsystem two-winding transformers to in-
clude (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem two-winding trans-
formers only.
TIES = 2
for subsystem tie two-winding transformers
only.
TIES = 3
for both interior subsystem and tie two-wind-
ing transformers.
Integer FLAG
a flag indicating which subsystem two-winding transformers to in-
clude (input; 1 by default).
FLAG = 1
for only in-service two-winding transformers.
FLAG = 2
for all two-winding transformers.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for single entry (each branch once).
ENTRY = 2
for double entry (each branch in both direc-
tions).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the transformer quantities
desired (input; no default allowed).
'FROMNUMBER'
From bus number
'TONUMBER'
To bus number
'FROMSTATION'
From bus substation number (0 if bus is not
in a substation)
'TOSTATION'
To bus substation number (0 if bus is not in a
substation)
'FROMSECTION'
From bus section number (0 if bus is not rep-
resented by multiple bus sections)
'TOSECTION'
To bus section number (0 if bus is not repre-
sented by multiple bus sections)
'FROMNODE'
From bus node number (0 if bus is not in a
substation)
'TONODE'
To bus node number (0 if bus is not in a sub-
station)
'STATUS'
Transformer status
'METERNUMBER'
Metered end bus number
'NMETERNUMBER'
Non-metered end bus number
'OWNERS'
Number of owners
'OWN1'
First owner
'OWN2'
Second owner
'OWN3'
Third owner
'OWN4'
Fourth owner
'ICONTNUMBER'
Controlled bus number
'NCONT'
Controlled node number
'WIND1NUMBER'
Winding 1 bus number
'WIND2NUMBER'
Winding 2 bus number
'WIND1STATION'
Winding 1 bus substation number (0 if bus is
not in a substation)
'WIND2STATION'
Winding 2 bus substation number (0 if bus is
not in a substation)
'WIND1SECTION'
Winding 1 bus section number (0 if bus is not
represented by multiple bus sections)
'WIND2SECTION'
Winding 2 bus section number (0 if bus is not
represented by multiple bus sections)
'WIND1NODE'
Winding 1 bus node number (0 if bus is not in
a substation)
'WIND2NODE'
Winding 2 bus node number (0 if bus is not in
a substation)
'TABLE'
Transformer impedance adjustment table
number
'CODE'
Transformer control mode for automatic ad-
justments
'NTPOSN'
Number of tap positions
'CW'
Winding data I/O code
'CZ'
Impedance data I/O code
'CM'
Magnetizing admittance I/O code
'CZ0'
Leakage impedance data I/O code
'CZG'
Grounding impedance data I/O code
'CNXCOD'
Connection code
'TPSTT'
Winding 1 ratio limit code: -1 for low, 0 for
regulating, 1 for high, -2 for locked, -3 for
controlling a dc line
'ANSTT'
Winding 1 angle limit code: -1 for low, 0 for
regulating, 1 for high, -2 for locked
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_2WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (input; no default al-
lowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of IARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_2WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of IARRAY, is not
large enough
IERR = 9
Invalid STRING value
IERR = 10
Sequence data not in case (when STRING =
'CZ0', 'CZG' or 'CNXCOD')

---

## ATRNREAL

**Python syntax**: `ierr, rarray = atrnreal(sid, owner, ties, flag, entry, string)`

Use this API to return an array of real values for subsystem two-winding transformers.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, rarray = atrnreal(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_2WINDING_REAL(SID, OWNER, TIES, FLAG, ENTRY, NSTR, STRING, DIM,
RARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use transformer ownership.
Integer TIES
a flag indicating which subsystem two-winding transformers to in-
clude (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem two-winding trans-
formers only.
TIES = 2
for subsystem tie two-winding transformers
only.
TIES = 3
for both interior subsystem and tie two-wind-
ing transformers.
Integer FLAG
a flag indicating which subsystem two-winding transformers to in-
clude (input; 1 by default).
FLAG = 1
for only in-service two-winding transformers.
FLAG = 2
for all two-winding transformers.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for single entry (each branch once).
ENTRY = 2
for double entry (each branch in both direc-
tions).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the transformer quantities
desired (input; no default allowed).
'AMPS'
Branch current in amps (0.0 if bus base volt-
age is 0.0)
'PUCUR'
Branch current in pu
'PCTRATE'
Percent from bus current of default rating set
'PCTRATEA'
Percent from bus current of rating set A
'PCTRATEB'
Percent from bus current of rating set B
'PCTRATEC'
Percent from bus current of rating set C
'PCTRATE1'
Percent from bus current of rating set 1
'PCTRATE2'
Percent from bus current of rating set 2
'PCTRATE3'
Percent from bus current of rating set 3
'PCTRATE4'
Percent from bus current of rating set 4
'PCTRATE5'
Percent from bus current of rating set 5
'PCTRATE6'
Percent from bus current of rating set 6
'PCTRATE7'
Percent from bus current of rating set 7
'PCTRATE8'
Percent from bus current of rating set 8
'PCTRATE9'
Percent from bus current of rating set 9
'PCTRATE10'
Percent from bus current of rating set 10
'PCTRATE11'
Percent from bus current of rating set 11
'PCTRATE12'
Percent from bus current of rating set 12
'PCTMVARATE'
Percent from bus MVA of default rating set
'PCTMVARATEA'
Percent from bus MVA of rating set A
'PCTMVARATEB'
Percent from bus MVA of rating set B
'PCTMVARATEC'
Percent from bus MVA of rating set C
'PCTMVARATE1'
Percent from bus MVA of rating set 1
'PCTMVARATE2'
Percent from bus MVA of rating set 2
'PCTMVARATE3'
Percent from bus MVA of rating set 3
'PCTMVARATE4'
Percent from bus MVA of rating set 4
'PCTMVARATE5'
Percent from bus MVA of rating set 5
'PCTMVARATE6'
Percent from bus MVA of rating set 6
'PCTMVARATE7'
Percent from bus MVA of rating set 7
'PCTMVARATE8'
Percent from bus MVA of rating set 8
'PCTMVARATE9'
Percent from bus MVA of rating set 9
'PCTMVARATE10'
Percent from bus MVA of rating set 10
'PCTMVARATE11'
Percent from bus MVA of rating set 11
'PCTMVARATE12'
Percent from bus MVA of rating set 12
'PCTCORPRATE'
Percent from bus current or MVA loading (ac-
cording to the transformer percent loading
units program option setting) of default rat-
ing set
'PCTCORPRATEA'
Percent from bus current or MVA loading (ac-
cording to the transformer percent loading
units program option setting) of rating set A
'PCTCORPRATEB'
Percent from bus current or MVA loading (ac-
cording to the transformer percent loading
units program option setting) of rating set B
'PCTCORPRATEC'
Percent from bus current or MVA loading (ac-
cording to the transformer percent loading
units program option setting) of rating set C
'PCTCRPRATE'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of default rat-
ing set
'PCTCRPRATE1'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 1
'PCTCRPRATE2'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 2
'PCTCRPRATE3'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 3
'PCTCRPRATE4'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 4
'PCTCRPRATE5'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 5
'PCTCRPRATE6'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 6
'PCTCRPRATE7'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 7
'PCTCRPRATE8'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 8
'PCTCRPRATE9'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 9
'PCTCRPRATE10'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 10
'PCTCRPRATE11'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 11
'PCTCRPRATE12'
Percent from bus current or MVA loading (ac-
cording to the appropriate percent loading
units program option setting) of rating set 12
'MAXPCTRATE'
Larger of percent from/to bus current of de-
fault rating set
'MAXPCTRATEA'
Larger of percent from/to bus current of rat-
ing set A
'MAXPCTRATEB'
Larger of percent from/to bus current of rat-
ing set B
'MAXPCTRATEC'
Larger of percent from/to bus current of rat-
ing set C
'MAXPCTRATE1'
Larger of percent from/to bus current of rat-
ing set 1
'MAXPCTRATE2'
Larger of percent from/to bus current of rat-
ing set 2
'MAXPCTRATE3'
Larger of percent from/to bus current of rat-
ing set 3
'MAXPCTRATE4'
Larger of percent from/to bus current of rat-
ing set 4
'MAXPCTRATE5'
Larger of percent from/to bus current of rat-
ing set 5
'MAXPCTRATE6'
Larger of percent from/to bus current of rat-
ing set 6
'MAXPCTRATE7'
Larger of percent from/to bus current of rat-
ing set 7
'MAXPCTRATE8'
Larger of percent from/to bus current of rat-
ing set 8
'MAXPCTRATE9'
Larger of percent from/to bus current of rat-
ing set 9
'MAXPCTRATE10'
Larger of percent from/to bus current of rat-
ing set 10
'MAXPCTRATE11'
Larger of percent from/to bus current of rat-
ing set 11
'MAXPCTRATE12'
Larger of percent from/to bus current of rat-
ing set 12
'MXPCTMVARAT'
Larger of percent from/to bus MVA of default
rating set
'MXPCTMVARATA'
Larger of percent from/to bus MVA of rating
set A
'MXPCTMVARATB'
Larger of percent from/to bus MVA of rating
set B
'MXPCTMVARATC'
Larger of percent from/to bus MVA of rating
set C
'MXPCTCRPRAT'
Larger of percent from/to bus current or MVA
loading (according to the transformer percent
loading units program option setting) of de-
fault rating set
'MXPCTCRPRATA'
Larger of percent from/to bus current or MVA
loading (according to the transformer percent
loading units program option setting) of rat-
ing set A
'MXPCTCRPRATB'
Larger of percent from/to bus current or MVA
loading (according to the transformer percent
loading units program option setting) of rat-
ing set B
'MXPCTCRPRATC'
Larger of percent from/to bus current or MVA
loading (according to the transformer percent
loading units program option setting) of rat-
ing set C
'MXPCTPRATE'
Larger of percent from/to bus MVA of default
rating set
'MXPCTPRATE1'
Larger of percent from/to bus MVA of rating
set 1
'MXPCTPRATE2'
Larger of percent from/to bus MVA of rating
set 2
'MXPCTPRATE3'
Larger of percent from/to bus MVA of rating
set 3
'MXPCTPRATE4'
Larger of percent from/to bus MVA of rating
set 4
'MXPCTPRATE5'
Larger of percent from/to bus MVA of rating
set 5
'MXPCTPRATE6'
Larger of percent from/to bus MVA of rating
set 6
'MXPCTPRATE7'
Larger of percent from/to bus MVA of rating
set 7
'MXPCTPRATE8'
Larger of percent from/to bus MVA of rating
set 8
'MXPCTPRATE9'
Larger of percent from/to bus MVA of rating
set 9
'MXPCTPRATE10'
Larger of percent from/to bus MVA of rating
set 10
'MXPCTPRATE11'
Larger of percent from/to bus MVA of rating
set 11
'MXPCTPRATE12'
Larger of percent from/to bus MVA of rating
set 12
'MXPCTCRPRA'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of de-
fault rating set
'MXPCTCRPRA1'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 1
'MXPCTCRPRA2'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 2
'MXPCTCRPRA3'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 3
'MXPCTCRPRA4'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 4
'MXPCTCRPRA5'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 5
'MXPCTCRPRA6'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 6
'MXPCTCRPRA7'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 7
'MXPCTCRPRA8'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 8
'MXPCTCRPRA9'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 9
'MXPCTCRPRA10'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 10
'MXPCTCRPRA11'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 11
'MXPCTCRPRA12'
Larger of percent from/to bus current or MVA
loading (according to the appropriate percent
loading units program option setting) of rat-
ing set 12
'FRACT1'
First owner fraction
'FRACT2'
Second owner fraction
'FRACT3'
Third owner fraction
'FRACT4'
Fourth owner fraction
'RATE'
Rating from default rating set
'RATEA'
Rating from rating set A
'RATEB'
Rating from rating set B
'RATEC'
Rating from rating set C
'RATE1'
Rating from rating set 1
'RATE2'
Rating from rating set 2
'RATE3'
Rating from rating set 3
'RATE4'
Rating from rating set 4
'RATE5'
Rating from rating set 5
'RATE6'
Rating from rating set 6
'RATE7'
Rating from rating set 7
'RATE8'
Rating from rating set 8
'RATE9'
Rating from rating set 9
'RATE10'
Rating from rating set 10
'RATE11'
Rating from rating set 11
'RATE12'
Rating from rating set 12
'RATIO'
Winding 1 tap ratio in pu
'RATIOCW'
Winding 1 tap ratio in units governed by CW
'RATIO2'
Winding 2 tap ratio in pu
'RATIO2CW'
Winding 2 tap ratio in units governed by CW
'ANGLE'
Winding 1 phase shift angle in degrees
'RMAX'
Winding 1 ratio or angle upper limit (in pu if
ratio)
'RMAXCW'
Winding 1 ratio or angle upper limit (in units
governed by CW if ratio)
'RMIN'
Winding 1 ratio or angle lower limit (in pu if
ratio)
'RMINCW'
Winding 1 ratio or angle lower limit (in units
governed by CW if ratio)
'VMAX'
Controlled quantity upper limit (in pu if volt-
age)
'VMAXKV'
Controlled quantity upper limit (in units gov-
erned by CW if voltage)
'VMIN'
Controlled quantity lower limit (in pu if volt-
age)
'VMINKV'
Controlled quantity lower limit (in units gov-
erned by CW if voltage)
'STEP'
Winding 1 ratio or angle step width (in pu if
ratio)
'STEPCW'
Winding 1 ratio or angle step width (in units
governed by CW if ratio)
'NOMV1'
Winding 1 nominal voltage in kv (0.0 for bus
base voltage)
'NOMV2'
Winding 2 nominal voltage in kv (0.0 for bus
base voltage)
'SBASE1'
Winding 1 base MVA
'P'
Active power flow at from bus end, in MW
'Q'
Reactive power flow at from bus end, in Mvar
'MVA'
abs(P+jQ) at from bus end, in MVA
'MAXMVA'
abs(P+jQ) at from bus or to bus end, whichev-
er is larger, in MVA
'PLOSS'
Active power losses, in MW
'QLOSS'
Reactive power losses, in Mvar
'O_P'
Active power flow at from bus end (units de-
termined by power output options)
'O_Q'
Reactive power flow at from bus end (units
determined by power output options)
'O_MVA'
abs(P+jQ) at from bus end (units determined
by power output options)
'O_MAXMVA'
abs(P+jQ) at from bus or to bus end whichev-
er is larger (units determined by power out-
put options)
'O_PLOSS'
Active power losses (units determined by
power output options)
'O_QLOSS'
Reactive power losses (units determined by
power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_2WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (input; no default al-
lowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of RARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_2WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of RARRAY, is not
large enough
IERR = 9
Invalid STRING value

---

## ATRNTYPES

**Python syntax**: `ierr, types = atrntypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of speci-
fied STRING values that are valid input values to any of the data retrieval routines of the two-winding trans-
former data family (aTrnInt, aTrnReal, aTrnCplx and aTrnChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = atrntypes(string)
Fortran command syntax:
CALL GET_2WINDING_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the two-winding transformer data family (input; no de-
fault allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
two-winding transformer data family (1 < n <
NSTR)
IERR = 99
Invalid NSTR value

---

## ATR3CHAR

**Python syntax**: `ierr, carray = atr3char(sid, owner, ties, flag, entry, string)`

13.14. Three-Winding Transformer Data
The three-winding transformer data family of subsystem data retrieval APIs returns arrays of data for three-
winding transformers in a specified subsystem.
One of the input items to each API allows the user to elect either to retrieve data for all subsystem three-
winding transformers, for subsystem tie three-winding transformers, or for both subsystem and tie three-
winding transformers. Another input item allows the user to elect either to retrieve data for all such trans-
formers, or to restrict the array entries to data for in-service transformers.
Data for subsystem three-winding transformers is returned from all APIs in the three-winding transformer
data family in the same order. One of the input items to each API allows the user to elect that transformers
be ordered either by transformer name, or in ascending numerical or alphabetical order by winding 1 bus,
according to the bus output option setting in effect at the time the API is referenced. For each winding 1
bus, transformers are ordered in ascending order by winding 2 bus, then winding 3 bus, then in ascending
circuit identifier order.
13.14.1. ATR3CHAR
Use this API to return an array of character values for subsystem three-winding transformers.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, carray = atr3char(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_3WINDING_CHAR(SID, OWNER, TIES, FLAG, ENTRY, NSTR, STRING, DIM,
CARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use transformer ownership.
Integer TIES
a flag indicating which subsystem three-winding transformers to in-
clude (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem three-winding trans-
formers only.
TIES = 2
for subsystem tie three-winding transformers
only.
TIES = 3
for both interior subsystem and tie three-
winding transformers.
Integer FLAG
a flag indicating which subsystem three-winding transformers to in-
clude (input; 1 by default).
FLAG = 1
for only in-service three-winding transform-
ers.
FLAG = 2
for all three-winding transformers.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for winding 1 bus order.
ENTRY = 2
for transformer name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the transformer quantities
desired (input; no default allowed).
'ID'
Circuit identifier (2 characters).
'WIND1NAME'
Winding 1 bus name (12 characters).
'WIND1EXNAME'
Winding 1 bus extended bus name (18 char-
acters).
'WIND2NAME'
Winding 2 bus name (12 characters).
'WIND2EXNAME'
Winding 2 bus extended bus name (18 char-
acters).
'WIND3NAME'
Winding 3 bus name (12 characters).
'WIND3EXNAME'
Winding 3 bus extended bus name (18 char-
acters).
'NMETERNAME'
Non-metered bus name (12 characters).
'NMETEREXNAME'
Non-metered bus extended bus name (18
characters).
'XFRNAME'
Transformer name (40 characters).
'VECTORGROUP'
Vector group name (12 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_3WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (input; no default al-
lowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of CARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_3WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of CARRAY, is not
large enough
IERR = 9
Invalid STRING value

---

## ATR3COUNT

**Python syntax**: `ierr, brnchs = atr3count(sid, owner, ties, flag, entry)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the three-winding transformer data family.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, brnchs = atr3count(sid, owner, ties, flag, entry)
Fortran command syntax:
CALL GET_3WINDING_COUNT(SID,OWNER,TIES,FLAG,ENTRY,BRNCHS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use transformer ownership.
Integer TIES
a flag indicating which subsystem three-winding transformers to in-
clude (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem three-winding trans-
formers only.
TIES = 2
for subsystem tie three-winding transformers
only.
TIES = 3
for both interior subsystem and tie three-
winding transformers.
Integer FLAG
a flag indicating which subsystem three-winding transformers to in-
clude (input; 1 by default).
FLAG = 1
for only in-service three-winding transform-
ers.
FLAG = 2
for all three-winding transformers.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for winding 1 bus order.
ENTRY = 2
for transformer name order.
Integer BRNCHS
number of array entries required for the subsystem indicated by SID
and OWNER that meet the editing criteria indicated by TIES, FLAG
and ENTRY (output).
Integer IERR
error code (output).
IERR = 0
No error, BRNCHS returned
IERR = 1
Working case is empty; BRNCHS returned as 0
IERR = 2
Invalid SID value; BRNCHS returned as 0
IERR = 3
Invalid OWNER value; BRNCHS returned as 0
IERR = 4
Invalid TIES value; BRNCHS returned as 0
IERR = 5
Invalid FLAG value; BRNCHS returned as 0
IERR = 6
Invalid ENTRY value; BRNCHS returned as 0

---

## ATR3CPLX

**Python syntax**: `ierr, xarray = atr3cplx(sid, owner, ties, flag, entry, string)`

Use this API to return an array of complex values for subsystem three-winding transformers.
This API routine was first introduced in release 30.3.2.
Python command syntax:
ierr, xarray = atr3cplx(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_3WINDING_COMPLEX(SID, OWNER, TIES, FLAG, ENTRY, NSTR, STRING,
DIM, XARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use transformer ownership.
Integer TIES
a flag indicating which subsystem three-winding transformers to in-
clude (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem three-winding trans-
formers only.
TIES = 2
for subsystem tie three-winding transformers
only.
TIES = 3
for both interior subsystem and tie three-
winding transformers.
Integer FLAG
a flag indicating which subsystem three-winding transformers to in-
clude (input; 1 by default).
FLAG = 1
for only in-service three-winding transform-
ers.
FLAG = 2
for all three-winding transformers.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for winding 1 bus order.
ENTRY = 2
for transformer name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the transformer quantities
desired (input; no default allowed).
'RX1-2ACT'
Actual measured impedance between the
winding 1 and winding 2 buses in pu
'RX1-2ACTCZ'
Actual measured impedance between the
winding 1 and winding 2 buses in units gov-
erned by CZ
'RX1-2NOM'
Nominal measured impedance between the
winding 1 and winding 2 buses in pu
'RX1-2NOMCZ'
Nominal measured impedance between the
winding 1 and winding 2 buses in units gov-
erned by CZ
'RX2-3ACT'
Actual measured impedance between the
winding 2 and winding 3 buses in pu
'RX2-3ACTCZ'
Actual measured impedance between the
winding 2 and winding 3 buses in units gov-
erned by CZ
'RX2-3NOM'
Nominal measured impedance between the
winding 2 and winding 3 buses in pu
'RX2-3NOMCZ'
Nominal measured impedance between the
winding 2 and winding 3 buses in units gov-
erned by CZ
'RX3-1ACT'
Actual measured impedance between the
winding 3 and winding 1 buses in pu
'RX3-1ACTCZ'
Actual measured impedance between the
winding 3 and winding 1 buses in units gov-
erned by CZ
'RX3-1NOM'
Nominal measured impedance between the
winding 3 and winding 1 buses in pu
'RX3-1NOMCZ'
Nominal measured impedance between the
winding 3 and winding 1 buses in units gov-
erned by CZ
'YMAG'
Magnetizing admittance in pu
'YMAGCM'
Magnetizing admittance in units governed by
CM
'ZG1'
ZGRND' Zero sequence winding 1 grounding
impedance in pu
'ZG1CZG'
Zero sequence winding 1 grounding imped-
ance in units governed by CZG
'ZG2'
'ZGRND2' Zero sequence winding 2 grounding
impedance in pu
'ZG2CZG'
Zero sequence winding 2 grounding imped-
ance in units governed by CZG
'ZG3'
'ZGRND3' Zero sequence winding 3 grounding
impedance in pu
'ZG3CZG'
Zero sequence winding 3 grounding imped-
ance in units governed by CZG
'Z01'
Zero sequence winding 1 or bus 1 to bus 2
leakage impedance in pu
'Z01CZ0'
Zero sequence winding 1 or bus 1 to bus 2
leakage impedance in units governed by CZ0
'Z02'
Zero sequence winding 2 or bus 2 to bus 3
leakage impedance in pu
'Z02CZ0'
Zero sequence winding 2 or bus 2 to bus 3
leakage impedance in units governed by CZ0
'Z03'
Zero sequence winding 3 or bus 3 to bus 1
leakage impedance in pu
'Z03CZ0'
Zero sequence winding 3 or bus 3 to bus 1
leakage impedance in units governed by CZ0
'ZNUTRL'
Zero sequence common neutral grounding
impedance in pu
'ZNUTRLCZG'
Zero sequence common neutral grounding
impedance in units governed by CZG
'PQLOSS'
Losses (in MW and Mvar)
'O_PQLOSS'
Losses (units determined by power output op-
tions)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_3WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (input; no default al-
lowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of XARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_3WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of XARRAY, is not
large enough
IERR = 9
Invalid STRING value
IERR = 10
Sequence data not in case (when STRING =
'ZGRND', 'ZG1', 'ZG1CZG', 'ZG2', 'ZG2CZG',
'ZG3', 'ZG3CZG', 'Z01', 'Z01CZ0', 'Z02',
'Z02CZ0', 'Z03', 'Z03CZ0', 'ZNUTRL', or 'ZNU-
TRLCZG')

---

## ATR3INT

**Python syntax**: `ierr, iarray = atr3int(sid, owner, ties, flag, entry, string)`

Use this API to return an array of integer values for subsystem three-winding transformers.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, iarray = atr3int(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_3WINDING_INTEGER(SID, OWNER, TIES, FLAG, ENTRY, NSTR, STRING,
DIM, IARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use transformer ownership.
Integer TIES
a flag indicating which subsystem three-winding transformers to in-
clude (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem three-winding trans-
formers only.
TIES = 2
for subsystem tie three-winding transformers
only.
TIES = 3
for both interior subsystem and tie three-
winding transformers.
Integer FLAG
a flag indicating which subsystem three-winding transformers to in-
clude (input; 1 by default).
FLAG = 1
for only in-service three-winding transform-
ers.
FLAG = 2
for all three-winding transformers.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for winding 1 bus order.
ENTRY = 2
for transformer name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the transformer quantities
desired (input; no default allowed).
'WIND1NUMBER'
Winding 1 bus number
'WIND2NUMBER'
Winding 2 bus number
'WIND3NUMBER'
Winding 3 bus number
'WIND1STATION'
Winding 1 bus substation number (0 if bus is
not in a substation)
'WIND2STATION'
Winding 2 bus substation number (0 if bus is
not in a substation)
'WIND3STATION'
Winding 3 bus substation number (0 if bus is
not in a substation)
'WIND1SECTION'
Winding 1 bus section number (0 if bus is not
represented by multiple bus sections)
'WIND2SECTION'
Winding 2 bus section number (0 if bus is not
represented by multiple bus sections)
'WIND3SECTION'
Winding 3 bus section number (0 if bus is not
represented by multiple bus sections)
'WIND1NODE'
Winding 1 bus node number (0 if bus is not in
a substation)
'WIND2NODE'
Winding 2 bus node number (0 if bus is not in
a substation)
'WIND3NODE'
Winding 3 bus node number (0 if bus is not in
a substation)
'STATUS'
Transformer status
'NMETERNUMBER'
Non-metered end bus number
'OWNERS'
Number of owners
'OWN1'
First owner
'OWN2'
Second owner
'OWN3'
Third owner
'OWN4'
Fourth owner
'ZADCOD'
Impedance adjustment method code
'CW'
Winding data I/O code
'CZ'
Impedance data I/O code
'CM'
Magnetizing admittance I/O code
'CZ0'
Leakage impedance data I/O code
'CZG'
Grounding impedance data I/O code
'CNXCOD'
Connection code
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_3WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (input; no default al-
lowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of IARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_3WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of IARRAY, is not
large enough
IERR = 9
Invalid STRING value
IERR = 10
Sequence data not in case (when STRING =
'CZ0', 'CZG' or 'CNXCOD')

---

## ATR3REAL

**Python syntax**: `ierr, rarray = atr3real(sid, owner, ties, flag, entry, string)`

Use this API to return an array of real values for subsystem three-winding transformers.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, rarray = atr3real(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_3WINDING_REAL(SID, OWNER, TIES, FLAG, ENTRY, NSTR, STRING, DIM,
RARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use transformer ownership.
Integer TIES
a flag indicating which subsystem three-winding transformers to in-
clude (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem three-winding trans-
formers only.
TIES = 2
for subsystem tie three-winding transformers
only.
TIES = 3
for both interior subsystem and tie three-
winding transformers.
Integer FLAG
a flag indicating which subsystem three-winding transformers to in-
clude (input; 1 by default).
FLAG = 1
for only in-service three-winding transform-
ers.
FLAG = 2
for all three-winding transformers.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for winding 1 bus order.
ENTRY = 2
for transformer name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the transformer quantities
desired (input; no default allowed).
'FRACT1'
First owner fraction
'FRACT2'
Second owner fraction
'FRACT3'
Third owner fraction
'FRACT4'
Fourth owner fraction
'VMSTAR'
Actual bus voltage magnitude at the star
point bus, in pu
'ANSTAR'
Bus voltage phase angle at the star point bus,
in degrees
'PLOSS'
Active power losses, in MW
'QLOSS'
Reactive power losses, in Mvar
'O_PLOSS'
Active power losses (units determined by
power output options)
'O_QLOSS'
Reactive power losses (units determined by
power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_3WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (input; no default al-
lowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of RARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_3WINDING_COUNT API when it is called with the same values
specified for SID, OWNER, TIES, FLAG and ENTRY (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of RARRAY, is not
large enough
IERR = 9
Invalid STRING value

---

## ATR3TYPES

**Python syntax**: `ierr, types = atr3types(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the three-winding
transformer data family (aTr3Int, aTr3Real, aTr3Cplx and aTr3Char).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = atr3types(string)
Fortran command syntax:
CALL GET_3WINDING_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the three-winding transformer data family (input; no de-
fault allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
three-winding transformer data family (1 < n
< NSTR)
IERR = 99
Invalid NSTR value

---

## AWNDCHAR

**Python syntax**: `ierr, carray = awndchar(sid, owner, ties, flag, entry, string)`

13.15. Three-Winding Transformer Winding Data
The three-winding transformer winding data family of subsystem data retrieval APIs returns arrays of winding
data for three-winding transformers in a specified subsystem.
One of the input items to each API allows the user to elect either to retrieve data for all subsystem three-
winding transformers, for subsystem tie three-winding transformers, or for both subsystem and tie three-
winding transformers. Another input item allows the user to elect either to retrieve data for all such trans-
formers, to restrict the array entries to data for all windings of in-service transformers, or to restrict the array
entries to data for in-service windings of in-service transformers.
Data for subsystem three-winding transformers is returned from all APIs in the three-winding transformer
winding data family in the same order. One of the input items to each API allows the user to elect that
transformers be ordered either by transformer name with all windings of each transformer grouped together,
or in ascending numerical or alphabetical order by winding bus, according to the bus output option setting
in effect at the time the API is referenced.
13.15.1. AWNDCHAR
Use this API to return an array of character values for subsystem three-winding transformer windings.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, carray = awndchar(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_3WINDING_WINDINGS_CHAR(SID, OWNER, TIES, FLAG, ENTRY, NSTR,
STRING, DIM, CARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use transformer ownership.
Integer TIES
a flag indicating which subsystem three-winding transformers to in-
clude (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem three-winding trans-
formers only.
TIES = 2
for subsystem tie three-winding transformers
only.
TIES = 3
for both interior subsystem and tie three-
winding transformers.
Integer FLAG
a flag indicating which subsystem three-winding transformers to in-
clude (input; 1 by default).
FLAG = 1
for only in-service windings of in-service
three-winding transformers.
FLAG = 2
for all windings of in-service three-winding
transformers.
FLAG = 3
for all three-winding transformer windings.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for winding bus order.
ENTRY = 2
for transformer name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the transformer quantities
desired (input; no default allowed).
'ID'
Circuit identifier (2 characters).
'WNDBUSNAME'
Name of the bus connected to this winding
(12 characters).
'WNDBUSEXNAME'
Extended bus name of the bus connected to
this winding (18 characters).
'OTHER1NAME'
Name of another bus connected to this wind-
ing (12 characters).
'OTHER1EXNAME'
Extended bus name of another bus connected
to this winding (18 characters).
'OTHER2NAME'
Name of another bus connected to this wind-
ing (12 characters).
'OTHER2EXNAME'
Extended bus name of another bus connected
to this winding (18 characters).
'WIND1NAME'
Winding 1 bus name (12 characters).
'WIND1EXNAME'
Winding 1 bus extended bus name (18 char-
acters).
'WIND2NAME'
Winding 2 bus name (12 characters).
'WIND2EXNAME'
Winding 2 bus extended bus name (18 char-
acters).
'WIND3NAME'
Winding 3 bus name (12 characters).
'WIND3EXNAME'
Winding 3 bus extended bus name (18 char-
acters).
'NMETERNAME'
Non-metered bus name (12 characters).
'NMETEREXNAME'
Non-metered bus extended bus name (18
characters).
'XFRNAME'
Transformer name (40 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_3WINDING_WINDINGS_COUNT API when it is called with the
same values specified for SID, OWNER, TIES, FLAG and ENTRY (input;
no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of CARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_3WINDING_WINDINGS_COUNT API when it is called with the
same values specified for SID, OWNER, TIES, FLAG and ENTRY (out-
put).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of CARRAY, is not
large enough
IERR = 9
Invalid STRING value

---

## AWNDCOUNT

**Python syntax**: `ierr, brnchs = awndcount(sid, owner, ties, flag, entry)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the three-winding transformer winding data family.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, brnchs = awndcount(sid, owner, ties, flag, entry)
Fortran command syntax:
CALL GET_3WINDING_WINDINGS_COUNT(SID,OWNER,TIES,FLAG,ENTRY,BRNCHS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use transformer ownership.
Integer TIES
a flag indicating which subsystem three-winding transformers to in-
clude (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem three-winding trans-
formers only.
TIES = 2
for subsystem tie three-winding transformers
only.
TIES = 3
for both interior subsystem and tie three-
winding transformers.
Integer FLAG
a flag indicating which subsystem three-winding transformers to in-
clude (input; 1 by default).
FLAG = 1
for only in-service windings of in-service
three-winding transformers.
FLAG = 2
for all windings of in-service three-winding
transformers.
FLAG = 3
for all three-winding transformer windings.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for winding 1 bus order.
ENTRY = 2
for transformer name order.
Integer BRNCHS
number of array entries required for the subsystem indicated by SID
and OWNER that meet the editing criteria indicated by TIES, FLAG
and ENTRY (output).
Integer IERR
error code (output).
IERR = 0
No error, BRNCHS returned
IERR = 1
Working case is empty; BRNCHS returned as 0
IERR = 2
Invalid SID value; BRNCHS returned as 0
IERR = 3
Invalid OWNER value; BRNCHS returned as 0
IERR = 4
Invalid TIES value; BRNCHS returned as 0
IERR = 5
Invalid FLAG value; BRNCHS returned as 0
IERR = 6
Invalid ENTRY value; BRNCHS returned as 0

---

## AWNDCPLX

**Python syntax**: `ierr, xarray = awndcplx(sid, owner, ties, flag, entry, string)`

Use this API to return an array of complex values for subsystem three-winding transformer windings.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, xarray = awndcplx(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_3WINDING_WINDINGS_COMPLEX(SID, OWNER, TIES, FLAG, ENTRY, NSTR,
STRING, DIM, XARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use transformer ownership.
Integer TIES
a flag indicating which subsystem three-winding transformers to in-
clude (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem three-winding trans-
formers only.
TIES = 2
for subsystem tie three-winding transformers
only.
TIES = 3
for both interior subsystem and tie three-
winding transformers.
Integer FLAG
a flag indicating which subsystem three-winding transformers to in-
clude (input; 1 by default).
FLAG = 1
for only in-service windings of in-service
three-winding transformers.
FLAG = 2
for all windings of in-service three-winding
transformers.
FLAG = 3
for all three-winding transformer windings.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for winding bus order.
ENTRY = 2
for transformer name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the transformer quantities
desired (input; no default allowed).
'RXACT'
Actual transformer impedance, in pu
'RXNOM'
Nominal transformer impedance, in pu
'COMPRX'
Load drop compensation impedance, in pu
'RXZERO'
Zero sequence winding leakage impedance,
in pu
'ZGRND'
Zero sequence winding grounding imped-
ance, in pu
'PQ'
P + j Q flow at winding bus end, in MW and
Mvar
'PQLOSS'
Losses, in MW and Mvar
'O_PQ'
P + j Q flow at winding bus end (units deter-
mined by power output options)
'O_PQLOSS'
Losses (units determined by power output op-
tions)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_3WINDING_WINDINGS_COUNT API when it is called with the
same values specified for SID, OWNER, TIES, FLAG and ENTRY (input;
no default allowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of XARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_3WINDING_WINDINGS_COUNT API when it is called with the
same values specified for SID, OWNER, TIES, FLAG and ENTRY
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of XARRAY, is not
large enough
IERR = 9
Invalid STRING value
IERR = 10
Sequence data not in case (when STRING =
'RXZERO' or 'ZGRND')

---

## AWNDINT

**Python syntax**: `ierr, iarray = awndint(sid, owner, ties, flag, entry, string)`

Use this API to return an array of integer values for subsystem three-winding transformer windings.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, iarray = awndint(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_3WINDING_WINDINGS_INTEGER(SID, OWNER, TIES, FLAG, ENTRY, NSTR,
STRING, DIM, IARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use transformer ownership.
Integer TIES
a flag indicating which subsystem three-winding transformers to in-
clude (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem three-winding trans-
formers only.
TIES = 2
for subsystem tie three-winding transformers
only.
TIES = 3
for both interior subsystem and tie three-
winding transformers.
Integer FLAG
a flag indicating which subsystem three-winding transformers to in-
clude (input; 1 by default).
FLAG = 1
for only in-service windings of in-service
three-winding transformers.
FLAG = 2
for all windings of in-service three-winding
transformers.
FLAG = 3
for all three-winding transformer windings.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for winding 1 bus order.
ENTRY = 2
for transformer name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the transformer quantities
desired (input; no default allowed).
'WNDBUSNUMBER'
Number of the bus connected to this winding
'OTHER1NUMBER'
Number of another bus connected to this
transformer
'OTHER2NUMBER'
Number of another bus connected to this
transformer
'WNDNUM'
Winding number
'WIND1NUMBER'
Winding 1 bus number
'WIND2NUMBER'
Winding 2 bus number
'WIND3NUMBER'
Winding 3 bus number
'WIND1STATION'
Winding 1 bus substation number (0 if bus is
not in a substation)
'WIND2STATION'
Winding 2 bus substation number (0 if bus is
not in a substation)
'WIND3STATION'
Winding 3 bus substation number (0 if bus is
not in a substation)
'WIND1SECTION'
Winding 1 bus section number (0 if bus is not
represented by multiple bus sections)
'WIND2SECTION'
Winding 2 bus section number (0 if bus is not
represented by multiple bus sections)
'WIND3SECTION'
Winding 3 bus section number (0 if bus is not
represented by multiple bus sections)
'WIND1NODE'
Winding 1 bus node number (0 if bus is not in
a substation)
'WIND2NODE'
Winding 2 bus node number (0 if bus is not in
a substation)
'WIND3NODE'
Winding 3 bus node number (0 if bus is not in
a substation)
'NMETERNUMBER'
Non-metered end bus number
'STATUS'
Winding status
'OWNERS'
Number of owners
'OWN1'
First owner
'OWN2'
Second owner
'OWN3'
Third owner
'OWN4'
Fourth owner
'ICONTNUMBER'
Controlled bus number
'SIDCOD'
Controlled bus side code (negative if on this
winding side)
'NCONT'
Controlled node number
'TABLE'
Transformer impedance adjustment table
number
'CODE'
Transformer control mode for automatic ad-
justments
'NTPOSN'
Number of tap positions
'CW'
Winding data I/O code
'CZ'
Impedance data I/O code
'CM'
Magnetizing admittance I/O code
'CZ0'
Leakage impedance data I/O code
'CZG'
Grounding impedance data I/O code
'CNXCOD'
Connection code
'TPSTT'
Winding 1 ratio limit code: -1 for low, 0 for
regulating, 1 for high, -2 for locked
'ANSTT'
Winding 1 angle limit code: -1 for low, 0 for
regulating, 1 for high, -2 for locked
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_3WINDING_WINDINGS_COUNT API when it is called with the
same values specified for SID, OWNER, TIES, FLAG and ENTRY (input;
no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of IARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_3WINDING_WINDINGS_COUNT API when it is called with the
same values specified for SID, OWNER, TIES, FLAG and ENTRY (out-
put).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of IARRAY, is not
large enough
IERR = 9
Invalid STRING value
IERR = 10
Sequence data not in case (when STRING =
'CZ0', 'CZG' or 'CNXCOD')

---

## AWNDREAL

**Python syntax**: `ierr, rarray = awndreal(sid, owner, ties, flag, entry, string)`

Use this API to return an array of real values for subsystem three-winding transformer windings.
This API routine was first introduced in release 30.2.0.
Python command syntax:
ierr, rarray = awndreal(sid, owner, ties, flag, entry, string)
Fortran command syntax:
CALL GET_3WINDING_WINDINGS_REAL(SID, OWNER, TIES, FLAG, ENTRY, NSTR,
STRING, DIM, RARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use transformer ownership.
Integer TIES
a flag indicating which subsystem three-winding transformers to in-
clude (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem three-winding trans-
formers only.
TIES = 2
for subsystem tie three-winding transformers
only.
TIES = 3
for both interior subsystem and tie three-
winding transformers.
Integer FLAG
a flag indicating which subsystem three-winding transformers to in-
clude (input; 1 by default).
FLAG = 1
for only in-service windings of in-service
three-winding transformers.
FLAG = 2
for all windings of in-service three-winding
transformers.
FLAG = 3
for all three-winding transformer windings.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for winding 1 bus order.
ENTRY = 2
for transformer name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the transformer quantities
desired (input; no default allowed).
'AMPS'
Branch current in amps (0.0 if bus base volt-
age is 0.0)
'PUCUR'
Branch current in pu
'PCTRATE'
Percent winding bus current of default rating
set
'PCTRATEA'
Percent winding bus current of rating set A
'PCTRATEB'
Percent winding bus current of rating set B
'PCTRATEC'
Percent winding bus current of rating set C
'PCTRATE1'
Percent winding bus current of rating set 1
'PCTRATE2'
Percent winding bus current of rating set 2
'PCTRATE3'
Percent winding bus current of rating set 3
'PCTRATE4'
Percent winding bus current of rating set 4
'PCTRATE5'
Percent winding bus current of rating set 5
'PCTRATE6'
Percent winding bus current of rating set 6
'PCTRATE7'
Percent winding bus current of rating set 7
'PCTRATE8'
Percent winding bus current of rating set 8
'PCTRATE9'
Percent winding bus current of rating set 9
'PCTRATE10'
Percent winding bus current of rating set 10
'PCTRATE11'
Percent winding bus current of rating set 11
'PCTRATE12'
Percent winding bus current of rating set 12
'PCTMVARATE'
Percent winding bus MVA of default rating set
'PCTMVARATEA'
Percent winding bus MVA of rating set A
'PCTMVARATEB'
Percent winding bus MVA of rating set B
'PCTMVARATEC'
Percent winding bus MVA of rating set C
'PCTMVARATE1'
Percent winding bus MVA of rating set 1
'PCTMVARATE2'
Percent winding bus MVA of rating set 2
'PCTMVARATE3'
Percent winding bus MVA of rating set 3
'PCTMVARATE4'
Percent winding bus MVA of rating set 4
'PCTMVARATE5'
Percent winding bus MVA of rating set 5
'PCTMVARATE6'
Percent winding bus MVA of rating set 6
'PCTMVARATE7'
Percent winding bus MVA of rating set 7
'PCTMVARATE8'
Percent winding bus MVA of rating set 8
'PCTMVARATE9'
Percent winding bus MVA of rating set 9
'PCTMVARATE10'
Percent winding bus MVA of rating set 10
'PCTMVARATE11'
Percent winding bus MVA of rating set 11
'PCTMVARATE12'
Percent winding bus MVA of rating set 12
'PCTCRPRATE'
Percent winding bus current or MVA loading
(according to the appropriate percent loading
units program option setting) of default rat-
ing set
'PCTCRPRATE1'
Percent winding bus current or MVA loading
(according to the appropriate percent loading
units program option setting) of rating set 1
'PCTCRPRATE2'
Percent winding bus current or MVA loading
(according to the appropriate percent loading
units program option setting) of rating set 2
'PCTCRPRATE3'
Percent winding bus current or MVA loading
(according to the appropriate percent loading
units program option setting) of rating set 3
'PCTCRPRATE4'
Percent winding bus current or MVA loading
(according to the appropriate percent loading
units program option setting) of rating set 4
'PCTCRPRATE5'
Percent winding bus current or MVA loading
(according to the appropriate percent loading
units program option setting) of rating set 5
'PCTCRPRATE6'
Percent winding bus current or MVA loading
(according to the appropriate percent loading
units program option setting) of rating set 6
'PCTCRPRATE7'
Percent winding bus current or MVA loading
(according to the appropriate percent loading
units program option setting) of rating set 7
'PCTCRPRATE8'
Percent winding bus current or MVA loading
(according to the appropriate percent loading
units program option setting) of rating set 8
'PCTCRPRATE9'
Percent winding bus current or MVA loading
(according to the appropriate percent loading
units program option setting) of rating set 9
'PCTCRPRATE10'
Percent winding bus current or MVA loading
(according to the appropriate percent loading
units program option setting) of rating set 10
'PCTCRPRATE11'
Percent winding bus current or MVA loading
(according to the appropriate percent loading
units program option setting) of rating set 11
'PCTCRPRATE12'
Percent winding bus current or MVA loading
(according to the appropriate percent loading
units program option setting) of rating set 12
'PCTCORPRATE'
Percent winding bus current or MVA loading
(according to the transformer percent loading
units program option setting) of default rat-
ing set
'PCTCORPRATEA'
Percent winding bus current or MVA loading
(according to the transformer percent loading
units program option setting) of rating set A
'PCTCORPRATEB'
Percent winding bus current or MVA loading
(according to the transformer percent loading
units program option setting) of rating set B
'PCTCORPRATEC'
Percent winding bus current or MVA loading
(according to the transformer percent loading
units program option setting) of rating set C
'MAXPCTRATE'
Larger of percent winding/star point bus cur-
rent of default rating set
'MAXPCTRATEA'
Larger of percent winding/star point bus cur-
rent of rating set A
'MAXPCTRATEB'
Larger of percent winding/star point bus cur-
rent of rating set B
'MAXPCTRATEC'
Larger of percent winding/star point bus cur-
rent of rating set C
'MAXPCTRATE1'
Larger of percent winding/star point bus cur-
rent of rating set 1
'MAXPCTRATE2'
Larger of percent winding/star point bus cur-
rent of rating set 2
'MAXPCTRATE3'
Larger of percent winding/star point bus cur-
rent of rating set 3
'MAXPCTRATE4'
Larger of percent winding/star point bus cur-
rent of rating set 4
'MAXPCTRATE5'
Larger of percent winding/star point bus cur-
rent of rating set 5
'MAXPCTRATE6'
Larger of percent winding/star point bus cur-
rent of rating set 6
'MAXPCTRATE7'
Larger of percent winding/star point bus cur-
rent of rating set 7
'MAXPCTRATE8'
Larger of percent winding/star point bus cur-
rent of rating set 8
'MAXPCTRATE9'
Larger of percent winding/star point bus cur-
rent of rating set 9
'MAXPCTRATE10'
Larger of percent winding/star point bus cur-
rent of rating set 10
'MAXPCTRATE11'
Larger of percent winding/star point bus cur-
rent of rating set 11
'MAXPCTRATE12'
Larger of percent winding/star point bus cur-
rent of rating set 12
'MXPCTMVARAT'
Larger of percent winding/star point bus MVA
of default rating set
'MXPCTMVARATA'
Larger of percent winding/star point bus MVA
of rating set A
'MXPCTMVARATB'
Larger of percent winding/star point bus MVA
of rating set B
'MXPCTMVARATC'
Larger of percent winding/star point bus MVA
of rating set C
'MXPCTPRATE'
Larger of percent winding/star point bus MVA
of default rating set
'MXPCTPRATE1'
Larger of percent winding/star point bus MVA
of rating set 1
'MXPCTPRATE2'
Larger of percent winding/star point bus MVA
of rating set 2
'MXPCTPRATE3'
Larger of percent winding/star point bus MVA
of rating set 3
'MXPCTPRATE4'
Larger of percent winding/star point bus MVA
of rating set 4
'MXPCTPRATE5'
Larger of percent winding/star point bus MVA
of rating set 5
'MXPCTPRATE6'
Larger of percent winding/star point bus MVA
of rating set 6
'MXPCTPRATE7'
Larger of percent winding/star point bus MVA
of rating set 7
'MXPCTPRATE8'
Larger of percent winding/star point bus MVA
of rating set 8
'MXPCTPRATE9'
Larger of percent winding/star point bus MVA
of rating set 9
'MXPCTPRATE10'
Larger of percent winding/star point bus MVA
of rating set 10
'MXPCTPRATE11'
Larger of percent winding/star point bus MVA
of rating set 11
'MXPCTPRATE12'
Larger of percent winding/star point bus MVA
of rating set 12
'MXPCTCRPRAT'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the trans-
former percent loading units program option
setting) of default rating set
'MXPCTCRPRATA'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the trans-
former percent loading units program option
setting) of rating set A
'MXPCTCRPRATB'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the trans-
former percent loading units program option
setting) of rating set B
'MXPCTCRPRATC'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the trans-
former percent loading units program option
setting) of rating set C
'MXPCTCRPRA'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the appro-
priate percent loading units program option
setting) of default rating set
'MXPCTCRPRA1'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the appro-
priate percent loading units program option
setting) of rating set 1
'MXPCTCRPRA2'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the appro-
priate percent loading units program option
setting) of rating set 2
'MXPCTCRPRA3'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the appro-
priate percent loading units program option
setting) of rating set 3
'MXPCTCRPRA4'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the appro-
priate percent loading units program option
setting) of rating set 4
'MXPCTCRPRA5'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the appro-
priate percent loading units program option
setting) of rating set 5
'MXPCTCRPRA6'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the appro-
priate percent loading units program option
setting) of rating set 6
'MXPCTCRPRA7'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the appro-
priate percent loading units program option
setting) of rating set 7
'MXPCTCRPRA8'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the appro-
priate percent loading units program option
setting) of rating set 8
'MXPCTCRPRA9'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the appro-
priate percent loading units program option
setting) of rating set 9
'MXPCTCRPRA10'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the appro-
priate percent loading units program option
setting) of rating set 10
'MXPCTCRPRA11'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the appro-
priate percent loading units program option
setting) of rating set 11
'MXPCTCRPRA12'
Larger of percent winding/star point bus cur-
rent or MVA loading (according to the appro-
priate percent loading units program option
setting) of rating set 12
'FRACT1'
First owner fraction
'FRACT2'
Second owner fraction
'FRACT3'
Third owner fraction
'FRACT4'
Fourth owner fraction
'RATE'
Rating from default rating set
'RATEA'
Rating from rating set A
'RATEB'
Rating from rating set B
'RATEC'
Rating from rating set C
'RATE1'
Rating from rating set 1
'RATE2'
Rating from rating set 2
'RATE3'
Rating from rating set 3
'RATE4'
Rating from rating set 4
'RATE5'
Rating from rating set 5
'RATE6'
Rating from rating set 6
'RATE7'
Rating from rating set 7
'RATE8'
Rating from rating set 8
'RATE9'
Rating from rating set 9
'RATE10'
Rating from rating set 10
'RATE11'
Rating from rating set 11
'RATE12'
Rating from rating set 12
'RATIO'
Winding tap ratio in pu
'RATIOCW'
Winding tap ratio in units governed by CW
'ANGLE'
Winding phase shift angle in degrees
'RMAX'
Winding ratio or angle upper limit (in pu if ra-
tio)
'RMAXCW'
Winding ratio or angle upper limit (in units
governed by CW if ratio)
'RMIN'
Winding ratio or angle lower limit (in pu if ra-
tio)
'RMINCW'
Winding ratio or angle lower limit (in units
governed by CW if ratio)
'VMAX'
Controlled quantity upper limit (in pu if volt-
age)
'VMAXKV'
Controlled quantity upper limit (in units gov-
erned by CW if voltage)
'VMIN'
Controlled quantity lower limit (in pu if volt-
age)
'VMINKV'
Controlled quantity lower limit (in units gov-
erned by CW if voltage)
'STEP'
Winding ratio or angle step width (in pu if ra-
tio)
'STEPCW'
Winding ratio or angle step width (in units
governed by CW if ratio)
'NOMV'
Winding nominal voltage in kv (0.0 for bus
base voltage)
'SBASE'
Winding base MVA
'P'
Active power flow at winding bus end, in MW
'Q'
Reactive power flow at winding bus end, in
Mvar
'MVA'
abs(P+jQ) at winding bus end, in MVA
'MAXMVA'
abs(P+jQ) at winding bus or star point bus
end whichever is larger, in MVA
'PLOSS'
Active power losses, in MW
'QLOSS'
Reactive power losses, in Mvar
'O_P'
Active power flow at winding bus end (units
determined by power output options)
'O_Q'
Reactive power flow at winding bus end
(units determined by power output options)
'O_MVA'
abs(P+jQ) at winding bus end (units deter-
mined by power output options)
'O_MAXMVA'
abs(P+jQ) at winding bus or star point bus
end whichever is larger (units determined by
power output options)
'O_PLOSS'
Active power losses (units determined by
power output options)
'O_QLOSS'
Reactive power losses (units determined by
power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_3WINDING_WINDINGS_COUNT API when it is called with the
same values specified for SID, OWNER, TIES, FLAG and ENTRY (input;
no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of RARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_3WINDING_WINDINGS_COUNT API when it is called with the
same values specified for SID, OWNER, TIES, FLAG and ENTRY (out-
put).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of RARRAY, is not
large enough
IERR = 9
Invalid STRING value

---

## AWNDTYPES

**Python syntax**: `ierr, types = awndtypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the three-winding
transformer winding data family (aWndInt, aWndReal, aWndCplx and aWndChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = awndtypes(string)
Fortran command syntax:
CALL GET_3WINDING_WINDINGS_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the three-winding transformer winding data family (in-
put; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
three-winding transformer winding data fam-
ily (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## A2TRMDCCHAR

**Python syntax**: `ierr, carray = a2trmdcchar(sid, ties, flag, string)`

13.16. Two-Terminal dc Line Data
The two-terminal dc line data family of subsystem data retrieval APIs returns arrays of data for two-terminal
dc lines in a specified subsystem.
One of the input items to each API allows the user to elect to retrieve data either for all subsystem two-
terminal dc lines, for subsystem two-terminal dc lines that are tie branches, or for both subsystem and tie
two-terminal dc lines. Another input item allows the user to elect to retrieve data for all such two-terminal
dc lines, or to restrict the array entries to data for in-service two-terminal dc lines.
Data for subsystem two-terminal dc lines is returned from all APIs in the two-terminal dc line data family in
dc line name alphabetical order.
13.16.1. A2TRMDCCHAR
Use this API to return an array of character values for subsystem two-terminal dc lines.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, carray = a2trmdcchar(sid, ties, flag, string)
Fortran command syntax:
CALL GET_TWO_TERM_DC_LINE_CHAR(SID, TIES, FLAG, NSTR, STRING, DIM, CARRAY,
BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem two-terminal dc lines to include
(ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem two-terminal dc lines
only.
TIES = 2
for subsystem tie two-terminal dc lines only.
TIES = 3
for both interior subsystem two-terminal dc
lines and tie two-terminal dc lines.
Integer FLAG
a flag indicating which subsystem two-terminal dc lines to include
(input; 1 by default).
FLAG = 1
for only in-service two-terminal dc lines.
FLAG = 2
for all two-terminal dc lines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the two-terminal dc line
quantities desired (input; no default allowed).
'DCNAME'
dc line name (12 characters).
'FROMNAME'
Rectifier bus name (12 characters).
'FROMEXNAME'
Rectifier bus extended bus name (18 charac-
ters).
'TONAME'
Inverter bus name (12 characters).
'TOEXNAME'
Inverter bus extended bus name (18 charac-
ters).
'METERNAME'
Metered bus name (12 characters).
'METEREXNAME'
Metered bus extended bus name (18 charac-
ters).
'NMETERNAME'
Non-metered bus name (12 characters).
'NMETEREXNAME'
Non-metered bus extended bus name (18
characters).
'IFRNAME'
Rectifier firing angle measuring bus name (12
characters).
'IFREXNAME'
Rectifier firing angle measuring bus extended
bus name (18 characters).
'IFINAME'
Inverter firing angle measuring bus name (12
characters).
'IFIEXNAME'
Inverter firing angle measuring bus extended
bus name (18 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM must
be as least as large as the value of BRNCHS returned by the GET_T-
WO_TERM_DC_LINE_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of CARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_TWO_TERM_DC_LINE_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid NSTR value
IERR = 6
DIM, and hence the size of CARRAY, is not
large enough
IERR = 7
Invalid STRING value

---

## A2TRMDCCOUNT

**Python syntax**: `ierr, brnchs = a2trmdccount(sid, ties, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the two-terminal dc line data family.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, brnchs = a2trmdccount(sid, ties, flag)
Fortran command syntax:
CALL GET_TWO_TERM_DC_LINE_COUNT(SID, TIES, FLAG, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem two-terminal dc lines to include
(ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem two-terminal dc lines
only.
TIES = 2
for subsystem tie two-terminal dc lines only.
TIES = 3
for both interior subsystem two-terminal dc
lines and tie two-terminal dc lines.
Integer FLAG
a flag indicating which subsystem two-terminal dc lines to include
(input; 1 by default).
FLAG = 1
for only in-service two-terminal dc lines.
FLAG = 2
for all two-terminal dc lines.
Integer BRNCHS
number of array entries required for the subsystem indicated by SID
that meet the editing criteria indicated by TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, BRNCHS returned
IERR = 1
Working case is empty; BRNCHS returned as 0
IERR = 2
Invalid SID value; BRNCHS returned as 0
IERR = 3
Invalid TIES value; BRNCHS returned as 0
IERR = 4
Invalid FLAG value; BRNCHS returned as 0

---

## A2TRMDCCPLX

**Python syntax**: `ierr, xarray = a2trmdccplx(sid, ties, flag, string)`

Use this API to return an array of complex values for subsystem two-terminal dc lines.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, xarray = a2trmdccplx(sid, ties, flag, string)
Fortran command syntax:
CALL GET_TWO_TERM_DC_LINE_COMPLEX(SID, TIES, FLAG, NSTR, STRING, DIM,
XARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem two-terminal dc lines to include
(ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem two-terminal dc lines
only.
TIES = 2
for subsystem tie two-terminal dc lines only.
TIES = 3
for both interior subsystem two-terminal dc
lines and tie two-terminal dc lines.
Integer FLAG
a flag indicating which subsystem two-terminal dc lines to include
(input; 1 by default).
FLAG = 1
for only in-service two-terminal dc lines.
FLAG = 2
for all two-terminal dc lines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the two-terminal dc line
quantities desired (input; no default allowed).
'PQAC_R'
Apparent ac power flow into the dc line at the
rectifier (in MW and Mvar)
'PQAC_I'
Apparent ac power flow into the dc line at the
inverter (in MW and Mvar)
'PQLOSS'
ac power losses (in MW and Mvar)
'O_PQAC_R'
Apparent ac power flow into the dc line at the
rectifier (units determined by power output
options)
'O_PQAC_I'
Apparent ac power flow into the dc line at the
inverter (units determined by power output
options)
'O_PQLOSS'
ac power losses (units determined by power
output options)
Integer DIM
number of elements in each column of the array XARRAY. DIM must
be as least as large as the value of BRNCHS returned by the GET_T-
WO_TERM_DC_LINE_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (input; no default allowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of XARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_TWO_TERM_DC_LINE_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid NSTR value
IERR = 6
DIM, and hence the size of XARRAY, is not
large enough
IERR = 7
Invalid STRING value

---

## A2TRMDCINT

**Python syntax**: `ierr, iarray = a2trmdcint(sid, ties, flag, string)`

Use this API to return an array of integer values for subsystem two-terminal dc lines.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, iarray = a2trmdcint(sid, ties, flag, string)
Fortran command syntax:
CALL GET_TWO_TERM_DC_LINE_INTEGER(SID, TIES, FLAG, NSTR, STRING, DIM,
IARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem two-terminal dc lines to include
(ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem two-terminal dc lines
only.
TIES = 2
for subsystem tie two-terminal dc lines only.
TIES = 3
for both interior subsystem two-terminal dc
lines and tie two-terminal dc lines.
Integer FLAG
a flag indicating which subsystem two-terminal dc lines to include
(input; 1 by default).
FLAG = 1
for only in-service two-terminal dc lines.
FLAG = 2
for all two-terminal dc lines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the two-terminal dc line
quantities desired (input; no default allowed).
'FROMNUMBER'
Rectifier bus number
'TONUMBER'
Inverter bus number
'METERNUMBER'
Metered end bus number
'NMETERNUMBER'
Non-metered end bus number
'IFRNUMBER'
Rectifier firing angle measuring bus number
'IFINUMBER'
Inverter extinction angle measuring bus num-
ber
'NDR'
Rectifier firing angle measuring node number
'NDI'
Inverter extinction angle measuring node
number
'MDC'
Control mode
'NBR'
Rectifier number of bridges in series
'NBI'
Inverter number of bridges in series
'ANSTT_R'
Rectifier angle limit code: -1 (at or below low
limit), 0 (in range), or 1 (at or above high lim-
it)
'ANSTT_I'
Inverter angle limit code: -1 (at or below low
limit), 0 (in range), or 1 (at or above high lim-
it)
'TPSTT_R'
Rectifier tap ratio limit code: -1 (at or below
low limit), 0 (in range), 1 (at or above high
limit) or -2 (locked)
'TPSTT_I'
Inverter tap ratio limit code: -1 (at or below
low limit), 0 (in range), 1 (at or above high
limit) or -2 (locked)
'CCCITMX'
Iteration limit for capacitor commutated con-
verter solution
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of BRNCHS returned by the GET_T-
WO_TERM_DC_LINE_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of IARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_TWO_TERM_DC_LINE_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid NSTR value
IERR = 6
DIM, and hence the size of IARRAY, is not
large enough
IERR = 7
Invalid STRING value

---

## A2TRMDCREAL

**Python syntax**: `ierr, rarray = a2trmdcreal(sid, ties, flag, string)`

Use this API to return an array of real values for subsystem two-terminal dc lines.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, rarray = a2trmdcreal(sid, ties, flag, string)
Fortran command syntax:
CALL GET_TWO_TERM_DC_LINE_REAL(SID, TIES, FLAG, NSTR, STRING, DIM, RARRAY,
BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem two-terminal dc lines to include
(ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem two-terminal dc lines
only.
TIES = 2
for subsystem tie two-terminal dc lines only.
TIES = 3
for both interior subsystem two-terminal dc
lines and tie two-terminal dc lines.
Integer FLAG
a flag indicating which subsystem two-terminal dc lines to include
(input; 1 by default).
FLAG = 1
for only in-service two-terminal dc lines.
FLAG = 2
for all two-terminal dc lines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the two-terminal dc line
quantities desired (input; no default allowed).
'DCCUR'
dc line current in amps
'RDC'
dc line resistance in ohms
'SETVAL'
Desired current (in amps) or power (in MW)
demand
'VSCHD'
Scheduled compounded dc voltage in kV
'VCMOD'
Mode switch dc voltage in kV
'RCOMP'
Compounding resistance in ohms
'DELTI'
Margin in pu of desired dc power or current
'DCVMIN'
Minimum compounded dc voltage in kV
'ACAMPS_R'
ac current in amps at the rectifier
'ACAMPS_I'
ac current in amps at the inverter
'PUCUR_R'
ac current in pu at the rectifier
'PUCUR_I'
ac current in pu at the inverter
'KVDC_R'
Rectifier dc voltage in kV
'KVDC_I'
Inverter dc voltage in kV
'ANGLE_R'
Rectifier converter angle in degrees
'ANGLE_I'
Inverter converter angle in degrees
'ANGMIN_R'
Rectifier minimum steady-state converter an-
gle in degrees
'ANGMIN_I'
Inverter minimum steady-state converter an-
gle in degrees
'ANGMAX_R'
Rectifier nominal maximum converter angle
in degrees
'ANGMAX_I'
Inverter nominal maximum converter angle
in degrees
'RC_R'
Rectifier commutating transformer resistance
per bridge in ohms
'RC_I'
Inverter commutating transformer resistance
per bridge in ohms
'XC_R'
Rectifier commutating transformer reactance
per bridge in ohms
'XC_I'
Inverter commutating transformer reactance
per bridge in ohms
'EBASE_R'
Rectifier primary base ac voltage in kV
'EBASE_I'
Inverter primary base ac voltage in kV
'TR_R'
Rectifier transformer ratio in pu
'TR_I'
Inverter transformer ratio in pu
'TAP_R'
Rectifier tap setting in pu
'TAP_I'
Inverter tap setting in pu
'TPMX_R'
Rectifier maximum tap setting in pu
'TPMX_I'
Inverter maximum tap setting in pu
'TPMN_R'
Rectifier minimum tap setting in pu
'TPMN_I'
Inverter minimum tap setting in pu
'STP_R'
Rectifier tap step in pu
'STP_I'
Inverter tap step in pu
'XCAP_R'
Rectifier commutating capacitor reactance
magnitude per bridge in pu
'XCAP_I'
Inverter commutating capacitor reactance
magnitude per bridge in pu
'CCCACC'
Acceleration factor for capacitor commutated
converter solution
'PAC_R'
Apparent active power flow into the dc line at
the rectifier in MW
'PAC_I'
Apparent active power flow into the dc line at
the inverter in MW
'QAC_R'
Apparent reactive power flow into the dc line
at the rectifier in Mvar
'QAC_I'
Apparent reactive power flow into the dc line
at the inverter in Mvar
'MVA_R'
Apparent ac power flow into the dc line at the
rectifierin MVA
'MVA_I'
Apparent ac power flow into the dc line at the
inverter in MVA
'PLOSS'
Active power losses in MW
'QLOSS'
Reactive power losses in Mvar
'O_PAC_R'
Apparent active power flow into the dc line at
the rectifier (units determined by power out-
put options)
'O_PAC_I'
Apparent active power flow into the dc line at
the inverter (units determined by power out-
put options)
'O_QAC_R'
Apparent reactive power flow into the dc line
at the rectifier (units determined by power
output options)
'O_QAC_I'
Apparent reactive power flow into the dc line
at the inverter (units determined by power
output options)
'O_MVA_R'
Apparent ac power flow into the dc line at the
rectifier (units determined by power output
options)
'O_MVA_I'
Apparent ac power flow into the dc line at the
inverter (units determined by power output
options)
'O_PLOSS'
Active power losses (units determined by
power output options)
'O_QLOSS'
Reactive power losses (units determined by
power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM must
be as least as large as the value of BRNCHS returned by the GET_T-
WO_TERM_DC_LINE_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of RARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_TWO_TERM_DC_LINE_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid NSTR value
IERR = 6
DIM, and hence the size of RARRAY, is not
large enough
IERR = 7
Invalid STRING value

---

## A2TRMDCTYPES

**Python syntax**: `ierr, types = a2trmdctypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the two-terminal dc
line data family (a2TrmDcInt, a2TrmDcReal, a2TrmDcCplx and a2TrmDcChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = a2trmdctypes(string)
Fortran command syntax:
CALL GET_TWO_TERM_DC_LINE_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the two-terminal dc line data family (input; no default al-
lowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING
value for any of the data retrieval routines in
the two-terminal dc line data family (1 < n <
NSTR)
IERR = 99
Invalid NSTR value

---

## A2TRMDCCONVCHAR

**Python syntax**: `ierr, carray = a2trmdcconvchar(sid, ties, flag, entry, string)`

13.17. Two-Terminal dc Line Converter Data
The two-terminal dc line converter data family of subsystem data retrieval APIs returns arrays of data for two-
terminal dc line converters in a specified subsystem.
One of the input items to each API allows the user to elect to retrieve data either for all subsystem two-
terminal dc line converters, for subsystem two-terminal dc line converters of two-terminal dc lines that are
tie branches, or for both subsystem and tie two-terminal dc line converters. Another input item allows the
user to elect to retrieve data for all such two-terminal dc line converters, or to restrict the array entries to
data for in-service two-terminal dc lines.
Data for subsystem converter buses is returned from all APIs in the two-terminal dc line converter data family
in the same order. One of the input items to each API allows the user to elect that converter buses be ordered
either in dc line name order with all converter buses of each two-terminal dc line grouped together, or in
numerical or alphabetical order by converter bus, according to the bus output option setting in effect at the
time the API is referenced.
13.17.1. A2TRMDCCONVCHAR
Use this API to return an array of character values for subsystem two-terminal dc line converters.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, carray = a2trmdcconvchar(sid, ties, flag, entry, string)
Fortran command syntax:
CALL GET_TWO_TERM_DC_CONV_CHAR(SID, TIES, FLAG, ENTRY, NSTR, STRING, DIM,
CARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem converter buses of two-terminal dc
lines to include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem two-termi-
nal dc lines only.
TIES = 2
for the subsystem bus end of tie two-terminal
dc lines only.
TIES = 3
for the non-subsystem bus end of tie two-ter-
minal dc lines only.
TIES = 4
for each end of tie two-terminal dc lines only.
TIES = 5
for each end of interior subsystem two-termi-
nal dc lines and the subsystem bus end of tie
two-terminal dc lines.
TIES = 6
for each end of interior subsystem two-termi-
nal dc lines and tie two-terminal dc lines.
Integer FLAG
a flag indicating which subsystem two-terminal dc line converters to
include (input; 1 by default).
FLAG = 1
for only in-service two-terminal dc lines.
FLAG = 2
for all two-terminal dc lines.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for converter bus order.
ENTRY = 2
for dc line name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the two-terminal dc line con-
verter quantities desired (input; no default allowed).
'DCNAME'
dc line name (12 characters).
'FROMNAME'
From bus name (12 characters).
'FROMEXNAME'
From bus extended bus name (18 characters).
'TONAME'
To bus name (12 characters).
'TOEXNAME'
To bus extended bus name (18 characters).
'METERNAME'
Metered bus name (12 characters).
'METEREXNAME'
Metered bus extended bus name (18 charac-
ters).
'NMETERNAME'
Non-metered bus name (12 characters).
'NMETEREXNAME'
Non-metered bus extended bus name (18
characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM must
be as least as large as the value of BUSES returned by the GET_T-
WO_TERM_DC_CONV_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of CARRAY that are set by this
API. BUSES is identical to the value of BUSES returned by the GET_T-
WO_TERM_DC_CONV_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (output).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid ENTRY value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of CARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## A2TRMDCCONVCOUNT

**Python syntax**: `ierr, buses = a2trmdcconvcount(sid, ties, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the two-terminal dc line converter data family.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, buses = a2trmdcconvcount(sid, ties, flag)
Fortran command syntax:
CALL GET_TWO_TERM_DC_CONV_COUNT(SID, TIES, FLAG, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem converter buses of two-terminal dc
lines to include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem two-termi-
nal dc lines only.
TIES = 2
for the subsystem bus end of tie two-terminal
dc lines only.
TIES = 3
for the non-subsystem bus end of tie two-ter-
minal dc lines only.
TIES = 4
for each end of tie two-terminal dc lines only.
TIES = 5
for each end of interior subsystem two-termi-
nal dc lines and the subsystem bus end of tie
two-terminal dc lines.
TIES = 6
for each end of interior subsystem two-termi-
nal dc lines and tie two-terminal dc lines.
Integer FLAG
a flag indicating which subsystem two-terminal dc line converters to
include (input; 1 by default).
FLAG = 1
for only in-service two-terminal dc lines.
FLAG = 2
for all two-terminal dc lines.
Integer BUSES
number of array entries required for the subsystem indicated by SID
that meet the editing criteria indicated by TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, BUSES returned
IERR = 1
Working case is empty; BUSES returned as 0
IERR = 2
Invalid SID value; BUSES returned as 0
IERR = 3
Invalid TIES value; BUSES returned as 0
IERR = 4
Invalid FLAG value; BUSES returned as 0

---

## A2TRMDCCONVCPLX

**Python syntax**: `ierr, xarray = a2trmdcconvcplx(sid, ties, flag, entry, string)`

Use this API to return an array of complex values for subsystem two-terminal dc line converters.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, xarray = a2trmdcconvcplx(sid, ties, flag, entry, string)
Fortran command syntax:
CALL GET_TWO_TERM_DC_CONV_COMPLEX(SID, TIES, FLAG, ENTRY, NSTR, STRING,
DIM, XARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem converter buses of two-terminal dc
lines to include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem two-termi-
nal dc lines only.
TIES = 2
for the subsystem bus end of tie two-terminal
dc lines only.
TIES = 3
for the non-subsystem bus end of tie two-ter-
minal dc lines only.
TIES = 4
for each end of tie two-terminal dc lines only.
TIES = 5
for each end of interior subsystem two-termi-
nal dc lines and the subsystem bus end of tie
two-terminal dc lines.
TIES = 6
for each end of interior subsystem two-termi-
nal dc lines and tie two-terminal dc lines.
Integer FLAG
a flag indicating which subsystem two-terminal dc line converters to
include (input; 1 by default).
FLAG = 1
for only in-service two-terminal dc lines.
FLAG = 2
for all two-terminal dc lines.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for converter bus order.
ENTRY = 2
for dc line name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the two-terminal dc line con-
verter quantities desired (input; no default allowed).
'PQAC'
Apparent ac power flow into the dc line at the
from bus (in MW and Mvar)
'PQLOSS'
ac power losses (in MW and Mvar)
'O_PQAC'
Apparent ac power flow into the dc line at the
from bus (units determined by power output
options)
'O_PQLOSS'
ac power losses (units determined by power
output options)
Integer DIM
number of elements in each column of the array XARRAY. DIM must
be as least as large as the value of BUSES returned by the GET_T-
WO_TERM_DC_CONV_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of XARRAY that are set by this
API. BUSES is identical to the value of BUSES returned by the GET_T-
WO_TERM_DC_CONV_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (output).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid ENTRY value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of XARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## A2TRMDCCONVINT

**Python syntax**: `ierr, iarray = a2trmdcconvint(sid, ties, flag, entry, string)`

Use this API to return an array of integer values for subsystem two-terminal dc line converters.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, iarray = a2trmdcconvint(sid, ties, flag, entry, string)
Fortran command syntax:
CALL GET_TWO_TERM_DC_CONV_INTEGER(SID, TIES, FLAG, ENTRY, NSTR, STRING,
DIM, IARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem converter buses of two-terminal dc
lines to include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem two-termi-
nal dc lines only.
TIES = 2
for the subsystem bus end of tie two-terminal
dc lines only.
TIES = 3
for the non-subsystem bus end of tie two-ter-
minal dc lines only.
TIES = 4
for each end of tie two-terminal dc lines only.
TIES = 5
for each end of interior subsystem two-termi-
nal dc lines and the subsystem bus end of tie
two-terminal dc lines.
TIES = 6
for each end of interior subsystem two-termi-
nal dc lines and tie two-terminal dc lines.
Integer FLAG
a flag indicating which subsystem two-terminal dc line converters to
include (input; 1 by default).
FLAG = 1
for only in-service two-terminal dc lines.
FLAG = 2
for all two-terminal dc lines.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for converter bus order.
ENTRY = 2
for dc line name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the two-terminal dc line con-
verter quantities desired (input; no default allowed).
'FROMNUMBER'
From bus number
'TONUMBER'
To bus number
'METERNUMBER'
Metered end bus number
'NMETERNUMBER'
Non-metered end bus number
'CONVERTERTYP'
1 if from bus is the rectifier 2 if the inverter
'MDC'
Control mode
'ANSTT'
From bus converter angle limit code: -1 (at
or below low limit), 0 (in range), or 1 (at or
above high limit)
'TPSTT'
From bus converter tap ratio limit code: -1
(at or below low limit), 0 (in range), 1 (at or
above high limit) or -2 (locked)
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of BUSES returned by the GET_T-
WO_TERM_DC_CONV_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of IARRAY that are set by this
API. BUSES is identical to the value of BUSES returned by the GET_T-
WO_TERM_DC_CONV_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (output).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid ENTRY value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of IARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## A2TRMDCCONVREAL

**Python syntax**: `ierr, rarray = a2trmdcconvreal(sid, ties, flag, entry, string)`

Use this API to return an array of real values for subsystem two-terminal dc line converters.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, rarray = a2trmdcconvreal(sid, ties, flag, entry, string)
Fortran command syntax:
CALL GET_TWO_TERM_DC_CONV_REAL(SID, TIES, FLAG, ENTRY, NSTR, STRING, DIM,
RARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem converter buses of two-terminal dc
lines to include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem two-termi-
nal dc lines only.
TIES = 2
for the subsystem bus end of tie two-terminal
dc lines only.
TIES = 3
for the non-subsystem bus end of tie two-ter-
minal dc lines only.
TIES = 4
for each end of tie two-terminal dc lines only.
TIES = 5
for each end of interior subsystem two-termi-
nal dc lines and the subsystem bus end of tie
two-terminal dc lines.
TIES = 6
for each end of interior subsystem two-termi-
nal dc lines and tie two-terminal dc lines.
Integer FLAG
a flag indicating which subsystem two-terminal dc line converters to
include (input; 1 by default).
FLAG = 1
for only in-service two-terminal dc lines.
FLAG = 2
for all two-terminal dc lines.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for converter bus order.
ENTRY = 2
for dc line name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the two-terminal dc line con-
verter quantities desired (input; no default allowed).
'DCCUR'
dc line current in amps
'ACAMPS'
ac current in amps at the from bus
'PUCUR'
ac current in pu at the from bus
'KVDC'
From bus dc voltage in kV
'ANGLE'
From bus converter angle in degrees
'TAP'
From bus tap setting in pu
'PAC'
Apparent active power flow into the dc line at
the from bus
'QAC'
Apparent reactive power flow into the dc line
at the from bus
'MVA'
Apparent ac power flow into the dc line at the
from bus
'PLOSS'
Active power losses
'QLOSS'
Reactive power losses
'O_PAC'
Apparent active power flow into the dc line at
the from bus (units determined by power out-
put options)
'O_QAC'
Apparent reactive power flow into the dc line
at the from bus (units determined by power
output options)
'O_MVA'
Apparent ac power flow into the dc line at the
from bus (units determined by power output
options)
'O_PLOSS'
Active power losses (units determined by
power output options)
'O_QLOSS'
Reactive power losses (units determined by
power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM must
be as least as large as the value of BUSES returned by the GET_T-
WO_TERM_DC_CONV_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of RARRAY that are set by this
API. BUSES is identical to the value of BUSES returned by the GET_T-
WO_TERM_DC_CONV_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (output).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid ENTRY value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of RARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## A2TRMDCCONVTYPES

**Python syntax**: `ierr, types = a2trmdcconvtypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of
specified STRING values that are valid input values to any of the data retrieval routines of the two-termi-
nal dc line converter data family (a2TrmDcConvInt, a2TrmDcConvReal, a2TrmDcConvCplx and a2TrmDc-
ConvChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = a2trmdcconvtypes(string)
Fortran command syntax:
CALL GET_TWO_TERM_DC_CONV_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the two-terminal dc line converter data family (input; no
default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
two-terminal dc line converter data family (1
< n < NSTR)
IERR = 99
Invalid NSTR value

---

## AMULTITRMDCCHAR

**Python syntax**: `ierr, carray = amultitrmdcchar(sid, ties, flag, string)`

13.18. Multi-Terminal dc Line Data
The multi-terminal dc line data family of subsystem data retrieval APIs returns arrays of data for multi-terminal
dc lines in a specified subsystem.
One of the input items to each API allows the user to elect to retrieve data for either all subsystem multi-ter-
minal dc lines, for subsystem multi-terminal dc lines that are tie branches, or for both subsystem and tie
multi-terminal dc lines. Another input item allows the user to elect to retrieve data for all such multi-terminal
dc lines, or to restrict the array entries to data for in-service multi-terminal dc lines.
Data for subsystem multi-terminal dc lines is returned from all APIs in the multi-terminal dc line data family
in dc line name alphabetical order.
13.18.1. AMULTITRMDCCHAR
Use this API to return an array of character values for subsystem multi-terminal dc lines.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, carray = amultitrmdcchar(sid, ties, flag, string)
Fortran command syntax:
CALL GET_MULTI_TERM_DC_LINE_CHAR(SID, TIES, FLAG, NSTR, STRING, DIM,
CARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem multi-terminal dc lines to include
(ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem multi-terminal dc lines
only.
TIES = 2
for subsystem tie multi-terminal dc lines only.
TIES = 3
for both interior subsystem multi-terminal dc
lines and tie multi-terminal dc lines.
Integer FLAG
a flag indicating which subsystem multi-terminal dc lines to include
(input; 1 by default).
FLAG = 1
for only in-service multi-terminal dc lines.
FLAG = 2
for all multi-terminal dc lines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the multi-terminal dc line
quantities desired (input; no default allowed).
'DCNAME'
dc line name (12 characters).
'VCNPOSNAME'
Positive pole voltage controlling converter
bus name (12 characters).
'VCNPOSEXNAME'
Positive pole voltage controlling converter
bus extended bus name (18 characters).
'VCNNEGNAME'
Negative pole voltage controlling converter
bus name (12 characters).
'VCNNEGEXNAME'
Negative pole voltage controlling converter
bus extended bus name (18 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_MULTI_TERM_DC_LINE_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (input; no default al-
lowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of CARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_MULTI_TERM_DC_LINE_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid NSTR value
IERR = 6
DIM, and hence the size of CARRAY, is not
large enough
IERR = 7
Invalid STRING value

---

## AMULTITRMDCCOUNT

**Python syntax**: `ierr, brnchs = amultitrmdccount(sid, ties, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the multi-terminal dc line data family.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, brnchs = amultitrmdccount(sid, ties, flag)
Fortran command syntax:
CALL GET_MULTI_TERM_DC_LINE_COUNT(SID, TIES, FLAG, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem multi-terminal dc lines to include
(ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem multi-terminal dc lines
only.
TIES = 2
for subsystem tie multi-terminal dc lines only.
TIES = 3
for both interior subsystem multi-terminal dc
lines and tie multi-terminal dc lines.
Integer FLAG
a flag indicating which subsystem multi-terminal dc lines to include
(input; 1 by default).
FLAG = 1
for only in-service multi-terminal dc lines.
FLAG = 2
for all multi-terminal dc lines.
Integer BRNCHS
number of array entries required for the subsystem indicated by SID
that meet the editing criteria indicated by TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, BRNCHS returned
IERR = 1
Working case is empty; BRNCHS returned as 0
IERR = 2
Invalid SID value; BRNCHS returned as 0
IERR = 3
Invalid TIES value; BRNCHS returned as 0
IERR = 4
Invalid FLAG value; BRNCHS returned as 0

---

## AMULTITRMDCCPLX

**Python syntax**: `ierr, xarray = amultitrmdccplx(sid, ties, flag, string)`

Use this API to return an array of complex values for subsystem multi-terminal dc lines.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, xarray = amultitrmdccplx(sid, ties, flag, string)
Fortran command syntax:
CALL GET_MULTI_TERM_DC_LINE_COMPLEX(SID, TIES, FLAG, NSTR, STRING, DIM,
XARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem multi-terminal dc lines to include
(ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem multi-terminal dc lines
only.
TIES = 2
for subsystem tie multi-terminal dc lines only.
TIES = 3
for both interior subsystem multi-terminal dc
lines and tie multi-terminal dc lines.
Integer FLAG
a flag indicating which subsystem multi-terminal dc lines to include
(input; 1 by default).
FLAG = 1
for only in-service multi-terminal dc lines.
FLAG = 2
for all multi-terminal dc lines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the multi-terminal dc line
quantities desired (input; no default allowed).
'PQLOSS'
ac power losses (in MW and Mvar)
'O_PQLOSS'
ac power losses (units determined by power
output options)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_MULTI_TERM_DC_LINE_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (input; no default al-
lowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of XARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_MULTI_TERM_DC_LINE_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid NSTR value
IERR = 6
DIM, and hence the size of XARRAY, is not
large enough
IERR = 7
Invalid STRING value

---

## AMULTITRMDCINT

**Python syntax**: `ierr, iarray = amultitrmdcint(sid, ties, flag, string)`

Use this API to return an array of integer values for subsystem multi-terminal dc lines.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, iarray = amultitrmdcint(sid, ties, flag, string)
Fortran command syntax:
CALL GET_MULTI_TERM_DC_LINE_INTEGER(SID, TIES, FLAG, NSTR, STRING, DIM,
IARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem multi-terminal dc lines to include
(ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem multi-terminal dc lines
only.
TIES = 2
for subsystem tie multi-terminal dc lines only.
TIES = 3
for both interior subsystem multi-terminal dc
lines and tie multi-terminal dc lines.
Integer FLAG
a flag indicating which subsystem multi-terminal dc lines to include
(input; 1 by default).
FLAG = 1
for only in-service multi-terminal dc lines.
FLAG = 2
for all multi-terminal dc lines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the multi-terminal dc line
quantities desired (input; no default allowed).
'CONVERTERS'
Number of converters
'DCBUSES'
Number of dc buses
'DCLINKS'
Number of dc links
'VCNPOSNUMBER'
Positive pole voltage controlling converter
bus number
'VCNNEGNUMBER'
Negative pole voltage controlling converter
bus number
'MDC'
Control mode
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_MULTI_TERM_DC_LINE_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (input; no default al-
lowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of IARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_MULTI_TERM_DC_LINE_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid NSTR value
IERR = 6
DIM, and hence the size of IARRAY, is not
large enough
IERR = 7
Invalid STRING value

---

## AMULTITRMDCREAL

**Python syntax**: `ierr, rarray = amultitrmdcreal(sid, ties, flag, string)`

Use this API to return an array of real values for subsystem multi-terminal dc lines.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, rarray = amultitrmdcreal(sid, ties, flag, string)
Fortran command syntax:
CALL GET_MULTI_TERM_DC_LINE_REAL(SID, TIES, FLAG, NSTR, STRING, DIM,
RARRAY, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem multi-terminal dc lines to include
(ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem multi-terminal dc lines
only.
TIES = 2
for subsystem tie multi-terminal dc lines only.
TIES = 3
for both interior subsystem multi-terminal dc
lines and tie multi-terminal dc lines.
Integer FLAG
a flag indicating which subsystem multi-terminal dc lines to include
(input; 1 by default).
FLAG = 1
for only in-service multi-terminal dc lines.
FLAG = 2
for all multi-terminal dc lines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the multi-terminal dc line
quantities desired (input; no default allowed).
'VCMOD'
Mode switch dc voltage, in kV
'PLOSS'
Active power losses, in MW
'QLOSS'
Reactive power losses, in Mvar
'O_PLOSS'
Active power losses (units determined by
power output options)
'O_QLOSS'
Reactive power losses (units determined by
power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_MULTI_TERM_DC_LINE_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (input; no default al-
lowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of RARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_MULTI_TERM_DC_LINE_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid NSTR value
IERR = 6
DIM, and hence the size of RARRAY, is not
large enough
IERR = 7
Invalid STRING value

---

## AMULTITRMDCTYPES

**Python syntax**: `ierr, types = amultitrmdctypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the multi-terminal dc
line data family (aMultiTrmDcInt, aMultiTrmDcReal, aMultiTrmDcCplx and aMultiTrmDcChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = amultitrmdctypes(string)
Fortran command syntax:
CALL GET_MULTI_TERM_DC_LINE_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the multi-terminal dc line data family (input; no default
allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING
value for any of the data retrieval routines in
the multi-terminal dc line data family (1 < n <
NSTR)
IERR = 99
Invalid NSTR value

---

## AMULTITRMDCCONVCHAR

**Python syntax**: `ierr, carray = amultitrmdcconvchar(sid, ties, flag, entry, string)`

13.19. Multi-Terminal dc Line Converter Data
The multi-terminal dc line converter data family of subsystem data retrieval APIs returns arrays of data for
multi-terminal dc line converters in a specified subsystem.
One of the input items to each API allows the user to elect to retrieve data either for all subsystem multi-ter-
minal dc line converters, for subsystem multi-terminal dc line converters of multi-terminal dc lines that are
tie branches, or for both subsystem and tie multi-terminal dc line converters. Another input item allows the
user to elect to retrieve data for all such multi-terminal dc line converters, or to restrict the array entries to
data for in-service multi-terminal dc lines.
Data for subsystem converter buses is returned from all APIs in the multi-terminal dc line converter data
family in the same order. One of the input items to each API allows the user to elect that converter buses be
ordered either in dc line name order with all converter buses of each multi-terminal dc line grouped together,
or in numerical or alphabetical order by converter bus, according to the bus output option setting in effect
at the time the API is referenced.
13.19.1. AMULTITRMDCCONVCHAR
Use this API to return an array of character values for subsystem multi-terminal dc line converters.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, carray = amultitrmdcconvchar(sid, ties, flag, entry, string)
Fortran command syntax:
CALL GET_MULTI_TERM_DC_CONV_CHAR(SID, TIES, FLAG, ENTRY, NSTR, STRING,
DIM, CARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem converter buses of multi-terminal
dc lines to include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem multi-ter-
minal dc lines only.
TIES = 2
for the subsystem bus ends of tie multi-termi-
nal dc lines only.
TIES = 3
for the non-subsystem bus ends of tie mul-
ti-terminal dc lines only.
TIES = 4
for each end of tie multi-terminal dc lines on-
ly.
TIES = 5
for each end of interior subsystem multi-ter-
minal dc lines and the subsystem bus ends of
tie multi-terminal dc lines.
TIES = 6
for each end of interior subsystem multi-ter-
minal dc lines and tie multi-terminal dc lines.
Integer FLAG
a flag indicating which subsystem multi-terminal dc line converters
to include (input; 1 by default).
FLAG = 1
for only in-service multi-terminal dc lines.
FLAG = 2
for all multi-terminal dc lines.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for converter bus order.
ENTRY = 2
for dc line name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the multi-terminal dc line
converter quantities desired (input; no default allowed).
'DCNAME'
dc line name (12 characters).
'NAME'
Converter bus name (12 characters).
'EXNAME'
Converter bus extended bus name (18 char-
acters).
'DCBUSNAME'
Name of the dc bus connected to this con-
verter bus (12 characters).
'DCBUS2NAME'
Name of the optional second dc bus connect-
ed to this converter bus (12 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_MULTI_TERM_DC_CONV_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (input; no default al-
lowed).
Integer BUSES
number of elements in each column of CARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_MULTI_TERM_DC_CONV_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (output).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid ENTRY value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of CARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AMULTITRMDCCONVCOUNT

**Python syntax**: `ierr, buses = amultitrmdcconvcount(sid, ties, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the multi-terminal dc line converter data family.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, buses = amultitrmdcconvcount(sid, ties, flag)
Fortran command syntax:
CALL GET_MULTI_TERM_DC_CONV_COUNT(SID, TIES, FLAG, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem converter buses of multi-terminal
dc lines to include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem multi-ter-
minal dc lines only.
TIES = 2
for the subsystem bus ends of tie multi-termi-
nal dc lines only.
TIES = 3
for the non-subsystem bus ends of tie mul-
ti-terminal dc lines only.
TIES = 4
for each end of tie multi-terminal dc lines on-
ly.
TIES = 5
for each end of interior subsystem multi-ter-
minal dc lines and the subsystem bus ends of
tie multi-terminal dc lines.
TIES = 6
for each end of interior subsystem multi-ter-
minal dc lines and tie multi-terminal dc lines.
Integer FLAG
a flag indicating which subsystem multi-terminal dc line converters
to include (input; 1 by default).
FLAG = 1
for only in-service multi-terminal dc lines.
FLAG = 2
for all multi-terminal dc lines.
Integer BUSES
number of array entries required for the subsystem indicated by SID
that meet the editing criteria indicated by TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, BUSES returned
IERR = 1
Working case is empty; BUSES returned as 0
IERR = 2
Invalid SID value; BUSES returned as 0
IERR = 3
Invalid TIES value; BUSES returned as 0
IERR = 4
Invalid FLAG value; BUSES returned as 0

---

## AMULTITRMDCCONVCPLX

**Python syntax**: `ierr, xarray = amultitrmdcconvcplx(sid, ties, flag, entry, string)`

Use this API to return an array of complex values for subsystem multi-terminal dc line converters.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, xarray = amultitrmdcconvcplx(sid, ties, flag, entry, string)
Fortran command syntax:
CALL GET_MULTI_TERM_DC_CONV_COMPLEX(SID, TIES, FLAG, ENTRY, NSTR, STRING,
DIM, XARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem converter buses of multi-terminal
dc lines to include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem multi-ter-
minal dc lines only.
TIES = 2
for the subsystem bus ends of tie multi-termi-
nal dc lines only.
TIES = 3
for the non-subsystem bus ends of tie mul-
ti-terminal dc lines only.
TIES = 4
for each end of tie multi-terminal dc lines on-
ly.
TIES = 5
for each end of interior subsystem multi-ter-
minal dc lines and the subsystem bus ends of
tie multi-terminal dc lines.
TIES = 6
for each end of interior subsystem multi-ter-
minal dc lines and tie multi-terminal dc lines.
Integer FLAG
a flag indicating which subsystem multi-terminal dc line converters
to include (input; 1 by default).
FLAG = 1
for only in-service multi-terminal dc lines.
FLAG = 2
for all multi-terminal dc lines.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for converter bus order.
ENTRY = 2
for dc line name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the multi-terminal dc line
converter quantities desired (input; no default allowed).
'PQAC'
Apparent ac power flow into the dc line at the
from bus (in MW and Mvar)
'PQLOSS'
Total dc line ac power losses (in MW and
Mvar)
'O_PQAC'
Apparent ac power flow into the dc line at the
from bus (units determined by power output
options)
'O_PQLOSS'
Total dc line ac power losses (units deter-
mined by power output options)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_MULTI_TERM_DC_CONV_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (input; no default al-
lowed).
Integer BUSES
number of elements in each column of XARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_MULTI_TERM_DC_CONV_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (output).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid ENTRY value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of XARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AMULTITRMDCCONVINT

**Python syntax**: `ierr, iarray = amultitrmdcconvint(sid, ties, flag, entry, string)`

Use this API to return an array of integer values for subsystem multi-terminal dc line converters.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, iarray = amultitrmdcconvint(sid, ties, flag, entry, string)
Fortran command syntax:
CALL GET_MULTI_TERM_DC_CONV_INTEGER(SID, TIES, FLAG, ENTRY, NSTR, STRING,
DIM, IARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem converter buses of multi-terminal
dc lines to include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem multi-ter-
minal dc lines only.
TIES = 2
for the subsystem bus ends of tie multi-termi-
nal dc lines only.
TIES = 3
for the non-subsystem bus ends of tie mul-
ti-terminal dc lines only.
TIES = 4
for each end of tie multi-terminal dc lines on-
ly.
TIES = 5
for each end of interior subsystem multi-ter-
minal dc lines and the subsystem bus ends of
tie multi-terminal dc lines.
TIES = 6
for each end of interior subsystem multi-ter-
minal dc lines and tie multi-terminal dc lines.
Integer FLAG
a flag indicating which subsystem multi-terminal dc line converters
to include (input; 1 by default).
FLAG = 1
for only in-service multi-terminal dc lines.
FLAG = 2
for all multi-terminal dc lines.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for converter bus order.
ENTRY = 2
for dc line name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the multi-terminal dc line
converter quantities desired (input; no default allowed).
'NUMBER'
Converter bus number
'CONVERTERTYP'
1 for a voltage controlling converter, 3 for a
rectifier, 4 for an inverter
'POLE'
1 for a positive pole converter, -1 for a nega-
tive pole converter
'DCBUSNUMBER'
Number of the dc bus connected to this con-
verter bus
'DCBUS2NUMBER'
Number of the optional second dc bus con-
nected to this converter bus
'NBRIDGES'
Number of bridges in series
'ANSTT'
Converter angle limit code: -1 (at or below
low limit), 0 (in range), or 1 (at or above high
limit)
'TPSTT'
Converter tap ratio limit code: -1 (at or below
low limit), 0 (in range), 1 (at or above high
limit), or -2 (locked)
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_MULTI_TERM_DC_CONV_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (input; no default al-
lowed).
Integer BUSES
number of elements in each column of IARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_MULTI_TERM_DC_CONV_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (output).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid ENTRY value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of IARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AMULTITRMDCCONVREAL

**Python syntax**: `ierr, rarray = amultitrmdcconvreal(sid, ties, flag, entry, string)`

Use this API to return an array of real values for subsystem multi-terminal dc line converters.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, rarray = amultitrmdcconvreal(sid, ties, flag, entry, string)
Fortran command syntax:
CALL GET_MULTI_TERM_DC_CONV_REAL(SID, TIES, FLAG, ENTRY, NSTR, STRING,
DIM, RARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem converter buses of multi-terminal
dc lines to include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem multi-ter-
minal dc lines only.
TIES = 2
for the subsystem bus ends of tie multi-termi-
nal dc lines only.
TIES = 3
for the non-subsystem bus ends of tie mul-
ti-terminal dc lines only.
TIES = 4
for each end of tie multi-terminal dc lines on-
ly.
TIES = 5
for each end of interior subsystem multi-ter-
minal dc lines and the subsystem bus ends of
tie multi-terminal dc lines.
TIES = 6
for each end of interior subsystem multi-ter-
minal dc lines and tie multi-terminal dc lines.
Integer FLAG
a flag indicating which subsystem multi-terminal dc line converters
to include (input; 1 by default).
FLAG = 1
for only in-service multi-terminal dc lines.
FLAG = 2
for all multi-terminal dc lines.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for converter bus order.
ENTRY = 2
for dc line name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the multi-terminal dc line
converter quantities desired (input; no default allowed).
'DCCUR'
Converter dc current in amps
'SETVAL'
Voltage (kV) current (amps) or power (MW)
setpoint
'ACAMPS'
ac current in amps at the converter bus
'PUCUR'
ac current in pu at the converter bus
'KVDC'
Converter bus dc voltage in kV
'ANGLE'
Converter angle in degrees
'ANGMIN'
Minimum steady-state converter angle in de-
grees
'ANGMAX'
Nominal maximum converter angle in de-
grees
'TAP'
Converter bus tap setting in pu
'TPMX'
Maximum tap setting in pu
'TPMN'
Minimum tap setting in pu
'STP'
Tap step in pu
'TR'
Transformer ratio in pu
'RC'
Commutating transformer resistance per
bridge in ohms
'XC'
Commutating transformer reactance per
bridge in ohms
'EBASE'
Primary base ac voltage in kV
'DELTI'
Rectifier margin in pu of desired dc power or
current
'DCPF'
Converter participation factor
'PAC'
Apparent active power flow into the dc line at
the converter bus in MW
'QAC'
Apparent reactive power flow into the dc line
at the converter bus in Mvar
'MVA'
Apparent ac power flow into the dc line at the
converter bus in MVA
'PLOSS'
Total dc line active power losses in MW
'QLOSS'
Total dc line reactive power losses in Mvar
'O_PAC'
Apparent active power flow into the dc line at
the converter bus (units determined by power
output options)
'O_QAC'
Apparent reactive power flow into the dc line
at the converter bus (units determined by
power output options)
'O_MVA'
Apparent ac power flow into the dc line at the
converter bus (units determined by power
output options)
'O_PLOSS'
Total dc line active power losses (units deter-
mined by power output options)
'O_QLOSS'
Total dc line reactive power losses (units de-
termined by power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_MULTI_TERM_DC_CONV_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (input; no default al-
lowed).
Integer BUSES
number of elements in each column of RARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_MULTI_TERM_DC_CONV_COUNT API when it is called with the
same values specified for SID, TIES and FLAG (output).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid ENTRY value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of RARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AMULTITRMDCCONVTYPES

**Python syntax**: `ierr, types = amultitrmdcconvtypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the two-terminal dc
line converter data family (aMultiTrmDcConvInt, aMultiTrmDcConvReal, aMultiTrmDcConvCplx and aMulti-
TrmDcConvChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = amultitrmdcconvtypes(string)
Fortran command syntax:
CALL GET_MULTI_TERM_DC_CONV_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the two-terminal dc line converter data family (input; no
default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
two-terminal dc line converter data family (1
< n < NSTR)
IERR = 99
Invalid NSTR value

---

## AVSCDCCHAR

**Python syntax**: `ierr, carray = avscdcchar(sid, ties, flag, string)`

13.20. VSC dc Line Data
The VSC dc line data family of subsystem data retrieval APIs returns arrays of data for VSC dc lines in a specified
subsystem.
VSC dc lines, for subsystem VSC dc lines that are tie branches, or for both subsystem and tie VSC dc lines.
Another input item allows the user to elect to retrieve data for all such VSC dc lines, to restrict the array entries
to data for in-service VSC dc lines with one or both converters in-service, or to restrict the array entries to
data for in-service VSC dc lines with both converters in-service.
Data for subsystem VSC dc lines is returned from all APIs in the VSC dc line data family in dc line name
alphabetical order.
13.20.1. AVSCDCCHAR
Use this API to return an array of character values for subsystem VSC dc lines.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, carray = avscdcchar(sid, ties, flag, string)
Fortran command syntax:
CALL GET_VSC_DC_LINE_CHAR(SID, TIES, FLAG, NSTR, STRING, DIM, CARRAY,
BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem VSC dc lines to include (ignored if
SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem VSC dc lines only.
TIES = 2
for subsystem tie VSC dc lines only.
TIES = 3
for both interior subsystem VSC dc lines and
tie VSC dc lines.
Integer FLAG
a flag indicating which subsystem VSC dc lines to include (input; 1 by
default).
FLAG = 1
for only in-service VSC dc lines with one or
both converters in-service.
FLAG = 2
for only in-service VSC dc lines with both con-
verters in-service.
FLAG = 3
for all VSC dc lines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the VSC dc line quantities de-
sired (input; no default allowed).
'VSCNAME'
dc line name (12 characters).
'FROMNAME'
Converter 1 bus name (12 characters).
'FROMEXNAME'
Converter 1 bus extended bus name (18 char-
acters).
'TONAME'
Converter 2 bus name (12 characters).
'TOEXNAME'
Converter 2 bus extended bus name (18 char-
acters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_VSC_DC_LINE_COUNT API when it is called with the same values
specified for SID, TIES and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of CARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_VSC_DC_LINE_COUNT API when it is called with the same values
specified for SID, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid NSTR value
IERR = 6
DIM, and hence the size of CARRAY, is not
large enough
IERR = 7
Invalid STRING value

---

## AVSCDCCOUNT

**Python syntax**: `ierr, brnchs = avscdccount(sid, ties, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the VSC dc line data family.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, brnchs = avscdccount(sid, ties, flag)
Fortran command syntax:
CALL GET_VSC_DC_LINE_COUNT(SID, TIES, FLAG, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem VSC dc lines to include (ignored if
SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem VSC dc lines only.
TIES = 2
for subsystem tie VSC dc lines only.
TIES = 3
for both interior subsystem VSC dc lines and
tie VSC dc lines.
Integer FLAG
a flag indicating which subsystem VSC dc lines to include (input; 1 by
default).
FLAG = 1
for only in-service VSC dc lines with one or
both converters in-service.
FLAG = 2
for only in-service VSC dc lines with both con-
verters in-service.
FLAG = 3
for all VSC dc lines.
Integer BRNCHS
number of array entries required for the subsystem indicated by SID
that meet the editing criteria indicated by TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, BRNCHS returned
IERR = 1
Working case is empty; BRNCHS returned as 0
IERR = 2
Invalid SID value; BRNCHS returned as 0
IERR = 3
Invalid TIES value; BRNCHS returned as 0
IERR = 4
Invalid FLAG value; BRNCHS returned as 0

---

## AVSCDCCPLX

**Python syntax**: `ierr, xarray = avscdccplx(sid, ties, flag, string)`

Use this API to return an array of complex values for subsystem VSC dc lines.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, xarray = avscdccplx(sid, ties, flag, string)
Fortran command syntax:
CALL GET_VSC_DC_LINE_COMPLEX(SID, TIES, FLAG, NSTR, STRING, DIM, XARRAY,
BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem VSC dc lines to include (ignored if
SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem VSC dc lines only.
TIES = 2
for subsystem tie VSC dc lines only.
TIES = 3
for both interior subsystem VSC dc lines and
tie VSC dc lines.
Integer FLAG
a flag indicating which subsystem VSC dc lines to include (input; 1 by
default).
FLAG = 1
for only in-service VSC dc lines with one or
both converters in-service.
FLAG = 2
for only in-service VSC dc lines with both con-
verters in-service.
FLAG = 3
for all VSC dc lines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the VSC dc line quantities de-
sired (input; no default allowed).
'PQLOSS'
ac power losses (in MW and Mvar)
'O_PQLOSS'
ac power losses (units determined by power
output options)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_VSC_DC_LINE_COUNT API when it is called with the same values
specified for SID, TIES and FLAG (input; no default allowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of XARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_VSC_DC_LINE_COUNT API when it is called with the same values
specified for SID, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid NSTR value
IERR = 6
DIM, and hence the size of XARRAY, is not
large enough
IERR = 7
Invalid STRING value

---

## AVSCDCINT

**Python syntax**: `ierr, iarray = avscdcint(sid, ties, flag, string)`

Use this API to return an array of integer values for subsystem VSC dc lines.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, iarray = avscdcint(sid, ties, flag, string)
Fortran command syntax:
CALL GET_VSC_DC_LINE_INTEGER(SID, TIES, FLAG, NSTR, STRING, DIM, IARRAY,
BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem VSC dc lines to include (ignored if
SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem VSC dc lines only.
TIES = 2
for subsystem tie VSC dc lines only.
TIES = 3
for both interior subsystem VSC dc lines and
tie VSC dc lines.
Integer FLAG
a flag indicating which subsystem VSC dc lines to include (input; 1 by
default).
FLAG = 1
for only in-service VSC dc lines with one or
both converters in-service.
FLAG = 2
for only in-service VSC dc lines with both con-
verters in-service.
FLAG = 3
for all VSC dc lines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the VSC dc line quantities de-
sired (input; no default allowed).
'FROMNUMBER'
Converter 1 bus number
'TONUMBER'
Converter 2 bus number
'MDC'
Control mode
'OWNERS'
Number of owners
'OWN1'
First owner
'OWN2'
Second owner
'OWN3'
Third owner
'OWN4'
Fourth owner
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_VSC_DC_LINE_COUNT API when it is called with the same values
specified for SID, TIES and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of IARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_VSC_DC_LINE_COUNT API when it is called with the same values
specified for SID, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid NSTR value
IERR = 6
DIM, and hence the size of IARRAY, is not
large enough
IERR = 7
Invalid STRING value

---

## AVSCDCREAL

**Python syntax**: `ierr, rarray = avscdcreal(sid, ties, flag, string)`

Use this API to return an array of real values for subsystem VSC dc lines.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, rarray = avscdcreal(sid, ties, flag, string)
Fortran command syntax:
CALL GET_VSC_DC_LINE_REAL(SID, TIES, FLAG, NSTR, STRING, DIM, RARRAY,
BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem VSC dc lines to include (ignored if
SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem VSC dc lines only.
TIES = 2
for subsystem tie VSC dc lines only.
TIES = 3
for both interior subsystem VSC dc lines and
tie VSC dc lines.
Integer FLAG
a flag indicating which subsystem VSC dc lines to include (input; 1 by
default).
FLAG = 1
for only in-service VSC dc lines with one or
both converters in-service.
FLAG = 2
for only in-service VSC dc lines with both con-
verters in-service.
FLAG = 3
for all VSC dc lines.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the VSC dc line quantities de-
sired (input; no default allowed).
'DCCUR'
dc line current in amps
'RDC'
dc line resistance in ohms
'FRACT1'
First owner fraction
'FRACT2'
Second owner fraction
'FRACT3'
Third owner fraction
'FRACT4'
Fourth owner fraction
'PLOSS'
Active power losses, in MW
'QLOSS'
Reactive power losses, in Mvar
'O_PLOSS'
Active power losses (units determined by
power output options)
'O_QLOSS'
Reactive power losses (units determined by
power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of BRNCHS returned by the
GET_VSC_DC_LINE_COUNT API when it is called with the same values
specified for SID, TIES and FLAG (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of RARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_VSC_DC_LINE_COUNT API when it is called with the same values
specified for SID, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid NSTR value
IERR = 6
DIM, and hence the size of RARRAY, is not
large enough
IERR = 7
Invalid STRING value

---

## AVSCDCTYPES

**Python syntax**: `ierr, types = avscdctypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the VSC dc line data
family (aVscDcInt, aVscDcReal, aVscDcCplx and aVscDcChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = avscdctypes(string)
Fortran command syntax:
CALL GET_VSC_DC_LINE_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the VSC dc line data family (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
VSC dc line data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## AVSCDCCONVCHAR

**Python syntax**: `ierr, carray = avscdcconvchar(sid, ties, flag, entry, string)`

13.21. VSC dc Line Converter Data
The VSC dc line converter data family of subsystem data retrieval APIs returns arrays of data for VSC dc line
converters in a specified subsystem.
One of the input items to each API allows the user to elect to retrieve data either for all subsystem VSC dc line
converters, for subsystem VSC dc line converters of VSC dc lines that are tie branches, or for both subsystem
and tie VSC dc line converters. Another input item allows the user to elect to retrieve data for all such VSC dc
line converters, to restrict the array entries to data for all converters of in-service VSC dc lines, or to restrict
the array entries to data for in-service converters of in-service VSC dc lines.
Data for subsystem converter buses is returned from all APIs in the VSC dc line converter data family in the
same order. One of the input items to each API allows the user to elect that converter buses be ordered
either in dc line name order with all converter buses of each VSC dc line grouped together, or in numerical
or alphabetical order by converter bus, according to the bus output option setting in effect at the time the
API is referenced.
13.21.1. AVSCDCCONVCHAR
Use this API to return an array of character values for subsystem VSC dc line converters.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, carray = avscdcconvchar(sid, ties, flag, entry, string)
Fortran command syntax:
CALL GET_VSC_DC_CONV_CHAR(SID, TIES, FLAG, ENTRY, NSTR, STRING, DIM,
CARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem converter buses of VSC dc lines to
include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem VSC dc
lines only.
TIES = 2
for the subsystem bus end of tie VSC dc lines
only.
TIES = 3
for the non-subsystem bus end of tie VSC dc
lines only.
TIES = 4
for each end of tie VSC dc lines only.
TIES = 5
for each end of interior subsystem VSC dc
lines and the subsystem bus end of tie VSC dc
lines.
TIES = 6
for each end of interior subsystem VSC dc
lines and tie VSC dc lines.
Integer FLAG
a flag indicating which subsystem VSC dc line converters to include
(input; 1 by default).
FLAG = 1
for only in-service converters of in-service
VSC dc lines.
FLAG = 2
for all converters of in-service VSC dc lines.
FLAG = 3
for all converters of all VSC dc lines.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for converter bus order.
ENTRY = 2
for dc line name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the VSC dc line converter
quantities desired (input; no default allowed).
'VSCNAME'
dc line name (12 characters).
'FROMNAME'
From bus name (12 characters).
'FROMEXNAME'
From bus extended bus name (18 characters).
'TONAME'
To bus name (12 characters).
'TOEXNAME'
To bus extended bus name (18 characters).
'IREGNAME'
Bus name of the remote voltage controlled
bus (12 characters).
'IREGEXNAME'
Extended bus name of the remote voltage
controlled bus (18 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_VSC_DC_CONV_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BUSES
number of elements in each column of CARRAY that are set by this
API. DIM must be as least as large as the value of BUSES returned by
the GET_VSC_DC_CONV_COUNT API when it is called with the same
values specified for SID, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid ENTRY value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of CARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AVSCDCCONVCOUNT

**Python syntax**: `ierr, buses = avscdcconvcount(sid, ties, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the VSC dc line converter data family.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, buses = avscdcconvcount(sid, ties, flag)
Fortran command syntax:
CALL GET_VSC_DC_CONV_COUNT(SID, TIES, FLAG, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem converter buses of VSC dc lines to
include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem VSC dc
lines only.
TIES = 2
for the subsystem bus end of tie VSC dc lines
only.
TIES = 3
for the non-subsystem bus end of tie VSC dc
lines only.
TIES = 4
for each end of tie VSC dc lines only.
TIES = 5
for each end of interior subsystem VSC dc
lines and the subsystem bus end of tie VSC dc
lines.
TIES = 6
for each end of interior subsystem VSC dc
lines and tie VSC dc lines.
Integer FLAG
a flag indicating which subsystem VSC dc line converters to include
(input; 1 by default).
FLAG = 1
for only in-service converters of in-service
VSC dc lines.
FLAG = 2
for all converters of in-service VSC dc lines.
FLAG = 3
for all converters of all VSC dc lines.
Integer BUSES
number of array entries required for the subsystem indicated by SID
that meet the editing criteria indicated by TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, BUSES returned
IERR = 1
Working case is empty; BUSES returned as 0
IERR = 2
Invalid SID value; BUSES returned as 0
IERR = 3
Invalid TIES value; BUSES returned as 0
IERR = 4
Invalid FLAG value; BUSES returned as 0

---

## AVSCDCCONVCPLX

**Python syntax**: `ierr, xarray = avscdcconvcplx(sid, ties, flag, entry, string)`

Use this API to return an array of complex values for subsystem VSC dc line converters.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, xarray = avscdcconvcplx(sid, ties, flag, entry, string)
Fortran command syntax:
CALL GET_VSC_DC_CONV_COMPLEX(SID, TIES, FLAG, ENTRY, NSTR, STRING, DIM,
XARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem converter buses of VSC dc lines to
include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem VSC dc
lines only.
TIES = 2
for the subsystem bus end of tie VSC dc lines
only.
TIES = 3
for the non-subsystem bus end of tie VSC dc
lines only.
TIES = 4
for each end of tie VSC dc lines only.
TIES = 5
for each end of interior subsystem VSC dc
lines and the subsystem bus end of tie VSC dc
lines.
TIES = 6
for each end of interior subsystem VSC dc
lines and tie VSC dc lines.
Integer FLAG
a flag indicating which subsystem VSC dc line converters to include
(input; 1 by default).
FLAG = 1
for only in-service converters of in-service
VSC dc lines.
FLAG = 2
for all converters of in-service VSC dc lines.
FLAG = 3
for all converters of all VSC dc lines.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for converter bus order.
ENTRY = 2
for dc line name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the VSC dc line converter
quantities desired (input; no default allowed).
'PQAC'
Apparent ac power flow into the dc line at the
from bus (in MW and Mvar)
'PQLOSS'
ac power losses (in MW and Mvar)
'O_PQAC'
Apparent ac power flow into the dc line at the
from bus (units determined by power output
options)
'O_PQLOSS'
ac power losses (units determined by power
output options)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_VSC_DC_CONV_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (input; no default allowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BUSES
number of elements in each column of XARRAY that are set by this
API. DIM must be as least as large as the value of BUSES returned by
the GET_VSC_DC_CONV_COUNT API when it is called with the same
values specified for SID, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid ENTRY value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of XARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AVSCDCCONVINT

**Python syntax**: `ierr, iarray = avscdcconvint(sid, ties, flag, entry, string)`

Use this API to return an array of integer values for subsystem VSC dc line converters.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, iarray = avscdcconvint(sid, ties, flag, entry, string)
Fortran command syntax:
CALL GET_VSC_DC_CONV_INTEGER(SID, TIES, FLAG, ENTRY, NSTR, STRING, DIM,
IARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem converter buses of VSC dc lines to
include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem VSC dc
lines only.
TIES = 2
for the subsystem bus end of tie VSC dc lines
only.
TIES = 3
for the non-subsystem bus end of tie VSC dc
lines only.
TIES = 4
for each end of tie VSC dc lines only.
TIES = 5
for each end of interior subsystem VSC dc
lines and the subsystem bus end of tie VSC dc
lines.
TIES = 6
for each end of interior subsystem VSC dc
lines and tie VSC dc lines.
Integer FLAG
a flag indicating which subsystem VSC dc line converters to include
(input; 1 by default).
FLAG = 1
for only in-service converters of in-service
VSC dc lines.
FLAG = 2
for all converters of in-service VSC dc lines.
FLAG = 3
for all converters of all VSC dc lines.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for converter bus order.
ENTRY = 2
for dc line name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the VSC dc line converter
quantities desired (input; no default allowed).
'FROMNUMBER'
From bus number
'TONUMBER'
To bus number
'IREG'
Bus number of the voltage controlled bus
'CONVERTER'
1 if the from bus is converter 1, 2 if converter
'DCTYPE'
Converter dc control code
'ACMODE'
Converter ac control mode
'NREG'
Node number of the voltage controlled node
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_VSC_DC_CONV_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of IARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_VSC_DC_CONV_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (output).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid ENTRY value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of IARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AVSCDCCONVREAL

**Python syntax**: `ierr, rarray = avscdcconvreal(sid, ties, flag, entry, string)`

Use this API to return an array of real values for subsystem VSC dc line converters.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, rarray = avscdcconvreal(sid, ties, flag, entry, string)
Fortran command syntax:
CALL GET_VSC_DC_CONV_REAL(SID, TIES, FLAG, ENTRY, NSTR, STRING, DIM,
RARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem converter buses of VSC dc lines to
include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for each end of interior subsystem VSC dc
lines only.
TIES = 2
for the subsystem bus end of tie VSC dc lines
only.
TIES = 3
for the non-subsystem bus end of tie VSC dc
lines only.
TIES = 4
for each end of tie VSC dc lines only.
TIES = 5
for each end of interior subsystem VSC dc
lines and the subsystem bus end of tie VSC dc
lines.
TIES = 6
for each end of interior subsystem VSC dc
lines and tie VSC dc lines.
Integer FLAG
a flag indicating which subsystem VSC dc line converters to include
(input; 1 by default).
FLAG = 1
for only in-service converters of in-service
VSC dc lines.
FLAG = 2
for all converters of in-service VSC dc lines.
FLAG = 3
for all converters of all VSC dc lines.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for converter bus order.
ENTRY = 2
for dc line name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the VSC dc line converter
quantities desired (input; no default allowed).
'ACAMPS'
ac current in amps at the from bus
'PUCUR'
ac current in pu at the from bus.
'PCTMVA'
MVA as a percent of MVA rating (more restric-
tive of SMAX and IMAX) at the from bus
'KVDC'
From bus dc voltage in kV
'DCSET'
dc setpoint (kV or MW) at the from bus
'ACSET'
ac setpoint (power factor or pu voltage) at
the from bus
'ALOSS'
From bus A loss coefficient in kW
'BLOSS'
From bus B loss coefficient in kW/amp
'MINLOSS'
From bus minimum converter losses in kW
'SMAX'
From bus converter MVA rating
'IMAX'
From bus converter current rating in amps
'PWF'
From bus power weighting factor fraction
'RMPCT'
Percent of total Mvar to be contributed by this
converter
'PAC'
Apparent active power flow into the dc line at
the from bus, in MW
'QAC'
Apparent reactive power flow into the dc line
at the from bus, in Mvar
'MVA'
Apparent ac power flow into the dc line at the
from bus, in MVA
'PLOSS'
Total active power losses, in MW
'QLOSS'
Total reactive power losses, in Mvar
'MAXQ'
Reactive power upper limit, in Mvar
'MINQ'
Reactive power lower limit, in Mvar
'O_PAC'
Apparent active power flow into the dc line at
the from bus (units determined by power out-
put options)
'O_QAC'
Apparent reactive power flow into the dc line
at the from bus (units determined by power
output options)
'O_MVA'
Apparent ac power flow into the dc line at the
from bus (units determined by power output
options)
'O_PLOSS'
Total active power losses (units determined
by power output options)
'O_QLOSS'
Total reactive power losses (units determined
by power output options)
'O_MAXQ'
Reactive power upper limit (units determined
by power output options)
'O_MINQ'
Reactive power lower limit (units determined
by power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_VSC_DC_CONV_COUNT API when it is called with the same val-
ues specified for SID, TIES and FLAG (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BUSES
number of elements in each column of RARRAY that are set by this
API. DIM must be as least as large as the value of BUSES returned by
the GET_VSC_DC_CONV_COUNT API when it is called with the same
values specified for SID, TIES and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid ENTRY value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of RARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AVSCDCCONVTYPES

**Python syntax**: `ierr, types = avscdcconvtypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the VSC dc line con-
verter data family (aVscDcConvInt, aVscDcConvReal, aVscDcConvCplx and aVscDcConvChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = avscdcconvtypes(string)
Fortran command syntax:
CALL GET_VSC_DC_CONV_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the VSC dc line converter data family (input; no default al-
lowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING
value for any of the data retrieval routines in
the VSC dc line converter data family (1 < n <
NSTR)
IERR = 99
Invalid NSTR value

---

## AFACTSCHAR

**Python syntax**: `ierr, carray = afactschar(sid, ties, flag, fcttyp, string)`

13.22. FACTS Device Data
The FACTS device data family of subsystem data retrieval APIs returns arrays of data for FACTS devices in a
specified subsystem.
FACTS devices with a series element may be subsystem tie branches. One of the input items to each API
allows the user to elect to retrieve data either for all subsystem FACTS devices, for subsystem FACTS devices
that are tie branches, or for both subsystem and tie FACTS devices. Another input item allows the user to
elect to retrieve data only for FACTS devices without a series element, only for FACTS devices with a series
element, or all types of FACTS devices.
Another input item allows the user to elect to retrieve data for all such FACTS devices, or to restrict the array
entries to data for in-service FACTS devices.
Data for subsystem FACTS devices is returned from all APIs in the FACTS device data family in ascending
FACTS device name alphabetical order.
13.22.1. AFACTSCHAR
Use this API to return an array of character values for subsystem FACTS devices.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, carray = afactschar(sid, ties, flag, fcttyp, string)
Fortran command syntax:
CALL GET_FACTS_CHAR(SID, TIES, FLAG, FCTTYP, NSTR, STRING, DIM, CARRAY,
BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem FACTS devices with a series ele-
ment to include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem FACTS devices only.
TIES = 2
for subsystem tie FACTS devices only.
TIES = 3
for both interior subsystem FACTS devices
and tie FACTS devices.
Integer FLAG
a flag indicating which subsystem FACTS devices to include (input; 1
by default).
FLAG = 1
for only in-service FACTS devices.
FLAG = 2
for both in-service and out-of-service FACTS
devices.
Integer FCTTYP
a flag indicating which types of FACTS devices to include (input; 1 by
default).
FCTTYP = 1
for only FACTS devices without a series ele-
ment.
FCTTYP = 2
for only FACTS devices with a series element.
FCTTYP = 3
for both types of FACTS devices.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the FACTS device quantities
desired (input; no default allowed).
'FACTSNAME'
FACTS device name (12 characters).
'FROMNAME'
Sending end bus name (12 characters).
'FROMEXNAME'
Sending end bus extended bus name (18
characters).
'TONAME'
Terminal end bus name (12 characters).
'TOEXNAME'
Terminal end bus extended bus name (18
characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM must
be as least as large as the value of BRNCHS returned by the GET_FAC-
TS_COUNT API when it is called with the same values specified for
SID, TIES, FLAG and FCTTYP (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of CARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_FACTS_COUNT API when it is called with the same values speci-
fied for SID, TIES, FLAG and FCTTYP (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid FCTTYP value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of CARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AFACTSCOUNT

**Python syntax**: `ierr, brnchs = afactscount(sid, ties, flag, fcttyp)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the FACTS device data family.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, brnchs = afactscount(sid, ties, flag, fcttyp)
Fortran command syntax:
CALL GET_FACTS_COUNT(SID, TIES, FLAG, FCTTYP, BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem FACTS devices with a series ele-
ment to include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem FACTS devices only.
TIES = 2
for subsystem tie FACTS devices only.
TIES = 3
for both interior subsystem FACTS devices
and tie FACTS devices.
Integer FLAG
a flag indicating which subsystem FACTS devices to include (input; 1
by default).
FLAG = 1
for only in-service FACTS devices.
FLAG = 2
for both in-service and out-of-service FACTS
devices.
Integer FCTTYP
a flag indicating which types of FACTS devices to include (input; 1 by
default).
FCTTYP = 1
for only FACTS devices without a series ele-
ment.
FCTTYP = 2
for only FACTS devices with a series element.
FCTTYP = 3
for both types of FACTS devices.
Integer BRNCHS
number of array entries required for the subsystem indicated by SID
that meet the editing criteria indicated by TIES, FLAG and FCTTYP
(output).
Integer IERR
error code (output).
IERR = 0
No error, BRNCHS returned
IERR = 1
Working case is empty; BRNCHS returned as 0
IERR = 2
Invalid SID value; BRNCHS returned as 0
IERR = 3
Invalid TIES value; BRNCHS returned as 0
IERR = 4
Invalid FLAG value; BRNCHS returned as 0
IERR = 5
Invalid FCTTYP value; BRNCHS returned as 0

---

## AFACTSCPLX

**Python syntax**: `ierr, xarray = afactscplx(sid, ties, flag, fcttyp, string)`

Use this API to return an array of complex values for subsystem FACTS devices.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, xarray = afactscplx(sid, ties, flag, fcttyp, string)
Fortran command syntax:
CALL GET_FACTS_COMPLEX(SID, TIES, FLAG, FCTTYP, NSTR, STRING, DIM, XARRAY,
BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem FACTS devices with a series ele-
ment to include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem FACTS devices only.
TIES = 2
for subsystem tie FACTS devices only.
TIES = 3
for both interior subsystem FACTS devices
and tie FACTS devices.
Integer FLAG
a flag indicating which subsystem FACTS devices to include (input; 1
by default).
FLAG = 1
for only in-service FACTS devices.
FLAG = 2
for both in-service and out-of-service FACTS
devices.
Integer FCTTYP
a flag indicating which types of FACTS devices to include (input; 1 by
default).
FCTTYP = 1
for only FACTS devices without a series ele-
ment.
FCTTYP = 2
for only FACTS devices with a series element.
FCTTYP = 3
for both types of FACTS devices.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the FACTS device quantities
desired (input; no default allowed).
'PQDES'
Desired complex power flow at the terminal
bus end (MW and Mvar)
'PQSEND'
Complex power flow into the series element
at the sending end bus (MW and Mvar)
'PQTERM'
Complex power flow into the series element
at the terminal end bus (MW and Mvar)
'PQSHNT'
Complex bridge (active) and shunt (reactive)
power flow into the shunt element (MW and
Mvar)
'PQLOSS'
Losses (MW and Mvar)
'O_PQDES'
Desired complex power flow at the terminal
bus end (units determined by power output
options)
'O_PQSEND'
Complex power flow into the series element
at the sending end bus (units determined by
power output options)
'O_PQTERM'
Complex power flow into the series element
at the terminal end bus (units determined by
power output options)
'O_PQSHNT'
Complex bridge (active) and shunt (reactive)
power flow into the shunt element (units de-
termined by power output options)
'O_PQLOSS'
Losses (units determined by power output op-
tions)
Integer DIM
number of elements in each column of the array XARRAY. DIM must
be as least as large as the value of BRNCHS returned by the GET_FAC-
TS_COUNT API when it is called with the same values specified for
SID, TIES, FLAG and FCTTYP (input; no default allowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of XARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_FACTS_COUNT API when it is called with the same values speci-
fied for SID, TIES, FLAG and FCTTYP (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid FCTTYP value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of RARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AFACTSINT

**Python syntax**: `ierr, iarray = afactsint(sid, ties, flag, fcttyp, string)`

Use this API to return an array of integer values for subsystem FACTS devices.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, iarray = afactsint(sid, ties, flag, fcttyp, string)
Fortran command syntax:
CALL GET_FACTS_INTEGER(SID, TIES, FLAG, FCTTYP, NSTR, STRING, DIM, IARRAY,
BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem FACTS devices with a series ele-
ment to include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem FACTS devices only.
TIES = 2
for subsystem tie FACTS devices only.
TIES = 3
for both interior subsystem FACTS devices
and tie FACTS devices.
Integer FLAG
a flag indicating which subsystem FACTS devices to include (input; 1
by default).
FLAG = 1
for only in-service FACTS devices.
FLAG = 2
for both in-service and out-of-service FACTS
devices.
Integer FCTTYP
a flag indicating which types of FACTS devices to include (input; 1 by
default).
FCTTYP = 1
for only FACTS devices without a series ele-
ment.
FCTTYP = 2
for only FACTS devices with a series element.
FCTTYP = 3
for both types of FACTS devices.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the FACTS device quantities
desired (input; no default allowed).
'SENDNUMBER'
Sending end bus number
'TERMNUMBER'
Terminal end bus number
'MODE'
Control mode (negative if blocked during so-
lution)
'OWNER'
Owner number
'IREG'
Regulated bus number
'NREG'
Regulated node number
'VSREF'
Series voltage reference code
'STATVT'
Terminal end voltage condition code: -1
(holding low limit), 0 (in range), or 1 (holding
high limit)
'STATVS'
Series voltage limit code: 0 (in range), or 1
(holding high limit)
'STATBR'
Bridge active power transfer limit code: 0 (in
range), or 1 (holding high limit)
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of BRNCHS returned by the GET_FAC-
TS_COUNT API when it is called with the same values specified for
SID, TIES, FLAG and FCTTYP (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of IARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_FACTS_COUNT API when it is called with the same values speci-
fied for SID, TIES, FLAG and FCTTYP (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid FCTTYP value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of IARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AFACTSREAL

**Python syntax**: `ierr, rarray = afactsreal(sid, ties, flag, fcttyp, string)`

Use this API to return an array of real values for subsystem FACTS devices.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, rarray = afactsreal(sid, ties, flag, fcttyp, string)
Fortran command syntax:
CALL GET_FACTS_REAL(SID, TIES, FLAG, FCTTYP, NSTR, STRING, DIM, RARRAY,
BRNCHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem FACTS devices with a series ele-
ment to include (ignored if SID is negative) (input; 1 by default).
TIES = 1
for interior subsystem FACTS devices only.
TIES = 2
for subsystem tie FACTS devices only.
TIES = 3
for both interior subsystem FACTS devices
and tie FACTS devices.
Integer FLAG
a flag indicating which subsystem FACTS devices to include (input; 1
by default).
FLAG = 1
for only in-service FACTS devices.
FLAG = 2
for both in-service and out-of-service FACTS
devices.
Integer FCTTYP
a flag indicating which types of FACTS devices to include (input; 1 by
default).
FCTTYP = 1
for only FACTS devices without a series ele-
ment.
FCTTYP = 2
for only FACTS devices with a series element.
FCTTYP = 3
for both types of FACTS devices.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the FACTS device quantities
desired (input; no default allowed).
'VSET'
Voltage setpoint at the sending end bus in pu
'VTMN'
Minimum voltage at the terminal end bus in
pu
'VTMX'
Maximum voltage at the terminal end bus in
pu
'VSMX'
Maximum series voltage magnitude in pu
'LINX'
Reactance of the dummy series element
'RMPCT'
Percentage of the total MVAR required to reg-
ulate the controlled bus voltage that are con-
tributed by this device
'VSERES'
Series voltage magnitude in pu
'IPUSND'
Current flow into series element at sending
end bus in pu. 'IPUTRM' Current flow into se-
ries element at terminal end bus in pu
'IPUSHN'
Current flow into shunt element in pu
'AMPSND'
Current flow into series element at sending
end bus in amps
'AMPTRM'
Current flow into series element at terminal
end bus in amps
'AMPSHN'
Current flow into shunt element in amps
'PCTSND'
Percent series current loading at sending bus
end
'PCTTRM'
Percent series current loading at terminal bus
end
'PCTSHN'
Percent shunt current loading
'PCTPBR'
Percent bridge active power loading
'PDES'
Desired active power flow at the terminal bus
end, in MW
'QDES'
Desired reactive power flow at the terminal
bus end, in Mvar
'SHMX'
Maximum shunt current at the sending end
bus at 1.0 pu voltage, in MVA
'TRMX'
Maximum bridge active power transfer, in
MVA
'IMX'
Maximum series current at 1.0 pu voltage, in
MVA
'PSEND'
Active power flow into the series element at
the sending end bus, in MW
'QSEND'
Reactive power flow into the series element
at the sending end bus, in Mvar
'PTERM'
Active power flow into the series element at
the terminal end bus, in MW
'QTERM'
Reactive power flow into the series element
at the terminal end bus, in Mvar
'PBRDG'
Bridge active power exchange, in MW
'QSHNT'
Reactive power flow into the shunt element,
in Mvar
'MVASND'
Power flow into the series element at the
sending end bus, in MVA
'MVATRM'
Power flow into the series element at the ter-
minal end bus, in MVA
'MVASHN'
Power flow into the shunt element, in MVA
'QLOSS'
Reactive power losses, in Mvar
'O_PDES'
Desired active power flow at the terminal bus
end (units determined by power output op-
tions)
'O_QDES'
Desired reactive power flow at the terminal
bus end (units determined by power output
options)
'O_SHMX'
Maximum shunt current at the sending end
bus at 1.0 pu voltage (units determined by
power output options)
'O_TRMX'
Maximum bridge active power transfer (units
determined by power output options)
'O_IMX'
Maximum series current at 1.0 pu voltage
(units determined by power output options)
'O_PSEND'
Active power flow into the series element at
the sending end bus (units determined by
power output options)
'O_QSEND'
Reactive power flow into the series element
at the sending end bus (units determined by
power output options)
'O_PTERM'
Active power flow into the series element at
the terminal end bus (units determined by
power output options)
'O_QTERM'
Reactive power flow into the series element
at the terminal end bus (units determined by
power output options)
'O_PBRDG'
Bridge active power exchange (units deter-
mined by power output options)
'O_QSHNT'
Reactive power flow into the shunt element
(units determined by power output options)
'O_MVASND'
Power flow into the series element at the
sending end bus (units determined by power
output options)
'O_MVATRM'
Power flow into the series element at the ter-
minal end bus (units determined by power
output options)
'O_MVASHN'
Power flow into the shunt element (units de-
termined by power output options)
'O_QLOSS'
Reactive power losses (units determined by
power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM must
be as least as large as the value of BRNCHS returned by the GET_FAC-
TS_COUNT API when it is called with the same values specified for
SID, TIES, FLAG and FCTTYP (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer BRNCHS
number of elements in each column of RARRAY that are set by this
API. BRNCHS is identical to the value of BRNCHS returned by the
GET_FACTS_COUNT API when it is called with the same values speci-
fied for SID, TIES, FLAG and FCTTYP (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid FCTTYP value
IERR = 6
Invalid NSTR value
IERR = 7
DIM, and hence the size of RARRAY, is not
large enough
IERR = 8
Invalid STRING value

---

## AFACTSTYPES

**Python syntax**: `ierr, types = afactstypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of speci-
fied STRING values that are valid input values to any of the data retrieval routines of the FACTS device data
family (aFactsInt, aFactsReal, aFactsCplx and aFactsChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = afactstypes(string)
Fortran command syntax:
CALL GET_FACTS_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the FACTS device data family (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
FACTS device data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## AFACTSBUSCHAR

**Python syntax**: `ierr, carray = afactsbuschar(sid, ties, flag, fcttyp, entry, string)`

13.23. FACTS Device Bus Data
The FACTS device bus data family of subsystem data retrieval APIs returns arrays of data for buses that are in
a specified subsystem and to which FACTS devices are connected.
One of the input items to each API allows the user to elect to retrieve data either for all subsystem FACTS
device buses, for subsystem buses connected to FACTS devices with a series element that is a tie branch,
or for both subsystem and tie FACTS device buses. Another input item allows the user to elect to retrieve
data either for FACTS devices without a series element, for FACTS devices with a series element, or for both
types of FACTS devices.
Another input item allows the user to elect to retrieve data for all such FACTS device buses, or to restrict the
array entries to data for buses connected to in-service FACTS devices.
Data for subsystem buses is returned from all APIs in the FACTS device bus data family in the same order. One
of the input items to each API allows the user to elect that FACTS device buses be ordered either in FACTS
device name order with all buses of each FACTS device grouped together, or in numerical or alphabetical order
by FACTS device bus, according to the bus output option setting in effect at the time the API is referenced.
13.23.1. AFACTSBUSCHAR
Use this API to return an array of character values for subsystem FACTS device buses.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, carray = afactsbuschar(sid, ties, flag, fcttyp, entry, string)
Fortran command syntax:
CALL GET_FACTS_BUS_CHAR(SID, TIES, FLAG, FCTTYP, ENTRY, NSTR, STRING, DIM,
CARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem buses connected to FACTS devices
with a series element to include (ignored if SID is negative) (input; 1
by default).
TIES = 1
for each end of interior subsystem FACTS de-
vices only.
TIES = 2
for the subsystem bus end of tie FACTS de-
vices only.
TIES = 3
for the non-subsystem bus end of tie FACTS
devices only.
TIES = 4
for each end of tie FACTS devices only.
TIES = 5
for each end of interior subsystem FACTS de-
vices and the subsystem bus end of tie FACTS
devices.
TIES = 6
for each end of interior subsystem FACTS de-
vices and tie FACTS devices.
Integer FLAG
a flag indicating which subsystem FACTS devices to include (input; 1
by default).
FLAG = 1
for only in-service FACTS devices.
FLAG = 2
for both in-service and out-of-service FACTS
devices.
Integer FCTTYP
a flag indicating which types of FACTS devices to include (input; 1 by
default).
FCTTYP = 1
for only FACTS devices without a series ele-
ment.
FCTTYP = 2
for only FACTS devices with a series element.
FCTTYP = 3
for both types of FACTS devices.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for bus order.
ENTRY = 2
for FACTS device name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the FACTS device quantities
desired (input; no default allowed).
'FACTSNAME'
FACTS device name (12 characters).
'FROMNAME'
Bus name of this FACTS bus (12 characters).
'FROMEXNAME'
Extended bus name of this FACTS bus (18
characters).
'TONAME'
Bus name of the other end FACTS bus (12
characters).
'TOEXNAME'
Extended bus name of the other end FACTS
bus (18 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM must
be as least as large as the value of BUSES returned by the GET_FAC-
TS_BUS_COUNT API when it is called with the same values specified
for SID, TIES, FLAG and FCTTYP (input; no default allowed).
Integer BUSES
number of elements in each column of CARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_FACTS_BUS_COUNT API when it is called with the same values
specified for SID, TIES, FLAG and FCTTYP (output).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid FCTTYP value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of CARRAY, is not
large enough
IERR = 9
Invalid STRING value

---

## AFACTSBUSCOUNT

**Python syntax**: `ierr, buses = afactsbuscount(sid, ties, flag, fcttyp)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the FACTS device bus data family.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, buses = afactsbuscount(sid, ties, flag, fcttyp)
Fortran command syntax:
CALL GET_FACTS_BUS_COUNT(SID, TIES, FLAG, FCTTYP, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem buses connected to FACTS devices
with a series element to include (ignored if SID is negative) (input; 1
by default).
TIES = 1
for each end of interior subsystem FACTS de-
vices only.
TIES = 2
for the subsystem bus end of tie FACTS de-
vices only.
TIES = 3
for the non-subsystem bus end of tie FACTS
devices only.
TIES = 4
for each end of tie FACTS devices only.
TIES = 5
for each end of interior subsystem FACTS de-
vices and the subsystem bus end of tie FACTS
devices.
TIES = 6
for each end of interior subsystem FACTS de-
vices and tie FACTS devices.
Integer FLAG
a flag indicating which subsystem FACTS devices to include (input; 1
by default).
FLAG = 1
for only in-service FACTS devices.
FLAG = 2
for both in-service and out-of-service FACTS
devices.
Integer FCTTYP
a flag indicating which types of FACTS devices to include (input; 1 by
default).
FCTTYP = 1
for only FACTS devices without a series ele-
ment.
FCTTYP = 2
for only FACTS devices with a series element.
FCTTYP = 3
for both types of FACTS devices.
Integer BUSES
number of array entries required for the subsystem indicated by SID
that meet the editing criteria indicated by TIES, FLAG and FCTTYP
(output).
Integer IERR
error code (output).
IERR = 0
No error, BUSES returned
IERR = 1
Working case is empty; BUSES returned as 0
IERR = 2
Invalid SID value; BUSES returned as 0
IERR = 3
Invalid TIES value; BUSES returned as 0
IERR = 4
Invalid FLAG value; BUSES returned as 0
IERR = 5
Invalid FCTTYP value; BUSES returned as 0

---

## AFACTSBUSCPLX

**Python syntax**: `ierr, xarray = afactsbuscplx(sid, ties, flag, fcttyp, entry, string)`

Use this API to return an array of complex values for subsystem FACTS device buses.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, xarray = afactsbuscplx(sid, ties, flag, fcttyp, entry, string)
Fortran command syntax:
CALL GET_FACTS_BUS_COMPLEX(SID, TIES, FLAG, FCTTYP, ENTRY, NSTR, STRING,
DIM, XARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem buses connected to FACTS devices
with a series element to include (ignored if SID is negative) (input; 1
by default).
TIES = 1
for each end of interior subsystem FACTS de-
vices only.
TIES = 2
for the subsystem bus end of tie FACTS de-
vices only.
TIES = 3
for the non-subsystem bus end of tie FACTS
devices only.
TIES = 4
for each end of tie FACTS devices only.
TIES = 5
for each end of interior subsystem FACTS de-
vices and the subsystem bus end of tie FACTS
devices.
TIES = 6
for each end of interior subsystem FACTS de-
vices and tie FACTS devices.
Integer FLAG
a flag indicating which subsystem FACTS devices to include (input; 1
by default).
FLAG = 1
for only in-service FACTS devices.
FLAG = 2
for both in-service and out-of-service FACTS
devices.
Integer FCTTYP
a flag indicating which types of FACTS devices to include (input; 1 by
default).
FCTTYP = 1
for only FACTS devices without a series ele-
ment.
FCTTYP = 2
for only FACTS devices with a series element.
FCTTYP = 3
for both types of FACTS devices.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for bus order.
ENTRY = 2
for FACTS device name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the FACTS device quantities
desired (input; no default allowed).
'PQFROM'
Complex power flow into the series element
at the from bus end (MW and Mvar)
'PQSHNT'
Complex bridge (active) and shunt (reactive)
power flow into the shunt element (0.0 if the
from bus is the terminal end bus) (MW and
Mvar)
'PQLOSS'
Losses (MW and Mvar)
'O_PQFROM'
Complex power flow into the series element
at the from bus end (units determined by
power output options)
'O_PQSHNT'
Complex bridge (active) and shunt (reactive)
power flow into the shunt element (0.0 if the
from bus is the terminal end bus) (units de-
termined by power output options)
'O_PQLOSS'
Losses (units determined by power output op-
tions)
Integer DIM
number of elements in each column of the array XARRAY. DIM must
be as least as large as the value of BUSES returned by the GET_FAC-
TS_BUS_COUNT API when it is called with the same values specified
for SID, TIES, FLAG and FCTTYP (input; no default allowed).
Integer BUSES
number of elements in each column of XARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_FACTS_BUS_COUNT API when it is called with the same values
specified for SID, TIES, FLAG and FCTTYP (output).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid FCTTYP value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of RARRAY, is not
large enough
IERR = 9
Invalid STRING value

---

## AFACTSBUSINT

**Python syntax**: `ierr, iarray = afactsbusint(sid, ties, flag, fcttyp, entry, string)`

Use this API to return an array of integer values for subsystem FACTS device buses.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, iarray = afactsbusint(sid, ties, flag, fcttyp, entry, string)
Fortran command syntax:
CALL GET_FACTS_BUS_INTEGER(SID, TIES, FLAG, FCTTYP, ENTRY, NSTR, STRING,
DIM, IARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem buses connected to FACTS devices
with a series element to include (ignored if SID is negative) (input; 1
by default).
TIES = 1
for each end of interior subsystem FACTS de-
vices only.
TIES = 2
for the subsystem bus end of tie FACTS de-
vices only.
TIES = 3
for the non-subsystem bus end of tie FACTS
devices only.
TIES = 4
for each end of tie FACTS devices only.
TIES = 5
for each end of interior subsystem FACTS de-
vices and the subsystem bus end of tie FACTS
devices.
TIES = 6
for each end of interior subsystem FACTS de-
vices and tie FACTS devices.
Integer FLAG
a flag indicating which subsystem FACTS devices to include (input; 1
by default).
FLAG = 1
for only in-service FACTS devices.
FLAG = 2
for both in-service and out-of-service FACTS
devices.
Integer FCTTYP
a flag indicating which types of FACTS devices to include (input; 1 by
default).
FCTTYP = 1
for only FACTS devices without a series ele-
ment.
FCTTYP = 2
for only FACTS devices with a series element.
FCTTYP = 3
for both types of FACTS devices.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for bus order.
ENTRY = 2
for FACTS device name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the FACTS device quantities
desired (input; no default allowed).
'FROMNUMBER'
Bus number of this FACTS bus
'TONUMBER'
Bus number of the other end FACTS bus
'FACTSEND'
FACTS device end code of this FACTS bus: 1
(sending end bus) or 2 (terminal end bus)
'MODE'
Control mode (negative if blocked during so-
lution)
'OWNER'
Owner number
'IREG'
Regulated bus number
'NREG'
Regulated node number
'VSREF'
Series voltage reference code
'STATVT'
Terminal end voltage condition code: -1
(holding low limit), 0 (in range), or 1 (holding
high limit)
'STATVS'
Series voltage limit code: 0 (in range), or 1
(holding high limit)
'STATBR'
Bridge active power transfer limit code: 0 (in
range), or 1 (holding high limit)
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of BUSES returned by the GET_FAC-
TS_BUS_COUNT API when it is called with the same values specified
for SID, TIES, FLAG and FCTTYP (input; no default allowed).
Integer BUSES
number of elements in each column of IARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_FACTS_BUS_COUNT API when it is called with the same values
specified for SID, TIES, FLAG and FCTTYP (output).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid FCTTYP value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of IARRAY, is not
large enough
IERR = 9
Invalid STRING value

---

## AFACTSBUSREAL

**Python syntax**: `ierr, rarray = afactsbusreal(sid, ties, flag, fcttyp, entry, string)`

Use this API to return an array of real values for subsystem FACTS device buses.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, rarray = afactsbusreal(sid, ties, flag, fcttyp, entry, string)
Fortran command syntax:
CALL GET_FACTS_BUS_REAL(SID, TIES, FLAG, FCTTYP, ENTRY, NSTR, STRING, DIM,
RARRAY, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer TIES
a flag indicating which subsystem buses connected to FACTS devices
with a series element to include (ignored if SID is negative) (input; 1
by default).
TIES = 1
for each end of interior subsystem FACTS de-
vices only.
TIES = 2
for the subsystem bus end of tie FACTS de-
vices only.
TIES = 3
for the non-subsystem bus end of tie FACTS
devices only.
TIES = 4
for each end of tie FACTS devices only.
TIES = 5
for each end of interior subsystem FACTS de-
vices and the subsystem bus end of tie FACTS
devices.
TIES = 6
for each end of interior subsystem FACTS de-
vices and tie FACTS devices.
Integer FLAG
a flag indicating which subsystem FACTS devices to include (input; 1
by default).
FLAG = 1
for only in-service FACTS devices.
FLAG = 2
for both in-service and out-of-service FACTS
devices.
Integer FCTTYP
a flag indicating which types of FACTS devices to include (input; 1 by
default).
FCTTYP = 1
for only FACTS devices without a series ele-
ment.
FCTTYP = 2
for only FACTS devices with a series element.
FCTTYP = 3
for both types of FACTS devices.
Integer ENTRY
a flag indicating organization (input; 1 by default).
ENTRY = 1
for bus order.
ENTRY = 2
for FACTS device name order.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the FACTS device quantities
desired (input; no default allowed).
'VSERES'
Series voltage magnitude in pu
'IPUFROM'
Current flow into series element at the from
bus end in pu
'IPUSHN'
Current flow into shunt element in pu (0.0 if
the from bus is the terminal end bus)
'AMPSFROM'
Current flow into series element at the from
bus end in amps
'AMPSHN'
Current flow into shunt element in amps (0.0
if the from bus is the terminal end bus)
'PCTFROM'
Percent series current loading at the from bus
end
'PCTSHN'
Percent shunt current loading (0.0 if the from
bus is the terminal end bus)
'PCTPBR'
Percent bridge active power loading (0.0 if
the from bus is the terminal end bus)
'PFROM'
Active power flow into the series element at
the from bus end, in MW
'QFROM'
Reactive power flow into the series element
at the from bus end, in Mvar
'PBRDG'
Bridge active power exchange (0.0 if the from
bus is the terminal end bus), in MW
'QSHNT'
Reactive power flow into the shunt element
(0.0 if the from bus is the terminal end bus),
in Mvar
'MVAFROM'
Power flow into the series element at the
from bus end, in MVA
'MVASHN'
Power flow into the shunt element (0.0 if the
from bus is the terminal end bus), in MVA
'QLOSS'
Reactive power losses, in Mvar
'O_PFROM'
Active power flow into the series element at
the from bus end (units determined by power
output options)
'O_QFROM'
Reactive power flow into the series element
at the from bus end (units determined by
power output options)
'O_PBRDG'
Bridge active power exchange (0.0 if the from
bus is the terminal end bus) (units deter-
mined by power output options)
'O_QSHNT'
Reactive power flow into the shunt element
(0.0 if the from bus is the terminal end bus)
(units determined by power output options)
'O_MVAFROM'
Power flow into the series element at the
from bus end (units determined by power
output options)
'O_MVASHN'
Power flow into the shunt element (0.0 if the
from bus is the terminal end bus) (units de-
termined by power output options)
'O_QLOSS'
Reactive power losses (units determined by
power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM must
be as least as large as the value of BUSES returned by the GET_FAC-
TS_BUS_COUNT API when it is called with the same values specified
for SID, TIES, FLAG and FCTTYP (input; no default allowed).
Integer BUSES
number of elements in each column of RARRAY that are set by
this API. BUSES is identical to the value of BUSES returned by the
GET_FACTS_BUS_COUNT API when it is called with the same values
specified for SID, TIES, FLAG and FCTTYP (output).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid TIES value
IERR = 4
Invalid FLAG value
IERR = 5
Invalid FCTTYP value
IERR = 6
Invalid ENTRY value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of RARRAY, is not
large enough
IERR = 9
Invalid STRING value

---

## AFACTSBUSTYPES

**Python syntax**: `ierr, types = afactsbustypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the FACTS device bus
data family (aFactsBusInt, aFactsBusReal, aFactsBusCplx and aFactsBusChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = afactsbustypes(string)
Fortran command syntax:
CALL GET_FACTS_BUS_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the FACTS device bus data family (input; no default al-
lowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
FACTS device bus data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## AAREACHAR

**Python syntax**: `ierr, carray = aareachar(sid, flag, string)`

13.24. Area Data
The area data family of subsystem data retrieval APIs returns arrays of data for areas in a specified area
subsystem. One of the input items to each API allows the user to elect either to retrieve data for areas with
any ac buses, loads, induction machines, or dc buses assigned to them, or to restrict the array entries to data
for areas with at least one ac bus assigned to them.
Data for subsystem areas is returned from all APIs in the area data family in the same order: ascending area
number order.
13.24.1. AAREACHAR
Use this API to return an array of character values for subsystem areas.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, carray = aareachar(sid, flag, string)
Fortran command syntax:
CALL GET_AREA_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,AREAS,IERR)
Where:
Integer SID
Defines the area subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all areas in the working case.
SID >= 0
valid area subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem areas to include (input; 1 by de-
fault).
FLAG = 1
for only subsystem areas with at least one ac
bus assigned to them.
FLAG = 2
for subsystem areas with any equipment (ac
buses, loads, and/or dc buses) assigned to
them.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the area quantities desired
(input; no default allowed).
'AREANAME'
Area name (12 characters).
'NAME'
Bus name of the area swing bus (12 charac-
ters).
'EXNAME'
Extended bus name of the area swing bus (18
characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of AREAS returned by the
GET_AREA_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer AREAS
number of elements in each column of CARRAY that are set by
this API. AREAS is identical to the value of AREAS returned by the
GET_AREA_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AAREACOUNT

**Python syntax**: `ierr, areas = aareacount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the area data family.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, areas = aareacount(sid, flag)
Fortran command syntax:
CALL GET_AREA_COUNT(SID, FLAG, AREAS, IERR)
Where:
Integer SID
Defines the area subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all areas in the working case.
SID >= 0
valid area subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem areas to include (input; 1 by de-
fault).
FLAG = 1
for only subsystem areas with at least one ac
bus assigned to them.
FLAG = 2
for subsystem areas with any equipment (ac
buses, loads, and/or dc buses) assigned to
them.
Integer AREAS
number of areas in the subsystem indicated by SID that meet the
editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, AREAS returned
IERR = 1
Working case is empty; AREAS returned as 0
IERR = 2
Invalid SID value; AREAS returned as 0
IERR = 3
Invalid FLAG value; AREAS returned as 0

---

## AAREACPLX

**Python syntax**: `ierr, xarray = aareacplx(sid, flag, string)`

Use this API to return an array of complex values for subsystem areas.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, xarray = aareacplx(sid, flag, string)
Fortran command syntax:
CALL GET_AREA_COMPLEX(SID,FLAG,NSTR,STRING,DIM,XARRAY,AREAS,IERR)
Where:
Integer SID
Defines the area subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all areas in the working case.
SID >= 0
valid area subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem areas to include (input; 1 by de-
fault).
FLAG = 1
for only subsystem areas with at least one ac
bus assigned to them.
FLAG = 2
for subsystem areas with any equipment (ac
buses, loads, and/or dc buses) assigned to
them.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the area quantities desired
(input; no default allowed).
'PQLOAD'
Total complex load on buses in the area (in
MW and Mvar)
'PQLOADLD'
Total complex load of loads in the area (in
MW and Mvar)
'PQGEN'
Total complex generation on buses in the
area (in MW and Mvar)
'PQLOSS'
Total complex losses assigned to the area (in
MW and Mvar)
'PQXFRMAG'
Total complex power to transformer magne-
tizing admittance for winding 1 buses in the
area (in MW and Mvar)
'PQINT'
Total complex net interchange from the area
(in MW and Mvar)
'O_PQLOAD'
Total complex load on buses in the area (units
determined by power output option)
'O_PQLOADLD'
Total complex load of loads in the area (units
determined by power output option)
'O_PQGEN'
Total complex generation on buses in the
area (units determined by power output op-
tion)
'O_PQLOSS'
Total complex losses assigned to the area
(units determined by power output option)
'O_PQXFRMAG'
Total complex power to transformer magne-
tizing admittance for winding 1 buses in the
area (units determined by power output op-
tion)
'O_PQINT'
Total complex net interchange from the area
(units determined by power output option)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of AREAS returned by the
GET_AREA_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer AREAS
number of elements in each column of XARRAY that are set by
this API. AREAS is identical to the value of AREAS returned by the
GET_AREA_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AAREAINT

**Python syntax**: `ierr, iarray = aareaint(sid, flag, string)`

Use this API to return an array of integer values for subsystem areas.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, iarray = aareaint(sid, flag, string)
Fortran command syntax:
CALL GET_AREA_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,AREAS,IERR)
Where:
Integer SID
Defines the area subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all areas in the working case.
SID >= 0
valid area subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem areas to include (input; 1 by de-
fault).
FLAG = 1
for only subsystem areas with at least one ac
bus assigned to them.
FLAG = 2
for subsystem areas with any equipment (ac
buses, loads, and/or dc buses) assigned to
them.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the area quantities desired
(input; no default allowed).
'NUMBER'
Area number
'SWING'
Number of the area swing bus used for area
interchange control purposes
'SWINGSTATION'
Area swing bus substation number (0 if bus is
not in a substation)
'SWINGSECTION'
Area swing bus section number (0 if bus is
not represented by multiple bus sections)
'BUSES'
Number of ac buses assigned to the area
'LOADS'
Number of loads assigned to the area
'INDMACS'
Number of induction machines assigned to
the area
'DCBUSES'
Number of dc buses assigned to the area
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of AREAS returned by the
GET_AREA_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer AREAS
number of elements in each column of IARRAY that are set by
this API. AREAS is identical to the value of AREAS returned by the
GET_AREA_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AAREAREAL

**Python syntax**: `ierr, rarray = aareareal(sid, flag, string)`

Use this API to return an array of real values for subsystem areas.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, rarray = aareareal(sid, flag, string)
Fortran command syntax:
CALL GET_AREA_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,AREAS,IERR)
Where:
Integer SID
Defines the area subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all areas in the working case.
SID >= 0
valid area subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem areas to include (input; 1 by de-
fault).
FLAG = 1
for only subsystem areas with at least one ac
bus assigned to them.
FLAG = 2
for subsystem areas with any equipment (ac
buses, loads, and/or dc buses) assigned to
them.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the area quantities desired
(input; no default allowed).
'PDES'
Desired net active power interchange leaving
the area, in MW
'PTOL'
Interchange tolerance bandwidth, in MW
'PLOAD'
Total active power load on buses in the area,
in MW
'QLOAD'
Total reactive power load on buses in the
area, in Mvar
'PLOADLD'
Total active power load of loads in the area, in
MW
'QLOADLD'
Total reactive power load of loads in the area,
in Mvar
'PGEN'
Total active power generation on buses in the
area, in MW
'QGEN'
Total reactive power generation on buses in
the area, in Mvar
'PLOSS'
Total active power losses assigned to the area,
in MW
'QLOSS'
Total reactive power losses assigned to the
area, in Mvar
'PXFRMAG'
Total active power to transformer magnetiz-
ing admittance for winding 1 buses in the
area, in MW
'QXFRMAG'
Total reactive power to transformer magne-
tizing admittance for winding 1 buses in the
area, in MVar
'PINT'
Total active power net interchange from the
area, in MW
'QINT'
Total reactive power net interchange from the
area, in Mvar
'O_PDES'
Desired net active power interchange leaving
the area (units determined by power output
option)
'O_PTOL'
Interchange tolerance bandwidth (units de-
termined by power output option)
'O_PLOAD'
Total active power load on buses in the area
(units determined by power output option)
'O_QLOAD'
Total reactive power load on buses in the area
(units determined by power output option)
'O_PLOADLD'
Total active power load of loads in the area
(units determined by power output option)
'O_QLOADLD'
Total reactive power load of loads in the area
(units determined by power output option)
'O_PGEN'
Total active power generation on buses in the
area (units determined by power output op-
tion)
'O_QGEN'
Total reactive power generation on buses in
the area (units determined by power output
option)
'O_PLOSS'
Total active power losses assigned to the area
(units determined by power output option)
'O_QLOSS'
Total reactive power losses assigned to the
area (units determined by power output op-
tion)
'O_PXFRMAG'
Total active power to transformer magnetiz-
ing admittance for winding 1 buses in the
area (units determined by power output op-
tion)
'O_QXFRMAG'
Total reactive power to transformer magne-
tizing admittance for winding 1 buses in the
area (units determined by power output op-
tion)
'O_PINT'
Total active power net interchange from the
area (units determined by power output op-
tion)
'O_QINT'
Total reactive power net interchange from the
area (units determined by power output op-
tion)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of AREAS returned by the
GET_AREA_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer AREAS
number of elements in each column of RARRAY that are set by
this API. AREAS is identical to the value of AREAS returned by the
GET_AREA_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AAREATYPES

**Python syntax**: `ierr, types = aareatypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the area data family
(aAreaInt, aAreaReal, aAreaCplx and aAreaChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = aareatypes(string)
Fortran command syntax:
CALL GET_AREA_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the area data family (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
area data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## AOWNERCHAR

**Python syntax**: `ierr, carray = aownerchar(sid, flag, string)`

13.25. Owner Data
The owner data family of subsystem data retrieval APIs returns arrays of data for owners in a specified owner
subsystem. One of the input items to each API allows the user to elect either to retrieve data for owners
with any ac buses, loads, machines, induction machines, branches, FACTS devices, VSC dc lines, or dc buses
assigned to them, or to restrict the array entries to data for owners with at least one ac bus assigned to them.
Data for subsystem owners is returned from all APIs in the owner data family in the same order: ascending
owner number order.
13.25.1. AOWNERCHAR
Use this API to return an array of character values for subsystem owners.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, carray = aownerchar(sid, flag, string)
Fortran command syntax:
CALL GET_OWNER_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,OWNERS,IERR)
Where:
Integer SID
Defines the owner subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all owners in the working case.
SID >= 0
valid owner subsystem identifier. Valid sub-
system identifiers range from 0 to 11. Subsys-
tem SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem owners to include (input; 1 by de-
fault).
FLAG = 1
for only subsystem owners with at least one
ac bus assigned to them.
FLAG = 2
for subsystem owners with any equipment
(ac buses, loads, machines, ac branches, FAC-
TS devices, VSC dc lines and/or dc buses) as-
signed to them.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the owner quantities desired
(input; no default allowed).
'OWNERNAME'
Owner name (12 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of OWNERS returned by the
GET_OWNER_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer OWNERS
number of elements in each column of CARRAY that are set by this
API. OWNERS is identical to the value of OWNERS returned by the
GET_OWNER_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AOWNERCOUNT

**Python syntax**: `ierr, owners = aownercount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the owner data family.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, owners = aownercount(sid, flag)
Fortran command syntax:
CALL GET_OWNER_COUNT(SID, FLAG, OWNERS, IERR)
Where:
Integer SID
Defines the owner subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all owners in the working case.
SID >= 0
valid owner subsystem identifier. Valid sub-
system identifiers range from 0 to 11. Subsys-
tem SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem owners to include (input; 1 by de-
fault).
FLAG = 1
for only subsystem owners with at least one
ac bus assigned to them.
FLAG = 2
for subsystem owners with any equipment
(ac buses, loads, machines, ac branches, FAC-
TS devices, VSC dc lines and/or dc buses) as-
signed to them.
Integer OWNERS
number of owners in the subsystem indicated by SID that meet the
editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, OWNERS returned
IERR = 1
Working case is empty; OWNERS returned as
IERR = 2
Invalid SID value; OWNERS returned as 0
IERR = 3
Invalid FLAG value; OWNERS returned as 0

---

## AOWNERCPLX

**Python syntax**: `ierr, xarray = aownercplx(sid, flag, string)`

Use this API to return an array of complex values for subsystem owners.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, xarray = aownercplx(sid, flag, string)
Fortran command syntax:
CALL GET_OWNER_COMPLEX(SID,FLAG,NSTR,STRING,DIM,XARRAY,OWNERS,IERR)
Where:
Integer SID
Defines the owner subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all owners in the working case.
SID >= 0
valid owner subsystem identifier. Valid sub-
system identifiers range from 0 to 11. Subsys-
tem SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem owners to include (input; 1 by de-
fault).
FLAG = 1
for only subsystem owners with at least one
ac bus assigned to them.
FLAG = 2
for subsystem owners with any equipment
(ac buses, loads, machines, ac branches, FAC-
TS devices, VSC dc lines and/or dc buses) as-
signed to them.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the owner quantities desired
(input; no default allowed).
'PQLOAD'
Total complex load on the owner's buses (in
MW and Mvar)
'PQLOADLD'
Total complex load of the owner's loads (in
MW and Mvar)
'PQGEN'
Total complex generation on the owner's bus-
es (in MW and Mvar)
'PQGENMC'
Total complex generation on the owner's ma-
chines (in MW and Mvar)
'PQLOSS'
Total complex losses assigned to the owner
(in MW and Mvar)
'PQXFRMAG'
Total complex power to transformer magne-
tizing admittance assigned to the owner (in
MW and Mvar)
'O_PQLOAD'
Total complex load on the owner's buses
(units determined by power output option)
'O_PQLOADLD'
Total complex load of the owner's loads (units
determined by power output option)
'O_PQGEN'
Total complex generation on the owner's bus-
es (units determined by power output option)
'O_PQGENMC'
Total complex generation on the owner's ma-
chines (units determined by power output op-
tion)
'O_PQLOSS'
Total complex losses assigned to the owner
(units determined by power output option)
'O_PQXFRMAG'
Total complex power to transformer mag-
netizing admittance assigned to the owner
(units determined by power output option)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of OWNERS returned by the
GET_OWNER_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer OWNERS
number of elements in each column of XARRAY that are set by this
API. OWNERS is identical to the value of OWNERS returned by the
GET_OWNER_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AOWNERINT

**Python syntax**: `ierr, iarray = aownerint(sid, flag, string)`

Use this API to return an array of integer values for subsystem owners.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, iarray = aownerint(sid, flag, string)
Fortran command syntax:
CALL GET_OWNER_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,OWNERS,IERR)
Where:
Integer SID
Defines the owner subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all owners in the working case.
SID >= 0
valid owner subsystem identifier. Valid sub-
system identifiers range from 0 to 11. Subsys-
tem SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem owners to include (input; 1 by de-
fault).
FLAG = 1
for only subsystem owners with at least one
ac bus assigned to them.
FLAG = 2
for subsystem owners with any equipment
(ac buses, loads, machines, ac branches, FAC-
TS devices, VSC dc lines and/or dc buses) as-
signed to them.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the owner quantities desired
(input; no default allowed).
'NUMBER'
Owner number
'BUSES'
Number of ac buses assigned to the owner
'LOADS'
Number of loads assigned to the owner
'MACHINES'
Number of machine ownership specifications
for the owner
'INDMACS'
Number of induction machines assigned to
the owner
'BRANCHES'
Number of branch ownership specifications
for the owner
'FACTS'
Number of FACTS devices assigned to the
owner
'VSCDCLINES'
Number of VSC dc line ownership specifica-
tions for the owner
'DCBUSES'
Number of dc buses assigned to the owner
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of OWNERS returned by the
GET_OWNER_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer OWNERS
number of elements in each column of IARRAY that are set by this
API. OWNERS is identical to the value of OWNERS returned by the
GET_OWNER_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AOWNERREAL

**Python syntax**: `ierr, rarray = aownerreal(sid, flag, string)`

Use this API to return an array of real values for subsystem owners.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, rarray = aownerreal(sid, flag, string)
Fortran command syntax:
CALL GET_OWNER_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,OWNERS,IERR)
Where:
Integer SID
Defines the owner subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all owners in the working case.
SID >= 0
valid owner subsystem identifier. Valid sub-
system identifiers range from 0 to 11. Subsys-
tem SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem owners to include (input; 1 by de-
fault).
FLAG = 1
for only subsystem owners with at least one
ac bus assigned to them.
FLAG = 2
for subsystem owners with any equipment
(ac buses, loads, machines, ac branches, FAC-
TS devices, VSC dc lines and/or dc buses) as-
signed to them.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the owner quantities desired
(input; no default allowed).
'PLOAD'
Total active power load on the owner's buses,
in MW
'QLOAD'
Total reactive power load on the owner's bus-
es, in Mvar
'PLOADLD'
Total active power load of the owner's loads,
in MW
'QLOADLD'
Total reactive power load of the owner's
loads, in Mvar
'PGEN'
Total active power generation on the owner's
buses, in Mw
'QGEN'
Total reactive power generation on the own-
er's buses, in Mvar
'PGENMC'
Total active power generation on the owner's
machines, in MW
'QGENMC'
Total reactive power generation on the own-
er's machines, in Mvar
'PLOSS'
Total active power losses assigned to the
owner, in MW
'QLOSS'
Total reactive power losses assigned to the
owner, in Mvar
'PXFRMAG'
Total active power to transformer magnetiz-
ing admittance assigned to the owner, in MW
'QXFRMAG'
Total reactive power to transformer magne-
tizing admittance assigned to the owner, in
MVar
'O_PLOAD'
Total active power load on the owner's buses
(units determined by power output option)
'O_QLOAD'
Total reactive power load on the owner's bus-
es (units determined by power output option)
'O_PLOADLD'
Total active power load of the owner's loads
(units determined by power output option)
'O_QLOADLD'
Total reactive power load of the owner's loads
(units determined by power output option)
'O_PGEN'
Total active power generation on the owner's
buses (units determined by power output op-
tion)
'O_QGEN'
Total reactive power generation on the own-
er's buses (units determined by power output
option)
'O_PGENMC'
Total active power generation on the owner's
machines (units determined by power output
option)
'O_QGENMC'
Total reactive power generation on the own-
er's machines (units determined by power
output option)
'O_PLOSS'
Total active power losses assigned to the
owner (units determined by power output op-
tion)
'O_QLOSS'
Total reactive power losses assigned to the
owner (units determined by power output op-
tion)
'O_PXFRMAG'
Total active power to transformer magnetiz-
ing admittance assigned to the owner (units
determined by power output option)
'O_QXFRMAG'
Total reactive power to transformer magnetiz-
ing admittance assigned to the owner (units
determined by power output option)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of OWNERS returned by the
GET_OWNER_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer OWNERS
number of elements in each column of RARRAY that are set by this
API. OWNERS is identical to the value of OWNERS returned by the
GET_OWNER_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AOWNERTYPES

**Python syntax**: `ierr, types = aownertypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of speci-
fied STRING values that are valid input values to any of the data retrieval routines of the owner data family
(aOwnerInt, aOwnerReal, aOwnerCplx and aOwnerChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = aownertypes(string)
Fortran command syntax:
CALL GET_OWNER_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the owner data family (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
owner data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## AZONECHAR

**Python syntax**: `ierr, carray = azonechar(sid, flag, string)`

13.26. Zone Data
The zone data family of subsystem data retrieval APIs returns arrays of data for zones in a specified zone
subsystem. One of the input items to each API allows the user to elect either to retrieve data for zones with
any ac buses, loads, induction machines, or dc buses assigned to them, or to restrict the array entries to data
for zones with at least one ac bus assigned to them.
Data for subsystem zones is returned from all APIs in the zone data family in the same order: ascending zone
number order.
13.26.1. AZONECHAR
Use this API to return an array of character values for subsystem zones.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, carray = azonechar(sid, flag, string)
Fortran command syntax:
CALL GET_ZONE_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,ZONES,IERR)
Where:
Integer SID
Defines the zone subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all zones in the working case.
SID >= 0
valid zone subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem zones to include (input; 1 by de-
fault).
FLAG = 1
for only subsystem zones with at least one ac
bus assigned to them.
FLAG = 2
for subsystem zones with any equipment (ac
buses, loads, and/or dc buses) assigned to
them.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the zone quantities desired
(input; no default allowed).
'ZONENAME'
Zone name (12 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of ZONES returned by the
GET_ZONE_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer ZONES
number of elements in each column of CARRAY that are set by
this API. ZONES is identical to the value of ZONES returned by the
GET_ZONE_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AZONECOUNT

**Python syntax**: `ierr, zones = azonecount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the zone data family.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, zones = azonecount(sid, flag)
Fortran command syntax:
CALL GET_ZONE_COUNT(SID, FLAG, ZONES, IERR)
Where:
Integer SID
Defines the zone subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all zones in the working case.
SID >= 0
valid zone subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem zones to include (input; 1 by de-
fault).
FLAG = 1
for only subsystem zones with at least one ac
bus assigned to them.
FLAG = 2
for subsystem zones with any equipment (ac
buses, loads, and/or dc buses) assigned to
them.
Integer ZONES
number of zones in the subsystem indicated by SID that meet the
editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, ZONES returned
IERR = 1
Working case is empty; ZONES returned as 0
IERR = 2
Invalid SID value; ZONES returned as 0
IERR = 3
Invalid FLAG value; ZONES returned as 0

---

## AZONECPLX

**Python syntax**: `ierr, xarray = azonecplx(sid, flag, string)`

Use this API to return an array of complex values for subsystem zones.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, xarray = azonecplx(sid, flag, string)
Fortran command syntax:
CALL GET_ZONE_COMPLEX(SID,FLAG,NSTR,STRING,DIM,XARRAY,ZONES,IERR)
Where:
Integer SID
Defines the zone subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all zones in the working case.
SID >= 0
valid zone subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem zones to include (input; 1 by de-
fault).
FLAG = 1
for only subsystem zones with at least one ac
bus assigned to them.
FLAG = 2
for subsystem zones with any equipment (ac
buses, loads, and/or dc buses) assigned to
them.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the zone quantities desired
(input; no default allowed).
'PQLOAD'
Total complex load on buses in the zone (in
MW and Mvar)
'PQLOADLD'
Total complex load of loads in the zone (in
MW and Mvar)
'PQGEN'
Total complex generation on buses in the
zone (in MW and Mvar)
'PQLOSS'
Total complex losses assigned to the zone (in
MW and Mvar)
'PQXFRMAG'
Total complex power to transformer magne-
tizing admittance for winding 1 buses in the
zone (in MW and Mvar)
'PQINT'
Total complex net interchange from the zone
(in MW and Mvar)
'O_PQLOAD'
Total complex load on buses in the zone
(units determined by power output option)
'O_PQLOADLD'
Total complex load of loads in the zone (units
determined by power output option)
'O_PQGEN'
Total complex generation on buses in the
zone (units determined by power output op-
tion)
'O_PQLOSS'
Total complex losses assigned to the zone
(units determined by power output option)
'O_PQXFRMAG'
Total complex power to transformer magne-
tizing admittance for winding 1 buses in the
zone (units determined by power output op-
tion)
'O_PQINT'
Total complex net interchange from the zone
(units determined by power output option)
Integer DIM
number of elements in each column of the array XARRAY. DIM
must be as least as large as the value of ZONES returned by the
GET_ZONE_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer ZONES
number of elements in each column of XARRAY that are set by
this API. ZONES is identical to the value of ZONES returned by the
GET_ZONE_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AZONEINT

**Python syntax**: `ierr, iarray = azoneint(sid, flag, string)`

Use this API to return an array of integer values for subsystem zones.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, iarray = azoneint(sid, flag, string)
Fortran command syntax:
CALL GET_ZONE_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,ZONES,IERR)
Where:
Integer SID
Defines the zone subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all zones in the working case.
SID >= 0
valid zone subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem zones to include (input; 1 by de-
fault).
FLAG = 1
for only subsystem zones with at least one ac
bus assigned to them.
FLAG = 2
for subsystem zones with any equipment (ac
buses, loads, and/or dc buses) assigned to
them.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the zone quantities desired
(input; no default allowed).
'NUMBER'
Zone number
'BUSES'
Number of ac buses assigned to the zone
'LOADS'
Number of loads assigned to the zone
'INDMACS'
Number of induction machines assigned to
the zone
'DCBUSES'
Number of dc buses assigned to the zone
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of ZONES returned by the
GET_ZONE_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer ZONES
number of elements in each column of IARRAY that are set by
this API. ZONES is identical to the value of ZONES returned by the
GET_ZONE_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AZONEREAL

**Python syntax**: `ierr, rarray = azonereal(sid, flag, string)`

Use this API to return an array of real values for subsystem zones.
This API routine was first introduced in release 30.3.0.
Python command syntax:
ierr, rarray = azonereal(sid, flag, string)
Fortran command syntax:
CALL GET_ZONE_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,ZONES,IERR)
Where:
Integer SID
Defines the zone subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all zones in the working case.
SID >= 0
valid zone subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem zones to include (input; 1 by de-
fault).
FLAG = 1
for only subsystem zones with at least one ac
bus assigned to them.
FLAG = 2
for subsystem zones with any equipment (ac
buses, loads, and/or dc buses) assigned to
them.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the zone quantities desired
(input; no default allowed).
'PLOAD'
Total active power load on buses in the zone,
in MW
'QLOAD'
Total reactive power load on buses in the
zone, in Mvar
'PLOADLD'
Total active power load of loads in the zone,
in MW
'QLOADLD'
Total reactive power load of loads in the zone,
in Mvar
'PGEN'
Total active power generation on buses in the
zone, in MW
'QGEN'
Total reactive power generation on buses in
the zone, in Mvar
'PLOSS'
Total active power losses assigned to the
zone, in MW
'QLOSS'
Total reactive power losses assigned to the
zone, in Mvar
'PXFRMAG'
Total active power to transformer magnetiz-
ing admittance for winding 1 buses in the
zone, in MW
'QXFRMAG'
Total reactive power to transformer magne-
tizing admittance for winding 1 buses in the
zone, in MVar
'PINT'
Total active power net interchange from the
zone, in MW
'QINT'
Total reactive power net interchange from the
zone, in Mvar
'O_PLOAD'
Total active power load on buses in the zone
(units determined by power output option)
'O_QLOAD'
Total reactive power load on buses in the
zone (units determined by power output op-
tion)
'O_PLOADLD'
Total active power load of loads in the zone
(units determined by power output option)
'O_QLOADLD'
Total reactive power load of loads in the zone
(units determined by power output option)
'O_PGEN'
Total active power generation on buses in the
zone (units determined by power output op-
tion)
'O_QGEN'
Total reactive power generation on buses in
the zone (units determined by power output
option)
'O_PLOSS'
Total active power losses assigned to the zone
(units determined by power output option)
'O_QLOSS'
Total reactive power losses assigned to the
zone (units determined by power output op-
tion)
'O_PXFRMAG'
Total active power to transformer magnetiz-
ing admittance for winding 1 buses in the
zone (units determined by power output op-
tion)
'O_QXFRMAG'
Total reactive power to transformer magne-
tizing admittance for winding 1 buses in the
zone (units determined by power output op-
tion)
'O_PINT'
Total active power net interchange from the
zone (units determined by power output op-
tion)
'O_QINT'
Total reactive power net interchange from the
zone (units determined by power output op-
tion)
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of ZONES returned by the
GET_ZONE_COUNT API when it is called with the same values speci-
fied for SID and FLAG (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer ZONES
number of elements in each column of RARRAY that are set by
this API. ZONES is identical to the value of ZONES returned by the
GET_ZONE_COUNT API when it is called with the same values speci-
fied for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AZONETYPES

**Python syntax**: `ierr, types = azonetypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the zone data family
(aZoneInt, aZoneReal, aZoneCplx and aZoneChar).
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, types = azonetypes(string)
Fortran command syntax:
CALL GET_ZONE_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the zone data family (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
zone data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## AINDMACBUSCHAR

**Python syntax**: `ierr, carray = aindmacbuschar(sid, flag, string)`

13.27. Induction Machine Bus Data
The induction machine bus data family of subsystem data retrieval API routines returns arrays of data for
buses in a specified subsystem. One of the input items to each API routine allows the user to elect either to
retrieve data for all subsystem buses, or to restrict the array entries to data for a subset of buses according
to their bus and/or induction machine configuration and statuses.
Data for subsystem buses is returned from all API routines in the induction machine bus data family in the
same order: ascending bus number order or alphabetic extended bus name order, according to the bus output
option setting in effect at the time the API routine is referenced.
13.27.1. AINDMACBUSCHAR
Use this API routine to return an array of character values for subsystem buses.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, carray = aindmacbuschar(sid, flag, string)
Fortran command syntax:
CALL GET_IND_MAC_BUS_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API routine to assume a subsys-
tem containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for all in-service subsystem buses (type code
1, 2 or 3) with at least one in-service induc-
tion machine.
FLAG = 2
for all in-service subsystem buses (type code
1, 2 or 3) with at least one induction ma-
chine, even if all induction machines at the
bus are out-of-service.
FLAG = 3
for all in-service subsystem buses (type code
1, 2 or 3), including those that have no induc-
tion machines at the bus.
FLAG = 4
for all subsystem buses with at least one in-
duction machine, even if all induction ma-
chines at the bus are out-of-service.
FLAG = 5
for all subsystem buses, including those that
have no induction machines at the bus.
FLAG = 10
for all in-service subsystem buses (type code
1, 2 or 3) with at least one in-service induc-
tion generator.
FLAG = 11
for all in-service subsystem buses (type code
1, 2 or 3) with at least one induction genera-
tor, even if all induction generators at the bus
are out-of-service.
FLAG = 12
for all subsystem buses with at least one in-
duction generator, even if all induction gener-
ators at the bus are out-of-service.
FLAG = 20
for all in-service subsystem buses (type code
1, 2 or 3) with at least one in-service induc-
tion motor.
FLAG = 21
for all in-service subsystem buses (type code
1, 2 or 3) with at least one induction motor,
even if all induction motors at the bus are
out-of-service.
FLAG = 22
for all subsystem buses with at least one in-
duction motor, even if all induction motors at
the bus are out-of-service.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or induction ma-
chine quantities desired (input; no default allowed).
'NAME'
Bus name (12 characters).
'EXNAME'
Extended bus name (18 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM must
be as least as large as the value of BUSES returned by the aInd-
MacBusCount API routine when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of CARRAY that are set by this
API routine. BUSES is identical to the value of BUSES returned by the
aIndMacBusCount API routine when it is called with the same values
specified for SID and FLAG (output).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AINDMACBUSCOUNT

**Python syntax**: `ierr, buses = aindmacbuscount(sid, flag)`

Use this API routine to obtain the number of array entries required to accommodate the data to be re-
turned by the remaining members of the induction machine bus data family.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, buses = aindmacbuscount(sid, flag)
Fortran command syntax:
CALL GET_IND_MAC_BUS_COUNT(SID, FLAG, BUSES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API routine to assume a subsys-
tem containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for all in-service subsystem buses (type code
1, 2 or 3) with at least one in-service induc-
tion machine.
FLAG = 2
for all in-service subsystem buses (type code
1, 2 or 3) with at least one induction ma-
chine, even if all induction machines at the
bus are out-of-service.
FLAG = 3
for all in-service subsystem buses (type code
1, 2 or 3), including those that have no induc-
tion machines at the bus.
FLAG = 4
for all subsystem buses with at least one in-
duction machine, even if all induction ma-
chines at the bus are out-of-service.
FLAG = 5
for all subsystem buses, including those that
have no induction machines at the bus.
FLAG = 10
for all in-service subsystem buses (type code
1, 2 or 3) with at least one in-service induc-
tion generator.
FLAG = 11
for all in-service subsystem buses (type code
1, 2 or 3) with at least one induction genera-
tor, even if all induction generators at the bus
are out-of-service.
FLAG = 12
for all subsystem buses with at least one in-
duction generator, even if all induction gener-
ators at the bus are out-of-service.
FLAG = 20
for all in-service subsystem buses (type code
1, 2 or 3) with at least one in-service induc-
tion motor.
FLAG = 21
for all in-service subsystem buses (type code
1, 2 or 3) with at least one induction motor,
even if all induction motors at the bus are
out-of-service.
FLAG = 22
for all subsystem buses with at least one in-
duction motor, even if all induction motors at
the bus are out-of-service.
Integer BUSES
number of buses in the subsystem indicated by SID that meet the
editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty; BUSES returned as 0
IERR = 2
Invalid SID value; BUSES returned as 0
IERR = 3
Invalid FLAG value; BUSES returned as 0

---

## AINDMACBUSCPLX

**Python syntax**: `ierr, xarray = aindmacbuscplx(sid, flag, string)`

Use this API routine to return an array of complex values for subsystem buses.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, xarray = aindmacbuscplx(sid, flag, string)
Fortran command syntax:
CALL GET_IND_MAC_BUS_COMPLEX(SID, FLAG, NSTR, STRING, DIM, XARRAY, BUSES,
IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API routine to assume a subsys-
tem containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for all in-service subsystem buses (type code
1, 2 or 3) with at least one in-service induc-
tion machine.
FLAG = 2
for all in-service subsystem buses (type code
1, 2 or 3) with at least one induction ma-
chine, even if all induction machines at the
bus are out-of-service.
FLAG = 3
for all in-service subsystem buses (type code
1, 2 or 3), including those that have no induc-
tion machines at the bus.
FLAG = 4
for all subsystem buses with at least one in-
duction machine, even if all induction ma-
chines at the bus are out-of-service.
FLAG = 5
for all subsystem buses, including those that
have no induction machines at the bus.
FLAG = 10
for all in-service subsystem buses (type code
1, 2 or 3) with at least one in-service induc-
tion generator.
FLAG = 11
for all in-service subsystem buses (type code
1, 2 or 3) with at least one induction genera-
tor, even if all induction generators at the bus
are out-of-service.
FLAG = 12
for all subsystem buses with at least one in-
duction generator, even if all induction gener-
ators at the bus are out-of-service.
FLAG = 20
for all in-service subsystem buses (type code
1, 2 or 3) with at least one in-service induc-
tion motor.
FLAG = 21
for all in-service subsystem buses (type code
1, 2 or 3) with at least one induction motor,
even if all induction motors at the bus are
out-of-service.
FLAG = 22
for all subsystem buses with at least one in-
duction motor, even if all induction motors at
the bus are out-of-service.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or induction ma-
chine quantities desired (input; no default allowed).
'VOLTAGE'
Actual bus voltage, in pu, rectangular coordi-
nates
'TOTAL'
Flow from the bus to the in-service induction
machines at the bus (in MW and Mvar)
'MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (in
MW and Mvar)
'O_TOTAL'
Flow from the bus to the in-service induction
machines at the bus (units determined by
power output options)
'O_MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (units
determined by power output options)
Integer DIM
number of elements in each column of the array XARRAY. DIM must
be as least as large as the value of BUSES returned by the aInd-
MacBusCount API routine when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of XARRAY that are set by this
API routine. BUSES is identical to the value of BUSES returned by the
aIndMacBusCount API routine when it is called with the same values
specified for SID and FLAG (output).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AINDMACBUSINT

**Python syntax**: `ierr, iarray = aindmacbusint(sid, flag, string)`

Use this API routine to return an array of integer values for subsystem buses.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, iarray = aindmacbusint(sid, flag, string)
Fortran command syntax:
CALL GET_IND_MAC_BUS_INTEGER(SID, FLAG, NSTR, STRING, DIM, IARRAY, BUSES,
IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API routine to assume a subsys-
tem containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for all in-service subsystem buses (type code
1, 2 or 3) with at least one in-service induc-
tion machine.
FLAG = 2
for all in-service subsystem buses (type code
1, 2 or 3) with at least one induction ma-
chine, even if all induction machines at the
bus are out-of-service.
FLAG = 3
for all in-service subsystem buses (type code
1, 2 or 3), including those that have no induc-
tion machines at the bus.
FLAG = 4
for all subsystem buses with at least one in-
duction machine, even if all induction ma-
chines at the bus are out-of-service.
FLAG = 5
for all subsystem buses, including those that
have no induction machines at the bus.
FLAG = 10
for all in-service subsystem buses (type code
1, 2 or 3) with at least one in-service induc-
tion generator.
FLAG = 11
for all in-service subsystem buses (type code
1, 2 or 3) with at least one induction genera-
tor, even if all induction generators at the bus
are out-of-service.
FLAG = 12
for all subsystem buses with at least one in-
duction generator, even if all induction gener-
ators at the bus are out-of-service.
FLAG = 20
for all in-service subsystem buses (type code
1, 2 or 3) with at least one in-service induc-
tion motor.
FLAG = 21
for all in-service subsystem buses (type code
1, 2 or 3) with at least one induction motor,
even if all induction motors at the bus are
out-of-service.
FLAG = 22
for all subsystem buses with at least one in-
duction motor, even if all induction motors at
the bus are out-of-service.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or induction ma-
chine quantities desired (input; no default allowed).
'NUMBER'
Bus number
'TYPE'
Bus type code
'AREA'
Bus area number
'ZONE'
Bus zone number
'OWNER'
Bus owner number
'DUMMY'
Returns 1 if the bus is a dummy bus of a mul-
tisection line, or 0 if it is not
'STATUS'
Inferred induction machine status. Returns 1
if the bus type code is 1, 2 or 3, and at least
one in-service induction machine is present
or 0 otherwise
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of BUSES returned by the aInd-
MacBusCount API routine when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of IARRAY that are set by this
API routine. BUSES is identical to the value of BUSES returned by the
aIndMacBusCount API routine when it is called with the same values
specified for SID and FLAG (output).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AINDMACBUSREAL

**Python syntax**: `ierr, rarray = aindmacbusreal(sid, flag, string)`

Use this API routine to return an array of real values for subsystem buses.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, rarray = aindmacbusreal(sid, flag, string)
Fortran command syntax:
CALL GET_IND_MAC_BUS_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,BUSES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API routine to assume a subsys-
tem containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem buses to include (input; 1 by de-
fault).
FLAG = 1
for all in-service subsystem buses (type code
1, 2 or 3) with at least one in-service induc-
tion machine.
FLAG = 2
for all in-service subsystem buses (type code
1, 2 or 3) with at least one induction ma-
chine, even if all induction machines at the
bus are out-of-service.
FLAG = 3
for all in-service subsystem buses (type code
1, 2 or 3), including those that have no induc-
tion machines at the bus.
FLAG = 4
for all subsystem buses with at least one in-
duction machine, even if all induction ma-
chines at the bus are out-of-service.
FLAG = 5
for all subsystem buses, including those that
have no induction machines at the bus.
FLAG = 10
for all in-service subsystem buses (type code
1, 2 or 3) with at least one in-service induc-
tion generator.
FLAG = 11
for all in-service subsystem buses (type code
1, 2 or 3) with at least one induction genera-
tor, even if all induction generators at the bus
are out-of-service.
FLAG = 12
for all subsystem buses with at least one in-
duction generator, even if all induction gener-
ators at the bus are out-of-service.
FLAG = 20
for all in-service subsystem buses (type code
1, 2 or 3) with at least one in-service induc-
tion motor.
FLAG = 21
for all in-service subsystem buses (type code
1, 2 or 3) with at least one induction motor,
even if all induction motors at the bus are
out-of-service.
FLAG = 22
for all subsystem buses with at least one in-
duction motor, even if all induction motors at
the bus are out-of-service.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or induction ma-
chine quantities desired (input; no default allowed).
'BASE'
Bus base voltage, in kV
'PU'
Actual bus voltage magnitude, in pu
'KV'
Actual bus voltage magnitude, in kV (in pu if
base voltage is 0.0)
'ANGLE'
Bus voltage phase angle, in radians
'ANGLED'
Bus voltage phase angle, in degrees
'TOTAL'
Flow from the bus to the in-service induction
machines at the bus, in MVA
'MISMATCH'
Bus mismatch (0.0 if bus type code > 3), in
MVA
'O_TOTAL'
Flow from the bus to the in-service induction
machines at the bus (units determined by
power output options)
'O_MISMATCH'
Bus mismatch (0.0 if bus type code > 3) (units
determined by power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM must
be as least as large as the value of BUSES returned by the aInd-
MacBusCount API routine when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Integer BUSES
number of elements in each column of RARRAY that are set by this
API routine. BUSES is identical to the value of BUSES returned by the
aIndMacBusCount API routine when it is called with the same values
specified for SID and FLAG (output).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AINDMACBUSTYPES

**Python syntax**: `ierr, types = aindmacbustypes(string)`

Use this API routine to return an array of character values indicating the data types corresponding to a set
of specified STRING values that are valid input values to any of the data retrieval routines of the induction
machine bus data family (aIndMacBusInt, aIndMacBusReal, aIndMacBusCplx and aIndMacBusChar).
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, types = aindmacbustypes(string)
Fortran command syntax:
CALL GET_IND_MAC_BUS_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the induction machine bus data family (input; no default
allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
induction machine bus data family (1 < n <
NSTR)
IERR = 99
Invalid NSTR value

---

## AINDMACCHAR

**Python syntax**: `ierr, carray = aindmacchar(sid, flag, string)`

13.28. Induction Machine Data
The induction machine data family of subsystem data retrieval API routines returns arrays of data for induc-
tion machines in a specified subsystem. One of the input items to each API routine allows the user to elect
either to retrieve data for all subsystem induction machines, or to restrict the array entries to data for a subset
of induction machines according to their bus and/or induction machine configuration and statuses.
Data for subsystem induction machines is returned from all API routines in the induction machine data family
in the same order: ascending bus number order or alphabetic extended bus name order, according to the
bus output option setting in effect at the time the API routine is referenced; multiple induction machines at
the same bus are in ascending induction machine identifier order.
13.28.1. AINDMACCHAR
Use this API routine to return an array of character values for subsystem induction machines.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, carray = aindmacchar(sid, flag, string)
Fortran command syntax:
CALL GET_IND_MAC_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,MACHS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API routine to assume a subsys-
tem containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem induction machines to include (in-
put; 1 by default).
FLAG = 1
for all in-service induction machines at in-ser-
vice subsystem buses (type code 1, 2 or 3).
FLAG = 2
for all induction machines at in-service sub-
system buses (type code 1, 2 or 3).
FLAG = 3
for all in-service induction machines at sub-
system buses, even if the bus to which it is
connected is out-of-service (type code 4).
FLAG = 4
for all induction machines at all subsystem
buses.
FLAG = 11
for all in-service induction generators at in-
service subsystem buses (type code 1, 2 or 3).
FLAG = 12
all induction generators at in-service subsys-
tem buses (type code 1, 2 or 3).
FLAG = 13
for all in-service induction generators at sub-
system buses, even if the bus to which it is
connected is out-of-service (type code 4).
FLAG = 14
for all induction generators at all subsystem
buses.
FLAG = 21
for all in-service induction motors at in-ser-
vice subsystem buses (type code 1, 2 or 3).
FLAG = 22
all induction motors at in-service subsystem
buses (type code 1, 2 or 3).
FLAG = 23
for all in-service induction motors at subsys-
tem buses, even if the bus to which it is con-
nected is out-of-service (type code 4).
FLAG = 24
for all induction motors at all subsystem bus-
es.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or induction ma-
chine quantities desired (input; no default allowed).
'ID'
Induction machine identifier (2 characters).
'NAME'
Bus name (12 characters).
'EXNAME'
Extended bus name (18 characters).
'IMNAME'
induction machine name description (40
characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM must
be as least as large as the value of MACHS returned by the aIndMac-
Count API routine when it is called with the same values specified for
SID and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer MACHS
number of elements in each column of CARRAY that are set by this
API routine. MACHS is identical to the value of MACHS returned by
the aIndMacCount API routine when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## AINDMACCOUNT

**Python syntax**: `ierr, machs = aindmaccount(sid, flag)`

Use this API routine to obtain the number of array entries required to accommodate the data to be re-
turned by the remaining members of the induction machine data family.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, machs = aindmaccount(sid, flag)
Fortran command syntax:
CALL GET_IND_MAC_COUNT(SID, FLAG, MACHS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API routine to assume a subsys-
tem containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem induction machines to include (in-
put; 1 by default).
FLAG = 1
for all in-service induction machines at in-ser-
vice subsystem buses (type code 1, 2 or 3).
FLAG = 2
for all induction machines at in-service sub-
system buses (type code 1, 2 or 3).
FLAG = 3
for all in-service induction machines at sub-
system buses, even if the bus to which it is
connected is out-of-service (type code 4).
FLAG = 4
for all induction machines at all subsystem
buses.
FLAG = 11
for all in-service induction generators at in-
service subsystem buses (type code 1, 2 or 3).
FLAG = 12
all induction generators at in-service subsys-
tem buses (type code 1, 2 or 3).
FLAG = 13
for all in-service induction generators at sub-
system buses, even if the bus to which it is
connected is out-of-service (type code 4).
FLAG = 14
for all induction generators at all subsystem
buses.
FLAG = 21
for all in-service induction motors at in-ser-
vice subsystem buses (type code 1, 2 or 3).
FLAG = 22
all induction motors at in-service subsystem
buses (type code 1, 2 or 3).
FLAG = 23
for all in-service induction motors at subsys-
tem buses, even if the bus to which it is con-
nected is out-of-service (type code 4).
FLAG = 24
for all induction motors at all subsystem bus-
es.
Integer MACHS
number of induction machines in the subsystem indicated by SID that
meet the editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty; MACHS returned as 0
IERR = 2
Invalid SID value; MACHS returned as 0
IERR = 3
Invalid FLAG value; MACHS returned as 0

---

## AINDMACCPLX

**Python syntax**: `ierr, xarray = aindmaccplx(sid, flag, string)`

Use this API routine to return an array of complex values for subsystem induction machines.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, xarray = aindmaccplx(sid, flag, string)
Fortran command syntax:
CALL GET_IND_MAC_COMPLEX(SID,FLAG,NSTR,STRING,DIM,XARRAY,MACHS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API routine to assume a subsys-
tem containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem induction machines to include (in-
put; 1 by default).
FLAG = 1
for all in-service induction machines at in-ser-
vice subsystem buses (type code 1, 2 or 3).
FLAG = 2
for all induction machines at in-service sub-
system buses (type code 1, 2 or 3).
FLAG = 3
for all in-service induction machines at sub-
system buses, even if the bus to which it is
connected is out-of-service (type code 4).
FLAG = 4
for all induction machines at all subsystem
buses.
FLAG = 11
for all in-service induction generators at in-
service subsystem buses (type code 1, 2 or 3).
FLAG = 12
all induction generators at in-service subsys-
tem buses (type code 1, 2 or 3).
FLAG = 13
for all in-service induction generators at sub-
system buses, even if the bus to which it is
connected is out-of-service (type code 4).
FLAG = 14
for all induction generators at all subsystem
buses.
FLAG = 21
for all in-service induction motors at in-ser-
vice subsystem buses (type code 1, 2 or 3).
FLAG = 22
all induction motors at in-service subsystem
buses (type code 1, 2 or 3).
FLAG = 23
for all in-service induction motors at subsys-
tem buses, even if the bus to which it is con-
nected is out-of-service (type code 4).
FLAG = 24
for all induction motors at all subsystem bus-
es.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or induction ma-
chine quantities desired (input; no default allowed).
'ZA'
(RA + j XA)
'Z1'
(R1 + j X1)
'Z2'
(R2 + j X2)
'ZZERO'
Machine zero sequence fault analysis imped-
ance
'ZGROUND'
Machine zero sequence grounding imped-
ance
'PQ'
Complex power flow from the bus to the ma-
chine (in MW and Mvar)
'O_PQ'
Complex power flow from the bus to the ma-
chine (units determined by power output op-
tions)
Integer DIM
number of elements in each column of the array XARRAY. DIM must
be as least as large as the value of MACHS returned by the aIndMac-
Count API routine when it is called with the same values specified for
SID and FLAG (input; no default allowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer MACHS
number of elements in each column of XARRAY that are set by this
API routine. MACHS is identical to the value of MACHS returned by
the aIndMacCount API routine when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value
IERR = 7
Sequence data not in case (when STRING =
'ZZERO' or 'ZGROUND')

---

## AINDMACINT

**Python syntax**: `ierr, iarray = aindmacint(sid, flag, string)`

Use this API routine to return an array of integer values for subsystem induction machines.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, iarray = aindmacint(sid, flag, string)
Fortran command syntax:
CALL GET_IND_MAC_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,MACHS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API routine to assume a subsys-
tem containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem induction machines to include (in-
put; 1 by default).
FLAG = 1
for all in-service induction machines at in-ser-
vice subsystem buses (type code 1, 2 or 3).
FLAG = 2
for all induction machines at in-service sub-
system buses (type code 1, 2 or 3).
FLAG = 3
for all in-service induction machines at sub-
system buses, even if the bus to which it is
connected is out-of-service (type code 4).
FLAG = 4
for all induction machines at all subsystem
buses.
FLAG = 11
for all in-service induction generators at in-
service subsystem buses (type code 1, 2 or 3).
FLAG = 12
all induction generators at in-service subsys-
tem buses (type code 1, 2 or 3).
FLAG = 13
for all in-service induction generators at sub-
system buses, even if the bus to which it is
connected is out-of-service (type code 4).
FLAG = 14
for all induction generators at all subsystem
buses.
FLAG = 21
for all in-service induction motors at in-ser-
vice subsystem buses (type code 1, 2 or 3).
FLAG = 22
all induction motors at in-service subsystem
buses (type code 1, 2 or 3).
FLAG = 23
for all in-service induction motors at subsys-
tem buses, even if the bus to which it is con-
nected is out-of-service (type code 4).
FLAG = 24
for all induction motors at all subsystem bus-
es.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or induction ma-
chine quantities desired (input; no default allowed).
'NUMBER'
Bus number
'AREA'
Machine area assignment
'ZONE'
Machine zone assignment
'OWNER'
Machine owner assignment
'STATUS'
Machine status
'STANDARDCODE'
Machine standard code (1 for NEMA, 2 for
IEC)
'DESIGNCODE'
Machine design code (0 through 5)
'PSETCODE'
Power setpoint code (1 for mechanical, 2 for
electrical)
'BASECODE'
Machine base power code (1 for mechanical,
2 for electrical)
'TRQVARCODE'
Mechanical torque variation code (1 for sim-
ple power law, 2 for WECC model)
'CZG'
Grounding impedance data input/outout (I/O)
code (1 for per unit, 2 for ohms)
'CGR'
Grounding code (0 for an ungrounded ma-
chine, 1 for a grounded machine)
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of MACHS returned by the aIndMac-
Count API routine when it is called with the same values specified for
SID and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer MACHS
number of elements in each column of IARRAY that are set by this
API routine. MACHS is identical to the value of MACHS returned by
the aIndMacCount API routine when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value
IERR = 7
Sequence data not in case (when STRING =
'CZG' or 'CGR')

---

## AINDMACREAL

**Python syntax**: `ierr, rarray = aindmacreal(sid, flag, string)`

Use this API routine to return an array of real values for subsystem induction machines.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, rarray = aindmacreal(sid, flag, string)
Fortran command syntax:
CALL GET_IND_MAC_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,MACHS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API routine to assume a subsys-
tem containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer FLAG
a flag indicating which subsystem induction machines to include (in-
put; 1 by default).
FLAG = 1
for all in-service induction machines at in-ser-
vice subsystem buses (type code 1, 2 or 3).
FLAG = 2
for all induction machines at in-service sub-
system buses (type code 1, 2 or 3).
FLAG = 3
for all in-service induction machines at sub-
system buses, even if the bus to which it is
connected is out-of-service (type code 4).
FLAG = 4
for all induction machines at all subsystem
buses.
FLAG = 11
for all in-service induction generators at in-
service subsystem buses (type code 1, 2 or 3).
FLAG = 12
all induction generators at in-service subsys-
tem buses (type code 1, 2 or 3).
FLAG = 13
for all in-service induction generators at sub-
system buses, even if the bus to which it is
connected is out-of-service (type code 4).
FLAG = 14
for all induction generators at all subsystem
buses.
FLAG = 21
for all in-service induction motors at in-ser-
vice subsystem buses (type code 1, 2 or 3).
FLAG = 22
all induction motors at in-service subsystem
buses (type code 1, 2 or 3).
FLAG = 23
for all in-service induction motors at subsys-
tem buses, even if the bus to which it is con-
nected is out-of-service (type code 4).
FLAG = 24
for all induction motors at all subsystem bus-
es.
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or induction ma-
chine quantities desired (input; no default allowed).
'MBASE'
Machine base power
'RATEKV'
Machine rated voltage
'PSETPOINT'
Power setpoint (positive for a motor)
'RA'
Armature resistance
'XA'
Armature leakage reactance
'XM'
Magnetizing reactance
'R1'
First cage resistance
'X1'
First cage reactance
'R2'
Second cage resistance
'X2'
Second cage reactance
'X3'
Third reactance
'E1'
First saturation voltage
'SE1'
SE(E1)
'E2'
Second saturation voltage
'SE2'
SE(E2)
'IA1'
Starting stator current for applying stator
leakage reactance saturation
'IA2'
Stator current at which the stator leakage re-
actance is fully saturated
'XAMULT'
Xa multiplier at full leakage reactance satura-
tion
'TRQA'
Load torque variation constant A for WECC
model
'TRQB'
Load torque variation constant B for WECC
model
'TRQD'
Load torque variation constant D for both
models
'TRQE'
Load torque variation constant E for WECC
model
'SLIP'
Slip
'H'
Machine inertia
'ILKDOVERIRAT'
Ratio of locked rotor current to rated current
'ROVERX'
Ratio of Rpos to Xpos
'RZERO'
Machine zero sequence fault analysis resis-
tance
'XZERO'
Machine zero sequence fault analysis reac-
tance
'RGROUND'
Machine zero sequence grounding resistance
'XGROUND'
Machine zero sequence grounding reactance
'P'
Active power flow from the bus to the ma-
chine, in MW
'Q'
Reactive power flow from the bus to the ma-
chine, in Mvar
'MVA'
MVA flow from the bus to the machine, in
MVA
'O_P'
Active power flow from the bus to the ma-
chine (units determined by power output op-
tions)
'O_Q'
Reactive power flow from the bus to the ma-
chine (units determined by power output op-
tions)
'O_MVA'
MVA flow from the bus to the machine (units
determined by power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM must
be as least as large as the value of MACHS returned by the aIndMac-
Count API routine when it is called with the same values specified for
SID and FLAG (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer MACHS
number of elements in each column of RARRAY that are set by this
API routine. MACHS is identical to the value of MACHS returned by
the aIndMacCount API routine when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value
IERR = 7
Sequence data not in case (when STRING =
'ILKDOVERIRAT', 'ROVERX', 'RZERO', 'XZERO',
'XZERO', 'RGROUND' or 'XGROUND')

---

## AINDMACTYPES

**Python syntax**: `ierr, types = aindmactypes(string)`

Use this API routine to return an array of character values indicating the data types corresponding to a set
of specified STRING values that are valid input values to any of the data retrieval routines of the induction
machine data family (aIndMacInt, aIndMacReal, aIndMacCplx and aIndMacChar).
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, types = aindmactypes(string)
Fortran command syntax:
CALL GET_IND_MAC_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the induction machine data family (input; no default al-
lowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
induction machine data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## ASTATIONCHAR

**Python syntax**: `ierr, carray = astationchar(sid, flag, string)`

13.29. Substation Data
The substation data family of subsystem data retrieval APIs returns arrays of data for substations in a specified
subsystem. One of the input items to each API allows the user to elect either to retrieve data for substations
with a least one subsystem bus, or to restrict the array entries to data for substations with all of their buses
in the subsystem.
Data for subsystem substations is returned from all APIs in the substation data family in ascending substation
number order.
13.29.1. ASTATIONCHAR
Use this API to return an array of character values for subsystem substations.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, carray = astationchar(sid, flag, string)
Fortran command syntax:
CALL GET_SUBSTATION_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,STATIONS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input; -1).
Integer FLAG
a flag indicating which subsystem substations to include (1 by de-
fault) (input).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (no default allowed)
(input).
Character STRING (NSTR)
NSTR of the following strings indicating the substation quantities de-
sired (input; no default allowed).
'STATIONNAME'
Substation name (40 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of BUSES returned by the
GET_BUS_COUNT API when it is called with the same values specified
for SID and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer STATIONS
number of elements in each column of CARRAY that are set by this
API. STATIONS is identical to the value of STATIONS returned by the
GET_SUBSTATION_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ASTATIONCOUNT

**Python syntax**: `ierr, stations = astationcount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the substation data family.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, stations = astationcount(sid, flag)
Fortran command syntax:
CALL GET_SUBSTATION_COUNT(SID, FLAG, STATIONS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input; -1).
Integer FLAG
a flag indicating which subsystem substations to include (input; 1 by
default).
Integer STATIONS
number of substations in the subsystem indicated by SID that meet
the editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, STATIONS returned
IERR = 1
Working case is empty; STATIONS returned as
IERR = 2
Invalid SID value; STATIONS returned as 0
IERR = 3
Invalid FLAG value; STATIONS returned as 0

---

## ASTATIONINT

**Python syntax**: `ierr, iarray = astationint(sid, flag, string)`

Use this API to return an array of integer values for subsystem substations.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, iarray = astationint(sid, flag, string)
Fortran command syntax:
CALL GET_SUBSTATION_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,STATIONS,
IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input; -1).
Integer FLAG
a flag indicating which subsystem substations to include (input; 1 by
default).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (no default allowed)
(input).
Character STRING (NSTR)
NSTR of the following strings indicating the substation quantities de-
sired (input; no default allowed).
'NUMBER'
Substation number
'NODES'
Number of nodes in the substation
'PARENTS'
Number of parent buses in the substation
'SECTIONS'
Number of bus sections in the substation
'SWDEVS'
Number of substation switching devices in
the substation
Integer DIM
number of elements in each column of the array IARRAY. DIM
must be as least as large as the value of STATIONS returned by the
GET_SUBSTATION_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer STATIONS
number of elements in each column of IARRAY that are set by this
API. STATIONS is identical to the value of STATIONS returned by the
GET_SUBSTATION_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ASTATIONREAL

**Python syntax**: `ierr, rarray = astationreal(sid, flag, string)`

Use this API to return an array of real values for subsystem substations.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, rarray = astationreal(sid, flag, string)
Fortran command syntax:
CALL GET_SUBSTATION_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,STATIONS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input; -1).
Integer FLAG
a flag indicating which subsystem substations to include (input; 1 by
default).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the substation quantities de-
sired (input; no default allowed).
'LATITUDE'
Substation latitude
'LONGITUDE'
Substation longitude
'RGROUNDING'
Substation grounding dc resistance
Integer DIM
number of elements in each column of the array RARRAY. DIM
must be as least as large as the value of STATIONS returned by the
GET_SUBSTATION_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer STATIONS
number of elements in each column of RARRAY that are set by this
API. STATIONS is identical to the value of STATIONS returned by the
GET_SUBSTATION_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ASTATIONTYPES

**Python syntax**: `ierr, types = astationtypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the substation data
family (aStationInt, aStationReal and aStationChar).
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, types = astationtypes(string)
Fortran command syntax:
CALL GET_SUBSTATION_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50) (no default allowed)
(input).
Character STRING (NSTR)
NSTR of the following strings indicating the substation quantities de-
sired (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the fol-lowing characters indicating
the data type of the data associated with the cor-responding element
of STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
substation data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## ANODECHAR

**Python syntax**: `ierr, carray = anodechar(sid, flag, string)`

13.30. Substation Node Data
The substation node data family of subsystem data retrieval APIs returns arrays of data for substation nodes
in a specified subsystem. One of the input items to each API allows the user to elect either to retrieve data
for substations with a least one subsystem bus, or to restrict the array entries to data for substations with
all of their buses in the subsystem.
Data for subsystem substation nodes is returned from all APIs in the substation node data family in ascending
substation number order, and in ascending node number order for each substation.
13.30.1. ANODECHAR
Use this API to return an array of character values for subsystem substation nodes.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, carray = anodechar(sid, flag, string)
Fortran command syntax:
CALL GET_NODE_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,NODES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input).
Integer FLAG
flag indicating which subsystem substations to include (1 by default)
(input).
Integer NSTR
number of elements in STRING (1 < NSTR < 50) (no default allowed)
(input).
Character STRING (NSTR)
NSTR of the following strings indicating the substation quantities de-
sired (input; no default allowed).
'STATIONNAME'
Substation name (40 characters).
'NODENAME'
Node name (40 characters).
'BUSNAME'
Name of the bus to which the node is con-
nected (12 characters).
'BUSEXNAME'
Extended bus name of the bus to which the
node is connected (18 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM must
be as least as large as the value of NODES returned by the GET_N-
ODE_COUNT API when it is called with the same values specified for
SID and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments
Integer NODES
number of elements in each column of CARRAY that are set by this
API. NODES is identical to the value of NODES returned by the GET_N-
ODES_COUNT API when it is called with the same values specified for
SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ANODECOUNT

**Python syntax**: `ierr, nodes = anodecount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the substation node data family.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, nodes = anodecount(sid, flag)
Fortran command syntax:
CALL GET_NODE_COUNT(SID, FLAG, NODES, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input; -1).
Integer FLAG
a flag indicating which subsystem substations to include (input; 1 by
default).
Integer NODES
number of substation nodes in the subsystem indicated by SID that
meet the editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, NODES returned
IERR = 1
Working case is empty; NODES returned as 0
IERR = 2
Invalid SID value; NODES returned as 0
IERR = 3
Invalid FLAG value; NODES returned as 0

---

## ANODEINT

**Python syntax**: `ierr, iarray = anodeint(sid, flag, string)`

Use this API to return an array of integer values for subsystem substation nodes.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, iarray = anodeint(sid, flag, string)
Fortran command syntax:
CALL GET_NODE_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,NODES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input; -1).
Integer FLAG
a flag indicating which subsystem substations to include (input; 1 by
default).
Integer NSTR
number of elements in STRING (1 < NSTR < 50) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the substation node quanti-
ties desired (input; no default allowed).
'STATION'
Substation number
'NODE'
Node number
'BUS'
Number of the bus to which the node is con-
nected
'SECTION'
Section number of the bus to which the node
is connected
'STATUS'
Node status
'TERMINALS'
Number of terminals connected to the node
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of NODES returned by the GET_N-
ODE_COUNT API when it is called with the same values speci-fied for
SID and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer NODES
number of elements in each column of IARRAY that are set by this
API. NODES is identical to the value of NODES returned by the GET_N-
ODE_COUNT API when it is called with the same values speci-fied for
SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ANODEREAL

**Python syntax**: `ierr, rarray = anodereal(sid, flag, string)`

Use this API to return an array of real values for subsystem substation nodes.
This API routine was first introduced in release 34.4.0.
Python command syntax:
ierr, rarray = anodereal(sid, flag, string)
Fortran command syntax:
CALL GET_NODE_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,NODES,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input; -1).
Integer FLAG
a flag indicating which subsystem substations to include (input; 1 by
default).
Integer NSTR
number of elements in STRING (1 < NSTR < 50) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the substation node quanti-
ties desired (input; no default allowed).
'PU'
Node voltage magnitude in per unit
'KV'
Node voltage magnitude in kV
'ANGLE'
Node voltage angle in radians
'ANGLED'
Node voltage angle in degrees
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of NODES returned by the GET_N-
ODE_COUNT API when it is called with the same values speci-fied for
SID and FLAG (input; no default allowed).
real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer NODES
number of elements in each column of IARRAY that are set by this
API. NODES is identical to the value of NODES returned by the GET_N-
ODE_COUNT API when it is called with the same values speci-fied for
SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ANODETYPES

**Python syntax**: `ierr, types = anodetypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the substation node
data family (aNodeInt and aNodeChar).
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, types = anodetypes(string)
Fortran command syntax:
CALL GET_NODE_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (no default allowed);
no default allowed
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the substation node data family (input; no default al-
lowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
substation data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value

---

## ASTASWDEVCHAR

**Python syntax**: `ierr, carray = astaswdevchar(sid, flag, string)`

13.31. Substation Switching Device Data
The substation switching device data family of subsystem data retrieval APIs returns arrays of data for sub-
station switching devices in a specified subsystem. One of the input items to each API allows the user to
select either to retrieve data for substations with a least one subsystem bus, or to restrict the array entries
to data for substations with all of their buses in the subsystem.
Data for subsystem substation switching devices is returned from all APIs in the substation switching device
data family in ascending substation number order. For the nodes connected by each switching device, the
node with the smaller node number is returned as the "from" node, and the node with the larger node number
is returned as the "to" node. Station switching devices for a substation are returned in ascending "from" node
number order, and in ascending "to" node number order for each "from" node.
13.31.1. ASTASWDEVCHAR
Use this API to return an array of character values for subsystem substation switching devices.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, carray = astaswdevchar(sid, flag, string)
Fortran command syntax:
CALL GET_STASWDEV_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,SWDEVS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input; -1).
Integer FLAG
a flag indicating which subsystem substations to include (input; 1 by
default).
Integer NSTR
number of elements in STRING (1 < NSTR < 50) (no default allowed)
(input).
Character STRING (NSTR)
NSTR of the following strings indicating the substation switching de-
vice quantities desired (input; no default allowed).
'STATIONNAME'
Substation name (40 characters).
'FROMNODENAME'
From node name (40 characters).
'TONODENAME'
To node name (40 characters).
'ID'
Switching device identifier (2 characters).
'SWITCHDEVNAME'
Switching device name (40 characters).
'SWDRSETNAME'
Switching device rating set name (40 charac-
ters).
'BUSNAME'
Name of the bus to which the nodes are con-
nected (12 characters).
'BUSEXNAME'
Extended bus name of the bus to which the
nodes are connected (18 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM must
be as least as large as the value of SWDEVS returned by the GET_S-
taSwDev_COUNT API when it is called with the same values specified
for SID and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer SWDEVS
number of elements in each column of CARRAY that are set by this
API. SWDEVS is identical to the value of SWDEVS returned by the
GET_StaSwDev_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ASTASWDEVCOUNT

**Python syntax**: `ierr, swdevs = astaswdevcount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the substation switching device data family.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, swdevs = astaswdevcount(sid, flag)
Fortran command syntax:
CALL GET_STASWDEV_COUNT(SID, FLAG, SWDEVS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input; -1).
Integer FLAG
a flag indicating which subsystem substations to include (input; 1 by
default).
Integer SWDEVS
number of substation switching devices in the subsystem indicated
by SID that meet the editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, SWDEVS returned
IERR = 1
Working case is empty; SWDEVS returned as 0
IERR = 2
Invalid SID value; SWDEVS returned as 0
IERR = 3
Invalid FLAG value; SWDEVS returned as 0

---

## ASTASWDEVCPLX

**Python syntax**: `ierr, xarray = astaswdevcplx(sid, flag, string)`

Use this API to return an array of complex values for subsystem substation switching devices.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, xarray = astaswdevcplx(sid, flag, string)
Fortran command syntax:
CALL GET_STASWDEV_COMPLEX(SID,FLAG,NSTR,STRING,DIM,XARRAY,SWDEVS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input; -1).
Integer FLAG
a flag indicating which subsystem substations to include (input; 1 by
default).
Integer NSTR
number of elements in STRING (1 < NSTR < 50) (no default allowed)
(input).
Character STRING (NSTR)
NSTR of the following strings indicating the substation switching de-
vice quantities desired For the following, values are returned in MW
and Mvar For the following, values are returned in units determined
by the power option setting (input; no default allowed).
'PQ'
abs(P+jQ) at the from node end (in MW and
Mvar)
'O_PQ'
abs(P+jQ) at the from node end (units deter-
mined by power output options)
Integer DIM
number of elements in each column of the array XARRAY. DIM must
be as least as large as the value of SWDEVS returned by the GET_S-
taSwDev_COUNT API when it is called with the same values specified
for SID and FLAG (input; no default allowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer SWDEVS
number of elements in each column of XARRAY that are set by this
API. SWDEVS is identical to the value of SWDEVS returned by the
GET_StaSwDev_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ASTASWDEVINT

**Python syntax**: `ierr, iarray = astaswdevint(sid, flag, string)`

Use this API to return an array of integer values for subsystem substation switching devices.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, iarray = astaswdevint(sid, flag, string)
Fortran command syntax:
CALL GET_STASWDEV_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,SWDEVS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input; -1).
Integer FLAG
a flag indicating which subsystem substations to include (input; 1 by
default).
Integer NSTR
number of elements in STRING (1 < NSTR < 50) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the substation switching de-
vice quantities desired (input; no default allowed).
'STATION'
Substation number
'FROMNODE'
From node number
'TONODE'
To node number
'BUS'
Number of the bus to which the nodes are
connected
'FROMSECTION'
Section number of the bus to which the from
node is connected
'TOSECTION'
Section number of the bus to which the to
node is connected
'TYPE'
Switching device type (1 through 3)
'STATUS'
Switching device status
'NSTATUS'
Switching device normal status
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of SWDEVS returned by the GET_S-
taSwDev_COUNT API when it is called with the same values specified
for SID and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer SWDEVS
number of elements in each column of IARRAY that are set by this
API. SWDEVS is identical to the value of SWDEVS returned by the
GET_StaSwDev_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ASTASWDEVREAL

**Python syntax**: `ierr, rarray = astaswdevreal(sid, flag, string)`

Use this API to return an array of real values for subsystem substation switching devices.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, rarray = astaswdevreal(sid, flag, string)
Fortran command syntax:
CALL GET_STASWDEV_REAL(SID,FLAG,NSTR,STRING,DIM,RARRAY,SWDEVS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input; -1).
Integer FLAG
flag indicating which subsystem substations to include (input; 1 by
default).
Integer NSTR
number of elements in STRING (1 < NSTR < 50) (no default allowed)
(input).
Character STRING (NSTR)
NSTR of the following strings indicating the substation switching de-
vice quantities desired For the following, values are returned in MW,
Mvar, or MVA For the following, values are returned in units deter-
mined by the power option setting (input; no default allowed).
'X'
Switching device reactance
'RATE1'
Rating from rating set 1
'RATE2'
Rating from rating set 2
'RATE3'
Rating from rating set 3
'RATE4'
switching device forth rating
'RATE5'
switching device fifth rating
'RATE6'
switching device sixth rating
'RATE7'
switching device seventh rating
'RATE8'
switching device eighth rating
'RATE9'
switching device ninth rating
'RATE10'
switching device tenth rating
'RATE11'
switching device eleventh rating
'RATE12'
switching device twelfth rating
'AMPRATE1'
switching device first rating in AMP
'AMPRATE2'
switching device second rating in AMP
'AMPRATE3'
switching device third rating in AMP
'AMPRATE4'
switching device forth rating in AMP
'AMPRATE5'
switching device fifth rating in AMP
'AMPRATE6'
switching device sixth rating in AMP
'AMPRATE7'
switching device seventh rating in AMP
'AMPRATE8'
switching device eighth rating in AMP
'AMPRATE9'
switching device ninth rating in AMP
'AMPRATE10'
switching device tenth rating in AMP
'AMPRATE11'
switching device eleventh rating in AMP
'AMPRATE12'
switching device twelfth rating in AMP
'AMPS'
Branch current loading in amps
'PUCUR'
Branch current loading in per unit
'PCTRATE1'
Percent current loading of rating set 1
'PCTRATE2'
Percent current loading of rating set 2
'PCTRATE3'
Percent current loading of rating set 3
'PCTRATE4'
percent current loading of RATE4
'PCTRATE5'
percent current loading of RATE5
'PCTRATE6'
percent current loading of RATE6
'PCTRATE7'
percent current loading of RATE7
'PCTRATE8'
percent current loading of RATE8
'PCTRATE9'
percent current loading of RATE9
'PCTRATE10'
percent current loading of RATE10
'PCTRATE11'
percent current loading of RATE11
'PCTRATE12'
percent current loading of RATE12
'PCTMVARATE1'
Percent MVA loading of rating set 1
'PCTMVARATE2'
Percent MVA loading of rating set 2
'PCTMVARATE3'
Percent MVA loading of rating set 3
'PCTMVARATE4'
percent MVA loading of RATE4
'PCTMVARATE5'
percent MVA loading of RATE5
'PCTMVARATE6'
percent MVA loading of RATE6
'PCTMVARATE7'
percent MVA loading of RATE7
'PCTMVARATE8'
percent MVA loading of RATE8
'PCTMVARATE9'
percent MVA loading of RATE9
'PCTMVARATE10'
percent MVA loading of RATE10
'PCTMVARATE11'
percent MVA loading of RATE11
'PCTMVARATE12'
percent MVA loading of RATE12
'P'
Active power flow at the from node end, in
MW
'Q'
Reactive power flow at the from node end, in
Mvar
'MVA'
abs(P+jQ) at the from node end, in MVA
'O_P'
Active power flow at the from node end
(units determined by power output options)
'O_Q'
Reactive power flow at the from node end
(units determined by power output options)
'O_MVA'
abs(P+jQ) at the from node end (units deter-
mined by power output options)
Integer DIM
number of elements in each column of the array RARRAY. DIM must
be as least as large as the value of SWDEVS returned by the GET_S-
taSwDev_COUNT API when it is called with the same values specified
for SID and FLAG (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer SWDEVS
number of elements in each column of RARRAY that are set by this
API. SWDEVS is identical to the value of SWDEVS returned by the
GET_StaSwDev_COUNT API when it is called with the same values
specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ASTASWDEVTYPES

**Python syntax**: `ierr, types = astaswdevtypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of speci-
fied STRING values that are valid input values to any of the data retrieval routines of the substation switch-
ing device data family (aStaSwDevInt, aStaSwDevReal, aStaSwDevCplx and aStaSwDevChar).
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, types = astaswdevtypes(string)
Fortran command syntax:
CALL GET_STASWDEV_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50) (no default allowed)
(input).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the substation node data family (input; no default al-
lowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
substation switching device data family (1 < n
< NSTR)
IERR = 99
Invalid NSTR value

---

## ATERMINALCHAR

**Python syntax**: `ierr, carray = aterminalchar(sid, flag, string)`

13.32. Substation Terminal Data
The substation terminal data family of subsystem data retrieval APIs returns arrays of data for substation
terminals in a specified subsystem. One of the input items to each API allows the user to elect either to retrieve
data for substations with a least one subsystem bus, or to restrict the array entries to data for substations
with all of their buses in the subsystem.
Data for subsystem substation terminals is returned from all APIs in the substation terminal data family in
ascending substation number order, and in ascending bus number order for each substation.
13.32.1. ATERMINALCHAR
Use this API to return an array of integer values for subsystem substation terminals.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, carray = aterminalchar(sid, flag, string)
Fortran command syntax:
CALL GET_TERMINAL_CHAR(SID,FLAG,NSTR,STRING,DIM,CARRAY,TERMINALS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input; -1).
Integer FLAG
a flag indicating which subsystem substations to include (input; 1 by
default).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the substation switching de-
vice quantities desired (input; no default allowed).
'STATIONNAME'
Substation name (40 characters).
'NODENAME'
Name of the node to which the terminal is
connected (40 characters).
'BUSNAME'
Name of the bus to which the terminal's node
is connected (12 characters).
'BUSEXNAME'
Extended bus name of the bus to which the
terminal's node is connected (18 characters).
'OTHER1NAME'
Name of another bus connected to this de-
vice; returned as blanks except for two-termi-
nal branches and three-winding transformers
(12 characters).
'OTHER1EXNAME'
Extended bus name of another bus connect-
ed to this device; returned as blanks except
for two-terminal branches and three-winding
transformers (18 characters).
'OTHER2NAME'
Name of another bus connected to this de-
vice; returned as blanks except for three-
winding transformers (12 characters).
'OTHER2EXNAME'
Extended bus name of another bus connected
to this device; returned as blanks except for
three-winding transformers (18 characters).
'ID'
Machine, load, fixed shunt, or circuit identifi-
er (2 characters).
'TERMINALTYPE'
Flag indicatinm the type of terminal "L" for
Load, "M" for Machine, "F" for Fixed Shunt,
"S" for Switched Shunt, "I" for induction ma-
chine, "2" for AC Line or Two-Winding Trans-
former, "3" for Three-Winding Transformer,
"A" for FACTs, "V" for VSC DC line, "D" for two
terminal DC line and "T" for multiple terminal
DC line (1 characters).
'BRANCHNAME'
Name of branch, transformer, FACTs, DC line,
VSC DC line, mutliple terminal DC line (40
characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM must
be as least as large as the value of TERMINALS returned by the
GET_TERMINAL_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer TERMINALS
number of elements in each column of CARRAY that are set by this
API. TERMINALS is identical to the value of TERMINALS returned by
the GET_TERMINAL_COUNT API when it is called with the same val-
ues specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ATERMINALCOUNT

**Python syntax**: `ierr, terminals = aterminalcount(sid, flag)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the substation terminal data family.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, terminals = aterminalcount(sid, flag)
Fortran command syntax:
CALL GET_TERMINAL_COUNT(SID, FLAG, TERMINALS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input; -1).
Integer FLAG
a flag indicating which subsystem substations to include (input; 1 by
default).
Integer TERMINALS
number of substation terminals in the subsystem indicated by SID
that meet the editing criteria indicated by FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error, TERMINALS returned
IERR = 1
Working case is empty; TERMINALS returned
as 0
IERR = 2
Invalid SID value; TERMINALS returned as 0
IERR = 3
Invalid FLAG value; TERMINALS returned as 0

---

## ATERMINALINT

**Python syntax**: `ierr, iarray = aterminalint(sid, flag, string)`

Use this API to return an array of integer values for subsystem substation terminals.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, iarray = aterminalint(sid, flag, string)
Fortran command syntax:
CALL GET_TERMINAL_INTEGER(SID,FLAG,NSTR,STRING,DIM,IARRAY,TERMINALS, IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input; -1).
Integer FLAG
a flag indicating which subsystem substations to include (input; 1 by
default).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the substation switching de-
vice quantities desired (input; no default allowed).
'STATION'
Substation number
'NODE'
Number of the node to which the terminal is
connected
'BUS'
Number of the bus to which the terminal's
node is connected
'SECTION'
Section number of the bus to which the ter-
minal's node is connected
'OTHER1BUS'
Number of another bus connected to this de-
vice; returned as 0 except for two-terminal
branches and three-winding transformers
'OTHER1SECTION'
Section number of another bus connected to
this device; returned as 0 except for two-ter-
minal branches and three-winding transform-
ers
'OTHER2BUS'
Number of another bus connected to this de-
vice; returned as 0 except for three-winding
transformers
'OTHER2SECTION'
Section number of another bus connected to
this device; returned as 0 except for three-
winding transformers
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of TERMINALS returned by the
GET_TERMINAL_COUNT API when it is called with the same values
specified for SID and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer TERMINALS
number of elements in each column of IARRAY that are set by this
API. TERMINALS is identical to the value of TERMINALS returned by
the GET_TERMINAL_COUNT API when it is called with the same val-
ues specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid FLAG value
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value

---

## ATERMINALTYPES

**Python syntax**: `ierr, types = aterminaltypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the substation termi-
nal data family (aTerminalInt and aTerminalChar).
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, types = aterminaltypes(string)
Fortran command syntax:
CALL GET_TERMINAL_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the substation switching de-
vice quantities desired (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element STRING that con-
tains a value that is not a valid STRING val-
ue for any of the data retrieval routines in
the substation terminal data family (1 < n <
NSTR)
IERR = 99
Invalid NSTR value

---

## AZMUTCHAR

**Python syntax**: `ierr, carray = azmutchar(sid, owner, ties, flag, brns, string)`

13.33. Zero Sequence Mutuals Data
Use this API to return an array of character values for subsystem zero sequence mutual branches.
This API routine was first introduced in release 33.12.0 and 34.0.2.
Python command syntax:
ierr, carray = azmutchar(sid, owner, ties, flag, brns, string)
Fortran command syntax:
CALL
GET_ZMUT_CHAR(SID,OWNER,TIES,FLAG,BRNS,NSTR,STRING,DIM,CARRAY,MUTUALS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use branch ownership.
Integer TIES
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
TIES = 1
for interior subsystem branches only.
TIES = 2
for subsystem tie branches only.
TIES = 3
for both interior subsystem branches and tie
branches.
Integer FLAG
a flag indicating which subsystem branches to include (input; 1 by
default).
FLAG = 1
for both mutually coupled branches must be
in-service
FLAG = 2
for all mutually coupled branches
Integer BRNS
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
BRNS = 1
for at least one mutually coupled branch in
subsystem
BRNS = 2
for both mutually coupled branches in sub-
system
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the branch zero sequence
mutual quantities desired (input; no default allowed).
'BR1_FROMNAME'
Bus name of Branch1 From Bus (12 charac-
ters).
'BR1_FROMEXNAME'
Extended Bus name of Branch1 From Bus (18
characters).
'BR1_TONAME'
Bus name of Branch1 To Bus (12 characters).
'BR1_TOEXNAME'
Extended Bus name of Branch1 To Bus (18
characters).
'BR1_ID'
Branch1 Circuit identifier (2 characters).
'BR2_FROMNAME'
Bus name of Branch2 From Bus (12 charac-
ters).
'BR2_FROMEXNAME'
Extended Bus name of Branch2 From Bus (18
characters).
'BR2_TONAME'
Bus name of Branch2 To Bus (12 characters).
'BR2_TOEXNAME'
Extended Bus name of Branch2 To Bus (18
characters).
'BR2_ID'
Branch2 Circuit identifier (2 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM must
be as least as large as the value of MUTUALS returned by the GET_Z-
MUT_COUNT API when it is called with the same values specified for
SID, OWNER, TIES, FLAG and BRNS. (input; no default allowed).
Character CARRAY (NSTR*DIM)
array of at least NSTR columns, each of which contains DIM elements
(output).
Integer MUTUALS
number of elements in each column of RARRAY that are set by this
API. MUTUALS is identical to the value of MUTUALS returned by the
GET_ZMUT_COUNT API when it is called with the same values speci-
fied for SID, OWNER, TIES, FLAG and BRNS. (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid BRNS value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of CARRAY, is not
large enough
IERR = 9
Invalid STRING value
IERR = 10
Sequence data not in case

---

## AZMUTCOUNT

**Python syntax**: `ierr, mutuals = azmutcount(sid, owner, ties, flag, brns)`

Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the branch zero sequence mutual data family.
This API routine was first introduced in release 33.12.0 and 34.0.2.
Python command syntax:
ierr, mutuals = azmutcount(sid, owner, ties, flag, brns)
Fortran command syntax:
CALL GET_ZMUT_COUNT(SID,OWNER,TIES,FLAG,BRNS,MUTUALS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use branch ownership.
Integer TIES
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
TIES = 1
for interior subsystem branches only.
TIES = 2
for subsystem tie branches only.
TIES = 3
for both interior subsystem branches and tie
branches.
Integer FLAG
a flag indicating which subsystem branches to include (input; 1 by
default).
FLAG = 1
for both mutually coupled branches must be
in-service
FLAG = 2
for all mutually coupled branches
Integer BRNS
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
BRNS = 1
for at least one mutually coupled branch in
subsystem
BRNS = 2
for both mutually coupled branches in sub-
system
Integer MUTUALS
number of array entries required for the subsystem indicated by SID
and OWNER that meet the editing criteria indicated by TIES, FLAG
and BRNS. (output).
Integer IERR
error code (output).
IERR = 0
No error, MUTUALS returned
IERR = 1
Working case is empty; MUTUALS returned as
IERR = 2
Invalid SID value; MUTUALS returned as 0
IERR = 3
Invalid OWNER value; MUTUALS returned as 0
IERR = 4
Invalid TIES value; MUTUALS returned as 0
IERR = 5
Invalid FLAG value; MUTUALS returned as 0
IERR = 6
Invalid BRNS value; MUTUALS returned as 0
IERR = 10
Sequence data not in case

---

## AZMUTCPLX

**Python syntax**: `ierr, xarray = azmutcplx(sid, owner, ties, flag, brns, string)`

Use this API to return an array of complex values for subsystem zero sequence mutual branches.
This API routine was first introduced in release 33.12.0 and 34.0.2.
Python command syntax:
ierr, xarray = azmutcplx(sid, owner, ties, flag, brns, string)
Fortran command syntax:
CALL
GET_ZMUT_COMPLEX(SID,OWNER,TIES,FLAG,BRNS,NSTR,STRING,DIM,XARRAY,MUTUALS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use branch ownership.
Integer TIES
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
TIES = 1
for interior subsystem branches only.
TIES = 2
for subsystem tie branches only.
TIES = 3
for both interior subsystem branches and tie
branches.
Integer FLAG
a flag indicating which subsystem branches to include (input; 1 by
default).
FLAG = 1
for both mutually coupled branches must be
in-service
FLAG = 2
for all mutually coupled branches
Integer BRNS
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
BRNS = 1
for at least one mutually coupled branch in
subsystem
BRNS = 2
for both mutually coupled branches in sub-
system
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the branch zero sequence
mutual quantities desired (input; no default allowed).
'ZM'
PU Mutual coupling impedance
Integer DIM
number of elements in each column of the array XARRAY. DIM must
be as least as large as the value of MUTUALS returned by the GET_Z-
MUT_COUNT API when it is called with the same values specified for
SID, OWNER, TIES, FLAG and BRNS. (input; no default allowed).
Complex XARRAY (NSTR*DIM)
array of at least NSTR columns, each of which contains DIM elements
(output).
Integer MUTUALS
number of elements in each column of RARRAY that are set by this
API. MUTUALS is identical to the value of MUTUALS returned by the
GET_ZMUT_COUNT API when it is called with the same values speci-
fied for SID, OWNER, TIES, FLAG and BRNS. (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid BRNS value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of XARRAY, is not
large enough
IERR = 9
Invalid STRING value
IERR = 10
Sequence data not in case

---

## AZMUTINT

**Python syntax**: `ierr, iarray = azmutint(sid, owner, ties, flag, brns, string)`

Use this API to return an array of integer values for subsystem zero sequence mutual branches.
This API routine was first introduced in release 33.12.0 and 34.0.2.
Python command syntax:
ierr, iarray = azmutint(sid, owner, ties, flag, brns, string)
Fortran command syntax:
CALL
GET_ZMUT_INTEGER(SID,OWNER,TIES,FLAG,BRNS,NSTR,STRING,DIM,IARRAY,MUTUALS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use branch ownership.
Integer TIES
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
TIES = 1
for interior subsystem branches only.
TIES = 2
for subsystem tie branches only.
TIES = 3
for both interior subsystem branches and tie
branches.
Integer FLAG
a flag indicating which subsystem branches to include (input; 1 by
default).
FLAG = 1
for both mutually coupled branches must be
in-service
FLAG = 2
for all mutually coupled branches
Integer BRNS
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
BRNS = 1
for at least one mutually coupled branch in
subsystem
BRNS = 2
for both mutually coupled branches in sub-
system
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the branch zero sequence
mutual quantities desired (input; no default allowed).
'BR1_FROMNUMBER'
Bus number of Branch1 From Bus
'BR1_TONUMBER'
Bus number of Branch1 To Bus
'BR2_FROMNUMBER'
Bus number of Branch2 From Bus
'BR2_TONUMBER'
Bus number of Branch2 To Bus
'BR1_FROMSECTION'
Section number of Branch1 From Bus
'BR1_TOSECTION'
Section number of Branch1 To Bus
'BR2_FROMSECTION'
Section number of Branch2 From Bus
'BR2_TOSECTION'
Section number of Branch2 To Bus
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of MUTUALS returned by the GET_Z-
MUT_COUNT API when it is called with the same values specified for
SID, OWNER, TIES, FLAG and BRNS. (input; no default allowed).
Integer IARRAY (NSTR*DIM)
array of at least NSTR columns, each of which contains DIM elements
(output).
Integer MUTUALS
number of elements in each column of RARRAY that are set by this
API. MUTUALS is identical to the value of MUTUALS returned by the
GET_ZMUT_COUNT API when it is called with the same values speci-
fied for SID, OWNER, TIES, FLAG and BRNS. (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid BRNS value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of IARRAY, is not
large enough
IERR = 9
Invalid STRING value
IERR = 10
Sequence data not in case

---

## AZMUTREAL

**Python syntax**: `ierr, rarray = azmutreal(sid, owner, ties, flag, brns, string)`

Use this API to return an array of real values for subsystem zero sequence mutual branches.
This API routine was first introduced in release 33.12.0 and 34.0.2.
Python command syntax:
ierr, rarray = azmutreal(sid, owner, ties, flag, brns, string)
Fortran command syntax:
CALL
GET_ZMUT_REAL(SID,OWNER,TIES,FLAG,BRNS,NSTR,STRING,DIM,RARRAY,MUTUALS,IERR)
Where:
Integer SID
Defines the bus subsystem to be used (input-1).
SID < 0
to instruct the API to assume a subsystem
containing all buses in the working case.
SID >= 0
valid bus subsystem identifier. Valid subsys-
tem identifiers range from 0 to 11. Subsystem
SID must have been previously defined.
Integer OWNER
a flag indicating owner usage if ownership is a subsystem selection
criterion (ignored if SID is negative) (input; 1 by default).
OWNER = 1
to use bus ownership.
OWNER = 2
to use branch ownership.
Integer TIES
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
TIES = 1
for interior subsystem branches only.
TIES = 2
for subsystem tie branches only.
TIES = 3
for both interior subsystem branches and tie
branches.
Integer FLAG
a flag indicating which subsystem branches to include (input; 1 by
default).
FLAG = 1
for both mutually coupled branches must be
in-service
FLAG = 2
for all mutually coupled branches
Integer BRNS
a flag indicating which subsystem branches to include (ignored if SID
is negative) (input; 1 by default).
BRNS = 1
for at least one mutually coupled branch in
subsystem
BRNS = 2
for both mutually coupled branches in sub-
system
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the branch zero sequence
mutual quantities desired (input; no default allowed).
'BR1_LOC_START'
Branch1 mutual coupling start location
'BR1_LOC_END'
Branch1 mutual coupling end location
'BR2_LOC_START'
Branch2 mutual coupling start location
'BR2_LOC_END'
Branch2 mutual coupling end location
Integer DIM
number of elements in each column of the array RARRAY. DIM must
be as least as large as the value of MUTUALS returned by the GET_Z-
MUT_COUNT API when it is called with the same values specified for
SID, OWNER, TIES, FLAG and BRNS. (input; no default allowed).
Real RARRAY (NSTR*DIM)
array of at least NSTR columns, each of which contains DIM elements
(output).
Integer MUTUALS
number of elements in each column of RARRAY that are set by this
API. MUTUALS is identical to the value of MUTUALS returned by the
GET_ZMUT_COUNT API when it is called with the same values speci-
fied for SID, OWNER, TIES, FLAG and BRNS. (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid SID value
IERR = 3
Invalid OWNER value
IERR = 4
Invalid TIES value
IERR = 5
Invalid FLAG value
IERR = 6
Invalid BRNS value
IERR = 7
Invalid NSTR value
IERR = 8
DIM, and hence the size of RARRAY, is not
large enough
IERR = 9
Invalid STRING value
IERR = 10
Sequence data not in case

---

## AZMUTTYPES

**Python syntax**: `ierr, types = azmuttypes(string)`

Use this API to return an array of character values indicating the data types corresponding to a set of spec-
ified STRING values that are valid input values to any of the data retrieval routines of the branch zero se-
quence mutual data family (aZmutInt, aZmutReal, aZmutCplx and aZmutChar).
This API routine was first introduced in release 33.12.0 and 34.0.2.
Python command syntax:
ierr, types = azmuttypes(string)
Fortran command syntax:
CALL GET_ZMUT_TYPES(NSTR,STRING,TYPES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR strings that are valid STRING values for any of the data retrieval
routines of the branch data family (input; no default allowed).
Character*1 TYPES (NSTR)
each of which contains one of the following characters indicating the
data type of the data associated with the corresponding element of
STRING (output).
'I'
Integer.
'R'
Real.
'X'
Complex.
'C'
Character.
'?'
Invalid STRING value.
Integer IERR
error code (output).
IERR = 0
No error
IERR = n
Position of the first element in STRING that
contains a value that is not a valid STRING val-
ue for any of the data retrieval routines in the
branch data family (1 < n < NSTR)
IERR = 99
Invalid NSTR value
Chapter 14
Graphical Analysis Output
This chapter defines API routines that interact with displays and files associated with the graphical analysis
capabilities of the PSS®E GUI. They will elicit no action if a GUI is not present when invoked.
14.1. POLY_PRINT
Use this API to print the results of activity POLY from a .pol results file.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_POLY_PRINT NPLOT PLOTARRAY(1)..PLOTARRAY(NPLOT) BOUNDVAL PRTPARAMS
RESFILE
Python command syntax:
poly_print(nplot, plotarray, boundval, prtparams, resfile)
Fortran command syntax:
CALL POLY_PRINT(NPLOT, PLOTARRAY, BOUNDVAL, PRTPARAMS, RESFILE)
Where:
Integer NPLOT
number of plots (input).
Integer PLOTARRAY (NPLOT)
an array of the numbers of plots, selected for printing. The base case
is marked by 0, then there are all the contingencies, beginning from
1, and the last number means all the cases together. The array con-
sists of the set of these numbers. The size of the array is equal to
NPLOT (input).
Real BOUNDVAL
boundary value for the plot area. It is equal to maximum opposing
system delta interchange used for calculations (input).
Integer PRTPARAMS
print (or not) the set of parameters used for calculations (input).
PRTPARAMS = 0
no printing of parameters.
PRTPARAMS = 1
the set of parameters will be printed.
Character*260 RESFILE
name of the existing POLY results file (.pol) file (input).
14.2. PV_PRINT
Use this API to print the results of PV analysis from the .pv results file
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PV_PRINT RESFILE RESTYPE NCONTING CONTINGARRAY(1)..
CONTINGARRAY(NCONTING) NOUTPUTS OUTPUTSARRAY(1).. OUTPUTSARRAY(NOUTPUTS)
INTERFACE ENFORCESCALE USELINESTYLES NUMBERLINES PRTPARAMS
Python command syntax:
pv_print(resfile, restype, nconting, contingarray, noutputs, outputsarray,
interface, enforcescale, uselinestyles, numberlines, prtparams)
Fortran command syntax:
CALL PV_PRINT(RESFILE, RESTYPE, NCONTING, CONTINGARRAY, NOUTPUTS,
OUTPUTSARRAY, INTERFACE, ENFORCESCALE, USELINESTYLES, NUMBERLINES,
PRTPARAMS)
Where:
Character*260 RESFILE
name of the existing .pv file (input).
Integer RESTYPE
type of the results (input).
RESTYPE = 0
bus voltage
RESTYPE = 1
generator MW
RESTYPE = 2
branch MVA flow
RESTYPE = 3
interface MW flow
RESTYPE = 4
bus voltage against interface flow
Integer NCONTING
number of specified contingencies (input).
Integer CONTINGARRAY (NCON-
TING)
an array of the numbers of specified contingencies. The base case is
marked by 0. The size of the array is equal to NCONTING (input).
Integer NOUTPUTS
number of specified outputs (input).
Integer OUTPUTSARRAY (NOUT-
PUTS)
an array of the numbers of specified outputs. The count starts from
0. The size of the array is equal to NOUTPUTS (input).
Integer INTERFACE
number of specified interface. Valid only in case of bus voltage
against interface flow (RESTYPE = 4) (input).
Integer ENFORCESCALE
allows to print the results with the different scales (input).
ENFORCESCALE = 0
the scales will be not changed according with
the results; this allows to print the results
from different files in the same scales.
ENFORCESCALE = 1
the maximum and minimum values for the
used scales will be taken from the file of re-
sults, and the printing will be done according
with these values.
Integer USELINESTYLES
use (or not) different line styles for plotting (input).
USELINESTYLES = 0
all the lines will be solid
USELINESTYLES = 1
five different (standard) styles of lines will be
used: Solid, Dash-Dash, Dot-Dot, Dash-Dot,
Dash-Dot-Dot.
Integer NUMBERLINES
put the numbers (or not) on the graphs (input).
NUMBERLINES = 0
no numbering of the graphs.
NUMBERLINES = 1
each graph will have its number for better
recognition
Integer PRTPARAMS
print (or not) the set of parameters used for calculations (input).
PRTPARAMS = 0
no printing of parameters
PRTPARAMS = 1
the set of parameters will be printed
14.3. QV_PRINT
Use this API to print the results of QV analysis from a .qv resultsfile.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_QV_PRINT RESFILE NCONTING CONTINGARRAY(1).. CONTINGARRAY(NCONTING)
ENFORCESCALE USELINESTYLES NUMBERLINES PRTPARAMS
Python command syntax:
qv_print(resfile, nconting, contingarray, enforcescale, uselinestyles,
numberlines, prtparams)
Fortran command syntax:
CALL QV_PRINT(RESFILE, NCONTING, CONTINGARRAY, ENFORCESCALE,
USELINESTYLES, NUMBERLINES, PRTPARAMS)
Where:
Character*260 RESFILE
name of the existing .qv file (input).
Integer NCONTING
number of specified contingencies (input).
Integer CONTINGARRAY (NCON-
TING)
array of the numbers of specified contingencies. The base case is
marked by 0. The size of the array is equal to NCONTING (input).
Integer ENFORCESCALE
allows to print the results with the different scales (input).
ENFORCESCALE = 0
the scales will be not changed according with
the results; this allows to print the results
from different files in the same scales
ENFORCESCALE = 1
the maximum and minimum values for the
used scales will be taken from the file of re-
sults, and the printing will be done according
with these values
Integer USELINESTYLES
use (or not) different line styles for plotting (input).
USELINESTYLES = 0
all the lines will be solid
USELINESTYLES = 1
five different (standard) styles of lines will be
used: Solid, Dash-Dash, Dot-Dot, Dash-Dot,
Dash-Dot-Dot
Integer NUMBERLINES
put the numbers (or not) on the graphs (input).
NUMBERLINES = 0
no numbering of the graphs
NUMBERLINES = 1
each graph will have its number for better
recognition
Integer PRTPARAMS
print (or not) the set of parameters used for calculations (input).
PRTPARAMS = 0
no printing of parameters
PRTPARAMS = 1
the set of parameters will be printed
14.4. SETFULLVIEWGRAPHAREA
Use this API to specify the parameters of the scales used for plotting the results of PV and QV analysis.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SETFULLVIEWGRAPHAREA AREA VAXISSHOW VAXISSTYLE VAXISCLR(1)..
VAXISCLR(3) VGRIDSHOW VGRIDSTYLE VGRIDCLR(1).. VGRIDCLR(3) HAXISSHOW
HAXISSTYLE HAXISCLR(1).. HAXISCLR(3) HGRIDSHOW HGRIDSTYLE HGRIDCLR(1)..
HGRIDCLR(3) BORDERSHOW BORDERSTYLE BORDERCLR(1).. BORDERCLR(3) SETAREACLR
AREACLR(1).. AREACLR(3)
Python command syntax:
setfullviewgrapharea(area, vaxisshow, vaxisstyle, vaxisclr, vgridshow,
vgridstyle, vgridclr, haxisshow, haxisstyle, haxisclr, hgridshow,
hgridstyle, hgridclr, bordershow, borderstyle, borderclr, setareaclr,
areaclr)
Fortran command syntax:
CALL SETFULLVIEWGRAPHAREA(AREA, VAXISSHOW, VAXISSTYLE, VAXISCLR,
VGRIDSHOW, VGRIDSTYLE, VGRIDCLR, HAXISSHOW, HAXISSTYLE, HAXISCLR,
HGRIDSHOW, HGRIDSTYLE, HGRIDCLR, BORDERSHOW, BORDERSTYLE, BORDERCLR,
SETAREACLR, AREACLR)
Where:
Integer AREA
number of the plotting area (input).
AREA = 0
QV analysis, area for Q(V) plot
AREA = 1
QV analysis, area for mismatch plot
AREA = 2
PV analysis, area for bus voltage
AREA = 3
PV analysis, area for generator MW
AREA = 4
PV analysis, area for branch MVA flow
AREA = 5
PV analysis, area for interface MW flow
AREA = 6
PV analysis, area for bus voltage against inter-
face flow.
Integer VAXISSHOW
show (or not) the vertical axis (input).
Integer VAXISSTYLE
style of the vertical axis. Valid only if VAXISSHOW=1 (input).
VAXISSTYLE = 0
solid line
VAXISSTYLE = 1
dash - dash - dash line
VAXISSTYLE = 2
dot - dot - dot line
VAXISSTYLE = 3
dash - dot line
VAXISSTYLE = 4
dash - dot - dot line
Integer VAXISCLR (3)
array of 3 elements specifying color of the vertical axis. Valid only if
VAXISSHOW=1(input).
VAXISCLR(1)
Red component; the value between 0 and
VAXISCLR(2)
Green component; the value between 0 and
VAXISCLR(3)
Blue component; the value between 0 and
Integer VGRIDSHOW
show (or not) the vertical grid (input).
Integer VGRIDSTYLE
style of the vertical grid. Valid only if VGRIDSHOW =1 (input).
VGRIDSTYLE = 0
solid line
VGRIDSTYLE = 1
dash - dash - dash line
VGRIDSTYLE = 2
dot - dot - dot line
VGRIDSTYLE = 3
dash - dot line
VGRIDSTYLE = 4
dash - dot - dot line
Integer VGRIDCLR (3)
array of 3 elements specifying color of the vertical grid. Valid only if
VGRIDSHOW =1(input).
VGRIDCLR(1)
Red component; the value between 0 and
VGRIDCLR(2)
Green component; the value between 0 and
VGRIDCLR(3)
Blue component; the value between 0 and
Integer HAXISSHOW
show (or not) the horizontal axis (input).
Integer HAXISSTYLE
style of the horizontal axis. Valid only if HAXISSHOW=1 (input).
HAXISSTYLE = 0
solid line
HAXISSTYLE = 1
dash - dash - dash line
HAXISSTYLE = 2
dot - dot - dot line
HAXISSTYLE = 3
dash - dot line
HAXISSTYLE = 4
dash - dot - dot line
Integer HAXISCLR (3)
array of 3 elements specifying color of the horizontal axis. Valid only
if HAXISSHOW=1(input).
HAXISCLR(1)
Red component; the value between 0 and
HAXISCLR(2)
Green component; the value between 0 and
HAXISCLR(3)
Blue component; the value between 0 and
Integer HGRIDSHOW
show (or not) the horizontal grid (input).
Integer HGRIDSTYLE
style of the horizontal grid. Valid only if HGRIDSHOW =1 (input).
HGRIDSTYLE = 0
solid line
HGRIDSTYLE = 1
dash - dash - dash line
HGRIDSTYLE = 2
dot - dot - dot line
HGRIDSTYLE = 3
dash - dot line
HGRIDSTYLE = 4
dash - dot - dot line
Integer HGRIDCLR (3)
array of 3 elements specifying color of the horizontal grid. Valid only
if HGRIDSHOW =1(input).
HGRIDCLR(1)
Red component; the value between 0 and
HGRIDCLR(2)
Green component; the value between 0 and
HGRIDCLR(3)
Blue component; the value between 0 and
Integer BORDERSHOW
show (or not) the border around the plot (input).
Integer BORDERSTYLE
style of the border. Valid only if BORDERSHOW =1 (input).
BORDERSTYLE = 0
solid line
BORDERSTYLE = 1
dash - dash - dash line
BORDERSTYLE = 2
dot - dot - dot line
BORDERSTYLE = 3
dash - dot line
BORDERSTYLE = 4
dash - dot - dot line
Integer BORDERCLR (3)
array of 3 elements specifying color of the border. Valid only if BOR-
DERSHOW =1(input).
BORDERCLR(1)
Red component; the value between 0 and
BORDERCLR(2)
Green component; the value between 0 and
BORDERCLR(3)
Blue component; the value between 0 and
Integer SETAREACLR
set (or not) the back color of the plotting area (input).
Integer AREACLR (3)
array of 3 elements specifying color of the plotting area. Valid only if
SETAREACLR =1(input).
AREACLR(1)
Red component; the value between 0 and
AREACLR(2)
Green component; the value between 0 and
AREACLR(3)
Blue component; the value between 0 and
14.5. SETFULLVIEWSCALE
Use this API to specify the parameters of the scales used for plotting the results of PV and QV analysis.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SETFULLVIEWSCALE SCALE LTVAL RBVAL ADJUST(1) ADJUST(2) AXISPLACE
AXISVALUE GRIDCALCTYPE GRIDSTEP GRIDMINLINES SHOWNUM (1).. SHOWNUM(3)
LTPOS INPOS RBPOS LTPLACES INPLACES RBPLACES
Python command syntax:
setfullviewscale(scale, ltval, rbval, adjust, axisplace, axisvalue,
gridcalctype, gridstep, gridminlines, shownum, ltpos, inpos, rbpos,
ltplaces, inplaces, rbplaces)
Fortran command syntax:
CALL SETFULLVIEWSCALE(SCALE, LTVAL, RBVAL, ADJUST, AXISPLACE, AXISVALUE,
GRIDCALCTYPE, GRIDSTEP, GRIDMINLINES, SHOWNUM, LTPOS, INPOS, RBPOS,
LTPLACES, INPLACES, RBPLACES)
Where:
Integer SCALE
number of the scale (input).
SCALE = 0
QV analysis, horizontal scale for Q(V) plot
SCALE = 1
QV analysis, vertical scale for Q(V) plot
SCALE = 2
QV analysis, vertical scale for mismatch plot
SCALE = 3
PV analysis, horizontal scale for incremental
transfer
SCALE = 4
PV analysis, horizontal scale for interface MW
flow (bus voltage against interface flow)
SCALE = 5
PV analysis, vertical scale for bus voltage
SCALE = 6
PV analysis, vertical scale for generator MW
SCALE = 7
PV analysis, vertical scale for branch MVA
flow
SCALE = 8
PV analysis, vertical scale for interface MW
flow
SCALE = 9
PV analysis, vertical scale for bus voltage (bus
voltage against interface flow)
Real LTVAL
left value (for horizontal scale) or top value (for vertical scale) (in-
put).
Real RBVAL
right value (for horizontal scale) or bottom value (for vertical scale)
(input).
Integer ADJUST (2)
array of 2 elements specifying (input).
ADJUST(1)
to adjust (or not) the left (top) value of the
scale
ADJUST(2)
to adjust (or not) the right (bottom) value of
the scale
Integer AXISPLACE
place of the axis (input).
AXISPLACE = 0
on the left (top) border
AXISPLACE = 1
the axis place is set in AXISVALUE
AXISPLACE = 2
on the right (bottom) border
AXISPLACE = 3
undefined, the exact value will be calculated
Real AXISVALUE
place of the axis. Valid only in case AXISPLACE = 1 (input).
Integer GRIDCALCTYPE
way the grid is calculated (input).
GRIDCALCTYPE = 0
grid step is set in GRIDSTEP
GRIDCALCTYPE = 1
grid is defined by minimum grid lines set in
GRIDMINLINES
Real GRIDSTEP
tep of the grid. Valid only in case GRIDCALCTYPE = 0 (input).
Integer GRIDMINLINES
Minimum number of the grid lines. Valid only in case GRIDCALCTYPE
= 1 (input).
Integer SHOWNUM (3)
array of 3 elements specifying (input).
SHOWNUM(1)
to show (or not) the left (top) value of the
scale
SHOWNUM(2)
to show (or not) all the intermediate values
for the grid
SHOWNUM(3)
to show (or not) the right (bottom) value of
the scale
Integer LTPOS
place of the left (top) value relative to the left (top) border (input).
LTPOS = 0
to the left of the border (above the border)
LTPOS = 1
centered to the border
LTPOS = 2
to the right of the border (below the border)
Integer INPOS
place of the intermediate values relative to the intermediate grid
lines (input).
INPOS = 0
to the left of the line (above the line)
INPOS = 1
centered to the line
INPOS = 2
to the right of the line (below the line)
Integer RBPOS
place of the right (bottom) value relative to the right (bottom) border
(input).
RBPOS = 0
to the left of the border (above the border)
RBPOS = 1
centered to the border
RBPOS = 2
to the right of the border (below the border)
Integer LTPLACES
number of digits to the right of the decimal point for the left (top)
value (input).
Integer INPLACES
number of digits to the right of the decimal point for intermediate
values (input).
Integer RBPLACES
number of digits to the right of the decimal point for the right (bot-
tom) value (input).
Chapter 15
Study Project
15.1. CLOSESCENARIOFILE
This API routine is obsolete. It has been replaced by the API routine  SCENARIOCLOSE .
Use this API to close the currently open Scenario. If a file in the active group has was specified to "Load
Last", this file will be opened prior to the closing of the Scenario.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CLOSESCENARIOFILE
Python command syntax:
closescenariofile()
Fortran command syntax:
CALL CLOSESCENARIOFILE()
15.2. NEWSCENARIOFILE
This API routine is obsolete. It has been replaced by the API routine  SCENARIONEW .
Use this API to create a new Scenario. At least one group must be added to the Scenario through SCE-
NARIOGROUPADD before files may be added to it. If adding files through file tracking is also desired, a
group must become the active group which can be done by calling SCENARIOGROUPOPEN.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_NEWSCENARIOFILE SFILE
Python command syntax:
newscenariofile(sfile)
Fortran command syntax:
CALL NEWSCENARIOFILE(SFILE)
Where:
Character*260 SFILE
full file path of the new scenario file (input; blank by default. The
name of the Scenario will be determined by the file name portion of
the full file path. When the default is used no name is given to the
Scenario and a full file name will be required upon saving. The root
path of the Scenario will be determined by the path portion of the
full file path. When the default is used the root path will default to
the current working directory).
15.3. OPENSCENARIOFILE
This API routine is obsolete. It has been replaced by the API routine  SCENARIOOPEN .
Use this API to open a previously created Scenario.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_OPENSCENARIOFILE SFILE
Python command syntax:
openscenariofile(sfile)
Fortran command syntax:
CALL OPENSCENARIOFILE(SFILE)
Where:
Character*260 SFILE
full file path of the scenario file to open (input; no default allowed).
15.4. SAVESCENARIOFILE
This API routine is obsolete. It has been replaced by the API routine  SCENARIOSAVE .
Use this API to save the currently open Scenario.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_SAVESCENARIOFILE SFILE
Python command syntax:
savescenariofile(sfile)
Fortran command syntax:
CALL SAVESCENARIOFILE (SFILE)
Where:
Character*260 SFILE
full file path to save the scenario file to (input; unchanged by default.
When the default is used the Scenario will be saved to the last file-
name given in a SCENARIONEW, SCENARIOOPEN, or SCENARIOSAVE
operation, if a call to SCENARIONEW with default arguments was the
previous call, the Scenario will not be saved due to no previous file-
name being available).
15.5. SCENARIOCLOSE
This API routine is obsolete. It has been replaced by the API routine  stdyprojnew .
Use this API to close the currently open Scenario. If a file in the active group has was specified to "Load
Last", this file will be opened prior to the closing of the Scenario.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOCLOSE
Python command syntax:
ierr = scenarioclose()
Fortran command syntax:
CALL SCENARIOCLOSE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
15.6. SCENARIOCOPYFILE
This API routine is obsolete.
Use this API to copy a file from one group to another group.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOCOPYFILE SRCGROUP SFILE DSTGROUP
Python command syntax:
ierr = scenariocopyfile(srcgroup, sfile, dstgroup)
Fortran command syntax:
CALL SCENARIOCOPYFILE(SRCGROUP, SFILE, DSTGROUP, IERR)
Note:
This API routine is deprecated.
Where:
Character*72 SRCGROUP
name of the group containing the file to be copied (input; no default
allowed).
Character*260 SFILE
name of the file to be copied (input; no default allowed).
Character*72 DSTGROUP
name of the group the file will be copied to (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 2
invalid file name
IERR = 3
specified group not found
IERR = 4
specified file not found
15.7. SCENARIOFILEADD
This API routine is obsolete. It has been replaced by the API routine  stdyprojinputdatasetadd .
Use this API to add a file to the specified group.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOFILEADD SGROUP SFILE STYPE LOAD SARGS
Python command syntax:
ierr = scenariofileadd(sgroup, sfile, stype, load, sargs)
Fortran command syntax:
CALL SCENARIOFILEADD(SGROUP, SFILE, STYPE, LOAD, SARGS, IERR)
Where:
Character*72 SGROUP
name of the group to add a file to (input; no default allowed).
Character*260 SFILE
name of the file to add (input; no default allowed).
Character*8 STYPE
file type identifier for the specified file (input; blank by default).
Integer LOAD
file's position in the load order of its group. A load order of 0 specifies
that the file is not loaded (input; 0 by default).
Character*260 SARGS
argument string to be used for the file when automatically opening
the file (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 2
invalid file name
IERR = 3
specified group not found
15.8. SCENARIOFILECOUNT
This API routine is obsolete.
Use this API to retrieve the number of files in a specified group in the Scenario.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, nfiles = scenariofilecount(sgroup)
Fortran command syntax:
CALL SCENARIOFILECOUNT(SGROUP, NFILES, IERR)
Note:
This API routine is deprecated.
Where:
Character*72 SGROUP
group to retrieve the file count of input (input; ignored).
Integer NFILES
number of the files in the specified group (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 3
specified group not found
15.9. SCENARIOFILEGETATTRS
This API routine is obsolete.
Use this API to retrieve the attributes of the specified file.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, stype, load, sargs = scenariofilegetattrs(sgroup, sfile)
Fortran command syntax:
CALL SCENARIOFILEGETATTRS(SGROUP, SFILE, STYPE, LOAD, SARGS, IERR)
Note:
This API routine is deprecated.
Where:
Character*72 SGROUP
group that contains the specified file (input; no default allowed).
Character*260 SFILE
name of the file whose attributes are to be retrieved (input; no de-
fault allowed).
Character*8 STYPE
file type identifier for the specified file (output).
Integer LOAD
Denotes the file's position in the load order of its group. A load order
of 0 specifies that the file is not loaded (output).
Character*260 SARGS
argument string to be used for the file when automatically opening
the file (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 3
specified group not found
IERR = 4
specified file not found
15.10. SCENARIOFILEGETCOMMENTS
This API routine is obsolete.
Use this API to retrieve the comments for the specified file.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, comments = scenariofilegetcomments(sgroup, sfile)
Fortran command syntax:
CALL SCENARIOFILEGETCOMMENTS(SGROUP, SFILE, COMMENTS, IERR)
Note:
This API routine is deprecated.
Where:
Character*72 SGROUP
group that contains the specified file (input; no default allowed).
Character*260 SFILE
name of the file whose attributes are to be retrieved (input; no de-
fault allowed).
Character COMMENTS
the comment string for the specified file. Use SCENARIOFILELENGTH-
COMMENTS to get required buffer size, if needed. (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 3
specified group not found
IERR = 4
specified file not found
15.11. SCENARIOFILELENGTHCOMMENTS
This API routine is obsolete.
Use this API to determine the buffer size needed to hold the comments for the specified file.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, length = scenariofilelengthcomments(sgroup, sfile)
Fortran command syntax:
CALL SCENARIOFILELENGTHCOMMENTS(SGROUP, SFILE, LENGTH, IERR)
Note:
This API routine is deprecated.
Where:
Character*72 SGROUP
group that contains the specified file (input; no default allowed).
Character*260 SFILE
name of the file whose comment length is to be returned (input; no
default allowed).
Integer LENGTH
length of the Scenario comment string (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 3
specified group not found
IERR = 4
specified file not found
15.12. SCENARIOFILELIST
This API routine is obsolete.
Use this API to retrieve the list of files in the specified group.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, sfiles = scenariofilelist(sgroup)
Fortran command syntax:
CALL SCENARIOFILELIST(SGROUP, NFILES, SFILES, IERR)
Note:
This API routine is deprecated.
Where:
Character*72 SGROUP
group to retrieve the file list of (input; no default allowed).
Integer NFILES
max number of files to list (input; no default allowed).
Character*260 SFILES (NFILES)
list of files in the specified group (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 3
specified group not found
15.13. SCENARIOFILEREMOVE
This API routine is obsolete. It has been replaced by the API routine  stdyprojinputdatasetremove .
Use this API to remove a file from the specified group.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOFILEREMOVE SGROUP SFILE
Python command syntax:
ierr = scenariofileremove(sgroup, sfile)
Fortran command syntax:
CALL SCENARIOFILEREMOVE(SGROUP, SFILE, IERR)
Where:
Character*72 SGROUP
name of the group to remove a file from (input; no default allowed).
Character*260 SFILE
name of the file to be removed (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 2
invalid file name
IERR = 3
specified group not found
IERR = 4
specified file not found
15.14. SCENARIOFILERENAME
This API routine is obsolete.
Use this API to rename one of the files in the Scenario.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOFILERENAME  SGROUP SFILE SNEWNAME
Python command syntax:
ierr = scenariofilerename(sgroup, sfile, snewname)
Fortran command syntax:
CALL SCENARIOFILERENAME(SGROUP, SFILE, SNEWNAME, IERR)
Note:
This API routine is deprecated.
Where:
Character*72 SGROUP
group that contains the specified file (input; no default allowed).
Character*260 SFILE
name of the file whose name is to be changed (input; no default al-
lowed).
Character*260 SNEWNAME
new name to be given to the specified file (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 2
invalid file name
IERR = 3
specified group not found
IERR = 4
specified file not found
15.15. SCENARIOFILESETATTRS
This API routine is obsolete.
Use this API to modify the attributes of the specified file.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOFILESETATTRS SGROUP SFILE STYPE LOAD SARGS
Python command syntax:
ierr = scenariofilesetattrs(sgroup, sfile, stype, load, sargs)
Fortran command syntax:
CALL SCENARIOFILESETATTRS(SGROUP, SFILE, STYPE, LOAD, SARGS, IERR)
Note:
This API routine is deprecated.
Where:
Character*72 SGROUP
group that contains the specified file (input; no default allowed).
Character*260 SFILE
name of the file whose attributes are to be modified (input; no de-
fault allowed).
Character*8 STYPE
new file type identifier for the specified file (input; ignored).
Integer LOAD
file's new position in the load order of its group. A load order of 0
specifies that the file is not loaded (input; ignored).
Character*260 SARGS
argument string to be used for the file when automatically opening
the file (input; ignored).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 3
specified group not found
IERR = 4
specified file not found
15.16. SCENARIOFILESETCOMMENTS
This API routine is obsolete.
Use this API to define or modify the comments for the specified file.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOFILESETCOMMENTS SGROUP SFILE NCOMMENTBLOCKS COMMENTS APPEND
Python command syntax:
ierr = scenariofilesetcomments(sgroup, sfile, ncommentblocks, comments,
append)
Fortran command syntax:
CALL SCENARIOFILESETCOMMENTS(SGROUP, SFILE, NCOMMENTBLOCKS, COMMENTS,
APPEND, IERR)
Note:
This API routine is deprecated.
Where:
Character*72 SGROUP
group that contains the specified file (input; no default allowed).
Character*260 SFILE
name of the file whose attributes are to be modified (input; no de-
fault allowed).
Integer NCOMMENTBLOCKS
number of 72 character strings that make up the comment. In
python, this number can be set to 1 and the full comment string giv-
en as the first comment block (input; 0 by default).
Character*72 COMMENTS (NCOM-
MENTBLOCKS)
comment string to be defined for or added to the comments for the
specified file (input; unchanged).
Logical APPEND
flag for appending comments. If TRUE, COMMENTS is appended to
the current comments. If FALSE, the current comments are overwrit-
ten by COMMENTS (input; FALSE).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 3
specified group not found
IERR = 4
specified file not found
15.17. SCENARIOGETATTRS
This API routine is obsolete.
Use this API to retrieve the attributes of the Scenario.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, rootpath, startupgroup, creationdate, createdby, changedate,
changedby, name, version, versionpsse = scenariogetattrs()
Fortran command syntax:
CALL SCENARIOGETATTRS(ROOTPATH, STARTUPGROUP, CREATIONDATE, CREATEDBY,
CHANGEDATE, CHANGEDBY, NAME, VERSION, VERSIONPSSE, IERR)
Note:
This API routine is deprecated.
Where:
Character*260 ROOTPATH
root path of the Scenario (output).
Character*72 STARTUPGROUP
name of the startup group (output).
Character*23 CREATIONDATE
date of creation (output).
Character*256 CREATEDBY
username of the creator (output).
Character*23 CHANGEDATE
last date of modification (output).
Character*256 CHANGEDBY
username of the last modifier (output).
Character*260 NAME
name of the Scenario (output).
Character*14 VERSION
version of Scenario the file was saved under (output).
Character*14 VERSIONPSSE
version of PSSE the file was saved under (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
15.18. SCENARIOGETCOMMENTS
This API routine is obsolete.
Use this API to retrieve the Scenario comments.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, comments = scenariogetcomments()
Fortran command syntax:
CALL SCENARIOGETCOMMENTS(COMMENTS, IERR)
Note:
This API routine is deprecated.
Where:
Character COMMENTS
the comment string for the Scenario. Use SCENARIOLENGTHCOM-
MENTS to get required buffer size, if needed. (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
15.19. SCENARIOGETOPT
This API routine is obsolete.
Use this API to retrieve the Scenario options. Note: Scenario settings are not attached to the Scenario file.
They are user preferences that are saved on the user's machine.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, trackopt, uziprootopt, uziplclpopt, uziplclopt, uziprmtpopt,
uziprmtopt = scenariogetopt()
Fortran command syntax:
CALL SCENARIOGETOPT(TRACKOPT, UZIPROOTOPT, UZIPLCLPOPT, UZIPLCLOPT,
UZIPRMTPOPT, UZIPRMTOPT, IERR)
Note:
This API routine is deprecated.
Where:
Integer TRACKOPT
setting for file tracking (output).
TRACKOPT = 0
tracking is turned off.
TRACKOPT = 1
the user will be prompted as soon as possible
when a new file is being tracked
TRACKOPT = 2
the user will be prompted about tracked files
when the current active group is being closed
TRACKOPT = 3
tracked files will be added to the current ac-
tive group immediately.
Integer UZIPROOTOPT
setting for conflict resolution for root files (output).
UZIPROOTOPT = 0
skip the file.
UZIPROOTOPT = 1
prompt the user for action.
UZIPROOTOPT = 2
overwrite the file on disk.
Integer UZIPLCLPOPT
setting for placement of local files (output).
UZIPLCLPOPT = 0
do not unzip.
UZIPLCLPOPT = 1
unzip to the root path.
UZIPLCLPOPT = 2
unzip to the same path the file was at before
the file was zipped.
UZIPLCLPOPT = 3
unzip to the same path the file was at before,
relative to the root path.
Integer UZIPLCLOPT
setting for conflict resolution for local files (output).
UZIPLCLOPT = 0
skip the file.
UZIPLCLOPT = 1
prompt the user for action.
UZIPLCLOPT = 2
overwrite the file on disk.
Integer UZIPRMTPOPT
setting for placement of remote files Note: Cannot choose to unzip
remote files by relative path (output).
UZIPRMTPOPT = 0
do not unzip.
UZIPRMTPOPT = 1
unzip to the root path.
UZIPRMTPOPT = 2
unzip to the same path the file was at before
the file was zipped.
Integer UZIPRMTOPT
setting for conflict resolution for remote files (output).
UZIPRMTOPT = 0
skip the file.
UZIPRMTOPT = 1
prompt the user for action.
UZIPRMTOPT = 2
overwrite the file on disk.
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
15.20. SCENARIOGROUPADD
This API routine is obsolete. It has been replaced by the API routine  stdyprojvariantadd .
Use this API to add a group to the Scenario.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOGROUPADD SGROUP
Python command syntax:
ierr = scenariogroupadd(sgroup)
Fortran command syntax:
CALL SCENARIOGROUPADD(SGROUP, IERR)
Where:
Character*72 SGROUP
name of the new group to add to the Scenario (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 2
invalid group name
15.21. SCENARIOGROUPCOUNT
This API routine is obsolete.
Use this API to retrieve the number of groups in the Scenario.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, ngroups = scenariogroupcount()
Fortran command syntax:
CALL SCENARIOGROUPCOUNT(NGROUPS, IERR)
Note:
This API routine is deprecated.
Where:
Integer NGROUPS
number of the group in the Scenario (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
15.22. SCENARIOGROUPGETCOMMENTS
This API routine is obsolete.
Use this API to retrieve the comments for the specified group.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, comments = scenariogroupgetcomments(sgroup)
Fortran command syntax:
CALL SCENARIOGROUPGETCOMMENTS(SGROUP, COMMENTS, IERR)
Note:
This API routine is deprecated.
Where:
Character*72 SGROUP
name of the group whose comments are to be returned (input; no
default allowed).
Character COMMENTS
the comment string for the specified group. Use SCENARIOGROU-
PLENGTHCOMMENTS to get required buffer size, if needed. (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 3
specified group not found
15.23. SCENARIOGROUPLENGTHCOMMENTS
This API routine is obsolete.
Use this API to determine the buffer size needed to hold the comments for the specified group.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, length = scenariogrouplengthcomments(sgroup)
Fortran command syntax:
CALL SCENARIOGROUPLENGTHCOMMENTS(SGROUP, LENGTH, IERR)
Note:
This API routine is deprecated.
Where:
Character*72 SGROUP
name of the group whose comment length is to be returned (input;
no default allowed).
Integer LENGTH
length of the comment string for the specified group (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 3
specified group not found
15.24. SCENARIOGROUPLIST
This API routine is obsolete.
Use this API to retrieve the list of groups in the Scenario.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, sgroups = scenariogrouplist()
Fortran command syntax:
CALL SCENARIOGROUPLIST(NGROUPS, SGROUPS, IERR)
Note:
This API routine is deprecated.
Where:
Integer NGROUPS
max number of groups to list (input; no default allowed).
Character*72 SGROUPS
(NGROUPS)
list of groups in the Scenario (output; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
15.25. SCENARIOGROUPOPEN
This API routine is obsolete. It has been replaced by the API routine  stdyprojsetcurrentvariant .
Use this API to add a group to the Scenario.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOGROUPOPEN SGROUP
Python command syntax:
ierr = scenariogroupopen(sgroup)
Fortran command syntax:
CALL SCENARIOGROUPOPEN(SGROUP, IERR)
Where:
Character*72 SGROUP
name of the group to open (input; ignored by default. When default
is used the startup group will be opened if one is defined in the Sce-
nario. If the name of a group in the Scenario is given, that group will
be opened. If the string is blank or does not match any of the group
names in the Scenario no group is opened).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 3
specified group not found
15.26. SCENARIOGROUPREMOVE
This API routine is obsolete. It has been replaced by the API routine  stdyprojvariantremove .
Use this API to remove a group from the Scenario.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOGROUPREMOVE SGROUP
Python command syntax:
ierr = scenariogroupremove (sgroup)
Fortran command syntax:
CALL SCENARIOGROUPREMOVE (SGROUP, IERR)
Where:
Character*72 SGROUP
name of the group to be removed from the Scenario (input; no de-
fault allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 3
specified group not found
15.27. SCENARIOGROUPRENAME
This API routine is obsolete. It has been replaced by the API routine  stdyprojvariantrename .
Use this API to rename one of the groups in the Scenario.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOGROUPRENAME SGROUP SNEWNAME
Python command syntax:
ierr = scenariogrouprename(sgroup, snewname)
Fortran command syntax:
CALL SCENARIOGROUPRENAME(SGROUP, SNEWNAME, IERR)
Where:
Character*72 SGROUP
name of the group to be renamed (input; no default allowed).
Character*72 SNEWNAME
new name to be given to the specified group (input; no default al-
lowed).
Integer IERR
error code (output).
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 2
invalid group name
IERR = 3
specified group not found
15.28. SCENARIOGROUPSETCOMMENTS
This API routine is obsolete.
Use this API to define or modify the comments for the specified group.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOGROUPSETCOMMENTS SGROUP NCOMMENTBLOCKS COMMENTS APPEND
Python command syntax:
ierr = scenariogroupsetcomments(sgroup, ncommentblocks, comments, append)
Fortran command syntax:
CALL SCENARIOGROUPSETCOMMENTS(SGROUP, NCOMMENTBLOCKS, COMMENTS, APPEND,
IERR)
Note:
This API routine is deprecated.
Where:
Character*72 SGROUP
name of the group whose comments are to be modified (input; no
default allowed).
Integer NCOMMENTBLOCKS
number of 72 character strings that make up the comment. In
python, this number can be set to 1 and the full comment string giv-
en as the first comment block (input; 0 by default).
Character*72 COMMENTS (NCOM-
MENTBLOCKS)
comment string to be defined for or added to the comments for the
specified group (input; unchanged).
Logical APPEND
flag for appending comments. If TRUE, COMMENTS is appended to
the current comments. If FALSE, the current comments are overwrit-
ten by COMMENTS (input; FALSE).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 3
specified group not found
15.29. SCENARIOISDIRTY
This API routine is obsolete.
Use this API to determine if there are any unsaved changes in the current Scenario.
This API routine was first introduced in release 33.0.0.
Python command syntax:
isdirty = scenarioisdirty()
Fortran command syntax:
CALL SCENARIOISDIRTY(ISDIRTY)
Note:
This API routine is deprecated.
Where:
Logical ISDIRTY
TRUE when the Scenario in memory currently contains unsaved
changes (output).
15.30. SCENARIOISVALID
This API routine is obsolete.
Use this API to determine if there is a valid Scenario in memory.
This API routine was first introduced in release 33.0.0.
Python command syntax:
isvalid = scenarioisvalid()
Fortran command syntax:
CALL SCENARIOISVALID(ISVALID)
Note:
This API routine is deprecated.
Where:
Logical ISVALID
TRUE when a valid Scenario is in memory, currently returns FALSE
when in Zip Mode (output).
15.31. SCENARIOLENGTHCOMMENTS
This API routine is obsolete.
Use this API to determine the buffer size needed to hold the current Scenario comments.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, length = scenariolengthcomments()
Fortran command syntax:
CALL SCENARIOLENGTHCOMMENTS(LENGTH, IERR)
Note:
This API routine is deprecated.
Where:
Integer LENGTH
length of the Scenario comment string (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
15.32. SCENARIOMODELGROUP
This API routine is obsolete. It has been replaced by the API routine  stdyprojvariantclone .
Use this API to create a new group that is identical to another group.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOMODELGROUP SGROUP SNEWNAME
Python command syntax:
ierr = scenariomodelgroup(sgroup, snewname)
Fortran command syntax:
CALL SCENARIOMODELGROUP(SGROUP, SNEWNAME, IERR)
Where:
Character*72 SGROUP
name of the group to be copied (input; no default allowed).
Character*72 SNEWNAME
name of the new group (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 2
invalid file name
IERR = 3
specified group not found
15.33. SCENARIOMOVEFILE
This API routine is obsolete.
Use this API to move a file from one group to another group.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOMOVEFILE SRCGROUP SFILE DSTGROUP
Python command syntax:
ierr = scenariomovefile(srcgroup, sfile, dstgroup)
Fortran command syntax:
CALL SCENARIOMOVEFILE(SRCGROUP, SFILE, DSTGROUP, IERR)
Note:
This API routine is deprecated.
Where:
Character*72 SRCGROUP
name of the group containing the file to be moved (input; no default
allowed).
Character*260 SFILE
name of the file to be moved (input; no default allowed).
Character*72 DSTGROUP
name of the group the file will be moved to (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 2
invalid file name
IERR = 3
specified group not found
IERR = 4
specified file not found
15.34. SCENARIONEW
This API routine is obsolete. It has been replaced by the API routine  stdyprojnew .
Use this API to create a new Scenario. At least one group must be added to the Scenario through SCE-
NARIOGROUPADD before files may be added to it. If adding files through file tracking is also desired, a
group must become the active group which can be done by calling SCENARIOGROUPOPEN.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIONEW SFILE
Python command syntax:
ierr = scenarionew(sfile)
Fortran command syntax:
CALL SCENARIONEW(SFILE, IERR)
Where:
Character*260 SFILE
full file path of the new scenario file (input; blank by default. The
name of the Scenario will be determined by the file name portion of
the full file path. When the default is used no name is given to the
Scenario and a full file name will be required upon saving. The root
path of the Scenario will be determined by the path portion of the
full file path. When the default is used the root path will default to
the current working directory).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
15.35. SCENARIOOPEN
This API routine is obsolete. It has been replaced by the API routine  stdyprojopen .
Use this API to open a previously created Scenario.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOOPEN SFILE SGROUP
Python command syntax:
ierr = scenarioopen(sfile, sgroup)
Fortran command syntax:
CALL SCENARIOOPEN(SFILE, SGROUP, IERR)
Where:
Character*260 SFILE
full file path of the scenario file to open (input; no default allowed).
Character*72 SGROUP
name of the group to open when the scenario is loaded. When the
default is used the startup group will be opened if one is defined in
the Scenario. If the name of a group in the Scenario is given, that
group will be opened. If the string is blank or does not match any of
the group names in the Scenario, no group is opened. (input; blank
by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 2
file path is invalid
15.36. SCENARIOSAVE
This API routine is obsolete. It has been replaced by the API routine  stdyprojrename .
Use this API to save the currently open Scenario.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOSAVE SFILE
Python command syntax:
ierr = scenariosave(sfile)
Fortran command syntax:
CALL SCENARIOSAVE(SFILE, IERR)
Where:
Character*260 SFILE
full file path to save the scenario file to (input; unchanged by default.
When the default is used the Scenario will be saved to the last file-
name given in a SCENARIONEW, SCENARIOOPEN, or SCENARIOSAVE
operation, if a call to SCENARIONEW with default arguments was the
previous call, the Scenario will not be saved due to no previous file-
name being available).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 2
file path is invalid
15.37. SCENARIOSETATTRS
This API routine is obsolete.
Use this API to modify the root path and startup group attributes of the Scenario.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOSETATTRS ROOTPATH STARTUPGROUP
Python command syntax:
ierr = scenariosetattrs(rootpath, startupgroup)
Fortran command syntax:
CALL SCENARIOSETATTRS(ROOTPATH, STARTUPGROUP, IERR)
Note:
This API routine is deprecated.
Where:
Character*260 ROOTPATH
directory to be used as the root path of the Scenario (input; un-
changed).
Character*72 STARTUPGROUP
name of the group to be designated as the startup group (input; un-
changed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
IERR = 3
specified group not found
15.38. SCENARIOSETCOMMENTS
This API routine is obsolete.
Use this API to define or modify the Scenario comments.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOSETCOMMENTS NCOMMENTBLOCKS COMMENTS APPEND
Python command syntax:
ierr = scenariosetcomments(ncommentblocks, comments, append)
Fortran command syntax:
CALL SCENARIOSETCOMMENTS(NCOMMENTBLOCKS, COMMENTS, APPEND, IERR)
Note:
This API routine is deprecated.
Where:
Integer NCOMMENTBLOCKS
number of 72 character strings that make up the comment. In
python, this number can be set to 1 and the full comment string giv-
en as the first comment block (input; 0 by default).
Character*72 COMMENTS (NCOM-
MENTBLOCKS)
comment string to be defined for or added to the comments for the
Scenario (input; unchanged).
Logical APPEND
flag for appending comments. If TRUE, COMMENTS is appended to
the current Scenario comments. If FALSE, the current Scenario com-
ments are overwritten by COMMENTS (input; FALSE).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
15.39. SCENARIOSETOPT
This API routine is obsolete.
Use this API to modify the Scenario options. Note: Scenario settings are not attached to the Scenario file.
They are user preferences that are saved on the user's machine.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOSETOPT TRACKOPT UZIPROOTOPT UZIPLCLPCOPT UZIPLCLOPT
UZIPRMTPCOPT UZIPRMTOPT
Python command syntax:
ierr = scenariosetopt(trackopt, uziprootopt, uziplclpcopt, uziplclopt,
uziprmtpcopt, uziprmtopt)
Fortran command syntax:
CALL SCENARIOSETOPT(TRACKOPT, UZIPROOTOPT, UZIPLCLPCOPT, UZIPLCLOPT,
UZIPRMTPCOPT, UZIPRMTOPT, IERR)
Note:
This API routine is deprecated.
Where:
Integer TRACKOPT
setting for file tracking (input; unchanged).
TRACKOPT = 0
The user will not be prompted about tracked
files. If there are files that are currently being
tracked the user will be prompted as soon as
possible for those files.
TRACKOPT = 1
The user will be prompted as soon as possible
when a new file is being tracked
TRACKOPT = 2
The user will be prompted about tracked files
when the current active group is being closed
TRACKOPT = 3
Tracked files will be added to the current ac-
tive group immediately. If there are files that
are currently being tracked the user will be
prompted as soon as possible for those files.
Integer UZIPROOTOPT
setting for conflict resolution for root files (input; unchanged).
UZIPROOTOPT = 0
Skip the file.
UZIPROOTOPT = 1
Prompt the user for action.
UZIPROOTOPT = 2
Overwrite the file on disk.
Integer UZIPLCLPCOPT
setting for placement of local files (input; unchanged).
UZIPLCLPCOPT = 0
Do not unzip.
UZIPLCLPCOPT = 1
Unzip to the root path.
UZIPLCLPCOPT = 2
Unzip to the same path the file was at before
the file was zipped.
UZIPLCLPCOPT = 3
Unzip to the same path the file was at before,
relative to the root path.
Integer UZIPLCLOPT
setting for conflict resolution for local files (input; unchanged).
UZIPLCLOPT = 0
Skip the file.
UZIPLCLOPT = 1
Prompt the user for action.
UZIPLCLOPT = 2
Overwrite the file on disk.
Integer UZIPRMTPCOPT
setting for placement of remote files (input; unchanged by default).
Note: Cannot choose to unzip remote files by relative path).
UZIPRMTPCOPT = 0
Do not unzip.
UZIPRMTPCOPT = 1
Unzip to the root path.
UZIPRMTPCOPT = 2
Unzip to the same path the file was at before
the file was zipped.
Integer UZIPRMTOPT
setting for conflict resolution for remote files (input; unchanged).
UZIPRMTOPT = 0
Skip the file.
UZIPRMTOPT = 1
Prompt the user for action.
UZIPRMTOPT = 2
Overwrite the file on disk.
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
15.40. SCENARIOTRACKFILEADD
This API routine is obsolete.
Use this API to add the files currently being tracked.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOTRACKFILEADD SGROUP NFILES INDEXES DISCARD
Python command syntax:
ierr = scenariotrackfileadd(sgroup, nfiles, indexes, discard)
Fortran command syntax:
CALL SCENARIOTRACKFILEADD(SGROUP, NFILES, INDEXES, DISCARD, IERR)
Note:
This API routine is deprecated.
Where:
Character*72 SGROUP
group to add tracked file to (input; current active group).
Integer NFILES
number of files currently being tracked to add (input; no default al-
lowed).
Integer INDEXES (NFILES)
indexes of the files to add based on the list from SCENARIOTRACK-
FILEADD (input; no default allowed).
Logical DISCARD
a flag to specify whether or not to discard the files being tracked that
were not added (input; FALSE).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
15.41. SCENARIOTRACKFILELIST
This API routine is obsolete.
Use this API to retrieve the list of files being tracked.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, sfiles, stypes = scenariotrackfilelist()
Fortran command syntax:
CALL SCENARIOTRACKFILELIST(NFILES, SFILES, STYPES, IERR)
Note:
This API routine is deprecated.
Where:
Integer NFILES
max number of files currently being tracked to return (input; no de-
fault allowed).
Character*260 SFILES (NFILES)
list of files currently being tracked (output).
Character*8 STYPES (NFILES)
list of file type identifiers for each file being tracked (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
15.42. SCENARIOTRACKFILENUM
This API routine is obsolete.
Use this API to retrieve the current number of files being tracked.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, nfiles = scenariotrackfilenum()
Fortran command syntax:
CALL SCENARIOTRACKFILENUM(NFILES, IERR)
Note:
This API routine is deprecated.
Where:
Integer NFILES
number of files currently being tracked (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
15.43. SCENARIOUNZIP
This API routine is obsolete.
Use this API to unzip a zipped Scenario.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOUNZIP SFILE
Python command syntax:
ierr = scenariounzip(sfile)
Fortran command syntax:
CALL SCENARIOUNZIP(SFILE, IERR)
Note:
This API routine is deprecated.
Where:
Character*260 SFILE
full file path of the scenario archive to unzip (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
no conflicts occurred
IERR > 0
conflicts occurred
15.44. SCENARIOUNZIPPROBLEMS
This API routine is obsolete.
Use this API to retrieve the problems that occurred during the last unzip attempt.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, indexes, problems, paths, types = scenariounzipproblems()
Fortran command syntax:
CALL SCENARIOUNZIPPROBLEMS(ERRCNT, INDEXES, PROBLEMS, PATHS, TYPES, IERR)
Note:
This API routine is deprecated.
Where:
Integer ERRCNT
return value from either SCENARIOUNZIP or SCENARIOUNZIPSO-
LUTIONS (input; no default allowed).
Integer INDEXES (CNULLTERMLEN) internal problem index which will be used in SCENARIOUNZIPSO-
LUTIONS (output).
Integer PROBLEMS (CNULL-
TERMLEN)
problems that were encountered (output).
PROBLEMS = 0
file already exists.
PROBLEMS = 1
path does not exist.
PROBLEMS = 2
a file with the specified name does not exist
in the archive.
PROBLEMS = 3
a directory with the specified file name al-
ready exists.
Character*260 PATHS
full file paths of all files that had problems being extracted (output).
Integer TYPES (CNULLTERMLEN)
file types associated with each file (output).
Integer IERR
error code (output).
IERR = 0
no conflicts occurred
IERR > 0
conflicts occurred
15.45. SCENARIOUNZIPSOLUTIONS
This API routine is obsolete.
Use this API to submit potential solutions to the problems that occurred during the last unzip attempt.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOUNZIPSOLUTIONS NSOLUTIONS INDEXES SOLUTIONS PATHS
Python command syntax:
ierr = scenariounzipsolutions(nsolutions, indexes, solutions, paths)
Fortran command syntax:
CALL SCENARIOUNZIPSOLUTIONS(NSOLUTIONS, INDEXES, SOLUTIONS, PATHS, IERR)
Note:
This API routine is deprecated.
Where:
Integer NSOLUTIONS
number of solutions being submitted (input; no default allowed).
Integer INDEXES (NSOLUTIONS)
internal problem indexes which were obtained from SCENARIOUNZIP-
PROBLEMS (input; no default allowed).
Integer SOLUTIONS (NSOLUTIONS) solutions to attempt Note: These solutions do not apply to all prob-
lems. For example if the file is missing from the archive only a solu-
tion of 0 will solve the problem (input; no default allowed).
SOLUTIONS = 0
skip the file.
SOLUTIONS = 1
retry to unzip, possibly with a different file
name.
SOLUTIONS = 2
to overwrite the current item on disk.
Character*260 PATHS (NSO-
LUTIONS)
used to attempt to unzip a file to a new path or under a new name
All name changes will be reflected in the Scenario. If no name is
specified for a particular problem the name will not change (input).
Integer IERR
error code (output).
IERR = 0
no conflicts occurred
IERR > 0
conflicts occurred
15.46. SCENARIOZIP
This API routine is obsolete.
Use this API to zip up the current Scenario.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOZIP SFILE
Python command syntax:
ierr = scenariozip(sfile)
Fortran command syntax:
CALL SCENARIOZIP(SFILE, IERR)
Note:
This API routine is deprecated.
Where:
Character*260 SFILE
full file path of the file to zip the scenario to (input; unchanged by
default). When the default is used the name of the zip will be the
same name as the Scenario but with the ZIP extension instead of the
PSSXML extension. If a different name is given the Scenario's name
and the Scenario PSSXML file name will be changed to reflect the
new name).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no Scenario in memory
15.47. SCENARIOZIPACTIVE
This API routine is obsolete.
Use this API to determine if the Scenario is currently in Zip Mode.
This API routine was first introduced in release 33.0.0.
Python command syntax:
active = scenariozipactive()
Fortran command syntax:
CALL SCENARIOZIPACTIVE(ACTIVE)
Note:
This API routine is deprecated.
Where:
Logical ACTIVE
TRUE when the Scenario is in Zip Mode (output).
15.48. SCENARIOZIPOPEN
This API routine is obsolete.
Use this API to open a zipped Scenario.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SCENARIOZIPOPEN SFILE SGROUP
Python command syntax:
ierr = scenariozipopen(sfile, sgroup)
Fortran command syntax:
CALL SCENARIOZIPOPEN(SFILE, SGROUP, IERR)
Note:
This API routine is deprecated.
Where:
Character*260 SFILE
full file path of the scenario file to open (input; no default allowed).
Character*72 SGROUP
Reserved for future use (input; ignored).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
15.49. SCENARIOZIPSAVE
This API routine is obsolete.
This API routine was first introduced in release 33.2.0.
Batch command syntax:
BAT_SCENARIOZIPSAVE SFILE
Python command syntax:
ierr = scenariozipsave(sfile)
Fortran command syntax:
CALL SCENARIOZIPSAVE(SFILE, IERR)
Note:
This API routine is deprecated.
Where:
Character*260 SFILE
full file path of the scenario file to save to (input; no default allowed).
Integer IERR
error code (output).
15.50. STDYPROJCURRENTREPORTSETLOCKED
Use this API to lock or unlock the current Study Project Report. If Locked, Subsequent Report changes will
be put into a new Report.
This API routine was first introduced in release 36.1.0.
Batch command syntax:
BAT_STDYPROJCURRENTREPORTSETLOCKED LOCK
Python command syntax:
stdyprojcurrentreportsetlocked(lock)
Fortran command syntax:
CALL STDYPROJCURRENTREPORTSETLOCKED(LOCK)
Where:
integer LOCK
0 for Unlock, 1 for Lock. (input).
15.51. STDYPROJCURRENTVARIANTGETLOCKED
Use this API to get the lock state of the current Variant.
This API routine was first introduced in release 36.0.0.
Python command syntax:
lock = stdyprojcurrentvariantgetlocked()
Fortran command syntax:
CALL STDYPROJCURRENTVARIANTGETLOCKED(LOCK)
Where:
integer LOCK
0 for Unlock, 1 for Lock. (input).
15.52. STDYPROJCURRENTVARIANTSETLOCKED
Use this API to lock or unlock the current Network Model state Variant. If Locked, Subsequent Network
Model changes will be put into a new Variant who's parent Variant is the current Variant.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJCURRENTVARIANTSETLOCKED LOCK
Python command syntax:
stdyprojcurrentvariantsetlocked(lock)
Fortran command syntax:
CALL STDYPROJCURRENTVARIANTSETLOCKED(LOCK)
Where:
integer LOCK
0 for Unlock, 1 for Lock. (input).
15.53. STDYPROJEXTRACTDATASET
Use this API to extract a data set from the active Study Project and place it in the location specified.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJEXTRACTDATASET SPATH SSETNAME
Python command syntax:
stdyprojextractdataset(spath, ssetname)
Fortran command syntax:
CALL STDYPROJEXTRACTDATASET(SPATH, SSETNAME)
Where:
character*260 SPATH
Folder location to place the data set file to be extracted. This will
overwrite conflicting files. (input).
character*72 SSETNAME
Name of the data set to be extracted (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid input data set name
IERR = 4
unable to access destination path
15.54. STDYPROJEXTRACTSIMULATIONRESULT
Use this API to extract simulation results from the active Study Project and place them in the location speci-
fied.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJEXTRACTSIMULATIONRESULT SEXTRACTLOC SVARIANTNAME SSIMNAME
Python command syntax:
stdyprojextractsimulationresult(sextractloc, svariantname, ssimname)
Fortran command syntax:
CALL STDYPROJEXTRACTSIMULATIONRESULT(SEXTRACTLOC, SVARIANTNAME, SSIMNAME)
Where:
character*260 SEXTRACTLOC
Folder location to place the extracted results (input).
character*72 SVARIANTNAME
Name of the variant to extract results for (input).
character*72 SSIMNAME
Name of the simulation to extract results for (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid variant/simulation name combination
IERR = 4
unable to access main destination path
15.55. STDYPROJGETCURRENTSIMULATION
Use this API to get the name of the active Simulation of the Study Project.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, name = stdyprojgetcurrentsimulation()
Fortran command syntax:
CALL STDYPROJGETCURRENTSIMULATION(NAME, IERR)
Where:
character*72 NAME
Name of the active Simulation (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
15.56. STDYPROJGETCURRENTVARIANT
Use this API to get the name of the active Variant of the Study Project.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, name = stdyprojgetcurrentvariant()
Fortran command syntax:
CALL STDYPROJGETCURRENTVARIANT(NAME, IERR)
Where:
character*72 NAME
Name of the active Variant (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
15.57. STDYPROJGETSETTINGS
Use this API to get the current setting of the Study Project.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, usecloud, maxlocaltasks = stdyprojgetsettings()
Fortran command syntax:
CALL STDYPROJGETSETTINGS(USECLOUD, MAXLOCALTASKS, IERR)
Where:
integer USECLOUD
Directs the Study Project Manager to offload work to the PSS(R)E
Cloud, if available. (input).
integer MAXLOCALTASKS
Specifies how many jobs need to be running locally before work is
sent to PSS(R)E Cloud. (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
study project module not in use
15.58. STDYPROJINPUTDATASETADD
Use this API to add a file to the Study Project as an Input Data Set. This action occurs automatically when a
called API references a file that is not in the Study Project, but this API allows the action to be done manual-
ly by the user.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJINPUTDATASETADD PATH
Python command syntax:
stdyprojinputdatasetadd(path)
Fortran command syntax:
CALL STDYPROJINPUTDATASETADD(PATH)
Where:
character*260 PATH
Full path to the file to add to the Study Project as an Input Data Set. If
an Input Data Set has the same name as the File pointed to by PATH,
the current Input Data Set will be overwritten. (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid path
15.59. STDYPROJINPUTDATASETREMOVE
Use this API to remove an Input Data Set from the Study Project, this will remove Simulations and Variants
that depend on it.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJINPUTDATASETREMOVE NAME
Python command syntax:
stdyprojinputdatasetremove(name)
Fortran command syntax:
CALL STDYPROJINPUTDATASETREMOVE(NAME)
Where:
character*72 NAME
Name of the Input Data Set to remove (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid input dat set name
15.60. STDYPROJIPLANLAUNCH
This API is used to launch an IPLAN program in the Study Project
This API routine was first introduced in release 36.0.
Python command syntax:
ierr = stdyprojiplanlaunch(scriptfile, argcount, args, infilecount,
infiles, outfilecount, outfiles)
Fortran command syntax:
CALL STDYPROJIPLANLAUNCH(SCRIPTFILE, ARGCOUNT, ARGS, INFILECOUNT, INFILES,
OUTFILECOUNT, OUTFILES, IERR)
Where:
character*260 SCRIPTFILE
(input).
integer ARGCOUNT
Number of arguments passed (input; no default allowed).
character*260 ARGS (ARGCOUNT)
Arguments passed (input; no default allowed).
Integer INFILECOUNT
Number of Input files passed (input; no default allowed).
character*260 INFILES (INFILE-
COUNT)
Input files passed (input; no default allowed).
integer OUTFILECOUNT
Number of Output files passed (input; no default allowed).
character*260 OUTFILES (OUT-
FILECOUNT)
Output files passed (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Missing Input File %%
15.61. STDYPROJNEW
Use this API to create a new Study Project.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJNEW NAME FORMAT COMPRESS
Python command syntax:
ierr = stdyprojnew(name, format, compress)
Fortran command syntax:
CALL STDYPROJNEW(NAME, FORMAT, COMPRESS, IERR)
Where:
character*72 NAME
Name to give the new Study Project. Blank by default, a unique name
staring with "New Study" will be used. (input).
integer FORMAT
Format to use for the internal script files. 0 for batch (disallows exe-
cuting custom python scripts as simulations). 1 for python. (input; 1
by default).
integer COMPRESS
Compress all contents into an archive file. True by default. (input; 0
by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 4
unable to access main archive path
15.62. STDYPROJOPEN
Use this API to open a Study Project.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJOPEN NAME
Python command syntax:
ierr = stdyprojopen(name)
Fortran command syntax:
CALL STDYPROJOPEN(NAME, IERR)
Where:
character*72 NAME
Name of the Study Project to Open (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 2
invalid file name
IERR = 4
unable to access main archive path
15.63. STDYPROJPYTHONLAUNCH
This API is used to launch a Python script in the Study Project
This API routine was first introduced in release 36.0.
Python command syntax:
ierr = stdyprojpythonlaunch(scriptfile, argcount, args, infilecount,
infiles, outfilecount, outfiles)
Fortran command syntax:
CALL STDYPROJPYTHONLAUNCH(SCRIPTFILE, ARGCOUNT, ARGS, INFILECOUNT,
INFILES, OUTFILECOUNT, OUTFILES, IERR)
Where:
character*260 SCRIPTFILE
(input; no default allowed).
integer ARGCOUNT
Number of arguments passed (input; no default allowed).
character*260 ARGS (ARGCOUNT)
Arguments passed (input; no default allowed).
Integer INFILECOUNT
Number of Input files passed (input; no default allowed).
character*260 INFILES (INFILE-
COUNT)
Input files passed (input; no default allowed).
integer OUTFILECOUNT
Number of Output files passed (input; no default allowed).
character*260 OUTFILES (OUT-
FILECOUNT)
Output files passed (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Missing Input File %%
15.64. STDYPROJRENAME
Use this API to rename the current working Study Project.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
STDYPROJSETNAME NEWNAME
Python command syntax:
ierr = stdyprojrename(newname)
Fortran command syntax:
CALL STDYPROJRENAME(NEWNAME, IERR)
Where:
Character*72 NEWNAME
New name of the study project (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid file name
IERR = 3
there is another study project file with the
same name
IERR = 4
unable to access main archive path
15.65. STDYPROJREPORTADD
Use this API to add a simualtion to the active Study Project.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJREPORTADD NAME
Python command syntax:
ierr = stdyprojreportadd(name)
Fortran command syntax:
CALL STDYPROJREPORTADD(NAME, IERR)
Where:
character*72 NAME
Name to give the new report (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 3
there is another report with the same name
15.66. STDYPROJREPORTREMOVE
Use this API to remove a simualtion to the active Study Project.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJREPORTREMOVE NAME
Python command syntax:
ierr = stdyprojreportremove(name)
Fortran command syntax:
CALL STDYPROJREPORTREMOVE(NAME, IERR)
Where:
character*72 NAME
Name of the report to remove (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid report name
15.67. STDYPROJREPORTRENAME
Use this API to rename the a report.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
STDYPROJREPORTRENAME NAME NEWNAME
Python command syntax:
ierr = stdyprojreportrename(name, newname)
Fortran command syntax:
CALL STDYPROJREPORTRENAME(NAME, NEWNAME, IERR)
Where:
character*72 NAME
Current name of the report (input).
character*72 NEWNAME
New name of the report (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid report name
IERR = 3
there is another report with the same name
15.68. STDYPROJREPORTSETLOCK
Use this API to set the lock status of a Report.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
STDYPROJREPORTSETLOCK NAME LOCK
Python command syntax:
ierr = stdyprojreportsetlock(name, lock)
Fortran command syntax:
CALL STDYPROJREPORTSETLOCK(NAME, LOCK, IERR)
Where:
character*72 NAME
Name of the report to get information on (input).
integer LOCK
Specifies the lock status of the Report. 0 is unlocked, 1 is locked. (in-
put).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid report name
15.69. STDYPROJRESPONSELAUNCH
This API is used to launch a Response script in the Study Project
This API routine was first introduced in release 36.0.
Python command syntax:
ierr = stdyprojresponselaunch(scriptfile, argcount, args, infilecount,
infiles, outfilecount, outfiles)
Fortran command syntax:
CALL STDYPROJRESPONSELAUNCH(SCRIPTFILE, ARGCOUNT, ARGS, INFILECOUNT,
INFILES, OUTFILECOUNT, OUTFILES, IERR)
Where:
character*260 SCRIPTFILE
(input).
integer ARGCOUNT
Number of arguments passed (input; no default allowed).
character*260 ARGS (ARGCOUNT)
Arguments passed (input; no default allowed).
Integer INFILECOUNT
Number of Input files passed (input; no default allowed).
character*260 INFILES (INFILE-
COUNT)
Input files passed (input; no default allowed).
integer OUTFILECOUNT
Number of Output files passed (input; no default allowed).
character*260 OUTFILES (OUT-
FILECOUNT)
Output files passed (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Missing Input File %%
15.70. STDYPROJSETCURRENTREPORT
Use this API to set the active report of the Study Project.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJSETCURRENTREPORT NAME
Python command syntax:
ierr = stdyprojsetcurrentreport(name)
Fortran command syntax:
CALL STDYPROJSETCURRENTREPORT(NAME, IERR)
Where:
character*72 NAME
Name of the report to make active (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid report name
15.71. STDYPROJSETCURRENTSIMULATION
Use this API to set the active Simulation of the Study Project.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJSETCURRENTSIMULATION NAME
Python command syntax:
ierr = stdyprojsetcurrentsimulation(name)
Fortran command syntax:
CALL STDYPROJSETCURRENTSIMULATION(NAME, IERR)
Where:
character*72 NAME
Name of the Simulation to make active (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid simulation name
15.72. STDYPROJSETCURRENTVARIANT
Use this API to set the active variant of the Study Project.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJSETCURRENTVARIANT NAME
Python command syntax:
ierr = stdyprojsetcurrentvariant(name)
Fortran command syntax:
CALL STDYPROJSETCURRENTVARIANT(NAME, IERR)
Where:
character*72 NAME
Name of the Variant to make active (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid variant name
15.73. STDYPROJSETSETTINGS
Use this API to set the current setting of the Study Project.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr = stdyprojsetsettings(usecloud, maxlocaltasks)
Fortran command syntax:
CALL STDYPROJSETSETTINGS(USECLOUD, MAXLOCALTASKS, IERR)
Where:
integer USECLOUD
Directs the Study Project Manager to offload work to the PSS(R)E
Cloud, if available. Unchanged by default. (input).
integer MAXLOCALTASKS
Specifies how many jobs need to be running locally before work is
sent to PSS(R)E Cloud. Unchanged by defaut. (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
study project module not in use
15.74. STDYPROJSIMULATIONADD
Use this API to add a simualtion to the active Study Project.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJSIMULATIONADD NAME
Python command syntax:
ierr = stdyprojsimulationadd(name)
Fortran command syntax:
CALL STDYPROJSIMULATIONADD(NAME, IERR)
Where:
character*72 NAME
Name to give the new simulation (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 3
there is another simulation with the same
name
15.75. STDYPROJSIMULATIONREMOVE
Use this API to remove a simualtion to the active Study Project.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJSIMULATIONREMOVE NAME
Python command syntax:
ierr = stdyprojsimulationremove(name)
Fortran command syntax:
CALL STDYPROJSIMULATIONREMOVE(NAME, IERR)
Where:
character*72 NAME
Name of the simulation to remove (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid simulation name
15.76. STDYPROJSIMULATIONRENAME
Use this API to rename the a simulation.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
STDYPROJSIMULATIONRENAME NAME NEWNAME
Python command syntax:
ierr = stdyprojsimulationrename(name, newname)
Fortran command syntax:
CALL STDYPROJSIMULATIONRENAME(NAME, NEWNAME, IERR)
Where:
character*72 NAME
Current name of the simulation (input).
character*72 NEWNAME
New name of the simulation (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid simulation name
IERR = 3
there is another simulation with the same
name
15.77. STDYPROJSIMULATIONSETLOCK
Use this API to set the lock status of a simulation.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJSIMULATIONSETLOCK NAME LOCK
Python command syntax:
ierr = stdyprojsimulationsetlock(name, lock)
Fortran command syntax:
CALL STDYPROJSIMULATIONSETLOCK(NAME, LOCK, IERR)
Where:
character*72 NAME
Name of the simulation to get information on (input).
integer LOCK
Specifies the lock status of the Simulation. 0 is unlocked, 1 is locked.
(input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid simulation name
15.78. STDYPROJTASKOPT
Use this API to adjust the execution of a task.
This API routine was first introduced in release 36.1.0.
Batch command syntax:
BAT_STDYPROJTASKOPT SVARIANTNAME SSIMNAME COMMAND
Python command syntax:
ierr = stdyprojtaskopt(svariantname, ssimname, command)
Fortran command syntax:
CALL STDYPROJTASKOPT(SVARIANTNAME, SSIMNAME, COMMAND, IERR)
Where:
character*72 SVARIANTNAME
Name of the variant related to the task to send a command to. (in-
put).
character*72 SSIMNAME
Name of the simulation related to the task to send a command to.
(input).
integer COMMAND
Command to direct to the specified task. (input; no default allowed).
COMMAND = 1
Run Normally
COMMAND = 2
Do Not Run
COMMAND = 3
Re-Run
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid variant/simulation name combination
15.79. STDYPROJTASKSTATUS
Use this API to retrieve status of a task.
This API routine was first introduced in release 36.1.0.
Python command syntax:
ierr, status = stdyprojtaskstatus(svariantname, ssimname)
Fortran command syntax:
CALL STDYPROJTASKSTATUS(SVARIANTNAME, SSIMNAME, STATUS, IERR)
Where:
character*72 SVARIANTNAME
Name of the variant related to the task to retrieve the status of. (in-
put).
character*72 SSIMNAME
Name of the simulation related to the task to retrieve the status of.
(input).
integer STATUS
Status of the task. (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid variant/simulation name combination
15.80. STDYPROJVARIANTADD
Use this API to add a variant to the active Study Project.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJVARIANTADD NAME PARENTNAME
Python command syntax:
ierr = stdyprojvariantadd(name, parentname)
Fortran command syntax:
CALL STDYPROJVARIANTADD(NAME, PARENTNAME, IERR)
Where:
character*72 NAME
Name to give the new variant (input).
character*72 PARENTNAME
Name of the parent variant (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid parent name
IERR = 3
there is another variant with the same name
15.81. STDYPROJVARIANTCLONE
Use this API to clone a variant in the active Study Project.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJVARIANTCLONE NAME PARENTNAME NEWNAME
Python command syntax:
ierr = stdyprojvariantclone(name, parentname, newname)
Fortran command syntax:
CALL STDYPROJVARIANTCLONE(NAME, PARENTNAME, NEWNAME, IERR)
Where:
character*72 NAME
Name of the variant to clone (input).
character*72 PARENTNAME
Name of the parent variant to place the clone under (input).
character*72 NEWNAME
Name to give the new variant (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid variant/parent name combination
IERR = 3
there is another variant with the same name
15.82. STDYPROJVARIANTCOMPARE
Use this API to compare two variants in the active Study Project.
This API routine was first introduced in release 36.1.0.
Batch command syntax:
BAT_STDYPROJVARIANTCOMPARE BASISVARIANTNAME SUBJECTVARIANTNAME
Python command syntax:
ierr = stdyprojvariantcompare(basisvariantname, subjectvariantname)
Fortran command syntax:
CALL STDYPROJVARIANTCOMPARE(BASISVARIANTNAME, SUBJECTVARIANTNAME, IERR)
Where:
character*72 BASISVARIANTNAME Name of the variant to treat as the basis of the comparison (input).
character*72 SUBJECTVARIANT-
NAME
Name of the variant to treat as the subject of the comparison (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid basis variant name
IERR = 3
invalid subject variant name
15.83. STDYPROJVARIANTGETLOCK
Use this API to get the lock status of a Variant.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, lock = stdyprojvariantgetlock(name)
Fortran command syntax:
CALL STDYPROJVARIANTGETLOCK(NAME, LOCK, IERR)
Where:
character*72 NAME
Name of the variant to get information on (input).
integer LOCK
Specifies the lock status of the Variant. 0 is unlocked, 1 is locked. (in-
put).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid variant name
15.84. STDYPROJVARIANTREMOVE
Use this API to remove a variant from the active Study Project.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJVARIANTREMOVE SNAME
Python command syntax:
ierr = stdyprojvariantremove(name)
Fortran command syntax:
CALL STDYPROJVARIANTREMOVE(NAME, IERR)
Where:
character*72 NAME
Name of the variant to remove (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid variant name
15.85. STDYPROJVARIANTRENAME
Use this API to rename the a variant.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJVARIANTRENAME NAME NEWNAME
Python command syntax:
ierr = stdyprojvariantrename(name, newname)
Fortran command syntax:
CALL STDYPROJVARIANTRENAME(NAME, NEWNAME, IERR)
Where:
character*72 NAME
Current name of the variant (input).
character*72 NEWNAME
New name of the variant (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid variant name
IERR = 3
there is another variant with the same name
15.86. STDYPROJVARIANTSETLOCK
Use this API to set the lock status of a Variant.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STDYPROJVARIANTSETLOCK NAME LOCK
Python command syntax:
ierr = stdyprojvariantsetlock(name, lock)
Fortran command syntax:
CALL STDYPROJVARIANTSETLOCK(NAME, LOCK, IERR)
Where:
character*72 NAME
Name of the variant to get information on (input).
integer LOCK
Specifies the lock status of the Variant. 0 is unlocked, 1 is locked. (in-
put).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR > 0
fatal error occurred
IERR = 1
no study project in memory
IERR = 2
invalid variant name
Chapter 16
Event Studies
16.1. CLOSEEVENTSTUDYFILE
Use this API to close an open Event Study file.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_CLOSEEVENTSTUDYFILE
Python command syntax:
closeeventstudyfile()
Fortran command syntax:
CALL CLOSEEVENTSTUDYFILE
16.2. OPENEVENTSTUDYFILE
Use this API to open a new or existing event study file in the GUI.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_OPENEVENTSTUDYFILE SFILE
Python command syntax:
openeventstudyfile(sfile)
Fortran command syntax:
CALL OPENEVENTSTUDYFILE(SFILE)
Where:
Character*260 SFILE
name of the new or existing event study file (input).
16.3. RUNDYNAMICEVENTSTUDY
Use this API to run a dynamic study using the active event study in the open event study file.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_RUNDYNAMICEVENTSTUDY
Python command syntax:
rundynamiceventstudy()
Fortran command syntax:
CALL RUNDYNAMICEVENTSTUDY
16.4. RUNPOWERFLOWEVENTSTUDY
Use this API to run a power flow study using the active event study in the open event study file.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_RUNPOWERFLOWEVENTSTUDY
Python command syntax:
runpowerfloweventstudy()
Fortran command syntax:
CALL RUNPOWERFLOWEVENTSTUDY
16.5. SAVEEVENTSTUDYFILE
Use this API to save existing event studies in an event study file.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_SAVEEVENTSTUDYFILE SFILE
Python command syntax:
saveeventstudyfile(sfile)
Fortran command syntax:
CALL SAVEEVENTSTUDYFILE(SFILE)
Where:
Character*260 SFILE
name of the destination event study file (input).
16.6. SETACTIVEEVENTSTUDY
Use this API to select an Event Study in an Event file as the active Event Study for running dynamic or pow-
er flow event studies.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_SETACTIVEEVENTSTUDY SFILE
Python command syntax:
setactiveeventstudy(sfile)
Fortran command syntax:
CALL SETACTIVEEVENTSTUDY(SFILE)
Where:
Character*260 SFILE
name of an event study in the open event study file (input).
Chapter 17
Measurement Interface
This chapter describes the API routines used in PSS®E Measurement Interface feature.
Chapter 18
Multiple Element Data
This chapter defines API routines that are used to retrieve data that are neither single elements nor based
on subsystems.
These routines do not record themselves when called with recording enabled.
18.1. AGCAPCOUNT
Use this API to return the number of data points of a GCAP curve.
This API routine was first introduced in release 35.6.1.
Python command syntax:
ierr, count = agcapcount(ibus, id)
Fortran command syntax:
CALL GET_GCAP_COUNT(IBUS, ID, COUNT, IERR)
Where:
Integer IBUS
Machine bus number (input; no default allowed).
Character*2 ID
Machine identifier (input).
Integer COUNT
number of elements in RARRAY. (output; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error, number of GCAP data points re-
turned
IERR = 1
machine bus not found
IERR = 2
no machine at the bus
IERR = 3
machine not found
18.2. AGCAPREAL
Use this API to return an array of real values for a GCAP curve.
This API routine was first introduced in release 35.6.1.
Python command syntax:
ierr, rarray = agcapreal(ibus,id,string)
Fortran command syntax:
CALL GET_GCAP_REAL(IBUS,ID,NSTR,STRING,COUNT,RARRAY,PDCOUNT,IERR)
Where:
Integer IBUS
Machine bus number (input).
Character ID
Machine identifier (input).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ); no default allowed
Character STRING (NSTR)
NSTR of the following strings indicating the GCAP quantities desired
(input; no default allowed).
'PGEN'
active power output
'QMAX'
Qmax at the PGEN
'QMIN'
Qmin at the PGEN
Integer COUNT
number of elements in RARRAY. COUNT must be as least as large as
the value of PDCOUNT returned by the GET_CAP_COUNT API; no de-
fault allowed
Real RARRAY (NSTR*COUNT)
Is an array of at least NSTR columns, each of which contains COUNT
elements (output).
Integer PDCOUNT
number of elements in each column of RARRAY that are set by this
API. PDCOUNT is identical to the value of COUNT returned by the
GET_GCAP_COUNT API (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
bus not found
IERR = 2
bus has no generators
IERR = 3
generator not found
IERR = 4
invalid string
18.3. AINTERFACECHAR
Use this API to return an array of character values for the interfaces.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, carray = ainterfacechar(string)
Fortran command syntax:
CALL GET_INTERFACE_CHAR(NSTR,STRING,DIM,CARRAY,INTERFACES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the interfaces quantities de-
sired (input; no default allowed).
'INTFNAME'
interface name (40 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM must
be as least as large as the value of INTERFACES returned by the
GET_INTERFACE_COUNT API when it is called (input; no default al-
lowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer INTERFACES
number of elements in each column of CARRAY that are set by this
API. INTERFACES is identical to the value of INTERFACE returned by
the GET_INTERFACE_COUNT API when it is called (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid NSTR value
IERR = 3
Invalid STRING value
18.4. AINTERFACECOUNT
Use this API to return the number of interfaces.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, interfaces = ainterfacecount()
Fortran command syntax:
CALL GET_INTERFACE_COUNT(INTERFACES,IERR)
Where:
Integer INTERFACES
number of interfaces (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
18.5. AINTERFACEELEMENTCHAR
Use this API to return an array of character values of interface element of an interface.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, carray = ainterfaceelementchar(namarg, string)
Fortran command syntax:
CALL
GET_ELEMENT_BY_INTERFACE_CHAR(NAMARG,NSTR,STRING,DIM,CARRAY,ELEMENTS,IERR)
Where:
Character NAMARG
Defines the load type name to be used (input; no default allowed).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or load quanti-
ties desired (input; no default allowed).
'INTFTYPE'
Interface element type
'DEVICENAME'
Interface element device id or device name
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of ELEMENTS returned by the
GET_ELEMENT_BY_INTERFACE_COUNT API when it is called with the
same values specified for SID and FLAG (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer ELEMENTS
number of elements in each column of IARRAY that are set by this
API. LOADS is identical to the value of LOADS returned by the GET_EL-
EMENT_BY_INTERFACE_COUNT API when it is called with the same
values specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid Interface name
IERR = 3
Interface not found
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of CARRAY, is not
large enough
IERR = 6
Invalid STRING value
18.6. AINTERFACEELEMENTCOUNT
Use this API to return the number of array entries required to accommodate the data to be returned by the
remaining members of the interface element data family.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, elements = ainterfaceelementcount(namarg)
Fortran command syntax:
CALL GET_ELEMENT_BY_INTERFACE_COUNT(NAMARG, ELEMENTS, IERR)
Where:
Character NAMARG
Defines the load type to be used (input; no default allowed).
Integer ELEMENTS
number of elements in the interface NAMARG defined by FLAG (out-
put).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid Interface name
IERR = 3
Interface not found
18.7. AINTERFACEELEMENTCPLX
Use this API to return an array of complex values of interface element of an interface.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, xarray = ainterfaceelementcplx(namarg, string)
Fortran command syntax:
CALL
GET_ELEMENT_BY_INTERFACE_COMPLEX(NAMARG,NSTR,STRING,DIM,XARRAY,ELEMENTS,IERR)
Where:
Character NAMARG
Defines the interface name to be used (input; no default allowed).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or load quanti-
ties desired (input; no default allowed).
'FLOW'
Interface element flow
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of ELEMENTS returned by the
GET_ELEMENT_BY_INTERFACE_COUNT API when it is called with the
same values specified for SID and FLAG (input; no default allowed).
Complex XARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer ELEMENTS
number of elements in each column of IARRAY that are set by this
API. LOADS is identical to the value of LOADS returned by the GET_EL-
EMENT_BY_INTERFACE_COUNT API when it is called with the same
values specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid Interface name
IERR = 3
Interface not found
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of XARRAY, is not
large enough
IERR = 6
Invalid STRING value
18.8. AINTERFACEELEMENTINT
Use this API to return an array of integer values of interface element of an interface.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, iarray = ainterfaceelementint(namarg, string)
Fortran command syntax:
CALL
GET_ELEMENT_BY_INTERFACE_INT(NAMARG,NSTR,STRING,DIM,IARRAY,ELEMENTS,IERR)
Where:
Character NAMARG
Defines the load type name to be used (input; no default allowed).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or load quanti-
ties desired (input; no default allowed).
'FROMNUMBER'
Bus number
'TONUMBER'
Bus number
'LASTNUMBER'
Bus number
'STATUS'
element status
'DIRECTION'
Bus number
'METERBUS'
Bus number
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of ELEMENTS returned by the
GET_ELEMENT_BY_INTERFACE_COUNT API when it is called with the
same values specified for SID and FLAG (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer ELEMENTS
number of elements in each column of IARRAY that are set by this
API. LOADS is identical to the value of LOADS returned by the GET_EL-
EMENT_BY_INTERFACE_COUNT API when it is called with the same
values specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid Interface name
IERR = 3
Interface not found
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of IARRAY, is not
large enough
IERR = 6
Invalid STRING value
18.9. AINTERFACEELEMENTREAL
Use this API to return an array of integer values of interface element of an interface.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, rarray = ainterfaceelementreal(namarg, string)
Fortran command syntax:
CALL
GET_ELEMENT_BY_INTERFACE_REAL(NAMARG,NSTR,STRING,DIM,RARRAY,ELEMENTS,IERR)
Where:
Character NAMARG
Defines the load type name to be used (input; no default allowed).
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the bus and/or load quanti-
ties desired (input; no default allowed).
'FROMNUMBER'
Bus number
'TONUMBER'
Bus number
'LASTNUMBER'
Bus number
'STATUS'
element status
'DIRECTION'
Bus number
'METERBUS'
Bus number
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of ELEMENTS returned by the
GET_ELEMENT_BY_INTERFACE_COUNT API when it is called with the
same values specified for SID and FLAG (input; no default allowed).
real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer ELEMENTS
number of elements in each column of IARRAY that are set by this
API. LOADS is identical to the value of LOADS returned by the GET_EL-
EMENT_BY_INTERFACE_COUNT API when it is called with the same
values specified for SID and FLAG (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid Interface name
IERR = 3
Interface not found
IERR = 4
Invalid NSTR value
IERR = 5
DIM, and hence the size of RARRAY, is not
large enough
IERR = 6
Invalid STRING value
18.10. AINTERFACEINT
Use this API to return an array of integer values for the interfaces.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, iarray = ainterfaceint(string)
Fortran command syntax:
CALL GET_INTERFACE_INT(NSTR,STRING,DIM,IARRAY,INTERFACES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the interfaces quantities de-
sired (input; no default allowed).
'NUMBER'
interface number
'TYPE'
interface type
Integer DIM
number of elements in each column of the array IARRAY. DIM must
be as least as large as the value of INTERFACES returned by the
GET_INTERFACE_COUNT API when it is called (input; no default al-
lowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer INTERFACES
number of elements in each column of IARRAY that are set by this
API. INTERFACES is identical to the value of INTERFACES returned by
the GET_INTERFACE_COUNT API when it is called (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid NSTR value
IERR = 3
Invalid STRING value
18.11. AINTERFACEREAL
Use this API to return an array of real values for the interfaces.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, rarray = ainterfacereal(string)
Fortran command syntax:
CALL GET_INTERFACE_REAL(NSTR,STRING,DIM,RARRAY,INTERFACES,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the interfaces quantities de-
sired (input; no default allowed).
'MAXRATE1'
Maximum Rating from rating set 1
'MAXRATE2'
Maximum Rating from rating set 2
'MAXRATE3'
Maximum Rating from rating set 3
'MAXRATE4'
Maximum Rating from rating set 4
'MAXRATE5'
Maximum Rating from rating set 5
'MAXRATE6'
Maximum Rating from rating set 6
'MAXRATE7'
Maximum Rating from rating set 7
'MAXRATE8'
Maximum Rating from rating set 8
'MAXRATE9'
Maximum Rating from rating set 9
'MAXRATE10'
Maximum Rating from rating set 10
'MAXRATE11'
Maximum Rating from rating set 11
'MAXRATE12'
Maximum Rating from rating set 12
'MINRATE1'
Minimum Rating from rating set 1
'MINRATE2'
Minimum Rating from rating set 2
'MINRATE3'
Minimum Rating from rating set 3
'MINRATE4'
Minimum Rating from rating set 4
'MINRATE5'
Minimum Rating from rating set 5
'MINRATE6'
Minimum Rating from rating set 6
'MINRATE7'
Minimum Rating from rating set 7
'MINRATE8'
Minimum Rating from rating set 8
'MINRATE9'
Minimum Rating from rating set 9
'MINRATE10'
minimum Rating from rating set 10
'MINRATE11'
minimum Rating from rating set 11
'MINRATE12'
minimum Rating from rating set 12
Integer DIM
number of elements in each column of the array CARRAY. DIM must
be as least as large as the value of INTERFACES returned by the
GET_INTERFACE_COUNT API when it is called (input; no default al-
lowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer INTERFACES
number of elements in each column of CARRAY that are set by this
API. INTERFACES is identical to the value of INTERFACES returned by
the GET_INTERFACE_COUNT API when it is called (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid NSTR value
IERR = 3
Invalid STRING value
18.12. AVOLTAGEDROOPCHAR
Use this API to return an array of character values for the voltage droop controls.
This API routine was first introduced in release 35.3.0.
Python command syntax:
ierr, carray = avoltagedroopchar(string)
Fortran command syntax:
CALL GET_VD_CHAR(NSTR,STRING,DIM,CARRAY,VDS,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the voltage droop quantities
desired (input; no default allowed).
'DROOPNAME'
voltage droop name (40 characters).
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of VDS returned by the
GET_VD_COUNT API when it is called (input; no default allowed).
Character CARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer VDS
number of elements in each column of CARRAY that are set by
this API. VDS is identical to the value of VDS returned by the
GET_VD_COUNT API when it is called (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid NSTR value
IERR = 3
Invalid STRING value
18.13. AVOLTAGEDROOPCOUNT
Use this API to return the number of voltage droop controls.
This API routine was first introduced in release 35.3.0.
Python command syntax:
ierr, vdroops = avoltagedroopcount()
Fortran command syntax:
CALL GET_VD_COUNT(VDROOPS,IERR)
Where:
Integer VDROOPS
number of voltage droop controls (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
18.14. AVOLTAGEDROOPINT
Use this API to return an array of real values for the voltage droop controls.
This API routine was first introduced in release 35.3.0.
Python command syntax:
ierr, iarray = avoltagedroopint(string)
Fortran command syntax:
CALL GET_VD_INT(NSTR,STRING,DIM,IARRAY,VDS,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the voltage droop quantities
desired (input; no default allowed).
'STATUS'
defined voltage droop control status
'ACTSTATUS'
actual voltage droop control status
'REGBUS'
defined regulated bus of voltage droop con-
trol
'ACTREGBUS'
actual regulated bus of voltage droop control
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of VDS returned by the
GET_VD_COUNT API when it is called (input; no default allowed).
Integer IARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer VDS
number of elements in each column of CARRAY that are set by
this API. VDS is identical to the value of VDS returned by the
GET_VD_COUNT API when it is called (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid NSTR value
IERR = 3
Invalid STRING value
18.15. AVOLTAGEDROOPREAL
Use this API to return an array of real values for the voltage droop controls.
This API routine was first introduced in release 35.3.0.
Python command syntax:
ierr, rarray = avoltagedroopreal(string)
Fortran command syntax:
CALL GET_VD_REAL(NSTR,STRING,DIM,RARRAY,VDS,IERR)
Where:
Integer NSTR
number of elements in STRING (1 < NSTR < 50 ) (input; no default al-
lowed).
Character STRING (NSTR)
NSTR of the following strings indicating the voltage droop quantities
desired (input; no default allowed).
'QMAX'
QMAX of voltage droop control
'QDB'
QDB of voltage droop control
'QMIN'
QMIN of voltage droop control
'VLOW'
VLOW of voltage droop control
'VDBLOW'
VDBLOW of voltage droop control
'VDBHIGH'
VDBHIGH of voltage droop control
'VHIGH'
VHIGH of voltage droop control
'VOLTAGE'
voltage at the regulated bus of voltage droop
control
'QINJ'
Q injection to the regulated bus of voltage
droop control, Q is positive if the Q enters in-
to the bus
'QMAX'
desired Q injection to the regulated bus of
voltage droop control, Q is positive if the Q
enters into the bus
'QGEN'
total Q outputs of the generators in the volt-
age droop control
Integer DIM
number of elements in each column of the array CARRAY. DIM
must be as least as large as the value of VDS returned by the
GET_VD_COUNT API when it is called (input; no default allowed).
Real RARRAY (NSTR*DIM)
Is an array of at least NSTR columns, each of which contains DIM ele-
ments (output).
Integer VDS
number of elements in each column of CARRAY that are set by
this API. VDS is identical to the value of VDS returned by the
GET_VD_COUNT API when it is called (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid NSTR value
IERR = 3
Invalid STRING value
18.16. GETMODELLIBRARIES
Return the list of libraries that are searched for dynamically (i.e. run-time) loaded dynamics model pro-
grams.
In particular this will be the list of libraries searched for user-written dynamics model programs.
This API routine was first introduced in release 31.0.0.
Python command syntax:
names = getmodellibraries()
Fortran command syntax:
CALL GETMODELLIBRARIES(NSTR, NAMES, NRET)
Where:
Integer NSTR
declared size of NAMES (input).
Character*260 NAMES (NSTR)
names of all libraries in the search list (output).
Integer NRET
number of libraries returned (output).
18.17. GETMODELPROGRAMS
Return the list dynamically (i.e. run-time) loaded dynamics model programs currently in use.
In particular this will include all user-written dynamics model programs.
This API routine was first introduced in release 33.3.0.
Python command syntax:
progs,libs,args = getmodelprograms()
Fortran command syntax:
CALL GETMODELPROGRAMS(NSIZ,PROGS,LIBS,ARGS,PCNT)
Where:
Integer NSIZ
declared size of PROGS and LIBS (input).
Character*260 PROGS (NSIZ)
(output).
Character*260 LIBS (NSIZ)
names of the libraries each program has been loaded from; the array
index of program can be used to identify the correcponding library in
this array. (output).
Integer ARGS (NSIZ)
number of arguments for each program; the array index of program
can be used to identify the correcponding entry in this array. (out-
put).
Integer PCNT
number of programs returned (input).
18.18. GETTSPFPROFILEBYELEMENT
Use this API to return an array of character values for the Time Series Power Flow profiles by element
name.
This API routine was first introduced in release 35.4.0.
Python command syntax:
ierr, carray = gettspfprofilebyelement(element)
Fortran command syntax:
CALL GETTSPFPROFILEBYELEMENT(ELEMENT,COUNT,CARRAY,PDECOUNT,IERR)
Where:
Character*160 ELEMENT
Name of the element that profiles will be returned. (input; no default
allowed).
Integer COUNT
Number of elements in CARRAY; no default allowed
Character*160 CARRAY (COUNT)
Is an array which contains COUNT elements (output).
Integer PDECOUNT
Number of elements in CARRAY that are set by this API. PBECOUNT is
identical to the value of PBECOUNT returned by the GETTSPFPROFILE-
COUNTBYELEMENT API when it is called (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Invalid input for non-optional field.
IERR = 2
Internal database error.
18.19. GETTSPFPROFILECOUNTBYELEMENT
Use this API to return the number of Time Series Power Flow profile by element name.
This API routine was first introduced in release 35.4.0.
Python command syntax:
ierr, count = gettspfprofilecountbyelement(element)
Fortran command syntax:
CALL GETTSPFPROFILECOUNTBYELEMENT(ELEMENT,COUNT,IERR)
Where:
Character*160 ELEMENT
Name of the element that profiles will be returned. (input; no default
allowed).
Integer COUNT
number of Time Series Power Flow profile that defined for ELEMENT.
(output).
Integer IERR
error code (output).
IERR = 0
No error; 'COUNT' returned
IERR = 1
Curveid not found; 'COUNT' unchanged
18.20. GETTSPFPROFILEDATA
Use this API to return an array of real values for Time Series Power Flow profile data.
This API routine was first introduced in release 35.4.0.
Python command syntax:
ierr, rarray, pdcount = gettspfprofiledata(curvesetid,curvecol)
Fortran command syntax:
CALL GETTSPFPROFILEDATA(CURVESETID,CURVECOL,COUNT,RARRAY,PDCOUNT,IERR)
Where:
Integer CURVESETID
Curve ID (input; no default allowed).
Integer CURVECOL
Curve col (input; no default allowed).
Integer COUNT
number of elements in RARRAY. COUNT must be as least as large as
the value of PDCOUNT returned by the gettspfprofiledatacount API
when it is called; no default allowed
Real RARRAY (COUNT)
Is an array of at least COUNT elements (output).
Integer PDCOUNT
number of elements in RARRAY that are set by this API. PDCOUNT is
identical to the value of PDCOUNT returned by the gettspfprofiledata-
count API when it is called (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Invalid input for non-optional field.
IERR = 2
Internal database error.
18.21. GETTSPFPROFILEDATABYSET
Use this API to return an array of real values for Time Series Power Flow profile data for given curve set id.
This API routine was first introduced in release 35.4.0.
Python command syntax:
ierr, rarray = gettspfprofiledatabyset(curvesetid,indexcount)
Fortran command syntax:
CALL GETTSPFPROFILEDATABYSET(CURVESETID,COUNT,INDEXCOUNT,RARRAY,IERR)
Where:
Integer CURVESETID
Curve ID (input; no default allowed).
Integer COUNT
number of elements in RARRAY. COUNT must be as least as large as
the value of PDCOUNT returned by the gettspfprofiledatacount API
when it is called; no default allowed
Integer INDEXCOUNT
number of elements in RARRAY. COUNT must be as least as large as
the value of PDCOUNT returned by the gettspfprofiledatacount API
when it is called (input; no default allowed).
Real RARRAY (COUNT*INDEX-
COUNT)
Is an array of at least COUNT elements (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Invalid input for non-optional field.
IERR = 2
Internal database error.
18.22. GETTSPFPROFILEDATACOLUMNCOUNT
Use this API to return the number of Time Series Power Flow profile data column count for a curve set.
This API routine was first introduced in release 35.4.0.
Python command syntax:
ierr, count = gettspfprofiledatacolumncount(curvesetid)
Fortran command syntax:
CALL GETTSPFPROFILEDATACOLUMNCOUNT(CURVESETID,COUNT,IERR)
Where:
Integer CURVESETID
Curve Set ID (input; no default allowed).
Integer COUNT
number of Time Series Power Flow data (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Invalid input for non-optional field.
IERR = 2
Internal database error.
18.23. GETTSPFPROFILEDATACOUNT
Use this API to return the number of Time Series Power Flow profile data count.
This API routine was first introduced in release 35.4.0.
Python command syntax:
ierr, count = gettspfprofiledatacount(curvesetid,curvecol)
Fortran command syntax:
CALL GETTSPFPROFILEDATACOUNT(CURVESETID,CURVECOL,COUNT,IERR)
Where:
Integer CURVESETID
Curve ID (input; no default allowed).
Integer CURVECOL
Curve col (input; no default allowed).
Integer COUNT
number of Time Series Power Flow data (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Invalid input for non-optional field.
IERR = 2
Internal database error.
18.24. LAST_PF
Return last attempted network solution data.
This API routine was first introduced in release 34.0.0.
Python command syntax:
method,opts = last_pf()
Fortran command syntax:
CALL LAST_PF(METHOD,OPTS)
Where:
Integer METHOD
last solution api routine used (output).
METHOD = 0
for Unknown
METHOD = 1
for SOLV - standard Gauss-Seidel
METHOD = 2
for MSLV - modified Gauss-Seidel
METHOD = 3
for FNSL - full Newton-Raphson
METHOD = 4
for NSOL - simple decoupled Newton-Raph-
son
METHOD = 5
for FDNS - fixed slope decoupled New-
ton-Raphson
Integer OPTS (8)
array of 8 elements specifying solution parameters; values vary by
solution type. For options not used by a particular solution type, a
very large value is returned.(output).
OPTS(1)
Tap adjustment flag
OPTS(2)
Area interchange adjustment flag
OPTS(3)
Phase shift adjustment flag
OPTS(4)
Dc tap adjustment flag
OPTS(5)
Switched shunt adjustment flag
OPTS(6)
Flat start flag
OPTS(7)
Var limit flag
OPTS(8)
Non-divergent solution flag
18.25. RXPATH
Use this API to return buses from starting bus to ending bus with shortest electricity distance in terms of
one of two options, impedance and number of buses. The total values do not include line charging, off-
nominal turns ratio, phase shifter angle etc.
This API routine was first introduced in release 34.8.0 and 35.1.0.
Python command syntax:
ierr, iarray, rxvalue = rxpath(iopt, ifrom, itobus, tdim)
Fortran command syntax:
CALL FINDSHORTESTDISTANCEBETWEENTWOBUS(IOPT, IFROM, ITOBUS, TDIM, IARRAY,
RXVALUE, IERR)
Where:
Integer IOPT
the option to calculate the electricity distance (input; 0 by default).
IOPT = 0
impedance.
IOPT = 1
number of buses.
Integer IFROM
starting bus (input; 1 by default).
Integer ITOBUS
ending bus (input; 1 by default).
Integer TDIM
number of buses along the path (input; 1 by default).
Integer IARRAY (TDIM)
the list of buses from starting bus to ending bus (output).
real RXVALUE
total value defined by IOPT from starting bus to ending bus (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Working case is empty
IERR = 2
Invalid starting bus number
IERR = 3
Invalid ending bus number
IERR = 4
TDIM is zero
IERR = 5
Number of buses along the path is greater
than TDIM
18.26. SWD_RATINGS
Use this API to get switching device table rating set
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr,ratings = swd_ratings(rname)
Fortran command syntax:
CALL SWD_RATINGS(RNAME,RATINGS,IERR)
Where:
Character*40 RNAME
Name of the switching device rating table for which the required rat-
ing has to be retrived. (input; no default allowed).
Real RATINGS (12)
The returned array containing 12 elements of the requested switch-
ing device rating table entry. (output; 0.0).
Integer IERR
error code (output).
IERR = 0
NO ERROR; 'RATING', RETURNED
IERR = 1
INVALID RATING TABLE NAME; 'RATE', DOES
NOT EXIST
18.27. TREEDAT
Use this API to return Swing Bus and Island Data of Working Case Network.
This API routine was first introduced in release 33.5.1.
Python command syntax:
treeobj = treedat(sizeislands)
Fortran command syntax:
CALL TREEDAT(NBUS, SIZEISLANDS, NSWINGBUS, NISLANDS, NB_ISLANDS,
NP_ISLANDS, BUSNUMXX, BUSNAMEXX, BUSKVXX, BUSAREAXX, GENPQXX, LOADXX,
SHUNTXX, IERR)
Where:
Integer NBUS
number of buses in the case (input; no default allowed).
Integer SIZEISLANDS
number of (possible) islands (input; 20 by default).
Integer NSWINGBUS
number of swing buses in the case (output).
Integer NISLANDS
number of actual islands (output).
Integer NB_ISLANDS (SIZEIS-
LANDS)
number of buses in each island (output).
Integer NP_ISLANDS (SIZEIS-
LANDS)
number of plant buses in each island (output).
Integer BUSNUMXX (NBUS)
bus number array, composed from swing + islanded buses,
(1:n_swbus) -- swing buses, (n_swbus+1,n_swbus+nb_islands(1)) --
buses in island 1 and so on (output).
Character*12 BUSNAMEXX
(NBUS)
bus name array, composed same way as BUSNUMXX (output).
Real BUSKVXX (NBUS)
bus base kV array, composed same way as BUSNUMXX (output).
Integer BUSAREAXX (NBUS)
bus area array, composed same way as BUSNUMXX (output).
Real GENPQXX (SIZEISLANDS*4)
pgen, qgen, qt, qb values for each island (output).
Complex LOADXX (SIZEIS-
LANDS*3)
(PQ, IL, YL) loads for each island (output).
Complex SHUNTXX (SIZEISLANDS)
shunts for each island (output).
Integer TREEOBJ
Returned dictionary object. (output).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
Warning: All islands data is not fetched. Re-
run the activity with argument sizeislands val-
ue greater than provided value
IERR = 2
Error: Working case is empty
IERR = 3
Error: No sizeislands input value provided
IERR = 4
Error: Invalid sizeislands input value, must be
greater than 0
The returned object 'robj' contains the following attributes:
robj['ierr']  --> Error Code
= 0, No error
= 1, All islands data is not fetched. Re-run the activity
with higher argument sizeislands value.
= 2, Working case is empty.
= 3, No sizeislands input value provided.
= 4, Invalid sizeislands input value, must be greater than 0.
Following values are not returned for robj['ierr']=2,3,4.
robj['nswingbus']:  Number of Swing Buses
robj['nislands']:  Number of Islands
robj['island_nbus']:  [ ] of size nislands, Number of buses in each island
robj['island_nplants']:  [ ] of size nislands, Number of plant buses in each island
robj['swing_busnum']:  [ ] of size nswingbus, Swing Bus Numbers
robj['swing_busname']:  [ ] of size nswingbus, Swing Bus Names
robj['swing_buskv']:  [ ] of size nswingbus, Swing Bus Base kV
robj['swing_busarea']:  [ ] of size nswingbus, Swing Bus Area
robj['island_busnum']:  [ ] of size nislands, each item is [ ] of Island Bus Numbers
robj['island_busname']:  [ ] of size nislands, each item is [ ] of Island Bus Names
robj['island_buskv']:  [ ] of size nislands, each item is [ ] of Island Bus Base kV
robj['island_busarea']:  [ ] of size nislands, each item is [ ] of Island Bus Area
robj['island_plants']:  [ ] of size nislands, each item is [ ] of Island Plant Bus Numbers
robj['island_pgen']:  [ ] of size nislands, Total Pgen of each Island (MVA)
robj['island_qgen']:  [ ] of size nislands, Total Qgen of each Island (MVAR)
robj['island_qt']:  [ ] of size nislands, Total QT of each Island (maximum Q limit) (MVAR)
robj['island_qb']:  [ ] of size nislands, Total QB of each Island (minimum Q limit) (MVAR)
robj['island_load_pq']:  [ ] of size nislands, Total Constant MVA (PL+jQL) loads of each Island (MVA)
robj['island_load_il']:  [ ] of size nislands, Total Constant Current (IP+jIQ) loads of each Island (MVA)
robj['island_load_yl']:  [ ] of size nislands, Total Constant admittance (YP+jYQ) loads of each Island (MVA)
robj['island_shunt']:  [ ] of size nislands, Total Bus Shunts (G+jB) of each Island (MVA)
Chapter 19
Using the Vendor Neutral Contingency and RAS
Auxiliary File
This chapter defines API routines that work with the auxilary contingency/RAS file, a vendor neutral format
for providing these specifications.
19.1. ACCC_RAS
This API routine is obsolete. It has been replaced by the API routine  accc_ras_2 .
Use this API to run AC contingency calculation function with RAS model.
This API routine was first introduced in release 34.6.0.
Batch command syntax:
BAT_ACCC_RAS ACCFILE
Python command syntax:
ierr = accc_ras(accfile)
Fortran command syntax:
CALL ACCC_RAS(ACCFILE, IERR)
Where:
Character*260 ACCFILE
Is the name of the Contingency Solution Output file (input; no de-
fault allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid tolerance value from RAS file
IERR = 2
invalid solution option value from RAS file
IERR = 3
generators are converted
IERR = 4
buses in island(s) without a swing bus; use
activity TREE
IERR = 5
largest mismatch exceeds mismatch toler-
ance
IERR = 7
too many islands in base case
IERR = 9
no AC Contingency Solution Output File spec-
ified
IERR = 10
in-service induction machines are in the
"stalled" or "tripped" state
IERR = 11
buses with bus type code and series element
status inconsistencies
IERR = 16
Contingency and Remedial Actions definitions
not in memory
IERR = 17
Contingency and Remedial Actions definitions
have not been validated
IERR = 51
error opening Contingency Solution Output
File
IERR = 56
prerequisite requirements for API are not met.
19.2. ACCC_RAS_2
Use this API to run AC contingency calculation function with RAS model.
This API routine was first introduced in release 35.2.0.
Batch command syntax:
BAT_ACCC_RAS_2 ACCFILE XMLFILE OPTION
Python command syntax:
ierr = accc_ras_2(accfile,xmlfile,option)
Fortran command syntax:
CALL ACCC_RAS_2(ACCFILE, XMLFILE, OPTION, IERR)
Where:
Character*260 ACCFILE
Is the name of the Contingency Solution Output file (input; no de-
fault allowed).
Character*260 XMLFILE
Is the name of the Apply Tracing Output file (input; no default al-
lowed).
Integer OPTION
apply tracing option (input; 0 by default).
OPTION = 0
Do not create Apply Tracing file.
OPTION = 1
Create Apply Tracing file.
OPTION = 2
If Apply Tracing file fails to open, write output
to current progress device.
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid tolerance value from RAS file
IERR = 2
invalid solution option value from RAS file
IERR = 3
generators are converted
IERR = 4
buses in island(s) without a swing bus; use
activity TREE
IERR = 5
largest mismatch exceeds mismatch toler-
ance
IERR = 7
too many islands in base case
IERR = 9
no AC Contingency Solution Output File spec-
ified
IERR = 10
in-service induction machines are in the
"stalled" or "tripped" state
IERR = 11
buses with bus type code and series element
status inconsistencies
IERR = 16
Contingency and Remedial Actions definitions
not in memory
IERR = 17
Contingency and Remedial Actions definitions
have not been validated
IERR = 51
error opening Contingency Solution Output
File
IERR = 56
prerequisite requirements for API are not met.
19.3. ADD2WINDINGCONDITIONELEMENT
Add 2WindingConditionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADD2WINDINGCONDITIONELEMENT IBUS JBUS CKT CONDNAME CONDNUM OBJFIELD
COMPARELOGIC VALUE OTHERVALUE ABSOLUTE OBJECTFIELDEVALREF
Python command syntax:
ierr = add2windingconditionelement(ibus, jbus, ckt, condname, condnum,
objfield, comparelogic, value, othervalue, absolute, objectfieldevalref)
Fortran command syntax:
CALL ADD2WINDINGCONDITIONELEMENT_NA (IBUS_I, JBUS_C, CKT, CONDNAME,
CONDNUM, OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE,
OBJECTFIELDEVALREF, IERR)
CALL ADD2WINDINGCONDITIONELEMENT_AN (IBUS_C, JBUS_I, CKT, CONDNAME,
CONDNUM, OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE,
OBJECTFIELDEVALREF, IERR)
CALL ADD2WINDINGCONDITIONELEMENT_AA (IBUS_C, JBUS_C, CKT, CONDNAME,
CONDNUM, OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE,
OBJECTFIELDEVALREF, IERR)
CALL ADD2WINDINGCONDITIONELEMENT_NN (IBUS_I, JBUS_I, CKT, CONDNAME,
CONDNUM, OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE,
OBJECTFIELDEVALREF, IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Integer or Character*18 JBUS
A union type describing the network element JBUS value. JBUS_I
refers to Integer, JBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 CKT
A string describing the network element circuit id. (Key) (input; no
default allowed).
Character*160 CONDNAME
Unique name of the Condition. (input; no default allowed).
Integer CONDNUM
Number specifying the number of the condition. Omitting this value,
or specifying a value of zero will cause this to automatically add the
condition to the existing ModelCondition. Otherwise by specifying a
number you can edit existing conditions. (input; no default allowed).
Character*160 OBJFIELD
A field associated with the object to which this model condition ap-
plies. A list of fields is shown in Section 2.4. In addition to these
fields, you may also specify the string _UseAnotherFilter to signify
that this condition refers to another Filter. This will be important for
the creation of more complex nested filter definitions as described in
Section 3.2. (input; no default allowed).
Character*160 COMPARELOGIC
Logic to apply to the list of comparisons (AND, OR, NAND, NOR,X-
OR,OneTRUE). (input; no default allowed).
Character*160 VALUE
Value or Field or Expression. The entry specifies the value to which
the field is compared. This may be done in three ways Value : 1.459
or a String Field : start with the tag Field and then follow with a
string using the format as the ObjectField string Model Expression :
start with the tag Expression and then follow the name of the Model
Expression (input; no default allowed).
Character*160 OTHERVALUE
(input; no default allowed).
Character*3 ABSOLUTE
Set to YES to take the absolute value of the ObjectField begin com-
pared. (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*3 OBJECTFIELDEVALREF Set to YES to specify that the ObjectField should be evaluated in the
reference state of the contingency analysis tool. Added in Simulator
Version 19, December 18, 2015 patch (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.4. ADD2WINDINGCONTINGENCYELEMENT
Add 2WindingContingencyElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADD2WINDINGCONTINGENCYELEMENT IBUS JBUS CKT CTGNAME ACTION ACTVALUE
ACTMODIF CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY
Python command syntax:
ierr = add2windingcontingencyelement(ibus, jbus, ckt, ctgname, action,
actvalue, actmodif, critname, critstat, persistent, comment, timedelay)
Fortran command syntax:
CALL ADD2WINDINGCONTINGENCYELEMENT_NNV (IBUS_I, JBUS_I, CKT, CTGNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
CALL ADD2WINDINGCONTINGENCYELEMENT_NAR (IBUS_I, JBUS_C, CKT, CTGNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
CALL ADD2WINDINGCONTINGENCYELEMENT_NAV (IBUS_I, JBUS_C, CKT, CTGNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
CALL ADD2WINDINGCONTINGENCYELEMENT_ANR (IBUS_C, JBUS_I, CKT, CTGNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
CALL ADD2WINDINGCONTINGENCYELEMENT_ANV (IBUS_C, JBUS_I, CKT, CTGNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
CALL ADD2WINDINGCONTINGENCYELEMENT_AAR (IBUS_C, JBUS_C, CKT, CTGNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
CALL ADD2WINDINGCONTINGENCYELEMENT_AAV (IBUS_C, JBUS_C, CKT, CTGNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
CALL ADD2WINDINGCONTINGENCYELEMENT_NNR (IBUS_I, JBUS_I, CKT, CTGNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Integer or Character*18 JBUS
A union type describing the network element JBUS value. JBUS_I
refers to Integer, JBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 CKT
A string describing the network element circuit id. (Key) (input; no
default allowed).
Character*160 CTGNAME
Name of the contingency (or TSContingency) to which this element
belongs. (input; no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.5. ADD2WINDINGREMEDIALACTIONELEMENT
Add 2WindingRemedialActionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADD2WINDINGREMEDIALACTIONELEMENT IBUS JBUS CKT RACTNAME ACTION
ACTVALUE ACTMODIF CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY
INCLUSIONFILTER ARMINGCRIT ARMINGSTAT
Python command syntax:
ierr = add2windingremedialactionelement(ibus, jbus, ckt, ractname, action,
actvalue, actmodif, critname, critstat, persistent, comment, timedelay,
inclusionfilter, armingcrit, armingstat)
Fortran command syntax:
CALL ADD2WINDINGREMEDIALACTIONELEMENT_NNV (IBUS_I, JBUS_I, CKT, RACTNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD2WINDINGREMEDIALACTIONELEMENT_NAR (IBUS_I, JBUS_C, CKT, RACTNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD2WINDINGREMEDIALACTIONELEMENT_NAV (IBUS_I, JBUS_C, CKT, RACTNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD2WINDINGREMEDIALACTIONELEMENT_ANR (IBUS_C, JBUS_I, CKT, RACTNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD2WINDINGREMEDIALACTIONELEMENT_ANV (IBUS_C, JBUS_I, CKT, RACTNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD2WINDINGREMEDIALACTIONELEMENT_AAR (IBUS_C, JBUS_C, CKT, RACTNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD2WINDINGREMEDIALACTIONELEMENT_AAV (IBUS_C, JBUS_C, CKT, RACTNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD2WINDINGREMEDIALACTIONELEMENT_NNR (IBUS_I, JBUS_I, CKT, RACTNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Integer or Character*18 JBUS
A union type describing the network element JBUS value. JBUS_I
refers to Integer, JBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 CKT
A string describing the network element circuit id. (Key) (input; no
default allowed).
Character*160 RACTNAME
Name of the remedial action to which this element belongs. (input;
no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Character*160 INCLUSIONFILTER
Name of a filter or device filter (See Section 3 or 3.3) that gets ap-
plied to each contingency. If the contingency meets the Inclusion fil-
ter defined, that contingency will include this element. Otherwise,
the remedial action element will be ignored. A description of the for-
mat of this string is in Section 3.4. (input; blank by default).
Character*160 ARMINGCRIT
If specified, this is the name of either a ModelCondition or a Mod-
elFilter that determines the situation under which the action will be
armed. If not specified, the action is considered to be armed. The
specified condition is evaluated in the contingency reference case.
For a RemedialActionElement to be armed, its RemedialAction must
also be armed. (input; blank by default).
Character*6 ARMINGSTAT
Set to either Always, Never, or Check. Default value used when none
specified is Check. Always -> action is considered armed regardless
of the ArmingCriteria Never -> action is not armed Check -> action is
armed if ArmingCriteria is true or not specified (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.6. ADD3WINDINGCONDITIONELEMENT
Add 3WindingConditionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADD3WINDINGCONDITIONELEMENT IBUS JBUS KBUS CKT CONDNAME CONDNUM
OBJFIELD COMPARELOGIC VALUE OTHERVALUE ABSOLUTE OBJECTFIELDEVALREF
Python command syntax:
ierr = add3windingconditionelement(ibus, jbus, kbus, ckt, condname,
condnum, objfield, comparelogic, value, othervalue, absolute,
objectfieldevalref)
Fortran command syntax:
CALL ADD3WINDINGCONDITIONELEMENT_NNA (IBUS_I, JBUS_I, KBUS_C, CKT,
CONDNAME, CONDNUM, OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE,
OBJECTFIELDEVALREF, IERR)
CALL ADD3WINDINGCONDITIONELEMENT_NAN (IBUS_I, JBUS_C, KBUS_I, CKT,
CONDNAME, CONDNUM, OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE,
OBJECTFIELDEVALREF, IERR)
CALL ADD3WINDINGCONDITIONELEMENT_NAA (IBUS_I, JBUS_C, KBUS_C, CKT,
CONDNAME, CONDNUM, OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE,
OBJECTFIELDEVALREF, IERR)
CALL ADD3WINDINGCONDITIONELEMENT_ANN (IBUS_C, JBUS_I, KBUS_I, CKT,
CONDNAME, CONDNUM, OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE,
OBJECTFIELDEVALREF, IERR)
CALL ADD3WINDINGCONDITIONELEMENT_ANA (IBUS_C, JBUS_I, KBUS_C, CKT,
CONDNAME, CONDNUM, OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE,
OBJECTFIELDEVALREF, IERR)
CALL ADD3WINDINGCONDITIONELEMENT_AAN (IBUS_C, JBUS_C, KBUS_I, CKT,
CONDNAME, CONDNUM, OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE,
OBJECTFIELDEVALREF, IERR)
CALL ADD3WINDINGCONDITIONELEMENT_AAA (IBUS_C, JBUS_C, KBUS_C, CKT,
CONDNAME, CONDNUM, OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE,
OBJECTFIELDEVALREF, IERR)
CALL ADD3WINDINGCONDITIONELEMENT_NNN (IBUS_I, JBUS_I, KBUS_I, CKT,
CONDNAME, CONDNUM, OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE,
OBJECTFIELDEVALREF, IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Integer or Character*18 JBUS
A union type describing the network element JBUS value. JBUS_I
refers to Integer, JBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Integer or Character*18 KBUS
A union type describing the network element KBUS value. KBUS_I
refers to Integer, KBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 CKT
A string describing the network element circuit id. (Key) (input; no
default allowed).
Character*160 CONDNAME
Unique name of the Condition. (input; no default allowed).
Integer CONDNUM
Number specifying the number of the condition. Omitting this value,
or specifying a value of zero will cause this to automatically add the
condition to the existing ModelCondition. Otherwise by specifying a
number you can edit existing conditions. (input; no default allowed).
Character*160 OBJFIELD
A field associated with the object to which this model condition ap-
plies. A list of fields is shown in Section 2.4. In addition to these
fields, you may also specify the string _UseAnotherFilter to signify
that this condition refers to another Filter. This will be important for
the creation of more complex nested filter definitions as described in
Section 3.2. (input; no default allowed).
Character*160 COMPARELOGIC
Logic to apply to the list of comparisons (AND, OR, NAND, NOR,X-
OR,OneTRUE). (input; no default allowed).
Character*160 VALUE
Value or Field or Expression. The entry specifies the value to which
the field is compared. This may be done in three ways Value : 1.459
or a String Field : start with the tag Field and then follow with a
string using the format as the ObjectField string Model Expression :
start with the tag Expression and then follow the name of the Model
Expression (input; no default allowed).
Character*160 OTHERVALUE
(input; no default allowed).
Character*3 ABSOLUTE
Set to YES to take the absolute value of the ObjectField begin com-
pared. (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*3 OBJECTFIELDEVALREF Set to YES to specify that the ObjectField should be evaluated in the
reference state of the contingency analysis tool. Added in Simulator
Version 19, December 18, 2015 patch (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.7. ADD3WINDINGCONTINGENCYELEMENT
Add 3WindingContingencyElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADD3WINDINGCONTINGENCYELEMENT IBUS JBUS KBUS CKT CTGNAME ACTION
ACTVALUE ACTMODIF CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY
Python command syntax:
ierr = add3windingcontingencyelement(ibus, jbus, kbus, ckt, ctgname,
action, actvalue, actmodif, critname, critstat, persistent, comment,
timedelay)
Fortran command syntax:
CALL ADD3WINDINGCONTINGENCYELEMENT_NNNV (IBUS_I, JBUS_I, KBUS_I, CKT,
CTGNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
CALL ADD3WINDINGCONTINGENCYELEMENT_NNAR (IBUS_I, JBUS_I, KBUS_C, CKT,
CTGNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
CALL ADD3WINDINGCONTINGENCYELEMENT_NNAV (IBUS_I, JBUS_I, KBUS_C, CKT,
CTGNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
CALL ADD3WINDINGCONTINGENCYELEMENT_NANR (IBUS_I, JBUS_C, KBUS_I, CKT,
CTGNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
CALL ADD3WINDINGCONTINGENCYELEMENT_NANV (IBUS_I, JBUS_C, KBUS_I, CKT,
CTGNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
CALL ADD3WINDINGCONTINGENCYELEMENT_NAAR (IBUS_I, JBUS_C, KBUS_C, CKT,
CTGNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
CALL ADD3WINDINGCONTINGENCYELEMENT_NAAV (IBUS_I, JBUS_C, KBUS_C, CKT,
CTGNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
CALL ADD3WINDINGCONTINGENCYELEMENT_ANNR (IBUS_C, JBUS_I, KBUS_I, CKT,
CTGNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
CALL ADD3WINDINGCONTINGENCYELEMENT_ANNV (IBUS_C, JBUS_I, KBUS_I, CKT,
CTGNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
CALL ADD3WINDINGCONTINGENCYELEMENT_ANAR (IBUS_C, JBUS_I, KBUS_C, CKT,
CTGNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
CALL ADD3WINDINGCONTINGENCYELEMENT_ANAV (IBUS_C, JBUS_I, KBUS_C, CKT,
CTGNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
CALL ADD3WINDINGCONTINGENCYELEMENT_AANR (IBUS_C, JBUS_C, KBUS_I, CKT,
CTGNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
CALL ADD3WINDINGCONTINGENCYELEMENT_AANV (IBUS_C, JBUS_C, KBUS_I, CKT,
CTGNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
CALL ADD3WINDINGCONTINGENCYELEMENT_AAAR (IBUS_C, JBUS_C, KBUS_C, CKT,
CTGNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
CALL ADD3WINDINGCONTINGENCYELEMENT_AAAV (IBUS_C, JBUS_C, KBUS_C, CKT,
CTGNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
CALL ADD3WINDINGCONTINGENCYELEMENT_NNNR (IBUS_I, JBUS_I, KBUS_I, CKT,
CTGNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Integer or Character*18 JBUS
A union type describing the network element JBUS value. JBUS_I
refers to Integer, JBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Integer or Character*18 KBUS
A union type describing the network element KBUS value. KBUS_I
refers to Integer, KBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 CKT
A string describing the network element circuit id. (Key) (input; no
default allowed).
Character*160 CTGNAME
Name of the contingency (or TSContingency) to which this element
belongs. (input; no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.8. ADD3WINDINGREMEDIALACTIONELEMENT
Add 3WindingRemedialActionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADD3WINDINGREMEDIALACTIONELEMENT IBUS JBUS KBUS CKT RACTNAME ACTION
ACTVALUE ACTMODIF CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY
INCLUSIONFILTER ARMINGCRIT ARMINGSTAT
Python command syntax:
ierr = add3windingremedialactionelement(ibus, jbus, kbus, ckt, ractname,
action, actvalue, actmodif, critname, critstat, persistent, comment,
timedelay, inclusionfilter, armingcrit, armingstat)
Fortran command syntax:
CALL ADD3WINDINGREMEDIALACTIONELEMENT_NNNV (IBUS_I, JBUS_I, KBUS_I, CKT,
RACTNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD3WINDINGREMEDIALACTIONELEMENT_NNAR (IBUS_I, JBUS_I, KBUS_C, CKT,
RACTNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD3WINDINGREMEDIALACTIONELEMENT_NNAV (IBUS_I, JBUS_I, KBUS_C, CKT,
RACTNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD3WINDINGREMEDIALACTIONELEMENT_NANR (IBUS_I, JBUS_C, KBUS_I, CKT,
RACTNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD3WINDINGREMEDIALACTIONELEMENT_NANV (IBUS_I, JBUS_C, KBUS_I, CKT,
RACTNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD3WINDINGREMEDIALACTIONELEMENT_NAAR (IBUS_I, JBUS_C, KBUS_C, CKT,
RACTNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD3WINDINGREMEDIALACTIONELEMENT_NAAV (IBUS_I, JBUS_C, KBUS_C, CKT,
RACTNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD3WINDINGREMEDIALACTIONELEMENT_ANNR (IBUS_C, JBUS_I, KBUS_I, CKT,
RACTNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD3WINDINGREMEDIALACTIONELEMENT_ANNV (IBUS_C, JBUS_I, KBUS_I, CKT,
RACTNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD3WINDINGREMEDIALACTIONELEMENT_ANAR (IBUS_C, JBUS_I, KBUS_C, CKT,
RACTNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD3WINDINGREMEDIALACTIONELEMENT_ANAV (IBUS_C, JBUS_I, KBUS_C, CKT,
RACTNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD3WINDINGREMEDIALACTIONELEMENT_AANR (IBUS_C, JBUS_C, KBUS_I, CKT,
RACTNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD3WINDINGREMEDIALACTIONELEMENT_AANV (IBUS_C, JBUS_C, KBUS_I, CKT,
RACTNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD3WINDINGREMEDIALACTIONELEMENT_AAAR (IBUS_C, JBUS_C, KBUS_C, CKT,
RACTNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD3WINDINGREMEDIALACTIONELEMENT_AAAV (IBUS_C, JBUS_C, KBUS_C, CKT,
RACTNAME, ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADD3WINDINGREMEDIALACTIONELEMENT_NNNR (IBUS_I, JBUS_I, KBUS_I, CKT,
RACTNAME, ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT,
COMMENT, TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Integer or Character*18 JBUS
A union type describing the network element JBUS value. JBUS_I
refers to Integer, JBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Integer or Character*18 KBUS
A union type describing the network element KBUS value. KBUS_I
refers to Integer, KBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 CKT
A string describing the network element circuit id. (Key) (input; no
default allowed).
Character*160 RACTNAME
Name of the remedial action to which this element belongs. (input;
no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Character*160 INCLUSIONFILTER
Name of a filter or device filter (See Section 3 or 3.3) that gets ap-
plied to each contingency. If the contingency meets the Inclusion fil-
ter defined, that contingency will include this element. Otherwise,
the remedial action element will be ignored. A description of the for-
mat of this string is in Section 3.4. (input; blank by default).
Character*160 ARMINGCRIT
If specified, this is the name of either a ModelCondition or a Mod-
elFilter that determines the situation under which the action will be
armed. If not specified, the action is considered to be armed. The
specified condition is evaluated in the contingency reference case.
For a RemedialActionElement to be armed, its RemedialAction must
also be armed. (input; blank by default).
Character*6 ARMINGSTAT
Set to either Always, Never, or Check. Default value used when none
specified is Check. Always -> action is considered armed regardless
of the ArmingCriteria Never -> action is not armed Check -> action is
armed if ArmingCriteria is true or not specified (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.9. ADDACLINECONDITIONELEMENT
Add AclineConditionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDACLINECONDITIONELEMENT IBUS JBUS CKT CONDNAME CONDNUM OBJFIELD
COMPARELOGIC VALUE OTHERVALUE ABSOLUTE OBJECTFIELDEVALREF
Python command syntax:
ierr = addaclineconditionelement(ibus, jbus, ckt, condname, condnum,
objfield, comparelogic, value, othervalue, absolute, objectfieldevalref)
Fortran command syntax:
CALL ADDACLINECONDITIONELEMENT_NA (IBUS_I, JBUS_C, CKT, CONDNAME, CONDNUM,
OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF,
IERR)
CALL ADDACLINECONDITIONELEMENT_AN (IBUS_C, JBUS_I, CKT, CONDNAME, CONDNUM,
OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF,
IERR)
CALL ADDACLINECONDITIONELEMENT_AA (IBUS_C, JBUS_C, CKT, CONDNAME, CONDNUM,
OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF,
IERR)
CALL ADDACLINECONDITIONELEMENT_NN (IBUS_I, JBUS_I, CKT, CONDNAME, CONDNUM,
OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF,
IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Integer or Character*18 JBUS
A union type describing the network element JBUS value. JBUS_I
refers to Integer, JBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 CKT
A string describing the network element circuit id. (Key) (input; no
default allowed).
Character*160 CONDNAME
Unique name of the Condition. (input; no default allowed).
Integer CONDNUM
Number specifying the number of the condition. Omitting this value,
or specifying a value of zero will cause this to automatically add the
condition to the existing ModelCondition. Otherwise by specifying a
number you can edit existing conditions. (input; no default allowed).
Character*160 OBJFIELD
A field associated with the object to which this model condition ap-
plies. A list of fields is shown in Section 2.4. In addition to these
fields, you may also specify the string _UseAnotherFilter to signify
that this condition refers to another Filter. This will be important for
the creation of more complex nested filter definitions as described in
Section 3.2. (input; no default allowed).
Character*160 COMPARELOGIC
Logic to apply to the list of comparisons (AND, OR, NAND, NOR,X-
OR,OneTRUE). (input; no default allowed).
Character*160 VALUE
Value or Field or Expression. The entry specifies the value to which
the field is compared. This may be done in three ways Value : 1.459
or a String Field : start with the tag Field and then follow with a
string using the format as the ObjectField string Model Expression :
start with the tag Expression and then follow the name of the Model
Expression (input; no default allowed).
Character*160 OTHERVALUE
(input; no default allowed).
Character*3 ABSOLUTE
Set to YES to take the absolute value of the ObjectField begin com-
pared. (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*3 OBJECTFIELDEVALREF Set to YES to specify that the ObjectField should be evaluated in the
reference state of the contingency analysis tool. Added in Simulator
Version 19, December 18, 2015 patch (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.10. ADDACLINECONTINGENCYELEMENT
Add AclineContingencyElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDACLINECONTINGENCYELEMENT IBUS JBUS CKT CTGNAME ACTION ACTVALUE
ACTMODIF CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY
Python command syntax:
ierr = addaclinecontingencyelement(ibus, jbus, ckt, ctgname, action,
actvalue, actmodif, critname, critstat, persistent, comment, timedelay)
Fortran command syntax:
CALL ADDACLINECONTINGENCYELEMENT_NNV (IBUS_I, JBUS_I, CKT, CTGNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
CALL ADDACLINECONTINGENCYELEMENT_NAR (IBUS_I, JBUS_C, CKT, CTGNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
CALL ADDACLINECONTINGENCYELEMENT_NAV (IBUS_I, JBUS_C, CKT, CTGNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
CALL ADDACLINECONTINGENCYELEMENT_ANR (IBUS_C, JBUS_I, CKT, CTGNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
CALL ADDACLINECONTINGENCYELEMENT_ANV (IBUS_C, JBUS_I, CKT, CTGNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
CALL ADDACLINECONTINGENCYELEMENT_AAR (IBUS_C, JBUS_C, CKT, CTGNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
CALL ADDACLINECONTINGENCYELEMENT_AAV (IBUS_C, JBUS_C, CKT, CTGNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
CALL ADDACLINECONTINGENCYELEMENT_NNR (IBUS_I, JBUS_I, CKT, CTGNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Integer or Character*18 JBUS
A union type describing the network element JBUS value. JBUS_I
refers to Integer, JBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 CKT
A string describing the network element circuit id. (Key) (input; no
default allowed).
Character*160 CTGNAME
Name of the contingency (or TSContingency) to which this element
belongs. (input; no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.11. ADDACLINEREMEDIALACTIONELEMENT
Add AclineRemedialActionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDACLINEREMEDIALACTIONELEMENT IBUS JBUS CKT RACTNAME ACTION ACTVALUE
ACTMODIF CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY INCLUSIONFILTER
ARMINGCRIT ARMINGSTAT
Python command syntax:
ierr = addaclineremedialactionelement(ibus, jbus, ckt, ractname, action,
actvalue, actmodif, critname, critstat, persistent, comment, timedelay,
inclusionfilter, armingcrit, armingstat)
Fortran command syntax:
CALL ADDACLINEREMEDIALACTIONELEMENT_NNV (IBUS_I, JBUS_I, CKT, RACTNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDACLINEREMEDIALACTIONELEMENT_NAR (IBUS_I, JBUS_C, CKT, RACTNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDACLINEREMEDIALACTIONELEMENT_NAV (IBUS_I, JBUS_C, CKT, RACTNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDACLINEREMEDIALACTIONELEMENT_ANR (IBUS_C, JBUS_I, CKT, RACTNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDACLINEREMEDIALACTIONELEMENT_ANV (IBUS_C, JBUS_I, CKT, RACTNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDACLINEREMEDIALACTIONELEMENT_AAR (IBUS_C, JBUS_C, CKT, RACTNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDACLINEREMEDIALACTIONELEMENT_AAV (IBUS_C, JBUS_C, CKT, RACTNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDACLINEREMEDIALACTIONELEMENT_NNR (IBUS_I, JBUS_I, CKT, RACTNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Integer or Character*18 JBUS
A union type describing the network element JBUS value. JBUS_I
refers to Integer, JBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 CKT
A string describing the network element circuit id. (Key) (input; no
default allowed).
Character*160 RACTNAME
Name of the remedial action to which this element belongs. (input;
no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Character*160 INCLUSIONFILTER
Name of a filter or device filter (See Section 3 or 3.3) that gets ap-
plied to each contingency. If the contingency meets the Inclusion fil-
ter defined, that contingency will include this element. Otherwise,
the remedial action element will be ignored. A description of the for-
mat of this string is in Section 3.4. (input; blank by default).
Character*160 ARMINGCRIT
If specified, this is the name of either a ModelCondition or a Mod-
elFilter that determines the situation under which the action will be
armed. If not specified, the action is considered to be armed. The
specified condition is evaluated in the contingency reference case.
For a RemedialActionElement to be armed, its RemedialAction must
also be armed. (input; blank by default).
Character*6 ARMINGSTAT
Set to either Always, Never, or Check. Default value used when none
specified is Check. Always -> action is considered armed regardless
of the ArmingCriteria Never -> action is not armed Check -> action is
armed if ArmingCriteria is true or not specified (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.12. ADDBUSCONDITIONELEMENT
Add BusConditionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDBUSCONDITIONELEMENT IBUS CONDNAME CONDNUM OBJFIELD COMPARELOGIC
VALUE OTHERVALUE ABSOLUTE OBJECTFIELDEVALREF
Python command syntax:
ierr = addbusconditionelement(ibus, condname, condnum, objfield,
comparelogic, value, othervalue, absolute, objectfieldevalref)
Fortran command syntax:
CALL ADDBUSCONDITIONELEMENT_A (IBUS_C, CONDNAME, CONDNUM, OBJFIELD,
COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF, IERR)
CALL ADDBUSCONDITIONELEMENT_N (IBUS_I, CONDNAME, CONDNUM, OBJFIELD,
COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF, IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 CONDNAME
Unique name of the Condition. (input; no default allowed).
Integer CONDNUM
Number specifying the number of the condition. Omitting this value,
or specifying a value of zero will cause this to automatically add the
condition to the existing ModelCondition. Otherwise by specifying a
number you can edit existing conditions. (input; no default allowed).
Character*160 OBJFIELD
A field associated with the object to which this model condition ap-
plies. A list of fields is shown in Section 2.4. In addition to these
fields, you may also specify the string _UseAnotherFilter to signify
that this condition refers to another Filter. This will be important for
the creation of more complex nested filter definitions as described in
Section 3.2. (input; no default allowed).
Character*160 COMPARELOGIC
Logic to apply to the list of comparisons (AND, OR, NAND, NOR,X-
OR,OneTRUE). (input; no default allowed).
Character*160 VALUE
Value or Field or Expression. The entry specifies the value to which
the field is compared. This may be done in three ways Value : 1.459
or a String Field : start with the tag Field and then follow with a
string using the format as the ObjectField string Model Expression :
start with the tag Expression and then follow the name of the Model
Expression (input; no default allowed).
Character*160 OTHERVALUE
(input; no default allowed).
Character*3 ABSOLUTE
Set to YES to take the absolute value of the ObjectField begin com-
pared. (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*3 OBJECTFIELDEVALREF Set to YES to specify that the ObjectField should be evaluated in the
reference state of the contingency analysis tool. Added in Simulator
Version 19, December 18, 2015 patch (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.13. ADDBUSCONTINGENCYELEMENT
Add BusContingencyElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDBUSCONTINGENCYELEMENT IBUS CTGNAME ACTION ACTVALUE ACTMODIF
CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY
Python command syntax:
ierr = addbuscontingencyelement(ibus, ctgname, action, actvalue, actmodif,
critname, critstat, persistent, comment, timedelay)
Fortran command syntax:
CALL ADDBUSCONTINGENCYELEMENT_NV (IBUS_I, CTGNAME, ACTION, ACTVALUE_C,
ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY, IERR)
CALL ADDBUSCONTINGENCYELEMENT_AR (IBUS_C, CTGNAME, ACTION, ACTVALUE_R,
ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY, IERR)
CALL ADDBUSCONTINGENCYELEMENT_AV (IBUS_C, CTGNAME, ACTION, ACTVALUE_C,
ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY, IERR)
CALL ADDBUSCONTINGENCYELEMENT_NR (IBUS_I, CTGNAME, ACTION, ACTVALUE_R,
ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY, IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 CTGNAME
Name of the contingency (or TSContingency) to which this element
belongs. (input; no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.14. ADDBUSREMEDIALACTIONELEMENT
Add BusRemedialActionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDBUSREMEDIALACTIONELEMENT IBUS RACTNAME ACTION ACTVALUE ACTMODIF
CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY INCLUSIONFILTER ARMINGCRIT
ARMINGSTAT
Python command syntax:
ierr = addbusremedialactionelement(ibus, ractname, action, actvalue,
actmodif, critname, critstat, persistent, comment, timedelay,
inclusionfilter, armingcrit, armingstat)
Fortran command syntax:
CALL ADDBUSREMEDIALACTIONELEMENT_NV (IBUS_I, RACTNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDBUSREMEDIALACTIONELEMENT_AR (IBUS_C, RACTNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDBUSREMEDIALACTIONELEMENT_AV (IBUS_C, RACTNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDBUSREMEDIALACTIONELEMENT_NR (IBUS_I, RACTNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 RACTNAME
Name of the remedial action to which this element belongs. (input;
no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Character*160 INCLUSIONFILTER
Name of a filter or device filter (See Section 3 or 3.3) that gets ap-
plied to each contingency. If the contingency meets the Inclusion fil-
ter defined, that contingency will include this element. Otherwise,
the remedial action element will be ignored. A description of the for-
mat of this string is in Section 3.4. (input; blank by default).
Character*160 ARMINGCRIT
If specified, this is the name of either a ModelCondition or a Mod-
elFilter that determines the situation under which the action will be
armed. If not specified, the action is considered to be armed. The
specified condition is evaluated in the contingency reference case.
For a RemedialActionElement to be armed, its RemedialAction must
also be armed. (input; blank by default).
Character*6 ARMINGSTAT
Set to either Always, Never, or Check. Default value used when none
specified is Check. Always -> action is considered armed regardless
of the ArmingCriteria Never -> action is not armed Check -> action is
armed if ArmingCriteria is true or not specified (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.15. ADDCONDITION
Add Condition to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDCONDITION CONDNAME OBJECT CONDLOGIC EVALUATEINREF
DISABLEIFTRUEINREF TIMEDELAY MEMO
Python command syntax:
ierr = addcondition(condname, object, condlogic, evaluateinref,
disableiftrueinref, timedelay, memo)
Fortran command syntax:
CALL ADDCONDITION(CONDNAME, OBJECT, CONDLOGIC, EVALUATEINREF,
DISABLEIFTRUEINREF, TIMEDELAY, MEMO, IERR)
Where:
Character*160 CONDNAME
Unique name of the Condition. (input; no default allowed).
Character*160 OBJECT
(input; blank by default).
Character*160 CONDLOGIC
Logic to apply to the list of comparisons (AND, OR, NAND, NOR,X-
OR,OneTRUE) (input; no default allowed).
Character*3 EVALUATEINREF
Set to YES to cause the model condition to evaluate itself in the refer-
ence case and never reevaluate during a contingency solution (input;
NO).
''
YES (3 characters).
''
NO (2 characters).
Character*3 DISABLEIFTRUEINREF
Set to YES to disable this model condition for the entire contingency
run if it evaluated TRUE in the reference (this is used so that a mod-
el condition can be created that checks the status of a branch being
opened, but you want to restrict it to triggering an event only when
the branch is opened as a RESULT of the contingency). (See Model
Filter explanation in Section 5.13.1). (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Character*160 MEMO
Extra string enclosed in quotes (input; blank by default).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.16. ADDCONDITIONELEMENT
Add ConditionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDCONDITIONELEMENT ELMTTYPE ELMTKEY CONDNAME CONDNUM OBJFIELD
COMPARELOGIC VALUE OTHERVALUE ABSOLUTE OBJECTFIELDEVALREF
Python command syntax:
ierr = addconditionelement(elmttype, elmtkey, condname, condnum, objfield,
comparelogic, value, othervalue, absolute, objectfieldevalref)
Fortran command syntax:
CALL ADDCONDITIONELEMENT(ELMTTYPE, ELMTKEY, CONDNAME, CONDNUM, OBJFIELD,
COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF, IERR)
Where:
Character*160 ELMTTYPE
Type of the Contingency Element (input; no default allowed).
Character*160 ELMTKEY
Object field of the Contingency Element. For Python, enter parame-
ters as modulename, funcname and path respectively. (input; no de-
fault allowed).
Character*160 CONDNAME
Unique name of the Condition. (input; no default allowed).
Integer CONDNUM
Number specifying the number of the condition. Omitting this value,
or specifying a value of zero will cause this to automatically add the
condition to the existing ModelCondition. Otherwise by specifying a
number you can edit existing conditions. (input; no default allowed).
Character*160 OBJFIELD
A field associated with the object to which this model condition ap-
plies. A list of fields is shown in Section 2.4. In addition to these
fields, you may also specify the string _UseAnotherFilter to signify
that this condition refers to another Filter. This will be important for
the creation of more complex nested filter definitions as described in
Section 3.2. (input; no default allowed).
Character*160 COMPARELOGIC
Logic to apply to the list of comparisons (AND, OR, NAND, NOR,X-
OR,OneTRUE). (input; no default allowed).
Character*160 VALUE
Value or Field or Expression. The entry specifies the value to which
the field is compared. This may be done in three ways Value : 1.459
or a String Field : start with the tag Field and then follow with a
string using the format as the ObjectField string Model Expression :
start with the tag Expression and then follow the name of the Model
Expression (input; no default allowed).
Character*160 OTHERVALUE
(input; no default allowed).
Character*3 ABSOLUTE
Set to YES to take the absolute value of the ObjectField begin com-
pared. (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*3 OBJECTFIELDEVALREF Set to YES to specify that the ObjectField should be evaluated in the
reference state of the contingency analysis tool. Added in Simulator
Version 19, December 18, 2015 patch (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.17. ADDCONTINGENCY
Add Contingency to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDCONTINGENCY CTGNAME CATEGORY SKIP MEMO
Python command syntax:
ierr = addcontingency(ctgname, category, skip, memo)
Fortran command syntax:
CALL ADDCONTINGENCY(CTGNAME, CATEGORY, SKIP, MEMO, IERR)
Where:
Character*160 CTGNAME
Unique name of the Contingency. (input; no default allowed).
Character*160 CATEGORY
A comma delimited list of strings representing the contingency cate-
gories assigned to this contingency. (input; blank by default).
Character*3 SKIP
Set to "YES" and a contingency processor will ignore this contingency.
(input; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 MEMO
A comment field. (input; blank by default).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.18. ADDCONTINGENCYELEMENT
Add ContingencyElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDCONTINGENCYELEMENT ELMTTYPE ELMTKEY CTGNAME ACTION ACTVALUE
ACTMODIF CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY
Python command syntax:
ierr = addcontingencyelement(elmttype, elmtkey, ctgname, action, actvalue,
actmodif, critname, critstat, persistent, comment, timedelay)
Fortran command syntax:
CALL ADDCONTINGENCYELEMENT_V (ELMTTYPE, ELMTKEY, CTGNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
CALL ADDCONTINGENCYELEMENT_R (ELMTTYPE, ELMTKEY, CTGNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
Where:
Character*160 ELMTTYPE
Type of the Contingency Element (input; no default allowed).
Character*160 ELMTKEY
Object field of the Contingency Element. For Python, enter parame-
ters as modulename, funcname and path respectively. (input; no de-
fault allowed).
Character*160 CTGNAME
Name of the contingency (or TSContingency) to which this element
belongs. (input; no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.19. ADDDCCONVCONDITIONELEMENT
Add DcconvConditionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDDCCONVCONDITIONELEMENT DCNAME RECT CONDNAME CONDNUM OBJFIELD
COMPARELOGIC VALUE OTHERVALUE ABSOLUTE OBJECTFIELDEVALREF
Python command syntax:
ierr = adddcconvconditionelement(dcname, rect, condname, condnum,
objfield, comparelogic, value, othervalue, absolute, objectfieldevalref)
Fortran command syntax:
CALL ADDDCCONVCONDITIONELEMENT(DCNAME, RECT, CONDNAME, CONDNUM, OBJFIELD,
COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF, IERR)
Where:
Character*160 DCNAME
A string describing the network element dc name. (Key) (input; no
default allowed).
Character*160 RECT
A string describing the network element rect. (Key) (input; no default
allowed).
Character*160 CONDNAME
Unique name of the Condition. (input; no default allowed).
Integer CONDNUM
Number specifying the number of the condition. Omitting this value,
or specifying a value of zero will cause this to automatically add the
condition to the existing ModelCondition. Otherwise by specifying a
number you can edit existing conditions. (input; no default allowed).
Character*160 OBJFIELD
A field associated with the object to which this model condition ap-
plies. A list of fields is shown in Section 2.4. In addition to these
fields, you may also specify the string _UseAnotherFilter to signify
that this condition refers to another Filter. This will be important for
the creation of more complex nested filter definitions as described in
Section 3.2. (input; no default allowed).
Character*160 COMPARELOGIC
Logic to apply to the list of comparisons (AND, OR, NAND, NOR,X-
OR,OneTRUE). (input; no default allowed).
Character*160 VALUE
Value or Field or Expression. The entry specifies the value to which
the field is compared. This may be done in three ways Value : 1.459
or a String Field : start with the tag Field and then follow with a
string using the format as the ObjectField string Model Expression :
start with the tag Expression and then follow the name of the Model
Expression (input; no default allowed).
Character*160 OTHERVALUE
(input; no default allowed).
Character*3 ABSOLUTE
Set to YES to take the absolute value of the ObjectField begin com-
pared. (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*3 OBJECTFIELDEVALREF Set to YES to specify that the ObjectField should be evaluated in the
reference state of the contingency analysis tool. Added in Simulator
Version 19, December 18, 2015 patch (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.20. ADDDCCONVCONTINGENCYELEMENT
Add DcconvContingencyElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDDCCONVCONTINGENCYELEMENT DCNAME RECT CTGNAME ACTION ACTVALUE
ACTMODIF CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY
Python command syntax:
ierr = adddcconvcontingencyelement(dcname, rect, ctgname, action,
actvalue, actmodif, critname, critstat, persistent, comment, timedelay)
Fortran command syntax:
CALL ADDDCCONVCONTINGENCYELEMENT_V (DCNAME, RECT, CTGNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
CALL ADDDCCONVCONTINGENCYELEMENT_R (DCNAME, RECT, CTGNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
Where:
Character*160 DCNAME
A string describing the network element dc name. (Key) (input; no
default allowed).
Character*160 RECT
A string describing the network element rect. (Key) (input; no default
allowed).
Character*160 CTGNAME
Name of the contingency (or TSContingency) to which this element
belongs. (input; no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.21. ADDDCCONVREMEDIALACTIONELEMENT
Add DcconvRemedialActionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDDCCONVREMEDIALACTIONELEMENT DCNAME RECT RACTNAME ACTION ACTVALUE
ACTMODIF CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY INCLUSIONFILTER
ARMINGCRIT ARMINGSTAT
Python command syntax:
ierr = adddcconvremedialactionelement(dcname, rect, ractname, action,
actvalue, actmodif, critname, critstat, persistent, comment, timedelay,
inclusionfilter, armingcrit, armingstat)
Fortran command syntax:
CALL ADDDCCONVREMEDIALACTIONELEMENT_V (DCNAME, RECT, RACTNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDDCCONVREMEDIALACTIONELEMENT_R (DCNAME, RECT, RACTNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
Where:
Character*160 DCNAME
A string describing the network element dc name. (Key) (input; no
default allowed).
Character*160 RECT
A string describing the network element rect. (Key) (input; no default
allowed).
Character*160 RACTNAME
Name of the remedial action to which this element belongs. (input;
no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Character*160 INCLUSIONFILTER
Name of a filter or device filter (See Section 3 or 3.3) that gets ap-
plied to each contingency. If the contingency meets the Inclusion fil-
ter defined, that contingency will include this element. Otherwise,
the remedial action element will be ignored. A description of the for-
mat of this string is in Section 3.4. (input; blank by default).
Character*160 ARMINGCRIT
If specified, this is the name of either a ModelCondition or a Mod-
elFilter that determines the situation under which the action will be
armed. If not specified, the action is considered to be armed. The
specified condition is evaluated in the contingency reference case.
For a RemedialActionElement to be armed, its RemedialAction must
also be armed. (input; blank by default).
Character*6 ARMINGSTAT
Set to either Always, Never, or Check. Default value used when none
specified is Check. Always -> action is considered armed regardless
of the ArmingCriteria Never -> action is not armed Check -> action is
armed if ArmingCriteria is true or not specified (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.22. ADDDCLINECONDITIONELEMENT
Add DclineConditionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDDCLINECONDITIONELEMENT DCNAME CONDNAME CONDNUM OBJFIELD
COMPARELOGIC VALUE OTHERVALUE ABSOLUTE OBJECTFIELDEVALREF
Python command syntax:
ierr = adddclineconditionelement(dcname, condname, condnum, objfield,
comparelogic, value, othervalue, absolute, objectfieldevalref)
Fortran command syntax:
CALL ADDDCLINECONDITIONELEMENT(DCNAME, CONDNAME, CONDNUM, OBJFIELD,
COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF, IERR)
Where:
Character*160 DCNAME
A string describing the network element dc name. (Key) (input; no
default allowed).
Character*160 CONDNAME
Unique name of the Condition. (input; no default allowed).
Integer CONDNUM
Number specifying the number of the condition. Omitting this value,
or specifying a value of zero will cause this to automatically add the
condition to the existing ModelCondition. Otherwise by specifying a
number you can edit existing conditions. (input; no default allowed).
Character*160 OBJFIELD
A field associated with the object to which this model condition ap-
plies. A list of fields is shown in Section 2.4. In addition to these
fields, you may also specify the string _UseAnotherFilter to signify
that this condition refers to another Filter. This will be important for
the creation of more complex nested filter definitions as described in
Section 3.2. (input; no default allowed).
Character*160 COMPARELOGIC
Logic to apply to the list of comparisons (AND, OR, NAND, NOR,X-
OR,OneTRUE). (input; no default allowed).
Character*160 VALUE
Value or Field or Expression. The entry specifies the value to which
the field is compared. This may be done in three ways Value : 1.459
or a String Field : start with the tag Field and then follow with a
string using the format as the ObjectField string Model Expression :
start with the tag Expression and then follow the name of the Model
Expression (input; no default allowed).
Character*160 OTHERVALUE
(input; no default allowed).
Character*3 ABSOLUTE
Set to YES to take the absolute value of the ObjectField begin com-
pared. (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*3 OBJECTFIELDEVALREF Set to YES to specify that the ObjectField should be evaluated in the
reference state of the contingency analysis tool. Added in Simulator
Version 19, December 18, 2015 patch (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.23. ADDDCLINECONTINGENCYELEMENT
Add DclineContingencyElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDDCLINECONTINGENCYELEMENT DCNAME CTGNAME ACTION ACTVALUE ACTMODIF
CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY
Python command syntax:
ierr = adddclinecontingencyelement(dcname, ctgname, action, actvalue,
actmodif, critname, critstat, persistent, comment, timedelay)
Fortran command syntax:
CALL ADDDCLINECONTINGENCYELEMENT_V (DCNAME, CTGNAME, ACTION, ACTVALUE_C,
ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY, IERR)
CALL ADDDCLINECONTINGENCYELEMENT_R (DCNAME, CTGNAME, ACTION, ACTVALUE_R,
ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY, IERR)
Where:
Character*160 DCNAME
A string describing the network element dc name. (Key) (input; no
default allowed).
Character*160 CTGNAME
Name of the contingency (or TSContingency) to which this element
belongs. (input; no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.24. ADDDCLINEREMEDIALACTIONELEMENT
Add DclineRemedialActionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDDCLINEREMEDIALACTIONELEMENT DCNAME RACTNAME ACTION ACTVALUE
ACTMODIF CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY INCLUSIONFILTER
ARMINGCRIT ARMINGSTAT
Python command syntax:
ierr = adddclineremedialactionelement(dcname, ractname, action,
actvalue, actmodif, critname, critstat, persistent, comment, timedelay,
inclusionfilter, armingcrit, armingstat)
Fortran command syntax:
CALL ADDDCLINEREMEDIALACTIONELEMENT_V (DCNAME, RACTNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDDCLINEREMEDIALACTIONELEMENT_R (DCNAME, RACTNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
Where:
Character*160 DCNAME
A string describing the network element dc name. (Key) (input; no
default allowed).
Character*160 RACTNAME
Name of the remedial action to which this element belongs. (input;
no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Character*160 INCLUSIONFILTER
Name of a filter or device filter (See Section 3 or 3.3) that gets ap-
plied to each contingency. If the contingency meets the Inclusion fil-
ter defined, that contingency will include this element. Otherwise,
the remedial action element will be ignored. A description of the for-
mat of this string is in Section 3.4. (input; blank by default).
Character*160 ARMINGCRIT
If specified, this is the name of either a ModelCondition or a Mod-
elFilter that determines the situation under which the action will be
armed. If not specified, the action is considered to be armed. The
specified condition is evaluated in the contingency reference case.
For a RemedialActionElement to be armed, its RemedialAction must
also be armed. (input; blank by default).
Character*6 ARMINGSTAT
Set to either Always, Never, or Check. Default value used when none
specified is Check. Always -> action is considered armed regardless
of the ArmingCriteria Never -> action is not armed Check -> action is
armed if ArmingCriteria is true or not specified (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.25. ADDFIXSHUNTCONDITIONELEMENT
Add FixshuntConditionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDFIXSHUNTCONDITIONELEMENT IBUS SHNTID CONDNAME CONDNUM OBJFIELD
COMPARELOGIC VALUE OTHERVALUE ABSOLUTE OBJECTFIELDEVALREF
Python command syntax:
ierr = addfixshuntconditionelement(ibus, shntid, condname, condnum,
objfield, comparelogic, value, othervalue, absolute, objectfieldevalref)
Fortran command syntax:
CALL ADDFIXSHUNTCONDITIONELEMENT_A (IBUS_C, SHNTID, CONDNAME, CONDNUM,
OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF,
IERR)
CALL ADDFIXSHUNTCONDITIONELEMENT_N (IBUS_I, SHNTID, CONDNAME, CONDNUM,
OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF,
IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 SHNTID
A string describing the network element fix shunt id. (Key) (input; no
default allowed).
Character*160 CONDNAME
Unique name of the Condition. (input; no default allowed).
Integer CONDNUM
Number specifying the number of the condition. Omitting this value,
or specifying a value of zero will cause this to automatically add the
condition to the existing ModelCondition. Otherwise by specifying a
number you can edit existing conditions. (input; no default allowed).
Character*160 OBJFIELD
A field associated with the object to which this model condition ap-
plies. A list of fields is shown in Section 2.4. In addition to these
fields, you may also specify the string _UseAnotherFilter to signify
that this condition refers to another Filter. This will be important for
the creation of more complex nested filter definitions as described in
Section 3.2. (input; no default allowed).
Character*160 COMPARELOGIC
Logic to apply to the list of comparisons (AND, OR, NAND, NOR,X-
OR,OneTRUE). (input; no default allowed).
Character*160 VALUE
Value or Field or Expression. The entry specifies the value to which
the field is compared. This may be done in three ways Value : 1.459
or a String Field : start with the tag Field and then follow with a
string using the format as the ObjectField string Model Expression :
start with the tag Expression and then follow the name of the Model
Expression (input; no default allowed).
Character*160 OTHERVALUE
(input; no default allowed).
Character*3 ABSOLUTE
Set to YES to take the absolute value of the ObjectField begin com-
pared. (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*3 OBJECTFIELDEVALREF Set to YES to specify that the ObjectField should be evaluated in the
reference state of the contingency analysis tool. Added in Simulator
Version 19, December 18, 2015 patch (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.26. ADDFIXSHUNTCONTINGENCYELEMENT
Add FixshuntContingencyElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDFIXSHUNTCONTINGENCYELEMENT IBUS SHNTID CTGNAME ACTION ACTVALUE
ACTMODIF CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY
Python command syntax:
ierr = addfixshuntcontingencyelement(ibus, shntid, ctgname, action,
actvalue, actmodif, critname, critstat, persistent, comment, timedelay)
Fortran command syntax:
CALL ADDFIXSHUNTCONTINGENCYELEMENT_NV (IBUS_I, SHNTID, CTGNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
CALL ADDFIXSHUNTCONTINGENCYELEMENT_AR (IBUS_C, SHNTID, CTGNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
CALL ADDFIXSHUNTCONTINGENCYELEMENT_AV (IBUS_C, SHNTID, CTGNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
CALL ADDFIXSHUNTCONTINGENCYELEMENT_NR (IBUS_I, SHNTID, CTGNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 SHNTID
A string describing the network element fix shunt id. (Key) (input; no
default allowed).
Character*160 CTGNAME
Name of the contingency (or TSContingency) to which this element
belongs. (input; no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.27. ADDFIXSHUNTREMEDIALACTIONELEMENT
Add FixshuntRemedialActionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDFIXSHUNTREMEDIALACTIONELEMENT IBUS SHNTID RACTNAME ACTION ACTVALUE
ACTMODIF CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY INCLUSIONFILTER
ARMINGCRIT ARMINGSTAT
Python command syntax:
ierr = addfixshuntremedialactionelement(ibus, shntid, ractname, action,
actvalue, actmodif, critname, critstat, persistent, comment, timedelay,
inclusionfilter, armingcrit, armingstat)
Fortran command syntax:
CALL ADDFIXSHUNTREMEDIALACTIONELEMENT_NV (IBUS_I, SHNTID, RACTNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDFIXSHUNTREMEDIALACTIONELEMENT_AR (IBUS_C, SHNTID, RACTNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDFIXSHUNTREMEDIALACTIONELEMENT_AV (IBUS_C, SHNTID, RACTNAME,
ACTION, ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDFIXSHUNTREMEDIALACTIONELEMENT_NR (IBUS_I, SHNTID, RACTNAME,
ACTION, ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT,
TIMEDELAY, INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 SHNTID
A string describing the network element fix shunt id. (Key) (input; no
default allowed).
Character*160 RACTNAME
Name of the remedial action to which this element belongs. (input;
no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Character*160 INCLUSIONFILTER
Name of a filter or device filter (See Section 3 or 3.3) that gets ap-
plied to each contingency. If the contingency meets the Inclusion fil-
ter defined, that contingency will include this element. Otherwise,
the remedial action element will be ignored. A description of the for-
mat of this string is in Section 3.4. (input; blank by default).
Character*160 ARMINGCRIT
If specified, this is the name of either a ModelCondition or a Mod-
elFilter that determines the situation under which the action will be
armed. If not specified, the action is considered to be armed. The
specified condition is evaluated in the contingency reference case.
For a RemedialActionElement to be armed, its RemedialAction must
also be armed. (input; blank by default).
Character*6 ARMINGSTAT
Set to either Always, Never, or Check. Default value used when none
specified is Check. Always -> action is considered armed regardless
of the ArmingCriteria Never -> action is not armed Check -> action is
armed if ArmingCriteria is true or not specified (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.28. ADDGENCONDITIONELEMENT
Add GenConditionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDGENCONDITIONELEMENT IBUS MACHID CONDNAME CONDNUM OBJFIELD
COMPARELOGIC VALUE OTHERVALUE ABSOLUTE OBJECTFIELDEVALREF
Python command syntax:
ierr = addgenconditionelement(ibus, machid, condname, condnum, objfield,
comparelogic, value, othervalue, absolute, objectfieldevalref)
Fortran command syntax:
CALL ADDGENCONDITIONELEMENT_A (IBUS_C, MACHID, CONDNAME, CONDNUM,
OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF,
IERR)
CALL ADDGENCONDITIONELEMENT_N (IBUS_I, MACHID, CONDNAME, CONDNUM,
OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF,
IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 MACHID
A string describing the network element machine id. (Key) (input; no
default allowed).
Character*160 CONDNAME
Unique name of the Condition. (input; no default allowed).
Integer CONDNUM
Number specifying the number of the condition. Omitting this value,
or specifying a value of zero will cause this to automatically add the
condition to the existing ModelCondition. Otherwise by specifying a
number you can edit existing conditions. (input; no default allowed).
Character*160 OBJFIELD
A field associated with the object to which this model condition ap-
plies. A list of fields is shown in Section 2.4. In addition to these
fields, you may also specify the string _UseAnotherFilter to signify
that this condition refers to another Filter. This will be important for
the creation of more complex nested filter definitions as described in
Section 3.2. (input; no default allowed).
Character*160 COMPARELOGIC
Logic to apply to the list of comparisons (AND, OR, NAND, NOR,X-
OR,OneTRUE). (input; no default allowed).
Character*160 VALUE
Value or Field or Expression. The entry specifies the value to which
the field is compared. This may be done in three ways Value : 1.459
or a String Field : start with the tag Field and then follow with a
string using the format as the ObjectField string Model Expression :
start with the tag Expression and then follow the name of the Model
Expression (input; no default allowed).
Character*160 OTHERVALUE
(input; no default allowed).
Character*3 ABSOLUTE
Set to YES to take the absolute value of the ObjectField begin com-
pared. (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*3 OBJECTFIELDEVALREF Set to YES to specify that the ObjectField should be evaluated in the
reference state of the contingency analysis tool. Added in Simulator
Version 19, December 18, 2015 patch (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.29. ADDGENCONTINGENCYELEMENT
Add GenContingencyElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDGENCONTINGENCYELEMENT IBUS MACHID CTGNAME ACTION ACTVALUE ACTMODIF
CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY
Python command syntax:
ierr = addgencontingencyelement(ibus, machid, ctgname, action, actvalue,
actmodif, critname, critstat, persistent, comment, timedelay)
Fortran command syntax:
CALL ADDGENCONTINGENCYELEMENT_NV (IBUS_I, MACHID, CTGNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
CALL ADDGENCONTINGENCYELEMENT_AR (IBUS_C, MACHID, CTGNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
CALL ADDGENCONTINGENCYELEMENT_AV (IBUS_C, MACHID, CTGNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
CALL ADDGENCONTINGENCYELEMENT_NR (IBUS_I, MACHID, CTGNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 MACHID
A string describing the network element machine id. (Key) (input; no
default allowed).
Character*160 CTGNAME
Name of the contingency (or TSContingency) to which this element
belongs. (input; no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.30. ADDGENREMEDIALACTIONELEMENT
Add GenRemedialActionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDGENREMEDIALACTIONELEMENT IBUS MACHID RACTNAME ACTION ACTVALUE
ACTMODIF CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY INCLUSIONFILTER
ARMINGCRIT ARMINGSTAT
Python command syntax:
ierr = addgenremedialactionelement(ibus, machid, ractname, action,
actvalue, actmodif, critname, critstat, persistent, comment, timedelay,
inclusionfilter, armingcrit, armingstat)
Fortran command syntax:
CALL ADDGENREMEDIALACTIONELEMENT_NV (IBUS_I, MACHID, RACTNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDGENREMEDIALACTIONELEMENT_AR (IBUS_C, MACHID, RACTNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDGENREMEDIALACTIONELEMENT_AV (IBUS_C, MACHID, RACTNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDGENREMEDIALACTIONELEMENT_NR (IBUS_I, MACHID, RACTNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 MACHID
A string describing the network element machine id. (Key) (input; no
default allowed).
Character*160 RACTNAME
Name of the remedial action to which this element belongs. (input;
no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Character*160 INCLUSIONFILTER
Name of a filter or device filter (See Section 3 or 3.3) that gets ap-
plied to each contingency. If the contingency meets the Inclusion fil-
ter defined, that contingency will include this element. Otherwise,
the remedial action element will be ignored. A description of the for-
mat of this string is in Section 3.4. (input; blank by default).
Character*160 ARMINGCRIT
If specified, this is the name of either a ModelCondition or a Mod-
elFilter that determines the situation under which the action will be
armed. If not specified, the action is considered to be armed. The
specified condition is evaluated in the contingency reference case.
For a RemedialActionElement to be armed, its RemedialAction must
also be armed. (input; blank by default).
Character*6 ARMINGSTAT
Set to either Always, Never, or Check. Default value used when none
specified is Check. Always -> action is considered armed regardless
of the ArmingCriteria Never -> action is not armed Check -> action is
armed if ArmingCriteria is true or not specified (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.31. ADDLOADCONDITIONELEMENT
Add LoadConditionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDLOADCONDITIONELEMENT IBUS LOADID CONDNAME CONDNUM OBJFIELD
COMPARELOGIC VALUE OTHERVALUE ABSOLUTE OBJECTFIELDEVALREF
Python command syntax:
ierr = addloadconditionelement(ibus, loadid, condname, condnum, objfield,
comparelogic, value, othervalue, absolute, objectfieldevalref)
Fortran command syntax:
CALL ADDLOADCONDITIONELEMENT_A (IBUS_C, LOADID, CONDNAME, CONDNUM,
OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF,
IERR)
CALL ADDLOADCONDITIONELEMENT_N (IBUS_I, LOADID, CONDNAME, CONDNUM,
OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF,
IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 LOADID
A string describing the network element load id. (Key) (input; no de-
fault allowed).
Character*160 CONDNAME
Unique name of the Condition. (input; no default allowed).
Integer CONDNUM
Number specifying the number of the condition. Omitting this value,
or specifying a value of zero will cause this to automatically add the
condition to the existing ModelCondition. Otherwise by specifying a
number you can edit existing conditions. (input; no default allowed).
Character*160 OBJFIELD
A field associated with the object to which this model condition ap-
plies. A list of fields is shown in Section 2.4. In addition to these
fields, you may also specify the string _UseAnotherFilter to signify
that this condition refers to another Filter. This will be important for
the creation of more complex nested filter definitions as described in
Section 3.2. (input; no default allowed).
Character*160 COMPARELOGIC
Logic to apply to the list of comparisons (AND, OR, NAND, NOR,X-
OR,OneTRUE). (input; no default allowed).
Character*160 VALUE
Value or Field or Expression. The entry specifies the value to which
the field is compared. This may be done in three ways Value : 1.459
or a String Field : start with the tag Field and then follow with a
string using the format as the ObjectField string Model Expression :
start with the tag Expression and then follow the name of the Model
Expression (input; no default allowed).
Character*160 OTHERVALUE
(input; no default allowed).
Character*3 ABSOLUTE
Set to YES to take the absolute value of the ObjectField begin com-
pared. (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*3 OBJECTFIELDEVALREF Set to YES to specify that the ObjectField should be evaluated in the
reference state of the contingency analysis tool. Added in Simulator
Version 19, December 18, 2015 patch (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.32. ADDLOADCONTINGENCYELEMENT
Add LoadContingencyElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDLOADCONTINGENCYELEMENT IBUS LOADID CTGNAME ACTION ACTVALUE ACTMODIF
CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY
Python command syntax:
ierr = addloadcontingencyelement(ibus, loadid, ctgname, action, actvalue,
actmodif, critname, critstat, persistent, comment, timedelay)
Fortran command syntax:
CALL ADDLOADCONTINGENCYELEMENT_NV (IBUS_I, LOADID, CTGNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
CALL ADDLOADCONTINGENCYELEMENT_AR (IBUS_C, LOADID, CTGNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
CALL ADDLOADCONTINGENCYELEMENT_AV (IBUS_C, LOADID, CTGNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
CALL ADDLOADCONTINGENCYELEMENT_NR (IBUS_I, LOADID, CTGNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 LOADID
A string describing the network element load id. (Key) (input; no de-
fault allowed).
Character*160 CTGNAME
Name of the contingency (or TSContingency) to which this element
belongs. (input; no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.33. ADDLOADREMEDIALACTIONELEMENT
Add LoadRemedialActionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDLOADREMEDIALACTIONELEMENT IBUS LOADID RACTNAME ACTION ACTVALUE
ACTMODIF CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY INCLUSIONFILTER
ARMINGCRIT ARMINGSTAT
Python command syntax:
ierr = addloadremedialactionelement(ibus, loadid, ractname, action,
actvalue, actmodif, critname, critstat, persistent, comment, timedelay,
inclusionfilter, armingcrit, armingstat)
Fortran command syntax:
CALL ADDLOADREMEDIALACTIONELEMENT_NV (IBUS_I, LOADID, RACTNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDLOADREMEDIALACTIONELEMENT_AR (IBUS_C, LOADID, RACTNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDLOADREMEDIALACTIONELEMENT_AV (IBUS_C, LOADID, RACTNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDLOADREMEDIALACTIONELEMENT_NR (IBUS_I, LOADID, RACTNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
Where:
Integer or Character*18 IBUS
A union type describing the network element IBUS value. IBUS_I
refers to Integer, IBUS_C refers to Character value in the Fortran syn-
tax. (Key) (input; no default allowed).
Character*160 LOADID
A string describing the network element load id. (Key) (input; no de-
fault allowed).
Character*160 RACTNAME
Name of the remedial action to which this element belongs. (input;
no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Character*160 INCLUSIONFILTER
Name of a filter or device filter (See Section 3 or 3.3) that gets ap-
plied to each contingency. If the contingency meets the Inclusion fil-
ter defined, that contingency will include this element. Otherwise,
the remedial action element will be ignored. A description of the for-
mat of this string is in Section 3.4. (input; blank by default).
Character*160 ARMINGCRIT
If specified, this is the name of either a ModelCondition or a Mod-
elFilter that determines the situation under which the action will be
armed. If not specified, the action is considered to be armed. The
specified condition is evaluated in the contingency reference case.
For a RemedialActionElement to be armed, its RemedialAction must
also be armed. (input; blank by default).
Character*6 ARMINGSTAT
Set to either Always, Never, or Check. Default value used when none
specified is Check. Always -> action is considered armed regardless
of the ArmingCriteria Never -> action is not armed Check -> action is
armed if ArmingCriteria is true or not specified (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.34. ADDNESTEDCONDITION
Add NestedCondition to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDNESTEDCONDITION CONDNAME PARENT
Python command syntax:
ierr = addnestedcondition(condname, parent)
Fortran command syntax:
CALL ADDNESTEDCONDITION(CONDNAME, PARENT, IERR)
Where:
Character*160 CONDNAME
Unique name of the Condition. (input; no default allowed).
Character*160 PARENT
(input; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.35. ADDPYTHONCONDITIONELEMENT
Add PythonConditionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDPYTHONCONDITIONELEMENT PATH MODULENAME FUNCNAME CONDNAME CONDNUM
OBJFIELD COMPARELOGIC VALUE OTHERVALUE ABSOLUTE OBJECTFIELDEVALREF
Python command syntax:
ierr = addpythonconditionelement(path, modulename, funcname, condname,
condnum, objfield, comparelogic, value, othervalue, absolute,
objectfieldevalref)
Fortran command syntax:
CALL ADDPYTHONCONDITIONELEMENT(PATH, MODULENAME, FUNCNAME, CONDNAME,
CONDNUM, OBJFIELD, COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE,
OBJECTFIELDEVALREF, IERR)
Where:
Character*160 PATH
Path of the module (input; blank by default).
Character*160 MODULENAME
Module Name of the element (input; no default allowed).
Character*160 FUNCNAME
Function Name of the element (input; no default allowed).
Character*160 CONDNAME
Unique name of the Condition. (input; no default allowed).
Integer CONDNUM
Number specifying the number of the condition. Omitting this value,
or specifying a value of zero will cause this to automatically add the
condition to the existing ModelCondition. Otherwise by specifying a
number you can edit existing conditions. (input; no default allowed).
Character*160 OBJFIELD
A field associated with the object to which this model condition ap-
plies. A list of fields is shown in Section 2.4. In addition to these
fields, you may also specify the string _UseAnotherFilter to signify
that this condition refers to another Filter. This will be important for
the creation of more complex nested filter definitions as described in
Section 3.2. (input; no default allowed).
Character*160 COMPARELOGIC
Logic to apply to the list of comparisons (AND, OR, NAND, NOR,X-
OR,OneTRUE). (input; no default allowed).
Character*160 VALUE
Value or Field or Expression. The entry specifies the value to which
the field is compared. This may be done in three ways Value : 1.459
or a String Field : start with the tag Field and then follow with a
string using the format as the ObjectField string Model Expression :
start with the tag Expression and then follow the name of the Model
Expression (input; no default allowed).
Character*160 OTHERVALUE
(input; no default allowed).
Character*3 ABSOLUTE
Set to YES to take the absolute value of the ObjectField begin com-
pared. (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*3 OBJECTFIELDEVALREF Set to YES to specify that the ObjectField should be evaluated in the
reference state of the contingency analysis tool. Added in Simulator
Version 19, December 18, 2015 patch (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.36. ADDPYTHONCONTINGENCYELEMENT
Add PythonContingencyElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDPYTHONCONTINGENCYELEMENT PATH MODULENAME FUNCNAME CTGNAME CRITNAME
CRITSTAT PERSISTENT COMMENT TIMEDELAY
Python command syntax:
ierr = addpythoncontingencyelement(path, modulename, funcname, ctgname,
critname, critstat, persistent, comment, timedelay)
Fortran command syntax:
CALL ADDPYTHONCONTINGENCYELEMENT(PATH, MODULENAME, FUNCNAME, CTGNAME,
CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY, IERR)
Where:
Character*160 PATH
Path of the module (input; blank by default).
Character*160 MODULENAME
Module Name of the element (input; no default allowed).
Character*160 FUNCNAME
Function Name of the element (input; no default allowed).
Character*160 CTGNAME
Name of the contingency (or TSContingency) to which this element
belongs. (input; no default allowed).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.37. ADDPYTHONREMEDIALACTIONELEMENT
Add PythonRemedialActionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDPYTHONREMEDIALACTIONELEMENT PATH MODULENAME FUNCNAME RACTNAME
CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY INCLUSIONFILTER ARMINGCRIT
ARMINGSTAT
Python command syntax:
ierr = addpythonremedialactionelement(path, modulename, funcname,
ractname, critname, critstat, persistent, comment, timedelay,
inclusionfilter, armingcrit, armingstat)
Fortran command syntax:
CALL ADDPYTHONREMEDIALACTIONELEMENT(PATH, MODULENAME, FUNCNAME, RACTNAME,
CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY, INCLUSIONFILTER,
ARMINGCRIT, ARMINGSTAT, IERR)
Where:
Character*160 PATH
Path of the module (input; blank by default).
Character*160 MODULENAME
Module Name of the element (input; no default allowed).
Character*160 FUNCNAME
Function Name of the element (input; no default allowed).
Character*160 RACTNAME
Name of the remedial action to which this element belongs. (input;
no default allowed).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Character*160 INCLUSIONFILTER
Name of a filter or device filter (See Section 3 or 3.3) that gets ap-
plied to each contingency. If the contingency meets the Inclusion fil-
ter defined, that contingency will include this element. Otherwise,
the remedial action element will be ignored. A description of the for-
mat of this string is in Section 3.4. (input; blank by default).
Character*160 ARMINGCRIT
If specified, this is the name of either a ModelCondition or a Mod-
elFilter that determines the situation under which the action will be
armed. If not specified, the action is considered to be armed. The
specified condition is evaluated in the contingency reference case.
For a RemedialActionElement to be armed, its RemedialAction must
also be armed. (input; blank by default).
Character*6 ARMINGSTAT
Set to either Always, Never, or Check. Default value used when none
specified is Check. Always -> action is considered armed regardless
of the ArmingCriteria Never -> action is not armed Check -> action is
armed if ArmingCriteria is true or not specified (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.38. ADDREMEDIALACTION
Add RemedialAction to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDREMEDIALACTION RACTNAME SKIP MEMO ARMINGCRIT ARMINGSTAT
Python command syntax:
ierr = addremedialaction(ractname, skip, memo, armingcrit, armingstat)
Fortran command syntax:
CALL ADDREMEDIALACTION(RACTNAME, SKIP, MEMO, ARMINGCRIT, ARMINGSTAT, IERR)
Where:
Character*160 RACTNAME
Unique name of the remedial action (input; no default allowed).
Character*3 SKIP
Set to "YES" and a remedial action processor will ignore this remedial
action. (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 MEMO
A comment field. (input; blank by default).
Character*160 ARMINGCRIT
If specified, this is the name of either a ModelCondition or a Mod-
elFilter that determines the situation under which the action will be
armed. If not specified, the action is considered to be armed. The
specified condition is evaluated in the contingency reference case.
For a RemedialActionElement to be armed, its RemedialAction must
also be armed. (input; blank by default).
Character*6 ARMINGSTAT
Set to either Always, Never, or Check. Default value used when none
specified is Check. Always -> action is considered armed regardless
of the ArmingCriteria Never -> action is not armed Check -> action is
armed if ArmingCriteria is true or not specified (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.39. ADDREMEDIALACTIONELEMENT
Add RemedialActionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDREMEDIALACTIONELEMENT ELMTTYPE ELMTKEY RACTNAME ACTION ACTVALUE
ACTMODIF CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY INCLUSIONFILTER
ARMINGCRIT ARMINGSTAT
Python command syntax:
ierr = addremedialactionelement(elmttype, elmtkey, ractname, action,
actvalue, actmodif, critname, critstat, persistent, comment, timedelay,
inclusionfilter, armingcrit, armingstat)
Fortran command syntax:
CALL ADDREMEDIALACTIONELEMENT_V (ELMTTYPE, ELMTKEY, RACTNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDREMEDIALACTIONELEMENT_R (ELMTTYPE, ELMTKEY, RACTNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
Where:
Character*160 ELMTTYPE
Type of the Contingency Element (input; no default allowed).
Character*160 ELMTKEY
Object field of the Contingency Element. For Python, enter parame-
ters as modulename, funcname and path respectively. (input; no de-
fault allowed).
Character*160 RACTNAME
Name of the remedial action to which this element belongs. (input;
no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Character*160 INCLUSIONFILTER
Name of a filter or device filter (See Section 3 or 3.3) that gets ap-
plied to each contingency. If the contingency meets the Inclusion fil-
ter defined, that contingency will include this element. Otherwise,
the remedial action element will be ignored. A description of the for-
mat of this string is in Section 3.4. (input; blank by default).
Character*160 ARMINGCRIT
If specified, this is the name of either a ModelCondition or a Mod-
elFilter that determines the situation under which the action will be
armed. If not specified, the action is considered to be armed. The
specified condition is evaluated in the contingency reference case.
For a RemedialActionElement to be armed, its RemedialAction must
also be armed. (input; blank by default).
Character*6 ARMINGSTAT
Set to either Always, Never, or Check. Default value used when none
specified is Check. Always -> action is considered armed regardless
of the ArmingCriteria Never -> action is not armed Check -> action is
armed if ArmingCriteria is true or not specified (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.40. ADDSUBCONDITIONELEMENT
Add SubConditionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDSUBCONDITIONELEMENT SUBID CONDNAME CONDNUM OBJFIELD COMPARELOGIC
VALUE OTHERVALUE ABSOLUTE OBJECTFIELDEVALREF
Python command syntax:
ierr = addsubconditionelement(subid, condname, condnum, objfield,
comparelogic, value, othervalue, absolute, objectfieldevalref)
Fortran command syntax:
CALL ADDSUBCONDITIONELEMENT(SUBID, CONDNAME, CONDNUM, OBJFIELD,
COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF, IERR)
Where:
Character*160 SUBID
A string describing the network element substation id. (Key) (input;
no default allowed).
Character*160 CONDNAME
Unique name of the Condition. (input; no default allowed).
Integer CONDNUM
Number specifying the number of the condition. Omitting this value,
or specifying a value of zero will cause this to automatically add the
condition to the existing ModelCondition. Otherwise by specifying a
number you can edit existing conditions. (input; no default allowed).
Character*160 OBJFIELD
A field associated with the object to which this model condition ap-
plies. A list of fields is shown in Section 2.4. In addition to these
fields, you may also specify the string _UseAnotherFilter to signify
that this condition refers to another Filter. This will be important for
the creation of more complex nested filter definitions as described in
Section 3.2. (input; no default allowed).
Character*160 COMPARELOGIC
Logic to apply to the list of comparisons (AND, OR, NAND, NOR,X-
OR,OneTRUE). (input; no default allowed).
Character*160 VALUE
Value or Field or Expression. The entry specifies the value to which
the field is compared. This may be done in three ways Value : 1.459
or a String Field : start with the tag Field and then follow with a
string using the format as the ObjectField string Model Expression :
start with the tag Expression and then follow the name of the Model
Expression (input; no default allowed).
Character*160 OTHERVALUE
(input; no default allowed).
Character*3 ABSOLUTE
Set to YES to take the absolute value of the ObjectField begin com-
pared. (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*3 OBJECTFIELDEVALREF Set to YES to specify that the ObjectField should be evaluated in the
reference state of the contingency analysis tool. Added in Simulator
Version 19, December 18, 2015 patch (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.41. ADDSUBCONTINGENCYELEMENT
Add SubContingencyElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDSUBCONTINGENCYELEMENT SUBID CTGNAME ACTION ACTVALUE ACTMODIF
CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY
Python command syntax:
ierr = addsubcontingencyelement(subid, ctgname, action, actvalue,
actmodif, critname, critstat, persistent, comment, timedelay)
Fortran command syntax:
CALL ADDSUBCONTINGENCYELEMENT_V (SUBID, CTGNAME, ACTION, ACTVALUE_C,
ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY, IERR)
CALL ADDSUBCONTINGENCYELEMENT_R (SUBID, CTGNAME, ACTION, ACTVALUE_R,
ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY, IERR)
Where:
Character*160 SUBID
A string describing the network element substation id. (Key) (input;
no default allowed).
Character*160 CTGNAME
Name of the contingency (or TSContingency) to which this element
belongs. (input; no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.42. ADDSUBREMEDIALACTIONELEMENT
Add SubRemedialActionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDSUBREMEDIALACTIONELEMENT SUBID RACTNAME ACTION ACTVALUE ACTMODIF
CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY INCLUSIONFILTER ARMINGCRIT
ARMINGSTAT
Python command syntax:
ierr = addsubremedialactionelement(subid, ractname, action, actvalue,
actmodif, critname, critstat, persistent, comment, timedelay,
inclusionfilter, armingcrit, armingstat)
Fortran command syntax:
CALL ADDSUBREMEDIALACTIONELEMENT_V (SUBID, RACTNAME, ACTION, ACTVALUE_C,
ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDSUBREMEDIALACTIONELEMENT_R (SUBID, RACTNAME, ACTION, ACTVALUE_R,
ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
Where:
Character*160 SUBID
A string describing the network element substation id. (Key) (input;
no default allowed).
Character*160 RACTNAME
Name of the remedial action to which this element belongs. (input;
no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Character*160 INCLUSIONFILTER
Name of a filter or device filter (See Section 3 or 3.3) that gets ap-
plied to each contingency. If the contingency meets the Inclusion fil-
ter defined, that contingency will include this element. Otherwise,
the remedial action element will be ignored. A description of the for-
mat of this string is in Section 3.4. (input; blank by default).
Character*160 ARMINGCRIT
If specified, this is the name of either a ModelCondition or a Mod-
elFilter that determines the situation under which the action will be
armed. If not specified, the action is considered to be armed. The
specified condition is evaluated in the contingency reference case.
For a RemedialActionElement to be armed, its RemedialAction must
also be armed. (input; blank by default).
Character*6 ARMINGSTAT
Set to either Always, Never, or Check. Default value used when none
specified is Check. Always -> action is considered armed regardless
of the ArmingCriteria Never -> action is not armed Check -> action is
armed if ArmingCriteria is true or not specified (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.43. ADDVSCDCCONDITIONELEMENT
Add VscdcConditionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDVSCDCCONDITIONELEMENT DCNAME CONDNAME CONDNUM OBJFIELD COMPARELOGIC
VALUE OTHERVALUE ABSOLUTE OBJECTFIELDEVALREF
Python command syntax:
ierr = addvscdcconditionelement(dcname, condname, condnum, objfield,
comparelogic, value, othervalue, absolute, objectfieldevalref)
Fortran command syntax:
CALL ADDVSCDCCONDITIONELEMENT(DCNAME, CONDNAME, CONDNUM, OBJFIELD,
COMPARELOGIC, VALUE, OTHERVALUE, ABSOLUTE, OBJECTFIELDEVALREF, IERR)
Where:
Character*160 DCNAME
A string describing the network element dc name. (Key) (input; no
default allowed).
Character*160 CONDNAME
Unique name of the Condition. (input; no default allowed).
Integer CONDNUM
Number specifying the number of the condition. Omitting this value,
or specifying a value of zero will cause this to automatically add the
condition to the existing ModelCondition. Otherwise by specifying a
number you can edit existing conditions. (input; no default allowed).
Character*160 OBJFIELD
A field associated with the object to which this model condition ap-
plies. A list of fields is shown in Section 2.4. In addition to these
fields, you may also specify the string _UseAnotherFilter to signify
that this condition refers to another Filter. This will be important for
the creation of more complex nested filter definitions as described in
Section 3.2. (input; no default allowed).
Character*160 COMPARELOGIC
Logic to apply to the list of comparisons (AND, OR, NAND, NOR,X-
OR,OneTRUE). (input; no default allowed).
Character*160 VALUE
Value or Field or Expression. The entry specifies the value to which
the field is compared. This may be done in three ways Value : 1.459
or a String Field : start with the tag Field and then follow with a
string using the format as the ObjectField string Model Expression :
start with the tag Expression and then follow the name of the Model
Expression (input; no default allowed).
Character*160 OTHERVALUE
(input; no default allowed).
Character*3 ABSOLUTE
Set to YES to take the absolute value of the ObjectField begin com-
pared. (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*3 OBJECTFIELDEVALREF Set to YES to specify that the ObjectField should be evaluated in the
reference state of the contingency analysis tool. Added in Simulator
Version 19, December 18, 2015 patch (input; NO).
''
YES (3 characters).
''
NO (2 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.44. ADDVSCDCCONTINGENCYELEMENT
Add VscdcContingencyElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDVSCDCCONTINGENCYELEMENT DCNAME CTGNAME ACTION ACTVALUE ACTMODIF
CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY
Python command syntax:
ierr = addvscdccontingencyelement(dcname, ctgname, action, actvalue,
actmodif, critname, critstat, persistent, comment, timedelay)
Fortran command syntax:
CALL ADDVSCDCCONTINGENCYELEMENT_V (DCNAME, CTGNAME, ACTION, ACTVALUE_C,
ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY, IERR)
CALL ADDVSCDCCONTINGENCYELEMENT_R (DCNAME, CTGNAME, ACTION, ACTVALUE_R,
ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY, IERR)
Where:
Character*160 DCNAME
A string describing the network element dc name. (Key) (input; no
default allowed).
Character*160 CTGNAME
Name of the contingency (or TSContingency) to which this element
belongs. (input; no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.45. ADDVSCDCREMEDIALACTIONELEMENT
Add VscdcRemedialActionElement to RAS memory model
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_ADDVSCDCREMEDIALACTIONELEMENT DCNAME RACTNAME ACTION ACTVALUE ACTMODIF
CRITNAME CRITSTAT PERSISTENT COMMENT TIMEDELAY INCLUSIONFILTER ARMINGCRIT
ARMINGSTAT
Python command syntax:
ierr = addvscdcremedialactionelement(dcname, ractname, action,
actvalue, actmodif, critname, critstat, persistent, comment, timedelay,
inclusionfilter, armingcrit, armingstat)
Fortran command syntax:
CALL ADDVSCDCREMEDIALACTIONELEMENT_V (DCNAME, RACTNAME, ACTION,
ACTVALUE_C, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
CALL ADDVSCDCREMEDIALACTIONELEMENT_R (DCNAME, RACTNAME, ACTION,
ACTVALUE_R, ACTMODIF, CRITNAME, CRITSTAT, PERSISTENT, COMMENT, TIMEDELAY,
INCLUSIONFILTER, ARMINGCRIT, ARMINGSTAT, IERR)
Where:
Character*160 DCNAME
A string describing the network element dc name. (Key) (input; no
default allowed).
Character*160 RACTNAME
Name of the remedial action to which this element belongs. (input;
no default allowed).
Character*5 ACTION
A string describing this action. (input; no default allowed).
Real or Character*160 ACTVALUE
Value of the Action. ACTVALUE_R refers to Real, ACTVALUE_C refers
to Character value in the Fortran syntax (input; blank by default).
Character*160 ACTMODIF
Modifier field of the Action (input; blank by default).
Character*160 CRITNAME
Name of either a ModelCondition or a ModelFilter that determines
the situation under which the action will actually be implemented.
The point at which this model criteria is evaluated will depend on the
CriteriaStatus as well as whether this contingency is used for Power
Flow Contingencies or Transient Stability Contingencies. (input; blank
by default).
Character*13 CRITSTAT
Set to either Always, Never, Check, TopologyCheck ,PostCheck, or So-
lutionFail. Default value used when none specified is Check. Details
are explained in Section 5.15.2. For Transient Stability Elements, the
choices are either Always, Never, or CHECK (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
''
TopologyCheck (13 characters).
''
PostCheck (9 characters).
''
SolutionFail (12 characters).
Character*3 PERSISTENT
This field is only defined for the Power Flow Contingency Elements. A
YES or NO field. Any action that has Persistent set to YES and also has
the CriteriaStatus field set to SOLUTIONFAIL, POSTCHECK or TOPOLO-
GYCHECK will be applied in the appropriate section of the overall con-
tingency process any time that its Criteria is met. An exception to this
is that a SOLUTIONFAIL element will only remain persistent up until
a solution is successfully achieved. Once a solution is achieved then
the SOLUTIONFAIL elements that had been applied will no longer be
evaluated. This is done to ensure the SOLUTIONFAIL loop is not en-
tered repeatedly. Default value used when none specified is NO. (in-
put; NO).
''
YES (3 characters).
''
NO (2 characters).
Character*160 COMMENT
Text field that can be used to provide comments attached to the ele-
ment Default value used when none specified is empty string. (input;
blank by default).
Real TIMEDELAY
This field is only defined for the Power Flow Contingency Elements.
Time delay to wait before the defined Action takes place specified in
a real number in seconds (see note below when using a ModelFilter).
This is NOT an absolute time at which an action occurs, but serves as
a relative ordering for the implementation of actions. Actions with
the smallest time delay will be applied first during the TOPOLOGY-
CHECK and POSTCHECK solution steps. (input; 0.0).
Character*160 INCLUSIONFILTER
Name of a filter or device filter (See Section 3 or 3.3) that gets ap-
plied to each contingency. If the contingency meets the Inclusion fil-
ter defined, that contingency will include this element. Otherwise,
the remedial action element will be ignored. A description of the for-
mat of this string is in Section 3.4. (input; blank by default).
Character*160 ARMINGCRIT
If specified, this is the name of either a ModelCondition or a Mod-
elFilter that determines the situation under which the action will be
armed. If not specified, the action is considered to be armed. The
specified condition is evaluated in the contingency reference case.
For a RemedialActionElement to be armed, its RemedialAction must
also be armed. (input; blank by default).
Character*6 ARMINGSTAT
Set to either Always, Never, or Check. Default value used when none
specified is Check. Always -> action is considered armed regardless
of the ArmingCriteria Never -> action is not armed Check -> action is
armed if ArmingCriteria is true or not specified (input; Check).
''
Always (6 characters).
''
Never (5 characters).
''
Check (5 characters).
Integer IERR
error code (output).
IERR = 0
No error occurred
IERR = 4
Req are not met
19.46. APPEND_RAS
Use this API to read a Contingency Definition and Remedial Actions auxiliary file, adding to definitions in
memory, if present.
This API routine was first introduced in release 34.6.0.
Batch command syntax:
BAT_APPEND_RAS IFILE
Python command syntax:
ierr = append_ras(ifile)
Fortran command syntax:
CALL APPEND_RAS(IFILE,IERR)
Where:
character*260 IFILE
Contingency Definition and Remedial Actions auxiliary file (input; no
default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 2
error opening IFILE
IERR = 3
error closing IFILE
IERR = 4
prerequisite requirements for API are not met
19.47. READ_RAS
Use this API to read a Contingency Definition and Remedial Actions auxiliary file into memory.
This API routine was first introduced in release 34.6.0.
Batch command syntax:
BAT_READ_RAS IFILE
Python command syntax:
ierr = read_ras(ifile)
Fortran command syntax:
CALL READ_RAS(IFILE,IERR)
Where:
character*260 IFILE
Contingency Definition and Remedial Actions auxiliary file (input; no
default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 2
error opening IFILE
IERR = 3
error closing IFILE
IERR = 4
prerequisite requirements for API are not met
19.48. VALIDATE_RAS
Use this API to validate Contingency and Remedial Actions definitions in memory.
This API routine was first introduced in release 34.6.0.
Batch command syntax:
BAT_VALIDATE_RAS
Python command syntax:
ierr = validate_ras()
Fortran command syntax:
CALL VALIDATE_RAS(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
Contingency and Remedial Actions definitions
not in memory
IERR = 4
prerequisite requirements for API are not met
19.49. WRITE_RAS
Use this API to write a Contingency Definition and Remedial Actions auxiliary file from memory.
This API routine was first introduced in release 34.6.0.
Batch command syntax:
BAT_WRITE_RAS IFILE OPTION(1)..OPTION(8)
Python command syntax:
ierr = write_ras(ifile,options)
Fortran command syntax:
CALL WRITE_RAS(IFILE,OPTIONS,IERR)
Where:
character*260 IFILE
Contingency Definition and Remedial Actions auxiliary file (input; no
default allowed).
Integer OPTIONS (8)
array of 8 elements specifying (input).
OPTIONS(1)
write records with bad ID fields (alias is In-
cludeBadId) (0 by default)
OPTIONS(1) = 0
do not write records with bad ID fields
OPTIONS(1) = 1
write records with bad ID fields
OPTIONS(2)
write internal contents of fields with bad da-
ta (alias is IncludeBadData) (0 by default)
OPTIONS(2) = 0
do not write fields with bad data
OPTIONS(2) = 1
write all fields with data input, even if values
are invalid
OPTIONS(3)
write all defined fields (alias is includeAll-
Fields) (0 by default)
OPTIONS(3) = 0
write fields only if at least on record had data
for that field
OPTIONS(3) = 1
write all fields, including fields defined for
RAS analysis for which no data was entered
on any record
OPTIONS(3) = 3
label
OPTIONS(4)
(future use) write bus numbers or names
(alias is busOutput) (0 by default)
OPTIONS(4) = 0
bus number
OPTIONS(4) = 1
bus name
OPTIONS(4) = 2
bus name and kV
OPTIONS(4) = 3
label
OPTIONS(5)
future use (0 by default)
OPTIONS(6)
future use (0 by default)
OPTIONS(7)
future use (0 by default)
OPTIONS(8)
future use (0 by default)
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
Contingency and Remedial Actions definitions
not in memory
IERR = 2
error opening IFILE
IERR = 3
error closing IFILE
IERR = 4
prerequisite requirements for API are not met
Chapter 20
Non-Engineering
This chapter defines API routines that provide functions not associated with PSS®E data, analysis, or graphics
capabilities.
Most of these routines do not record themselves when called with recording enabled. Those that have a
batch format documented can record themselves.
20.1. ALERT
Use this API to send output to the alert device.
Note: A Fortran program that calls ALERTS must also include a USE statement for KEYPTI.
This API routine was first introduced in release 30.0.0.
Python command syntax:
alert(string)
Fortran command syntax:
CALL ALERTS(STRING)
CALL ALERTS(STRING-ARRAY)
Where:
Character*220 STRING
string to be written (input).
Character*220 STRING-ARRAY
array of strings to be written
20.2. APPENDRECORDING
Start recording program operation at end of specified file.
This API routine was first introduced in release 35.4.0.
Python command syntax:
ierr = appendrecording(iopt,string)
Fortran command syntax:
CALL APPENDRECORDING(IOPT, STRING, IERR)
Where:
Integer IOPT
type of format to be recorded (input).
IOPT = 0
record in batch (BAT_*) format.
IOPT = 1
record in python format.
Character*260 STRING
filename (input).
Integer IERR
error code (output).
IERR = 0
no error occurred.
IERR = 2
unable to open file.
20.3. BEGINREPORT
This API routine is obsolete. It has been replaced by the API routine  beginreport_2 .
Use this API to create a new report tab in the GUI.
This API routine was first introduced in release 30.2.0.
Python command syntax:
beginreport()
Fortran command syntax:
CALL RPTBEGUSER()
20.4. BEGINREPORT_2
Use this API to create a new report tab in the GUI with name as specified.
This API routine was first introduced in release 36.0.0.
Python command syntax:
beginreport_2(rptnam)
Fortran command syntax:
CALL RPTBEG(RPTNAM)
Where:
Character RPTNAM
name of the report (input; no default allowed).
20.5. CLEARALERTOUTPUT
Clear the Alerts/Warnings tab of the output bar in the GUI
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_CLEARALERTOUTPUT
Python command syntax:
clearalertoutput()
Fortran command syntax:
CALL CLEARALERTOUTPUT
20.6. CLEARPROGRESSOUTPUT
Clear the Progress tab of the output bar in the GUI
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_CLEARPROGRESSOUTPUT
Python command syntax:
clearprogressoutput()
Fortran command syntax:
CALL CLEARPROGRESSOUTPUT
20.7. FILEIN
Get input from file (Fortran unit number).
This API routine was first introduced in release 30.0.0.
Python command syntax:
ierr, string, flags = filein(lunit)
Where:
Integer LUNIT
Fortran logical unit number of the file (input).
Character*512 STRING
buffer read from file (output).
Integer ILEN
declared length (input).
Logical FLAGS
the first element of flags is set to true if an end-of-file is encountered;
the second element of flags is set to true if the file is closed after the
read attempt (output).
Integer IERR
error code (output).
IERR = 0
no error occurred.
20.8. GETBATDEFAULTS
Retrieve "no input" value for integers and reals.
This API routine was first introduced in release 30.0.0.
Python command syntax:
idef,rdef = getbatdefaults()
Fortran command syntax:
CALL GETBATDEFAULTS(IDEF, RDEF)
Where:
Integer IDEF
default integer value used in the batch command processor (output).
Real RDEF
default real value used in the batch command processor (output).
20.9. GETDEFAULTCHAR
Retrieve "no input" value for characters (i.e., strings) other than filenames. Specify this value to indicate
that "no input" is intended.
This API routine was first introduced in release 32.0.0.
Python command syntax:
cdef = getdefaultchar()
Fortran command syntax:
CALL GETDEFAULTCHAR(CDEF)
Where:
Character*1 CDEF
"no character value (output).
20.10. GETDEFAULTINT
Retrieve "no input" value for integers. Specify this value to indicate that "no input" is intended.
This API routine was first introduced in release 32.0.0.
Python command syntax:
idef = getdefaultint()
Fortran command syntax:
CALL GETDEFAULTINT(IDEF)
Where:
Integer IDEF
"no integer value (output).
20.11. GETDEFAULTREAL
Retrieve "no input" value for reals (floats). Specify this value to indicate that "no input" is intended.
This API routine was first introduced in release 32.0.0.
Python command syntax:
rdef = getdefaultreal()
Fortran command syntax:
CALL GETDEFAULTREAL(RDEF)
Where:
Real RDEF
"no real value (output).
20.12. GETLOADEDMODULES
Get list of all modules currently loaded.
This API routine was first introduced in release 32.0.1.
Python command syntax:
modules = getloadedmodules()
Where:
Character MODULES
list of loaded Python modules (output).
20.13. GETMODFUNCLIST
Get list of external callable methods given a module name. Module is imported in process.
This API routine was first introduced in release 32.0.0.
Python command syntax:
c = getmodfunclist(mod)
Where:
Character MOD
module name (input).
Character C
list of callable methods (output).
20.14. IOFLUSH
Force all files in PSSE to flush buffers to disk, if possible.
This API routine was first introduced in release 30.2.1.
Python command syntax:
ioflush()
Fortran command syntax:
CALL IOFLSH()
20.15. LAUNCH_PROGRAM
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_LAUNCH_PROGRAM PROGRAM NUMARGS ARGS(1)..ARGS(NUMARGS)
Python command syntax:
ierr = launch_program(program, numargs, args)
Fortran command syntax:
CALL LAUNCH_PROGRAM(PROGRAM, NUMARGS, ARGS, IERR)
Where:
Character*260 PROGRAM
name of program to launch (input; no default allowed).
Integer NUMARGS
number of argument strings to pass to launched program (input).
Character*260 ARGS (NUMARGS)
argument strings to pass to launched program (input).
Integer IERR
error code (output).
20.16. PAGEREPORT
Use this API to place a report separator on the active report tab of the GUI.
This API routine was first introduced in release 30.2.0.
Python command syntax:
pagereport()
Fortran command syntax:
CALL RPTPGBK()
20.17. PAUSERECORDING
Pause or resume recording program operation.
This API routine was first introduced in release 35.4.0.
Python command syntax:
ierr = pauserecording(iopt)
Fortran command syntax:
CALL PAUSERECORDING(IOPT, IERR)
Where:
Integer IOPT
type of format to be recorded (input).
IOPT = 0
resume recording.
IOPT = 1
pause recording.
Integer IERR
error code (output).
IERR = 0
no error occurred.
IERR = 2
not recording.
20.18. PROGRESS
Send output to progress device.
Note: A Fortran program that calls PROGRESS must also include a USE statement for KEYPTI.
This API routine was first introduced in release 30.0.0.
Python command syntax:
progress(string)
Fortran command syntax:
CALL PROGRESS(STRING)
Where:
Character*220 STRING
string to be written (input).
Character*220 STRING-ARRAY
array of strings to be written
20.19. PROMPT
Send output to prompt device. Prompts are stored until the next terminal input request. Up to 36 buffers of
up to 220 characters can be stored.
Note: A Fortran program that calls PROMPTS must also include a USE statement for KEYPTI.
This API routine was first introduced in release 30.0.0.
Python command syntax:
prompt(string)
Fortran command syntax:
CALL PROMPTS(STRING)
CALL PROMPTS(STRING-ARRAY)
Where:
Character*220 STRING
string to be written (input).
Character*220 STRING-ARRAY
array of strings to be written
20.20. PSSEINIT
Initialize PSSE.
This API routine was first introduced in release 30.0.0.
Python command syntax:
ierr = psseinit(buses)
Fortran command syntax:
CALL PSSEINIT(BUSES, IERR)
Where:
Integer BUSES
requested bus size; zero for default size level (input).
Integer IERR
error code (output).
20.21. PSSEVERSION
Get PSSE version information.
This API routine was first introduced in release 30.1.0.
Python command syntax:
name,major,minor,update,date,stat = psseversion()
Fortran command syntax:
CALL REVPSSE(NAME, MAJOR, MINOR, UPDATE, DATE, STAT)
Where:
Character*32 NAME
product name (output).
Integer MAJOR
major release number (output).
Integer MINOR
minor release number (output).
Integer UPDATE
update release number (output).
Character*30 DATE
release date (output).
Character*132 STAT
any special release information (output).
20.22. REFRESHGUI
Refresh the graphical user interface.
This API routine was first introduced in release 30.0.0.
Python command syntax:
refreshgui()
20.23. REPORT
Send output to report device.
Note: A Fortran program that calls REPORTS must also include a USE statement for KEYPTI.
This API routine was first introduced in release 30.0.0.
Python command syntax:
report(string)
Fortran command syntax:
CALL REPORTS(STRING)
Where:
Character*220 STRING
string to be written (input).
Character*220 STRING-ARRAY
array of strings to be written
20.24. RUNIPLANFILE
Execute an IPLAN program.
This API routine was first introduced in release 30.0.0.
Python command syntax:
runiplanfile(iplname)
Fortran command syntax:
CALL EXECRUN(IPLNAME)
Where:
Character*260 IPLNAME
the filename; the filename can be followed by arguments as part of a
single string, in which case the filename must be delimited (e.g. en-
closed in quotes). The -arg option can be specified this way as well.
(input).
20.25. RUNRSPNSFILE
Run a response file. Operates by replacing standard input with a file.
Then begin and continue reading from terminal until standard input is no longer redirected using PSSE
command line techniques (allowing interaction with IPLAN programs, for example).
Pass any results to Command Line Interface (CLI). The CLI can recognize batch commands and Line Mode
commands and direct them to the proper interpreters.
This API routine was first introduced in release 30.0.0.
Python command syntax:
runrspnsfile(rspname)
Where:
Character*260 RSPNAME
the filename; the filename can be followed by arguments as part of a
single string, in which case the filename must be delimited (e.g. en-
closed in quotes). (input).
20.26. SHOWLOADEDLIBRARIES
Display list of all libraries currently loaded.
This API routine was first introduced in release 34.5.0.
Python command syntax:
showloadedlibraries()
20.27. SHOWLOADEDMODULES
Display list of all modules currently loaded.
This API routine was first introduced in release 32.0.2.
Python command syntax:
showloadedmodules()
20.28. STARTRECORDING
Start recording program operation.
This API routine was first introduced in release 30.0.0.
Python command syntax:
ierr = startrecording(iopt,string)
Fortran command syntax:
CALL STARTRECORDING(IOPT, STRING, IERR)
Where:
Integer IOPT
type of format to be recorded (input).
IOPT = 0
record in batch (BAT_*) format.
IOPT = 1
record in python format.
Character*260 STRING
filename (input).
Integer IERR
error code (output).
IERR = 0
no error occurred.
IERR = 2
unable to open file.
20.29. STOPRECORDING
Stop recording program operation.
This API routine was first introduced in release 30.0.0.
Python command syntax:
ierr = stoprecording()
Fortran command syntax:
CALL STOPRECORDING(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error occurred.
IERR = 1
error closing file.
IERR = 2
not recording.
20.30. T_ALERT_OUTPUT
Use this API to specify a "T"'d alert device, i.e. a destination for a copy of everything sent to the alert device.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_T_ALERT_OUTPUT ISLCT FILARG OPTIONS(1)..OPTIONS(2)
Python command syntax:
ierr = t_alert_output(islct, filarg, options)
Fortran command syntax:
CALL TALERTDEVICE(ISLCT, FILARG, OPTIONS, IERR)
Where:
Integer ISLCT
virtual device selector (input).
ISLCT = 1
standard destination. In the PSSE GUI stan-
dard output for alerts is a message box and a
copy to the Alerts/Warnings tab of the output
bar.
ISLCT = 2
direct output to a file.
ISLCT = 3
direct output to a printer.
ISLCT = 4
direct output to progress device.
ISLCT = 5
direct output to report device.
ISLCT = 6
no output.
Character*260 FILARG
printer name or filename; ignored if ISLCT is not 2 or 3 (input).
Integer OPTIONS (2)
array of 2 elements specifying open and printing options; ignored if
ISLCT is not 2 or 3(input).
OPTIONS(1)
file and printer open options: The OP-
TIONS(1) values may be summed to select
multiple options
OPTIONS(1) = 0
open with carriage control format and, for
files, for overwrite of existing files with
buffering
OPTIONS(1) = 1
open with list format
OPTIONS(1) = 2
open file for append (file output only)
OPTIONS(1) = 2
set printer orientation to portrait mode
(printer output only)
OPTIONS(1) = 4
open file with no buffering (file output only)
OPTIONS(1) = 4
open printer in immediate print mode (print-
er output only)
OPTIONS(2)
number of copies to print (printer only)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met
IERR = 2
failed to open device
20.31. T_PROGRESS_OUTPUT
Use this API to specify a "T"'d progress device, i.e. a destination for a copy of everything sent to the
progress device.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_T_PROGRESS_OUTPUT ISLCT FILARG OPTIONS(1)..OPTIONS(2)
Python command syntax:
ierr = t_progress_output(islct, filarg, options)
Fortran command syntax:
CALL TPROGRESSDEVICE(ISLCT, FILARG, OPTIONS, IERR)
Where:
Integer ISLCT
virtual device selector (input).
ISLCT = 1
standard destination. In the PSSE GUI stan-
dard output for progress is the Progress tab of
the output bar.
ISLCT = 2
direct output to a file.
ISLCT = 3
direct output to a printer.
ISLCT = 4
direct output to progress device.
ISLCT = 5
direct output to report device.
ISLCT = 6
no output.
Character*260 FILARG
printer name or filename; ignored if ISLCT is not 2 or 3 (input).
Integer OPTIONS (2)
array of 2 elements specifying open and printing options; ignored if
ISLCT is not 2 or 3(input).
OPTIONS(1)
file and printer open options: The OP-
TIONS(1) values may be summed to select
multiple options
OPTIONS(1) = 0
open with carriage control format and, for
files, for overwrite of existing files with
buffering
OPTIONS(1) = 1
open with list format
OPTIONS(1) = 2
open file for append (file output only)
OPTIONS(1) = 2
set printer orientation to portrait mode
(printer output only)
OPTIONS(1) = 4
open file with no buffering (file output only)
OPTIONS(1) = 4
open printer in immediate print mode (print-
er output only)
OPTIONS(2)
number of copies to print (printer only)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met
IERR = 2
failed to open device
20.32. T_PROMPT_OUTPUT
Use this API to specify a "T"'d prompt device, i.e. a destination for a copy of everything sent to the prompt
device.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_T_PROMPT_OUTPUT ISLCT FILARG OPTIONS(1)..OPTIONS(2)
Python command syntax:
ierr = t_prompt_output(islct, filarg, options)
Fortran command syntax:
CALL TPROMPTDEVICE(ISLCT, FILARG, OPTIONS, IERR)
Where:
Integer ISLCT
virtual device selector (input).
ISLCT = 1
standard destination. In the PSSE GUI stan-
dard output for prompts is the input window
generated by user input requests.
ISLCT = 2
direct output to a file.
ISLCT = 3
direct output to a printer.
ISLCT = 4
direct output to progress device.
ISLCT = 5
direct output to report device.
ISLCT = 6
no output.
Character*260 FILARG
printer name or filename; ignored if ISLCT is not 2 or 3 (input).
Integer OPTIONS (2)
array of 2 elements specifying open and printing options; ignored if
ISLCT is not 2 or 3(input).
OPTIONS(1)
file and printer open options: The OP-
TIONS(1) values may be summed to select
multiple options
OPTIONS(1) = 0
open with carriage control format and, for
files, for overwrite of existing files with
buffering
OPTIONS(1) = 1
open with list format
OPTIONS(1) = 2
open file for append (file output only)
OPTIONS(1) = 2
set printer orientation to portrait mode
(printer output only)
OPTIONS(1) = 4
open file with no buffering (file output only)
OPTIONS(1) = 4
open printer in immediate print mode (print-
er output only)
OPTIONS(2)
number of copies to print (printer only)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met
IERR = 2
failed to open device
20.33. T_REPORT_OUTPUT
Use this API to specify a "T"'d report device, i.e. a destination for a copy of everything sent to the report de-
vice.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_T_REPORT_OUTPUT ISLCT FILARG OPTIONS(1)..OPTIONS(2)
Python command syntax:
ierr = t_report_output(islct, filarg, options)
Fortran command syntax:
CALL TREPORTDEVICE(ISLCT, FILARG, OPTIONS, IERR)
Where:
Integer ISLCT
virtual device selector (input).
ISLCT = 1
standard destination. In the PSSE GUI stan-
dard output for reports is the Report tab of
the output bar.
ISLCT = 2
direct output to a file.
ISLCT = 3
direct output to a printer.
ISLCT = 4
direct output to progress device.
ISLCT = 5
direct output to report device.
ISLCT = 6
no output.
Character*260 FILARG
printer name or filename; ignored if ISLCT is not 2 or 3 (input).
Integer OPTIONS (2)
array of 2 elements specifying open and printing options; ignored if
ISLCT is not 2 or 3(input).
OPTIONS(1)
file and printer open options: The OP-
TIONS(1) values may be summed to select
multiple options
OPTIONS(1) = 0
open with carriage control format and, for
files, for overwrite of existing files with
buffering
OPTIONS(1) = 1
open with list format
OPTIONS(1) = 2
open file for append (file output only)
OPTIONS(1) = 2
set printer orientation to portrait mode
(printer output only)
OPTIONS(1) = 4
open file with no buffering (file output only)
OPTIONS(1) = 4
open printer in immediate print mode (print-
er output only)
OPTIONS(2)
number of copies to print (printer only)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met
IERR = 2
failed to open device
20.34. USERIN
Get input from interactive device.
This API routine was first introduced in release 30.0.0.
Python command syntax:
ierr,string = userin()
Where:
Character*512 STRING
buffer input by user (output).
Integer IERR
error code (output).
IERR = 0
no error occurred.
Chapter 21
PSSPLOT Module
This chapter defines API routines that are used to manipulate plots in the interface. They will elicit no action
if the GUI is not present when invoked.
Please note that these routines are members of the pssplot Python extension module, not psspy. When
recorded for Python, the recording will reference each of these functions within the pssplot namespace.
21.1. ADDFUNCTION
Add a Function Definition
This API routine was first introduced in release 34.4.0.
Batch command syntax:
BAT_ADDFUNCTION FUNCNAME FUNCSTR NUMVARS CHANNFILES(1)...CHANNFILES(6)
CHANNINDICES(1)...CHANNINDICES(6)
Python command syntax:
addfunction(funcname, funcstr, numvars, channfiles, channindices)
Fortran command syntax:
CALL ADDFUNCTION(FUNCNAME, FUNCSTR, NUMVARS, CHANNFILES, CHANNINDICES)
Where:
character*32 FUNCNAME
(input).
character*32 FUNCSTR
(input).
Integer NUMVARS
(input).
character*260 CHANNFILES (6)
(input).
Integer CHANNINDICES (6)
(input).
21.2. CHANNELFILEEXCELEXPORT
Use this API to load a Channel Output File into the plotting book.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_CHANNELFILEEXCELEXPORT  SFILENAME
Python command syntax:
channelfileexcelexport(sfilename)
Fortran command syntax:
CALL CHANNELFILEEXCELEXPORT(SFILENAME)
Where:
Character*260 SFILENAME
name of the channel file to be opened (input).
21.3. DELETESELPLOT
Use this API to delete the selected plot on the active page in the plotting book.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_DELETESELPLOT
Python command syntax:
deleteselplot()
Fortran command syntax:
CALL DELETESELPLOT
21.4. DRAGDROPPLOTDATA
Use this API to load a Channel Output File into the plotting book.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_DRAGDROPPLOTDATA  SFILENAME SCHANNELNAME
Python command syntax:
dragdropplotdata(sfilename, schannelname)
Fortran command syntax:
CALL DRAGDROPPLOTDATA(SFILENAME, SCHANNELNAME)
Where:
Character*260 SFILENAME
Channel File name (input).
Character*260 SCHANNELNAME
Channel to be dragged to the plot (input).
21.5. EXPORTPLOT
Use this API to export the selected plot on the active page in the plotting book.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_EXPORTPLOT SFILENAME NTYPE
Python command syntax:
exportplot(sfilename, ntype)
Fortran command syntax:
CALL EXPORTPLOT(SFILENAME, NTYPE)
Where:
Character*260 SFILENAME
filename (input).
Integer NTYPE
graphics format for the exported file (input).
NTYPE = 1
Metafile export
NTYPE = 2
Bitmap export
NTYPE = 3
JPEG export
NTYPE = 4
PDF export
21.6. INSERTPAGE
Use this API to insert a page into the plotting book.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_INSERTPAGE
Python command syntax:
insertpage()
Fortran command syntax:
CALL INSERTPAGE
21.7. INSERTPLOT
Use this API to add an empty plot on the active page in the plotting book.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_INSERTPLOT
Python command syntax:
insertplot()
Fortran command syntax:
CALL INSERTPLOT
21.8. MULTICHANNEXCELEXPORT
Use this API to export the selected plot channels in the active plotting book.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_MULTICHANNEXCELEXPORT SFILENAME, NUMCHANNS,
CHANNINDICE(1),..,CHANNINDICE(NUMCHANNS)
Python command syntax:
multichannexcelexport(sfilename, numchanns, channindice)
Fortran command syntax:
CALL MULTICHANNEXCELEXPORT(SFILENAME, NUMCHANNS, CHANNINDICE)
Where:
Character*260 SFILENAME
filename (input).
Integer NUMCHANNS
Number of Channels to Export (input).
Integer CHANNINDICE
Channel Number to Export (input).
21.9. NEWPLOTBOOK
Use this API to create a new plotting book.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_NEWPLOTBOOK
Python command syntax:
newplotbook()
Fortran command syntax:
CALL NEWPLOTSHEET
21.10. OPENCHANDATAFILE
Use this API to load a Channel Output File into the plotting book.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_OPENCHANDATAFILE  SFILENAME
Python command syntax:
openchandatafile(sfilename)
Fortran command syntax:
CALL OPENCHANDATAFILE(SFILENAME)
Where:
Character*260 SFILENAME
name of the channel file to be opened (input).
21.11. PLOTPAGEPRINTSETUP
Plot Page Print Settings
This API routine was first introduced in release 35.3.0.
Batch command syntax:
BAT_PLOTPAGEPRINTSETUP  ORIENT NUMROWS NUMCOLS VERTSPAC HORSPAC
Python command syntax:
plotpageprintsetup(orient, numrows, numcols, vertspac, horspac)
Fortran command syntax:
CALL PLOTPAGEPRINTSETUP(ORIENT, NUMROWS, NUMCOLS, VERTSPAC, HORSPAC)
Where:
Integer ORIENT
(input).
Integer NUMROWS
(input).
Integer NUMCOLS
(input).
Integer VERTSPAC
(input).
Integer HORSPAC
(input).
21.12. PLOT_BOOK
Use this API to add a new plot book. The new plot book will be set as the active book.
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_BOOK BOOKNAME
Python command syntax:
ierr = plot_book(bookname)
Fortran command syntax:
CALL PLOT_BOOK(BOOKNAME, IERR)
Where:
character*72 BOOKNAME
plot book name (input; plot book name will be generated if blank).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to allocate new plot book
21.13. PLOT_BOOK_MBID
Use this API to rename a plot book
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_BOOK_MBID BOOKNAME NEWBOOKNAME
Python command syntax:
ierr = plot_book_mbid(bookname, newbookname)
Fortran command syntax:
CALL PLOT_BOOK_MBID(BOOKNAME, NEWBOOKNAME, IERR)
Where:
character*72 BOOKNAME
current name of the plot book for which the name is to be changed
(input; active plot book name will be used if blank).
character*72 NEWBOOKNAME
new name to be assigned to the plot book (input; no default al-
lowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 2
a plot book with the name NEWBOOKNAME
already exists
21.14. PLOT_BOOK_PRINT
Use this API to print pages of plots from a plot book
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_BOOK_PRINT BOOKNAME INTGAR(1)..INTGAR(5) REALAR(1)..REALAR(2)
SDEV FILENAME
Python command syntax:
ierr = plot_book_print(bookname, intgar, realar, sdev, filename)
Fortran command syntax:
CALL PLOT_BOOK_PRINT(BOOKNAME, INTGAR, REALAR, SDEV, FILENAME, IERR)
Where:
character*72 BOOKNAME
plot book name (input; active plot book name will be used if blank).
Integer INTGAR (5)
array of elements specifying (input).
INTGAR(1)
number of copies to print, due to the limits
of our plotting libarary, this can only be 1
(alias is COPIES) (1 by default)
INTGAR(2)
orientation (alias is ORIENT) (1 by default)
INTGAR(2) = 1
Portrait
INTGAR(2) = 2
Landscape
INTGAR(3)
resize plots to fit page (alias is RESIZE) (1 by
default)
INTGAR(4)
first page to include in print, first page in
book by default (alias is START) (0 by default)
INTGAR(5)
last page to include in print, last page in
book by default (alias is END) (0 by default)
real REALAR (2)
array of elements specifying (input).
REALAR(1)
percent of area used for horizontal margins
and spacing (alias is HMARG) (1.0 by default)
REALAR(2)
percent of area used for vertical margins and
spacing (alias is VMARG) (1.0 by default)
Character*260 SDEV
name of valid attached Windows printer (input).
character*260 FILENAME
name of a file to save the print to, if printing to a file (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 5
failed to select printer
IERR = 6
failed to start printer job
IERR = 7
error while printing chart
21.15. PLOT_BOOK_PURG
Use this API to delete a plot book
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_BOOK_PURG BOOKNAME
Python command syntax:
ierr = plot_book_purg(bookname)
Fortran command syntax:
CALL PLOT_BOOK_PURG(BOOKNAME, IERR)
Where:
character*72 BOOKNAME
name of the plot book to be deleted (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to locate plot book with given name
21.16. PLOT_BOOK_SET_ACTIVE
Use this API to set the active plot book
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_BOOK_SET_ACTIVE BOOKNAME
Python command syntax:
ierr = plot_book_set_active(bookname)
Fortran command syntax:
CALL PLOT_BOOK_SET_ACTIVE(BOOKNAME, IERR)
Where:
character*72 BOOKNAME
name of the plot book to make active (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to locate plot book with given name
21.17. PLOT_PAGE
Use this API to add a new plot page
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_PAGE BOOKNAME PAGENUMBER PAGETITLE INTGAR(1)..INTGAR(4)
REALAR(1)..REALAR(2)
Python command syntax:
ierr = plot_page(bookname, pagenumber, pagetitle, intgar, realar)
Fortran command syntax:
CALL PLOT_PAGE(BOOKNAME, PAGENUMBER, PAGETITLE, INTGAR, REALAR, IERR)
Where:
character*72 BOOKNAME
plot book name (input; active plot book name will be used if blank).
Integer PAGENUMBER
page number (input; automatic page number assignment if 0).
character*72 PAGETITLE
title of the plot page (input).
Integer INTGAR (4)
array of elements specifying (input).
INTGAR(1)
maximum width or height of plot layout on
page (alias is MAX) (2 by default)
INTGAR(2)
if 0, maximum columns of plots on page
clamped to MAX, otherwise maximum rows
of plots on page clamped to MAX (alias is
CLAMP) (0 by default)
INTGAR(3)
number of plots to fit horizontally on display
(alias is COL) (2 by default)
INTGAR(4)
number of plots to fit vertically on display
(alias is ROW) (2 by default)
real REALAR (2)
array of elements specifying (input).
REALAR(1)
percent of area used for horizontal margins
and spacing (alias is HMARG) (1.0 by default)
REALAR(2)
percent of area used for vertical margins and
spacing (alias is VMARG) (1.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 2
failed to allocate new plot page
21.18. PLOT_PAGE_CHNG
Use this API to modify a plot page
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_PAGE_CHNG BOOKNAME PAGENUMBER PAGETITLE INTGAR(1)..INTGAR(4)
REALAR(1)..REALAR(2)
Python command syntax:
ierr = plot_page_chng(bookname, pagenumber, pagetitle, intgar, realar)
Fortran command syntax:
CALL PLOT_PAGE_CHNG(BOOKNAME, PAGENUMBER, PAGETITLE, INTGAR, REALAR, IERR)
Where:
character*72 BOOKNAME
plot book name (input; active plot book name will be used if blank).
Integer PAGENUMBER
plot page number (input; active plot page number will be used if 0).
character*72 PAGETITLE
title of the plot page (input).
Integer INTGAR (4)
array of elements specifying (input).
INTGAR(1)
maximum width or height of plot layout on
page (alias is MAX) (2 by default)
INTGAR(2)
if 0, maximum columns of plots on page
clamped to MAX, otherwise maximum rows
of plots on page clamped to MAX (alias is
CLAMP) (0 by default)
INTGAR(3)
number of plots to fit horizontally on display
(alias is COL) (2 by default)
INTGAR(4)
number of plots to fit vertically on display
(alias is ROW) (2 by default)
real REALAR (2)
array of elements specifying (input).
REALAR(1)
percent of area used for horizontal margins
and spacing (alias is HMARG) (1.0 by default)
REALAR(2)
percent of area used for vertical margins and
spacing (alias is VMARG) (1.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 2
failed to locate plot page with given num-
ber, or no active plot page on plot book if PA-
GENUMBER is 0
21.19. PLOT_PAGE_PRINT
Use this API to print plots from a plot page
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_PAGE_PRINT BOOKNAME PAGENUMBER INTGAR(1)..INTGAR(9)
REALAR(1)..REALAR(2) SDEV FILENAME
Python command syntax:
ierr = plot_page_print(bookname, pagenumber, intgar, realar, sdev,
filename)
Fortran command syntax:
CALL PLOT_PAGE_PRINT(BOOKNAME, PAGENUMBER, INTGAR, REALAR, SDEV, FILENAME,
IERR)
Where:
character*72 BOOKNAME
plot book name (input; active plot book name will be used if blank).
Integer PAGENUMBER
page number (input; active plot page number will be used if 0).
Integer INTGAR (9)
array of elements specifying (input).
INTGAR(1)
number of copies to print, due to the limits
of our plotting libarary, this can only be 1
(alias is COPIES) (1 by default)
INTGAR(2)
orientation (alias is ORIENT) (1 by default)
INTGAR(2) = 1
Portrait
INTGAR(2) = 2
Landscape
INTGAR(3)
resize plots to fit page (alias is RESIZE) (1 by
default)
INTGAR(4)
first column of plots to include in print (alias
is XSTART) (0 by default)
INTGAR(5)
first row of plots to include in print (alias is
YSTART) (0 by default)
INTGAR(6)
number of columns to include in print, all
columns after XSTART included by default
(alias is XSPAN) (0 by default)
INTGAR(7)
number of rows to include in print, all rows
after YSTART included by default (alias is YS-
PAN) (0 by default)
INTGAR(8)
number of columns to layout on per page,
all columns to be printed by default (alias is
XPAGE) (0 by default)
INTGAR(9)
number of columns to layout on per page, all
rows to be printed by default (alias is YPAGE)
(0 by default)
real REALAR (2)
array of elements specifying (input).
REALAR(1)
percent of area used for horizontal margins
and spacing (alias is HMARG) (1.0 by default)
REALAR(2)
percent of area used for vertical margins and
spacing (alias is VMARG) (1.0 by default)
Character*260 SDEV
name of valid attached Windows printer (input).
character*260 FILENAME
name of a file to save the print to, if printing to a file (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 2
failed to locate plot page with given num-
ber, or no active plot page on plot book if PA-
GENUMBER is 0
IERR = 5
failed to select printer
IERR = 6
failed to start printer job
IERR = 7
error while printing chart
21.20. PLOT_PAGE_PURG
Use this API to delete a plot page
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_PAGE_PURG BOOKNAME PAGENUMBER
Python command syntax:
ierr = plot_page_purg(bookname, pagenumber)
Fortran command syntax:
CALL PLOT_PAGE_PURG(BOOKNAME, PAGENUMBER, IERR)
Where:
character*72 BOOKNAME
name of the plot book containing the plot page to be deleted (input;
active plot book name will be used if blank).
Integer PAGENUMBER
number of the plot page to be deleted (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 2
failed to locate plot page with given number
21.21. PLOT_PAGE_SET_ACTIVE
Use this API to set the active plot page on the current active plot book
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_PAGE_SET_ACTIVE PAGENUMBER
Python command syntax:
ierr = plot_page_set_active(pagenumber)
Fortran command syntax:
CALL PLOT_PAGE_SET_ACTIVE(PAGENUMBER, IERR)
Where:
Integer PAGENUMBER
number of the plot page to make active (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
no active plot book
IERR = 2
failed to locate plot page with given number
on active plot book
21.22. PLOT_PLOT
Use this API to add a new plot
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_PLOT BOOKNAME PAGENUMBER PLOTNUMBER PLOTTITLE
INTGAR(1)..INTGAR(7) REALAR(1)..REALAR(4)
Python command syntax:
ierr = plot_plot(bookname, pagenumber, plotnumber, plottitle, intgar,
realar)
Fortran command syntax:
CALL PLOT_PLOT(BOOKNAME, PAGENUMBER, PLOTNUMBER, PLOTTITLE, INTGAR,
REALAR, IERR)
Where:
character*72 BOOKNAME
plot book name (input; active plot book name will be used if blank).
Integer PAGENUMBER
page number (input; active page number will be used if 0).
Integer PLOTNUMBER
plot number (input; automatic plot number assignment if 0).
character*72 PLOTTITLE
title of the plot (input).
Integer INTGAR (7)
array of elements specifying (input).
INTGAR(1)
x axis type (alias is XTYP) (0 by default)
INTGAR(2)
y axis type (alias is YTYP) (0 by default)
INTGAR(3)
x axis dynamic scaling (alias is XAUTO) (1 by
default)
INTGAR(4)
y axis dynamic scaling (alias is YAUTO) (1 by
default)
INTGAR(5)
each trace given it's own y axis (alias is MUL-
TY) (1 by default)
INTGAR(6)
grid style to use (alias is GRID) (1 by default)
INTGAR(6) = 0
No Grid Shown
INTGAR(6) = 1
Major Grid Lines Only
INTGAR(6) = 2
Major and Minor Grid Lines
INTGAR(7)
show legend (alias is LGND) (1 by default)
real REALAR (4)
array of elements specifying (input).
REALAR(1)
minimum x axis value if not dynamic (alias is
XMIN)
REALAR(2)
minimum y axis value if not dynamic (alias is
YMIN)
REALAR(3)
maximum x axis value if not dynamic (alias is
XMAX)
REALAR(4)
maximum y axis value if not dynamic (alias is
YMAX)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 2
failed to locate plot page with given num-
ber, or no active plot page on plot book if PA-
GENUMBER is 0
IERR = 3
failed to allocate new plot
21.23. PLOT_PLOT_CHNG
Use this API to modify a plot
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_PLOT_CHNG BOOKNAME PAGENUMBER PLOTNUMBER PLOTTITLE
INTGAR(1)..INTGAR(7) REALAR(1)..REALAR(4)
Python command syntax:
ierr = plot_plot_chng(bookname, pagenumber, plotnumber, plottitle, intgar,
realar)
Fortran command syntax:
CALL PLOT_PLOT_CHNG(BOOKNAME, PAGENUMBER, PLOTNUMBER, PLOTTITLE, INTGAR,
REALAR, IERR)
Where:
character*72 BOOKNAME
plot book name (input; active plot book name will be used if blank).
Integer PAGENUMBER
page number (input; active page number will be used if 0).
Integer PLOTNUMBER
plot number (input; active plot number will be used if 0).
character*72 PLOTTITLE
title of the plot (input).
Integer INTGAR (7)
array of elements specifying (input).
INTGAR(1)
x axis type (alias is XTYP) (0 by default)
INTGAR(1) = 0
Linear
INTGAR(1) = 1
Logarithmic
INTGAR(2)
y axis type (alias is YTYP) (0 by default)
INTGAR(2) = 0
Linear
INTGAR(2) = 1
Logarithmic
INTGAR(3)
x axis dynamic scaling (alias is XAUTO) (1 by
default)
INTGAR(3) = 0
Static
INTGAR(3) = 1
Dynamic
INTGAR(4)
y axis dynamic scaling (alias is YAUTO) (1 by
default)
INTGAR(4) = 0
Static
INTGAR(4) = 1
Dynamic
INTGAR(5)
each trace given it's own y axis (alias is MUL-
TY) (1 by default)
INTGAR(6)
grid style to use (alias is GRID) (1 by default)
INTGAR(6) = 0
No Grid Shown
INTGAR(6) = 1
Major Grid Lines Only
INTGAR(6) = 2
Major and Minor Grid Lines
INTGAR(7)
show legend (alias is LGND) (1 by default)
real REALAR (4)
array of elements specifying (input).
REALAR(1)
minimum x axis value if not dynamic (alias is
XMIN)
REALAR(2)
minimum y axis value if not dynamic (alias is
YMIN)
REALAR(3)
maximum x axis value if not dynamic (alias is
XMAX)
REALAR(4)
maximum y axis value if not dynamic (alias is
YMAX)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 2
failed to locate plot page with given num-
ber, or no active plot page on plot book if PA-
GENUMBER is 0
IERR = 3
failed to locate plot with given number, or no
active plot on plot page if PLOTNUMBER is 0
21.24. PLOT_PLOT_EXPORT_IMAGE
Use this API to export an image of a plot
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_PLOT_EXPORT_IMAGE BOOKNAME PAGENUMBER PLOTNUMBER FILENAME TYPE
Python command syntax:
ierr = plot_plot_export_image(bookname, pagenumber, plotnumber, filename,
type)
Fortran command syntax:
CALL PLOT_PLOT_EXPORT_IMAGE(BOOKNAME, PAGENUMBER, PLOTNUMBER, FILENAME,
TYPE, IERR)
Where:
character*72 BOOKNAME
plot book name (input; active plot book name will be used if blank).
Integer PAGENUMBER
page number (input; active page number will be used if 0).
Integer PLOTNUMBER
plot number (input; active plot number will be used if 0).
Character*260 FILENAME
name of the image file to be written (input).
Integer TYPE
type of image to export (input).
TYPE = 1
Bitmap
TYPE = 2
JPEG
TYPE = 3
PNG
TYPE = 4
GIF
TYPE = 5
PDF
TYPE = 6
EMF
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 2
failed to locate plot page with given num-
ber, or no active plot page on plot book if PA-
GENUMBER is 0
IERR = 3
failed to locate plot with given number, or no
active plot on plot page if PLOTNUMBER is 0
21.25. PLOT_PLOT_PURG
Use this API to delete a plot
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_PLOT_PURG BOOKNAME PAGENUMBER PLOTNUMBER
Python command syntax:
ierr = plot_plot_purg(bookname, pagenumber, plotnumber)
Fortran command syntax:
CALL PLOT_PLOT_PURG(BOOKNAME, PAGENUMBER, PLOTNUMBER, IERR)
Where:
character*72 BOOKNAME
name of the plot book containing the plot to be deleted (input; active
plot book name will be used if blank).
Integer PAGENUMBER
number of the plot page containing the plot to be deleted (input; ac-
tive page number will be used if 0).
Integer PLOTNUMBER
number of the plot to be deleted (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 2
failed to locate plot page with given num-
ber, or no active plot page on plot book if PA-
GENUMBER is 0
IERR = 3
failed to locate plot with given number
21.26. PLOT_PLOT_SET_ACTIVE
Use this API to set the active plot on the current active plot page
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_PLOT_SET_ACTIVE PLOTNUMBER
Python command syntax:
ierr = plot_plot_set_active(plotnumber)
Fortran command syntax:
CALL PLOT_PLOT_SET_ACTIVE(PLOTNUMBER, IERR)
Where:
Integer PLOTNUMBER
number of the plot to make active (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
no active plot book
IERR = 1
no active plot page on active plot book
IERR = 2
failed to locate plot with given number on ac-
tive plot page
21.27. PLOT_TABLE_COLUMN
This API will plot a column(s) of data from a PssTable
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_PLOT_TABLE_COLUMN TABLEID MODE NUMSPREAD THRESHOLD NUMCOLS
COLUMNIDS(1) .. COLUMNIDS(NUMCOLS)
Python command syntax:
ierr = plot_table_column(tableid, mode, numspread, threshold, numcols,
columnids)
Fortran command syntax:
CALL PLOT_TABLE_COLUMN(TABLEID, MODE, NUMSPREAD, THRESHOLD, NUMCOLS,
COLUMNIDS, IERR)
Where:
Integer TABLEID
the PssTable number to plot columns for (input).
Integer MODE
is the plotting mode (input).
MODE = 0
PLOT_SELECTION - Plot only the selected
columns
MODE = 1
PLOT_SPREAD - Plot the top NUMSPREAD
columns that have the largest Min, Max
spread
MODE = 2
PLOT_THRESHOLD - Plot the first NUMSPREAD
columns that have a Max value >=
THRESHOLD
Integer NUMSPREAD
if this value is not equal to 0, this API will plot the NUMSPREAD
columns that have the greatest range between their minimum and
maximum values (input).
Real THRESHOLD
is the threshold value to begin selecting columns for plotting if MODE
= PLOT_THRESHOLD (input).
Integer NUMCOLS
the number of columns contained in COLUMNIDS (input; no default
allowed).
Integer COLUMNIDS (NUMCOLS)
The PssTable column numbers (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
NUMSPREAD and NUMCOLS are both 0
IERR = 3
TABLEID is not defined
IERR = 4
No columns satisfied THRESHOLD
IERR = 10
failed to allocate new plot book
IERR = 20
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 21
failed to allocate new plot page
IERR = 30
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 31
failed to locate plot page with given num-
ber, or no active plot page on plot book if PA-
GENUMBER is 0
IERR = 32
failed to allocate new plot
21.28. PLOT_TABLE_COLUMN_RANGE
This API will plot a column(s) of data from a PssTable for a range of rows
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_PLOT_TABLE_COLUMN_RANGE TABLEID MODE NUMSPREAD THRESHOLD NUMCOLS
COLUMNIDS(1) .. COLUMNIDS(NUMCOLS) NUMROWS ROWS(1) .. ROWS(NUMROWS)
Python command syntax:
ierr = plot_table_column_range(tableid, mode, numspread, threshold,
numcols, columnids, numrows, rows)
Fortran command syntax:
CALL PLOT_TABLE_COLUMN_RANGE(TABLEID, MODE, NUMSPREAD, THRESHOLD, NUMCOLS,
COLUMNIDS, NUMROWS, ROWS, IERR)
Where:
Integer TABLEID
the PssTable number to plot columns for (input).
Integer MODE
is the plotting mode (input).
MODE = 0
PLOT_SELECTION - Plot only the selected
columns
MODE = 1
PLOT_SPREAD - Plot the top NUMSPREAD
columns that have the largest Min, Max
spread
MODE = 2
PLOT_THRESHOLD - Plot the first NUMSPREAD
columns that have a Max value >=
THRESHOLD
Integer NUMSPREAD
if this value is not equal to 0, this API will plot the NUMSPREAD
columns that have the greatest range between their minimum and
maximum values (input).
Real THRESHOLD
is the threshold value to begin selecting columns for plotting if MODE
= PLOT_THRESHOLD (input).
Integer NUMCOLS
the number of columns contained in COLUMNIDS (input; no default
allowed).
Integer COLUMNIDS (NUMCOLS)
The PssTable column numbers (input).
Integer NUMROWS
the number of rows contained in ROWS (input; no default allowed).
Integer ROWS (NUMROWS)
The range of row numbers (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
NUMSPREAD and NUMCOLS are both 0
IERR = 2
ROWS contains non-continguous rows
IERR = 3
TABLEID is not defined
IERR = 4
No columns satisfied THRESHOLD
IERR = 10
failed to allocate new plot book
IERR = 20
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 21
failed to allocate new plot page
IERR = 30
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 31
failed to locate plot page with given num-
ber, or no active plot page on plot book if PA-
GENUMBER is 0
IERR = 32
failed to allocate new plot
21.29. PLOT_TRACE_CHANNEL
Use this API to add a new plot trace from a channel file
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_TRACE_CHANNEL BOOKNAME PAGENUMBER PLOTNUMBER TRACENUMBER
TRACETITLE TYPE FILENAME CHANNELNAME INTGAR(1)..INTGAR(4)
Python command syntax:
ierr = plot_trace_channel(bookname, pagenumber, plotnumber, tracenumber,
tracetitle, type, filename, channelname, intgar)
Fortran command syntax:
CALL PLOT_TRACE_CHANNEL(BOOKNAME, PAGENUMBER, PLOTNUMBER, TRACENUMBER,
TRACETITLE, TYPE, FILENAME, CHANNELNAME, INTGAR, IERR)
Where:
character*72 BOOKNAME
plot book name (input; active plot book name will be used if blank).
Integer PAGENUMBER
page number (input; active page number will be used if 0).
Integer PLOTNUMBER
plot number (input; active plot number will be used if 0).
Integer TRACENUMBER
plot trace number (input; automatic plot trace number assignment if
0).
character*72 TRACETITLE
title of the plot trace (input).
Integer TYPE
(input).
Character*260 FILENAME
Channel File name (input).
Character*72 CHANNELNAME
Channel to be added to the plot (input).
Integer INTGAR (4)
array of elements specifying (input).
INTGAR(1)
Trace Type (Line, Bar, etc.) (alias is TTYPE) (-1
by default)
INTGAR(2)
Line Style (alias is LSTYLE) (-1 by default)
INTGAR(2) = -1
Auto-Select
INTGAR(2) = 0
Solid
INTGAR(2) = 1
Dash
INTGAR(2) = 2
Dot
INTGAR(2) = 3
Dash Dot
INTGAR(2) = 4
Dash Dot Dot
INTGAR(3)
Symbol Style (alias is SSTYLE) (-1 by default)
INTGAR(3) = -1
Auto-Select
INTGAR(3) = 0
No Symbol
INTGAR(3) = 1
Rectangle
INTGAR(3) = 2
Circle
INTGAR(3) = 3
Triangle
INTGAR(3) = 4
Down Triangle
INTGAR(3) = 5
Cross
INTGAR(3) = 6
Diagonal Cross
INTGAR(3) = 7
Star
INTGAR(3) = 8
Diamond
INTGAR(3) = 9
Small Dot
INTGAR(3) = 10
Nothing
INTGAR(3) = 11
Left Triangle
INTGAR(3) = 12
Right Triangle
INTGAR(3) = 13
Hexagon
INTGAR(3) = 14
Visual
INTGAR(3) = 15
Donut
INTGAR(3) = 16
Arrow
INTGAR(4)
Trace Color (Auto-Select when equal to
plot background color) (alias is COLOR)
(16777215 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 2
failed to locate plot page with given num-
ber, or no active plot page on plot book if PA-
GENUMBER is 0
IERR = 3
failed to locate plot with given number, or no
active plot on plot page if PLOTNUMBER is 0
IERR = 2
failed to allocate new plot trace
21.30. PLOT_TRACE_PURG
Use this API to delete a plot trace
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_TRACE_PURG BOOKNAME PAGENUMBER PLOTNUMBER TRACENUMBER
Python command syntax:
ierr = plot_trace_purg(bookname, pagenumber, plotnumber, tracenumber)
Fortran command syntax:
CALL PLOT_TRACE_PURG(BOOKNAME, PAGENUMBER, PLOTNUMBER, TRACENUMBER, IERR)
Where:
character*72 BOOKNAME
name of the plot book containing the plot trace to be deleted (input;
active plot book name will be used if blank).
Integer PAGENUMBER
number of the plot page containing the plot trace to be deleted (in-
put; active page number will be used if 0).
Integer PLOTNUMBER
number of the plot containing the plot trace to be deleted (input; ac-
tive plot number will be used if 0).
Integer TRACENUMBER
number of the plot trace to be deleted (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 2
failed to locate plot page with given num-
ber, or no active plot page on plot book if PA-
GENUMBER is 0
IERR = 3
failed to locate plot with given number, or no
active plot on plot page if PLOTNUMBER is 0
IERR = 4
failed to locate plot tracewith given number
21.31. PLOT_TRACE_XY
Use this API to add a new plot trace from a channel file on both the x and y axis
This API routine was first introduced in release 35.4.
Batch command syntax:
BAT_PLOT_TRACE_XY BOOKNAME PAGENUMBER PLOTNUMBER TRACENUMBER TRACETITLE
TYPE FILENAME CHANNELNAMEX CHANNELNAMEY INTGAR(1)..INTGAR(4)
Python command syntax:
ierr = plot_trace_xy(bookname, pagenumber, plotnumber, tracenumber,
tracetitle, type, filename, channelnamex, channelnamey, intgar)
Fortran command syntax:
CALL PLOT_TRACE_XY(BOOKNAME, PAGENUMBER, PLOTNUMBER, TRACENUMBER,
TRACETITLE, TYPE, FILENAME, CHANNELNAMEX, CHANNELNAMEY, INTGAR, IERR)
Where:
character*72 BOOKNAME
plot book name (input; active plot book name will be used if blank).
Integer PAGENUMBER
page number (input; active page number will be used if 0).
Integer PLOTNUMBER
plot number (input; active plot number will be used if 0).
Integer TRACENUMBER
plot trace number (input; automatic plot trace number assignment if
0).
character*72 TRACETITLE
title of the plot trace (input).
Integer TYPE
(input).
Character*260 FILENAME
Channel File name (input).
Character*260 CHANNELNAMEX
Channel to be used for the X values of the trace to add to the plot (in-
put).
Character*260 CHANNELNAMEY
Channel to be used for the Y values of the trace to add to the plot (in-
put).
Integer INTGAR (4)
array of elements specifying (input).
INTGAR(1)
Trace Type (Line, Bar, etc.) (alias is TTYPE) (-1
by default)
INTGAR(2)
Line Style (alias is LSTYLE) (-1 by default)
INTGAR(2) = -1
Auto-Select
INTGAR(2) = 0
Solid
INTGAR(2) = 1
Dash
INTGAR(2) = 2
Dot
INTGAR(2) = 3
Dash Dot
INTGAR(2) = 4
Dash Dot Dot
INTGAR(3)
Symbol Style (alias is SSTYLE) (-1 by default)
INTGAR(3) = -1
Auto-Select
INTGAR(3) = 0
No Symbol
INTGAR(3) = 1
Rectangle
INTGAR(3) = 2
Circle
INTGAR(3) = 3
Triangle
INTGAR(3) = 4
Down Triangle
INTGAR(3) = 5
Cross
INTGAR(3) = 6
Diagonal Cross
INTGAR(3) = 7
Star
INTGAR(3) = 8
Diamond
INTGAR(3) = 9
Small Dot
INTGAR(3) = 10
Nothing
INTGAR(3) = 11
Left Triangle
INTGAR(3) = 12
Right Triangle
INTGAR(3) = 13
Hexagon
INTGAR(3) = 14
Visual
INTGAR(3) = 15
Donut
INTGAR(3) = 16
Arrow
INTGAR(4)
Trace Color (Auto-Select when equal to
plot background color) (alias is COLOR)
(16777215 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
failed to locate plot book with given name, or
no active plot book if BOOKNAME is blank
IERR = 2
failed to locate plot page with given num-
ber, or no active plot page on plot book if PA-
GENUMBER is 0
IERR = 3
failed to locate plot with given number, or no
active plot on plot page if PLOTNUMBER is 0
IERR = 2
failed to allocate new plot trace
21.32. PRINTACTIVEPAGE
Use this API to print the active page on the default printer.
This API routine was first introduced in release 35.3.0.
Batch command syntax:
BAT_PRINTACTIVEPAGE
Python command syntax:
printactivepage()
Fortran command syntax:
CALL PRINTACTIVEPAGE
21.33. PRINTSELPLOT
Use this API to print the selected plot on the active page in the plotting book.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_PRINTSELPLOT SFILENAME NORIENT NINDEX
Python command syntax:
printselplot(sfilename, norient, nindex)
Fortran command syntax:
CALL PRINTSELPLOT(SFILENAME, NORIENT, NINDEX)
Where:
Character*260 SFILENAME
name of the file to print (input).
Integer NORIENT
orientation of the paper (input).
NORIENT = 0
Portrait
NORIENT = 1
Landscape
Integer NINDEX
index for the printer you wish to use; This index refers to the list of
printers defined on your system; default = 1 (input).
21.34. SETSELECTEDPAGE
Use this API to set the active page in the plotting book
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_SETSELECTEDPAGE   NPAGENUM
Python command syntax:
setselectedpage(npagenum)
Fortran command syntax:
CALL SETSELECTEDPAGE(NPAGENUM)
Where:
Integer NPAGENUM
page number in the plotting book (input).
21.35. SETSELECTEDPLOT
Use this API to set the selected plot on the active page in the plotting book.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_SETSELECTEDPLOT   NPLOTNUM
Python command syntax:
setselectedplot(nplotnum)
Fortran command syntax:
CALL SETSELECTEDPLOT(NPLOTNUM)
Where:
Integer NPLOTNUM
plot number on the selected page (input).
21.36. SHOWPLOTEDITOR
Use this API to display the editor for the selected plot in the plotting book.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_SHOWPLOTEDITOR
Python command syntax:
showploteditor()
Fortran command syntax:
CALL SHOWPLOTEDITOR
21.37. XYPLOT
Use this API to create an X-Y Plot
This API routine was first introduced in release 34.3.0.
Batch command syntax:
BAT_XYPLOT  SFILENAME XCHANNELNAME YCHANNELNAME
Python command syntax:
xyplot(sfilename, xchannelname, ychannelname)
Fortran command syntax:
CALL XYPLOT(SFILENAME, XCHANNELNAME, YCHANNELNAME)
Where:
Character*260 SFILENAME
Channel File name (input).
character*260 XCHANNELNAME
(input).
character*260 YCHANNELNAME
(input).
Chapter 22
PSSRDB Module
Note
The PSSRDB Module has been discontinued starting with PSS®E 34.9.1 due to support for Data Visualization
and Reporting (DVRM) ending.
The APIs previously provided with the PSSRDB Module are no longer usable and are considered Obsolete.
Chapter 23
MUSTPY Module
This chapter defines API routines that are used for Transfer Analysis and Sensitivities features.
Please note that these routines are members of the mustpy Python extension module, not psspy. When
recorded for Python, the recording will reference each of these functions within the mustpy namespace.

---

