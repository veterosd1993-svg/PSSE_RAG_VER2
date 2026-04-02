# Chapter 9. Subsystem Definition

Total functions: 17

---

## ASYS

**Python syntax**: `ierr = asys(sid, num, areas)`

9.1. Area Subsystems
Use this API to define an area subsystem.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_ASYS SID NUM AREAS(1) .. AREAS(NUM)
Python command syntax:
ierr = asys(sid, num, areas)
Fortran command syntax:
CALL SBSASET(SID, NUM, AREAS, IERR)
Where:
Integer SID
valid area subsystem ID. Valid area subsystem IDs range from 0 to 11
(input).
Integer NUM
number of areas to set (input).
Integer AREAS (NUM)
array that contains the areas to set (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid
IERR = 2
SID is not defined

---

## ASYSDEF

**Python syntax**: `ierr = asysdef(sid, defined)`

Use this API to set the definition of an area subsystem. This can be used to toggle a particular area subsys-
tem on or off.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_ASYSDEF SID DEFINED
Python command syntax:
ierr = asysdef(sid, defined)
Fortran command syntax:
CALL SBSASETDEF(SID, DEFINED, IERR)
Where:
Integer SID
valid area subsystem ID. Valid area subsystem IDs range from 0 to 11
(input).
Integer DEFINED
flag used to mark the area subsystem as undefined/defined (input).
DEFINED = 0
mark the area subsystem as undefined
DEFINED = 1
mark the area subsystem as defined
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid

---

## ASYSINIT

**Python syntax**: `ierr = asysinit(sid)`

Use this API to initialize or re-initialize an area subsystem.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_ASYSINIT SID
Python command syntax:
ierr = asysinit(sid)
Fortran command syntax:
CALL SBSACREATE(SID, IERR)
Where:
Integer SID
valid area subsystem ID. Valid area subsystem IDs range from 0 to 11
(input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid

---

## BSYS

**Python syntax**: `ierr = bsys(sid, usekv, basekv, numarea, areas, numbus, buses, numowner,`

9.2. Bus Subsystems
Use this API to define a bus subsystem. The criteria used to define the bus subsystem are evaluated using
an AND criteria. That is to say, if a bus kV range, Areas and Zones are specified, to be in the bus subsystem
a bus must be in the specified kV range AND must be in one of the Areas defined AND must be in one of
the Zones defined. Failure to meet ANY of the specified criteria will remove the bus from the bus subsys-
tem.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_BSYS SID USEKV BASEKV(1) BASEKV(2) NUMAREA AREAS(1)..AREAS(NUMAREA)
NUMBUS BUSES(1)..BUSES(NUMBUS) NUMOWNER OWNERS(1)..OWNERS(NUMOWNER)
NUMZONE ZONES(1)..ZONES(NUMZONE)
Python command syntax:
ierr = bsys(sid, usekv, basekv, numarea, areas, numbus, buses, numowner,
owners, numzone, zones)
Fortran command syntax:
CALL SBSBSET_A (SID, USEKV, BASEKV, NUMAREA, AREAS, NUMBUS, BUSES_C,
NUMOWNER, OWNERS, NUMZONE, ZONES, IERR)
CALL SBSBSET_N (SID, USEKV, BASEKV, NUMAREA, AREAS, NUMBUS, BUSES_I,
NUMOWNER, OWNERS, NUMZONE, ZONES, IERR)
Where:
Integer SID
valid bus subsystem ID. Valid bus subsystem IDs range from 0 to 11
(input).
Integer USEKV
flag to determine whether to use BASEKV values in setting the sub-
system (input).
USEKV = 0
don't use BASEKV values
USEKV = 1
use BASEKV values
Real BASEKV (2)
array of 2 elements specifying (input).
BASEKV(1)
minimum basekV limit
BASEKV(2)
maximum basekV limit
Integer NUMAREA
number of areas to set (input).
Integer AREAS (NUMAREA)
array that contains the areas to set (input).
Integer NUMBUS
number of buses to set (input).
Integer or Character*18 BUSES
(NUMBUS)
A union type array describing the network element's BUS value.
BUSES_I refers to Integer, BUSES_C refers to Character value in the
Fortran syntax. (input).
Integer NUMOWNER
number of owners to set (input).
Integer OWNERS (NUMOWNER)
array that contains the owners to set (input).
Integer NUMZONE
number of zones to set (input).
Integer ZONES (NUMZONE)
array that contains the zones to set (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid
IERR = 2
SID is not defined

---

## BSYSADD

**Python syntax**: `ierr = bsysadd(sid, usekv, basekv, numarea, areas, numbus, buses,`

Use this API to add elements to an existing bus subsystem.
The criteria used to define a bus subsystem are evaluated using an AND criteria. That is to say, if a bus kV
range, Areas and Zones are specified, to be in the bus subsystem a bus must be in the specified kV range
AND must be in one of the Areas defined AND must be in one of the Zones defined. Failure to meet ANY of
the specified criteria will remove the bus from the bus subsystem.
Adding to an existing bus subsystem with this API adds addtional AND critieria, not OR criteria, to be used
in the evaluation.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_BSYSADD SID USEKV BASEKV(1) BASEKV(2) NUMAREA AREAS(1)..AREAS(NUMAREA)
NUMBUS BUSES(1)..BUSES(NUMBUS) NUMOWNER OWNERS(1)..OWNERS(NUMOWNER)
NUMZONE ZONES(1)..ZONES(NUMZONE)
Python command syntax:
ierr = bsysadd(sid, usekv, basekv, numarea, areas, numbus, buses,
numowner, owners, numzone, zones)
Fortran command syntax:
CALL SBSBADD(SID, USEKV, BASEKV, NUMAREA, AREAS, NUMBUS, BUSES, NUMOWNER,
OWNERS, NUMZONE, ZONES, IERR)
Where:
Integer SID
valid bus subsystem ID. Valid bus subsystem IDs range from 0 to 11
(input).
Integer USEKV
flag to determine whether to use BASEKV values in setting the sub-
system (input).
USEKV = 0
don't use BASEKV values
USEKV = 1
use BASEKV values
Real BASEKV (2)
array of 2 elements specifying (input).
BASEKV(1)
minimum basekV limit
BASEKV(2)
maximum basekV limit
Integer NUMAREA
number of areas to set (input).
Integer AREAS (NUMAREA)
array that contains the areas to set (input).
Integer NUMBUS
number of buses to set (input).
Integer BUSES (NUMBUS)
array that contains the buses to set (input).
Integer NUMOWNER
number of owners to set (input).
Integer OWNERS (NUMOWNER)
array that contains the owners to set (input).
Integer NUMZONE
number of zones to set (input).
Integer ZONES (NUMZONE)
array that contains the zones to set (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid

---

## BSYSDEF

**Python syntax**: `ierr = bsysdef(sid, defined)`

Use this API to set the definition of a bus subsystem. This can be used to toggle a particular bus subsystem
on or off.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_BSYSDEF SID DEFINED
Python command syntax:
ierr = bsysdef(sid, defined)
Fortran command syntax:
CALL SBSBSETDEF(SID, DEFINED, IERR)
Where:
Integer SID
valid bus subsystem ID. Valid bus subsystem IDs range from 0 to 11
(input).
Integer DEFINED
flag used to mark the bus subsystem as undefined/defined (input).
DEFINED = 0
mark the bus subsystem as undefined
DEFINED = 1
mark the bus subsystem as defined
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid

---

## BSYSDELO

**Python syntax**: `ierr = bsysdelo(sid, busnum)`

Use this API to delete a single bus from a bus subsystem.
This API routine was first introduced in release 33.4.0.
Batch command syntax:
BAT_BSYSDELO SID BUSNUM
Python command syntax:
ierr = bsysdelo(sid, busnum)
Fortran command syntax:
CALL SBSBDELO(SID, BUSNUM, IERR)
Where:
Integer SID
valid bus subsystem ID. Valid bus subsystem IDs range from 0 to 11
(input).
Integer BUSNUM
bus number to delete from the subsystem (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid
IERR = 2
bus subsystem is not defined
IERR = 3
no buses defined in subsystem
IERR = 4
BUSNUM doesn't exist in subsystem

---

## BSYSINIT

**Python syntax**: `ierr = bsysinit(sid)`

Use this API to initialize or re-initialize a bus subsystem.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_BSYSINIT SID
Python command syntax:
ierr = bsysinit(sid)
Fortran command syntax:
CALL SBSBCREATE(SID, IERR)
Where:
Integer SID
valid bus subsystem ID. Valid bus subsystem IDs range from 0 to 11
(input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid

---

## BSYSMEM

**Python syntax**: `ierr = bsysmem(sid, sfile)`

Use this API to replicate the specified bus subsystem in a bus subsystem file. This bus subsystem file may
then be recalled at a later time to restore the specified bus subsystem.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_BSYSMEM  SID  SFILE
Python command syntax:
ierr = bsysmem(sid, sfile)
Fortran command syntax:
CALL SBSBSMEM(SID, SFILE, IERR)
Where:
Integer SID
a valid bus subsystem id. Valid bus subsystem ids range from 0 to 11
(input).
Character*260 SFILE
bus subsystem filename (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid
IERR = 2
error opening SFILE

---

## BSYSO

**Python syntax**: `ierr = bsyso(sid, busnum)`

Use this API to build a bus subsystem one bus at a time.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_BSYSO SID BUSNUM
Python command syntax:
ierr = bsyso(sid, busnum)
Fortran command syntax:
CALL SBSBSETO(SID, BUSNUM, IERR)
Where:
Integer SID
valid bus subsystem ID. Valid bus subsystem IDs range from 0 to 11
(input).
Integer BUSNUM
bus number to add to subsystem (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid
IERR = 2
Bus subsystem contains other elements, not
just buses

---

## BSYSRCL

**Python syntax**: `ierr = bsysrcl(sid, sfile)`

Use this API to recall a specified bus subsystem saved in a bus subsystem file.
This API routine was first introduced in release 28.0.0.
Batch command syntax:
BAT_BSYSRCL SID SFILE
Python command syntax:
ierr = bsysrcl(sid, sfile)
Fortran command syntax:
CALL SBSBSRCL(SID, SFILE, IERR)
Where:
Integer SID
a valid bus subsystem id. Valid bus subsystem ids range from 0 to 11
(input).
Character*260 SFILE
bus subsystem filename (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid
IERR = 2
error opening SFILE
IERR = 3
not a valid bus subsystem file
IERR = 4
items in bus subsystem file not found in
working case

---

## OSYS

**Python syntax**: `ierr = osys(sid, num, owners)`

9.3. Owner Subsystems
Use this API to define an owner subsystem.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OSYS SID NUM OWNERS(1) .. OWNERS(NUM)
Python command syntax:
ierr = osys(sid, num, owners)
Fortran command syntax:
CALL SBSOSET(SID, NUM, OWNERS, IERR)
Where:
Integer SID
valid owner subsystem ID. Valid owner subsystem IDs range from 0
to 11 (input).
Integer NUM
number of owners to set (input).
Integer OWNERS (NUM)
array that contains the owners to set (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid
IERR = 2
SID is not defined

---

## OSYSDEF

**Python syntax**: `ierr = osysdef(sid, defined)`

Use this API to set the definition of an owner subsystem. This can be used to toggle a particular owner sub-
system on or off.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_OSYSDEF  SID  DEFINED
Python command syntax:
ierr = osysdef(sid, defined)
Fortran command syntax:
CALL SBSOSETDEF(SID, DEFINED, IERR)
Where:
Integer SID
a valid owner subsystem ID. Valid owner subsystem IDs range from 0
to 11 (input).
Integer DEFINED
flag to mark the owner subsystem as undefined/defined (input).
DEFINED = 0
mark the owner subsystem as undefined
DEFINED = 1
mark the owner subsystem as defined
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid

---

## OSYSINIT

**Python syntax**: `ierr = osysinit(sid)`

Use this API to initialize or re-initialize an owner subsystem.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_OSYSINIT  SID
Python command syntax:
ierr = osysinit(sid)
Fortran command syntax:
CALL SBSOCREATE(SID, IERR)
Where:
Integer SID
a valid owner subsystem ID. Valid owner subsystem IDs range from 0
to 11 (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid

---

## ZSYS

**Python syntax**: `ierr = zsys(sid, num, zones)`

9.4. Zone Subsystems
Use this API to define a zone subsystem.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_ZSYS SID NUM ZONES(1) .. ZONES(NUM)
Python command syntax:
ierr = zsys(sid, num, zones)
Fortran command syntax:
CALL SBSZSET(SID, NUM, ZONES, IERR)
Where:
Integer SID
valid zone subsystem ID. Valid zone subsystem IDs range from 0 to
11 (input).
Integer NUM
number of zones to set (input).
Integer ZONES (NUM)
array that contains the zones to set (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid
IERR = 2
SID is not defined

---

## ZSYSDEF

**Python syntax**: `ierr = zsysdef(sid, defined)`

Use this API to set the definition of an zone subsystem. This can be used to toggle a particular zone subsys-
tem on or off.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_ZSYSDEF  SID  DEFINED
Python command syntax:
ierr = zsysdef(sid, defined)
Fortran command syntax:
CALL SBSZSETDEF(SID, DEFINED, IERR)
Where:
Integer SID
a valid zone subsystem ID. Valid zone subsystem IDs range from 0 to
11 (input).
Integer DEFINED
flag to mark the zone subsystem as undefined/defined (input).
DEFINED = 0
mark the zone subsystem as undefined
DEFINED = 1
mark the zone subsystem as defined
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid

---

## ZSYSINIT

**Python syntax**: `ierr = zsysinit(sid)`

Use this API to initialize or re-initialize a zone subsystem.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_ZSYSINIT  SID
Python command syntax:
ierr = zsysinit(sid)
Fortran command syntax:
CALL SBSZCREATE(SID, IERR)
Where:
Integer SID
a valid zone subsystem ID. Valid zone subsystem IDs range from 0 to
11 (input).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
SID is not valid
Chapter 10
Diagram View
This chapter defines API routines that are used to manipulate Slider Diagrams in the interface. They will elicit
no action if a GUI is not present when invoked.
10.1. CHANGEDIAGCONTOUR
Use this API to change the contour parameters for the contour in the active Slider diagram in the GUI. Re-
quires a current network case.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_CHANGEDIAGCONTOUR ELEMENT QUANTITY METHOD COLOR ENABLE RES INFLUENCE
BOUND MAX MIN
Python command syntax:
changediagcontour(element, quantity, method, color, enable, res,
influence, bound, max, min)
Fortran command syntax:
CALL CHANGEDIAGCONTOUR(ELEMENT, QUANTITY, METHOD, COLOR, ENABLE, RES,
INFLUENCE, BOUND, MAX, MIN)
Where:
Integer ELEMENT
item to be contoured e.g. Buses, branches, machines (input).
ELEMENT = 1
bus
ELEMENT = 2
branch
ELEMENT = 3
machine
Integer QUANTITY
element quantity to generate the contour on (input).
Integer METHOD
algorithm used to generate the contour (input).
METHOD = 1
linear method
METHOD = 2
linear approximation method
METHOD = 3
quad tree method
Integer COLOR
color gradiant to use for the contour (input).
COLOR = 0
red scale
COLOR = 1
green scale
COLOR = 2
blue scale
COLOR = 3
gray scale
COLOR = 4
blue/low to red/high
COLOR = 5
red/low to blue/high
Integer ENABLE
"switch" used to toggle the contour on/off (input).
ENABLE = 0
off
ENABLE = 1
on
Real RES
resolution of the contour (10 to 2000). A higher resolution will result
in greater computation times. (input).
Real INFLUENCE
influence range (1 to 100). A larger range will result in greater blend-
ing. (input).
Real BOUND
value that controls how far beyond the outermost ELEMENTs on the
diagram the contour extends (input).
Real MAX
maximum "quantity" value associated with the "high" color (input).
Real MIN
minimum "quantity" value associated with the "low" color (input).
10.2. CHECKDIAGFILE
Use this API to check the active Slider Diagram in the GUI against the current network case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_CHECKDIAGFILE
Python command syntax:
checkdiagfile()
Fortran command syntax:
CALL CHECKDIAGFILE
10.3. CLOSEDIAGFILE
Use this API to close the active Slider Diagram in the GUI without prompting to save the Diagram.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_CLOSEDIAGFILE
Python command syntax:
closediagfile()
Fortran command syntax:
CALL CLOSEDIAGFILE
10.4. DELETEDIAGCONTOUR
Use this API to delete the contour from the active Slider Diagram in the GUI.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_DELETEDIAGCONTOUR
Python command syntax:
deletediagcontour()
Fortran command syntax:
CALL DELETEDIAGCONTOUR
10.5. ENABLEDIAGCONTOUR
Use this API to specify the contour parameters and display a contour in the active Slider Diagram in the
GUI. Requires a current network case.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_ENABLEDIAGCONTOUR ELEMENT QUANTITY METHOD COLOR ENABLE RES INFLUENCE
BOUND MAX MIN
Python command syntax:
enablediagcontour(element, quantity, method, color, enable, res,
influence, bound, max, min)
Fortran command syntax:
CALL ENABLEDIAGCONTOUR(ELEMENT, QUANTITY, METHOD, COLOR, ENABLE, RES,
INFLUENCE, BOUND, MAX, MIN)
Where:
Integer ELEMENT
item to be contoured e.g. Buses, branches, machines (input).
ELEMENT = 1
Bus
ELEMENT = 2
Branch
ELEMENT = 3
Machine
Integer QUANTITY
element quantity to generate the contour on (input).
Integer METHOD
algorithm used to generate the contour (input).
METHOD = 1
Linear method
METHOD = 2
Linear approximation method
METHOD = 3
Quad tree method
Integer COLOR
color gradiant to use for the contour (input).
COLOR = 0
Red scale
COLOR = 1
Green scale
COLOR = 2
Blue scale
COLOR = 3
Gray scale
COLOR = 4
Blue/low to Red/high
COLOR = 5
Red/low to Blue/high
Integer ENABLE
"switch" used to toggle the contour on/off (input).
ENABLE = 0
Off
ENABLE = 1
On
Real RES
is the resolution of the contour (10 to 2000). A higher resolution will
result in greater computation times. (input).
Real INFLUENCE
influence range (1 to 100). A larger range will result in greater blend-
ing. (input).
Real BOUND
a value that controls how far beyond the outermost ELEMENTs on the
diagram the contour extends (input).
Real MAX
maximum "quantity" value associated with the "high" color (input).
Real MIN
minimum "quantity" value associated with the "low" color (input).
10.6. EXPORTBUSLOCFILE
This API routine is obsolete. It has been replaced by the API routine  exportbuslocfile_2 .
Use this API to export the bus location from the active Slider Diagram in the GUI to a file.
This API routine was first introduced in release 30.2.0.
Batch command syntax:
BAT_EXPORTBUSLOCFILE BUSLOCFILE
Python command syntax:
exportbuslocfile(buslocfile)
Fortran command syntax:
CALL EXPORTBUSLOCFILE(BUSLOCFILE)
Where:
Character*260 BUSLOCFILE
name of the Bus Location Data File to be written (input).
10.7. EXPORTBUSLOCFILE_2
Use this API to export the bus location from the active Slider Diagram in the GUI to a file.
This API routine was first introduced in release 34.8.0 and 35.1.0.
Batch command syntax:
BAT_EXPORTBUSLOCFILE_2 BUSLOCFILE EXPORTGEO
Python command syntax:
exportbuslocfile_2(buslocfile, exportgeo)
Fortran command syntax:
CALL EXPORTBUSLOCFILE_2(BUSLOCFILE, EXPORTGEO)
Where:
Character*260 BUSLOCFILE
name of the Bus Location Data File to be written (input).
Integer EXPORTGEO
export geophysical coordinates or Cartesian coordinates (input; 1 by
default).
ExportGeo = 0
export in Cartesian coordinates
ExportGeo = 1
export in geophysical coordinates
10.8. EXPORTIMAGEFILE
This API routine is obsolete. It has been replaced by the API routine  exportimagefile_2 .
Use this API to export an image of the active Slider Diagram in the GUI to a file.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_EXPORTIMAGEFILE  TYPE IMAGEFILE QUALITY
Python command syntax:
exportimagefile(type, imagefile, quality)
Fortran command syntax:
CALL EXPORTIMAGEFILE(TYPE, IMAGEFILE, QUALITY)
Where:
Integer TYPE
type of image to export (input).
Type = 1
Bitmap
Type = 2
JPEG
Type = 3
PNG
Type = 4
GIF
Type = 5
TIF
Character*260 IMAGEFILE
name of the image file to be written (input).
Integer QUALITY
a value, between 1 and 100, used to control the quality of the ex-
ported image if TYPE = 2 (input).
10.9. EXPORTIMAGEFILE_2
Use this API to export an image of the active Slider Diagram in the GUI to a file.
This API routine was first introduced in release 35.3.0.
Batch command syntax:
BAT_EXPORTIMAGEFILE_2 TYPE IMAGEFILE QUALITY WIDTH HEIGHT SCALE X Y
Python command syntax:
exportimagefile_2(type, imagefile, quality, width, height, scale, x, y)
Fortran command syntax:
CALL EXPORTIMAGEFILE_2(TYPE, IMAGEFILE, QUALITY, WIDTH, HEIGHT, SCALE, X,
Y)
Where:
Integer TYPE
type of image to export (input).
Type = 1
Bitmap
Type = 2
JPEG
Type = 3
PNG
Type = 4
GIF
Type = 5
TIF
Character*260 IMAGEFILE
name of the image file to be written (input).
Integer QUALITY
a value, between 1 and 100, used to control the quality of the ex-
ported image if TYPE = 2 (input).
Integer WIDTH
width of the image to capture in pixels (input).
Integer HEIGHT
height of the image to capture in pixels (input).
real SCALE
scale at wich to capture the image. (input).
real X
x location on the diagram that will be the center of the image (in-
put).
real Y
y location on the diagram that will be the center of the image (in-
put).
10.10. EXPORTIMAGEFILE_3
Use this API to export an image of the active Slider Diagram by defining extents of the bounding box of the
image capture area in Slider Diagram units.
This API routine was first introduced in release 35.3.0.
Batch command syntax:
BAT_EXPORTIMAGEFILE_3  TYPE IMAGEFILE QUALITY TOP RIGHT BOTTOM LEFT SCALE
Python command syntax:
exportimagefile_3(type, imagefile, quality, top, right, bottom, left,
scale)
Fortran command syntax:
CALL EXPORTIMAGEFILE_3(TYPE, IMAGEFILE, QUALITY, TOP, RIGHT, BOTTOM, LEFT,
SCALE)
Where:
Integer TYPE
type of image to export (input).
Type = 1
Bitmap
Type = 2
JPEG
Type = 3
PNG
Type = 4
GIF
Type = 5
TIF
Character*260 IMAGEFILE
Name of the image file to be written (input).
Integer QUALITY
A value, between 1 and 100, used to control the quality of the ex-
ported image if TYPE = 2 (input).
real TOP
The top extent of the bounding box used to define the image capture
area, in Slider Diagram units. (input).
real RIGHT
The right extent of the bounding box used to define the image cap-
ture area, in Slider Diagram units. (input).
real BOTTOM
The bottom extent of the bounding box used to define the image
capture area, in Slider Diagram units. (input).
real LEFT
The left extent of the bounding box used to define the image capture
area, in Slider Diagram units. (input).
real SCALE
Scale at which capture the image. (input).
10.11. GEXMBUS
Use this API to create a GEXM/GOUT display of a bus in an active Slider diagram in the GUI. Requires a cur-
rent network case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_GEXMBUS BUS
Python command syntax:
gexmbus(bus)
Fortran command syntax:
CALL GEXMBUS(BUS)
Where:
Integer BUS
bus number of the bus for which to create the GEXM display (input).
10.12. GROWBUS
Use this API to GROW a bus in an active Slider diagram in the GUI. Requires a current network case.
This API routine was first introduced in release 30.1.0.
Batch command syntax:
BAT_GROWBUS BUSNUMBER XPOSITION YPOSITION
Python command syntax:
growbus(busnumber, xposition, yposition)
Fortran command syntax:
CALL GROWBUS(BUSNUMBER, XPOSITION, YPOSITION)
Where:
Integer BUSNUMBER
bus number of the bus to GROW (no default) (input).
Real XPOSITION
X coordinate of the bus on the Slider diagram (input).
Real YPOSITION
Y coordinate of the bus on the Slider diagram (input).
10.13. GROWBUSLEVELS
Use this API to GROW a bus and all the connected buses up to the specified number of levels away in an ac-
tive Slider diagram in the GUI. Requires a current network case.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_GROWBUSLEVELS BUSNUMBER XPOSITION YPOSITION NUMLEVELS
Python command syntax:
growbuslevels(busnumber, xposition, yposition, numlevels)
Fortran command syntax:
CALL GROWBUSLEVELS(BUSNUMBER, XPOSITION, YPOSITION, NUMLEVELS)
Where:
Integer BUSNUMBER
bus number of the bus to GROW (no default) (input).
Real XPOSITION
X coordinate of the bus on the Slider diagram (input).
Real YPOSITION
Y coordinate of the bus on the Slider diagram (input).
Integer NUMLEVELS
number of levels; include all buses up to this number of connections
from BUSNUMBER in the GROW operation (no default) (input).
10.14. GROWDIAGRAM
This API routine is obsolete. It has been replaced by the API routine  growdiagram_2 .
Use this API to GROW a bus and all the connected buses in an active Slider diagram in the GUI. Requires a
current network case.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_GROWDIAGRAM NUMLEVELS ITEMCOUNT ITEMLIST XPOSITION YPOSITION
Python command syntax:
growdiagram(numlevels, itemcount, itemlist, xposition, yposition)
Fortran command syntax:
CALL GROWDIAGRAM(NUMLEVELS, ITEMCOUNT, ITEMLIST, XPOSITION, YPOSITION)
Where:
Integer NUMLEVELS
number of levels; include all buses up to this number of connections
from each item in ITEMLIST in the GROW operation. A value of -1 can
be used to grow all buses (subsystem and in-service options still ap-
ply), however attempting to lay out several hundred buses or more
will take a very large amount of time to complete as PSSE attempts to
calculate best positions for each bus. It is still recommended that the
user only grow several levels at once (input).
Integer ITEMCOUNT
number of items in ITEMLIST. ITEMCOUNT can be 0 if NUMLEVELS is
-1. Under this condition diagram growth will start at an arbitrary bus
(input; 0 by default).
Character*40 ITEMLIST (ITEM-
COUNT)
list of items to grow. Each item is given by its generated map string
(input).
Real XPOSITION
X coordinate of the first bus on the Slider diagram (input).
Real YPOSITION
X coordinate of the first bus on the Slider diagram (input).
10.15. GROWDIAGRAM_2
Use this API to GROW a bus and all the connected buses in an active Slider diagram in the GUI. Requires a
current network case.
This API routine was first introduced in release 34.3.0.
Batch command syntax:
BAT_GROWDIAGRAM_2 NUMLEVELS ITEMCOUNT ITEMLIST XPOSITION YPOSITION
EXCLUDELIST
Python command syntax:
growdiagram_2(numlevels, itemcount, itemlist, xposition, yposition,
excludelist)
Fortran command syntax:
CALL GROWDIAGRAM_2(NUMLEVELS, ITEMCOUNT, ITEMLIST, XPOSITION, YPOSITION,
EXCLUDELIST)
Where:
Integer NUMLEVELS
number of levels; include all buses up to this number of connections
from each item in ITEMLIST in the GROW operation. A value of -1 can
be used to grow all buses (subsystem and in-service options still ap-
ply), however attempting to lay out several hundred buses or more
will take a very large amount of time to complete as PSSE attempts to
calculate best positions for each bus. It is still recommended that the
user only grow several levels at once (input).
Integer ITEMCOUNT
number of items in ITEMLIST. ITEMCOUNT can be 0 if NUMLEVELS is
-1. Under this condition diagram growth will start at an arbitrary bus
(input; 0 by default).
Character*40 ITEMLIST (ITEM-
COUNT)
list of items to grow. Each item is given by its generated map string
(input).
Real XPOSITION
X coordinate of the first bus on the Slider diagram (input).
Real YPOSITION
X coordinate of the first bus on the Slider diagram (input).
integer EXCLUDELIST (13)
array of 13 elements specifying list of element types to exclude from
the grow operation(input).
EXCLUDELIST(1)
Exclude machines (0 by default)
EXCLUDELIST(1) = 0
disabled
EXCLUDELIST(1) = 1
enabled
EXCLUDELIST(2)
Exclude loads (0 by default)
EXCLUDELIST(2) = 0
disabled
EXCLUDELIST(2) = 1
enabled
EXCLUDELIST(3)
Exclude fixed shunts (0 by default)
EXCLUDELIST(3) = 0
disabled
EXCLUDELIST(3) = 1
enabled
EXCLUDELIST(4)
Exclude switched shunts (0 by default)
EXCLUDELIST(4) = 0
disabled
EXCLUDELIST(4) = 1
enabled
EXCLUDELIST(5)
Exclude induction machines (0 by default)
EXCLUDELIST(5) = 0
disabled
EXCLUDELIST(5) = 1
enabled
EXCLUDELIST(6)
Exclude AC branches (0 by default)
EXCLUDELIST(6) = 0
disabled
EXCLUDELIST(6) = 1
enabled
EXCLUDELIST(7)
Exclude 2 winding transformers (0 by de-
fault)
EXCLUDELIST(7) = 0
disabled
EXCLUDELIST(7) = 1
enabled
EXCLUDELIST(8)
Exclude 3 winding transformers (0 by de-
fault)
EXCLUDELIST(8) = 0
disabled
EXCLUDELIST(8) = 1
enabled
EXCLUDELIST(9)
Exclude system switching devices (0 by de-
fault)
EXCLUDELIST(9) = 0
disabled
EXCLUDELIST(9) = 1
enabled
EXCLUDELIST(10)
Exclude DC lines (0 by default)
EXCLUDELIST(10) = 0
disabled
EXCLUDELIST(10) = 1
enabled
EXCLUDELIST(11)
Exclude VSC DC lines (0 by default)
EXCLUDELIST(11) = 0
disabled
EXCLUDELIST(11) = 1
enabled
EXCLUDELIST(12)
Exclude N-term DC lines (0 by default)
EXCLUDELIST(12) = 0
disabled
EXCLUDELIST(12) = 1
enabled
EXCLUDELIST(13)
Exclude FACTS devices (0 by default)
EXCLUDELIST(13) = 0
disabled
EXCLUDELIST(13) = 1
enabled
10.16. GROWSTATION
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_GROWSTATION STATIONNUM
Python command syntax:
growstation(stationnum)
Fortran command syntax:
CALL GROWSTATION(STATIONNUM)
Where:
Integer STATIONNUM
substation number (input).
10.17. GRPG
Use this API to produce a GRPG report in the active Slider diagram in the GUI.
This API routine was first introduced in release 30.3.3.
Batch command syntax:
BAT_GRPG IMAGEFILE DUMFILE
Python command syntax:
ierr = grpg(imagefile, dumfile)
Fortran command syntax:
CALL GRPGAPI(IMAGEFILE, DUMFILE, IERR)
Where:
Character*260 IMAGEFILE
name of the GRPG file to be used (input).
Character*260 DUMFILE
dummy filename; this should be initialized to " " (input).
Integer IERR
error code (output).
10.18. IMPORTDRAWFILE
Use this API to import a Draw Data File into an active Slider diagram in the GUI.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_IMPORTDRAWFILE DRAWFILE
Python command syntax:
importdrawfile(drawfile)
Fortran command syntax:
CALL IMPORTDRAWFILE(DRAWFILE)
Where:
Character*260 DRAWFILE
name of an existing Draw Data File, .drw (input).
10.19. IMPORTIMAGEFILE
Use this API to import an image into the background layer of the active Slider diagram in the GUI.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_IMPORTIMAGEFILE IMAGEFILE
Python command syntax:
importimagefile(imagefile)
Fortran command syntax:
CALL IMPORTIMAGEFILE(IMAGEFILE)
Where:
Character*260 IMAGEFILE
name of the image file to be imported (input).
10.20. NEWDIAGFILE
Use this API to open a new Slider diagram in the GUI.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_NEWDIAGFILE
Python command syntax:
newdiagfile()
Fortran command syntax:
CALL NEWDIAGFILE
10.21. NEXTDIAGFILEDATASET
This API is used to display the next element in the active data set on the active Slider diagram. Currently,
this API is only used with ACCC results.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_NEXTDIAGFILEDATASET
Python command syntax:
nextdiagfileset()
Fortran command syntax:
CALL NEXTDIAGFILEDATASET
10.22. OPENACCFILE
This API routine is obsolete. It has been replaced by the API routine  openaccfile_2 .
This API is used to open an existing ACC results file for displaying results on diagram.
This API routine was first introduced in release 33.1.0.
Batch command syntax:
BAT_OPENACCFILE NBASERATE NCNTGRATE FPERRATE SZFILENAME
Python command syntax:
openaccfile(nbaserate, ncntgrate, fperrate, szfilename)
Fortran command syntax:
CALL OPENACCFILE(NBASERATE, NCNTGRATE, FPERRATE, SZFILENAME)
Where:
Integer NBASERATE
base case rating to use for results display (input).
nBaseRate = 1
RateA
nBaseRate = 2
RateB
nBaseRate = 3
RateC
Integer NCNTGRATE
contingency case rating to use for results display (input).
nCntgRate = 1
RateA
nCntgRate = 2
RateB
nCntgRate = 3
RateC
Real FPERRATE
loading percentage to use for results display (input).
Character*260 SZFILENAME
ACC file to open (input).
10.23. OPENACCFILE_2
This API is used to open an existing ACC results file for displaying results on diagram.
This API routine was first introduced in release 33.2.0.
Batch command syntax:
BAT_OPENACCFILE_2 NBASERATE NCNTGRATE NBASEVOLTLIM NCNTGVOLTLIM FPERRATE
SZFILENAME
Python command syntax:
openaccfile_2(nbaserate, ncntgrate, nbasevoltlim, ncntgvoltlim, fperrate,
szfilename)
Fortran command syntax:
CALL OPENACCFILE_2(NBASERATE, NCNTGRATE, NBASEVOLTLIM, NCNTGVOLTLIM,
FPERRATE, SZFILENAME)
Where:
Integer NBASERATE
base case rating to use for results display (input).
nBaseRate = 1
RateA
nBaseRate = 2
RateB
nBaseRate = 3
RateC
Integer NCNTGRATE
contingency case rating to use for results display (input).
nCntgRate = 1
RateA
nCntgRate = 2
RateB
nCntgRate = 3
RateC
Integer NBASEVOLTLIM
base case voltage limit for results display (input).
nBaseVoltLim = 1
Don't use the limit
nBaseVoltLim = 2
Use the limit
Integer NCNTGVOLTLIM
contingencyt case voltage limit for results display (input).
nCntgVoltLim = 1
don't use the limit
nCntgVoltLim = 2
use the limit
Real FPERRATE
loading percentage to use for results display (input).
Character*260 SZFILENAME
ACC file to open (input).
10.24. OPENACCFILE_3
This API is used to open an existing ACC results file for displaying results on diagram.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_OPENACCFILE_3 SETSCOPE NBASERATE NCNTGRATE NBASEVOLTLIM NCNTGVOLTLIM
FPERRATE SZFILENAME
Python command syntax:
openaccfile_3(setscope, nbaserate, ncntgrate, nbasevoltlim, ncntgvoltlim,
fperrate, szfilename)
Fortran command syntax:
CALL OPENACCFILE_3(SETSCOPE, NBASERATE, NCNTGRATE, NBASEVOLTLIM,
NCNTGVOLTLIM, FPERRATE, SZFILENAME)
Where:
Integer SETSCOPE
scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer NBASERATE
base case rating to use for results display (input).
nBaseRate = 1
RateA
nBaseRate = 2
RateB
nBaseRate = 3
RateC
Integer NCNTGRATE
contingency case rating to use for results display (input).
nCntgRate = 1
RateA
nCntgRate = 2
RateB
nCntgRate = 3
RateC
Integer NBASEVOLTLIM
base case voltage limit for results display (input).
nBaseVoltLim = 1
Don't use the limit
nBaseVoltLim = 2
Use the limit
Integer NCNTGVOLTLIM
contingencyt case voltage limit for results display (input).
nCntgVoltLim = 1
don't use the limit
nCntgVoltLim = 2
use the limit
Real FPERRATE
loading percentage to use for results display (input).
Character*260 SZFILENAME
ACC file to open (input).
10.25. OPENBUSLOCFILE
Use this API to open an existing bus location file in the GUI. The bus location file can be used to control the
placement of buses on a diagram during auto-draw and grow operations
This API routine was first introduced in release 30.0.1.
Batch command syntax:
BAT_OPENBUSLOCFILE BUSLOCFILE
Python command syntax:
openbuslocfile(buslocfile)
Fortran command syntax:
CALL OPENBUSLOCFILE(BUSLOCFILE)
Where:
Character*260 BUSLOCFILE
name of existing Bus Location Data File (input).
10.26. OPENDIAGFILE
Use this API to open an existing Slider diagram in the GUI.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_OPENDIAGFILE SFILE
Python command syntax:
opendiagfile(sfile)
Fortran command syntax:
CALL OPENDIAGFILE(SFILE)
Where:
Character*260 SFILE
error code (output).
IERR = 0
no error occured
IERR = 1
error opening the diagram file
10.27. PREVDIAGFILEDATASET
This API is used to display the previous element in the active data set on the active Slider diagram. Current-
ly, this API is only used with ACCC results.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_PREVDIAGFILEDATASET
Python command syntax:
prevdiagfiledataset()
Fortran command syntax:
CALL PREVDIAGFILEDATASET
10.28. PRINTDIAGFILE
This API routine is obsolete. It has been replaced by the API routine  printdiagfile_2 .
Use this API to print the active Slider diagram in the GUI.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_PRINTDIAGFILE SDEV COPIES ORIENT
Python command syntax:
printdiagfile(sdev, copies, orient)
Fortran command syntax:
CALL PRINTDIAGFILE(SDEV, COPIES, ORIENT)
Where:
Character*260 SDEV
name of valid attached Windows printer (input).
Integer COPIES
number of copies to print (input).
Integer ORIENT
orientation (input).
orient = 1
Portrait
orient = 2
Landscape
10.29. PRINTDIAGFILE_2
Use this API to print the active Slider diagram in the GUI.
This API routine was first introduced in release 35.3.0.
Batch command syntax:
BAT_PRINTDIAGFILE_2 PAGESETUP VIEWSETUP SDEV FILENAME
Python command syntax:
printdiagfile_2(pagesetup, viewsetup, sdev, filename)
Fortran command syntax:
CALL PRINTDIAGFILE_2(PAGESETUP, VIEWSETUP, SDEV, FILENAME)
Where:
Integer PAGESETUP (2)
array of 2 elements specifying print options(input).
PAGESETUP(1)
number of copies to print (alias is copies) (1
by default)
PAGESETUP(2)
orientation (alias is orient) (1 by default)
PAGESETUP(2) = 1
Portrait
PAGESETUP(2) = 2
Landscape
Real VIEWSETUP (5)
array of 5 elements specifying view setup options(input).
VIEWSETUP(1)
left extent of view to print (alias is xmin)
VIEWSETUP(2)
bottom extent of view to print (alias is ymin)
VIEWSETUP(3)
right extent of view to print (alias is xmax)
VIEWSETUP(4)
top extent of view to print (alias is ymax)
VIEWSETUP(5)
scale to print view at, 0.0 to fit view extents
to a single page (alias is scale) (0.0 by de-
fault)
Character*260 SDEV
name of valid attached Windows printer (input).
character*260 FILENAME
name of a file to save the print to, if printing to a file.This parameter
is not written out during the recording of the API from the PSSE GUI
due to dependencies on the print device. (input).
10.30. REFRESHDIAGCONTOUR
Use this API to refresh the contour in the active Slider diagram in the GUI. Requires a current network case.
This API would be used in an automation file to force a contour refresh that wouldn't normally take place
until the automation file completed.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_REFRESHDIAGCONTOUR
Python command syntax:
refreshdiagcontour()
Fortran command syntax:
CALL REFRESHDIAGCONTOUR
10.31. REFRESHDIAGFILE
Use this API to refresh the results and styles in the active Slider diagram in the GUI. It requires a current
network case. This API would be used in an automation file to force a results refresh that wouldn't normally
take place until the automation file completed.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_REFRESHDIAGFILE
Python command syntax:
refreshdiagfile()
Fortran command syntax:
CALL REFRESHDIAGFILE
10.32. RENUMDIAGFILE
Use this API to renumber buses in the active Slider diagram in the GUI.
This API routine was first introduced in release 30.2.1.
Batch command syntax:
BAT_RENUMDIAGFILE TRNFILE
Python command syntax:
renumdiagfile(trnfile)
Fortran command syntax:
CALL RENUMDIAGFILE(TRNFILE)
Where:
Character*260 TRNFILE
name of Bus Number Translation File (input).
10.33. SAVEDIAGFILE
Use this API to save the active Slider diagram in the GUI.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SAVEDIAGFILE SFILE
Python command syntax:
savediagfile(sfile)
Fortran command syntax:
CALL SAVEDIAGFILE(SFILE)
Where:
Character*260 SFILE
name of file to save the Slider diagram in (input).
10.34. SETDIAGAUTOFILE
Use this API to specify an automation file that is run each time results are updated on the active Slider dia-
gram.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SETDIAGAUTOFILE AUTONAME
Python command syntax:
setdiagautofile(autoname)
Fortran command syntax:
CALL SETDIAGAUTOFILE(AUTONAME)
Where:
Character*260 AUTONAME
name of the automation file (input).
10.35. SETDIAGFONT
Use this API to specify the default text font in the active Slider diagram.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SETDIAGFONT FNTSIZ FNTWGT FNTNAM
Python command syntax:
setdiagfont(fntsiz, fntwgt, fntnam)
Fortran command syntax:
CALL SETDIAGFONT(FNTSIZ, FNTWGT, FNTNAM)
Where:
Integer FNTSIZ
font point size (input).
Integer FNTWGT
font weight (input).
character*260 FNTNAM
name of the font family (input).
10.36. SETDIAGPREC
This API routine is obsolete. It has been replaced by the API routine  setdiagprec_2 .
Use this API to specify the precision of results displayed in Slider diagrams.
This API routine was first introduced in release 30.1.0.
Batch command syntax:
BAT_SETDIAGPREC DIAGPREC
Python command syntax:
setdiagprec(diagprec)
Fortran command syntax:
CALL SETDIAGPREC(DIAGPREC)
Where:
Integer DIAGPREC (8)
number of digits after the decimal point for various result types. Cur-
rently, only DIAGPREC(1) is used for power flow results; valid values
are 1 through 4 (input).
10.37. SETDIAGPREC_2
Use this API to specify the precision of results displayed in Slider Diagrams.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SETDIAGPREC_2 SETSCOP DIAGPREC(1)..DIAGPREC(8)
Python command syntax:
setdiagprec_2(setscop, diagprec)
Fortran command syntax:
CALL SETDIAGPREC_2(SETSCOP, DIAGPREC)
Where:
Integer SETSCOP
scope of the API (input).
SETSCOP = 0
defaults for new diagrams
SETSCOP = 1
defaults for new diagrams and settings for
the active diagram
SETSCOP = 2
dettings for the active diagram
Integer DIAGPREC
number of digits after the decimal point for various result types.
DIAGPREC(1) is used for power flow results, DIAGPREC(2) is used for
short circuit results, DIAGPREC(3) is used for OPF results and DIAG-
PREC(4) is used for PU values. Valid values are 1 through 4. (input).
10.38. SETDIAGPROP
This API routine is obsolete. It has been replaced by the API routine  setdiagprop_2 .
Use this API to specify basic properties in the active Slider diagram.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SETDIAGPROP UNBNDCLR(1)..UNBNDCLR(3) BNDCLR(1)..BNDCLR(3)
BKGCLR(1)..BKGCLR(3) PRTCLR(1)..PRTCLR(3) GRDCLR(1)..GRDCLR(3)
UPARWCLR(1)..UPARWCLR(3) DWNARWCLR(1)..DWNARWCLR(3) LABCLR(1)..LABCLR(3)
GRDSTYL GRDPTRN FLTVAL(1) FLTVAL(2) DBLVAL(1)..DBLVAL(10)
LOGVAL(1)..LOGVAL(6) BARCHRT LABLHIDE PRNTMODE IMGDIR
Python command syntax:
setdiagprop(unbndclr, bndclr, bkgclr, prtclr, grdclr, uparwclr, dwnarwclr,
labclr, grdstyl, grdptrn, fltval, dblval, logval, barchrt, lablhide,
prntmode, imgdir)
Fortran command syntax:
CALL SETDIAGPROP(UNBNDCLR, BNDCLR, BKGCLR, PRTCLR, GRDCLR, UPARWCLR,
DWNARWCLR, LABCLR, GRDSTYL, GRDPTRN, FLTVAL, DBLVAL, LOGVAL, BARCHRT,
LABLHIDE, PRNTMODE, IMGDIR)
Where:
Integer UNBNDCLR (3)
array of 3 elements specifying unbound item color(input).
UNBNDCLR(1)
0->255 Red component
UNBNDCLR(2)
0->255 Blue component
UNBNDCLR(3)
0->255 Green component
Integer BNDCLR (3)
array of 3 elements specifying bound item color(input).
BNDCLR(1)
0->255 Red component
BNDCLR(2)
0->255 Blue component
BNDCLR(3)
0->255 Green component
Integer BKGCLR (3)
array of 3 elements specifying background color(input).
BKGCLR(1)
0->255 Red component
BKGCLR(2)
0->255 Blue component
BKGCLR(3)
0->255 Green component
Integer PRTCLR (3)
array of 3 elements specifying item connection port color(input).
PRTCLR(1)
0->255 Red component
PRTCLR(2)
0->255 Blue component
PRTCLR(3)
0->255 Green component
Integer GRDCLR (3)
array of 3 elements specifying on-diagram layout grid color(input).
GRDCLR(1)
0->255 Red component
GRDCLR(2)
0->255 Blue component
GRDCLR(3)
0->255 Green component
Integer UPARWCLR (3)
array of 3 elements specifying active power animation arrow col-
or(input).
UPARWCLR(1)
0->255 Red component
UPARWCLR(2)
0->255 Blue component
UPARWCLR(3)
0->255 Green component
Integer DWNARWCLR (3)
array of 3 elements specifying reactive power animation arrow col-
or(input).
DWNARWCLR(1)
0->255 Red component
DWNARWCLR(2)
0->255 Blue component
DWNARWCLR(3)
0->255 Green component
Integer LABCLR (3)
array of 3 elements specifying label color(input).
LABCLR(1)
0->255 Red component
LABCLR(2)
0->255 Blue component
LABCLR(3)
0->255 Green component
Integer GRDSTYL
grid style (input).
GRDSTYL = 0
Dotted
GRDSTYL = 1
Lined
Integer GRDPTRN
grid pattern (input).
Real FLTVAL (2)
array of 2 elements specifying (input).
FLTVAL(1)
grid point size
FLTVAL(2)
default line width in pixels
Real DBLVAL (10)
array of 10 elements specifying (input).
DBLVAL(1)
maximum zoom factor x 100, i.e. 10=1000%
zoom
DBLVAL(2)
minimum zoom factor
DBLVAL(3)
zoom increment
DBLVAL(4)
zoom at which to hide selection handles
DBLVAL(5)
zoom at which to hide text
DBLVAL(6)
zoom at which to hide grid
DBLVAL(7)
multi-page print scaling
DBLVAL(8)
pan distance
DBLVAL(9)
grid spacing
DBLVAL(10)
grid snap distance
Integer LOGVAL (6)
array of 6 elements specifying Each element has only two possible
values. 0 = FALSE and 1 = TRUE. The elements are as follows(input).
LOGVAL(1)
no upside down text
LOGVAL(2)
high quality printing
LOGVAL(3)
display tooltips
LOGVAL(4)
stipple grid
LOGVAL(5)
hide unbound network items
LOGVAL(6)
display filled busbars
Integer BARCHRT
Two-winding transformer bar chart display side (input).
BARCHRT = 0
high current loading side
BARCHRT = 1
low current loading side
BARCHRT = 2
both sides
Integer LABLHIDE
Label hide mode (input).
LABLHIDE = 0
show all labels and results
LABLHIDE = 1
hide results
LABLHIDE = 2
hide all labels and results
Integer PRNTMODE
Printing mode (input).
PRNTMODE = 0
as seen on the screen, WYSIWYG
PRNTMODE = 1
fit the whole diagram on the page
PRNTMODE = 2
multi-page
Character*260 IMGDIR
name of directory where image files for this diagram are stored (in-
put).
10.39. SETDIAGPROP_2
This API routine is obsolete. It has been replaced by the API routine  setdiagprop_3 .
Use this API to specify basic properties in the active Slider diagram.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SETDIAGPROP_2 BKGCLR(1)..BKGCLR(3) PRTCLR(1)..PRTCLR(3)
GRDCLR(1)..GRDCLR(3) UPARWCLR(1)..UPARWCLR(3) DWNARWCLR(1)..DWNARWCLR(3)
LABCLR(1)..LABCLR(3) GRDSTYL GRDPTRN FLTVAL(1) FLTVAL(2)
DBLVAL(1)..DBLVAL(10) LOGVAL(1)..LOGVAL(6) LABLHIDE PRNTMODE IMGDIR
Python command syntax:
setdiagprop_2(bkgclr, prtclr, grdclr, uparwclr, dwnarwclr, labclr,
grdstyl, grdptrn, fltval, dblval, logval, lablhide, prntmode, imgdir)
Fortran command syntax:
CALL SETDIAGPROP_2(BKGCLR, PRTCLR, GRDCLR, UPARWCLR, DWNARWCLR, LABCLR,
GRDSTYL, GRDPTRN, FLTVAL, DBLVAL, LOGVAL, LABLHIDE, PRNTMODE, IMGDIR)
Where:
Integer BKGCLR (3)
array of 3 elements specifying background color(input).
BKGCLR(1)
0->255 Red component
BKGCLR(2)
0->255 Blue component
BKGCLR(3)
0->255 Green component
Integer PRTCLR (3)
array of 3 elements specifying item connection port color(input).
PRTCLR(1)
0->255 Red component
PRTCLR(2)
0->255 Blue component
PRTCLR(3)
0->255 Green component
Integer GRDCLR (3)
array of 3 elements specifying on-diagram layout grid color(input).
GRDCLR(1)
0->255 Red component
GRDCLR(2)
0->255 Blue component
GRDCLR(3)
0->255 Green component
Integer UPARWCLR (3)
array of 3 elements specifying active power animation arrow col-
or(input).
UPARWCLR(1)
0->255 Red component
UPARWCLR(2)
0->255 Blue component
UPARWCLR(3)
0->255 Green component
Integer DWNARWCLR (3)
array of 3 elements specifying reactive power animation arrow col-
or(input).
DWNARWCLR(1)
0->255 Red component
DWNARWCLR(2)
0->255 Blue component
DWNARWCLR(3)
0->255 Green component
Integer LABCLR (3)
array of 3 elements specifying label color(input).
LABCLR(1)
0->255 Red component
LABCLR(2)
0->255 Blue component
LABCLR(3)
0->255 Green component
Integer GRDSTYL
grid style (input).
GRDSTYL = 0
Dotted
GRDSTYL = 1
Lined
Integer GRDPTRN
grid pattern (input).
Real FLTVAL (2)
array of 2 elements specifying (input).
FLTVAL(1)
grid point size
FLTVAL(2)
default line width in pixels
Real DBLVAL (10)
array of 10 elements specifying (input).
DBLVAL(1)
maximum zoom factor x 100, i.e. 10=1000%
zoom
DBLVAL(2)
minimum zoom factor
DBLVAL(3)
zoom increment
DBLVAL(4)
zoom at which to hide selection handles
DBLVAL(5)
zoom at which to hide text
DBLVAL(6)
zoom at which to hide grid
DBLVAL(7)
multi-page print scaling
DBLVAL(8)
pan distance
DBLVAL(9)
grid spacing
DBLVAL(10)
grid snap distance
Integer LOGVAL (6)
array of 6 elements specifying Each element has only two possible
values. 0 = FALSE and 1 = TRUE. The elements are as follows(input).
LOGVAL(1)
no upside down text
LOGVAL(2)
high quality printing
LOGVAL(3)
display tooltips
LOGVAL(4)
stipple grid
LOGVAL(5)
hide unbound network items
LOGVAL(6)
display filled busbars
Integer LABLHIDE
Label hide mode (input).
LABLHIDE = 0
show all labels and results
LABLHIDE = 1
hide results
LABLHIDE = 2
hide all labels and results
Integer PRNTMODE
Printing mode (input).
PRNTMODE = 0
as seen on the screen, WYSIWYG
PRNTMODE = 1
fit the whole diagram on the page
PRNTMODE = 2
multi-page
Character*260 IMGDIR
name of the directory where image files for this diagram are stored
(input).
10.40. SETDIAGPROP_3
This API routine is obsolete. It has been replaced by the API routine  setdiagprop_4 .
Use this API to specify basic properties in the active Slider diagram.
This API routine was first introduced in release 33.1.0.
Batch command syntax:
BAT_SETDIAGPROP_3 BKGCLR(1)..BKGCLR(3) PRTCLR(1)..PRTCLR(3)
GRDCLR(1)..GRDCLR(3) UPARWCLR(1)..UPARWCLR(3) DWNARWCLR(1)..DWNARWCLR(3)
LABCLR(1)..LABCLR(3) GRDSTYL GRDPTRN FLTVAL(1)..FLTVAL(2)
DBLVAL(1)..DBLVAL(10) LOGVAL(1)..LOGVAL(7) LABLHIDE PRNTMODE IMGDIR
Python command syntax:
setdiagprop_3(bkgclr, prtclr, grdclr, uparwclr, dwnarwclr, labclr,
grdstyl, grdptrn, fltval, dblval, logval, lablhide, prntmode, imgdir)
Fortran command syntax:
CALL SETDIAGPROP_3(BKGCLR, PRTCLR, GRDCLR, UPARWCLR, DWNARWCLR, LABCLR,
GRDSTYL, GRDPTRN, FLTVAL, DBLVAL, LOGVAL, LABLHIDE, PRNTMODE, IMGDIR)
Where:
Integer BKGCLR (3)
array of 3 elements specifying background color(input).
BKGCLR(1)
0->255 Red component
BKGCLR(2)
0->255 Blue component
BKGCLR(3)
0->255 Green component
Integer PRTCLR (3)
array of 3 elements specifying item connection port color(input).
PRTCLR(1)
0->255 Red component
PRTCLR(2)
0->255 Blue component
PRTCLR(3)
0->255 Green component
Integer GRDCLR (3)
array of 3 elements specifying on-diagram layout grid color(input).
GRDCLR(1)
0->255 Red component
GRDCLR(2)
0->255 Blue component
GRDCLR(3)
0->255 Green component
Integer UPARWCLR (3)
array of 3 elements specifying active power animation arrow col-
or(input).
UPARWCLR(1)
0->255 Red component
UPARWCLR(2)
0->255 Blue component
UPARWCLR(3)
0->255 Green component
Integer DWNARWCLR (3)
array of 3 elements specifying reactive power animation arrow col-
or(input).
DWNARWCLR(1)
0->255 Red component
DWNARWCLR(2)
0->255 Blue component
DWNARWCLR(3)
0->255 Green component
Integer LABCLR (3)
array of 3 elements specifying label color(input).
LABCLR(1)
0->255 Red component
LABCLR(2)
0->255 Blue component
LABCLR(3)
0->255 Green component
Integer GRDSTYL
grid style (input).
GRDSTYL = 0
dotted
GRDSTYL = 1
lined
Integer GRDPTRN
grid pattern (input).
Real FLTVAL (2)
array of 2 elements specifying (input).
FLTVAL(1)
grid point size
FLTVAL(2)
default line width in pixels
Real DBLVAL (10)
array of 10 elements specifying (input).
DBLVAL(1)
maximum zoom factor x 100, i.e. 10=1000%
zoom
DBLVAL(2)
minimum zoom factor
DBLVAL(3)
zoom increment
DBLVAL(4)
zoom at which to hide selection handles
DBLVAL(5)
zoom at which to hide text
DBLVAL(6)
zoom at which to hide grid
DBLVAL(7)
multi-page print scaling
DBLVAL(8)
pan distance
DBLVAL(9)
grid spacing
DBLVAL(10)
grid snap distance
Integer LOGVAL (7)
array of 7 elements specifying Each element has only two possible
values. 0 = FALSE and 1 = TRUE. The elements are as follows(input).
LOGVAL(1)
no upside down text
LOGVAL(2)
high quality printing
LOGVAL(3)
display tooltips
LOGVAL(4)
stipple grid
LOGVAL(5)
hide unbound network items
LOGVAL(6)
display filled busbars
LOGVAL(7)
make branch connections perpendicular to
branches
Integer LABLHIDE
label hide mode (input).
LABLHIDE = 0
show all labels and results
LABLHIDE = 1
hide results
LABLHIDE = 2
hide all labels and results
Integer PRNTMODE
printing mode (input).
PRNTMODE = 0
as seen on the screen, WYSIWYG
PRNTMODE = 1
fit the whole diagram on the page
PRNTMODE = 2
multi-page
Character*260 IMGDIR
name of directory where image files for this diagram are stored (in-
put).
10.41. SETDIAGPROP_4
This API routine is obsolete. It has been replaced by the API routine  setdiagprop_5 .
Use this API to specify basic properties in the active Slider diagram.
This API routine was first introduced in release 33.1.0.
Batch command syntax:
BAT_SETDIAGPROP_4 BKGCLR(1)..BKGCLR(3) PRTCLR(1)..PRTCLR(3)
GRDCLR(1)..GRDCLR(3) UPARWCLR(1)..UPARWCLR(3) DWNARWCLR(1)..DWNARWCLR(3)
LABCLR(1)..LABCLR(3) GRDSTYL GRDPTRN FLTVAL(1)..FLTVAL(2)
DBLVAL(1)..DBLVAL(11) LOGVAL(1)..LOGVAL(7) LABLHIDE PRNTMODE IMGDIR
Python command syntax:
setdiagprop_4(bkgclr, prtclr, grdclr, uparwclr, dwnarwclr, labclr,
grdstyl, grdptrn, fltval, dblval, logval, lablhide, prntmode, imgdir)
Fortran command syntax:
CALL SETDIAGPROP_4(BKGCLR, PRTCLR, GRDCLR, UPARWCLR, DWNARWCLR, LABCLR,
GRDSTYL, GRDPTRN, FLTVAL, DBLVAL, LOGVAL, LABLHIDE, PRNTMODE, IMGDIR)
Where:
Integer BKGCLR (3)
array of 3 elements specifying background color(input).
BKGCLR(1)
0->255 Red component
BKGCLR(2)
0->255 Blue component
BKGCLR(3)
0->255 Green component
Integer PRTCLR (3)
array of 3 elements specifying item connection port color(input).
PRTCLR(1)
0->255 Red component
PRTCLR(2)
0->255 Blue component
PRTCLR(3)
0->255 Green component
Integer GRDCLR (3)
array of 3 elements specifying on-diagram layout grid color(input).
GRDCLR(1)
0->255 Red component
GRDCLR(2)
0->255 Blue component
GRDCLR(3)
0->255 Green component
Integer UPARWCLR (3)
array of 3 elements specifying active power animation arrow col-
or(input).
UPARWCLR(1)
0->255 Red component
UPARWCLR(2)
0->255 Blue component
UPARWCLR(3)
0->255 Green component
Integer DWNARWCLR (3)
array of 3 elements specifying reactive power animation arrow col-
or(input).
DWNARWCLR(1)
0->255 Red component
DWNARWCLR(2)
0->255 Blue component
DWNARWCLR(3)
0->255 Green component
Integer LABCLR (3)
array of 3 elements specifying label color(input).
LABCLR(1)
0->255 Red component
LABCLR(2)
0->255 Blue component
LABCLR(3)
0->255 Green component
Integer GRDSTYL
grid style (input).
GRDSTYL = 0
dotted
GRDSTYL = 1
lined
Integer GRDPTRN
grid pattern (input).
Real FLTVAL (2)
array of 2 elements specifying (input).
FLTVAL(1)
grid point size
FLTVAL(2)
default line width in pixels
Real DBLVAL (11)
array of 11 elements specifying (input).
DBLVAL(1)
maximum zoom factor x 100, i.e. 10=1000%
zoom
DBLVAL(2)
minimum zoom factor
DBLVAL(3)
zoom increment
DBLVAL(4)
zoom at which to hide selection handles
DBLVAL(5)
zoom at which to hide text
DBLVAL(6)
zoom at which to hide grid
DBLVAL(7)
multi-page print scaling
DBLVAL(8)
pan distance
DBLVAL(9)
grid spacing
DBLVAL(10)
grid snap distance
DBLVAL(11)
branch spacing
Integer LOGVAL (7)
array of 7 elements specifying Each element has only two possible
values. 0 = FALSE and 1 = TRUE. The elements are as follows(input).
LOGVAL(1)
no upside down text
LOGVAL(2)
high quality printing
LOGVAL(3)
display tooltips
LOGVAL(4)
stipple grid
LOGVAL(5)
hide unbound network items
LOGVAL(6)
display filled busbars
LOGVAL(7)
make branch connections perpendicular to
branches
Integer LABLHIDE
label hide mode (input).
LABLHIDE = 0
show all labels and results
LABLHIDE = 1
hide results
LABLHIDE = 2
hide all labels and results
Integer PRNTMODE
printing mode (input).
PRNTMODE = 0
as seen on the screen, WYSIWYG
PRNTMODE = 1
fit the whole diagram on the page
PRNTMODE = 2
multi-page
Character*260 IMGDIR
name of directory where image files for this diagram are stored (in-
put).
10.42. SETDIAGPROP_5
Use this API to specify basic properties in the active Slider diagram.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SETDIAGPROP_5 SETSCOPE BKGCLR(1)..BKGCLR(3) PRTCLR(1)..PRTCLR(3)
GRDCLR(1)..GRDCLR(3) UPARWCLR(1)..UPARWCLR(3) DWNARWCLR(1)..DWNARWCLR(3)
LABCLR(1)..LABCLR(3) GRDSTYL GRDPTRN FLTVAL(1)..FLTVAL(2)
DBLVAL(1)..DBLVAL(11) LOGVAL(1)..LOGVAL(7) PRNTMODE IMGDIR
Python command syntax:
setdiagprop_5(setscope, bkgclr, prtclr, grdclr, uparwclr, dwnarwclr,
labclr, grdstyl, grdptrn, fltval, dblval, logval, prntmode, imgdir)
Fortran command syntax:
CALL SETDIAGPROP_5(SETSCOPE, BKGCLR, PRTCLR, GRDCLR, UPARWCLR, DWNARWCLR,
LABCLR, GRDSTYL, GRDPTRN, FLTVAL, DBLVAL, LOGVAL, PRNTMODE, IMGDIR)
Where:
Integer SETSCOPE
is the scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer BKGCLR (3)
array of 3 elements specifying background color(input).
BKGCLR(1)
0->255 Red component
BKGCLR(2)
0->255 Blue component
BKGCLR(3)
0->255 Green component
Integer PRTCLR (3)
array of 3 elements specifying item connection port color(input).
PRTCLR(1)
0->255 Red component
PRTCLR(2)
0->255 Blue component
PRTCLR(3)
0->255 Green component
Integer GRDCLR (3)
array of 3 elements specifying on-diagram layout grid color(input).
GRDCLR(1)
0->255 Red component
GRDCLR(2)
0->255 Blue component
GRDCLR(3)
0->255 Green component
Integer UPARWCLR (3)
array of 3 elements specifying active power animation arrow col-
or(input).
UPARWCLR(1)
0->255 Red component
UPARWCLR(2)
0->255 Blue component
UPARWCLR(3)
0->255 Green component
Integer DWNARWCLR (3)
array of 3 elements specifying reactive power animation arrow col-
or(input).
DWNARWCLR(1)
0->255 Red component
DWNARWCLR(2)
0->255 Blue component
DWNARWCLR(3)
0->255 Green component
Integer LABCLR (3)
array of 3 elements specifying label color(input).
LABCLR(1)
0->255 Red component
LABCLR(2)
0->255 Blue component
LABCLR(3)
0->255 Green component
Integer GRDSTYL
grid style (input).
GRDSTYL = 0
dotted
GRDSTYL = 1
lined
Integer GRDPTRN
grid pattern (input).
Real FLTVAL (2)
array of 2 elements specifying (input).
FLTVAL(1)
grid point size
FLTVAL(2)
default line width in pixels
Real DBLVAL (11)
array of 11 elements specifying (input).
DBLVAL(1)
maximum zoom factor x 100, i.e. 10=1000%
zoom
DBLVAL(2)
minimum zoom factor
DBLVAL(3)
zoom increment
DBLVAL(4)
zoom at which to hide selection handles
DBLVAL(5)
zoom at which to hide text
DBLVAL(6)
zoom at which to hide grid
DBLVAL(7)
multi-page print scaling
DBLVAL(8)
pan distance
DBLVAL(9)
grid spacing
DBLVAL(10)
grid snap distance
DBLVAL(11)
branch spacing
Integer LOGVAL (7)
array of 7 elements specifying Each element has only two possible
values. 0 = FALSE and 1 = TRUE. The elements are as follows(input).
LOGVAL(1)
no upside down text
LOGVAL(2)
high quality printing
LOGVAL(3)
display tooltips
LOGVAL(4)
stipple grid
LOGVAL(5)
hide unbound network items
LOGVAL(6)
display filled busbars
LOGVAL(7)
make branch connections perpendicular to
branches
Integer PRNTMODE
printing mode (input).
PRNTMODE = 0
as seen on the screen, WYSIWYG
PRNTMODE = 1
fit the whole diagram on the page
PRNTMODE = 2
multi-page
Character*260 IMGDIR
name of directory where image files for this diagram are stored (in-
put).
10.43. SETDIAGRESACCC
This API routine is obsolete. It has been replaced by the API routine  setdiagresaccc_2 .
Use this API to set the ACCC analysis annotation options in the active Slider diagram.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_SETDIAGRESACCC RATE CNTGOPT CONTOUR CNTROPT LOADPER FILE
Python command syntax:
setdiagresaccc(rate, cntgopt, contour, cntropt, loadper, file)
Fortran command syntax:
CALL SETDIAGRESACCC(RATE, CNTGOPT, CONTOUR, CNTROPT, LOADPER, FILE)
Where:
Integer RATE
branch rating set (input).
RATE = 1
RateA
RATE = 2
RateB
RATE = 3
RateC
Integer CNTGOPT
contingencies to view (input).
CNTGOPT = 1
all contingencies
CNTGOPT = 2
contingencies causing overload violations
CNTGOPT = 3
contingencies causing any violations
Integer CONTOUR
contour selection (input).
CONTOUR = 0
display data values as text
CONTOUR = 1
display data values as a contour
Integer CNTROPT
contour value selection (input).
CNTROPT = 0
contour bus voltages
CNTROPT = 1
contour % branch flows
Real LOADPER
loading percentage (input).
Character*260 FILE
ACCC Contingency Solution data file (input; Not Allowed).
10.44. SETDIAGRESACCC_2
This API routine is obsolete. It has been replaced by the API routine  setdiagresaccc_3 .
Use this API to set the ACCC analysis annotation options in the active Slider diagram
This API routine was first introduced in release 33.1.0.
Batch command syntax:
BAT_SETDIAGRESACCC_2 CNTGOPT SELCNTG CONTOUR CNTROPT
Python command syntax:
setdiagresaccc_2(cntgopt, selcntg, contour, cntropt)
Fortran command syntax:
CALL SETDIAGRESACCC_2(CNTGOPT, SELCNTG, CONTOUR, CNTROPT)
Where:
Integer SELCNTG
selected contingency (input).
SELCNTG = 0
none selected
SELCNTG != 0
selected contingency from list determined by
CNTGOPT
Integer CNTGOPT
contingency to view (input).
CNTGOPT = 1
all contingencies
CNTGOPT = 2
contingencies causing overload violations
CNTGOPT = 3
contingencies causing any violations
Integer CONTOUR
contour selection (input).
CONTOUR = 0
display data values as text
CONTOUR = 1
display data values as a contour
Integer CNTROPT
contour value selection (input).
CNTROPT = 0
contour bus voltages
CNTROPT = 1
contour % branch flows
10.45. SETDIAGRESACCC_3
Use this API to set the ACCC analysis annotation options in the active Slider diagram.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SETDIAGRESACCC_3 SETSCOPE CNTGOPT SELCNTG CONTOUR CNTROPT
Python command syntax:
setdiagresaccc_3(setscope, cntgopt, selcntg, contour, cntropt)
Fortran command syntax:
CALL SETDIAGRESACCC_3(SETSCOPE, CNTGOPT, SELCNTG, CONTOUR, CNTROPT)
Where:
Integer SETSCOPE
scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer SELCNTG
selected contingency (input).
SELCNTG = 0
none selected
SELCNTG != 0
selected contingency from list determined by
CNTGOPT
Integer CNTGOPT
contingency to view (input).
CNTGOPT = 1
all contingencies
CNTGOPT = 2
contingencies causing overload violations
CNTGOPT = 3
contingencies causing any violations
Integer CONTOUR
contour selection (input).
CONTOUR = 0
display data values as text
CONTOUR = 1
display data values as a contour
Integer CNTROPT
contour value selection (input).
CNTROPT = 0
contour bus voltages
CNTROPT = 1
contour % branch flows
10.46. SETDIAGRESASCC
This API routine is obsolete. It has been replaced by the API routine  setdiagresascc_2 .
This API is used to set the ASCC short circuit analysis annotation options in the active Slider diagram.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_SETDIAGRESASCC ANNOT TYPE BUS BOE CTRIB FRM TO LAST ID STYLE WIDTH
COLOR(1)..COLOR(3)
Python command syntax:
setdiagresascc(annot, type, bus, boe, ctrib, frm, to, last, id, style,
width, color)
Fortran command syntax:
CALL SETDIAGRESASCC(ANNOT, TYPE, BUS, BOE, CTRIB, FRM, TO, LAST, ID,
STYLE, WIDTH, COLOR)
Where:
Integer ANNOT
fault to display (input).
ANNOT = 0
fault currents (only bus faults)
ANNOT = 1
three phase
ANNOT = 2
line to Ground (LG)
ANNOT = 3
line Line to Ground (LLG)
ANNOT = 4
line to Line (LL)
Integer TYPE
fault display quantity (input).
TYPE = 1
Ia1
TYPE = 2
Ia2
TYPE = 3
Ia0
TYPE = 4
IA
TYPE = 5
IB
TYPE = 6
IC
TYPE = 7
3Ia0
Integer BUS
faulted bus (input).
BUS = 0
no bus faulted
BUS > 0
bus to be faulted
Integer BOE
fault location (input).
BOE = 1
fault located at the faulted bus
BOE = 2
fault located at the faulted bus with lines out-
aged
BOE = 3
fault located at the end of lines
Integer CTRIB
contributions at home bus for bus faults (input).
CTRIB = 0
contributions for selected fault
CTRIB = 1
contributions at home bus for all faulted bus-
es for selected fault
Integer FRM
from bus if a line fault is applied (input).
FRM = 0
no line fault applied
FRM > 0
from bus
Integer TO
to bus if a line fault is applied (input).
TO = 0
no line fault applied
TO > 0
to bus
Integer LAST
third bus if a line fault is applied to a 3-winding transformer (input).
LAST = 0
no line fault applied
LAST > 0
to bus
Character*2 ID
branch/transformer identifier (input).
Integer STYLE
line style applied to the faulted bus diagram item (input).
Integer WIDTH
line width applied to the faulted bus diagram item, >= 1 (input).
Integer COLOR (3)
array of 3 elements specifying color for diagram items that are fault-
ed(input).
COLOR(1)
0->255 Red component
COLOR(2)
0->255 Blue component
COLOR(3)
0->255 Green component
10.47. SETDIAGRESASCC_2
This API routine is obsolete. It has been replaced by the API routine  setdiagresascc_3 .
This API is used to set the ASCC short circuit analysis annotation options in the active Slider diagram.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_SETDIAGRESASCC_2 SETSCOPE ANNOT TYPE BUS BOE CTRIB FRM TO LAST ID
Python command syntax:
setdiagresascc_2(setscope, annot, type, bus, boe, ctrib, frm, to, last,
id)
Fortran command syntax:
CALL SETDIAGRESASCC_2(SETSCOPE, ANNOT, TYPE, BUS, BOE, CTRIB, FRM, TO,
LAST, ID)
Where:
Integer SETSCOPE
scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer ANNOT
fault to display (input).
ANNOT = 0
fault currents (only bus faults)
ANNOT = 1
three phase
ANNOT = 2
line to Ground (LG)
ANNOT = 3
line Line to Ground (LLG)
ANNOT = 4
line to Line (LL)
Integer TYPE
fault display quantity (input).
TYPE = 1
Ia1
TYPE = 2
Ia2
TYPE = 3
Ia0
TYPE = 4
IA
TYPE = 5
IB
TYPE = 6
IC
TYPE = 7
3Ia0
Integer BUS
faulted bus (input).
BUS = 0
no bus faulted
BUS > 0
bus to be faulted
Integer BOE
fault location (input).
BOE = 1
fault located at the faulted bus
BOE = 2
fault located at the faulted bus with lines out-
aged
BOE = 3
fault located at the end of lines
Integer CTRIB
contributions at home bus for bus faults (input).
CTRIB = 0
contributions for selected fault
CTRIB = 1
contributions at home bus for all faulted bus-
es for selected fault
Integer FRM
from bus if a line fault is applied (input).
FRM = 0
no line fault applied
FRM > 0
from bus
Integer TO
to bus if a line fault is applied (input).
TO = 0
no line fault applied
TO > 0
to bus
Integer LAST
third bus if a line fault is applied to a 3-winding transformer (input).
LAST = 0
no line fault applied
LAST > 0
to bus
Character*2 ID
branch/transformer identifier (input).
10.48. SETDIAGRESASCC_3
This API is used to set the ASCC short circuit analysis annotation options in the active Slider diagram.
This API routine was first introduced in release 34.2.0.
Batch command syntax:
BAT_SETDIAGRESASCC_3 SETSCOPE ANNOT TYPE BUS BUSSECT BOE CTRIB FRM TO LAST
ID
Python command syntax:
setdiagresascc_3(setscope, annot, type, bus, bussect, boe, ctrib, frm, to,
last, id)
Fortran command syntax:
CALL SETDIAGRESASCC_3(SETSCOPE, ANNOT, TYPE, BUS, BUSSECT, BOE, CTRIB,
FRM, TO, LAST, ID)
Where:
Integer SETSCOPE
scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer ANNOT
fault to display (input).
ANNOT = 0
fault currents (only bus faults)
ANNOT = 1
three phase
ANNOT = 2
line to Ground (LG)
ANNOT = 3
line Line to Ground (LLG)
ANNOT = 4
line to Line (LL)
Integer TYPE
fault display quantity (input).
TYPE = 1
Ia1
TYPE = 2
Ia2
TYPE = 3
Ia0
TYPE = 4
IA
TYPE = 5
IB
TYPE = 6
IC
TYPE = 7
3Ia0
Integer BUS
faulted bus (input).
BUS = 0
no bus faulted
BUS > 0
bus to be faulted
Integer BUSSECT
faulted bus section (input).
BUSSECT = 0
no bus section faulted
BUSSECT > 0
bus section to be faulted
Integer BOE
fault location (input).
BOE = 1
fault located at the faulted bus
BOE = 2
fault located at the faulted bus with lines out-
aged
BOE = 3
fault located at the end of lines
Integer CTRIB
contributions at home bus for bus faults (input).
CTRIB = 0
contributions for selected fault
CTRIB = 1
contributions at home bus for all faulted bus-
es for selected fault
Integer FRM
from bus if a line fault is applied (input).
FRM = 0
no line fault applied
FRM > 0
from bus
Integer TO
to bus if a line fault is applied (input).
TO = 0
no line fault applied
TO > 0
to bus
Integer LAST
third bus if a line fault is applied to a 3-winding transformer (input).
LAST = 0
no line fault applied
LAST > 0
to bus
Character*2 ID
branch/transformer identifier (input).
10.49. SETDIAGRESDATA
This API routine is obsolete. It has been replaced by the API routine  setdiagresdata_2 .
Use this API to specify the impedance data voltage and range checking annotation options in the active
Slider Diagram.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SETDIAGRESDATA USEVLT VLNWDT(1)..VLNWDT(8) VLNSTY(1)..VLNSTY(8)
VLTVAL(1)..VLTVAL(7) VLNCLRR(1)..VLNCLRR(8) VLNCLRG(1)..VLNCLRG(8)
VLNCLRB(1)..VLNCLRB(8) OUTWDT OUTSTY OUTCLR(1)..OUTCLR(3) BUSANN BRNANN
EQPANN BUSVLT
Python command syntax:
setdiagresdata(usevlt, vlnwdt, vlnsty, vltval, vlnclrr, vlnclrg, vlnclrb,
outwdt, outsty, outclr, busann, brnann, eqpann, busvlt)
Fortran command syntax:
CALL SETDIAGRESDATA(USEVLT, VLNWDT, VLNSTY, VLTVAL, VLNCLRR, VLNCLRG,
VLNCLRB, OUTWDT, OUTSTY, OUTCLR, BUSANN, BRNANN, EQPANN, BUSVLT)
Where:
Integer USEVLT
option to apply voltage level annotation to the Diagram elements (in-
put).
USEVLT = 0
don't apply voltage level annotation
USEVLT = 1
apply voltage level annotation
Integer VLNWDT (8)
array of 8 elements specifying used to set the width of Diagram ele-
ments that fall in the appropriate voltage range(input).
VLNWDT(1)
base voltage < VLTVAL(1)
VLNWDT(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNWDT(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNWDT(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNWDT(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNWDT(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNWDT(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNWDT(8)
base voltage >= VLTVAL(7)
Integer VLNSTY (8)
array of 8 elements specifying used to set the line style of Diagram
elements that fall in the appropriate voltage range(input).
VLNSTY(1)
base voltage < VLTVAL(1)
VLNSTY(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNSTY(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNSTY(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNSTY(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNSTY(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNSTY(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNSTY(8)
base voltage >= VLTVAL(7)
Real VLTVAL (7)
used to set the voltage ranges used to assign annotation Diagram.
Base voltage values should be in ascending order (input).
Integer VLNCLRR (8)
array of 8 elements specifying used to set the Red color component
of Diagram elements that fall in the appropriate voltage range, 0-
>255(input).
VLNCLRR(1)
base voltage < VLTVAL(1)
VLNCLRR(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRR(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRR(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRR(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRR(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRR(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRR(8)
base voltage >= VLTVAL(7)
Integer VLNCLRG (8)
array of 8 elements specifying used to set Green color component
of Diagram elements that fall in the appropriate voltage range, 0-
>255(input).
VLNCLRG(1)
base voltage < VLTVAL(1)
VLNCLRG(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRG(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRG(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRG(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRG(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRG(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRG(8)
base voltage >= VLTVAL(7)
Integer VLNCLRB (8)
array of 8 elements specifying used to set Blue color component
of Diagram elements that fall in the appropriate voltage range, 0-
>255(input).
VLNCLRB(1)
base voltage < VLTVAL(1)
VLNCLRB(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRB(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRB(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRB(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRB(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRB(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRB(8)
base voltage >= VLTVAL(7)
Integer OUTWDT
line width applied to out of service Diagram items, >= 1 (input).
Integer OUTSTY
line style applied to out of service Diagram items (input).
Integer OUTCLR (3)
array of 3 elements specifying color of Diagram items that are out of
service(input).
OUTCLR(1)
0->255 Red component
OUTCLR(2)
0->255 Blue component
OUTCLR(3)
0->255 Green component
Integer BUSANN
bus ID annotation (input).
BUSANN = 0
number, no name
BUSANN = 1
name, no number
BUSANN = 2
number and name
BUSANN = 3
no number, no name
Integer BRNANN
branch annotation (input).
BRNANN = 0
MW/MVAR flows
BRNANN = 1
MVA
BRNANN = 2
MVA/% rating
BRNANN = 3
Amps/pu current
BRNANN = 4
MW/%rating
BRNANN = 5
Amps/% rating
BRNANN = 6
None
Integer EQPANN
equipment annotation (input).
EQPANN = 0
MW/MVAR
EQPANN = 2
none
Integer BUSVLT
bus voltage annotation (input).
BUSVLT = 0
magnitude (pu)
BUSVLT = 1
magnitude (kV)
BUSVLT = 2
angle (degrees)
BUSVLT = 3
magnitude (pu) and angle (degrees)
BUSVLT = 4
magnitude (pu) and magnitude (kV)
BUSVLT = 5
magnitude (kV) and angle (degrees)
BUSVLT = 7
magnitude (pu), magnitude (kV) and angle
(degrees)
BUSVLT = 8
none
10.50. SETDIAGRESDATA_2
This API routine is obsolete. It has been replaced by the API routine  setdiagresdata_3 .
Use this API to specify the basic Power Flow annotation options in the active Slider Diagram.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SETDIAGRESDATA_2 BRNANN BUSANN
Python command syntax:
setdiagresdata_2(brnann, busann)
Fortran command syntax:
CALL SETDIAGRESDATA_2(BRNANN, BUSANN)
Where:
Integer BRNANN
branch annotation (input).
BRNANN = 6
display impedances
BRNANN = 7
display ratings
BRNANN = 8
display impedances & ratings
BRNANN = 9
display nothing
Integer BUSANN
bus voltage annotation (input).
BUSANN = 0
don't display base kV
BUSANN = 1
display base kV
10.51. SETDIAGRESDATA_3
Use this API to specify the basic Power Flow annotation options in the active Slider Diagram.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SETDIAGRESDATA_3 SETSCOPE BRNANN BUSANN
Python command syntax:
setdiagresdata_3(setscope, brnann, busann)
Fortran command syntax:
CALL SETDIAGRESDATA_3(SETSCOPE, BRNANN, BUSANN)
Where:
Integer SETSCOPE
scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer BRNANN
branch annotation (input).
BRNANN = 6
display impedances
BRNANN = 7
display ratings
BRNANN = 8
display impedances & ratings
BRNANN = 9
display nothing
Integer BUSANN
bus voltage annotation (input).
BUSANN = 0
don't display base kV
BUSANN = 1
display base kV
10.52. SETDIAGRESDYN
This API routine is obsolete. It has been replaced by the API routine  setdiagresdyn_2 .
This API is used to set the dynamic simulation annotation options in the active Slider diagram.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_SETDIAGRESDYN MODE CONTOUR
Python command syntax:
setdiagresdyn(mode, contour)
Fortran command syntax:
CALL SETDIAGRESDYN(MODE, CONTOUR)
Where:
Integer MODE
specifies the simulation result/value to display (input).
MODE = 0
voltage violations as specified by
SET_VOLTAGE_REC_CHECK and SET_VOLT-
AGE_DIP_CHECK
MODE = 1
contour simulation quantities
Integer CONTOUR
specifies the dynamic quantity to contour (input).
CONTOUR = 0
bus voltage - kV
10.53. SETDIAGRESDYN_2
This API is used to set the dynamic simulation annotation options in the active Slider diagram.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SETDIAGRESDYN_2 SETSCOPE MODE CONTOUR
Python command syntax:
setdiagresdyn_2(setscope, mode, contour)
Fortran command syntax:
CALL SETDIAGRESDYN_2(SETSCOPE, MODE, CONTOUR)
Where:
Integer SETSCOPE
scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer MODE
specifies the simulation result/value to display (input).
MODE = 0
voltage violations as specified by
SET_VOLTAGE_REC_CHECK and SET_VOLT-
AGE_DIP_CHECK
MODE = 1
contour simulation quantities
Integer CONTOUR
specifies the dynamic quantity to contour (input).
CONTOUR = 0
Bus voltage - kV
10.54. SETDIAGRESGDIF
Use this API to specify the case comparison voltage and range checking annotation options in the active
Slider diagram.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SETDIAGRESGDIF USEVLT VLNWDT(1)..VLNWDT(8) VLNSTY(1)..VLNSTY(8)
VLTVAL(1)..VLTVAL(7) VLNCLRR(1)..VLNCLRR(8) VLNCLRG(1)..VLNCLRG(8)
VLNCLRB(1)..VLNCLRB(8) OUTWDT OUTSTY OUTCLR(1)..OUTCLR(3) BUSANN
Python command syntax:
setdiagresgdif(usevlt, vlnwdt, vlnsty, vltval, vlnclrr, vlnclrg, vlnclrb,
outwdt, outsty, outclr, busann)
Fortran command syntax:
CALL SETDIAGRESGDIF(USEVLT, VLNWDT, VLNSTY, VLTVAL, VLNCLRR, VLNCLRG,
VLNCLRB, OUTWDT, OUTSTY, OUTCLR, BUSANN)
Where:
Integer USEVLT
flag to apply voltage level annotation to the diagram elements (in-
put).
USEVLT = 0
don't apply voltage level annotation
USEVLT = 1
apply voltage level annotation
Integer VLNWDT (8)
array of 8 elements specifying the width of diagram elements that
fall in the appropriate voltage range(input).
VLNWDT(1)
base voltage < VLTVAL(1)
VLNWDT(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNWDT(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNWDT(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNWDT(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNWDT(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNWDT(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNWDT(8)
base voltage >= VLTVAL(7)
Integer VLNSTY (8)
array of 8 elements specifying the line style of diagram elements that
fall in the appropriate voltage range(input).
VLNSTY(1)
base voltage < VLTVAL(1)
VLNSTY(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNSTY(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNSTY(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNSTY(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNSTY(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNSTY(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNSTY(8)
base voltage >= VLTVAL(7)
Real VLTVAL (7)
the voltage ranges used to assign annotation diagram. Base voltage
values should be in ascending order (input).
Integer VLNCLRR (8)
array of 8 elements specifying the Red color component of diagram
elements that fall in the appropriate voltage range, 0->255(input).
VLNCLRR(1)
base voltage < VLTVAL(1)
VLNCLRR(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRR(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRR(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRR(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRR(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRR(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRR(8)
base voltage >= VLTVAL(7)
Integer VLNCLRG (8)
array of 8 elements specifying the Green color component of dia-
gram elements that fall in the appropriate voltage range, 0->255(in-
put).
VLNCLRG(1)
base voltage < VLTVAL(1)
VLNCLRG(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRG(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRG(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRG(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRG(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRG(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRG(8)
base voltage >= VLTVAL(7)
Integer VLNCLRB (8)
array of 8 elements specifying the Blue color component of diagram
elements that fall in the appropriate voltage range, 0->255(input).
VLNCLRB(1)
base voltage < VLTVAL(1)
VLNCLRB(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRB(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRB(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRB(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRB(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRB(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRB(8)
base voltage >= VLTVAL(7)
Integer OUTWDT
line width applied to out of service diagram items, >= 1 (input).
Integer OUTSTY
line style applied to out of service diagram items (input).
Integer OUTCLR (3)
array of 3 elements specifying color for diagram items that are out of
service(input).
OUTCLR(1)
0->255 Red component
OUTCLR(2)
0->255 Blue component
OUTCLR(3)
0->255 Green component
Integer BUSANN
bus ID annotation (input).
BUSANN = 0
number, no name
BUSANN = 1
name, no number
BUSANN = 2
number and name
BUSANN = 3
no number, no name
10.55. SETDIAGRESIEC
This API routine is obsolete. It has been replaced by the API routine  setdiagresiec_2 .
Use this API to specify the IEC annotation options in the active Slider diagram.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_SETDIAGRESIEC ANNOT TYPE FLTBUS BOE CONTRIB FRM TO LAST ID STYLE WIDTH
COLOR(1).. COLOR(3)
Python command syntax:
setdiagresiec(annot, type, fltbus, boe, contrib, frm, to, last, id, style,
width, color)
Fortran command syntax:
CALL SETDIAGRESIEC(ANNOT, TYPE, FLTBUS, BOE, CONTRIB, FRM, TO, LAST, ID,
STYLE, WIDTH, COLOR)
Where:
Integer ANNOT
specifies the fault to display (input).
ANNOT = 0
fault currents (only bus faults)
ANNOT = 1
three phase
ANNOT = 2
line to Ground (LG)
ANNOT = 3
line Line to Ground (LLG)
ANNOT = 4
line to Line (LL)
Integer TYPE
specifies the fault display quantity (input).
TYPE = 1
Ia1
TYPE = 2
Ia2
TYPE = 3
Ia0
TYPE = 4
IA
TYPE = 5
IB
TYPE = 6
IC
TYPE = 7
3Ia0
Integer FLTBUS
specifies the faulted bus (input).
FLTBUS = 0
no bus faulted
FLTBUS > 0
bus to be faulted
Integer BOE
specifies the fault location (input).
BOE = 1
fault located at the faulted bus
BOE = 2
fault located at the faulted bus with lines out-
aged
BOE = 3
fault located at the end of lines
Integer CONTRIB
specifies contributions at home bus for bus faults (input).
CONTRIB = 0
contributions for selected fault
CONTRIB = 1
contributions at home bus for all faulted bus-
es for selected fault
Integer FRM
specifies the from bus if a line fault is applied (input).
FRM = 0
no line fault applied
FRM > 0
from bus
Integer TO
specifies the to bus if a line fault is applied (input).
TO = 0
no line fault applied
TO > 0
to bus
Integer LAST
specifies the third bus if a line fault is applied to a 3-winding trans-
former (input).
LAST = 0
no line fault applied
LAST > 0
to bus
Character*2 ID
branch/transformer identifier (input).
Integer STYLE
line style applied to the faulted bus diagram item (input).
Integer WIDTH
line width applied to the faulted bus diagram item, >= 1 (input).
Integer COLOR (3)
array of 3 elements specifying color for diagram items that are fault-
ed(input).
COLOR(1)
0->255 Red component
COLOR(2)
0->255 Blue component
COLOR(3)
0->255 Green component
10.56. SETDIAGRESIEC_2
This API routine is obsolete. It has been replaced by the API routine  setdiagresiec_3 .
Use this API to specify the IEC annotation options in the active Slider diagram.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SETDIAGRESIEC_2 SETSCOPE ANNOT TYPE FLTBUS BOE CONTRIB FRM TO LAST ID
Python command syntax:
setdiagresiec_2(setscope, annot, type, fltbus, boe, contrib, frm, to,
last, id)
Fortran command syntax:
CALL SETDIAGRESIEC_2(SETSCOPE, ANNOT, TYPE, FLTBUS, BOE, CONTRIB, FRM, TO,
LAST, ID)
Where:
Integer SETSCOPE
scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer ANNOT
fault to display (input).
ANNOT = 0
fault currents (only bus faults)
ANNOT = 1
three phase
ANNOT = 2
line to Ground (LG)
ANNOT = 3
line Line to Ground (LLG)
ANNOT = 4
line to Line (LL)
Integer TYPE
fault display quantity (input).
TYPE = 1
Ia1
TYPE = 2
Ia2
TYPE = 3
Ia0
TYPE = 4
IA
TYPE = 5
IB
TYPE = 6
IC
TYPE = 7
3Ia0
Integer FLTBUS
faulted bus (input).
FLTBUS = 0
no bus faulted
FLTBUS > 0
bus to be faulted
Integer BOE
fault location (input).
BOE = 1
fault located at the faulted bus
BOE = 2
fault located at the faulted bus with lines out-
aged
BOE = 3
fault located at the end of lines
Integer CONTRIB
contributions at home bus for bus faults (input).
CONTRIB = 0
contributions for selected fault
CONTRIB = 1
contributions at home bus for all faulted bus-
es for selected fault
Integer FRM
from bus if a line fault is applied (input).
FRM = 0
no line fault applied
FRM > 0
from bus
Integer TO
to bus if a line fault is applied (input).
TO = 0
no line fault applied
TO > 0
to bus
Integer LAST
third bus if a line fault is applied to a 3-winding transformer (input).
LAST = 0
no line fault applied
LAST > 0
to bus
Character*2 ID
branch/transformer identifier (input).
10.57. SETDIAGRESIEC_3
Use this API to specify the IEC annotation options in the active Slider diagram.
This API routine was first introduced in release 34.2.0.
Batch command syntax:
BAT_SETDIAGRESIEC_3 SETSCOPE ANNOT TYPE FLTBUS FLTBUSSECT BOE CONTRIB FRM
TO LAST ID
Python command syntax:
setdiagresiec_3(setscope, annot, type, fltbus, fltbussect, boe, contrib,
frm, to, last, id)
Fortran command syntax:
CALL SETDIAGRESIEC_3(SETSCOPE, ANNOT, TYPE, FLTBUS, FLTBUSSECT, BOE,
CONTRIB, FRM, TO, LAST, ID)
Where:
Integer SETSCOPE
scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer ANNOT
fault to display (input).
ANNOT = 0
fault currents (only bus faults)
ANNOT = 1
three phase
ANNOT = 2
line to Ground (LG)
ANNOT = 3
line Line to Ground (LLG)
ANNOT = 4
line to Line (LL)
Integer TYPE
fault display quantity (input).
TYPE = 1
Ia1
TYPE = 2
Ia2
TYPE = 3
Ia0
TYPE = 4
IA
TYPE = 5
IB
TYPE = 6
IC
TYPE = 7
3Ia0
Integer FLTBUS
faulted bus (input).
FLTBUS = 0
no bus faulted
FLTBUS > 0
bus to be faulted
Integer FLTBUSSECT
faulted bus section (input).
FLTBUSSECT = 0
no bus section faulted
FLTBUSSECT > 0
bus section to be faulted
Integer BOE
fault location (input).
BOE = 1
fault located at the faulted bus
BOE = 2
fault located at the faulted bus with lines out-
aged
BOE = 3
fault located at the end of lines
Integer CONTRIB
contributions at home bus for bus faults (input).
CONTRIB = 0
contributions for selected fault
CONTRIB = 1
contributions at home bus for all faulted bus-
es for selected fault
Integer FRM
from bus if a line fault is applied (input).
FRM = 0
no line fault applied
FRM > 0
from bus
Integer TO
to bus if a line fault is applied (input).
TO = 0
no line fault applied
TO > 0
to bus
Integer LAST
third bus if a line fault is applied to a 3-winding transformer (input).
LAST = 0
no line fault applied
LAST > 0
to bus
Character*2 ID
branch/transformer identifier (input).
10.58. SETDIAGRESMUST
This API is used to set the MUST simulation annotation options in the active Slider diagram.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_SETDIAGRESMUST SETSCOPE OPTION1 OPTION2 OPTION3 OPTION4
Python command syntax:
setdiagresmust(setscope, option1, option2, option3, option4)
Fortran command syntax:
CALL SETDIAGRESMUST(SETSCOPE, OPTION1, OPTION2, OPTION3, OPTION4)
Where:
Integer SETSCOPE
scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer OPTION1
scope of the API (input).
OPTION1 = 0
defaults for new diagrams
OPTION1 = 1
defaults for new diagrams and settings for
the active diagram
OPTION1 = 2
settings for the active diagram
Integer OPTION2
specifies the simulation result/value to display (input).
OPTION2 = 0
voltage violations as specified by
SET_VOLTAGE_REC_CHECK and SET_VOLT-
AGE_DIP_CHECK
OPTION2 = 1
contour simulation quantities
Integer OPTION3
specifies the dynamic quantity to contour (input).
OPTION3 = 0
Bus voltage - kV
Integer OPTION4
specifies the dynamic quantity to contour (input).
OPTION4 = 0
Bus voltage - kV
10.59. SETDIAGRESMUST_2
This API is used to set the MUST simulation annotation options in the active Slider diagram.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_SETDIAGRESMUST_2 SETSCOPE OPTION1 OPTION2 OPTION3 OPTION4 OPTION5
Python command syntax:
setdiagresmust_2(setscope, option1, option2, option3, option4, option5)
Fortran command syntax:
CALL SETDIAGRESMUST_2(SETSCOPE, OPTION1, OPTION2, OPTION3, OPTION4,
OPTION5)
Where:
Integer SETSCOPE
scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer OPTION1
scope of the API (input).
OPTION1 = 0
defaults for new diagrams
OPTION1 = 1
defaults for new diagrams and settings for
the active diagram
OPTION1 = 2
settings for the active diagram
Integer OPTION2
specifies the simulation result/value to display (input).
OPTION2 = 0
voltage violations as specified by
SET_VOLTAGE_REC_CHECK and SET_VOLT-
AGE_DIP_CHECK
OPTION2 = 1
contour simulation quantities
Integer OPTION3
specifies the dynamic quantity to contour (input).
OPTION3 = 0
Bus voltage - kV
Integer OPTION4
specifies the dynamic quantity to contour (input).
OPTION4 = 0
Bus voltage - kV
Integer OPTION5
(input).
10.60. SETDIAGRESOPF
This API routine is obsolete. It has been replaced by the API routine  setdiagresopf_2 .
Use this API to specify the OPF annotation options in the active Slider diagram.
This API routine was first introduced in release 33.2.0.
Batch command syntax:
BAT_SETDIAGRESOPF OPFBUSVOLTMAG OPFBUSPINJ OPFBUSQINJ OPFLOADSENS
OPFFXSSENS OPFSWSSENS
Python command syntax:
setdiagresopf(opfbusvoltmag, opfbuspinj, opfbusqinj, opfloadsens,
opffxssens, opfswssens)
Fortran command syntax:
CALL SETDIAGRESOPF(OPFBUSVOLTMAG, OPFBUSPINJ, OPFBUSQINJ, OPFLOADSENS,
OPFFXSSENS, OPFSWSSENS)
Where:
Integer OPFBUSVOLTMAG
bus voltage magnitude flag (input).
Integer OPFBUSPINJ
bus P injection flag (input).
Integer OPFBUSQINJ
bus Q injection flag (input).
Integer OPFLOADSENS
load sensitivities flag (input).
Integer OPFFXSSENS
fixed shunt sensitivities flag (input).
Integer OPFSWSSENS
switched shunt sensitivities flag (input).
10.61. SETDIAGRESOPF_2
Use this API to specify the OPF annotation options in the active Slider diagram.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SETDIAGRESOPF_2 SETSCOPE OPFBUSVOLTMAG OPFBUSPINJ OPFBUSQINJ
OPFLOADSENS OPFFXSSENS OPFSWSSENS
Python command syntax:
setdiagresopf_2(setscope, opfbusvoltmag, opfbuspinj, opfbusqinj,
opfloadsens, opffxssens, opfswssens)
Fortran command syntax:
CALL SETDIAGRESOPF_2(SETSCOPE, OPFBUSVOLTMAG, OPFBUSPINJ, OPFBUSQINJ,
OPFLOADSENS, OPFFXSSENS, OPFSWSSENS)
Where:
Integer SETSCOPE
is the scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer OPFBUSVOLTMAG
bus voltage magnitude flag (input).
Integer OPFBUSPINJ
bus P injection flag (input).
Integer OPFBUSQINJ
bus Q injection flag (input).
Integer OPFLOADSENS
load sensitivities flag (input).
Integer OPFFXSSENS
fixed shunt sensitivities flag (input).
Integer OPFSWSSENS
switched shunt sensitivities flag (input).
10.62. SETDIAGRESOPF_3
Use this API to specify the OPF annotation options in the active Slider diagram.
This API routine was first introduced in release 34.5.0.
Batch command syntax:
BAT_SETDIAGRESOPF_3 SETSCOPE OPFBUSVOLTMAG OPFBUSPINJ OPFBUSQINJ
OPFLOADSENS OPFFXSSENS OPFSWSSENS OPFMACSENS1 OPFMACSENS2 OPFMACSENS3
OPFMACSENS4 OPFMACSENS5
Python command syntax:
setdiagresopf_3(setscope, opfbusvoltmag, opfbuspinj, opfbusqinj,
opfloadsens, opffxssens, opfswssens, opfmacsens1, opfmacsens2,
opfmacsens3, opfmacsens4, opfmacsens5)
Fortran command syntax:
CALL SETDIAGRESOPF_3(SETSCOPE, OPFBUSVOLTMAG, OPFBUSPINJ, OPFBUSQINJ,
OPFLOADSENS, OPFFXSSENS, OPFSWSSENS, OPFMACSENS1, OPFMACSENS2,
OPFMACSENS3, OPFMACSENS4, OPFMACSENS5)
Where:
Integer SETSCOPE
is the scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer OPFBUSVOLTMAG
bus voltage magnitude flag (input).
Integer OPFBUSPINJ
bus P injection flag (input).
Integer OPFBUSQINJ
bus Q injection flag (input).
Integer OPFLOADSENS
load sensitivities flag (input).
Integer OPFFXSSENS
fixed shunt sensitivities flag (input).
Integer OPFSWSSENS
switched shunt sensitivities flag (input).
Integer OPFMACSENS1
machine sensitivities flag (input).
Integer OPFMACSENS2
machine sensitivities flag (input).
Integer OPFMACSENS3
machine sensitivities flag (input).
Integer OPFMACSENS4
machine sensitivities flag (input).
Integer OPFMACSENS5
machine sensitivities flag (input).
10.63. SETDIAGRESPFLOWCHECK
This API routine is obsolete. It has been replaced by the API routine  setdiagrespflowcheck_2 .
Use this API to specify the Power Flow voltage and range checking annotation options in the active Slider
diagram.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SETDIAGRESPFLOWCHECK LOGARR(1)..LOGARR(4) VLNWDT(1)..VLNWDT(8)
VLNSTY(1)..VLNSTY(8) VLTVAL(1)..VLTVAL(7) VLNCLRR(1)..VLNCLRR(8)
VLNCLRG(1)..VLNCLRG(8) VLNCLRB(1)..VLNCLRB(8) LINLOD LLODARR(1)
LLODARR(2) LLODCLR(1)..LLODCLR(3) BUSVLT(1) BUSVLT(2) BUSVLTWDT(1)
BUSVLTWDT(2) BUSCLRR(1) BUSCLRR(2) BUSCLRG(1) BUSCLRG(2) BUSCLRB(1)
BUSCLRB(2) OUTARR(1) OUTARR(2) OUTCLR(1)..OUTCLR(3) BRNRAT BARPERCENT
BARCLRR(1) BARCLRR(2) BARCLRR(3) BARCLRR(4) BARCLRG(1) BARCLRG(2)
BARCLRG(3) BARCLRG(4) BARCLRB(1) BARCLRB(2) BARCLRB(3) BARCLRB(4)
Python command syntax:
setdiagrespflowcheck(logarr, vlnwdt, vlnsty, vltval, vlnclrr, vlnclrg,
vlnclrb, linlod, llodarr, llodclr, busvlt, busvltwdt, busclrr, busclrg,
busclrb, outarr, outclr, brnrat, barpercent, barclrr, barclrg, barclrb)
Fortran command syntax:
CALL SETDIAGRESPFLOWCHECK(LOGARR, VLNWDT, VLNSTY, VLTVAL, VLNCLRR,
VLNCLRG, VLNCLRB, LINLOD, LLODARR, LLODCLR, BUSVLT, BUSVLTWDT, BUSCLRR,
BUSCLRG, BUSCLRB, OUTARR, OUTCLR, BRNRAT, BARPERCENT, BARCLRR, BARCLRG,
BARCLRB)
Where:
Integer LOGARR (4)
array of 4 elements specifying flag to determine what annotation is
applied. Each element has only two possible values. 0 = FALSE and 1
= TRUE(input).
LOGARR(1)
use Voltage level thresholds
LOGARR(2)
use Line ratings
LOGARR(3)
use Bus voltage
LOGARR(4)
use out of service
Integer VLNWDT (8)
array of 8 elements specifying the width of diagram elements that
fall in the appropriate voltage range(input).
VLNWDT(1)
base voltage < VLTVAL(1)
VLNWDT(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNWDT(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNWDT(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNWDT(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNWDT(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNWDT(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNWDT(8)
base voltage >= VLTVAL(7)
Integer VLNSTY (8)
array of 8 elements specifying the line style of diagram elements that
fall in the appropriate voltage range(input).
VLNSTY(1)
base voltage < VLTVAL(1)
VLNSTY(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNSTY(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNSTY(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNSTY(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNSTY(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNSTY(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNSTY(8)
base voltage >= VLTVAL(7)
Real VLTVAL (7)
set the voltage ranges used to assign annotation diagram. Base volt-
age values should be in ascending order (input).
Integer VLNCLRR (8)
array of 8 elements specifying the Red color component of diagram
elements that fall in the appropriate voltage range, 0->255(input).
VLNCLRR(1)
base voltage < VLTVAL(1)
VLNCLRR(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRR(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRR(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRR(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRR(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRR(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRR(8)
base voltage >= VLTVAL(7)
Integer VLNCLRG (8)
array of 8 elements specifying the Green color component of dia-
gram elements that fall in the appropriate voltage range, 0->255(in-
put).
VLNCLRG(1)
base voltage < VLTVAL(1)
VLNCLRG(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRG(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRG(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRG(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRG(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRG(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRG(8)
base voltage >= VLTVAL(7)
Integer VLNCLRB (8)
array of 8 elements specifying the Blue color component of diagram
elements that fall in the appropriate voltage range, 0->255(input).
VLNCLRB(1)
base voltage < VLTVAL(1)
VLNCLRB(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRB(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRB(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRB(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRB(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRB(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRB(8)
base voltage >= VLTVAL(7)
Real LINLOD
% loading for line rating (input).
Integer LLODARR (2)
array of 2 elements specifying the width and style of diagram items
that exceed the % of line loading(input).
LLODARR(1)
Line width >= 1
LLODARR(2)
Line style
Integer LLODCLR (3)
array of 3 elements specifying color for lines that exceed the % load-
ing rating, LINLOD(input).
LLODCLR(1)
0->255 Red component
LLODCLR(2)
0->255 Blue component
LLODCLR(3)
0->255 Green component
Real BUSVLT (2)
array of 2 elements specifying the bus voltage check Min and Max(in-
put).
BUSVLT(1)
Min. bus voltage
BUSVLT(2)
Max. bus voltage
Integer BUSVLTWDT (2)
array of 2 elements specifying the bus voltage check width of dia-
gram items at the Min and Max(input).
BUSVLTWDT(1)
Min. bus voltage width >= 1
BUSVLTWDT(2)
Max. bus voltage width >= 1
Integer BUSCLRR (2)
array of 2 elements specifying the Red color component of diagram
elements that fall in the appropriate bus voltage range, 0->255(in-
put).
BUSCLRR(1)
base voltage < BUSVLTWDT(1)
BUSCLRR(2)
BUSVLTWDT(1) >= base voltage <
BUSVLTWDT (2)
Integer BUSCLRG (2)
array of 2 elements specifying the Green color component of di-
agram elements that fall in the appropriate bus voltage range, 0-
>255(input).
BUSCLRG(1)
base voltage < BUSVLTWDT (1)
BUSCLRG(2)
BUSVLTWDT (1) >= base voltage <
BUSVLTWDT (2)
Integer BUSCLRB (2)
array of 2 elements specifying the Blue color component of diagram
elements that fall in the appropriate bus voltage range, 0->255(in-
put).
BUSCLRB(1)
base voltage < BUSVLTWDT (1)
BUSCLRB(2)
BUSVLTWDT(1) >= base voltage <
BUSVLTWDT (2)
Integer OUTARR (2)
array of 2 elements specifying the width and style of diagram items
that are out of service(input).
OUTARR(1)
Line width >= 1
OUTARR(2)
Line style
Integer OUTCLR (3)
array of 3 elements specifying color for diagram items that are out of
service(input).
OUTCLR(1)
0->255 Red component
OUTCLR(2)
0->255 Blue component
OUTCLR(3)
0->255 Green component
Integer BRNRAT
branch rating set (input).
BRNRAT = 0
RateA
BRNRAT = 1
RateB
BRNRAT = 2
RateC
Integer BARPERCENT (4)
array of 4 elements specifying percent overloads at which to apply
different color schemes for the line loading charts on the diagram(in-
put).
BARPERCENT(1)
first overload voltage point
BARPERCENT(2)
second overload voltage point
BARPERCENT(3)
third overload voltage point
BARPERCENT(4)
fourth overload voltage point
Integer BARCLRR (4)
array of 4 elements specifying the Red color component for the line
loading charts on the diagram, 0->255(input).
BARCLRR(1)
first line loading chart red value
BARCLRR(2)
second line loading chart red value
BARCLRR(3)
third line loading chart red value
BARCLRR(4)
fourth line loading chart red value
Integer BARCLRG (4)
array of 4 elements specifying the Green color component for the
line loading charts on the diagram, 0->255(input).
BARCLRG(1)
first line loading chart green value
BARCLRG(2)
second line loading chart green value
BARCLRG(3)
third line loading chart green value
BARCLRG(4)
fourth line loading chart green value
Integer BARCLRB (4)
array of 4 elements specifying the Blue color component for the line
loading charts on the diagram, 0->255(input).
BARCLRB(1)
first line loading chart blue value
BARCLRB(2)
second line loading chart blue value
BARCLRB(3)
third line loading chart blue value
BARCLRB(4)
fourth line loading chart blue value
10.64. SETDIAGRESPFLOWCHECK_2
This API routine is obsolete. It has been replaced by the API routine  setdiagrespflowcheck_3 .
Use this API to specify the Power Flow voltage and range checking annotation options in the active Slider
Diagram.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SETDIAGRESPFLOWCHECK_2 LOGARR(1) LOGARR(2) LINLOD LLODARR(1)
LLODARR(2) LLODCLR(1)..LLODCLR(3) BUSVLT(1) BUSVLT(2) BUSVLTWDT(1)
BUSVLTWDT(2) BUSCLRR(1) BUSCLRR(2) BUSCLRG(1) BUSCLRG(2) BUSCLRB(1)
BUSCLRB(2) BRNRAT BARPERCENT BARCLRR(1) BARCLRR(2) BARCLRR(3) BARCLRR(4)
BARCLRG(1) BARCLRG(2) BARCLRG(3) BARCLRG(4) BARCLRB(1) BARCLRB(2)
BARCLRB(3) BARCLRB(4)
Python command syntax:
setdiagrespflowcheck_2(logarr, linlod, llodarr, llodclr, busvlt,
busvltwdt, busclrr, busclrg, busclrb, brnrat, barpercent, barclrr,
barclrg, barclrb)
Fortran command syntax:
CALL SETDIAGRESPFLOWCHECK_2(LOGARR, LINLOD, LLODARR, LLODCLR, BUSVLT,
BUSVLTWDT, BUSCLRR, BUSCLRG, BUSCLRB, BRNRAT, BARPERCENT, BARCLRR,
BARCLRG, BARCLRB)
Where:
Integer LOGARR (2)
array of 2 elements specifying flag to determine what annotation is
applied. Each element has only two possible values. 0 = FALSE and 1
= TRUE(input).
LOGARR(1)
use Line ratings
LOGARR(2)
use Bus voltage
Real LINLOD
% loading for line rating (input).
Integer LLODARR (2)
array of 2 elements specifying the width and style of Diagram items
that exceed the % of line loading(input).
LLODARR(1)
Line width >= 1
LLODARR(2)
Line style
Integer LLODCLR (3)
array of 3 elements specifying the color for lines that exceed the %
loading rating, LINLOD(input).
LLODCLR(1)
0->255 Red component
LLODCLR(2)
0->255 Blue component
LLODCLR(3)
0->255 Green component
Real BUSVLT (2)
array of 2 elements specifying the bus voltage check Min and Max(in-
put).
BUSVLT(1)
Min. bus voltage
BUSVLT(2)
Max. bus voltage
Integer BUSVLTWDT (2)
array of 2 elements specifying the bus voltage check width of dia-
gram items at the Min and Max(input).
BUSVLTWDT(1)
Min. bus voltage width >= 1
BUSVLTWDT(2)
Max. bus voltage width >= 1
Integer BUSCLRR (2)
array of 2 elements specifying the Red color component of Diagram
elements that fall in the appropriate bus voltage range, 0->255(in-
put).
BUSCLRR(1)
base voltage < BUSVLTWDT(1)
BUSCLRR(2)
BUSVLTWDT(1) >= base voltage <
BUSVLTWDT (2)
Integer BUSCLRG (2)
array of 2 elements specifying the Green color component of Di-
agram elements that fall in the appropriate bus voltage range, 0-
>255(input).
BUSCLRG(1)
base voltage < BUSVLTWDT (1)
BUSCLRG(2)
BUSVLTWDT (1) >= base voltage <
BUSVLTWDT (2)
Integer BUSCLRB (2)
array of 2 elements specifying the Blue color component of Diagram
elements that fall in the appropriate bus voltage range, 0->255(in-
put).
BUSCLRB(1)
base voltage < BUSVLTWDT (1)
BUSCLRB(2)
BUSVLTWDT(1) >= base voltage <
BUSVLTWDT (2)
Integer BRNRAT
branch rating set (input).
BRNRAT = 0
RateA
BRNRAT = 1
RateB
BRNRAT = 2
RateC
Integer BARPERCENT (4)
array of 4 elements specifying percent overloads at which to apply
different color schemes for the line loading charts on the Diagram(in-
put).
BARPERCENT(1)
first overload voltage point
BARPERCENT(2)
second overload voltage point
BARPERCENT(3)
third overload voltage point
BARPERCENT(4)
fourth overload voltage point
Integer BARCLRR (4)
array of 4 elements specifying the Red color component for the line
loading charts on the Diagram, 0->255(input).
BARCLRR(1)
first line loading chart red value
BARCLRR(2)
second line loading chart red value
BARCLRR(3)
third line loading chart red value
BARCLRR(4)
fourth line loading chart red value
Integer BARCLRG (4)
array of 4 elements specifying the Green color component for the
line loading charts on the Diagram, 0->255(input).
BARCLRG(1)
first line loading chart green value
BARCLRG(2)
second line loading chart green value
BARCLRG(3)
third line loading chart green value
BARCLRG(4)
fourth line loading chart green value
Integer BARCLRB (4)
array of 4 elements specifying the Blue color component for the line
loading charts on the Diagram, 0->255(input).
BARCLRB(1)
first line loading chart blue value
BARCLRB(2)
second line loading chart blue value
BARCLRB(3)
third line loading chart blue value
BARCLRB(4)
fourth line loading chart blue value
10.65. SETDIAGRESPFLOWCHECK_3
Use this API to specify the Power Flow voltage and range checking annotation options in the active Slider
Diagram.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SETDIAGRESPFLOWCHECK_3 SETSCOPE LOGARR(1)..LOGARR(2) LINLOD
LLODARR(1)..LLODARR(2) LLODCLR(1)..LLODCLR(3) BUSVLT(1)..BUSVLT(2)
BUSVLTWDT(1)..BUSVLTWDT(2) BUSCLRR(1)..BUSCLRR(2) BUSCLRG(1)..BUSCLRG(2)
BUSCLRB(1)..BUSCLRB(2) BRNRAT BARPERCENT(1)..BARPERCENT(4)
BARCLRR(1)..BARCLRR(4) BARCLRG(1)..BARCLRG(4) BARCLRB(1)..BARCLRB(4)
TBARCHRT
Python command syntax:
setdiagrespflowcheck_3(setscope, logarr, linlod, llodarr, llodclr, busvlt,
busvltwdt, busclrr, busclrg, busclrb, brnrat, barpercent, barclrr,
barclrg, barclrb, tbarchrt)
Fortran command syntax:
CALL SETDIAGRESPFLOWCHECK_3(SETSCOPE, LOGARR, LINLOD, LLODARR, LLODCLR,
BUSVLT, BUSVLTWDT, BUSCLRR, BUSCLRG, BUSCLRB, BRNRAT, BARPERCENT,
BARCLRR, BARCLRG, BARCLRB, TBARCHRT)
Where:
Integer SETSCOPE
scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
dettings for the active diagram
Integer LOGARR (2)
array of 2 elements specifying flag to determine what annotation is
applied. Each element has only two possible values. 0 = FALSE and 1
= TRUE(input).
LOGARR(1)
use Line ratings
LOGARR(2)
use Bus voltage
Real LINLOD
% loading for line rating (input).
Integer LLODARR (2)
array of 2 elements specifying the width and style of Diagram items
that exceed the % of line loading(input).
LLODARR(1)
Line width >= 1
LLODARR(2)
Line style
Integer LLODCLR (3)
array of 3 elements specifying color for lines that exceed the % load-
ing rating, LINLOD(input).
LLODCLR(1)
0->255 Red component
LLODCLR(2)
0->255 Blue component
LLODCLR(3)
0->255 Green component
Real BUSVLT (2)
array of 2 elements specifying the bus voltage check Min and Max(in-
put).
BUSVLT(1)
Min. bus voltage
BUSVLT(2)
Max. bus voltage
Integer BUSVLTWDT (2)
array of 2 elements specifying the bus voltage check width of dia-
gram items at the Min and Max(input).
BUSVLTWDT(1)
Min. bus voltage width >= 1
BUSVLTWDT(2)
Max. bus voltage width >= 1
Integer BUSCLRR (2)
array of 2 elements specifying the Red color component of Diagram
elements that fall in the appropriate bus voltage range, 0->255(in-
put).
BUSCLRR(1)
base voltage < BUSVLTWDT(1)
BUSCLRR(2)
BUSVLTWDT(1) >= base voltage <
BUSVLTWDT (2)
Integer BUSCLRG (2)
array of 2 elements specifying the Green color component of Di-
agram elements that fall in the appropriate bus voltage range, 0-
>255(input).
BUSCLRG(1)
base voltage < BUSVLTWDT (1)
BUSCLRG(2)
BUSVLTWDT (1) >= base voltage <
BUSVLTWDT (2)
Integer BUSCLRB (2)
array of 2 elements specifying the Blue color component of Diagram
elements that fall in the appropriate bus voltage range, 0->255(in-
put).
BUSCLRB(1)
base voltage < BUSVLTWDT (1)
BUSCLRB(2)
BUSVLTWDT(1) >= base voltage <
BUSVLTWDT (2)
Integer BRNRAT
branch rating set (input).
BRNRAT = 1
Rate1
BRNRAT = 2
Rate2
BRNRAT = 3
Rate3
BRNRAT = 4
Rate4
BRNRAT = 5
Rate5
BRNRAT = 6
Rate6
BRNRAT = 7
Rate7
BRNRAT = 8
Rate8
BRNRAT = 9
Rate9
BRNRAT = 10
Rate10
BRNRAT = 11
Rate11
BRNRAT = 12
Rate12
Integer BARPERCENT (4)
array of 4 elements specifying percent overloads at which to apply
different color schemes for the line loading charts on the Diagram(in-
put).
BARPERCENT(1)
first overload voltage point
BARPERCENT(2)
second overload voltage point
BARPERCENT(3)
third overload voltage point
BARPERCENT(4)
fourth overload voltage point
Integer BARCLRR (4)
array of 4 elements specifying the Red color component for the line
loading charts on the Diagram, 0->255(input).
BARCLRR(1)
first line loading chart red value
BARCLRR(2)
second line loading chart red value
BARCLRR(3)
third line loading chart red value
BARCLRR(4)
fourth line loading chart red value
Integer BARCLRG (4)
array of 4 elements specifying the Green color component for the
line loading charts on the Diagram, 0->255(input).
BARCLRG(1)
first line loading chart green value
BARCLRG(2)
second line loading chart green value
BARCLRG(3)
third line loading chart green value
BARCLRG(4)
fourth line loading chart green value
Integer BARCLRB (4)
array of 4 elements specifying the Blue color component for the line
loading charts on the Diagram, 0->255(input).
BARCLRB(1)
first line loading chart blue value
BARCLRB(2)
second line loading chart blue value
BARCLRB(3)
third line loading chart blue value
BARCLRB(4)
fourth line loading chart blue value
Integer TBARCHRT
toggle for the display of the line loading bar charts (input).
10.66. SETDIAGRESPFLOWCHECK_4
Use this API to specify the Power Flow voltage and range checking annotation options in the active Slider
Diagram.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_SETDIAGRESPFLOWCHECK_4 SETSCOPE LOGARR(1)..LOGARR(3) LINLOD
LLODARR(1)..LLODARR(2) LLODCLR(1)..LLODCLR(3) BUSVLT(1)..BUSVLT(2)
BUSVLTWDT(1)..BUSVLTWDT(2) BUSCLRR(1)..BUSCLRR(2) BUSCLRG(1)..BUSCLRG(2)
BUSCLRB(1)..BUSCLRB(2) BRNRAT BARPERCENT(1)..BARPERCENT(4)
BARCLRR(1)..BARCLRR(4) BARCLRG(1)..BARCLRG(4) BARCLRB(1)..BARCLRB(4)
TBARCHRT SWDRAT
Python command syntax:
setdiagrespflowcheck_4(setscope, logarr, linlod, llodarr, llodclr, busvlt,
busvltwdt, busclrr, busclrg, busclrb, brnrat, barpercent, barclrr,
barclrg, barclrb, tbarchrt, swdrat)
Fortran command syntax:
CALL SETDIAGRESPFLOWCHECK_4(SETSCOPE, LOGARR, LINLOD, LLODARR, LLODCLR,
BUSVLT, BUSVLTWDT, BUSCLRR, BUSCLRG, BUSCLRB, BRNRAT, BARPERCENT,
BARCLRR, BARCLRG, BARCLRB, TBARCHRT, SWDRAT)
Where:
Integer SETSCOPE
scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
dettings for the active diagram
Integer LOGARR (3)
array of 3 elements specifying flag to determine what annotation is
applied. Each element has only two possible values. 0 = FALSE and 1
= TRUE(input).
LOGARR(1)
use Branch ratings
LOGARR(2)
use Bus voltage
LOGARR(3)
use SWD ratings
Real LINLOD
% loading for line rating (input).
Integer LLODARR (2)
array of 2 elements specifying the width and style of Diagram items
that exceed the % of line loading(input).
LLODARR(1)
Line width >= 1
LLODARR(2)
Line style
Integer LLODCLR (3)
array of 3 elements specifying color for lines that exceed the % load-
ing rating, LINLOD(input).
LLODCLR(1)
0->255 Red component
LLODCLR(2)
0->255 Blue component
LLODCLR(3)
0->255 Green component
Real BUSVLT (2)
array of 2 elements specifying the bus voltage check Min and Max(in-
put).
BUSVLT(1)
Min. bus voltage
BUSVLT(2)
Max. bus voltage
Integer BUSVLTWDT (2)
array of 2 elements specifying the bus voltage check width of dia-
gram items at the Min and Max(input).
BUSVLTWDT(1)
Min. bus voltage width >= 1
BUSVLTWDT(2)
Max. bus voltage width >= 1
Integer BUSCLRR (2)
array of 2 elements specifying the Red color component of Diagram
elements that fall in the appropriate bus voltage range, 0->255(in-
put).
BUSCLRR(1)
base voltage < BUSVLTWDT(1)
BUSCLRR(2)
BUSVLTWDT(1) >= base voltage <
BUSVLTWDT (2)
Integer BUSCLRG (2)
array of 2 elements specifying the Green color component of Di-
agram elements that fall in the appropriate bus voltage range, 0-
>255(input).
BUSCLRG(1)
base voltage < BUSVLTWDT (1)
BUSCLRG(2)
BUSVLTWDT (1) >= base voltage <
BUSVLTWDT (2)
Integer BUSCLRB (2)
array of 2 elements specifying the Blue color component of Diagram
elements that fall in the appropriate bus voltage range, 0->255(in-
put).
BUSCLRB(1)
base voltage < BUSVLTWDT (1)
BUSCLRB(2)
BUSVLTWDT(1) >= base voltage <
BUSVLTWDT (2)
Integer BRNRAT
branch rating set (input).
BRNRAT = 1
Rate1
BRNRAT = 2
Rate2
BRNRAT = 3
Rate3
BRNRAT = 4
Rate4
BRNRAT = 5
Rate5
BRNRAT = 6
Rate6
BRNRAT = 7
Rate7
BRNRAT = 8
Rate8
BRNRAT = 9
Rate9
BRNRAT = 10
Rate10
BRNRAT = 11
Rate11
BRNRAT = 12
Rate12
Integer BARPERCENT (4)
array of 4 elements specifying percent overloads at which to apply
different color schemes for the line loading charts on the Diagram(in-
put).
BARPERCENT(1)
first overload voltage point
BARPERCENT(2)
second overload voltage point
BARPERCENT(3)
third overload voltage point
BARPERCENT(4)
fourth overload voltage point
Integer BARCLRR (4)
array of 4 elements specifying the Red color component for the line
loading charts on the Diagram, 0->255(input).
BARCLRR(1)
first line loading chart red value
BARCLRR(2)
second line loading chart red value
BARCLRR(3)
third line loading chart red value
BARCLRR(4)
fourth line loading chart red value
Integer BARCLRG (4)
array of 4 elements specifying the Green color component for the
line loading charts on the Diagram, 0->255(input).
BARCLRG(1)
first line loading chart green value
BARCLRG(2)
second line loading chart green value
BARCLRG(3)
third line loading chart green value
BARCLRG(4)
fourth line loading chart green value
Integer BARCLRB (4)
array of 4 elements specifying the Blue color component for the line
loading charts on the Diagram, 0->255(input).
BARCLRB(1)
first line loading chart blue value
BARCLRB(2)
second line loading chart blue value
BARCLRB(3)
third line loading chart blue value
BARCLRB(4)
fourth line loading chart blue value
Integer TBARCHRT
toggle for the display of the line loading bar charts (input).
Integer SWDRAT
SWD rating set (input).
SWDRAT = 1
Rate1
SWDRAT = 2
Rate2
SWDRAT = 3
Rate3
SWDRAT = 4
Rate4
SWDRAT = 5
Rate5
SWDRAT = 6
Rate6
SWDRAT = 7
Rate7
SWDRAT = 8
Rate8
SWDRAT = 9
Rate9
SWDRAT = 10
Rate10
SWDRAT = 11
Rate11
SWDRAT = 12
Rate12
10.67. SETDIAGRESPFLOWOPTIONS
This API routine is obsolete. It has been replaced by the API routine  setdiagrespflowoptions_2 .
Use this API to specify the basic Power Flow annotation options in the active Slider diagram.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SETDIAGRESPFLOWOPTIONS BRNANN FLWOPT BUSANN BUSVLT EQPANN DIAGTTL
PMVALINE PMVATRAN USEPGMSET
Python command syntax:
setdiagrespflowoptions(brnann, flwopt, busann, busvlt, eqpann, diagttl,
pmvaline, pmvatran, usepgmset)
Fortran command syntax:
CALL SETDIAGRESPFLOWOPTIONS(BRNANN, FLWOPT, BUSANN, BUSVLT, EQPANN,
DIAGTTL, PMVALINE, PMVATRAN, USEPGMSET)
Where:
Integer BRNANN
branch annotation (input).
BRNANN = 0
MW/MVAR flows
BRNANN = 1
MVA
BRNANN = 2
MVA/% rating
BRNANN = 3
Amps/pu current
BRNANN = 4
MW/%rating
BRNANN = 5
Amps/% rating
BRNANN = 6
None
Integer FLWOPT
flow direction (input).
FLWOPT = 0
arrows
FLWOPT = 1
signs
Integer BUSANN
bus ID annotation (input).
BUSANN = 0
number, no name
BUSANN = 1
name, no number
BUSANN = 2
number and name
BUSANN = 3
no number, no name
Integer BUSVLT
bus voltage annotation (input).
BUSVLT = 0
magnitude (pu)
BUSVLT = 1
magnitude (kV)
BUSVLT = 2
angle (degrees)
BUSVLT = 3
magnitude (pu) and angle (degrees)
BUSVLT = 4
magnitude (pu) and magnitude (kV)
BUSVLT = 5
magnitude (kV) and angle (degrees)
BUSVLT = 7
magnitude (pu), magnitude (kV) and angle
(degrees)
BUSVLT = 8
none
Integer EQPANN
equipment annotation (input).
EQPANN = 0
MW/MVAR
EQPANN = 1
MVA
EQPANN = 2
none
Character*260 DIAGTTL
diagram title (input).
Integer PMVALINE
loading basis for % loading on non-transformer branches (input).
PMVALINE = 0
current loading
PMVALINE = 1
MVA loading
Integer PMVATRAN
loading basis for % loading on transformer branches (input).
PMVATRAN = 0
current loading
PMVATRAN = 1
MVA loading
Integer USEPGMSET
flag for system or diagram settings for displaying MVATrans and MVA-
Line values (input).
USEPGMSET = 0
use diagram settings
USEPGMSET = 1
use System settings
10.68. SETDIAGRESPFLOWOPTIONS_2
This API routine is obsolete. It has been replaced by the API routine  setdiagrespflowoptions_3 .
Use this API to specify the basic Power Flow annotation options in the active Slider diagram.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SETDIAGRESPFLOWOPTIONS_2 BRNANN FLWOPT BUSVLT PMVALINE PMVATRAN
USEPGMSET DIAGTTL
Python command syntax:
setdiagrespflowoptions_2(brnann, flwopt, busvlt, pmvaline, pmvatran,
usepgmset, diagttl)
Fortran command syntax:
CALL SETDIAGRESPFLOWOPTIONS_2(BRNANN, FLWOPT, BUSVLT, PMVALINE, PMVATRAN,
USEPGMSET, DIAGTTL)
Where:
Integer BRNANN
branch annotation (input).
BRNANN = 0
MW/MVAR flows
BRNANN = 1
MVA
BRNANN = 2
MVA/% rating
BRNANN = 3
Amps/pu current
BRNANN = 4
MW/%rating
BRNANN = 5
Amps/% rating
BRNANN = 6
None
Integer FLWOPT
flow direction (input).
FLWOPT = 0
arrows
FLWOPT = 1
signs
Integer BUSVLT
bus voltage annotation (input).
BUSVLT = 0
magnitude (pu)
BUSVLT = 1
magnitude (kV)
BUSVLT = 2
angle (degrees)
BUSVLT = 3
magnitude (pu) and angle (degrees)
BUSVLT = 4
magnitude (pu) and magnitude (kV)
BUSVLT = 5
magnitude (kV) and angle (degrees)
BUSVLT = 7
magnitude (pu), magnitude (kV) and angle
(degrees)
BUSVLT = 8
none
Integer PMVALINE
loading basis for % loading on non-transformer branches (input).
PMVALINE = 0
current loading
PMVALINE = 1
MVA loading
Integer PMVATRAN
loading basis for % loading on transformer branches (input).
PMVATRAN = 0
current loading
PMVATRAN = 1
MVA loading
Integer USEPGMSET
flag for system or diagram settings for displaying MVATrans and MVA-
Line values (input).
USEPGMSET = 0
use diagram settings
USEPGMSET = 1
use System settings
Character*260 DIAGTTL
diagram title (input).
10.69. SETDIAGRESPFLOWOPTIONS_3
Use this API to specify the basic Power Flow annotation options in the active Slider diagram.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SETDIAGRESPFLOWOPTIONS_3 SETSCOPE BRNANN FLWOPT BUSVLT EQIPANN
PMVALINE PMVATRAN USEPGMSET MSLOPT BUSIDANN BRNIDANN EQIPIDANN
Python command syntax:
setdiagrespflowoptions_3(setscope, brnann, flwopt, busvlt, eqipann,
pmvaline, pmvatran, usepgmset, mslopt, busidann, brnidann, eqipidann)
Fortran command syntax:
CALL SETDIAGRESPFLOWOPTIONS_3(SETSCOPE, BRNANN, FLWOPT, BUSVLT, EQIPANN,
PMVALINE, PMVATRAN, USEPGMSET, MSLOPT, BUSIDANN, BRNIDANN, EQIPIDANN)
Where:
Integer SETSCOPE
scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer BRNANN
branch annotation (input).
BRNANN = 0
MW/MVAR flows
BRNANN = 1
MVA
BRNANN = 2
MVA/% rating
BRNANN = 3
Amps/pu current
BRNANN = 4
MW/%rating
BRNANN = 5
Amps/% rating
BRNANN = 6
none
Integer FLWOPT
flow direction (input).
FLWOPT = 0
arrows
FLWOPT = 1
signs
Integer BUSVLT
bus voltage annotation (input).
BUSVLT = 0
magnitude (pu)
BUSVLT = 1
magnitude (kV)
BUSVLT = 2
angle (degrees)
BUSVLT = 3
magnitude (pu) and angle (degrees)
BUSVLT = 4
magnitude (pu) and magnitude (kV)
BUSVLT = 5
magnitude (kV) and angle (degrees)
BUSVLT = 7
magnitude (pu), magnitude (kV) and angle
(degrees)
BUSVLT = 8
none
Integer EQIPANN
equipment annotation (input).
EQIPANN = 0
MW/Mvar
EQIPANN = 1
MVA
EQIPANN = 2
MW
EQIPANN = 3
Mvar
EQIPANN = 4
None
Integer PMVALINE
loading basis for % loading on non-transformer branches (input).
PMVALINE = 0
current loading
PMVALINE = 1
MVA loading
Integer PMVATRAN
loading basis for % loading on transformer branches (input).
PMVATRAN = 0
current loading
PMVATRAN = 1
MVA loading
Integer USEPGMSET
flag for system or diagram settings for displaying MVATrans and MVA-
Line values (input).
USEPGMSET = 0
use diagram settings
USEPGMSET = 1
use System settings
Integer MSLOPT
multi-section line (MSL) option (input).
MSLOPT = 0
MSL are not displayed
MSLOPT = 1
MSL are displayed
Integer BUSIDANN
bus id annotation (input).
BUSIDANN = 0
bus number only
BUSIDANN = 1
bus name only
BUSIDANN = 2
bus number and bus name
BUSIDANN = 3
none
Integer BRNIDANN
branch Id annotation (input).
BRNIDANN = 0
branch Ids are not displayed
BRNIDANN = 1
branch Ids are displayed
Integer EQIPIDANN
equipment Id annotation (input).
EQIPIDANN = 0
equipment Ids are not displayed
EQIPIDANN = 1
equipment Ids are displayed
10.70. SETDIAGRESREL
This API routine is obsolete. It has been replaced by the API routine  setdiagresrel_2 .
Use this API to specify the reliability annotation options in the active Slider diagram.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_SETDIAGRESREL OUTMODE MODE BUSMODE CNTBUS CNTBRN DETBUS DETBRN PRBBUS
PRBBRN VOLTREC CNTLABEL CNTLIST
Python command syntax:
setdiagresrel(outmode, mode, busmode, cntbus, cntbrn, detbus, detbrn,
prbbus, prbbrn, voltrec, cntlabel, cntlist)
Fortran command syntax:
CALL SETDIAGRESREL(OUTMODE, MODE, BUSMODE, CNTBUS, CNTBRN, DETBUS, DETBRN,
PRBBUS, PRBBRN, VOLTREC, CNTLABEL, CNTLIST)
Where:
Integer OUTMODE
mode of results displayed (input).
OUTMODE = 1
post contingency stage
OUTMODE = 2
post tripping stage
OUTMODE = 3
post corrective actions stage
Integer MODE
type of reliability results displayed (input).
MODE = 0
contingency analysis results
MODE = 1
deterministic reliability results
MODE = 2
probabilistic reliability results
Integer BUSMODE
mode of bus reporting (input).
BUSMODE = 0
bus voltage violations
BUSMODE = 1
bus load curtailments
Integer CNTBUS
If MODE = 0, is the option to specify whether Bus voltage is displayed
(input).
CNTBUS = 0
don't display Bus voltage
CNTBUS = 1
display Bus voltage
Integer CNTBRN
If MODE = 0, is the option to specify whether Branch flow loading is
displayed (input).
CNTBRN = 0
don't display Branch flow loading
CNTBRN = 1
display MVA loading
CNTBRN = 2
display Percent (%)
CNTBRN = 3
display both MVA and Percent (%)
Integer DETBUS
If MODE = 1, is the option to specify which bus voltage violations are
displayed. Non-zero values may be summed (input).
DETBUS = 0
don't display bus voltage violations
DETBUS = 1
# of contingencies resulting in violations
DETBUS = 2
contingency with maximum violation
DETBUS = 4
average violations (AV)
DETBUS = 8
maximum violation (MV)
Integer DETBRN
If MODE = 1, is the option to specify which branch flow overloading
violations are displayed (input).
DETBRN = 0
don't display bus voltage violations
DETBRN = 1
# of contingencies resulting in violations
DETBRN = 2
Contingency with maximum loading
DETBRN = 4
available capacity (AC)
DETBRN = 6
maximum loading % (ML)
DETBRN = 8
average violations (AV)
Integer PRBBUS
If MODE = 2, is the option to specify which bus voltage violations are
displayed (input).
PRBBUS = 0
don't display bus voltage violations
PRBBUS = 1
frequency (OC/Y)
PRBBUS = 2
impact (VI)
PRBBUS = 4
probability (H/Y)
PRBBUS = 8
expected energy curtailed
Integer PRBBRN
If MODE = 2, is the option to specify which branch flow overloading
violations are displayed (input).
PRBBRN = 0
don't display bus voltage violations
PRBBRN = 1
frequency (OC/Y)s
PRBBRN = 2
impact (FI)
PRBBRN = 4
probability (H/Y)
Integer VOLTREC
index into the voltage limit record array for the current DFAX file (in-
put).
Character*32 CNTLABEL
contingency to display results for (input).
Integer CNTLIST
what contingencies are listed for selection (input).
CNTLIST = 1
all contingencies are listed
CNTLIST = 2
only those contingencies that cause overload-
ing violations are listed
CNTLIST = 3
only those contingencies that cause viola-
tions are listed
10.71. SETDIAGRESREL_2
This API routine is obsolete. It has been replaced by the API routine  setdiagresrel_3 .
Use this API to specify the reliability annotation options in the active Slider diagram.
This API routine was first introduced in release 33.1.0.
Batch command syntax:
BAT_SETDIAGRESREL_2 OUTMODE RELMODE BUSMODE BUSDETANN BRNDETANN BUSPRBANN
BRNPRBANN VOLTREC
Python command syntax:
setdiagresrel_2(outmode, relmode, busmode, busdetann, brndetann,
busprbann, brnprbann, voltrec)
Fortran command syntax:
CALL SETDIAGRESREL_2(OUTMODE, RELMODE, BUSMODE, BUSDETANN, BRNDETANN,
BUSPRBANN, BRNPRBANN, VOLTREC)
Where:
Integer OUTMODE
mode of results displayed (input).
OUTMODE = 1
post contingency stage
OUTMODE = 2
post tripping stage
OUTMODE = 3
post corrective actions stage
Integer RELMODE
type of reliability results displayed (input).
RELMODE = 0
deterministic reliability results
RELMODE = 1
probabilistic reliability results
Integer BUSMODE
mode of bus reporting (input).
BUSMODE = 0
bus voltage violations
BUSMODE = 1
bus load curtailments
Integer BUSDETANN
If MODE = 1, is the option to specify which bus voltage violations are
displayed (input).
BUSDETANN = 0
don't display Bus voltage violations
BUSDETANN = BUSDE-
TANN + 1
# of contingencies resulting in violations
BUSDETANN = BUSDE-
TANN + 2
contingency with maximum violations
BUSDETANN = BUSDE-
TANN + 4
average violations (AV)
BUSDETANN = BUSDE-
TANN + 8
maximum violations (MV)
Integer BRNDETANN
If MODE = 1, is the option to specify which branch flow overloading
violations are displayed (input).
BRNDETANN = 0
don't display branch flow violations
BRNDETANN = BRNDE-
TANN + 1
# of contingencies resulting in violations
BRNDETANN = BRNDE-
TANN + 2
contingency with maximum loading
BRNDETANN = BRNDE-
TANN + 4
available capacity (AC)
BRNDETANN = BRNDE-
TANN + 8
average violations (AV)
BRNDETANN = BRNDE-
TANN + 16
maximum loading % (ML)
Integer BUSPRBANN
If MODE = 2, is the option to specify which bus voltage violations are
displayed (input).
BUSPRBANN = 0
don't display Bus voltage violations
BUSPRBANN =
BUSPRBANN + 1
frequency (OC/Y)
BUSPRBANN =
BUSPRBANN + 2
impact (VI)
BUSPRBANN =
BUSPRBANN + 4
probability (H/Y)
BUSPRBANN =
BUSPRBANN + 8
expected energy curtailed
Integer BRNPRBANN
If MODE = 2, is the option to specify which branch flow overloading
violations are displayed (input).
BRNPRBANN = 0
don't display branch flow violations
BRNPRBANN = BRN-
PRBANN + 1
Ffrequency (OC/Y)
BRNPRBANN = BRN-
PRBANN + 2
impact (VI)
BRNPRBANN = BRN-
PRBANN + 4
probability (H/Y)
Integer VOLTREC
index into the voltage limit record array for the current DFAX file (in-
put).
10.72. SETDIAGRESREL_3
Use this API to specify the reliability annotation options in the active Slider diagram.
This API routine was first introduced in release 33.1.0.
Batch command syntax:
BAT_SETDIAGRESREL_3 SETSCOPE OUTMODE RELMODE BUSMODE BUSDETANN BRNDETANN
BUSPRBANN BRNPRBANN VOLTREC
Python command syntax:
setdiagresrel_3(setscope, outmode, relmode, busmode, busdetann, brndetann,
busprbann, brnprbann, voltrec)
Fortran command syntax:
CALL SETDIAGRESREL_3(SETSCOPE, OUTMODE, RELMODE, BUSMODE, BUSDETANN,
BRNDETANN, BUSPRBANN, BRNPRBANN, VOLTREC)
Where:
Integer SETSCOPE
scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer OUTMODE
mode of results displayed (input).
OUTMODE = 1
post contingency stage
OUTMODE = 2
post tripping stage
OUTMODE = 3
post corrective actions stage
Integer RELMODE
type of reliability results displayed (input).
RELMODE = 0
deterministic reliability results
RELMODE = 1
probabilistic reliability results
Integer BUSMODE
mode of bus reporting (input).
BUSMODE = 0
bus voltage violations
BUSMODE = 1
bus load curtailments
Integer BUSDETANN
If MODE = 1, is the option to specify which bus voltage violations are
displayed (input).
BUSDETANN = 0
don't display Bus voltage violations
BUSDETANN = BUSDE-
TANN + 1
# of contingencies resulting in violations
BUSDETANN = BUSDE-
TANN + 2
contingency with maximum violations
BUSDETANN = BUSDE-
TANN + 4
average violations (AV)
BUSDETANN = BUSDE-
TANN + 8
maximum violations (MV)
Integer BRNDETANN
If MODE = 1, is the option to specify which branch flow overloading
violations are displayed (input).
BRNDETANN = 0
don't display branch flow violations
BRNDETANN = BRNDE-
TANN + 1
# of contingencies resulting in violations
BRNDETANN = BRNDE-
TANN + 2
contingency with maximum loading
BRNDETANN = BRNDE-
TANN + 4
available capacity (AC)
BRNDETANN = BRNDE-
TANN + 8
average violations (AV)
BRNDETANN = BRNDE-
TANN + 16
maximum loading % (ML)
Integer BUSPRBANN
If MODE = 2, is the option to specify which bus voltage violations are
displayed (input).
BUSPRBANN = 0
don't display Bus voltage violations
BUSPRBANN =
BUSPRBANN + 1
frequency (OC/Y)
BUSPRBANN =
BUSPRBANN + 2
impact (VI)
BUSPRBANN =
BUSPRBANN + 4
probability (H/Y)
BUSPRBANN =
BUSPRBANN + 8
expected energy curtailed
Integer BRNPRBANN
If MODE = 2, is the option to specify which branch flow overloading
violations are displayed (input).
BRNPRBANN = 0
don't display branch flow violations
BRNPRBANN = BRN-
PRBANN + 1
frequency (OC/Y)
BRNPRBANN = BRN-
PRBANN + 2
impact (VI)
BRNPRBANN = BRN-
PRBANN + 4
probability (H/Y)
Integer VOLTREC
index into the voltage limit record array for the current DFAX file (in-
put).
10.73. SETDIAGRESSCGR
Use this API to specify the short circuit analysis voltage and range checking annotation options in the ac-
tive Slider diagram.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SETDIAGRESSCGR USEVLT VLNWDT(1)..VLNWDT(8) VLNSTY(1)..VLNSTY(8)
VLTVAL(1)..VLTVAL(7) VLNCLRR(1)..VLNCLRR(8) VLNCLRG(1)..VLNCLRG(8)
VLNCLRB(1)..VLNCLRB(8) OUTWDT OUTSTY OUTCLR(1)..OUTCLR(3) FLTWDT FLTSTY
FLTCLR(1)..FLTCLR(3) BUSANN
Python command syntax:
setdiagresscgr(usevlt, vlnwdt, vlnsty, vltval, vlnclrr, vlnclrg, vlnclrb,
outwdt, outsty, outclr, fltwdt, fltsty, fltclr, busann)
Fortran command syntax:
CALL SETDIAGRESSCGR(USEVLT, VLNWDT, VLNSTY, VLTVAL, VLNCLRR, VLNCLRG,
VLNCLRB, OUTWDT, OUTSTY, OUTCLR, FLTWDT, FLTSTY, FLTCLR, BUSANN)
Where:
Integer USEVLT
flag to apply voltage level annotation to the diagram elements (in-
put).
USEVLT = 0
don't apply voltage level annotation
USEVLT = 1
apply voltage level annotation
Integer VLNWDT (8)
array of 8 elements specifying width of diagram elements that fall in
the appropriate voltage range(input).
VLNWDT(1)
base voltage < VLTVAL(1)
VLNWDT(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNWDT(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNWDT(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNWDT(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNWDT(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNWDT(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNWDT(8)
base voltage >= VLTVAL(7)
Integer VLNSTY (8)
array of 8 elements specifying line style of diagram elements that fall
in the appropriate voltage range(input).
VLNSTY(1)
base voltage < VLTVAL(1)
VLNSTY(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNSTY(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNSTY(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNSTY(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNSTY(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNSTY(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNSTY(8)
base voltage >= VLTVAL(7)
Real VLTVAL (7)
voltage ranges used to assign annotation diagram. Base voltage val-
ues should be in ascending order (input).
Integer VLNCLRR (8)
array of 8 elements specifying set the Red color component of dia-
gram elements that fall in the appropriate voltage range, 0->255(in-
put).
VLNCLRR(1)
base voltage < VLTVAL(1)
VLNCLRR(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRR(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRR(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRR(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRR(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRR(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRR(8)
base voltage >= VLTVAL(7)
Integer VLNCLRG (8)
array of 8 elements specifying set Green color component of diagram
elements that fall in the appropriate voltage range, 0->255(input).
VLNCLRG(1)
base voltage < VLTVAL(1)
VLNCLRG(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRG(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRG(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRG(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRG(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRG(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRG(8)
base voltage >= VLTVAL(7)
Integer VLNCLRB (8)
array of 8 elements specifying set Blue color component of diagram
elements that fall in the appropriate voltage range, 0->255(input).
VLNCLRB(1)
base voltage < VLTVAL(1)
VLNCLRB(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRB(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRB(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRB(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRB(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRB(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRB(8)
base voltage >= VLTVAL(7)
Integer OUTWDT
line width applied to out of service diagram items, >= 1 (input).
Integer OUTSTY
line style applied to out of service diagram items (input).
Integer OUTCLR (3)
array of 3 elements specifying color for diagram items that are out of
service(input).
OUTCLR(1)
0->255 Red component
OUTCLR(2)
0->255 Blue component
OUTCLR(3)
0->255 Green component
Integer FLTWDT
line width applied to the faulted bus diagram item, >= 1 (input).
Integer FLTSTY
line style applied to the faulted bus diagram item (input).
Integer FLTCLR (3)
array of 3 elements specifying color for Diagram items that are out of
service(input).
FLTCLR(1)
0->255 Red component
FLTCLR(2)
0->255 Blue component
FLTCLR(3)
0->255 Green component
Integer BUSANN
bus ID annotation (input).
BUSANN = 0
number, no name
BUSANN = 1
name, no number
BUSANN = 2
number and name
BUSANN = 3
no number, no name
10.74. SETDIAGRESTYPEACC
Use this API to set the type of results displayed in the active Slider diagram to ACCC results. Requires that
current network elements are being displayed in the diagram view.
This API routine was first introduced in release 33.1.0.
Batch command syntax:
BAT_SETDIAGRESTYPEACC
Python command syntax:
setdiagrestypeacc()
Fortran command syntax:
CALL SETDIAGRESTYPEACC
10.75. SETDIAGRESTYPEASCC
Use this API to set the type of results displayed in the active Slider diagram to ASCC fault calculation results.
Requires that current network elements are being displayed in the diagram view.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_SETDIAGRESTYPEASCC
Python command syntax:
setdiagrestypeascc()
Fortran command syntax:
CALL SETDIAGRESTYPEASCC
10.76. SETDIAGRESTYPEDATA
Use this API to set the type of results displayed in the active Slider diagram to impedance data values. Re-
quires that current network elements are being displayed in the diagram view.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SETDIAGRESTYPEDATA
Python command syntax:
setdiagrestypedata()
Fortran command syntax:
CALL SETDIAGRESTYPEDATA
10.77. SETDIAGRESTYPEDYN
Use this API to set the type of results displayed in the active Slider diagram to Dynamics data results. Re-
quires that current network elements are being displayed in the diagram view.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_SETDIAGRESTYPEDYN
Python command syntax:
setdiagrestypedyn()
Fortran command syntax:
CALL SETDIAGRESTYPEDYN
10.78. SETDIAGRESTYPEGDIF
Use this API to set the type of results displayed in the active Slider diagram to the differences in values be-
tween the current network case and a supplied comparison case.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SETDIAGRESTYPEGDIF NAMEARG SFILE
Python command syntax:
setdiagrestypegdif(namearg, sfile)
Fortran command syntax:
CALL SETDIAGRESTYPEGDIF(NAMEARG, SFILE)
Where:
Integer NAMEARG
flag indicating how to match up buses in the two cases (input).
NameArg = 0
by bus number only
NameArg = 1
by extended bus name only
NameArg = 2
by both number and name.
Character*260 SFILE
name of an existing Saved case to compare the current case against
(input).
10.79. SETDIAGRESTYPEGIC
Use this API to set the type of results displayed in the active Slider diagram to GIC solution results. Requires
that current network elements are being displayed in the diagram view.
This API routine was first introduced in release 32.2.0.
Batch command syntax:
BAT_SETDIAGRESTYPEGIC
Python command syntax:
setdiagrestypegic()
Fortran command syntax:
CALL SETDIAGRESTYPEGIC
10.80. SETDIAGRESTYPEHARM
Use this API to set the type of results displayed in the active Slider diagram to Harmonics solution results.
Requires that current network elements are being displayed in the diagram view.
This API routine was first introduced in release 34.4.0.
Batch command syntax:
BAT_SETDIAGRESTYPHARM
Python command syntax:
setdiagrestypeharm()
Fortran command syntax:
CALL SETDIAGRESTYPEHARM
10.81. SETDIAGRESTYPEIEC
Use this API to set the type of results displayed in the active Slider diagram to IEC Fault calculation results.
Requires that current network elements are being displayed in the diagram view.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_SETDIAGRESTYPEIEC
Python command syntax:
setdiagrestypeiec()
Fortran command syntax:
CALL SETDIAGRESTYPEIEC
10.82. SETDIAGRESTYPEMUST
Use this API to set the type of results displayed in the active Slider diagram to MUST solution results. Re-
quires that current network elements are being displayed in the diagram view.
This API routine was first introduced in release 35.1.0.
Batch command syntax:
BAT_SETDIAGRESTYPEMUST
Python command syntax:
setdiagrestypemust()
Fortran command syntax:
CALL SETDIAGRESTYPEMUST
10.83. SETDIAGRESTYPEOPF
Use this API to set the type of results displayed in the active Slider diagram to OPF solution results. Requires
that current network elements are being displayed in the diagram view.
This API routine was first introduced in release 33.2.0.
Batch command syntax:
BAT_SETDIAGRESTYPEOPF
Python command syntax:
setdiagrestypeopf()
Fortran command syntax:
CALL SETDIAGRESTYPEOPF
10.84. SETDIAGRESTYPEPFLOW
Use this API to set the type of results displayed in the active Slider diagram to Power Flow results. Requires
that current network elements are being displayed in the diagram view.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SETDIAGRESTYPEPFLOW
Python command syntax:
setdiagrestypepflow()
Fortran command syntax:
CALL SETDIAGRESTYPEPFLOW
10.85. SETDIAGRESTYPEREL
Use this API to set the type of results displayed in the active Slider diagram to reliability analysis results. Re-
quires that current network elements are being displayed in the diagram view.
This API routine was first introduced in release 31.0.0.
Batch command syntax:
BAT_SETDIAGRESTYPEREL
Python command syntax:
setdiagrestyperel()
Fortran command syntax:
CALL SETDIAGRESTYPEREL
10.86. SETDIAGRESTYPESCGR
Use this API to set the type of results displayed in the active Slider diagram to the results of a short circuit
analysis.
This API routine was first introduced in release 30.0.0.
Batch command syntax:
BAT_SETDIAGRESTYPESCGR OPTIONS(1) .. OPTIONS(8)
Python command syntax:
setdiagrestypescgr(options)
Fortran command syntax:
CALL SETDIAGRESTYPESCGR(OPTIONS)
Where:
Integer OPTIONS (8)
array of 8 elements specifying analysis options(input).
OPTIONS(1)
faults
OPTIONS(1) = 0
3 phase
OPTIONS(1) = 1
3 phase and L-G
OPTIONS(2)
L-G fault
OPTIONS(2) = 0
A phase
OPTIONS(2) = 1
zero sequence
OPTIONS(3)
fault location
OPTIONS(3) = 0
all
OPTIONS(3) > 0
faulted bus number
OPTIONS(4)
flat conditions
OPTIONS(4) = 0
no
OPTIONS(4) = 1
yes
OPTIONS(5)
double precision
OPTIONS(5) = 0
no
OPTIONS(5) = 1
yes (ignored)
OPTIONS(6)
dc line/FACTS device option
OPTIONS(6) = 0
block
OPTIONS(6) = 1
model as load
OPTIONS(7)
zero sequence transformer impedance cor-
rection option
OPTIONS(7) = 0
ignore
OPTIONS(7) = 1
apply
OPTIONS(8)
branch quantity option
OPTIONS(8) = 0
currents
OPTIONS(8) = 1
apparent impedances
10.87. SETDIAGRESTYPETSPF
Use this API to set the type of results displayed in the active Slider diagram to TSPF solution results. Re-
quires that current network elements are being displayed in the diagram view.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_SETDIAGRESTYPETSPF
Python command syntax:
setdiagrestypetspf()
Fortran command syntax:
CALL SETDIAGRESTYPETSPF
10.88. SETDIAGRESVRCS
This API routine is obsolete. It has been replaced by the API routine  setdiagresvrcs_2 .
Use this API to specify the system diagram defaults for Voltage coloring and style, Out of Service coloring
and style etc.
This API routine was first introduced in release 33.0.0.
Batch command syntax:
BAT_SETDIAGRESVRCS BUSANN EQPANN USEVCLR VLNWDT(1)..VLNWDT(8)
VLNSTY(1)..VLNSTY(8) VLTVAL(1)..VLTVAL(7) VLNCLRR(1)..VLNCLRR(8)
VLNCLRG(1)..VLNCLRG(8) VLNCLRB(1)..VLNCLRB(8) USEOOSCLR OOSWDT OOSSTY
OUTCLR(1)..OUTCLR(3) BNDCLR(1)..BNDCLR(3) UNBNDCLR(1)..UNBNDCLR(3)
TRANBARCHRT
Python command syntax:
setdiagresvrcs(busann, eqpann, usevclr, vlnwdt, vlnsty, vltval, vlnclrr,
vlnclrg, vlnclrb, useoosclr, ooswdt, oossty, outclr, bndclr, unbndclr,
tranbarchrt)
Fortran command syntax:
CALL SETDIAGRESVRCS(BUSANN, EQPANN, USEVCLR, VLNWDT, VLNSTY, VLTVAL,
VLNCLRR, VLNCLRG, VLNCLRB, USEOOSCLR, OOSWDT, OOSSTY, OUTCLR, BNDCLR,
UNBNDCLR, TRANBARCHRT)
Where:
Integer BUSANN
bus ID annotation (input).
BUSANN = 0
number, no name
BUSANN = 1
name, no number
BUSANN = 2
number and name
BUSANN = 3
no number, no name
Integer EQPANN
equipment annotation (input).
EQPANN = 0
MW/MVAR
EQPANN = 1
MVA
EQPANN = 2
none
Integer USEVCLR
use voltage level coloring . The element has only two possible values.
0 = FALSE and 1 = TRUE (input).
Integer VLNWDT (8)
array of 8 elements specifying width of diagram elements that fall in
the appropriate voltage range(input).
VLNWDT(1)
base voltage < VLTVAL(1)
VLNWDT(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNWDT(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNWDT(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNWDT(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNWDT(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNWDT(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNWDT(8)
base voltage >= VLTVAL(7)
Integer VLNSTY (8)
array of 8 elements specifying line style of diagram elements that fall
in the appropriate voltage range(input).
VLNSTY(1)
base voltage < VLTVAL(1)
VLNSTY(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNSTY(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNSTY(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNSTY(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNSTY(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNSTY(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNSTY(8)
base voltage >= VLTVAL(7)
Real VLTVAL (7)
voltage ranges used to assign annotation diagram. Base voltage val-
ues should be in ascending order (input).
Integer VLNCLRR (8)
array of 8 elements specifying the Red color component of diagram
elements that fall in the appropriate voltage range, 0->255(input).
VLNCLRR(1)
base voltage < VLTVAL(1)
VLNCLRR(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRR(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRR(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRR(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRR(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRR(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRR(8)
base voltage >= VLTVAL(7)
Integer VLNCLRG (8)
array of 8 elements specifying the Green color component of dia-
gram elements that fall in the appropriate voltage range, 0->255(in-
put).
VLNCLRG(1)
base voltage < VLTVAL(1)
VLNCLRG(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRG(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRG(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRG(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRG(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRG(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRG(8)
base voltage >= VLTVAL(7)
Integer VLNCLRB (8)
array of 8 elements specifying the Blue color component of diagram
elements that fall in the appropriate voltage range, 0->255(input).
VLNCLRB(1)
base voltage < VLTVAL(1)
VLNCLRB(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRB(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRB(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRB(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRB(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRB(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRB(8)
base voltage >= VLTVAL(7)
Integer USEOOSCLR
Out-of-Service coloring. The element has only two possible values. 0
= FALSE and 1 = TRUE (input).
Integer OOSWDT
width of diagram items that are out of service. OOSWDT Line width
>= 1 (input).
Integer OOSSTY
line style of diagram items that are out of service. OOSSTY Line style
(input).
Integer OUTCLR (3)
array of 3 elements specifying color for diagram items that are out of
service(input).
OUTCLR(1)
0->255 Red component
OUTCLR(2)
0->255 Blue component
OUTCLR(3)
0->255 Green component
Integer BNDCLR (3)
array of 3 elements specifying bound item color(input).
BNDCLR(1)
0->255 Red component
BNDCLR(2)
0->255 Blue component
BNDCLR(3)
0->255 Green component
Integer UNBNDCLR (3)
array of 3 elements specifying unbound item color(input).
UNBNDCLR(1)
0->255 Red component
UNBNDCLR(2)
0->255 Blue component
UNBNDCLR(3)
0->255 Green component
Integer TRANBARCHRT
two-winding transformer bar chart display side. TRANBARCHRT = 0
High current loading side (input).
TRANBARCHRT = 1
low current loading side
TRANBARCHRT = 2
both sides
10.89. SETDIAGRESVRCS_2
Use this API to specify the system diagram defaults for Voltage coloring and style, Out of Service coloring
and style etc.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SETDIAGRESVRCS_2 SETSCOPE USEVOLT VLNWDT(1)..VLNWDT(8)
VLNSTY(1)..VLNSTY(8) VLTVAL(1)..VLTVAL(7) VLNCLRR(1)..VLNCLRR(8)
VLNCLRG(1)..VLNCLRG(8) VLNCLRB(1)..VLNCLRB(8) USEOOSCLR OOSWDT OOSSTY
OUTCLR(1)..OUTCLR(3) BNDCLR(1)..BNDCLR(3) UNBNDCLR(1)..UNBNDCLR(3)
BRKOPNCLR(1)..BRKOPNCLR(3) BRKCLSCLR(1)..BRKCLSCLR(3) USEVOLTLAY
HIDEUNBND FLTBUSWIDTH FLTBUSSTYLE FLTBUSCLR(1)..FLTBUSCLR(3)
Python command syntax:
setdiagresvrcs_2(setscope, usevolt, vlnwdt, vlnsty, vltval, vlnclrr,
vlnclrg, vlnclrb, useoosclr, ooswdt, oossty, outclr, bndclr, unbndclr,
brkopnclr, brkclsclr, usevoltlay, hideunbnd, fltbuswidth, fltbusstyle,
fltbusclr)
Fortran command syntax:
CALL SETDIAGRESVRCS_2(SETSCOPE, USEVOLT, VLNWDT, VLNSTY, VLTVAL, VLNCLRR,
VLNCLRG, VLNCLRB, USEOOSCLR, OOSWDT, OOSSTY, OUTCLR, BNDCLR, UNBNDCLR,
BRKOPNCLR, BRKCLSCLR, USEVOLTLAY, HIDEUNBND, FLTBUSWIDTH, FLTBUSSTYLE,
FLTBUSCLR)
Where:
Integer SETSCOPE
scope of the API (input).
SETSCOPE = 0
defaults for new diagrams
SETSCOPE = 1
defaults for new diagrams and settings for
the active diagram
SETSCOPE = 2
settings for the active diagram
Integer USEVOLT
voltage level coloring. The element has only two possible values. 0 =
FALSE and 1 = TRUE (input).
Integer VLNWDT (8)
array of 8 elements specifying width of Diagram elements that fall in
the appropriate voltage range(input).
VLNWDT(1)
base voltage < VLTVAL(1)
VLNWDT(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNWDT(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNWDT(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNWDT(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNWDT(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNWDT(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNWDT(8)
base voltage >= VLTVAL(7)
Integer VLNSTY (8)
array of 8 elements specifying line style of diagram elements that fall
in the appropriate voltage range(input).
VLNSTY(1)
base voltage < VLTVAL(1)
VLNSTY(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNSTY(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNSTY(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNSTY(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNSTY(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNSTY(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNSTY(8)
base voltage >= VLTVAL(7)
Real VLTVAL (7)
voltage ranges used to assign annotation diagram. Base voltage val-
ues should be in ascending order (input).
Integer VLNCLRR (8)
array of 8 elements specifying the Red color component of diagram
elements that fall in the appropriate voltage range, 0->255(input).
VLNCLRR(1)
base voltage < VLTVAL(1)
VLNCLRR(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRR(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRR(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRR(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRR(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRR(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRR(8)
base voltage >= VLTVAL(7)
Integer VLNCLRG (8)
array of 8 elements specifying the Green color component of dia-
gram elements that fall in the appropriate voltage range, 0->255(in-
put).
VLNCLRG(1)
base voltage < VLTVAL(1)
VLNCLRG(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRG(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRG(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRG(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRG(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRG(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRG(8)
base voltage >= VLTVAL(7)
Integer VLNCLRB (8)
array of 8 elements specifying the Blue color component of diagram
elements that fall in the appropriate voltage range, 0->255(input).
VLNCLRB(1)
base voltage < VLTVAL(1)
VLNCLRB(2)
VLTVAL(1) >= base voltage < VLTVAL(2)
VLNCLRB(3)
VLTVAL(2) >= base voltage < VLTVAL(3)
VLNCLRB(4)
VLTVAL(3) >= base voltage < VLTVAL(4)
VLNCLRB(5)
VLTVAL(4) >= base voltage < VLTVAL(5)
VLNCLRB(6)
VLTVAL(5) >= base voltage < VLTVAL(6)
VLNCLRB(7)
VLTVAL(6) >= base voltage < VLTVAL(7)
VLNCLRB(8)
base voltage >= VLTVAL(7)
Integer USEOOSCLR
Out-of-Service coloring. The element has only two possible values. 0
= FALSE and 1 = TRUE (input).
Integer OOSWDT
width of diagram items that are out of service. OOSWDT Line width
>= 1 (input).
Integer OOSSTY
line style of diagram items that are out of service. OOSSTY Line style
(input).
Integer OUTCLR (3)
array of 3 elements specifying color of diagram items that are out of
service(input).
OUTCLR(1)
0->255 Red component
OUTCLR(2)
0->255 Blue component
OUTCLR(3)
0->255 Green component
Integer BNDCLR (3)
array of 3 elements specifying bound item color(input).
BNDCLR(1)
0->255 Red component
BNDCLR(2)
0->255 Blue component
BNDCLR(3)
0->255 Green component
Integer UNBNDCLR (3)
array of 3 elements specifying unbound item color(input).
UNBNDCLR(1)
0->255 Red component
UNBNDCLR(2)
0->255 Blue component
UNBNDCLR(3)
0->255 Green component
Integer BRKOPNCLR (3)
array of 3 elements specifying open breaker/switch item color(input).
BRKOPNCLR(1)
0->255 Red component
BRKOPNCLR(2)
0->255 Blue component
BRKOPNCLR(3)
0->255 Green component
Integer BRKCLSCLR (3)
array of 3 elements specifying closed breaker/switch item color(in-
put).
BRKCLSCLR(1)
0->255 Red component
BRKCLSCLR(2)
0->255 Blue component
BRKCLSCLR(3)
0->255 Green component
Integer USEVOLTLAY
assign items to layers based on base kV (input).
USEVOLTLAY = 0
don't assign to layer
USEVOLTLAY = 1
assign to layer
Integer HIDEUNBND
not used (input).
Integer FLTBUSWIDTH
line width applied to the faulted bus item (input).
Integer FLTBUSSTYLE
line style applied to the faulted bus item (input).
Integer FLTBUSCLR (3)
array of 3 elements specifying faulted bus item color(input).
FLTBUSCLR(1)
0->255 Red component
FLTBUSCLR(2)
0->255 Blue component
FLTBUSCLR(3)
0->255 Green component
10.90. SETDIAGTITLE
Use this API to set the title of the active Slider diagram.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SETDIAGTITLE DIAGTITLE
Python command syntax:
setdiagtitle(diagtitle)
Fortran command syntax:
CALL SETDIAGTITLE(DIAGTITLE)
Where:
Character*260 DIAGTITLE
new title of the diagram (input).
10.91. SWITCHDIAGFILEDATASET
This API is used to rotate through values for the current element in the active data set on the active Slider
diagram. Currently, this API is only used with ACCC results and is used for displaying the post contingency,
post tripping and post corrective actions values.
This API routine was first introduced in release 32.0.0.
Batch command syntax:
BAT_SWITCHDIAGFILEDATASET
Python command syntax:
switchdiagfileset()
Fortran command syntax:
CALL SWITCHDIAGFILEDATASET
10.92. UPDATEBUSLOCDIAGFILE
Use this API to update bus locations in the active Slider diagram in the GUI using the positions found in the
current bus location file.
This API routine was first introduced in release 30.2.1.
Batch command syntax:
BAT_UPDATEBUSLOCDIAGFILE
Python command syntax:
updatebuslocdiagfile()
Fortran command syntax:
CALL UPDATEBUSLOCDIAGFILE
Chapter 11
Single Element Data
This chapter defines API routines that are used to retrieve data for a single element (e.g., bus, branch, area,
etc.) from the PSS®E engine and test on various program states.
These routines do not record themselves when called with recording enabled.
11.1. APIERRSTR
Use this API to return the message string associated with a specific error code returned from a recordable
PSSE API routine.
This API routine was first introduced in release 34.4.0.
Python command syntax:
ierr, string = apierrstr(api, errcode)
Fortran command syntax:
CALL APIERRSTR(API, ERRCODE, STRING, IERR)
IPLAN command syntax:
CALL APIERRSTR(API, ERRCODE, STRING, IERR)
Where:
Character API
Name of the API. (input).
Integer ERRCODE
Error code for API (input).
Character*148 STRING
Error message for API and ERRCODE (output).
Integer IERR
error code (output).
IERR = 0
No error; 'STRING' returned
IERR = 1
API not found; 'STRING' set to spaces
IERR = 2
ERRCODE out of range; 'STRING' set to spaces
11.2. ARDAT
Use this API to return area totals.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval  = ardat(iar, string)
Fortran command syntax:
CALL ARDAT(IAR, STRING, CMPVAL, IERR)
IPLAN command syntax:
CALL ARDAT(IAR, STRING, P, Q, IERR)
Where:
Integer IAR
Area number (input).
Character STRING
String indicating the area total desired (input).
'LOAD'
Total area load by bus area assignment (net of
load plus in-service distributed generation on
load feeder)
'LOADLD'
Total area load by load area assignment
'LDGN'
Total distributed generation on load feeder by
bus area assignment
'LDGNLD'
Total distributed generation on load feeder by
load area assignment
'GEN'
Total area generation
'LOSS'
Total area losses; I**2 * (R + jX) for ac
branches with non-metered end in the area
'XFRMAG'
Magnetizing admittance powers for trans-
formers with winding 1 bus in the area
'LNSHNT'
Powers flowing into line shunts of non-trans-
former branches with non-metered end in the
area
'CHARGE'
Powers flowing from line charging of non-
transformer branches with non-metered end
in the area
'INT'
Net area interchange
'INDMAC'
Total area induction machine powers by bus
area assignment
'INDMACMC'
Total area induction machine powers by ma-
chine area assignment
'INDGEN'
Total area induction generator powers by bus
area assignment
'INDGENMC'
Total area induction generator powers by ma-
chine area assignment
'INDMOT'
Total area induction motor powers by bus
area assignment
'INDMOTMC'
Total area induction motor powers by ma-
chine area assignment
Real P
Real component of the desired complex power
Real Q
Reactive component of the desired complex power
Complex CMPVAL
Desired complex power (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Area number < 0 or > largest allowable area
number; 'P' and 'Q' or 'CMPVAL' unchanged
IERR = 2
No in-service buses with in-service loads (for
'LOAD'), no in-service loads (for 'LOADLD'), no
type 2 or type 3 buses (for 'GEN'), no branch-
es (for 'LOSS'), or no ties (for 'INT') in area; 'P'
and 'Q' or 'CMPVAL' unchanged
IERR = 3
Area not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 4
Bad 'STRING' value; 'P' and 'Q' or 'CMPVAL' un-
changed
11.3. AREDAT
Use this API to return real area data items.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval  = aredat(iar, string)
Fortran command syntax:
CALL AREDAT(IAR, STRING, RVAL, IERR)
IPLAN command syntax:
CALL AREDAT(IAR, STRING, RVAL, IERR)
Where:
Integer IAR
Area number (input).
Character STRING
String indicating the area quantity desired (input).
'PDES'
Desired net interchange leaving area in MW
'PTOL'
Interchange tolerance bandwidth in MW
'O_PDES'
Same as 'PDES' in units determined by the
power output option setting
'O_PTOL'
Same as 'PTOL' in units determined by the
power output option setting
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Area number <= 0 or > largest allowable area
number; 'RVAL' unchanged
IERR = 2
Area not found; 'RVAL' unchanged
IERR = 3
Bad 'STRING' value; 'RVAL' unchanged
11.4. AREINT
Use this API to return integer area data items.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival  = areint(iar, string)
Fortran command syntax:
CALL AREINT(IAR, STRING, IVAL, IERR)
IPLAN command syntax:
CALL AREINT(IAR, STRING, IVAL, IERR)
Where:
Integer IAR
Area number (input).
Character STRING
String indicating the area quantity desired (input).
'SWING'
Area slack bus number
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Area number <= 0 or > largest allowable area
number; 'IVAL' unchanged
IERR = 2
Area not found; 'IVAL' unchanged
IERR = 3
Bad 'STRING' value; 'IVAL' unchanged
11.5. ARENAM
Use this API to return the area name.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cval  = arenam(iar)
Fortran command syntax:
CALL ARENAM(IAR, CVAL, IERR)
IPLAN command syntax:
CALL ARENAM(IAR, CVAL, IERR)
Where:
Integer IAR
Area number (input).
Character*12 CVAL
Area name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Area number <= 0 or > largest allowable area
number; 'CVAL' unchanged
IERR = 2
Area not found; 'CVAL' unchanged
11.6. ARENUM
Use this API to return the area number.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, iar  = arenum(cval)
Fortran command syntax:
CALL ARENUM(IAR, CVAL, IERR)
IPLAN command syntax:
CALL ARENUM(IAR, CVAL, IERR)
Where:
Integer IAR
Area number (output).
Character CVAL
Area name (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IAR' returned
IERR = 1
Area with name 'CVAL' not found
IERR > 1
Multiple areas with the name 'CVAL' found,
'IAR' returned as lowest number of these
11.7. AREUSE
Use this API to indicate if an area is in use.
This API routine was first introduced in release 30.0.0.
Python command syntax:
ival = areuse(iar)
Fortran command syntax:
CALL AREUSE(IAR, IVAL)
IPLAN command syntax:
CALL AREUSE(IAR, IVAL)
Where:
Integer IAR
Area number (input).
Integer IVAL
Area status (output).
IVAL = -1
Area number <= 0 or > largest allowable area
number.
IVAL = 0
If no equipment is assigned to area IAR.
IVAL = 1
If any equipment is assigned to area IAR.
11.8. ARITOJ
Use this API to return the interchange between two areas.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval  = aritoj(iar, jar)
Fortran command syntax:
CALL ARITOJ(IAR, JAR, CMPVAL, IERR)
IPLAN command syntax:
CALL ARITOJ(IAR, JAR, P, Q, IERR)
Where:
Integer IAR
From area number (input).
Integer JAR
To area number (input).
Real P
Real component of the complex interchange
Real Q
Reactive component of the complex interchange
Complex CMPVAL
Complex interchange (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Area number <= 0 or > largest allowable area
number; 'P' and 'Q' or 'CMPVAL' unchanged
IERR = 2
No in-service branches between areas; 'P' and
'Q' or 'CMPVAL' unchanged
IERR = 3
Area not found; 'P' and 'Q' or 'CMPVAL' un-
changed
11.9. BRNCUR
This API routine is obsolete. It has been replaced by the API routine  BRNMSC .
Use this API to return branch flow values.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = brncur(ibus,jbus,ickt)
Fortran command syntax:
CALL BRNCUR(IBUS, JBUS, ICKT, RVAL, IERR)
IPLAN command syntax:
CALL BRNCUR(IBUS, JBUS, ICKT, RVAL, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character*2 ICKT
Circuit or multisection line identifier (input).
Real RVAL
Flow value (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Branch not found; 'RVAL' unchanged
IERR = 3
Branch out-of-service; 'RVAL' returned set to
zero
IERR = 4
No base kV at IBUS; 'RVAL' returned = per unit
current
11.10. BRNDAT
Use this API to return real branch parameters.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = brndat(ibus,jbus,ickt,string)
Fortran command syntax:
CALL BRNDAT(IBUS, JBUS, ICKT, STRING, RVAL, IERR)
IPLAN command syntax:
CALL BRNDAT(IBUS, JBUS, ICKT, STRING, RVAL, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character*12 ICKT
Circuit identifier (input).
Character STRING
String indicating the branch quantity desired (input).
'RATEn'
Rating from rating set "n" (n = 1 through 12)
'RATEA'
First rating
'RATEB'
Second rating
'RATEC'
Third rating
'RATE'
Default rating
'LENGTH'
Line length
'CHARG'
Total branch charging
'CHARGZ'
Zero sequence charging
'FRACT1'
Fraction of total ownership assigned to the
first owner
'FRACT2'
Fraction of total ownership assigned to the
second owner
'FRACT3'
Fraction of total ownership assigned to the
third owner
'FRACT4'
Fraction of total ownership assigned to the
fourth owner
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Branch not found; 'RVAL' unchanged
IERR = 3
Invalid value of 'STRING'; 'RVAL' unchanged
IERR = 4
'BRNDAT' invalid with multisection line identi-
fier; 'RVAL' unchanged
IERR = 5
Sequence data not in case; 'RVAL' unchanged
IERR = 6
For STRING = 'FRACTn', n > number of own-
ers; 'RVAL' unchanged
11.11. BRNDT2
Use this API to return complex positive and zero sequence parameters for non-transformer branches, and
complex positive sequence parameters for transformer branches.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = brndt2(ibus,jbus,ickt,string)
Fortran command syntax:
CALL BRNDT2(IBUS, JBUS, ICKT, STRING, CMPVAL, IERR)
IPLAN command syntax:
CALL BRNDT2(IBUS, JBUS, ICKT, STRING, P, Q, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character*12 ICKT
Circuit identifier (input).
Character STRING
String indicating the branch quantity desired (input).
'RX'
Branch resistance and reactance in per unit
'ISHNT'
Admittance of line shunt at IBUS end of the
branch
'JSHNT'
Admittance of line shunt at JBUS end of the
branch
'RXZ'
Zero sequence branch resistance and reac-
tance (not valid for transformers)
'ISHNTZ'
Zero sequence admittance of line shunt at
IBUS end of the branch (not valid for trans-
formers)
'JSHNTZ'
Zero sequence admittance of line shunt at
JBUS end of the branch (not valid for trans-
formers)
'LOSSES'
Branch losses in MW and Mvar
'O_LOSSES'
Branch losses in units determined by the pow-
er output option setting
Real P
Real component of the complex value indicated by STRING
Real Q
Reactive component of the complex value indicated by STRING
Complex CMPVAL
Complex value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 2
Branch not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 3
Invalid value of 'STRING'; 'P' and 'Q' or 'CMP-
VAL' unchanged
IERR = 4
'BRNDT2' invalid with multisection line identi-
fier; 'P' and 'Q' or 'CMPVAL' unchanged
IERR = 5
Sequence data not in case; 'P' and 'Q' or 'CMP-
VAL' unchanged
IERR = 6
'BRNDT2' zero sequence parameter invalid
for transformer; 'P' and 'Q' or 'CMPVAL' un-
changed
11.12. BRNFLO
Use this API to return the complex branch flow (P+jQ) as calculated at IBUS.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = brnflo(ibus,jbus,ickt)
Fortran command syntax:
CALL BRNFLO(IBUS, JBUS, ICKT, CMPVAL, IERR)
IPLAN command syntax:
CALL BRNFLO(IBUS, JBUS, ICKT, P, Q, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character*2 ICKT
Circuit or multisection line identifier (input).
Real P
Real component of the complex branch flow
Real Q
Reactive component of the complex branch flow
Complex CMPVAL
Complex branch flow (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 2
Branch not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 3
Branch is out-of-service; 'P' and 'Q' of 0.0 or
'CMPVAL' of (0.0,0.0) returned
11.13. BRNINT
Use this API to return integer branch parameters.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = brnint(ibus,jbus,ickt,string)
Fortran command syntax:
CALL BRNINT(IBUS, JBUS, ICKT, STRING, IVAL, IERR)
IPLAN command syntax:
CALL BRNINT(IBUS, JBUS, ICKT, STRING, IVAL, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character*12 ICKT
Circuit or multisection line identifier (input).
Character STRING
String indicating the branch quantity desired (input).
'STATUS'
Branch status
'NSTATUS'
Normal system switching device status
'METER'
Bus number of metered end
'NMETR'
Bus number of non-metered end
'OWNERS'
Number of owners for this branch
'OWN1'
Owner number of the first owner
'OWN2'
Owner number of the second owner
'OWN3'
Owner number of the third owner
'OWN4'
Owner number of the fourth owner
'STATION_I'
Bus IBUS substation number (returned as 0 if
bus IBUS is not in a substation)
'STATION_J'
Bus JBUS substation number (returned as 0 if
bus JBUS is not in a substation)
'SECTION_I'
Bus IBUS bus section number (returned as 0 if
bus IBUS is not in a substation)
'SECTION_J'
Bus JBUS bus section number (returned as 0 if
bus JBUS is not in a substation)
'NODE_I'
Number of the node to which the branch is
connected at the bus IBUS end (returned as 0
if bus IBUS is not in a substation)
'NODE_J'
Number of the node to which the branch is
connected at the bus JBUS end (returned as 0
if bus JBUS is not in a substation)
'TYPE'
System switching device type (returned as 0 if
the branch is not a system switching device).
'SCTYPE'
MOV protection mode
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Branch not found; 'IVAL' unchanged
IERR = 3
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 6
For 'STRING' = 'OWNn', n > number of owners;
'IVAL' unchanged
11.14. BRNMSC
Use this API to return real branch flow values.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = brnmsc(ibus,jbus,ickt,string)
Fortran command syntax:
CALL BRNMSC(IBUS, JBUS, ICKT, STRING, RVAL, IERR)
IPLAN command syntax:
CALL BRNMSC(IBUS, JBUS, ICKT, STRING, RVAL, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character ICKT
Circuit or multisection line identifier (input).
Character STRING
String indicating the branch quantity desired (input).
'MVA'
Branch MVA flow
'O_MVA'
Same as 'MVA' in units determined by the
power output option setting
'AMPS'
Branch current in amps
'PUCUR'
Branch current in pu
'CURANG'
Angle of branch current in degrees
'PCTRTA'
Percent current loading of RATEA
'PCTRTB'
Percent current loading of RATEB
'PCTRTC'
Percent current loading of RATEC
'PCTMVA'
Percent MVA loading of RATEA
'PCTMVB'
Percent MVA loading of RATEB
'PCTMVC'
Percent MVA loading of RATEC
'PCTCPA'
Percent current or MVA loading (according
to the appropriate percent loading units pro-
gram option setting) of RATEA
'PCTCPB'
Percent current or MVA loading (according
to the appropriate percent loading units pro-
gram option setting) of RATEB
'PCTCPC'
Percent current or MVA loading (according
to the appropriate percent loading units pro-
gram option setting) of RATEC
'P'
Branch MW flow at the IBUS end of the
branch
'O_P'
Same as 'P' in units determined by the power
output option setting
'Q'
Branch Mvar flow at the IBUS end of the
branch
'O_Q'
Same as 'Q' in units determined by the power
output option setting
'PLOS'
Branch active power losses in MW
'O_PLOS'
Branch active power losses in units deter-
mined by the power output option setting
'QLOS'
Branch reactive power losses in Mvar
'O_QLOS'
Branch reactive power losses in units deter-
mined by the power output option setting
Real RVAL
Flow value (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Branch not found; 'RVAL' unchanged
IERR = 3
Branch out-of-service; 'RVAL' returned set to
zero
IERR = 4
No base kV at IBUS; 'RVAL' returned = per unit
current
IERR = 5
Invalid 'STRING'; 'RVAL' unchanged
IERR = 6
Rating is zero; 'RVAL' returned set to zero
11.15. BRNMVA
This API routine is obsolete. It has been replaced by the API routine  BRNMSC .
Use this API to return return branch MVA.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = brnmva(ibus,jbus,ickt)
Fortran command syntax:
CALL BRNMVA(IBUS, JBUS, ICKT, RVAL, IERR)
IPLAN command syntax:
CALL BRNMVA(IBUS, JBUS, ICKT, RVAL, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character*2 ICKT
Circuit or multisection line identifier (input).
Real RVAL
Flow value (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Branch not found; 'RVAL' unchanged
IERR = 3
Branch out-of-service; 'RVAL' returned set to
zero
11.16. BRNNAM
Use this API to return the name of an AC branch.
This API routine was first introduced in release 34.3.0.
Python command syntax:
ierr, string = brnnam(ibus, jbus, ickt)
Fortran command syntax:
CALL BRNNAM(IBUS, JBUS, ICKT, STRING, IERR)
IPLAN command syntax:
CALL BRNNAM(IBUS, JBUS, ICKT, STRING, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character ICKT
Circuit identifier (input).
Character*40 STRING
Branch name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'STRING' returned
IERR = 1
Bus not found; 'STRING' unchanged
IERR = 2
Branch not found; 'STRING' unchanged
IERR = 4
'BRNNAM' invalid with multisection line iden-
tifier; 'STRING' unchanged
11.17. BRNSTT
This API routine is obsolete. It has been replaced by the API routine  BRNINT .
Return branch status.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = brnstt(ibus,jbus,ickt)
Fortran command syntax:
CALL BRNSTT(IBUS, JBUS, ICKT, IVAL, IERR)
IPLAN command syntax:
CALL BRNSTT(IBUS, JBUS, ICKT, IVAL, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character*2 ICKT
Circuit or multisection line identifier (input).
Integer IVAL
Branch status (output).
IVAL = 0
out of service
IVAL = 1
in-service
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Branch not found; 'IVAL' unchanged
11.18. BRN_RATING_NAME_DATA
Use this API to return branch rating name parameters.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, strout = brn_rating_name_data(brnratset, strin)
Fortran command syntax:
CALL BRN_RATING_NAME_DATA(BRNRATSET,STRIN,STROUT,IERR)
IPLAN command syntax:
CALL BRN_RATING_NAME_DATA(BRNRATSET,STRIN,STROUT,IERR)
Where:
Integer BRNRATSET
branch rating name set number (1 through 12) (input).
Character STRIN
(input).
'NAME'
column heading (6 characters).
'DESC'
description (32 characters).
Character*32 STROUT
character string (output).
Integer IERR
error code (output).
IERR = 0
no error; 'STROUT', returned
IERR = 1
invalid branch rating name set number;
'STROUT' unchanged
IERR = 2
bad value of 'STRIN'; 'STROUT' unchanged
11.19. BSYSISDEF
Use this API to check whether a bus subsystem has been defined for a given subsystem ID. A return value
of FALSE means that the given subsystem ID is operating in ALL buses mode, e.g., all buses are operated
on.
This API routine was first introduced in release 30.2.0.
Python command syntax:
exist = bsysisdef(sid)
Fortran command syntax:
CALL SBSBDEF(SID,EXIST)
IPLAN command syntax:
CALL BSYSISDEF(SID,EXIST)
Where:
Integer SID
a valid bus subsystem ID. Valid bus subsystem IDs range from 0 to 11
(input).
Logical EXIST
function return (output).
EXIST = False
no subsystem defined, operating in ALL buses
mode.
EXIST = True
subsystem is defined.
11.20. BUSDAT
Use this API to return real bus values.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = busdat(ibus ,string)
Fortran command syntax:
CALL BUSDAT(IBUS, STRING, RVAL, IERR)
IPLAN command syntax:
CALL BUSDAT(IBUS, STRING, RVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character STRING
String indicating the bus quantity desired (input).
'BASE'
Bus base voltage, in kV
'PU'
Actual bus voltage magnitude, in pu
'KV'
Actual bus voltage magnitude, in kV
'ANGLE'
Bus voltage angle, in radians
'ANGLED'
Bus voltage angle, in degrees
'NVLMHI'
Normal high voltage limit, in pu
'NVLMLO'
Normal low voltage limit, in pu
'EVLMHI'
Emergency high voltage limit, in pu
'EVLMLO'
Emergency low voltage limit, in pu
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Bad value of 'STRING'; 'RVAL' unchanged
IERR = 3
Bus type code 4 or greater; 'RVAL' returned
IERR = 4
No base voltage and 'STRING' = 'KV'; 'RVAL'
unchanged
11.21. BUSDT1
Use this API to return complex bus parameters as MVA. Values may be either nominal or actual.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = busdt1(ibus, string1, string2)
Fortran command syntax:
CALL BUSDT1(IBUS, STRING1, STRING2, RVAL, IERR)
IPLAN command syntax:
CALL BUSDT1(IBUS, STRING1, STRING2, RVAL, IERR)
Note:
When STRNG1 is one of the following: 'MVA', 'IL', 'YL', 'TOTAL', 'SC_MVA', 'SC_IL', 'SC_YL', 'SC_TOTAL', 'FX_MVA',
'FX_IL', 'FX_YL', 'FX_TOTAL', the values returned are the net load values (i.e., value includes the load plus
contribution from any in-service distributed generation on the load feeder at that bus)
Where:
Integer IBUS
Bus number (input).
Character STRING1
String indicating the bus quantity desired (input).
'MVA'
Total in-service constant MVA load
'IL'
Total in-service constant current load
'YL'
Total in-service constant admittance load
'TOTAL'
Total in-service load
'SC_MVA'
Total in-service scalable constant MVA load
'SC_IL'
Total in-service scalable constant current load
'SC_YL'
Total in-service scalable constant admittance
load
'SC_TOTAL'
Total in-service scalable load
'FX_MVA'
Total in-service fixed constant MVA load
'FX_IL'
Total in-service fixed constant current load
'FX_YL'
Total in-service fixed constant admittance
load
'FX_TOTAL'
Total in-service fixed load
'YS'
Total in-service fixed bus shunt
'YSZERO'
Total nominal in-service zero sequence fixed
bus shunt
'YSZ'
Total nominal in-service zero sequence fixed
bus shunt in per unit
'YSW'
In-service switched shunt
'YSWZ'
In-service zero sequence switched shunt
'SHUNTN'
Total in-service negative sequence load (pu
nominal)
'SHUNTZ'
Total in-service zero sequence load (pu nomi-
nal)
Character STRING2
String indicating the units to be used (ignored if STRING1 = 'YSZ' or
'YSWZ') (input).
'ACT'
Actual load or shunt (nominal shunt for
STRING1 = 'YSZERO' or 'YSWZERO'). 'RVAL' re-
turned in MVA
'O_ACT'
Actual load or shunt (nominal shunt for
STRING1 = 'YSZERO' or 'YSWZERO'). 'RVAL' in
units determined by the power output option
setting (units determined by power output
options)
'NOM'
Nominal load or shunt (at 1.0 pu voltage).
'RVAL' returned in MVA
'O_NOM'
Nominal load or shunt (at 1.0 pu voltage).
'RVAL' in units determined by the power out-
put option setting
Real RVAL
Magnitude of the complex value indicated by STRING1 in the units in-
dicated by STRING2 (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Bad value of 'STRING1' or 'STRING2'; 'RVAL' un-
changed
IERR = 3
Bus type code 4 or greater; 'RVAL' returned
IERR = 4
No loads at bus for 'STRING1' = 'MVA', 'IL', 'YL',
or 'TOTAL'; 'RVAL' returned set to zero
IERR = 5
No switched shunt at bus for 'STRING1' =
'YSW'; 'YSWZERO' or 'YSWZ'; 'RVAL' unchanged
IERR = 6
Sequence data not in case for 'STRING1' =
'YSZERO', 'YSZ', 'YSWZERO', 'YSWZ', 'SHUNTN'
or 'SHUNTZ'; 'RVAL' unchanged
11.22. BUSDT2
Use this API to return complex bus parameters. Values may be either nominal or actual. Nominal values re-
turn negative values for reactors. Actual values show flow into reactor.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = busdt2(ibus, string1, string2)
Fortran command syntax:
CALL BUSDT2(IBUS, STRING1, STRING2, CMPVAL, IERR)
IPLAN command syntax:
CALL BUSDT2(IBUS, STRING1, STRING2, P, Q, IERR)
Note:
When STRNG1 is one of the following: 'MVA', 'IL', 'YL', 'TOTAL', 'SC_MVA', 'SC_IL', 'SC_YL', 'SC_TOTAL', 'FX_MVA',
'FX_IL', 'FX_YL', 'FX_TOTAL', the values returned are the net load values (i.e., value includes load plus the
contribution from any in-service distributed generation on the load feeder at that bus)
Where:
Integer IBUS
Bus number (input).
Character STRING1
String indicating the bus quantity desired (input).
'MVA'
Total in-service constant MVA load
'IL'
Total in-service constant current load
'YL'
Total in-service constant admittance load
'TOTAL'
Total in-service load
'SC_MVA'
Total in-service scalable constant MVA load
'SC_IL'
Total in-service scalable constant current load
'SC_YL'
Total in-service scalable constant admittance
load
'SC_TOTAL'
Total in-service scalable load
'FX_MVA'
Total in-service fixed constant MVA load
'FX_IL'
Total in-service fixed constant current load
'FX_YL'
Total in-service fixed constant admittance
load
'FX_TOTAL'
Total in-service fixed load
'YS'
Total in-service fixed bus shunt
'YSZERO'
Total nominal in-service zero sequence fixed
bus shunt
'YSZ'
Total nominal in-service zero sequence fixed
bus shunt in per unit
'YSW'
In-service switched shunt
'YSWZERO'
Nominal in-service zero sequence switched
shunt
'YSWZ'
Nominal in-service zero sequence switched
shunt in per unit
'SHUNTN'
Total in-service negative sequence load (pu
nominal)
'SHUNTZ'
Total in-service zero sequence load (pu nomi-
nal)
Character STRING2
String indicating the units to be used (ignored if STRING1 = 'YSZ' or
'YSWZ') (input).
'ACT'
Actual load or shunt (nominal shunt for
STRING1 = 'YSZERO' or 'YSWZERO'). 'P' 'Q' re-
turned in MW Mvar
'O_ACT'
Actual load or shunt (nominal shunt for
STRING1 = 'YSZERO' or 'YSWZERO'). 'P' 'Q' in
units determined by the power output option
setting
'NOM'
Nominal load (at 1.0 pu voltage). 'P' 'Q' re-
turned in MW Mvar
'O_NOM'
Nominal load (at 1.0 pu voltage). 'P' 'Q' in
units determined by the power output option
setting
Real P
Real component of the complex value indicated by STRING1 in the
units indicated by STRING2 (output).
Real Q
Reactive component of the complex value indicated by STRING1 in
the units indicated by STRING2 (output).
Complex CMPVAL
Complex value indicated by STRING1 in the units indicated by
STRING2 (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 2
Bad value of 'STRING1' or 'STRING2'; 'P' and 'Q'
or 'CMPVAL' unchanged
IERR = 3
Bus type code 4 or greater; 'P' and 'Q' or 'CMP-
VAL' returned
IERR = 4
No loads at bus for 'STRING1' = 'MVA', 'IL', 'YL',
or 'TOTAL'; 'P' and 'Q' or 'CMPVAL' returned set
to zero
IERR = 5
No switched shunt at bus for 'STRING1' =
'YSW', 'YSWZERO' or 'YSWZ'; 'P' and 'Q' or 'CM-
PVAL' unchanged
IERR = 6
Sequence data not in case for 'STRING1' =
'YSZERO', 'YSZ', 'YSWZERO', 'YSWZ', 'SHUNTN'
or 'SHUNTZ'; 'CMPVAL' unchanged
11.23. BUSEXS
Use this API to check for the existence of a specified bus.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = busexs(ibus)
Fortran command syntax:
CALL BUSEXS(IBUS, IERR)
IPLAN command syntax:
CALL BUSEXS(IBUS, IERR)
Where:
Integer IBUS
Bus number (input).
Integer IERR
error code (output).
IERR = 0
Bus found
IERR = 1
Bus not found
11.24. BUSINT
Use this API to return integer bus parameters.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = busint(ibus ,string)
Fortran command syntax:
CALL BUSINX(IBUS, STRING, IVAL, IERR)
IPLAN command syntax:
CALL BUSINT(IBUS, STRING, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character STRING
String indicating the bus quantity desired (input).
'STATION'
Bus IBUS substation number (returned as 0 if
bus IBUS is not in a substation)
'TYPE'
Bus type code
'AREA'
Bus area number
'ZONE'
Bus zone number
'OWNER'
Bus owner number
'DUMMY'
Returns 1 (one) if bus is a dummy bus of a
multisection line else 0 (zero)
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Bad value of 'STRING'; 'IVAL' unchanged
11.25. BUSMSM
Use this API to return complex bus mismatch.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = busmsm(ibus)
Fortran command syntax:
CALL BUSMSM(IBUS, CMPVAL, IERR)
IPLAN command syntax:
CALL BUSMSM(IBUS, P, Q, IERR)
Where:
Integer IBUS
Bus number (input).
Real P
Real component (MW) of the bus mismatch
Real Q
Reactive component (Mvar) of the bus mismatch
Complex CMPVAL
Complex bus mismatch (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 2
Bus type code greater than 4; 'P' and 'Q' or
'CMPVAL' returned set to zero
11.26. BUSORDPOS
Use this API to return the ordinal position of the specified bus or bus section in the numerically ordered list
of non-star point buses (i.e., star point buses are excluded).
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, iord = busordpos(ibus, inode)
Fortran command syntax:
CALL BUSORDPOS(IBUS, INODE, IORD, IERR)
IPLAN command syntax:
CALL BUSORDPOS(IBUS, INODE, IORD, IERR)
Where:
Integer IBUS
bus number (input).
Integer INODE
node number. The position in the collating sequence of the bus sec-
tion to which node INODE is connected is returned. INODE must be
specified as 0 if bus IBUS is not in a substation. INODE may be spec-
ified as 0 if bus IBUS is represented by a single bus section. If 0 is
specified and bus IBUS is represented by multiple bus sections, the
collating sequence position of the parent bus section of bus IBUS is
returned. (input).
Integer IORD
ordinal position; 1 through the number of non-star point buses in
the working case. IORD is unchanged if a positive value of IERR is re-
turned. (output).
Integer IERR
error code (output).
IERR = 0
no error; 'IORD' returned.
IERR = 1
invalid bus number.
IERR = 2
bus IBUS not found.
IERR = 3
invalid node number.
IERR = 4
bus IBUS does not belong to a substation.
IERR = 5
node INODE is not in the substation of bus
IBUS.
IERR = 6
node INODE is not connected to any bus sec-
tion of bus IBUS.
11.27. BUSSECTDAT
Use this API routine to return real bus section values.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, rval = bussectdat(ibus, sect, string)
Fortran command syntax:
CALL BUSSECTDAT(IBUS, SECT, STRING, RVAL, IERR)
IPLAN command syntax:
CALL BUSSECTDAT(IBUS, SECT, STRING, RVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Integer SECT
Bus section number (input).
Character STRING
String indicating the bus quantity desired (input).
'BASE'
Bus base voltage, in kV
'PU'
Bus voltage magnitude, in pu
'KV'
Bus voltage magnitude, in kV
'ANGLE'
Bus voltage angle, in radians
'ANGLED'
Bus voltage angle, in degrees
'NVLMHI'
Normal high voltage limit, in pu
'NVLMLO'
Normal low voltage limit, in pu
'EVLMHI'
Emergency high voltage limit, in pu
'EVLMLO'
Emergency low voltage limit, in pu
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Invalid value of 'STRING'; 'RVAL' unchanged
IERR = 3
Bus type code 4 or greater; 'RVAL' returned
IERR = 4
No base voltage and 'STRING' = 'KV'; 'RVAL'
unchanged
IERR = 9
Bus section not found; 'RVAL' unchanged
11.28. BUSSECTDT1
Use this API routine to return complex bus section parameters as MVA. Values may be either nominal or ac-
tual.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, rval = bussectdt1(ibus, sect, string1, string2)
Fortran command syntax:
CALL BUSSECTDT1(IBUS, SECT, STRING1, STRING2, RVAL, IERR)
IPLAN command syntax:
CALL BUSSECTDT1(IBUS, SECT, STRING1, STRING2, RVAL, IERR)
Note:
When STRNG1 is one of the following: 'MVA', 'IL', 'YL', 'TOTAL', 'SC_MVA', 'SC_IL', 'SC_YL', 'SC_TOTAL', 'FX_MVA',
'FX_IL', 'FX_YL', 'FX_TOTAL', the values returned are the net load values (i.e., value includes the load plus
contribution from any in-service distributed generation on the load feeder at that bus).
Where:
Integer IBUS
Bus number (input).
Integer SECT
Bus section number (input).
Character STRING1
String indicating the bus quantity desired (input).
'MVA'
Net in-service constant MVA load
'IL'
Net in-service constant current load
'YL'
Net in-service constant admittance load
'TOTAL'
Net in-service total load (total of constant
MVA constant current and constant admit-
tance portions)
'LDGEN'
Total in-service distributed generation on the
load feeder
'SC_MVA'
Net in-service scalable constant MVA load
'SC_IL'
Net in-service scalable constant current load
'SC_YL'
Net in-service scalable constant admittance
load
'SC_TOTAL'
Net in-service scalable total load
'FX_MVA'
Net in-service fixed constant MVA load
'FX_IL'
Net in-service fixed constant current load
'FX_YL'
Net in-service fixed constant admittance load
'FX_TOTAL'
Net in-service fixed total load
'YS'
Total in-service fixed bus shunt
'YSZERO'
Total nominal in-service zero sequence fixed
bus shunt
'YSZ'
Total nominal in-service zero sequence fixed
bus shunt in per unit
'YSW'
In-service switched shunt
'YSWZ'
In-service zero sequence switched shunt
'SHUNTN'
Total in-service negative sequence load (pu
nominal)
'SHUNTZ'
Total in-service zero sequence load (pu nomi-
nal)
Character STRING2
String indicating the units to be used (ignored if STRING1 = 'YSZ' or
'YSWZ') (input).
'ACT'
Actual load or shunt (nominal shunt for
STRING1 = 'YSZERO' or 'YSWZERO'). 'RVAL' re-
turned in MVA
'O_ACT'
Actual load or shunt (nominal shunt for
STRING1 = 'YSZERO' or 'YSWZERO'). 'RVAL' in
units determined by the power option setting
'NOM'
Nominal load or shunt (at 1.0 pu voltage).
'RVAL' returned in MVA
'O_NOM'
Nominal load or shunt (at 1.0 pu voltage).
'RVAL' in units determined by the power op-
tion setting
Real RVAL
Magnitude of the complex value indicated by STRING1 in the units in-
dicated by STRING2 (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Bad value of 'STRING1' or 'STRING2'; 'RVAL' un-
changed
IERR = 3
Bus type code 4 or greater; 'RVAL' returned
IERR = 4
No loads at bus for 'STRING1' = 'MVA', 'IL', 'YL',
or 'TOTAL'; 'RVAL' returned set to zero
IERR = 5
No switched shunt at bus for 'STRING1' =
'YSW'; 'YSWZERO' or 'YSWZ'; 'RVAL' unchanged
IERR = 6
Sequence data not in case for 'STRING1' =
'YSZERO', 'YSZ', 'YSWZERO', 'YSWZ', 'SHUNTN'
or 'SHUNTZ'; 'RVAL' unchanged
IERR = 9
Bus section not found; 'RVAL' unchanged
11.29. BUSSECTDT2
Use this API routine to return complex bus section parameters. Values may be either nominal or actual.
Nominal values return negative values for reactors. Actual values show flow into reactor.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, cmpval = bussectdt2(ibus, sect, string1, string2)
Fortran command syntax:
CALL BUSSECTDT2(IBUS, SECT, STRING1, STRING2, CMPVAL, IERR)
IPLAN command syntax:
CALL BUSSECTDT2(IBUS, SECT, STRING1, STRING2, P, Q, IERR)
Note:
When STRNG1 is one of the following: 'MVA', 'IL', 'YL', 'TOTAL', 'SC_MVA', 'SC_IL', 'SC_YL', 'SC_TOTAL', 'FX_MVA',
'FX_IL', 'FX_YL', 'FX_TOTAL', the values returned are the net load values (i.e., value includes the load plus
contribution from any in-service distributed generation on the load feeder at that bus).
Where:
Integer IBUS
Bus number (input).
Integer SECT
Bus section number (input).
Character STRING1
String indicating the bus quantity desired (input).
'MVA'
Net in-service constant MVA load
'IL'
Net in-service constant current load
'YL'
Net in-service constant admittance load
'TOTAL'
Net in-service total load (total of constant
MVA constant current and constant admit-
tance portions)
'LDGEN'
Total in-service distributed generation on the
load feeder
'SC_MVA'
Net in-service scalable constant MVA load
'SC_IL'
Net in-service scalable constant current load
'SC_YL'
Net in-service scalable constant admittance
load
'SC_TOTAL'
Net in-service scalable total load
'FX_MVA'
Net in-service fixed constant MVA load
'FX_IL'
Net in-service fixed constant current load
'FX_YL'
Net in-service fixed constant admittance load
'FX_TOTAL'
Net in-service fixed total load
'YS'
Total in-service fixed bus shunt
'YSZERO'
Total nominal in-service zero sequence fixed
bus shunt
'YSZ'
Total nominal in-service zero sequence fixed
bus shunt in per unit
'YSW'
In-service switched shunt
'YSWZ'
In-service zero sequence switched shunt
'SHUNTN'
Total in-service negative sequence load (pu
nominal)
'SHUNTZ'
Total in-service zero sequence load (pu nomi-
nal)
Character STRING2
String indicating the units to be used (ignored if STRING1 = 'YSZ' or
'YSWZ') (input).
'ACT'
Actual load or shunt (nominal shunt for
STRING1 = 'YSZERO' or 'YSWZERO'). 'RVAL' re-
turned in MVA
'O_ACT'
Actual load or shunt (nominal shunt for
STRING1 = 'YSZERO' or 'YSWZERO'). 'RVAL' in
units determined by the power option setting
'NOM'
Nominal load or shunt (at 1.0 pu voltage).
'RVAL' returned in MVA
'O_NOM'
Nominal load or shunt (at 1.0 pu voltage).
'RVAL' in units determined by the power op-
tion setting
Real P
Real component of the complex value indicated by STRING1 in the
units indicated by STRING2 (output).
Real Q
Reactive component of the complex value indicated by STRING1 in
the units indicated by STRING2 (output).
Complex CMPVAL
Complex value indicated by STRING1 in the units indicated by
STRING2 (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 2
Bad value of 'STRING1' or 'STRING2'; 'P' and 'Q'
or 'CMPVAL' unchanged
IERR = 3
Bus type code 4 or greater; 'P' and 'Q' or 'CMP-
VAL' returned
IERR = 4
No loads at bus for 'STRING1' = 'MVA', 'IL', 'YL',
or 'TOTAL'; 'P' and 'Q' or 'CMPVAL' returned set
to zero
IERR = 5
No switched shunt at bus for 'STRING1' =
'YSW', 'YSWZERO' or 'YSWZ'; 'P' and 'Q' or 'CM-
PVAL' unchanged
IERR = 6
Sequence data not in case for 'STRING1' =
'YSZERO', 'YSZ', 'YSWZERO', 'YSWZ', 'SHUNTN'
or 'SHUNTZ'; 'CMPVAL' unchanged
IERR = 9
Bus section not found; 'CMPVAL' unchanged
11.30. BUSSECTEXS
Use this API routine to check for the existence of a specified bus section.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr = bussectexs(ibus, sect)
Fortran command syntax:
CALL BUSSECTEXS(IBUS, SECT, IERR)
IPLAN command syntax:
CALL BUSSECTEXS(IBUS, SECT, IERR)
Where:
Integer IBUS
Bus number (input).
Integer SECT
Bus section number (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 9
Bus section not found; 'IVAL' unchanged
11.31. BUSSECTINT
Use this API routine to return real bus section values.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, ival = bussectint(ibus, sect, string)
Fortran command syntax:
CALL BUSSECTINT(IBUS, SECT, STRING, IVAL, IERR)
IPLAN command syntax:
CALL BUSSECTINT(IBUS, SECT, STRING, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Integer SECT
Bus section number (input).
Character STRING
String indicating the bus quantity desired (input).
'STATION'
Bus IBUS substation number (returned as zero
if bus IBUS is not in a substation)
'TYPE'
Bus type code
'AREA'
Bus area number
'ZONE'
Bus zone number
'OWNER'
Bus owner number
'DUMMY'
Returns 1 (one) if bus is a dummy bus of a
multi-section line else 0 (zero)
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 9
Bus section not found; 'IVAL' unchanged
11.32. CCTMDLNAM_2DCO
Use this API to return model name of CCT 2-terminal dc line other models.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, model = cctmdlnam_2dco(name)
Fortran command syntax:
CALL CCTMDLNAM_2DCO (NAME, MODEL, IERR)
IPLAN command syntax:
CALL CCTMDLNAM_2DCO (NAME, MODEL, IERR)
Where:
Character*12 NAME
Two-terminal dc line name (input).
Character*16 MODEL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; MODEL name is returned
IERR = 1
dc line not in case
IERR = 2
No CCT models in case
IERR = 3
No 2-terminal dc other model attached to the
specified dc line
IERR = 4
Dynamics data not present in working memo-
ry
11.33. CCTMDLNAM_2WTD
Use this API to return model name of the CCT 2-winding transformer device model.
This API routine was first introduced in release 33.9.0.
Python command syntax:
ierr, model = cctmdlnam_2wtd(ibus, jbus, id)
Fortran command syntax:
CALL CCTMDLNAM_2WTD(IBUS, JBUS, ID, MODEL, IERR)
IPLAN command syntax:
CALL CCTMDLNAM_2WTD(IBUS, JBUS, ID, MODEL, IERR)
Where:
Integer IBUS
"From" Bus number of the 2-winding transformer (input).
Integer JBUS
"To" Bus number of the 2-winding transformer (input).
Character*2 ID
2-winding transformer circuit identifier (input).
Character*16 MODEL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; MODEL name is returned
IERR = 1
2-winding transformer not in case
IERR = 2
No CCT models in case
IERR = 3
No device model attached to the specified 2-
winding transformer
IERR = 4
Dynamics data not present in working memo-
ry
IERR = 5
Specified branch is not a transformer
11.34. CCTMDLNAM_3WTD
Use this API to return model name of the CCT 3-winding transformer device model.
This API routine was first introduced in release 33.9.0.
Python command syntax:
ierr, model = cctmdlnam_3wtd(ibus, jbus, kbus, id)
Fortran command syntax:
CALL CCTMDLNAM_3WTD(IBUS, JBUS, KBUS, ID, MODEL, IERR)
IPLAN command syntax:
CALL CCTMDLNAM_3WTD(IBUS, JBUS, KBUS, ID, MODEL, IERR)
Where:
Integer IBUS
"From" Bus number of the branch (input).
Integer JBUS
"To" Bus number of the branch (input).
Integer KBUS
"Third" Bus number of the branch (input).
Character*2 ID
3-winding transformer branch circuit identifier (input).
Character*16 MODEL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; MODEL name is returned
IERR = 1
branch not in case;
IERR = 2
No CCT models in case
IERR = 3
No device model attached to the specified 3-
winding transformer
IERR = 4
Dynamics data not present in working memo-
ry
IERR = 5
Specified branch is a transformer
11.35. CCTMDLNAM_BRND
Use this API to return model name of the CCT branch device model.
This API routine was first introduced in release 33.9.0.
Python command syntax:
ierr, model = cctmdlnam_brnd(ibus, jbus, id)
Fortran command syntax:
CALL CCTMDLNAM_BRND(IBUS, JBUS, ID, MODEL, IERR)
IPLAN command syntax:
CALL CCTMDLNAM_BRND(IBUS, JBUS, ID, MODEL, IERR)
Where:
Integer IBUS
"From" Bus number of the branch (input).
Integer JBUS
"To" Bus number of the branch (input).
Character*2 ID
Branch circuit identifier (input).
Character*16 MODEL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; MODEL name is returned
IERR = 1
branch not in case;
IERR = 2
No CCT models in case
IERR = 3
No branch device model attached to the spec-
ified branch
IERR = 4
Dynamics data not present in working memo-
ry
IERR = 5
Specified branch is a transformer
11.36. CCTMDLNAM_BRNO
Use this API to return model name of the CCT branch other model.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, model = cctmdlnam_brno(ibus, jbus, id)
Fortran command syntax:
CALL CCTMDLNAM_BRNO(IBUS, JBUS, ID, MODEL, IERR)
IPLAN command syntax:
CALL CCTMDLNAM_BRNO(IBUS, JBUS, ID, MODEL, IERR)
Where:
Integer IBUS
"From" Bus number of the branch (input).
Integer JBUS
"To" Bus number of the branch (input).
Character*2 ID
Branch circuit identifier (input).
Character*16 MODEL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; MODEL name is returned
IERR = 1
branch not in case
IERR = 2
No CCT models in case
IERR = 3
No branch other model attached to the speci-
fied branch
IERR = 4
Dynamics data not present in working memo-
ry
IERR = 5
Specified branch is a transformer
11.37. CCTMDLNAM_BUSO
Use this API to return model name of CCT Bus other models.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, model = cctmdlnam_buso(ibus)
Fortran command syntax:
CALL CCTMDLNAM_BUSO(IBUS, MODEL, IERR)
IPLAN command syntax:
CALL CCTMDLNAM_BUSO(IBUS, MODEL, IERR)
Where:
Integer IBUS
Bus number (input).
Character*16 MODEL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; MODEL name is returned
IERR = 1
bus not in case
IERR = 2
No CCT models in case
IERR = 3
No bus other model attached to the specified
bus
IERR = 4
Dynamics data not present in working memo-
ry
11.38. CCTMDLNAM_MCNO
Use this API to return model name of the CCT machine other models.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, model = cctmdlnam_mcno(ibus, id)
Fortran command syntax:
CALL CCTMDLNAM_MCNO(IBUS, ID, MODEL, IERR)
IPLAN command syntax:
CALL CCTMDLNAM_MCNO(IBUS, ID, MODEL, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
Machine identifier (input).
Character*16 MODEL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; MODEL name is returned
IERR = 1
machine not in case
IERR = 2
No CCT models in case
IERR = 3
No machine other model attached to the
specified machine
IERR = 4
Dynamics data not present in working memo-
ry
11.39. CCTMDLNAM_MCNP
Use this API to return model name of the CCT machine protection models.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, model = cctmdlnam_mcnp(ibus, id)
Fortran command syntax:
CALL CCTMDLNAM_MCNP(IBUS, ID, MODEL, IERR)
IPLAN command syntax:
CALL CCTMDLNAM_MCNP(IBUS, ID, MODEL, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
Machine identifier (input).
Character*16 MODEL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; MODEL name is returned
IERR = 1
machine not in case
IERR = 2
No CCT models in case
IERR = 3
No machine protection model attached to the
specified machine
IERR = 4
Dynamics data not present in working memo-
ry
11.40. CCTMDLNAM_MSCO
Use this API to return model name of the CCT Miscellaneous other model.
This API routine was first introduced in release 33.9.0.
Python command syntax:
ierr, model = cctmdlnam_msco(mins)
Fortran command syntax:
CALL CCTMDLNAM_MSCO(MINS, MODEL, IERR)
IPLAN command syntax:
CALL CCTMDLNAM_MSCO(MINS, MODEL, IERR)
Where:
Integer MINS
Model instance number of the model (input).
Character*16 MODEL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; MODEL name is returned
IERR = 1
Invalid MINS value
IERR = 2
No CCT models in case
IERR = 3
No model attached for the specified MINS
IERR = 4
Dynamics data not present in working memo-
ry
11.41. CCTMDLNAM_SWSO_2
Use this API to return model name of the CCT switched shunt other type models.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, model = cctmdlnam_swso_2(ibus, id)
Fortran command syntax:
CALL CCTMDLNAM_SWSO_2(IBUS, ID, MODEL, IERR)
IPLAN command syntax:
CALL CCTMDLNAM_SWSO_2(IBUS, ID, MODEL, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
switched shunt identifier (input).
Character*16 MODEL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; MODEL name is returned
IERR = 1
bus not in case; MODEL name is returned as
blank
IERR = 2
No CCT models in case
IERR = 3
No switched shunt other type model attached
to the specified switched shunte
IERR = 4
Dynamics data not present in working memo-
ry
IERR = 5
switched shunt not in case
11.42. CCTMIND_2DCO
Use this API to return starting array indices and status of CCT 2-terminal dc line other models.
This API routine was first introduced in release 33.9.0.
Python command syntax:
ierr, ival = cctmind_2dco(name, model, string)
Fortran command syntax:
CALL CCTMIND_2DCO (NAME, MODEL, STRING, IVAL, IERR)
IPLAN command syntax:
CALL CCTMIND_2DCO (NAME, MODEL, STRING, IVAL, IERR)
Where:
Character*12 NAME
Two-terminal dc line name (input).
Character*16 MODEL
2-terminal dc other Model name (input).
Character STRING
String indicating the model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect dc line status
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
dc line not in case; 'IVAL' returned as 0
IERR = 2
No CCT models in case
IERR = 3
Model name specified in 'MODEL' not at-
tached to this dc line; 'IVAL' unchanged
IERR = 4
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 5
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 6
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.43. CCTMIND_2WTD
Use this API to return starting array indices and status of CCT 2-winding transformer device models.
This API routine was first introduced in release 33.9.0.
Python command syntax:
ierr, ival = cctmind_2wtd(ibus, jbus, id, string)
Fortran command syntax:
CALL CCTMIND_2WTD(IBUS, JBUS, ID, STRING, IVAL, IERR)
IPLAN command syntax:
CALL CCTMIND_2WTD(IBUS, JBUS, ID, STRING, IVAL, IERR)
Where:
Integer IBUS
"From" Bus number of the 2-winding transformer (input).
Integer JBUS
"To" Bus number of the 2-winding transformer (input).
Character*2 ID
2-winding transformer circuit identifier (input).
Character STRING
String indicating the model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect 2-winding trans-
former status
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
2-winding transformer not in case; 'IVAL' re-
turned as 0
IERR = 2
No CCT models in case
IERR = 3
No device model attached to the specified 2-
winding transformer; 'IVAL' unchanged
IERR = 4
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 5
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 6
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
IERR = 7
Specified branch is not a transformer; 'IVAL'
unchanged
11.44. CCTMIND_3WTD
Use this API to return starting array indices and status of CCT 3-winding transformer device models.
This API routine was first introduced in release 33.9.0.
Python command syntax:
ierr, ival = cctmind_3wtd(ibus, jbus, kbus, id, string)
Fortran command syntax:
CALL CCTMIND_3WTD(IBUS, JBUS, KBUS, ID, STRING, IVAL, IERR)
IPLAN command syntax:
CALL CCTMIND_3WTD(IBUS, JBUS, KBUS, ID, STRING, IVAL, IERR)
Where:
Integer IBUS
"From" Bus number of the 3-winding transformer (input).
Integer JBUS
"To" Bus number of the 3-winding transformer (input).
Integer KBUS
"Third" Bus number of the 3-winding transformer (input).
Character*2 ID
2-winding transformer circuit identifier (input).
Character STRING
String indicating the model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect 3-winding trans-
former status
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
4-winding transformer not in case; 'IVAL' re-
turned as 0
IERR = 2
No CCT models in case
IERR = 3
No device model attached to the specified 3-
winding transformer; 'IVAL' unchanged
IERR = 4
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 5
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 6
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
IERR = 7
Specified branch is not a transformer; 'IVAL'
unchanged
11.45. CCTMIND_BRND
Use this API to return starting array indices and status of CCT branch device models.
This API routine was first introduced in release 33.9.0.
Python command syntax:
ierr, ival = cctmind_brnd(ibus, jbus, id, string)
Fortran command syntax:
CALL CCTMIND_BRND(IBUS, JBUS, ID, STRING, IVAL, IERR)
IPLAN command syntax:
CALL CCTMIND_BRND(IBUS, JBUS, ID, STRING, IVAL, IERR)
Where:
Integer IBUS
"From" Bus number of the branch (input).
Integer JBUS
"To" Bus number of the branch (input).
Character*2 ID
Branch circuit identifier (input).
Character STRING
String indicating the model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect branch status
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
branch not in case; 'IVAL' returned as 0
IERR = 2
No CCT models in case
IERR = 3
No device model attached to the specified
branch; 'IVAL' unchanged
IERR = 4
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 5
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 6
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
IERR = 7
Specified branch is a transformer; 'IVAL' un-
changed
11.46. CCTMIND_BRNO
Use this API to return starting array indices and status of CCT branch other models.
This API routine was first introduced in release 33.9.0.
Python command syntax:
ierr, ival = cctmind_brno(ibus, jbus, id, model, string)
Fortran command syntax:
CALL CCTMIND_BRNO(IBUS, JBUS, ID, MODEL, STRING, IVAL, IERR)
IPLAN command syntax:
CALL CCTMIND_BRNO(IBUS, JBUS, ID, MODEL, STRING, IVAL, IERR)
Where:
Integer IBUS
"From" Bus number of the branch (input).
Integer JBUS
"To" Bus number of the branch (input).
Character*2 ID
Branch circuit identifier (input).
Character*16 MODEL
Branch other Model name (input).
Character STRING
String indicating the model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect branch status
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
branch not in case; 'IVAL' returned as 0
IERR = 2
No CCT models in case
IERR = 3
Model name specified in 'MODEL' not at-
tached to the specified branch; 'IVAL' un-
changed
IERR = 4
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 5
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 6
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
IERR = 7
Branch is a transformer; 'IVAL' unchanged
11.47. CCTMIND_BUSO
Use this API to return starting array indices and status of CCT Bus other models.
This API routine was first introduced in release 33.9.0.
Python command syntax:
ierr, ival = cctmind_buso(ibus, model, string)
Fortran command syntax:
CALL CCTMIND_BUSO(IBUS, MODEL, STRING, IVAL, IERR)
IPLAN command syntax:
CALL CCTMIND_BUSO(IBUS, MODEL, STRING, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character*16 MODEL
Bus other Model name (input).
Character STRING
String indicating the model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect bus status
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
bus not in case; 'IVAL' returned as 0
IERR = 2
No CCT models in case
IERR = 3
Model name specified in 'MODEL' not at-
tached to this bus; 'IVAL' unchanged
IERR = 4
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 5
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 6
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.48. CCTMIND_MCNO
Use this API to return starting array indices and status of CCT machine other models.
This API routine was first introduced in release 33.9.0.
Python command syntax:
ierr, ival = cctmind_mcno(ibus, id, model, string)
Fortran command syntax:
CALL CCTMIND_MCNO(IBUS, ID, MODEL, STRING, IVAL, IERR)
IPLAN command syntax:
CALL CCTMIND_MCNO(IBUS, ID, MODEL, STRING, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
Machine identifier (input).
Character*16 MODEL
Machine other Model name (input).
Character STRING
String indicating the model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect machine status
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
machine not in case; 'IVAL' returned as 0
IERR = 2
No CCT models in case
IERR = 3
Model name specified in 'MODEL' not at-
tached to this machine; 'IVAL' unchanged
IERR = 4
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 5
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 6
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.49. CCTMIND_MCNP
Use this API to return starting array indices and status of CCT machine protection models.
This API routine was first introduced in release 33.9.0.
Python command syntax:
ierr, ival = cctmind_mcnp(ibus, id, model, string)
Fortran command syntax:
CALL CCTMIND_MCNP(IBUS, ID, MODEL, STRING, IVAL, IERR)
IPLAN command syntax:
CALL CCTMIND_MCNP(IBUS, ID, MODEL, STRING, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
Machine identifier (input).
Character*16 MODEL
Machine protection Model name (input).
Character STRING
String indicating the model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect machine status
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
machine not in case; 'IVAL' returned as 0
IERR = 2
No CCT models in case
IERR = 3
Model name specified in 'MODEL' not at-
tached to this machine; 'IVAL' unchanged
IERR = 4
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 5
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 6
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.50. CCTMIND_MSCO
Use this API to return starting array indices and status of CCT Miscellaneous other models.
This API routine was first introduced in release 33.9.0.
Python command syntax:
ierr, ival = cctmind_msco(mins, string)
Fortran command syntax:
CALL CCTMIND_MSCO(MINS, STRING, IVAL, IERR)
IPLAN command syntax:
CALL CCTMIND_MSCO(MINS, STRING, IVAL, IERR)
Where:
Integer MINS
Model instance number of the model (input).
Character STRING
String indicating the model quantity desired (input).
'CON'
CON Starting CON index
'STATE'
STATE Starting STATE index
'VAR'
VAR Starting VAR index
'ICON'
ICON Starting ICON index
'NCON'
NCON Number of CON values used by the
model
'NSTATE'
NSTATE Number of STATE values used by the
model
'NVAR'
NVAR Number of VAR values used by the
model
'NICON'
NICON Number of ICON values used by the
model
'STATUS'
STATUS Bypassed flag: 0 = bypassed; 1 = not
bypassed
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Invalid MINS value; 'IVAL' returned as 0
IERR = 2
No CCT models in case
IERR = 3
No model attached for the specified MINS;
'IVAL' unchanged
IERR = 4
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 5
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 6
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.51. CCTMIND_SWSO
This API routine is obsolete. It has been replaced by the API routine  cctmind_swso_2 .
In versions prior to 35.0, this API would return the starting array indices and status of CCT switched shunt
other model types. Starting version 35.0, this API is being retained only for reasons of backward compati-
bility of python scripts.
Use of this API is not recommended anymore as this will always pick the first switched shunt at a bus.
This API routine was first introduced in release 33.9.0.
Python command syntax:
ierr, ival = cctmind_swso(ibus, model, string)
Fortran command syntax:
CALL CCTMIND_SWSO(IBUS, MODEL, STRING, IVAL, IERR)
IPLAN command syntax:
CALL CCTMIND_SWSO(IBUS, MODEL, STRING, IVAL, IERR)
Where:
Integer IBUS
Bus number at which switched shunt is attached (input).
Character*16 MODEL
Switched shunt other Model name (input).
Character STRING
String indicating the model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect switched shunt sta-
tus
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
bus not in case; 'IVAL' returned as 0
IERR = 2
No CCT models in case
IERR = 3
Model name specified in 'MODEL' not at-
tached to this bus; 'IVAL' unchanged
IERR = 4
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 5
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 6
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
IERR = 7
No switched shunt at the specified bus; 'IVAL'
unchanged
11.52. CCTMIND_SWSO_2
Use this API to return starting array indices and status of CCT Switched Shunt other models.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, ival = cctmind_swso_2(ibus, id, model, string)
Fortran command syntax:
CALL CCTMIND_SWSO_2(IBUS, ID, MODEL, STRING, IVAL, IERR)
IPLAN command syntax:
CALL CCTMIND_SWSO_2(IBUS, ID, MODEL, STRING, IVAL, IERR)
Where:
Integer IBUS
Bus number at which switched shunt is attached (input).
Character*2 ID
switched shunt identifier (input; blank by default).
Character*16 MODEL
Switched shunt other Model name (input).
Character STRING
String indicating the model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect switched shunt sta-
tus
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
bus not in case; 'IVAL' returned as 0
IERR = 2
No CCT models in case
IERR = 3
Model name specified in 'MODEL' not at-
tached to this bus; 'IVAL' unchanged
IERR = 4
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 5
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 6
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
IERR = 7
No switched shunt at the specified bus; 'IVAL'
unchanged
11.53. CHKTRE
Use this API to check for Type 4 (or greater) buses with in-service branches connected to them. If none are
found, it then counts number of ac islands not containing a Type 3 (swing) bus. It may be inappropriate to
call this subroutine with generators converted; in this case, there are no Type 3 buses, so there is normally
one or more swingless islands.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ival = chktre()
Fortran command syntax:
CALL CHKTRE(IVAL)
IPLAN command syntax:
CALL CHKTRE(IVAL)
Where:
Integer IVAL
Return code (output).
IVAL = 0
None of the following found.
IVAL = -1
No in-service buses remaining.
IVAL = -2
There are Type 4 buses with in-service
branches connected to them.
IVAL > 0
Number of islands without a Type 3 bus.
11.54. CHNVAL
Use this API to return the present value of the simulation variable assigned to a specified output channel.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = chnval(n)
Fortran command syntax:
CALL CHNVAL(N, RVAL, IERR)
IPLAN command syntax:
CALL CHNVAL(N, RVAL, IERR)
Where:
Integer N
Channel number (input).
Real RVAL
Channel value (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Invalid channel index; 'RVAL' unchanged
IERR = 2
Invalid channel address; 'RVAL' unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'RVAL' unchanged
11.55. DC2AUXMIND
Use this API to return the starting array indices and status of auxiliary signal model associated with 2-termi-
nal dc line for the specified signal index.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, ival = dc2auxmind(name, isgndx, string)
Fortran command syntax:
CALL DC2AUXMIND(NAME, ISGNDX, STRING, IVAL, IERR)
IPLAN command syntax:
CALL DC2AUXMIND(NAME, ISGNDX, STRING, IVAL, IERR)
Where:
Character*12 NAME
Two-terminal dc line name (input).
Integer ISGNDX
Auxiliary signal index (input).
Character STRING
String indicating the 2-terminal dc line auxiliary signal model quanti-
ty desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. For a model to be called during simu-
lations the model's bypassed flag must be not
bypassed
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
dc line not in network but auxiliary signal
model in model tables; 'IVAL' returned
IERR = 2
dc line not in network and auxiliary signal
model not in model tables; 'IVAL' unchanged
IERR = 4
No model in model tables for the given auxil-
iary signal index; 'IVAL' unchanged
IERR = 5
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 6
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 9
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.56. DC2AUXMNAM
Use this API to return the auxiliary signal model name associated with a 2-terminal dc line for the specified
auxiliary signal index.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, cval = dc2auxmnam(name, isgndx)
Fortran command syntax:
CALL DC2AUXMNAM(NAME, ISGNDX, CVAL, IERR)
IPLAN command syntax:
CALL DC2AUXMNAM(NAME, ISGNDX, CVAL, IERR)
Where:
Character NAME
Two-terminal dc line name (input).
Integer ISGNDX
Auxiliary signal index (input).
Character*16 CVAL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
dc line not in network but auxiliary signal
model in model tables; 'CVAL' returned
IERR = 2
dc line not in network and auxiliary signal
model not in model tables; 'CVAL' unchanged
IERR = 4
No model in model tables for the given auxil-
iary signal index; 'CVAL' unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'CVAL' unchanged
11.57. DC2DAT
This API routine is obsolete. It has been replaced by the API routine  dc2dat_2 .
Use this API to return real two-terminal dc line quantities.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = dc2dat(n, ibus, string)
Fortran command syntax:
CALL DC2DAT(N, IBUS, STRING, RVAL, IERR)
IPLAN command syntax:
CALL DC2DAT(N, IBUS, STRING, RVAL, IERR)
Where:
Integer N
Two-terminal dc line number (input).
Integer IBUS
Converter bus number (input).
Character STRING
String indicating the dc line quantity desired (input).
'DCCUR'
dc line current in amps (Line Quantity)
'RDC'
dc line resistance in ohms (Line Quantity)
'SETVAL'
Current (amps) or power (MW) demand (Line
Quantity)
'VSCHD'
Scheduled compounded dc voltage in kV
(Line Quantity)
'VCMOD'
Mode switch dc voltage in kV (Line Quantity)
'RCOMP'
Compounding resistance in ohms (Line Quan-
tity)
'DELTI'
Margin in pu of desired dc power or current
(Line Quantity)
'DCVMIN'
Minimum compounded dc voltage in kV (Line
Quantity)
'PAC'
Apparent active power flow into the dc line in
MW (Converter Quantity)
'O_PAC'
Same as 'PAC' in units determined by the pow-
er output option setting (Converter Quantity)
'QAC'
Apparent reactive power flow into the dc line
in Mvar (Converter Quantity)
'O_QAC'
Same as 'QAC' in units determined by the
power output option setting (Converter
Quantity)
'MVA'
Apparent ac flow into the dc line in MVA
(Converter Quantity)
'O_MVA'
Same as 'MVA' in units determined by the
power output option setting (Converter
Quantity)
'ACAMPS'
ac current flow into the dc line in amps (Con-
verter Quantity)
'PUCUR'
ac current flow into the dc line in pu (Con-
verter Quantity)
'KVDC'
dc voltage in kV (Converter Quantity)
'ANGLE'
Converter angle in degrees (Converter Quan-
tity)
'ANGMIN'
Minimum steady-state converter angle in de-
grees (Converter Quantity)
'ANGMAX'
Nominal maximum converter angle in de-
grees (Converter Quantity)
'RC'
Commutating transformer resistance per
bridge in ohms (Converter Quantity)
'XC'
Commutating transformer reactance per
bridge in ohms (Converter Quantity)
'EBASE'
Primary base ac voltage in kV (Converter
Quantity)
'TR'
Transformer ratio in pu (Converter Quantity)
'TAP'
Tap setting in pu (Converter Quantity)
'TPMX'
Maximum tap setting in pu (Converter Quan-
tity)
'TPMN'
Minimum tap setting in pu (Converter Quanti-
ty)
'STP'
Tap step in pu (Converter Quantity)
'XCAP'
Commutating capacitor reactance magnitude
per bridge in ohms (Converter Quantity)
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
dc line not found; 'RVAL' unchanged
IERR = 2
Bus not a converter bus of dc line 'N'; 'RVAL'
unchanged
IERR = 3
Invalid value of 'STRING'; 'RVAL' unchanged
IERR = 4
dc line blocked; 'RVAL' of 0.0 returned
IERR = 5
No base kV at bus; 'RVAL' returned as the per
unit current
11.58. DC2DAT_2
This API is the second release of the API that returns real two-terminal dc line quantities.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, rval = dc2dat_2(name, ibus, string)
Fortran command syntax:
CALL DC2DAT_2(NAME, IBUS, STRING, RVAL, IERR)
IPLAN command syntax:
CALL DC2DAT_2(NAME, IBUS, STRING, RVAL, IERR)
Where:
Character NAME
Two-terminal dc line name (input).
Integer IBUS
Converter bus number (input).
Character STRING
String indicating the dc line quantity desired (input).
'DCCUR'
dc line current in amps (Line Quantity)
'RDC'
dc line resistance in ohms (Line Quantity)
'SETVAL'
Current (amps) or power (MW) demand (Line
Quantity)
'VSCHD'
Scheduled compounded dc voltage in kV
(Line Quantity)
'VCMOD'
Mode switch dc voltage in kV (Line Quantity)
'RCOMP'
Compounding resistance in ohms (Line Quan-
tity)
'DELTI'
Margin in pu of desired dc power or current
(Line Quantity)
'DCVMIN'
Minimum compounded dc voltage in kV (Line
Quantity)
'PAC'
Apparent active power flow into the dc line in
MW (Converter Quantity)
'O_PAC'
Same as 'PAC' in units determined by the pow-
er output option setting (Converter Quantity)
'QAC'
Apparent reactive power flow into the dc line
in Mvar (Converter Quantity)
'O_QAC'
Same as 'QAC' in units determined by the
power output option setting (Converter
Quantity)
'MVA'
Apparent ac flow into the dc line in MVA
(Converter Quantity)
'O_MVA'
Same as 'MVA' in units determined by the
power output option setting (Converter
Quantity)
'ACAMPS'
ac current flow into the dc line in amps (Con-
verter Quantity)
'PUCUR'
ac current flow into the dc line in pu (Con-
verter Quantity)
'KVDC'
dc voltage in kV (Converter Quantity)
'ANGLE'
Converter angle in degrees (Converter Quan-
tity)
'ANGMIN'
Minimum steady-state converter angle in de-
grees (Converter Quantity)
'ANGMAX'
Nominal maximum converter angle in de-
grees (Converter Quantity)
'RC'
Commutating transformer resistance per
bridge in ohms (Converter Quantity)
'XC'
Commutating transformer reactance per
bridge in ohms (Converter Quantity)
'EBASE'
Primary base ac voltage in kV (Converter
Quantity)
'TR'
Transformer ratio in pu (Converter Quantity)
'TAP'
Tap setting in pu (Converter Quantity)
'TPMX'
Maximum tap setting in pu (Converter Quan-
tity)
'TPMN'
Minimum tap setting in pu (Converter Quanti-
ty)
'STP'
Tap step in pu (Converter Quantity)
'XCAP'
Commutating capacitor reactance magnitude
per bridge in ohms (Converter Quantity)
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
dc line not found; 'RVAL' unchanged
IERR = 2
Bus not a converter bus of dc line 'NAME';
'RVAL' unchanged
IERR = 3
Invalid value of 'STRING'; 'RVAL' unchanged
IERR = 4
dc line blocked; 'RVAL' of 0.0 returned
IERR = 5
No base kV at bus; 'RVAL' returned as the per
unit current
11.59. DC2INT
This API routine is obsolete. It has been replaced by the API routine  dc2int_2 .
Use this API to return integer two-terminal dc line quantities.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = dc2int(n, string)
Fortran command syntax:
CALL DC2INT(N, STRING, IVAL, IERR)
IPLAN command syntax:
CALL DC2INT(N, STRING, IVAL, IERR)
Where:
Integer N
Two-terminal dc line number (input).
Character STRING
String indicating the dc line quantity desired (input).
'MDC'
dc line control mode
'RECT'
Bus number of rectifier end of dc line
'INV'
Bus number of inverter end of dc line
'METER'
Bus number of metered end of dc line
'NBR'
Number of bridges in series rectifier end
'NBI'
Number of bridges in series inverter end
'ICR'
Rectifier firing angle measuring bus
'ICI'
Inverter firing angle measuring bus
'NDR'
Rectifier firing angle measuring node
'NDI'
Inverter firing angle measuring node
'ANSTTR'
Firing angle status rectifier end: (-1) low; (0)
regulating; (1) high
'ANSTTI'
Firing angle status inverter end: (-1) low; (0)
regulating (1) high
'TPSTTR'
Tap status rectifier end: (-1) low; (0) regulat-
ing; (1) high; (-2) locked
'TPSTTI'
Tap status inverter end: (-1) low; (0) regulat-
ing; (1) high; (-2) locked
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 2
dc line not found; 'IVAL' unchanged
IERR = 3
Invalid value of 'STRING'; 'IVAL' unchanged
11.60. DC2INT_2
This API is the second release of the API that returns integer two-terminal dc line quantities.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, ival = dc2int_2(name, string)
Fortran command syntax:
CALL DC2INT_2(NAME, STRING, IVAL, IERR)
IPLAN command syntax:
CALL DC2INT_2(NAME, STRING, IVAL, IERR)
Where:
Character NAME
Two-terminal dc line name (input).
Character STRING
String indicating the dc line quantity desired (input).
'MDC'
dc line control mode
'RECT'
Bus number of rectifier end of dc line
'INV'
Bus number of inverter end of dc line
'METER'
Bus number of metered end of dc line
'NBR'
Number of bridges in series rectifier end
'NBI'
Number of bridges in series inverter end
'ICR'
Rectifier firing angle measuring bus
'ICI'
Inverter firing angle measuring bus
'NDR'
Rectifier firing angle measuring node
'NDI'
Inverter firing angle measuring node
'ANSTTR'
Firing angle status rectifier end: (-1) low; (0)
regulating; (1) high
'ANSTTI'
Firing angle status inverter end: (-1) low; (0)
regulating (1) high
'TPSTTR'
Tap status rectifier end: (-1) low; (0) regulat-
ing; (1) high; (-2) locked
'TPSTTI'
Tap status inverter end: (-1) low; (0) regulat-
ing; (1) high; (-2) locked
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 2
dc line not found; 'IVAL' unchanged
IERR = 3
Invalid value of 'STRING'; 'IVAL' unchanged
11.61. DC2MIND
Use this API to return 2-terminal dc line model starting array indices and status.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, ival = dc2mind(name, string)
Fortran command syntax:
CALL DC2MIND(NAME, STRING, IVAL, IERR)
IPLAN command syntax:
CALL DC2MIND(NAME, STRING, IVAL, IERR)
Where:
Character NAME
Two-terminal dc line name (input).
Character STRING
String indicating the 2-terminal dc line model quantity desired (in-
put).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect dc line status. For a
model to be called during simulations the dc
line must be in service the model's bypassed
flag must be not bypassed
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
dc line not in network but in model tables;
'IVAL' returned
IERR = 2
dc line not in network or in model tables;
'IVAL' unchanged
IERR = 4
No model in model tables; 'IVAL' unchanged
IERR = 5
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 6
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 9
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.62. DC2MNAM
Use this API to return 2-terminal dc line model name.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, cval = dc2mnam(name)
Fortran command syntax:
CALL DC2MNAM(NAME, CVAL, IERR)
IPLAN command syntax:
CALL DC2MNAM(NAME, CVAL, IERR)
Where:
Character NAME
Two-terminal dc line name (input).
Character*16 CVAL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
dc line not in network but in model tables;
'CVAL' returned
IERR = 2
dc line not in network or in model tables;
'CVAL' unchanged
IERR = 4
No model in model tables; 'CVAL' unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'CVAL' unchanged
11.63. DCNAUXMIND
Use this API to return the starting array indices and status of auxiliary signal model associated with N-ter-
minal dc line for the specified signal index.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, ival = dcnauxmind(name, isgndx, string)
Fortran command syntax:
CALL DCNAUXMIND(NAME, ISGNDX, STRING, IVAL, IERR)
IPLAN command syntax:
CALL DCNAUXMIND(NAME, ISGNDX, STRING, IVAL, IERR)
Where:
Character NAME
N-terminal dc line name (input).
Integer ISGNDX
Auxiliary signal index (input).
Character STRING
String indicating the N-terminal dc line auxiliary signal model quanti-
ty desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. For a model to be called during simu-
lations the model's bypassed flag must be not
bypassed
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
dc line not in network but auxiliary signal
model in model tables; 'IVAL' returned
IERR = 2
dc line not in network and auxiliary signal
model not in model tables; 'IVAL' unchanged
IERR = 4
No model in model tables for the given auxil-
iary signal index; 'IVAL' unchanged
IERR = 5
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 6
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 9
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.64. DCNAUXMNAM
Use this API to return the auxiliary signal model name associated with a N-terminal dc line for the specified
auxiliary signal index.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, cval = dcnauxmnam(name, isgndx)
Fortran command syntax:
CALL DCNAUXMNAM(NAME, ISGNDX, CVAL, IERR)
IPLAN command syntax:
CALL DCNAUXMNAM(NAME, ISGNDX, CVAL, IERR)
Where:
Character NAME
N-terminal dc line name (input).
Integer ISGNDX
Auxiliary signal index (input).
Character*16 CVAL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
dc line not in network but auxiliary signal
model in model tables; 'CVAL' returned
IERR = 2
dc line not in network and auxiliary signal
model not in model tables; 'CVAL' unchanged
IERR = 4
No model in model tables for the given auxil-
iary signal index; 'CVAL' unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'CVAL' unchanged
11.65. DCNCIN
This API routine is obsolete. It has been replaced by the API routine  dcncin_2 .
Use this API to return integer multi-terminal dc line converter quantities.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = dcncin(n, ibus, string)
Fortran command syntax:
CALL DCNCIN(N, IBUS, STRING, IVAL, IERR)
IPLAN command syntax:
CALL DCNCIN(N, IBUS, STRING, IVAL, IERR)
Where:
Integer N
Multi-terminal dc line number (input).
Integer IBUS
Converter bus number (input).
Character STRING
String indicating the dc line quantity desired (input).
'ANSTT'
Firing angle status: (-1) low; (0) regulating;
(1) high
'TPSTT'
Tap status: (-1) low; (0) regulating; (1) high;
(-2) locked
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
dc line not found; 'IVAL' unchanged
IERR = 2
Bus not a converter bus of dc line 'N'; 'IVAL'
unchanged
IERR = 3
Invalid 'STRING'; 'IVAL' unchanged
11.66. DCNCIN_2
This API is the second release of the API that returns integer multi-terminal dc line converter quantities.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, ival = dcncin_2(name, ibus, string)
Fortran command syntax:
CALL DCNCIN_2(NAME, IBUS, STRING, IVAL, IERR)
IPLAN command syntax:
CALL DCNCIN_2(NAME, IBUS, STRING, IVAL, IERR)
Where:
Character NAME
Multi-terminal dc line name (input).
Integer IBUS
Converter bus number (input).
Character STRING
String indicating the dc line quantity desired (input).
'ANSTT'
Firing angle status: (-1) low; (0) regulating;
(1) high
'TPSTT'
Tap status: (-1) low; (0) regulating; (1) high;
(-2) locked
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
dc line not found; 'IVAL' unchanged
IERR = 2
Bus not a converter bus of dc line 'NAME';
'IVAL' unchanged
IERR = 3
Invalid 'STRING'; 'IVAL' unchanged
11.67. DCNDAT
This API routine is obsolete. It has been replaced by the API routine  dcndat_2 .
Use this API to return real multi-terminal dc line quantities.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = dcndat(n, ibus, string)
Fortran command syntax:
CALL DCNDAT(N, IBUS, STRING, RVAL, IERR)
IPLAN command syntax:
CALL DCNDAT(N, IBUS, STRING, RVAL, IERR)
Where:
Integer N
Multi-terminal dc line number (input).
Integer IBUS
Converter bus number (input).
Character STRING
String indicating the dc line quantity desired (input).
'VCMOD'
Mode switch dc voltage in kV (Line Quantity)
'PAC'
Active power into dc line at converter bus in
MW (Converter Quantity)
'O_PAC'
Same as 'PAC' in units determined by the pow-
er output option setting (Converter Quantity)
'QAC'
Reactive power into dc line at converter bus
in Mvar (Converter Quantity)
'O_QAC'
Same as 'QAC' in units determined by the
power output option setting (Converter
Quantity)
'KVDC'
dc voltage at converter bus end (Converter
Quantity)
'DCCUR'
dc current (Converter Quantity)
'SETVAL'
Converter setpoint (Converter Quantity)
'ANGLE'
Converter angle (Converter Quantity)
'TAP'
Tap setting (Converter Quantity)
'ANGMIN'
Minimum steady-state ALPHA or GAMMA an-
gle in degrees (Converter Quantity)
'ANGMAX'
Nominal maximum ALPHA or GAMMA angle
in degrees (Converter Quantity)
'RC'
Commutating resistance per bridge in ohms
(Converter Quantity)
'XC'
Commutating reactance per bridge in ohms
(Converter Quantity)
'MVA'
Apparent ac flow into the dc line in MVA
(Converter Quantity)
'O_MVA'
Same as 'MVA' in units determined by the
power output option setting (Converter
Quantity)
'ACAMPS'
ac current flow into the dc line in amps (Con-
verter Quantity)
'PUCUR'
ac current flow into the dc line in pu (Con-
verter Quantity)
'EBASE'
Primary base ac voltage in kV (Converter
Quantity)
'TR'
Transformer ratio in pu (Converter Quantity)
'TPMX'
Maximum tap setting in pu (Converter Quan-
tity)
'TPMN'
Minimum tap setting in pu (Converter Quanti-
ty)
'STP'
Tap step in pu (Converter Quantity)
'DELTI'
Rectifier margin in pu of desired dc power or
current (Converter Quantity)
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
dc line not found; 'RVAL' unchanged
IERR = 2
Bus not a converter bus of dc line 'N'; 'RVAL'
unchanged
IERR = 3
Invalid value of 'STRING'; 'RVAL' unchanged
IERR = 4
dc line blocked; 'RVAL' of 0.0 returned
IERR = 5
No base kV at bus; 'RVAL' returned as the per
unit current
11.68. DCNDAT_2
This API is the second release of the API that returns real multi-terminal dc line quantities.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, rval = dcndat_2(name, ibus, string)
Fortran command syntax:
CALL DCNDAT_2(NAME, IBUS, STRING, RVAL, IERR)
IPLAN command syntax:
CALL DCNDAT_2(NAME, IBUS, STRING, RVAL, IERR)
Where:
Character NAME
Multi-terminal dc line name (input).
Integer IBUS
Converter bus number (input).
Character STRING
String indicating the dc line quantity desired (input).
'VCMOD'
Mode switch dc voltage in kV (Line Quantity)
'PAC'
Active power into dc line at converter bus in
MW (Converter Quantity)
'O_PAC'
Same as 'PAC' in units determined by the pow-
er output option setting (Converter Quantity)
'QAC'
Reactive power into dc line at converter bus
in Mvar (Converter Quantity)
'O_QAC'
Same as 'QAC' in units determined by the
power output option setting (Converter
Quantity)
'KVDC'
dc voltage at converter bus end (Converter
Quantity)
'DCCUR'
dc current (Converter Quantity)
'SETVAL'
Converter setpoint (Converter Quantity)
'ANGLE'
Converter angle (Converter Quantity)
'TAP'
Tap setting (Converter Quantity)
'ANGMIN'
Minimum steady-state ALPHA or GAMMA an-
gle in degrees (Converter Quantity)
'ANGMAX'
Nominal maximum ALPHA or GAMMA angle
in degrees (Converter Quantity)
'RC'
Commutating resistance per bridge in ohms
(Converter Quantity)
'XC'
Commutating reactance per bridge in ohms
(Converter Quantity)
'MVA'
Apparent ac flow into the dc line in MVA
(Converter Quantity)
'O_MVA'
Same as 'MVA' in units determined by the
power output option setting (Converter
Quantity)
'ACAMPS'
ac current flow into the dc line in amps (Con-
verter Quantity)
'PUCUR'
ac current flow into the dc line in pu (Con-
verter Quantity)
'EBASE'
Primary base ac voltage in kV (Converter
Quantity)
'TR'
Transformer ratio in pu (Converter Quantity)
'TPMX'
Maximum tap setting in pu (Converter Quan-
tity)
'TPMN'
Minimum tap setting in pu (Converter Quanti-
ty)
'STP'
Tap step in pu (Converter Quantity)
'DELTI'
Rectifier margin in pu of desired dc power or
current (Converter Quantity)
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
dc line not found; 'RVAL' unchanged
IERR = 2
Bus not a converter bus of dc line 'NAME';
'RVAL' unchanged
IERR = 3
Invalid value of 'STRING'; 'RVAL' unchanged
IERR = 4
dc line blocked; 'RVAL' of 0.0 returned
IERR = 5
No base kV at bus; 'RVAL' returned as the per
unit current
11.69. DCNINT
This API routine is obsolete. It has been replaced by the API routine  dcnint_2 .
Use this API to return integer multi-terminal dc line quantities.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = dcnint(n, string)
Fortran command syntax:
CALL DCNINT(N, STRING, IVAL, IERR)
IPLAN command syntax:
CALL DCNINT(N, STRING, IVAL, IERR)
Where:
Integer N
Multi-terminal dc line number (input).
Character STRING
String indicating the dc line quantity desired (input).
'MDC'
Control mode
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 2
dc line not found; 'IVAL' unchanged
IERR = 3
Invalid value of 'STRING'; 'IVAL' unchanged
11.70. DCNINT_2
This API is the second release of the API that returns integer multi-terminal dc line quantities.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, ival = dcnint_2(name, string)
Fortran command syntax:
CALL DCNINT_2(NAME, STRING, IVAL, IERR)
IPLAN command syntax:
CALL DCNINT_2(NAME, STRING, IVAL, IERR)
Where:
Character NAME
Multi-terminal dc line name (input).
Character STRING
String indicating the dc line quantity desired (input).
'MDC'
Control mode
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 2
dc line not found; 'IVAL' unchanged
IERR = 3
Invalid value of 'STRING'; 'IVAL' unchanged
11.71. DCNMIND
Use this API to return N-terminal dc line model starting array indices and status.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, ival = dcnmind(name, string)
Fortran command syntax:
CALL DCNMIND(NAME, STRING, IVAL, IERR)
IPLAN command syntax:
CALL DCNMIND(NAME, STRING, IVAL, IERR)
Where:
Character NAME
N-terminal dc line name (input).
Character STRING
String indicating the N-terminal dc line model quantity desired (in-
put).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect dc line status. For a
model to be called during simulations the dc
line must be in service the model's bypassed
flag must be not bypassed
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
dc line not in network but in model tables;
'IVAL' returned
IERR = 2
dc line not in network or in model tables;
'IVAL' unchanged
IERR = 4
No model in model tables; 'IVAL' unchanged
IERR = 5
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 6
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 9
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.72. DCNMNAM
Use this API to return N-terminal dc line model name.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, cval = dcnmnam(name)
Fortran command syntax:
CALL DCNMNAM(NAME, CVAL, IERR)
IPLAN command syntax:
CALL DCNMNAM(NAME, CVAL, IERR)
Where:
Character NAME
N-terminal dc line name (input).
Character*16 CVAL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
dc line not in network but in model tables;
'CVAL' returned
IERR = 2
dc line not in network or in model tables;
'CVAL' unchanged
IERR = 4
No model in model tables; 'CVAL' unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'CVAL' unchanged
11.73. DSCVAL
Use this API to return dynamics character array values.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cval = dscval(string, indx)
Fortran command syntax:
CALL DSCVAL(STRING, INDX, CVAL, IERR)
IPLAN command syntax:
CALL DSCVAL(STRING, INDX, CVAL, IERR)
Where:
Character STRING
String indicating the dynamics quantity desired (input).
'ICON'
Character model parameters
Integer INDX
Index to the dynamics character array (input).
Character*12 CVAL
Character dynamics array value (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Invalid value of 'STRING'; 'CVAL' unchanged
IERR = 2
'INDX' invalid; 'CVAL' unchanged
IERR = 3
'INDX' points to integer icon; 'CVAL' un-
changed
IERR = 9
Dynamics data not present in working memo-
ry; 'CVAL' unchanged
11.74. DSIVAL
Use this API to return dynamics integer array values.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = dsival(string, indx)
Fortran command syntax:
CALL DSIVAL(STRING, INDX, IVAL, IERR)
IPLAN command syntax:
CALL DSIVAL(STRING, INDX, IVAL, IERR)
Where:
Character STRING
String indicating the dynamics quantity desired (input).
'ICON'
Integer model parameters
Integer INDX
Index to the dynamics integer array (input).
Integer IVAL
Integer dynamics array value (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 2
'INDX' invalid; 'IVAL' unchanged
IERR = 3
'INDX' points to character icon; 'IVAL' un-
changed
IERR = 9
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.75. DSRVAL
Use this API to return dynamics real values.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = dsrval(string, indx)
Fortran command syntax:
CALL DSRVAL(STRING, INDX, RVAL, IERR)
IPLAN command syntax:
CALL DSRVAL(STRING, INDX, RVAL, IERR)
Where:
Character STRING
String indicating the dynamics quantity desired (input).
'TIME'
Simulation time
'DELT'
Simulation time step
'STATE'
State variable values
'CON'
Real model parameters
'VAR'
Real model variable values
Integer INDX
Index to dynamics array Ignored for 'TIME' and 'DELT' (input).
Real RVAL
Real dynamics quantity or array value (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Invalid value of 'STRING'; 'RVAL' unchanged
IERR = 2
'INDX' invalid; 'RVAL' unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'RVAL' unchanged
11.76. FCDAUXMIND
Use this API to return the starting array indices and status of auxiliary signal model associated with FACTS
device for the specified signal index.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, ival = fcdauxmind(name, isgndx, string)
Fortran command syntax:
CALL FCDAUXMIND(NAME, ISGNDX, STRING, IVAL, IERR)
IPLAN command syntax:
CALL FCDAUXMIND(NAME, ISGNDX, STRING, IVAL, IERR)
Where:
Character NAME
FACTS device name (input).
Integer ISGNDX
Auxiliary signal index (input).
Character STRING
String indicating the FACTS device auxiliary signal model quantity de-
sired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. For a model to be called during simu-
lations the model's bypassed flag must be not
bypassed
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
FACTS device not in network but auxiliary sig-
nal model in model tables; 'IVAL' returned
IERR = 2
FACTS device not in network and auxiliary
signal model not in model tables; 'IVAL' un-
changed
IERR = 4
No model in model tables for the given auxil-
iary signal index; 'IVAL' unchanged
IERR = 5
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 6
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 9
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.77. FCDAUXMNAM
Use this API to return the auxiliary signal model name associated with a FACTS device for the specified aux-
iliary signal index.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, cval = fcdauxmnam(name, isgndx)
Fortran command syntax:
CALL FCDAUXMNAM(NAME, ISGNDX, CVAL, IERR)
IPLAN command syntax:
CALL FCDAUXMNAM(NAME, ISGNDX, CVAL, IERR)
Where:
Character NAME
FACTS device name (input).
Integer ISGNDX
Auxiliary signal index (input).
Character*16 CVAL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
FACTS device not in network but auxiliary sig-
nal model in model tables; 'CVAL' returned
IERR = 2
FACTS device not in network and auxiliary
signal model not in model tables; 'CVAL' un-
changed
IERR = 4
No model in model tables for the given auxil-
iary signal index; 'CVAL' unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'CVAL' unchanged
11.78. FCDDAT
This API routine is obsolete. It has been replaced by the API routine  fcddat_2 .
Use this API to return FACTS device real quantities.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = fcddat(n, string)
Fortran command syntax:
CALL FCDDAT(N, STRING, RVAL, IERR)
IPLAN command syntax:
CALL FCDDAT(N, STRING, RVAL, IERR)
Where:
Integer N
FACTS device number (input).
Character STRING
String indicating the FACTS device quantity desired (input).
'PDES'
Desired active power flow at terminal end bus
in MW
'O_PDES'
Same as 'PDES' in units determined by the
power output option setting
'QDES'
Desired reactive power flow at terminal end
bus in Mvar
'O_QDES'
Same as 'QDES' in units determined by the
power output option setting
'VSET'
Voltage setpoint at sending end bus
'SHMX'
Maximum shunt current at sending end bus
in MVA at unity voltage
'O_SHMX'
Same as 'SHMX' in units determined by the
power output option setting
'TRMX'
Maximum bridge real power transfer in MW
'O_TRMX'
Same as 'TRMX' in units determined by the
power output option setting
'VTMN'
Minimum voltage at terminal end bus in pu
'VTMX'
Maximum voltage at terminal end bus in pu
'VSMX'
Maximum series voltage in pu
'IMX'
Maximum series current in MVA at unity volt-
age
'O_IMX'
Same as 'IMX' in units determined by the
power output option setting
'LINX'
Reactance of the dummy series element in pu
'PSEND'
Active power into series element at sending
end bus in MW
'O_PSEND'
Same as 'PSEND' in units determined by the
power output option setting
'QSEND'
Reactive power into series element at sending
end bus in Mvar
'O_QSEND'
Same as 'QSEND' in units determined by the
power output option setting
'PTERM'
Active power into series element at terminal
end bus in MW
'O_PTERM'
Same as 'PTERM' in units determined by the
power output option setting
'QTERM'
Reactive power into series element at termi-
nal end bus in Mvar
'O_QTERM'
Same as 'QTERM' in units determined by the
power output option setting
'PBRDG'
Active bridge power exchange in MW
'O_PBRDG'
Same as 'PBRDG' in units determined by the
power output option setting
'QSHNT'
Reactive power into shunt element in Mvar
'O_QSHNT'
Same as 'QSHNT' in units determined by the
power output option setting
'VSERES'
Series voltage magnitude
'MVASND'
Flow into series element at sending bus end
in MVA
'O_MVASND'
Same as 'MVASND' in units determined by the
power output option setting
'MVATRM'
Flow into series element at terminal bus end
in MVA
'O_MVATRM'
Same as 'MVATRM' in units determined by the
power output option setting
'MVASHN'
Flow into shunt element in MVA
'O_MVASHN'
Same as 'MVASHN' in units determined by the
power output option setting
'IPUSND'
Current flow into series element at sending
bus end in pu
'IPUTRM'
Current flow into series element at terminal
bus end in pu
'IPUSHN'
Current flow into shunt element in pu
'AMPSND'
Current flow into series element at sending
bus end in amps
'AMPTRM'
Current flow into series element at terminal
bus end in amps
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
Percent bridge real power loading
'RMPCT'
Percent of contributed vars
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 2
FACTS device 'N' not found; 'RVAL' unchanged
IERR = 3
Invalid value of 'STRING'; 'RVAL' unchanged
IERR = 4
No base kV at bus; 'RVAL' returned = per unit
current
IERR = 5
For quantities which are solution results, the
FACTS device is blocked or out-of-service; "V"
of 0.0 returned.
11.79. FCDDAT_2
This API is the second release of the API that returns FACTS device real quantities.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, rval = fcddat_2(name, string)
Fortran command syntax:
CALL FCDDAT_2(NAME, STRING, RVAL, IERR)
IPLAN command syntax:
CALL FCDDAT_2(NAME, STRING, RVAL, IERR)
Where:
Character NAME
FACTS device name (input).
Character STRING
String indicating the FACTS device quantity desired (input).
'PDES'
Desired active power flow at terminal end bus
in MW
'O_PDES'
Same as 'PDES' in units determined by the
power output option setting
'QDES'
Desired reactive power flow at terminal end
bus in Mvar
'O_QDES'
Same as 'QDES' in units determined by the
power output option setting
'VSET'
Voltage setpoint at sending end bus
'SHMX'
Maximum shunt current at sending end bus
in MVA at unity voltage
'O_SHMX'
Same as 'SHMX' in units determined by the
power output option setting
'TRMX'
Maximum bridge real power transfer in MW
'O_TRMX'
Same as 'TRMX' in units determined by the
power output option setting
'VTMN'
Minimum voltage at terminal end bus in pu
'VTMX'
Maximum voltage at terminal end bus in pu
'VSMX'
Maximum series voltage in pu
'IMX'
Maximum series current in MVA at unity volt-
age
'O_IMX'
Same as 'IMX' in units determined by the
power output option setting
'LINX'
Reactance of the dummy series element in pu
'PSEND'
Active power into series element at sending
end bus in MW
'O_PSEND'
Same as 'PSEND' in units determined by the
power output option setting
'QSEND'
Reactive power into series element at sending
end bus in Mvar
'O_QSEND'
Same as 'QSEND' in units determined by the
power output option setting
'PTERM'
Active power into series element at terminal
end bus in MW
'O_PTERM'
Same as 'PTERM' in units determined by the
power output option setting
'QTERM'
Reactive power into series element at termi-
nal end bus in Mvar
'O_QTERM'
Same as 'QTERM' in units determined by the
power output option setting
'PBRDG'
Active bridge power exchange in MW
'O_PBRDG'
Same as 'PBRDG' in units determined by the
power output option setting
'QSHNT'
Reactive power into shunt element in Mvar
'O_QSHNT'
Same as 'QSHNT' in units determined by the
power output option setting
'VSERES'
Series voltage magnitude
'MVASND'
Flow into series element at sending bus end
in MVA
'O_MVASND'
Same as 'MVASND' in units determined by the
power output option setting
'MVATRM'
Flow into series element at terminal bus end
in MVA
'O_MVATRM'
Same as 'MVATRM' in units determined by the
power output option setting
'MVASHN'
Flow into shunt element in MVA
'O_MVASHN'
Same as 'MVASHN' in units determined by the
power output option setting
'IPUSND'
Current flow into series element at sending
bus end in pu
'IPUTRM'
Current flow into series element at terminal
bus end in pu
'IPUSHN'
Current flow into shunt element in pu
'AMPSND'
Current flow into series element at sending
bus end in amps
'AMPTRM'
Current flow into series element at terminal
bus end in amps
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
Percent bridge real power loading
'RMPCT'
Percent of contributed vars
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 2
FACTS device 'NAME' not found; 'RVAL' un-
changed
IERR = 3
Invalid value of 'STRING'; 'RVAL' unchanged
IERR = 4
No base kV at bus; 'RVAL' returned = per unit
current
IERR = 5
For quantities which are solution results, the
FACTS is blocked or out-of-service; "V" of 0.0
returned.
11.80. FCDINT
This API routine is obsolete. It has been replaced by the API routine  fcdint_2 .
Use this API to return FACTS device integer quantities.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = fcdint(n, string)
Fortran command syntax:
CALL FCDINT(N, STRING, IVAL, IERR)
IPLAN command syntax:
CALL FCDINT(N, STRING, IVAL, IERR)
Where:
Integer N
FACTS device number (input).
Character STRING
String indicating the FACTS device quantity desired (input).
'SEND'
Sending end bus number
'TERM'
Terminal end bus number
'REMOTE'
Bus number of remote bus or zero for local
control
'OWNER'
Owner number
'MODE'
Control mode (negative for blocked during
solution)
'STATVT'
Terminal end voltage condition code returns:
0 Terminal end voltage not constrained. 1
Holding terminal end voltage high limit. -1
Holding terminal end voltage low limit
'STATVS'
Series voltage limit code returns. 0 Series
voltage not constrained. 1 Holding series volt-
age limit
'STATBR'
Bridge active power transfer limit code re-
turns. 0 Bridge real power transfer not con-
strained. 1 Holding bridge real power transfer
limit
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 2
FACTS device 'N' not found; 'IVAL' unchanged
IERR = 3
Invalid value of 'STRING'; 'IVAL' unchanged
11.81. FCDINT_2
This API is the second release of the API that returns FACTS device integer quantities.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, ival = fcdint_2(name, string)
Fortran command syntax:
CALL FCDINT_2(NAME, STRING, IVAL, IERR)
IPLAN command syntax:
CALL FCDINT_2(NAME, STRING, IVAL, IERR)
Where:
Character NAME
FACTS device name (input).
Character STRING
String indicating the FACTS device quantity desired (input).
'SEND'
Sending end bus number
'TERM'
Terminal end bus number
'REMOTE'
Bus number of regulated bus
'IREG'
Bus number of regulated bus
'NREG'
Node number of regulated node
'OWNER'
Owner number
'MODE'
Control mode (negative for blocked during
solution)
'STATVT'
Terminal end voltage condition code returns:
0 Terminal end voltage not constrained. 1
Holding terminal end voltage high limit. -1
Holding terminal end voltage low limit
'STATVS'
Series voltage limit code returns: 0 Series
voltage not constrained. 1 Holding series volt-
age limit
'STATBR'
Bridge active power transfer limit code re-
turns: 0 Bridge real power transfer not con-
strained. 1 Holding bridge real power transfer
limit
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 2
FACTS device 'NAME' not found; 'IVAL' un-
changed
IERR = 3
Invalid value of 'STRING'; 'IVAL' unchanged
11.82. FCDMIND
Use this API to return FACTS device model starting array indices and status.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, ival = fcdmind(name, string)
Fortran command syntax:
CALL FCDMIND(NAME, STRING, IVAL, IERR)
IPLAN command syntax:
CALL FCDMIND(NAME, STRING, IVAL, IERR)
Where:
Character NAME
FACTS device name (input).
Character STRING
String indicating the FACTS device model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect status of FACTS de-
vice. For a model to be called during simula-
tions the FACTS device must be in service the
model's bypassed flag must be not bypassed
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
FACTS device not in network but in model ta-
bles; 'IVAL' returned
IERR = 2
FACTS device not in network or in model ta-
bles; 'IVAL' unchanged
IERR = 4
No model in model tables; 'IVAL' unchanged
IERR = 5
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 6
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 9
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.83. FCDMNAM
Use this API to return FACTS device model name.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, cval = fcdmnam(name)
Fortran command syntax:
CALL FCDMNAM(NAME, CVAL, IERR)
IPLAN command syntax:
CALL FCDMNAM(NAME, CVAL, IERR)
Where:
Character NAME
FACTS device name (input).
Character*16 CVAL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
FACTS device not in network but in model ta-
bles; 'CVAL' returned
IERR = 2
FACTS device not in network or in model ta-
bles; 'CVAL' unchanged
IERR = 4
No model in model tables; 'CVAL' unchanged
11.84. FINDMODELPROGRAM
Look for a particular program name in the loaded dynamics model libraries and return the name of the li-
brary where it is found.
Note that if the program name is in more than one library only the first library found will be returned.
The libraries will be searched in the order that they were loaded.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr,libname = findmodelprogram(prgname,args)
Fortran command syntax:
CALL FINDMODELPROGRAM(PRGNAME,ARGS,LIBNAME,IERR)
Where:
Character*260 PRGNAME
(input).
Integer ARGS
number of arguments for the program. (input).
Character*260 LIBNAME
name of the library where the program was found. (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LIBNAME' returned
IERR = 1
Cannot load program
IERR = 3
Allocation failed
11.85. FXSBUS
Use this API to return the shunt bus and shunt id by shunt name.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, ibus, id = fxsbus(name)
Fortran command syntax:
CALL FXSBUS(NAME, IBUS, ID, IERR)
IPLAN command syntax:
CALL FXSBUS(NAME, IBUS, ID, IERR)
Where:
Character*40 NAME
String indicating the shunt name (input).
Integer IBUS
Bus number (output).
Character*2 ID
shunt identifier (output; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error; shunt bus and 'ID' returned
IERR = 1
Shunt not found
IERR = 2
Shunt name is empty
IERR = 3
Bus type code is not 1, 2 or 3; shunt bus and
'ID' returned
IERR = 4
Shunt out-of-service; shunt bus and 'ID' re-
turned
11.86. FXSDT1
Use this API to return the magnitude of a specified fixed bus shunt.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, rval = fxsdt1(ibus, id ,string)
Fortran command syntax:
CALL FXSDT1(IBUS, ID, STRING, RVAL, IERR)
IPLAN command syntax:
CALL FXSDT1(IBUS, ID, STRING, RVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Shunt identifier (input).
Character STRING
String indicating the units to be used (input).
'ACT'
Actual shunt. 'RVAL' returned in MVA
'O_ACT'
Actual shunt. 'RVAL' in units determined by
the power output option setting
'NOM'
Nominal shunt (at 1.0 pu voltage). 'RVAL' re-
turned in MVA
'O_NOM'
Nominal shunt (at 1.0 pu voltage). 'RVAL' in
units determined by the power output option
setting
'PQZERO'
Nominal zero sequence shunt (at 1.0 pu volt-
age). 'RVAL' returned in per unit
'PQZ'
Nominal zero sequence shunt (at 1.0 pu volt-
age). 'RVAL' returned in MVA
'O_PQZ'
Nominal zero sequence shunt (at 1.0 pu volt-
age). 'RVAL' returned in units determined by
the power output option setting
Real RVAL
Magnitude of the complex shunt in the units indicated by STRING
(output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Shunt not found; 'RVAL' unchanged
IERR = 3
Bus type code is not 1, 2 or 3; 'RVAL' returned
IERR = 4
Shunt out-of-service; 'RVAL' returned
IERR = 5
Invalid value of 'STRING'; 'RVAL' unchanged
IERR = 6
Sequence data not in case for 'STRING1' =
'PQZERO', 'PQZ' or 'O_PQZ'; 'RVAL' unchanged
11.87. FXSDT2
Use this API to return complex fixed bus shunt.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, cmpval = fxsdt2(ibus, id ,string)
Fortran command syntax:
CALL FXSDT2(IBUS, ID, STRING, CMPVAL, IERR)
IPLAN command syntax:
CALL FXSDT2(IBUS, ID, STRING, P, Q, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Shunt identifier (input).
Character STRING
String indicating the units to be used (input).
'ACT'
Actual shunt. 'CMPVAL' returned in MW Mvar
'O_ACT'
Actual shunt. 'CMPVAL' in units determined by
the power output option setting
'NOM'
Nominal shunt (at 1.0 pu voltage). 'CMPVAL'
returned in MW Mvar
'O_NOM'
Nominal shunt (at 1.0 pu voltage). 'CMPVAL'
in units determined by the power output op-
tion setting
'PQZERO'
Nominal zero sequence shunt (at 1.0 pu volt-
age). 'CMPVAL' returned in per unit
'PQZ'
Nominal zero sequence shunt (at 1.0 pu volt-
age). 'CMPVAL' returned in MW Mvar
'O_PQZ'
Nominal zero sequence shunt (at 1.0 pu volt-
age). 'CMPVAL' returned in units determined
by the power output option setting
Real P
Active power component of the complex shunt in the units indicated
by STRING (output).
Real Q
Reactive power component of the complex shunt in the units indicat-
ed by STRING (output).
Complex CMPVAL
Complex shunt in the units indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 2
Shunt not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 3
Bus type code is not 1, 2 or 3; 'P' and 'Q' or
'CMPVAL' returned
IERR = 4
Shunt out-of-service; 'P' and 'Q' or 'CMPVAL'
returned
IERR = 5
Invalid value of 'STRING'; 'P' and 'Q' or 'CMP-
VAL' unchanged
IERR = 6
Sequence data not in case for 'STRING1' =
'PQZERO', 'PQZ' or 'O_PQZ'; 'P' and 'Q' or 'CMP-
VAL' unchanged
11.88. FXSINT
Use this API to return integer quantities of the specified fixed bus shunt.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, ival = fxsint(ibus, id, string)
Fortran command syntax:
CALL FXSINT(IBUS, ID, STRING, IVAL, IERR)
IPLAN command syntax:
CALL FXSINT(IBUS, ID, STRING, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Shunt identifier (input).
Character STRING
String indicating the shunt quantity desired (input).
'STATION'
Bus IBUS substation number (returned as 0 if
bus IBUS is not in a substation)
'SECTION'
Bus IBUS bus section number (returned as 0 if
bus IBUS is not in a substation).
'NODE'
Number of the node to which the fixed shunt
is connected (returned as 0 if bus IBUS is not
in a substation)
'STATUS'
Shunt status; 1 (one) for in-service 0 (zero)
for out-of-service
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Shunt not found; 'IVAL' unchanged
IERR = 3
Bus type code is not 1, 2 or 3; 'IVAL' returned
IERR = 4
Shunt out-of-service; 'IVAL' returned
IERR = 5
Invalid value of 'STRING'; 'IVAL' unchanged
11.89. FXSNAME
Use this API to return name of the specified fixed bus shunt.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, string = fxsname(ibus, id)
Fortran command syntax:
CALL FXSNAME(IBUS, ID, STRING, IERR)
IPLAN command syntax:
CALL FXSNAME(IBUS, ID, STRING, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Shunt identifier (input).
Character*40 STRING
String indicating the load name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Shunt not found; 'IVAL' unchanged
IERR = 3
Bus type code is not 1, 2 or 3; 'IVAL' returned
IERR = 4
Shunt out-of-service; 'IVAL' returned
11.90. GENCNV
Use this API to return a flag indicating whether generators are converted.
This API routine was first introduced in release 28.0.0.
Python command syntax:
icode = gencnv()
Fortran command syntax:
CALL GENCNV(ICODE)
IPLAN command syntax:
CALL GENCNV(ICODE)
Where:
Integer ICODE
0 if generators are converted, otherwise 1 Stand-alone simulator re-
turns a 1 (output).
11.91. GENDAT
Use this API to return plant total power output.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = gendat(ibus)
Fortran command syntax:
CALL GENDAT(IBUS, CMPVAL, IERR)
IPLAN command syntax:
CALL GENDAT(IBUS, P, Q, IERR)
Where:
Integer IBUS
Bus number (input).
Real P
Real component of the complex generation (output).
Real Q
Reactive component of the complex generation (output).
Complex CMPVAL
Complex generation (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 2
Bus type code is not 2 or 3; 'P' and 'Q' or 'CMP-
VAL' returned
IERR = 3
No machines at bus; 'P' and 'Q' or 'CMPVAL'
unchanged
IERR = 4
No online machines; 'P' and 'Q' of 0.0 or 'CMP-
VAL' of (0.0,0.0) returned
11.92. GENDT1
Returns total plant power output in MVA.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = gendt1(ibus)
Fortran command syntax:
CALL GENDT1(IBUS, RVAL, IERR)
IPLAN command syntax:
CALL GENDT1(IBUS, RVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Real RVAL
Magnitude of total plant generation (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Bus type code is not 2 or 3; 'RVAL' returned
IERR = 3
No machines at bus; 'RVAL' unchanged
IERR = 4
No online machines; 'RVAL' of 0.0 returned
11.93. GENSECTDAT
Use this API routine to return a bus section's plant total power output.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, cmpval = gensectdat(ibus, sect)
Fortran command syntax:
CALL GENSECTDAT(IBUS, SECT, CMPVAL, IERR)
IPLAN command syntax:
CALL GENSECTDAT(IBUS, SECT, P, Q, IERR)
Where:
Integer IBUS
Bus number (input).
Integer SECT
Bus section number (input).
Real P
Real component of the complex generation (output).
Real Q
Reactive component of the complex generation (output).
Complex CMPVAL
Complex generation (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 2
Bus type code is not 2 or 3; 'P' and 'Q' or 'CMP-
VAL' returned
IERR = 3
No machines at bus; 'P' and 'Q' or 'CMPVAL'
unchanged
IERR = 4
No online machines; 'P' and 'Q' of 0.0 or 'CMP-
VAL' of (0.0,0.0) returned
IERR = 9
Bus section not found; 'CMPVAL' unchanged
11.94. GENSECTDT1
Use this API routine to return a bus section's total plant power output in MVA.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, rval = gensectdt1(ibus, sect)
Fortran command syntax:
CALL GENSECTDT1(IBUS, SECT, RVAL, IERR)
IPLAN command syntax:
CALL GENSECTDT1(IBUS, SECT, RVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Integer SECT
Bus section number (input).
Real RVAL
Magnitude of total plant generation (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Bus type code is not 2 or 3; 'RVAL' returned
IERR = 3
No machines at bus; 'RVAL' unchanged
IERR = 4
No online machines; 'RVAL' of 0.0 returned
IERR = 9
Bus section not found; 'RVAL' unchanged
11.95. GETHOMEPATH
Use this API to retrieve a user's HOMEPATH directory.
This API routine was first introduced in release 34.1.0.
Python command syntax:
sfile = gethomepath()
Fortran command syntax:
CALL GETHOMPTH(SFILE)
IPLAN command syntax:
CALL GETHOMEPATH(SFILE)
Where:
Character*260 SFILE
user's HOMEPATH directory (output).
11.96. GET_MSTATE
Use this API to return the MSTATE value. MSTATE is meaningful in MODEs one through four and indicates
the type of simulation being run by activities STRT/RUN, MSTR/MRUN, ESTR/ERUN, GSTR/GRUN or ASTR.
This API routine was first introduced in release 31.0.0.
Python command syntax:
n = get_mstate()
Fortran command syntax:
CALL GET_MSTATE(N)
IPLAN command syntax:
CALL GET_MSTATE(N)
Where:
Integer N
MSTATE value (output).
N = -1
No dynamics data is present.
N = 0
Standard state-space dynamic simulation via
activities STRT and RUN, or activity ASTR.
N = 1
Excitation system response ratio test via activ-
ities ESTR and ERUN. Models other than gen-
erator and excitation system models are not
called.
N = 2
Excitation system open circuit step response
test via activities ESTR and ERUN. Models oth-
er than generator and excitation system mod-
els are not called.
N = 3
Governor response test via activities GSTR and
GRUN. Models other than generator and tur-
bine governor models are not called.
N = 4
Extended term dynamic simulation via activi-
ties MSTR and MRUN.
N = 5
Dynamics data is present but no initialization
activity has been successfully executed.
11.97. GNECHR
Use this API routine to return character quantities of a specified GNE device.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, cval = gnechr(name, string)
Fortran command syntax:
CALL GNECHR(NAME, STRING, CVAL, IERR)
IPLAN command syntax:
CALL GNECHR(NAME, STRING, CVAL, IERR)
Where:
Character NAME
GNE device name (input).
Character STRING
String indicating the GNE device quantity desired (input).
'MODEL'
Name of the BOSL model used by this GNE
device
'CHARn'
nth two-character identifier required by this
model; n must be between 1 and the number
of character identifiers required by the model
to calculate its inputs
Character*16 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
GNE device not found; 'CVAL' unchanged
IERR = 2
Invalid value of 'STRING'; 'CVAL' unchanged
IERR = 3
For 'STRING' value 'CHARn', n is not valid for
this model; 'CVAL' unchanged
11.98. GNEDAT
Use this API routine to return real quantities of a specified GNE device.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, rval = gnedat(name, string)
Fortran command syntax:
CALL GNEDAT(NAME, STRING, RVAL, IERR)
IPLAN command syntax:
CALL GNEDAT(NAME, STRING, RVAL, IERR)
Where:
Character NAME
GNE device name (input).
Character STRING
String indicating the GNE device quantity desired (input).
'REALn'
nth real data item required by this model; n
must be between 1 and the number of real
data items used by the model
'Pn'
active power in MW flowing into the GNE de-
vice at terminal n; n must be between 1 and
the number of terminals used by the model
'Qn'
reactive power in MVAR flowing into the GNE
device at terminal n; n must be between 1
and the number of terminals used by the
model
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
GNE device not found; 'RVAL' unchanged
IERR = 2
Invalid value of 'STRING'; 'RVAL' unchanged
IERR = 3
For 'STRING' value 'REALn', n is not valid for
this model; 'RVAL' unchanged
11.99. GNEINT
Use this API routine to return integer quantities of a specified GNE device.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, ival = gneint(name, string)
Fortran command syntax:
CALL GNEINT(NAME, STRING, IVAL, IERR)
IPLAN command syntax:
CALL GNEINT(NAME, STRING, IVAL, IERR)
Where:
Character NAME
GNE device name (input).
Character STRING
String indicating the GNE device quantity desired (input).
'NTERM'
Number of terminals used by this model (1 or
2)
'BUS1'
Number of the first (or only) bus to which this
model is connected
'BUS2'
Number of the second bus to which this mod-
el is connected; 0 is returned for a 1 terminal
model
'STATUS'
Device status
'OWNER'
Owner to which the device is assigned
'NMETER'
Number of the non-metered end bus; used
for GNE devices with more than one terminal
'NREAL'
Number of floating point data items required
by this model
'NINTG'
Number of buses required by the model to
calculate its inputs
'NCHAR'
Number of number of two-character identi-
fiers required by the model to calculate its in-
puts
'INTGn'
nth bus number required by this model; n
must be between 1 and the number of buses
required by the model to calculate its inputs
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
GNE device not found; 'IVAL' unchanged
IERR = 2
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 3
For 'STRING' value 'INTGn', n is not valid for
this model; 'IVAL' unchanged
11.100. INDBUS
Use this API to return the induction machine bus and id by induction machine name.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, ibus, id = indbus(name)
Fortran command syntax:
CALL INDBUS(NAME, IBUS, ID, IERR)
Where:
Character*40 NAME
String indicating the induction machine name (input).
Integer IBUS
Bus number (output).
Character*2 ID
induction machine identifier (output; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error; induction machine bus and 'ID' re-
turned
IERR = 1
Induction machine not found
IERR = 2
Induction machine name is empty
IERR = 3
Bus type code is not 1, 2 or 3; induction ma-
chine bus and 'ID' returned
IERR = 4
induction machine out-of-service; induction
machine bus and 'ID' returned
11.101. INDDT1
Use this API routine to return real induction machine quantities.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, rval = inddt1(ibus, id, string)
Fortran command syntax:
CALL INDDT1(IBUS, ID, STRING, RVAL, IERR)
IPLAN command syntax:
CALL INDDT1(IBUS, ID, STRING, RVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Induction machine identifier (input).
Character STRING
String indicating the induction machine quantity desired (input).
'MBASE'
Machine power base
'RATEKV'
Machine rated voltage
'PSET'
Power setpoint (positive for a motor)
'RA'
Armature resistance
'XA'
Armature leakage reactance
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
Main saturation parameter
'SE1'
Main saturation parameter
'E2'
Main saturation parameter
'SE2'
Main saturation parameter
'IA1'
Leakage saturation parameter
'IA2'
Leakage saturation parameter
'XAMULT'
Leakage saturation parameter
'TRQA'
Load torque variation constant
'TRQB'
Load torque variation constant
'TRQD'
Load torque variation constant
'TRQE'
Load torque variation constant
'H'
Machine inertia constant
'IRATIO'
Ratio of locked rotor current to rated current
'ROVERX'
Ratio of Rpos to Xpos
'RZERO'
Machine zero sequence fault analysis resis-
tance
'XZERO'
Machine zero sequence fault analysis reac-
tance
'RGRND'
Machine zero sequence grounding resistance
'XGRND'
Machine zero sequence grounding reactance
'P'
Active power flowing from the bus to the ma-
chine in MW
'O_P'
Same as 'P' in units determined by the power
output option setting
'Q'
Reactive power flowing from the bus to the
machine in Mvar
'O_Q'
Same as 'Q' in units determined by the power
output option setting
'MVA'
Complex power flowing from the bus to the
machine in MVA
'O_MVA'
Same as 'MVA' in units determined by the
power output option setting
'SLIP'
Machine slip
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Induction machine not found; 'RVAL' un-
changed
IERR = 3
Bus type code is not 2 or 3; 'RVAL' returned
IERR = 4
Induction machine is out-of-service; 'RVAL' re-
turned
IERR = 5
Invalid value of 'STRING'; 'RVAL' unchanged
IERR = 6
Sequence data not in case (when STRING =
'IRATIO', 'ROVERX', 'RZERO', 'XZERO', 'RGRND'
or 'XGRND')
11.102. INDDT2
Use this API routine to return complex induction machine quantities.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, cmpval = inddt2(ibus, id, string)
Fortran command syntax:
CALL INDDT2(IBUS, ID, STRING, CMPVAL, IERR)
IPLAN command syntax:
CALL INDDT2(IBUS, ID, STRING, P, Q, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Induction machine identifier (input).
Character STRING
String indicating the induction machine quantity desired (input).
'ZA'
Armature impedance (Ra + j Xa)
'Z1'
First cage impedance (R1 + j X1)
'Z2'
Second cage impedance (R2 + j X2)
'ZZERO'
Machine zero sequence fault analysis imped-
ance
'ZGRND'
Machine zero sequence grounding imped-
ance
'PQ'
Actual power flowing from the bus to the ma-
chine in MW Mvar
'O_PQ'
Same as 'PQ' in units determined by the pow-
er output option setting
Real P
Real component of the complex value indicated by STRING
Real Q
Reactive component of the complex value indicated by STRING
Complex CMPVAL
Complex value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 2
Induction machine not found; 'P' and 'Q' or
'CMPVAL' unchanged
IERR = 3
Bus type code is not 2 or 3; 'P' and 'Q' or 'CMP-
VAL' returned
IERR = 4
Induction machine is out-of-service; 'P' and 'Q'
or 'CMPVAL' returned
IERR = 5
Invalid value of 'STRING'; 'P' and 'Q' or 'CMP-
VAL' unchanged
IERR = 6
Sequence data not in case (when STRING =
'ZZERO' or ZGRND')
11.103. INDINT
Use this API routine to return integer induction machine quantities.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, ival = indint(ibus, id, string)
Fortran command syntax:
CALL INDINT(IBUS, ID, STRING, IVAL, IERR)
IPLAN command syntax:
CALL INDINT(IBUS, ID, STRING, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Induction machine identifier (input).
Character STRING
String indicating the induction machine quantity desired (input).
'STATUS'
Machine status; 1 (one) for in-service 0 (zero)
for out-of-service
'SCODE'
Machine standard type; 1 for NEMA 2 for IEC)
'DCODE'
Machine design code; 0 for custom 1 through
5 for NEMA designs A through E
'AREA'
Area number of its area
'ZONE'
Zone number of its zone
'OWNER'
Owner number of its owner
'TCODE'
Type of mechanical torque variation; 1 for a
simple power law 2 for the WECC model)
'BCODE'
Base power code; 1 for mechanical power
(MW) output of the machine 2 for apparent
electrical power (MVA) drawn by the machine
'PCODE'
Scheduled power code; 1 for mechanical
power (MW) output of the machine 2 for
electrical active power (MW) drawn by the
machine
'CZG'
Grounding impedance data input/outout (I/O)
code (1 for per unit 2 for ohms)
'CGR'
Grounding code (0 for an ungrounded ma-
chine 1 for a grounded machine)
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Induction machine not found; 'IVAL' un-
changed
IERR = 3
Bus type code is not 2 or 3; 'IVAL' returned
IERR = 4
Induction machine is out-of-service, 'IVAL' re-
turned
IERR = 5
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 6
Sequence data not in case (when STRING =
'CZG' or 'CGR')
11.104. INI2DC
Initializes the two-terminal dc line fetching routine 'NXT2DC' for retrieving two-terminal dc lines in dc line
name alphabetical order.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr = ini2dc()
Fortran command syntax:
CALL INI2DC(IERR)
IPLAN command syntax:
CALL INI2DC(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error, 'NXT2DC' is properly initialized
IERR = 1
No two-terminal dc lines in case; 'NXT2DC'
may not be used
11.105. INIBRN
Initializes the branch fetching routine 'NXTBRN' or 'NXTBRN3' for returning branches connected to IBUS. For
multisection lines, 'NXTBRN' or 'NXTBRN3' returns the adjacent dummy bus as the to bus.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = inibrn(ibus, single)
Fortran command syntax:
CALL INIBRN(IBUS, SINGLE, IERR)
IPLAN command syntax:
CALL INIBRN(IBUS, SINGLE, IERR)
Where:
Integer IBUS
From bus number (input).
Integer SINGLE
If 1, 'NXTBRN' or 'NXTBRN3' will return only branches for which the
from bus ('IBUS') number (or bus name) is lower than the to bus (or
buses); if 2, then all branches connected to 'IBUS' are returned by
'NXTBRN' or 'NXTBRN3' (input).
Integer IERR
error code (output).
IERR = 0
No error; 'NXTBRN/NXTBRN3' is properly ini-
tialized
IERR = 1
Bus not found; 'NXTBRN/NXTBRN3' may not
be used
IERR = 2
Invalid 'SINGLE' value; 'NXTBRN/NXTBRN3'
may not be used
11.106. INIBRN_2
Initializes the branch fetching routine 'NXTBRN_2' or 'NXTBRN3_2' for returning branches connected to bus
sections described by IBUS and INODE. For multisection lines, 'NXTBRN_2' or 'NXTBRN3_2' returns the adja-
cent dummy bus as the to bus.
This API routine was first introduced in release 34.2.0.
Python command syntax:
ierr, isect = inibrn_2(ibus, inode, single)
Fortran command syntax:
CALL INIBRN_2(IBUS, INODE, SINGLE, ISECT, IERR)
IPLAN command syntax:
CALL INIBRN_2(IBUS, INODE, SINGLE, ISECT, IERR)
Where:
Integer IBUS
bus number (input).
Integer INODE
bus section node number (input).
Integer SINGLE
if 1, 'NXTBRN_2' or 'NXTBRN3_2' will return only branches for which
the from bus ('IBUS') number (or bus name) is lower than the to bus
(or buses); if 2, then all branches connected to 'IBUS' are returned by
'NXTBRN_2' or 'NXTBRN3_2' (input).
Integer ISECT
bus section number (output).
Integer IERR
error code (output).
IERR = 0
no error; 'NXTBRN_2/NXTBRN3_2' is properly
initialized
IERR = 1
invalid bus number; 'NXTBRN_2/NXTBRN3_3'
may not be used
IERR = 2
IBUS not found; 'NXTBRN_2/NXTBRN3_3' may
not be used
IERR = 3
invalid node number; 'NXTBRN_2/
NXTBRN3_2' may not be used
IERR = 4
IBUS is not in a substation; 'NXTBRN_2/
NXTBRN3_2' may not be used
IERR = 5
INODE is not in the substation; 'NXTBRN_2/
NXTBRN3_2' may not be used
IERR = 6
INODE is not associated with IBUS;
'NXTBRN_2/NXTBRN3_2' may not be used
IERR = 7
invalid 'SINGLE' value; 'NXTBRN_2/
NXTBRN3_2' may not be used
11.107. INIBRX
Initializes the branch fetching routine, 'NXTBRN' or 'NXTBRN3' for returning branches connected to IBUS.
For multisection lines, 'NXTBRN' or 'NXTBRN3' returns the other endpoint bus as the to bus.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = inibrx(ibus, single)
Fortran command syntax:
CALL INIBRX(IBUS, SINGLE, IERR)
IPLAN command syntax:
CALL INIBRX(IBUS, SINGLE, IERR)
Where:
Integer IBUS
From bus (input).
Integer SINGLE
If 1, 'NXTBRN' or 'NXTBRN3' will return only branches for which the
from bus ('IBUS') number (or bus name) is lower than the to bus (or
buses); if 2, then all branches connected to 'IBUS' are returned by
'NXTBRN' or 'NXTBRN3' (input).
Integer IERR
error code (output).
IERR = 0
No error, 'NXTBRN/NXTBRN3' properly initial-
ized
IERR = 1
Bus not found; 'NXTBRN/NXTBRN3' may not
be used
IERR = 2
Invalid 'SINGLE' value; 'NXTBRN/NXTBRN3'
may not be used
IERR = 3
'IBUS' is a multi-section line dummy bus;
'NXTBRN/NXTBRN3' may not be used
11.108. INIBRX_2
Initializes the branch fetching routine, 'NXTBRN_2' or 'NXTBRN3_2' for returning branches connected to
IBUS. For multisection lines, 'NXTBRN_2' or 'NXTBRN3_2' returns the other endpoint bus as the to bus.
This API routine was first introduced in release 34.2.0.
Python command syntax:
ierr, isect = inibrx_2(ibus, inode, single)
Fortran command syntax:
CALL INIBRX_2(IBUS, INODE, SINGLE, ISECT, IERR)
IPLAN command syntax:
CALL INIBRX_2(IBUS, INODE, SINGLE, ISECT, IERR)
Where:
Integer IBUS
bus number (input).
Integer INODE
bus section node number (input).
Integer SINGLE
if 1, 'NXTBRN_2' or 'NXTBRN3_2' will return only branches for which
the from bus ('IBUS') number (or bus name) is lower than the to bus
(or buses); if 2, then all branches connected to 'IBUS' are returned by
'NXTBRN_2' or 'NXTBRN3_2' (input).
Integer ISECT
bus section number (output).
Integer IERR
error code (output).
IERR = 0
no error; 'NXTBRN_2/NXTBRN3_2' is properly
initialized
IERR = 1
invalid bus number; 'NXTBRN_2/NXTBRN3_3'
may not be used
IERR = 2
IBUS not found; 'NXTBRN_2/NXTBRN3_3' may
not be used
IERR = 3
invalid node number; 'NXTBRN_2/
NXTBRN3_2' may not be used
IERR = 4
IBUS is not in a substation; 'NXTBRN_2/
NXTBRN3_2' may not be used
IERR = 5
INODE is not in the substation; 'NXTBRN_2/
NXTBRN3_2' may not be used
IERR = 6
INODE is not associated with IBUS;
'NXTBRN_2/NXTBRN3_2' may not be used
IERR = 7
invalid 'SINGLE' value; 'NXTBRN_2/
NXTBRN3_2' may not be used
IERR = 8
IBUS is a multi-section line dummy bus;
'NXTBRN_2/NXTBRN3_2' may not be used
11.109. INIBUS
Initializes the bus fetching routine 'NXTBUS' for retrieving buses in ascending numerical order. Dummy bus-
es for multisection lines are included. Hidden star point buses of three-winding transformers are excluded.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = inibus(ibus)
Fortran command syntax:
CALL INIBUS(IBUS, IERR)
IPLAN command syntax:
CALL INIBUS(IBUS, IERR)
Where:
Integer IBUS
starting bus number, 0 for first bus in ordered list (input).
Integer IERR
error code (output).
IERR = 0
no error; 'NXTBUS' is properly initialized
IERR = 1
bus not found; 'NXTBUS' may not be used
11.110. INIBUS_2
Initializes the bus fetching routine 'NXTBUS_2' for retrieving buses in ascending numerical order. Hidden
star point buses of three-winding transformers are excluded.
This API routine was first introduced in release 34.2.0.
Python command syntax:
ierr = inibus_2(ibus,msl,topo)
Fortran command syntax:
CALL INIBUS_2(IBUS, MSL, TOPO, IERR)
IPLAN command syntax:
CALL INIBUS_2(IBUS, MSL, TOPO, IERR)
Where:
Integer IBUS
starting bus number, 0 for first bus in ordered list (input).
Integer MSL
multi-section line interior bus code (input).
MSL = 0
exclude
MSL = 1
include
Integer TOPO
topological bus code (input).
TOPO = 0
exclude (i.e., for a bus with multiple sections,
only one bus section is included)
TOPO = 1
include (i.e., for a bus with multiple sections,
all bus sections are included)
Integer IERR
error code (output).
IERR = 0
no error; 'NXTBUS_2' is properly initialized
IERR = 1
bus not found; 'NXTBUS_2' may not be used
IERR = 2
invalid MSL value; 'NXTBUS_2' may not be
used
IERR = 3
invalid TOPO value; 'NXTBUS_2' may not be
used
11.111. INIBUX
Initializes the bus fetching routine 'NXTBUS' for retrieving buses in ascending numerical order. Dummy bus-
es of multisection lines are excluded. Hidden star point buses of three-winding transformers are excluded.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = inibux(ibus)
Fortran command syntax:
CALL INIBUX(IBUS, IERR)
IPLAN command syntax:
CALL INIBUX(IBUS, IERR)
Where:
Integer IBUS
Starting bus number, 0 for first bus in ordered list (input).
Integer IERR
error code (output).
IERR = 0
No error, 'NXTBUS' properly initialized
IERR = 1
Bus not found; 'NXTBUS' may not be used
11.112. INIFAX
Initializes the FACTS device fetching routine 'NXTFAX' for retrieving FACTS devices in FACTS device name al-
phabetical order.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr = inifax()
Fortran command syntax:
CALL INIFAX(IERR)
IPLAN command syntax:
CALL INIFAX(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error, 'NXTFAX' is properly initialized
IERR = 1
No FACTS devices in case; 'NXTFAX' may not
be used
11.113. INIFXS
Initializes the fixed bus shunt fetching routine 'NXTFXS' for returning fixed shunts attached to bus IBUS.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr = inifxs(ibus)
Fortran command syntax:
CALL INIFXS(IBUS, IERR)
IPLAN command syntax:
CALL INIFXS(IBUS, IERR)
Where:
Integer IBUS
Bus number (input).
Integer IERR
error code (output).
IERR = 0
No error; 'NXTFXS' is properly initialized
IERR = 1
Bus not found; 'NXTFXS' may not be used
IERR = 2
Bus has no fixed shunts; 'NXTFXS' may not be
used
11.114. INIIND
Initializes induction machine fetching routine 'NXTIND' for returning induction machines attached to IBUS.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr = iniind(ibus)
Fortran command syntax:
CALL INIIND(IBUS, IERR)
IPLAN command syntax:
CALL INIIND(IBUS, IERR)
Where:
Integer IBUS
Bus number (input).
Integer IERR
error code (output).
IERR = 0
No error; 'NXTIND' is properly initialized
IERR = 1
Bus not found; 'NXTIND' may not be used
IERR = 2
Bus has no induction machines connected to
it; 'NXTIND' may not be used
11.115. INILOD
Initializes load fetching routine 'NXTLOD' for returning loads attached to IBUS.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = inilod(ibus)
Fortran command syntax:
CALL INILOD(IBUS, IERR)
IPLAN command syntax:
CALL INILOD(IBUS, IERR)
Where:
Integer IBUS
Bus number (input).
Integer IERR
error code (output).
IERR = 0
No error; 'NXTLOD' is properly initialized
IERR = 1
Bus not found; 'NXTLOD' may not be used
IERR = 2
Bus has no load entries; 'NXTLOD' may not be
used
11.116. INIMAC
Initializes machine fetching routine 'NXTMAC' for returning machines attached to IBUS.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = inimac(ibus)
Fortran command syntax:
CALL INIMAC(IBUS, IERR)
IPLAN command syntax:
CALL INIMAC(IBUS, IERR)
Where:
Integer IBUS
Bus number (input).
Integer IERR
error code (output).
IERR = 0
No error; 'NXTMAC' is properly initialized
IERR = 1
Bus not found; 'NXTMAC' may not be used
IERR = 2
Bus not a generator bus; 'NXTMAC' may not
be used
11.117. INIMDC
Initializes the multi-terminal dc line fetching routine 'NXTMDC' for retrieving multi-terminal dc lines in dc
line name alphabetical order.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr = inimdc()
Fortran command syntax:
CALL INIMDC(IERR)
IPLAN command syntax:
CALL INIMDC(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error, 'NXTMDC' is properly initialized
IERR = 1
No multi-terminal dc lines in case; 'NXTMDC'
may not be used
11.118. INIMSL
Initializes the multi-section line member fetching routine 'NXTMSL' for retrieving lines that are sections of
the specified multi-section line from IBUS to JBUS.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = inimsl(ibus, jbus, ickt)
Fortran command syntax:
CALL INIMSL(IBUS, JBUS, ICKT, IERR)
IPLAN command syntax:
CALL INIMSL(IBUS, JBUS, ICKT, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character*2 ICKT
Multi-section line identifier (must begin with &) (input).
Integer IERR
error code (output).
IERR = 0
No error; NXTMSL properly initialized
IERR = 1
Bus not found; NXTMSL may not be used
IERR = 2
& not the first character of 'ICKT'; NXTMSL
may not be used
IERR = 3
Multi-section line not found; NXTMSL may
not be used
11.119. ININAM
Initializes the bus fetching routine 'NXTBUS' for retrieving buses in ascending alphabetical order. Dummy
buses for multisection lines are included. Hidden star point buses of three winding transformers are ex-
cluded.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = ininam(string)
Fortran command syntax:
CALL ININAM(STRING, IERR)
IPLAN command syntax:
CALL ININAM(STRING, IERR)
Where:
Character STRING
Extended bus name, blank for first bus in ordered list (input).
Integer IERR
error code (output).
IERR = 0
No error, 'NXTBUS' is properly initialized
IERR = 1
Bus not found; 'NXTBUS' may not be used
11.120. ININAM_2
Initializes the bus fetching routine 'NXTBUS_2' for retrieving buses in ascending alphabetical order. Hidden
star point buses of three winding transformers are excluded.
This API routine was first introduced in release 34.2.0.
Python command syntax:
ierr = ininam_2(string, msl, topo)
Fortran command syntax:
CALL ININAM_2(STRING, MSL, TOPO, IERR)
IPLAN command syntax:
CALL ININAM_2(STRING, MSL, TOPO, IERR)
Where:
Character STRING
extended bus name, blank for first bus in ordered list (input).
Integer MSL
multi-section line interior bus code (input).
MSL = 0
exclude
MSL = 1
include
Integer TOPO
topological bus code (input).
TOPO = 0
exclude (i.e., for a bus with multiple sections,
only one bus section is included)
TOPO = 1
include (i.e., for a bus with multiple sections,
all bus sections are included)
Integer IERR
error code (output).
IERR = 0
no error; 'NXTBUS_2' is properly initialized
IERR = 1
bus not found; 'NXTBUS_2' may not be used
IERR = 2
invalid MSL value; 'NXTBUS_2' may not be
used
IERR = 3
invalid TOPO value; 'NXTBUS_2' may not be
used
11.121. ININAX
Initializes the bus fetching routine 'NXTBUS' for retrieving buses in ascending alphabetical order. Dummy
buses of multisection lines are excluded. Hidden star point buses of three winding transformers are exclud-
ed.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = ininax(string)
Fortran command syntax:
CALL ININAX(STRING, IERR)
IPLAN command syntax:
CALL ININAX(STRING, IERR)
Where:
Character STRING
Extended bus name, blank for first bus in ordered list (input).
Integer IERR
error code (output).
IERR = 0
No error, 'NXTBUS' properly initialized
IERR = 1
Bus not found; 'NXTBUS' may not be used
11.122. INISTABUSSECT
Use this API routine to initialize the bus section fetching routine 'NXTSTABUSSECT' for retrieving the bus
sections in a substation.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr = inistabussect(ista)
Fortran command syntax:
CALL INISTABUSSECT(ISTA, IERR)
IPLAN command syntax:
CALL INISTABUSSECT(ISTA, IERR)
Note:
Initialize the bus section fetching routine 'NXTSTABUSSECT'.
Where:
Integer ISTA
substation number (input).
Integer IERR
error code (output).
IERR = 0
no error; 'NXTSTABUSSECT' is properly initial-
ized
IERR = 1
substation not found; ' NXTSTABUSSECT' may
not be used
11.123. INISTANODE
Use this API routine to initialize the node fetching routine 'NXTSTANODE' for retrieving the nodes in a sub-
station.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr = inistanode(ista)
Fortran command syntax:
CALL INISTANODE(ISTA, IERR)
IPLAN command syntax:
CALL INISTANODE(ISTA, IERR)
Note:
Initialize the node fetching routine 'NXTSTANODE'.
Where:
Integer ISTA
substation number (input).
Integer IERR
error code (output).
IERR = 0
no error; 'NXTSTANODE' is properly initialized
IERR = 1
substation not found; ' NXTSTANODE' may not
be used
11.124. INISTASWDEV
Use this API routine to initialize the switching device fetching routine 'NXTSTASWDEV' for retrieving the
switching devices in a substation.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr = inistaswdev(ista)
Fortran command syntax:
CALL INISTASWDEV(ISTA, IERR)
IPLAN command syntax:
CALL INISTASWDEV(ISTA, IERR)
Where:
Integer ISTA
Substation number (input).
Integer IERR
error code (output).
IERR = 0
no error; 'NXTSTASWDEV' is properly initial-
ized
IERR = 1
substation not found; ' NXTSTASWDEV' may
not be used
11.125. INISWS
Initializes the switched shunt fetching routine 'NXTSWS' for returning switched shunts attached to bus
IBUS.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr = inisws(ibus)
Fortran command syntax:
CALL INISWS(IBUS, IERR)
IPLAN command syntax:
CALL INISWS(IBUS, IERR)
Where:
Integer IBUS
Bus number (input).
Integer IERR
error code (output).
IERR = 0
No error; 'NXTSWS' is properly initialized
IERR = 1
Bus not found; 'NXTSWS' may not be used
IERR = 2
Bus has no switched shunts; 'NXTSWS' may
not be used
11.126. INITIE
Initializes the tie branch fetching routine 'NXTTIE' or 'NXTTIE3' for returning tie branches from area IAR. For
multisection lines connected to a from area bus, the adjacent dummy bus is treated as the to bus. Dummy
buses for multisection lines are included.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = initie(iar)
Fortran command syntax:
CALL INITIE(IAR, IERR)
IPLAN command syntax:
CALL INITIE(IAR, IERR)
Where:
Integer IAR
From area number (input).
Integer IERR
error code (output).
IERR = 0
No error, 'NXTTIE' or 'NXTTIE3' is properly ini-
tialized
IERR = 1
Area number <= 0 or > largest allowable area
number; 'NXTTIE' or 'NXTTIE3' may not be
used
IERR = 2
No buses in area 'IAR'; 'NXTTIE' or 'NXTTIE3'
may not be used
11.127. INITIX
Initializes the tie branch fetching routine 'NXTTIE' or 'NXTTIE3' for returning tie branches from area IAR. For
multisection lines connected to a from area bus, the other endpoint bus is treated as the to bus. Dummy
buses of multisection lines are excluded.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = initix(iar)
Fortran command syntax:
CALL INITIX(IAR, IERR)
IPLAN command syntax:
CALL INITIX(IAR, IERR)
Where:
Integer IAR
From area number (input).
Integer IERR
error code (output).
IERR = 0
No error, 'NXTTIE' or 'NXTTIE3' is properly ini-
tialized
IERR = 1
Area number <= 0 or > largest allowable area
number; 'NXTTIE' or 'NXTTIE3' may not be
used
IERR = 2
No buses in area 'IAR'; 'NXTTIE' or 'NXTTIE3'
may not be used
11.128. INIVSC
Initializes the VSC dc line fetching routine 'NXTVSC' for retrieving VSC dc lines in dc line name alphabetical
order.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr = inivsc()
Fortran command syntax:
CALL INIVSC(IERR)
IPLAN command syntax:
CALL INIVSC(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error, 'NXTVSC' is properly initialized
IERR = 1
No VSC dc lines in case; 'NXTVSC' may not be
used
11.129. INTFLOW
Use this API to return interface flow for the specified interface.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, cmpval = intflow(name)
Fortran command syntax:
CALL INTFLOW(NAME, CMPVAL, IERR)
Where:
Character*40 NAME
String indicating the interface name (input).
Complex CMPVAL
Complex value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CMPVAL' returned
IERR = 1
Invalid interface;
IERR = 2
Interface not found;
IERR = -1
data error, warning and information mes-
sages; one or more of: - Interface name is too
long
11.130. ISLAND
Trips in-service branches connected to Type 4 (or greater) buses, and disconnects islands not containing a
swing bus.
Note: Calling ISLAND with generators converted will disconnect all buses.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = island()
Fortran command syntax:
CALL ISLAND(IERR)
IPLAN command syntax:
CALL ISLAND(IERR)
Note:
Calling ISLAND with generators converted will disconnect all buses.
Where:
Integer IERR
error code (output).
IERR = 0
No errors.
IERR = -1
No in-service buses remaining.
IERR > 0
Number of islands tripped.
11.131. ITERAT
Use this API to return the number of iterations used in the last solution attempt.
This API routine was first introduced in release 30.1.0.
Python command syntax:
ival = iterat()
Fortran command syntax:
CALL ITERAT(IVAL)
IPLAN command syntax:
CALL ITERAT(IVAL)
Where:
Integer IVAL
Number of iterations used in the last solution attempt (output).
11.132. LMODIND
Returns load-related model starting array indices and status.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = lmodind(ibus, id ,string1, string2)
Fortran command syntax:
CALL LMODIND(IBUS, ID, STRING1, STRING2, IVAL, IERR)
IPLAN command syntax:
CALL LMODIND(IBUS, ID, STRING1, STRING2, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Load identifier (input).
Character STRING1
String indicating the type of load model desired (input).
'CHARAC'
Load characteristic model
'RELAY'
Load relay model
Character STRING2
String indicating the load model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'RESICON'
Starting reserved ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'NRESICON'
Number of reserved ICON values used by the
model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect load status. For a
model to be called during simulations the
load must be in-service bus type code must
be 1 or 2 and the model's bypassed flag must
be not bypassed
Integer IVAL
Load model array index or status (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Load not in network but in model tables;
'IVAL' returned
IERR = 2
Load not in network or in model tables; 'IVAL'
unchanged
IERR = 3
Invalid value of 'STRING1'; 'IVAL' unchanged
IERR = 4
No model of type 'STRING1' for this load;
'IVAL' unchanged
IERR = 5
Invalid value of 'STRING2'; 'IVAL' unchanged
IERR = 6
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 9
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.133. LMODNAM
Returns load-related model name.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cval = lmodnam(ibus, id ,string)
Fortran command syntax:
CALL LMODNAM(IBUS, ID, STRING, CVAL, IERR)
IPLAN command syntax:
CALL LMODNAM(IBUS, ID, STRING, CVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Load identifier (input).
Character STRING
String indicating the type of load model desired (input).
'CHARAC'
Load characteristic model
'RELAY'
Load relay model
Character*16 CVAL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Load not in network but in model tables;
'CVAL' returned
IERR = 2
Load not in network or in model tables; 'CVAL'
unchanged
IERR = 3
Invalid value of 'STRING'; 'CVAL' unchanged
IERR = 4
No model of type 'STRING' for this load; 'CVAL'
unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'CVAL' unchanged
11.134. LODBUS
Use this API to return the load bus and load id by load name.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, ibus, id = lodbus(name)
Fortran command syntax:
CALL LODBUS(NAME, IBUS, ID, IERR)
IPLAN command syntax:
CALL LODBUS(NAME, IBUS, ID, IERR)
Where:
Character*40 NAME
String indicating the load name (input).
Integer IBUS
Bus number (output).
Character*2 ID
Load identifier (output; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error; load bus and 'ID' returned
IERR = 1
Load not found
IERR = 2
Load name is empty
IERR = 3
Bus type code is not 1, 2 or 3; load bus and
'ID' returned
IERR = 4
Load out-of-service; load bus and 'ID' returned
11.135. LODCNV
This obsolete API always returns a 0.
This API routine was first introduced in release 28.0.0.
Python command syntax:
icode = lodcnv()
Fortran command syntax:
CALL LODCNV(ICODE)
IPLAN command syntax:
CALL LODCNV(ICODE)
Where:
Integer ICODE
Returns a 0 (output).
11.136. LODDT1
Returns load quantities in MVA.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = loddt1(ibus, id ,string1, string2)
Fortran command syntax:
CALL LODDT1(IBUS, ID, STRING1, STRING2, RVAL, IERR)
IPLAN command syntax:
CALL LODDT1(IBUS, ID, STRING1, STRING2, RVAL, IERR)
Note:
When STRNG1 is one of the following: 'MVA', 'IL', 'YL', 'TOTAL', the values returned are the net load values
(i.e., value includes load plus contribution from any in-service distributed generation on the load feeder at
that bus)
Where:
Integer IBUS
bus number (input).
Character ID
load identifier (input).
Character STRING1
string indicating the load characteristic desired (input).
'MVA'
constant MVA load
'IL'
constant current load
'YL'
constant admittance load
'TOTAL'
total load
'YNEG'
exceptional nominal negative sequence load
'YZERO'
exceptional nominal zero sequence load
Character STRING2
string indicating the units to be used (input).
'ACT'
actual load (nominal load for STRING1 =
'YNEG' or 'YZERO'). 'P' 'Q' returned in MW Mvar
'O_ACT'
actual load (nominal load for STRING1 =
'YNEG' or 'YZERO'). 'P' 'Q' in units determined
by the power output option setting
'NOM'
nominal load (at 1.0 pu voltage). 'RVAL' re-
turned in MVA
'O_NOM'
nominal load (at 1.0 pu voltage). 'RVAL' in
units determined by the power output option
setting
Real RVAL
magnitude of the complex value indicated by STRING1 in the units in-
dicated by STRING2 (output).
Integer IERR
error code (output).
IERR = 0
no error; 'RVAL' returned
IERR = 1
Bbus not found; 'RVAL' unchanged
IERR = 2
Load not found; 'RVAL' unchanged
IERR = 3
Bbus type code is not 1, 2 or 3; 'RVAL' re-
turned
IERR = 4
Lload out-of-service; 'RVAL' returned
IERR = 5
Iinvalid value of 'STRING1' or 'STRING2'; 'RVAL'
unchanged
IERR = 6
Ssequence data not in case for 'STRING1' =
'YNEG' or 'YZERO'; 'RVAL' unchanged
11.137. LODDT2
Use this API to return complex load quantities.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = loddt2(ibus, id ,string1, string2)
Fortran command syntax:
CALL LODDT2(IBUS, ID, STRING1, STRING2, CMPVAL, IERR)
IPLAN command syntax:
CALL LODDT2(IBUS, ID, STRING1, STRING2, P, Q, IERR)
Note:
When STRNG1 is one of the following: 'MVA', 'IL', 'YL', 'TOTAL', the values returned are the net load values
(i.e., value includes load plus the contribution from any in-service distributed generation on the load feeder
at that bus)
Where:
Integer IBUS
bus number (input).
Character ID
load identifier (input).
Character STRING1
string indicating the load characteristic desired (input).
'MVA'
constant MVA load
'IL'
constant current load
'YL'
constant admittance load
'TOTAL'
total load
'YNEG'
exceptional nominal negative sequence load
'YZERO'
exceptional nominal zero sequence load
Character STRING2
String indicating the units to be used (input).
'ACT'
actual load (nominal load for STRING1 =
'YNEG' or 'YZERO'). 'P' 'Q' returned in MW Mvar
'O_ACT'
actual load (nominal load for STRING1 =
'YNEG' or 'YZERO'). 'P' 'Q' in units determined
by the power output option setting
'NOM'
nominal load (at 1.0 pu voltage). 'P' 'Q' re-
turned in MW Mvar
'O_NOM'
nominal load (at 1.0 pu voltage). 'P' 'Q' in
units determined by the power output option
setting
Real P
real component of complex value indicated by STRING1 in the units
indicated by STRING2
Real Q
reactive component of complex value indicated by STRING1 in the
units indicated by STRING2
Complex CMPVAL
complex value indicated by STRING1 in the units indicated by
STRING2 (output).
Integer IERR
error code (output).
IERR = 0
no error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 2
load not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 3
bus type code is not 1, 2 or 3; 'P' and 'Q' or
'CMPVAL' returned
IERR = 4
load out-of-service; 'P' and 'Q' or 'CMPVAL' re-
turned
IERR = 5
invalid value of 'STRING1' or 'STRING2'; 'P' and
'Q' or 'CMPVAL' unchanged
IERR = 6
sequence data not in case for 'STRING1' =
'YNEG' or 'YZERO'; 'CMPVAL' unchanged
11.138. LODIND
Use this API to return the load array index.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = lodind(ibus, id)
Fortran command syntax:
CALL LODIND(IBUS, ID, IVAL, IERR)
IPLAN command syntax:
CALL LODIND(IBUS, ID, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
Load identifier (input).
Integer IVAL
Load array index (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Load not found; 'IVAL' unchanged
11.139. LODINT
Use this API to return integer load quantities.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = lodint(ibus, id, string)
Fortran command syntax:
CALL LODINT(IBUS, ID, STRING, IVAL, IERR)
IPLAN command syntax:
CALL LODINT(IBUS, ID, STRING, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Load identifier (input).
Character STRING
String indicating the load quantity desired (input).
'STATION'
Bus IBUS substation number (returned as 0 if
bus IBUS is not in a substation)
'SECTION'
Bus IBUS bus section number (returned as 0 if
bus IBUS is not in a substation)
'NODE'
Node number (0 if bus IBUS is not in a substa-
tion)
'STATUS'
Load status; 1 (one) for in-service else 0 (ze-
ro)
'AREA'
Load area number
'ZONE'
Load zone number
'OWNER'
Load owner number
'SCALE'
Scalable load flag
'CGR'
Load grounding code (0 for ungrounded 1 for
grounded)
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Load not found; 'IVAL' unchanged
IERR = 3
Bus type code is not 1, 2 or 3; 'IVAL' returned
IERR = 4
Load out-of-service; 'IVAL' returned
IERR = 5
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 6
Sequence data not in case for 'STRING1' =
'CGR'; 'IVAL' unchanged
11.140. LODNAME
Use this API to return the load name character string.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, string = lodname(ibus, id)
Fortran command syntax:
CALL LODNAME(IBUS, ID, STRING, IERR)
IPLAN command syntax:
CALL LODNAME(IBUS, ID, STRING, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
Load identifier (input; no default allowed).
Character*40 STRING
String indicating the load name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'STRING' returned
IERR = 1
Bus not found; 'STRING' unchanged
IERR = 2
Load not found; 'STRING' unchanged
IERR = 3
Bus type code is not 1, 2 or 3; 'STRING' re-
turned
IERR = 4
Load out-of-service; 'STRING' returned
11.141. LODTYPE
Use this API to return the load type character string.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, string = lodtype(ibus, id)
Fortran command syntax:
CALL LODTYPE(IBUS, ID, STRING, IERR)
IPLAN command syntax:
CALL LODTYPE(IBUS, ID, STRING, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
Load identifier (input; no default allowed).
Character*12 STRING
String indicating the load type (output).
Integer IERR
error code (output).
IERR = 0
No error; 'STRING' returned
IERR = 1
Bus not found; 'STRING' unchanged
IERR = 2
Load not found; 'STRING' unchanged
IERR = 3
Bus type code is not 1, 2 or 3; 'STRING' re-
turned
IERR = 4
Load out-of-service; 'STRING' returned
11.142. MACBUS
Use this API to return the machine bus and machine id by load name.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, ibus, id = macbus(name)
Fortran command syntax:
CALL MACBUS(NAME, IBUS, ID, IERR)
IPLAN command syntax:
CALL MACBUS(NAME, IBUS, ID, IERR)
Where:
Character*40 NAME
String indicating the machine name (input).
Integer IBUS
Bus number (output).
Character*2 ID
machine identifier (output; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error; machine bus and 'ID' returned
IERR = 1
Machine not found
IERR = 2
Machine name is empty
IERR = 3
Bus type code is not 2 or 3; machine bus and
'ID' returned
IERR = 4
Machine out-of-service; machine bus and 'ID'
returned
11.143. MACCHR
Use this API to return character machine quantities.
This API routine was first introduced in release 35.2.0.
Python command syntax:
ierr, cval = macchr(ibus, id, string)
Fortran command syntax:
CALL MACCHR(IBUS, ID, STRING, CVAL, IERR)
IPLAN command syntax:
CALL MACCHR(IBUS, ID, STRING, CVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Machine identifier (input).
Character STRING
String indicating the machine quantity desired (input).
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
character*40 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Bus not found; 'CVAL' unchanged
IERR = 2
Machine not found; 'CVAL' unchanged
IERR = 3
Bus type code is not 2 or 3; 'CVAL' returned
IERR = 4
Machine off-line, 'CVAL' returned
IERR = 5
Invalid value of 'STRING'; 'CVAL' unchanged
IERR = 6
Sequence data not in case; 'CVAL' unchanged
IERR = 7
No non-conventional source data for this ma-
chine; 'CVAL' unchanged
11.144. MACDAT
Use this API to return real machine quantities.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = macdat(ibus, id, string)
Fortran command syntax:
CALL MACDAT(IBUS, ID, STRING, RVAL, IERR)
IPLAN command syntax:
CALL MACDAT(IBUS, ID, STRING, RVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Machine identifier (input).
Character STRING
String indicating the machine quantity desired (input).
'QMAX'
Maximum generator reactive output in Mvar
'O_QMAX'
Same as 'QMAX' in units determined by the
power output option setting
'QMIN'
Minimum generator reactive output in Mvar
'O_QMIN'
Same as 'QMIN' in units determined by the
power output option setting
'PMAX'
Maximum generator active output in MW
'O_PMAX'
Same as 'PMAX' in units determined by the
power output option setting
'PMIN'
Minimum generator real active in MW
'O_PMIN'
Same as 'PMIN' in units determined by the
power output option setting
'MBASE'
Total MVA base
'MVA'
Machine loading in MVA
'O_MVA'
Same as 'MVA' in units determined by the
power output option setting
'P'
Machine loading in MW
'O_P'
Same as 'P' in units determined by the power
output option setting
'Q'
Machine loading in Mvar
'O_Q'
Same as 'Q' in units determined by the power
output option setting
'PERCENT'
MVA loading of the machines as a percentage
of machine base
'GENTAP'
Step-up transformer off-nominal turns ratio
'VSCHED'
Regulated voltage setpoint
'WPF'
'WPF Power factor used in setting reactive
power limits for this wind machine when
WMOD is 2 or 3
'FRACT1'
Fraction of total ownership assigned to the
first owner
'FRACT2'
Fraction of total ownership assigned to the
second owner
'FRACT3'
Fraction of total ownership assigned to the
third owner
'FRACT4'
Fraction of total ownership assigned to the
fourth owner
'RMPCT'
Percentage of total MVAR required to regulate
remote bus voltage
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
'IFMAX'
Non-conventional source per unit maximum
total fault current magnitude
'DBVMIN'
Non-conventional source per unit dead-band
minimum voltage
'DBVMAX'
Non-conventional source per unit dead-band
maximum voltage
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Machine not found; 'RVAL' unchanged
IERR = 3
Bus type code is not 2 or 3; 'RVAL' returned
IERR = 4
Machine off-line; 'RVAL' returned
IERR = 5
Invalid value of 'STRING'; 'RVAL' unchanged
IERR = 6
For STRING = 'FRACTn', n > number of own-
ers; 'RVAL' unchanged
IERR = 7
For STRING = 'WPF', this machine is not a
wind machine; 'RVAL' of 1.0 returned
IERR = 8
Sequence data not in case for STRING =
'RPOS', 'XSUBTR', 'XTRANS', 'XSYNCH', 'IFMAX',
'DBVMIN' or 'DBVMAX'; 'RVAL' unchanged
IERR = 9
No non-conventional source data for this
maxhine for STRING = 'IFMAX', 'DBVMIN' or
'DBVMAX'; 'RVAL' unchanged
11.145. MACDT2
Use this API to return complex machine quantities.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = macdt2(ibus, id, string)
Fortran command syntax:
CALL MACDT2(IBUS, ID, STRING, CMPVAL, IERR)
IPLAN command syntax:
CALL MACDT2(IBUS, ID, STRING, P, Q, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Machine identifier (input).
Character STRING
String indicating the machine quantity desired (input).
'PQ'
Actual generator power output in MW/Mvar
'O_PQ'
Same as 'PQ' in units determined by the pow-
er output option setting
'ZSORCE'
Machine impedance
'XTRAN'
Step-up transformer impedance
'ZPOS'
Positive sequence fault analysis machine im-
pedance (Rpos + j X)
'ZNEG'
Negative sequence machine impedance
'ZZERO'
Zero sequence machine impedance
'ZGRND'
Zero sequence grounding impedance in per
unit or ohms according to the machine's
grounding impedance data input/output code
'ZGRNDPU'
Zero sequence grounding impedance in per
unit
Real P
Real component of the complex value indicated by STRING (output).
Real Q
Reactive component of the complex value indicated by STRING (out-
put).
Complex CMPVAL
Complex value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 2
Machine not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 3
Bus type code is not 2 or 3; 'P' and 'Q' or 'CMP-
VAL' returned
IERR = 4
Machine off-line; 'P' and 'Q' or 'CMPVAL' re-
turned
IERR = 5
Invalid value of 'STRING'; 'P' and 'Q' or 'CMP-
VAL' unchanged
IERR = 6
Sequence data not in case for STRING =
'ZPOS', 'ZNEG', or 'ZZERO', 'ZGRND', or
'ZGRNDPU'; 'P' and 'Q' or 'CMPVAL' unchanged
11.146. MACIND
Use this API to return the machine array index.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = macind(ibus, id)
Fortran command syntax:
CALL MACIND(IBUS, ID, IVAL, IERR)
IPLAN command syntax:
CALL MACIND(IBUS, ID, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
Machine identifier (input).
Integer IVAL
Machine array index (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Machine not found; 'IVAL' unchanged
11.147. MACINT
Use this API to return integer machine quantities.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = macint(ibus, id, string)
Fortran command syntax:
CALL MACINT(IBUS, ID, STRING, IVAL, IERR)
IPLAN command syntax:
CALL MACINT(IBUS, ID, STRING, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Machine identifier (input).
Character STRING
String indicating the machine quantity desired (input).
'STATION'
Bus IBUS substation number (returned as 0 if
bus IBUS is not in a substation)
'SECTION'
Bus IBUS bus section number (returned as 0 if
bus IBUS is not in a substation)
'NODE'
Number of the node to which the machine is
connected (returned as 0 if bus IBUS is not in
a substation)
'STATUS'
Machine status; 1 (one) for in-service else 0
(zero)
'IREG'
Bus number of regulated bus
'NREG'
Node number of regulated node
'BASFLG'
Baseloaded flag value
'OWNERS'
Number of owners
'WMOD'
Wind machine reactive power limits mode; 0
if this machine is not a wind machine
'OWN1'
Owner number of the first owner
'OWN2'
Owner number of the second owner
'OWN3'
Owner number of the third owner
'OWN4'
Owner number of the fourth owner
'PERCENT'
MVA loading of the machine as a percentage
of machine base
'CZG'
Grounding impedance data input/output code
'NCSTYP'
Non-conventional source characteristic type
Integer IVAL
Value indicated by STRING (output).
integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Machine not found; 'IVAL' unchanged
IERR = 3
Bus type code is not 2 or 3; 'IVAL' returned
IERR = 4
Machine off-line, 'IVAL' returned
IERR = 5
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 6
For STRING = 'OWNn', n> number of owners;
'IVAL' unchanged
IERR = 7
Sequence data not in case for STRING = 'CZG'
or 'NCSTYP'; 'IVAL' unchanged
11.148. MACSTT
Use this API to return the machine status value.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = macstt(ibus, id)
Fortran command syntax:
CALL MACSTT(IBUS, ID, IVAL, IERR)
IPLAN command syntax:
CALL MACSTT(IBUS, ID, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
Machine identifier (input).
Integer IVAL
Machine status value; 0 for out of service, 1 for in service (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Machine not found; 'IVAL' unchanged
11.149. MAXMSM
Use this API to return the complex bus mismatch at the bus with the largest MVA mismatch.
This API routine was first introduced in release 32.0.0.
Python command syntax:
ierr, ibus, cmpval = maxmsm()
Fortran command syntax:
CALL MAXMSM(IBUS, CMPVAL, IERR)
IPLAN command syntax:
CALL MAXMSM(IBUS, P, Q, IERR)
Where:
Integer IBUS
Bus number of the bus with the largest MVA mismatch (input).
Real P
Real component (MW) of the bus mismatch (output).
Real Q
Reactive component (Mvar) of the bus mismatch (output).
Complex CMPVAL
Complex bus mismatch (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IBUS', and 'P' and 'Q' or 'CMPVAL' re-
turned
IERR = 1
No in-service buses found; 'IBUS' of 0, and
'P' and 'Q' of 0.0 or 'CMPVAL' of (0.0,0.0) re-
turned
11.150. MDLIND
Use this API to return plant-related model starting array indices and status.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = mdlind(ibus, id, string1, string2)
Fortran command syntax:
CALL MDLIND(IBUS, ID, STRING1, STRING2, IVAL, IERR)
IPLAN command syntax:
CALL MDLIND(IBUS, ID, STRING1, STRING2, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Machine identifier (input).
Character STRING1
String indicating the type of plant-related model (input).
'GEN'
Generator model
'COMP'
Compensator model
'STAB'
Stabilizer model
'EXC'
Excitation system model
'GOV'
Turbine governor model
'TLC'
Turbine Load Controller model
'MINXL'
Minimum excitation limiter model
'MAXXL'
Maximum excitation limiter model
'SCL'
Stator Current Limiter model
'PFC'
Power Factor/Var Controller model
Character STRING2
String indicating the plant-related model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect machine status. For a
model to be called during simulations the ma-
chine must be in service the type code of the
bus must be 2 and the model's bypassed flag
must be not bypassed
Integer IVAL
Value indicated by STRING Integer (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Machine not in network but in model tables;
'IVAL' returned
IERR = 2
Machine not in network or in model tables;
'IVAL' unchanged
IERR = 3
Invalid value of 'STRING1', 'IVAL' unchanged
IERR = 4
No model of type 'STRING1' for this machine;
'IVAL' unchanged
IERR = 5
Invalid value of 'STRING2'; 'IVAL' unchanged
IERR = 6
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 9
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.151. MDLLIBCNT
Use this API to return the number of libraries in the list to be searched for dynamics library models.
This API routine was first introduced in release 31.0.0.
Python command syntax:
nstr = mdllibcnt()
Fortran command syntax:
CALL GETMODELLIBRARYCOUNT(NSTR)
IPLAN command syntax:
CALL MDLLIBCNT(NSTR)
Where:
Integer NSTR
number of libraries in the list (output).
11.152. MDLNAM
Use this API to return plant-related model name.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cval = mdlnam(ibus, id, string)
Fortran command syntax:
CALL MDLNAM(IBUS, ID, STRING, CVAL, IERR)
IPLAN command syntax:
CALL MDLNAM(IBUS, ID, STRING, CVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Machine identifier (input).
Character STRING
String indicating the type of plant-related model (input).
'GEN'
Generator model
'COMP'
Compensator model
'STAB'
Stabilizer model
'EXC'
Excitation system model
'GOV'
Turbine governor model
'TLC'
Turbine Load Controller model
'MINXL'
Minimum excitation limiter model
'MAXXL'
Maximum excitation limiter model
'SCL'
Stator Current Limiter model
'PFC'
Power Factor/Var Controller model
Character*16 CVAL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Machine not in network but in model tables;
'CVAL' returned
IERR = 2
Machine not in network or in model tables;
'CVAL' unchanged
IERR = 3
Invalid value of 'STRING', 'CVAL' unchanged
IERR = 4
No model of type 'STRING' for this machine;
'CVAL' unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'CVAL' unchanged
11.153. MDLPGMCNT
Use this API to returns the number of model programs loaded from dynamics model libraries.
This API routine was first introduced in release 33.3.0.
Python command syntax:
nsiz = mdlpgmcnt()
Fortran command syntax:
CALL GETMODELPROGRAMCOUNT(NSIZ)
IPLAN command syntax:
CALL MDLPGMCNT(NSIZ)
Where:
Integer NSIZ
number of programs loaded (output).
11.154. NATONO
Use this API to return the bus number for a specified 18-character extended bus name.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ibus = natono(string)
Fortran command syntax:
CALL NATONO(STRING, IBUS, IERR)
IPLAN command syntax:
CALL NATONO(STRING, IBUS, IERR)
Where:
Character STRING
Extended bus name (input).
Integer IBUS
Bus number (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IBUS' returned
IERR = 1
Bus not found; 'IBUS' unchanged
11.155. NOTONA
Use this API to return the bus 18-character extended bus name for a specified bus number.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cval = notona(ibus)
Fortran command syntax:
CALL NOTONA(IBUS, CVAL, IERR)
IPLAN command syntax:
CALL NOTONA(IBUS, CVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character*18 CVAL
Extended bus name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Bus not found; 'CVAL' unchanged
IERR = 2
'CVAL' not long enough to contain entire ex-
tended bus name; 'CVAL' unchanged
11.156. NOTONASECT
Use this API to return the bus 18-character extended bus name for a specified bus section.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, busname = notona(ibus,isect)
Fortran command syntax:
CALL NOTONASECT(IBUS,ISECT,BUSNAME,IERR)
IPLAN command syntax:
CALL NOTONASECT(IBUS,ISECT,BUSNAME,IERR)
Where:
Integer IBUS
bus number (input).
Integer ISECT
section number; ISECT is returned as 0 if bus IBUS is not represented
by multiple bus sections (output).
Character*18 BUSNAME
bus name (output).
Integer IERR
error code (output).
IERR = 0
no error; 'STRING' returned
IERR = 1
bus not found; 'STRING' unchanged
IERR = 2
'STRING' smaller than CHARACTER*16;
'STRING' unchanged
11.157. NXT2DC
Returns the next two-terminal dc line in dc line name alphabetical order. The routine INI2DC must be called
first.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, string = nxt2dc()
Fortran command syntax:
CALL NXT2DC(STRING, IERR)
IPLAN command syntax:
CALL NXT2DC(STRING, IERR)
Where:
Character*12 STRING
Two-terminal dc line name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'STRING' returned
IERR = 1
No more two-terminal dc lines; 'STRING' un-
changed
IERR = 2
'INI2DC' was not called; 'STRING' unchanged
IERR = 3
'STRING' not long enough to contain entire dc
line name; 'STRING' returned but contains a
truncated dc line name
11.158. NXTBRN
Returns the next branch connected to a bus, excluding three-winding transformers. Each time 'NXTBRN' is
called it returns the next branch in either numeric or alphabetic ascending order, depending on the PSSE
bus output option setting. 'INIBRN' or 'INIBRX' must first be called to establish the from bus number.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, jbus, ickt = nxtbrn(ibus)
Fortran command syntax:
CALL NXTBRN(IBUS, JBUS, ICKT, IERR)
IPLAN command syntax:
CALL NXTBRN(IBUS, JBUS, ICKT, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (output).
Character*2 ICKT
Circuit identifier (output).
Integer IERR
error code (output).
IERR = 0
No error; 'JBUS' and 'ICKT' returned
IERR = 1
No more branches from 'IBUS'; 'JBUS' is re-
turned set to 0, and 'ICKT' returned set to
spaces
IERR = 2
'INIBRN' or 'INIBRX' was not called for bus
'IBUS'; 'JBUS', and 'ICKT' are unchanged
11.159. NXTBRN3
Returns the next branch connected to a bus, including three-winding transformers. Each time 'NXTBRN3'
is called it returns the next branch in either numeric or alphabetic ascending order, depending on the PSSE
bus output option setting. 'INIBRN' or 'INIBRX' must first be called to establish the from bus number.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, jbus, kbus, ickt = nxtbrn3(ibus)
Fortran command syntax:
CALL NXTBRN3(IBUS, JBUS, KBUS, ICKT, IERR)
IPLAN command syntax:
CALL NXTBRN3(IBUS, JBUS, KBUS, ICKT, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (output).
Integer KBUS
Third bus number (output).
Character*2 ICKT
Circuit identifier (output).
Integer IERR
error code (output).
IERR = 0
No error; 'JBUS' and 'ICKT' returned
IERR = 1
No more branches from 'IBUS'; 'JBUS', 'KBUS'
are returned set to 0, and 'ICKT' returned set
to spaces
IERR = 2
'INIBRN' or 'INIBRX' was not called for bus
'IBUS'; 'JBUS', 'KBUS', and 'ICKT' are un-
changed
11.160. NXTBRN3_2
Returns the next branch connected to a bus section, including three-winding transformers. Each time
'NXTBRN3_2' is called it returns the next branch in either numeric or alphabetic ascending order, depend-
ing on the PSSE bus output option setting. 'INIBRN' or 'INIBRX_2' must first be called to establish the from
bus number.
This API routine was first introduced in release 34.2.0.
Python command syntax:
ierr, jbus, jsect, kbus, ksect, ckt = nxtbrn3_2(ibus, inode)
Fortran command syntax:
CALL NXTBRN3_2(IBUS, INODE, JBUS, JSECT, KBUS, KSECT, CKT, IERR)
IPLAN command syntax:
CALL NXTBRN3_2(IBUS, INODE, JBUS, JSECT, KBUS, KSECT, CKT, IERR)
Where:
Integer IBUS
from bus number (input).
Integer INODE
from bus node number (input).
Integer JBUS
to bus number (output).
Integer JSECT
to bus section number (output).
Integer KBUS
third bus number (output).
Integer KSECT
third bus section number (output).
Character*2 CKT
circuit identifier (output).
Integer IERR
error code (output).
IERR = 0
no error; 'JBUS', 'JSECT', 'KBUS', 'KSECT' and
'ICKT' returned
IERR = 1
no more branches from 'IBUS' and 'INODE';
'JBUS', 'KBUS', 'JSECT', 'KSECT' are returned set
to 0, and 'CKT' returned set to spaces
IERR = 2
'INIBRN_2' or 'INIBRX_2' was not called for
node 'INODE' of bus 'IBUS'; 'JBUS', 'JSECT',
'KBUS', 'KSECT' and 'CKT' are unchanged
11.161. NXTBRN_2
Returns the next branch connected to a bus, excluding three-winding transformers. Each time 'NXTBRN_2'
is called it returns the next branch in either numeric or alphabetic ascending order, depending on the PSSE
bus output option setting. 'INIBRN_2' or 'INIBRX_2' must first be called to establish the from bus number.
This API routine was first introduced in release 34.2.0.
Python command syntax:
ierr, jbus, jsect, ckt = nxtbrn_2(ibus, inode)
Fortran command syntax:
CALL NXTBRN_2(IBUS, INODE, JBUS, JSECT, CKT, IERR)
IPLAN command syntax:
CALL NXTBRN_2(IBUS, INODE, JBUS, JSECT, CKT, IERR)
Where:
Integer IBUS
from bus number (input).
Integer INODE
bus section node number (input).
Integer JBUS
to bus number (output).
Integer JSECT
to bus section number (output).
Character*2 CKT
circuit identifier (output).
Integer IERR
error code (output).
IERR = 0
no error; 'JBUS', 'JSECT, and 'CKT' returned
IERR = 1
no more branches from 'IBUS' and 'INODE';
'JBUS', 'JSECT' is returned set to 0, and 'CKT'
returned set to spaces
IERR = 2
'INIBRN_2' or 'INIBRX_2' was not called for
node 'INODE' of bus 'IBUS'; 'JBUS', and 'CKT'
are unchanged
11.162. NXTBUS
Returns the next bus in ordered sequence. One of the routines INIBUS, INIBUX, ININAM or ININAX must be
called first. The sequence can also be affected by STAREA, STZONE, and STBSKV (more than one may be
used; conditions are applied in an 'AND' fashion).
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ibus, cval = nxtbus()
Fortran command syntax:
CALL NXTBUS(IBUS, CVAL, IERR)
IPLAN command syntax:
CALL NXTBUS(IBUS, CVAL, IERR)
Where:
Integer IBUS
Bus number (output).
Character*18 CVAL
Extended bus name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IBUS' and 'CVAL' returned
IERR = 1
No more buses; 'IBUS' and 'CVAL' unchanged
IERR = 2
'INIBUS', 'INIBUX','ININAM' or 'ININAX' was not
called; 'IBUS' and 'CVAL' unchanged
IERR = 3
'STRING' not long enough to contain entire
extended bus name; 'IBUS' and 'CVAL' re-
turned but 'CVAL' does not contain any part
of the base voltage portion of extended bus
name
11.163. NXTBUS_2
Returns the next bus in ordered sequence. One of the routines INIBUS_2 or ININAM_2 must be called first.
The sequence can also be affected by STAREA, STZONE, and STBSKV (more than one may be used; condi-
tions are applied in an 'AND' fashion).
This API routine was first introduced in release 34.2.0.
Python command syntax:
ierr, ibus, isect, cval = nxtbus_2()
Fortran command syntax:
CALL NXTBUS_2(IBUS, ISECT, CVAL, IERR)
IPLAN command syntax:
CALL NXTBUS_2(IBUS, ISECT, CVAL, IERR)
Where:
Integer IBUS
bus number (output).
Integer ISECT
bus section number (returned as 0 for a bus represented by a single
bus section) (output).
Character*18 CVAL
extended bus name (output).
Integer IERR
error code (output).
IERR = 0
no error; 'IBUS', 'ISECT' and 'CVAL' returned
IERR = 1
no more buses; 'IBUS', 'ISECT' and 'CVAL' un-
changed
IERR = 2
'INIBUS_2' or 'ININAM_2' was not called;
'IBUS', 'ISECT' and 'CVAL' unchanged
IERR = 3
'CVAL' not long enough to contain entire ex-
tended bus name; 'IBUS', 'ISECT' and 'CVAL' re-
turned but 'CVAL' does not contain any part
of the base voltage portion of extended bus
name
11.164. NXTFAX
Returns the next FACTS device in FACTS device name alphabetical order. The routine INIFAX must be called
first.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, string = nxtfax()
Fortran command syntax:
CALL NXTFAX(STRING, IERR)
IPLAN command syntax:
CALL NXTFAX(STRING, IERR)
Where:
Character*12 STRING
FACTS device name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'STRING' returned
IERR = 1
No more FACTS devices; 'STRING' unchanged
IERR = 2
'INIFAX' was not called; 'STRING' unchanged
IERR = 3
'STRING' not long enough to contain entire
FACTS device name; 'STRING' returned but
contains a truncated FACTS device name
11.165. NXTFXS
Use this API to return the identifier of the next fixed shunt connected to a bus. Each time 'NXTFXS' is called
it returns the next shunt identifier in ascending order. 'INIFXS' must first be called to establish the shunt
bus number.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, id = nxtfxs(ibus)
Fortran command syntax:
CALL NXTFXS(IBUS, ID, IERR)
IPLAN command syntax:
CALL NXTFXS(IBUS, ID, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
Shunt identifier (output).
Integer IERR
error code (output).
IERR = 0
No error; 'ID' returned
IERR = 1
No more fixed shunts at 'IBUS'; 'ID' unchanged
IERR = 2
'INIFXS' was not called for bus 'IBUS'; 'ID' un-
changed
11.166. NXTIND
Use this API routine to return the identifier of the next induction machine connected to a bus. Each time
'NXTIND' is called it returns the next induction machine identifier in ascending order. 'INIIND' must first be
called to establish the induction machine bus number.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, id = nxtind(ibus)
Fortran command syntax:
CALL NXTIND(IBUS, ID, IERR)
IPLAN command syntax:
CALL NXTIND(IBUS, ID, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
Induction machine identifier (output).
Integer IERR
error code (output).
IERR = 0
No error; 'ID' returned
IERR = 1
No more induction machines at 'IBUS'; 'ID' un-
changed
IERR = 2
'INIIND' was not called for bus 'IBUS'; 'ID' un-
changed
11.167. NXTLOD
Use this API to return the identifier of the next load connected to a bus. Each time 'NXTLOD' is called it
returns the next load identifier in ascending order. 'INILOD' must first be called to establish the load bus
number.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, id = nxtlod(ibus)
Fortran command syntax:
CALL NXTLOD(IBUS, ID, IERR)
IPLAN command syntax:
CALL NXTLOD(IBUS, ID, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
Load identifier (output).
Integer IERR
error code (output).
IERR = 0
No error; 'ID' returned
IERR = 1
No more loads at 'IBUS'; 'ID' unchanged
IERR = 2
'INILOD' was not called for bus 'IBUS'; 'ID' un-
changed
11.168. NXTMAC
Use this API to return the identifier of the next machine connected to a bus. Each time 'NXTMAC' is called
it returns the next machine identifier in ascending order. 'INIMAC' must first be called to establish the plant
bus number.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, id = nxtmac(ibus)
Fortran command syntax:
CALL NXTMAC(IBUS, ID, IERR)
IPLAN command syntax:
CALL NXTMAC(IBUS, ID, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
Machine identifier (output).
Integer IERR
error code (output).
IERR = 0
No error; 'ID' returned
IERR = 1
No more machines at 'IBUS'; 'ID' unchanged
IERR = 2
'INIMAC' was not called for bus 'IBUS'; 'ID' un-
changed
11.169. NXTMDC
Returns the next multi-terminal dc line in dc line name alphabetical order. The routine INIMDC must be
called first.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, string = nxtmdc()
Fortran command syntax:
CALL NXTMDC(STRING, IERR)
IPLAN command syntax:
CALL NXTMDC(STRING, IERR)
Where:
Character*12 STRING
Multi-terminal dc line name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'STRING' returned
IERR = 1
No more multi-terminal dc lines; 'STRING' un-
changed
IERR = 2
'INIMDC' was not called; 'STRING' unchanged
IERR = 3
'STRING' not long enough to contain entire dc
line name; 'STRING' returned but contains a
truncated dc line name
11.170. NXTMSL
Use this API to return the next multi-section line member branch.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ibus, jbus, ickt = nxtmsl()
Fortran command syntax:
CALL NXTMSL(IBUS, JBUS, ICKT, IERR)
IPLAN command syntax:
CALL NXTMSL(IBUS, JBUS, ICKT, IERR)
Where:
Integer IBUS
From bus number (output).
Integer JBUS
To bus number (output).
Character*2 ICKT
Multi-section line identifier (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IBUS', 'JBUS', and 'ICKT' returned
IERR = 1
No more branches in multi-section line;
'IBUS', 'JBUS', and 'ICKT' unchanged
IERR = 2
& not the first character of 'ICKT'; NXTMSL
may not be used
IERR = 3
INIMSL was not called; 'IBUS', 'JBUS', and
'ICKT' unchanged
11.171. NXTSTABUSSECT
Use this API routine to retrieve the next bus section in the specified substation. The routine IniStaBusSect
must be called first with the same substation number.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, ibus, sect = nxtstabussect(ista)
Fortran command syntax:
CALL NXTSTABUSSECT(ISTA, IBUS, SECT, IERR)
IPLAN command syntax:
CALL NXTSTABUSSECT(ISTA, IBUS, SECT, IERR)
Where:
Integer ISTA
Substation number (input).
Integer IBUS
Bus number (input).
Integer SECT
Bus section number (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IBUS' and 'SECT' are returned
IERR = 1
No more bus sections in this substation; 'IBUS'
and 'SECT' are returned as zero
IERR = 2
'IniStaBusSect' was not called for this substa-
tion; 'IBUS' and 'SECT' unchanged
11.172. NXTSTANODE
Use this API routine to retrieve the next node in the specified substation. The routine IniStaNode must be
called first with the same substation number.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, node = nxtstanode(ista)
Fortran command syntax:
CALL NXTSTANODE(ISTA, NODE, IERR)
IPLAN command syntax:
CALL NXTSTANODE(ISTA, NODE, IERR)
Where:
Integer ISTA
Substation number (input).
Integer NODE
Node number (output).
Integer IERR
error code (output).
IERR = 0
No error; 'NODE' is returned
IERR = 1
No more nodes in this substation; 'NODE' is
returned as zero
IERR = 2
'IniStaNode' was not called for this substation;
'NODE' unchanged
11.173. NXTSTASWDEV
Use this API routine to retrieve the next switching device in the specified substation. The routine IniS-
taSwDev must be called first with the same substation number.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, inode, jnode, id = nxtstaswdev(ista)
Fortran command syntax:
CALL NXTSTASWDEV(ISTA, INODE, JNODE, ID, IERR)
IPLAN command syntax:
CALL NXTSTASWDEV(ISTA, INODE, JNODE, ID, IERR)
Where:
Integer ISTA
Substation number (input).
Integer INODE
"From" node number (output).
Integer JNODE
"To" node number (output).
Character*2 ID
Switching device identifier (output).
Integer IERR
error code (output).
IERR = 0
No error; 'INODE', 'JNODE' and 'ID' are re-
turned
IERR = 1
No more switching devices in this substation;
'INODE' and 'JNODE' are returned as zero, and
'ID" is returned as blanks
IERR = 2
'IniStaSwDev' was not called for this substa-
tion; 'INODE', 'JNODE' and 'ID' unchanged
11.174. NXTSWS
Use this API to return the identifier of the next switched shunt connected to a bus. Each time 'NXTSWS' is
called it returns the next shunt identifier in ascending order. 'INISWS' must first be called to establish the
shunt bus number.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, id = nxtsws(ibus)
Fortran command syntax:
CALL NXTSWS(IBUS, ID, IERR)
IPLAN command syntax:
CALL NXTSWS(IBUS, ID, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
Shunt identifier (output).
Integer IERR
error code (output).
IERR = 0
No error; 'ID' returned
IERR = 1
No more switched shunts at 'IBUS'; 'ID' un-
changed
IERR = 2
'INISWS' was not called for bus 'IBUS'; 'ID' un-
changed
11.175. NXTTIE
Use this API to return the next tie branch from an area, excluding three-winding transformers. IBUS will be
in the area IAR specified in the call to 'INITIE' or 'INITIX', which must be called first; JBUS will be in the other
area.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ibus, jbus, ickt = nxttie()
Fortran command syntax:
CALL NXTTIE(IBUS, JBUS, ICKT, IERR)
IPLAN command syntax:
CALL NXTTIE(IBUS, JBUS, ICKT, IERR)
Where:
Integer IBUS
From bus number (output).
Integer JBUS
To bus number (output).
Character*2 ICKT
Circuit identifier (output).
Integer IERR
error code (output).
IERR = 0
No error, 'IBUS', 'JBUS', and 'ICKT' returned
IERR = 1
No more tie branches from area 'IAR'; 'IBUS',
'JBUS' returned set to 0, and 'ICKT' set to
spaces
IERR = 2
'INITIE' or 'INITIX' was not called; 'IBUS', 'JBUS'
and 'ICKT' unchanged
11.176. NXTTIE3
Use this API to return the next tie branch from an area, including three-winding transformers. IBUS will be
in the area IAR specified in the call to 'INITIE' or 'INITIX', which must be called first; JBUS will be in the other
area.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ibus, jbus, kbus, ickt = nxttie3()
Fortran command syntax:
CALL NXTTIE3(IBUS, JBUS, KBUS, ICKT, IERR)
IPLAN command syntax:
CALL NXTTIE3(IBUS, JBUS, KBUS, ICKT, IERR)
Where:
Integer IBUS
From bus number (output).
Integer JBUS
To bus number (output).
Integer KBUS
Third bus number (output).
Character*2 ICKT
Circuit identifier (output).
Integer IERR
error code (output).
IERR = 0
No error, 'IBUS', 'JBUS', 'KBUS', and 'ICKT' re-
turned
IERR = 1
No more tie branches from area 'IAR'; 'IBUS',
'JBUS', 'KBUS' returned set to 0, 'ICKT' returned
set to spaces
IERR = 2
'INITIE' or 'INITIX' was not called; 'IBUS', 'JBUS',
'KBUS', and 'ICKT' unchanged
11.177. NXTVSC
Returns the next VSC dc line in dc line name alphabetical order. The routine INIVSC must be called first.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, string = nxtvsc()
Fortran command syntax:
CALL NXTVSC(STRING, IERR)
IPLAN command syntax:
CALL NXTVSC(STRING, IERR)
Where:
Character*12 STRING
VSC dc line name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'STRING' returned
IERR = 1
No more VSC dc lines; 'STRING' unchanged
IERR = 2
'INIVSC' was not called; 'STRING' unchanged
IERR = 3
'STRING' not long enough to contain entire dc
line name; 'STRING' returned but contains a
truncated dc line name
11.178. OKSTRT
Routine which may be called after activity STRT or MSTR to indicate the presence of INITIAL CONDITIONS
SUSPECT errors (for activity STRT) or at least one MODEL NOT AVAILABLE IN MSTR/MRUN message (for
MSTR).
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = okstrt()
Fortran command syntax:
CALL OKSTRT(IERR)
IPLAN command syntax:
CALL OKSTRT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Simulation initialization errors were detected
IERR = 9
Dynamics data not present in working memo-
ry
11.179. OPENUN
Connects an IPLAN unit number to the Fortran unit used by activity OPEN and returns that IPLAN unit num-
ber.
This API routine was first introduced in release 28.0.0.
Python command syntax:
n = openun()
Fortran command syntax:
CALL OPENUN(N)
IPLAN command syntax:
CALL OPENUN(N)
Where:
Integer N
IPLAN unit number; zero if no unit is currently open by activity OPEN
(output).
11.180. ORDBUS
This API routine returns the bus number corresponding to the specified position in the ordered list (numer-
ic or alphabetic) of non-hidden buses (i.e., star point buses and topological buses are excluded). Dummy
buses of multi-section lines are included; hidden star point buses of three-winding transformers are not in-
cluded; topological buses of buses represented by multiple bus sections are not included.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ibus = ordbus(iord)
Fortran command syntax:
CALL ORDBUS(IORD, IBUS, IERR)
IPLAN command syntax:
CALL ORDBUS(IORD, IBUS, IERR)
Where:
Integer IORD
Ordinal position; 1 through the number of non-hidden buses in the
working case (input).
Integer IBUS
Bus number (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IBUS' returned
IERR = 1
'IORD' outside of range 1 through the num-
ber of non-hidden buses in the working case;
'IBUS' unchanged
11.181. ORDBUSSECT
This API routine returns the bus number and section number corresponding to the specified position in the
ordered list (numeric or alphabetic) of non-star point buses (i.e., star point buses are excluded). Dummy
buses of multi-section lines are included; hidden star point buses of three-winding transformers are not in-
cluded; topological buses of buses represented by multiple bus sections are included.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, ibus, isect = ordbussect(iord)
Fortran command syntax:
CALL ORDBUSSECT(IORD, IBUS, ISECT, IERR)
IPLAN command syntax:
CALL ORDBUSSECT(IORD, IBUS, ISECT, IERR)
Where:
Integer IORD
Ordinal position; 1 through the number of non-star point buses in
the working case (input).
Integer IBUS
Bus number (output).
Integer ISECT
Section number; ISECT is returned as 0 if bus IBUS is not represented
by multiple bus sections (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IBUS' and 'ISECT' returned
IERR = 1
'IORD' outside of range 1 through the number
of non-start point buses in the working case;
'IBUS' and 'ISECT' unchanged
11.182. OWNDAT
Returns the data associated with an owner ('LOAD' gets loads at buses of owner 'IAR', 'LOADLD' gets loads
assigned to owner 'IAR').
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = owndat(iar, string)
Fortran command syntax:
CALL OWDAT(IAR, STRING, CMPVAL, IERR)
IPLAN command syntax:
CALL OWNDAT(IAR, STRING, P, Q, IERR)
Where:
Integer IAR
Owner number (input).
Character STRING
String indicating the owner total desired (input).
'LOAD'
Total owner load by bus owner assignment
(net of load plus in-service distributed gener-
ation on load feeder)
'LOADLD'
Total owner load by load owner assignment
'LDGN'
Total distributed generation on load feeder by
bus owner assignment
'LDGNLD'
Total distributed generation on load feeder by
load owner assignment
'GEN'
Total owner generation
'LOSS'
Total owner losses; I**2 * (R + jX) for ac
branches
'XFRMAG'
Magnetizing admittance powers for trans-
formers with winding 1 bus in the owner
'INDMAC'
Total owner induction machine powers by
bus owner assignment
'INDMACMC'
Total owner induction machine powers by
machine owner assignment
'INDGEN'
Total owner induction generator powers by
bus owner assignment
'INDGENMC'
Total owner induction generator powers by
machine owner assignment
'INDMOT'
Total owner induction motor powers by bus
owner assignment
'INDMOTMC'
Total owner induction motor powers by ma-
chine owner assignment
Real P
Real component of complex power (output).
Real Q
Reactive component of complex power (output).
Complex CMPVAL
Complex power (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
No in-service buses with in-service loads
IERR = 2
No in-service buses with in-service loads (for
'LOAD'), no in-service loads (for 'LOADLD'),
no type 2 or type 3 buses (for 'GEN'), no in-
service machines (for 'GENMC'), no in-service
branches (for 'LOSS'), no in-service buses with
in-service induction machines of the appro-
priate type (for 'INDMAC', 'INDGEN' and 'IND-
MOT'), or no inservice induction machines of
the appropriate type (for 'INDMACMC', 'IND-
GENMC' and 'INDMOTMC') in owner; 'P' and
'Q' or 'CMPVAL' unchanged.
IERR = 3
Owner not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 4
Bad 'STRING' value; 'P' and 'Q' or 'CMPVAL' un-
changed
11.183. OWNNAM
Returns the owner name for a specified owner number.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cval = ownnam(iar)
Fortran command syntax:
CALL OWNNAM(IAR, CVAL, IERR)
IPLAN command syntax:
CALL OWNNAM(IAR, CVAL, IERR)
Where:
Integer IAR
Owner number (input).
Character*12 CVAL
Owner name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Owner number <= 0 or > largest allowable
owner number; 'CVAL' unchanged
IERR = 2
Owner not found; 'CVAL' unchanged
11.184. OWNNUM
Returns the owner number for a specified owner name.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, iar = ownnum(string)
Fortran command syntax:
CALL OWNNUM(IAR, STRING, IERR)
IPLAN command syntax:
CALL OWNNUM(IAR, STRING, IERR)
Where:
Integer IAR
Owner number (output).
Character*12 STRING
Owner name (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IAR' returned
IERR = 1
Owner with name 'STRING' not found
IERR > 1
Multiple owners with the name 'STRING'
found; 'IAR' returned as the lowest numbered
of these
11.185. OWNUSE
Use this API to indicate whether an owner is in use.
This API routine was first introduced in release 30.0.0.
Python command syntax:
ival = ownuse(iar)
Fortran command syntax:
CALL OWNUSE(IAR, IVAL)
IPLAN command syntax:
CALL OWNUSE(IAR, IVAL)
Where:
Integer IAR
Owner number (input).
Integer IVAL
Owner status (output).
IVAL = -1
Owner number <= 0 or > largest allowable
owner number.
IVAL = 0
If no equipment is assigned to owner IAR.
IVAL = 1
If any equipment is assigned to owner IAR.
11.186. PRMDAT
Use this API routine to return real-valued solution parameters.
This API routine was first introduced in release 32.2.0.
Python command syntax:
ierr, rval = prmdat(string)
Fortran command syntax:
CALL PRMDAT(STRING, RVAL, IERR)
IPLAN command syntax:
CALL PRMDAT(STRING, RVAL, IERR)
Where:
Character STRING
String indicating the solution parameter desired (input).
'ACCP'
Gauss-Seidel real component acceleration
factor
'ACCQ'
Gauss-Seidel imaginary component accelera-
tion factor
'ACCM'
special MSLV acceleration factor
'TOL'
Gauss-Seidel convergence tolerance
'ACCN'
Newton-Raphson acceleration factor
'TOLN'
Newton_Raphson mismatch convergence tol-
erance
'ACCTY'
TYSL acceleration factor
'TOLTY'
TYSL convergence tolerance
'BLOWUP'
blown-up voltage change threshold
'PQBRAK'
constant power load characteristic breakpoint
'THRSHZ'
zero impedance line threshold
'ADJTHR'
automatic adjustment threshold tolerance
'ACCTAP'
tap movement deceleration factor
'TAPLIM'
maximum tap change per adjustment cycle
'DVLIM'
largest abs(delta V) / abs(V) for Newton-Raph-
son solutions
'NDVFCT'
non-divergent required improvement factor
'VCTOLQ'
Newton-Raphson controlled bus reactive
power mismatch convergence tolerance
'VCTOLV'
Newton-Raphson controlled bus voltage error
convergence tolerance
'SWVBND'
percent of voltage controlling band mode
switched shunts to be adjusted
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Invalid value of 'STRING'; 'RVAL' unchanged
11.187. PRMINT
Use this API routine to return integer-valued solution parameters.
This API routine was first introduced in release 32.2.0.
Python command syntax:
ierr, ival = prmint(string)
Fortran command syntax:
CALL PRMINT(STRING, IVAL, IERR)
IPLAN command syntax:
CALL PRMINT(STRING, IVAL, IERR)
Where:
Character STRING
String indicating the solution parameter desired (input).
'ITMX'
Gauss-Seidel maximum number of iterations
'ITMXN'
Newton-Raphson maximum number of itera-
tions
'ITMXTY'
TYSL maximum number of iterations
'MXTPSS'
maximum number of tap and/or switched
shunt adjustment cycles that change data be-
tween iterations
'MXSWIM'
maximum number of induction machine state
switchings during a power flow solution
'PFCODE'
last solution type performed
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Invalid value of 'STRING'; 'IVAL' unchanged
11.188. RATCHR
This API routine is obsolete. It has been replaced by the API routine  brn_rating_name_data .
Use this API to get rating set parameters.
This API routine was first introduced in release 34.0.0.
Python command syntax:
ierr, strout = ratchr(ratset, strin)
Fortran command syntax:
CALL RATCHR(RATSET,STRIN,STROUT,IERR)
IPLAN command syntax:
CALL RATCHR(RATSET,STRIN,STROUT,IERR)
Where:
Integer RATSET
rating set number (1 through 12) (input).
Character STRIN
(input).
'NAME'
column heading (6 characters).
'DESC'
description (32 characters).
Character*32 STROUT
character string (output).
Integer IERR
error code (output).
IERR = 0
no error; 'STROUT' returned
IERR = 1
invalid rating set number; 'STROUT' un-
changed
IERR = 2
bad value of 'STRIN'; 'STROUT' unchanged
11.189. RMODIND
Returns the branch relay model starting array indices and status.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = rmodind(ibus, jbus, ckt, slot, string)
Fortran command syntax:
CALL RMODIND(IBUS, JBUS, CKT, SLOT, STRING, IVAL, IERR)
IPLAN command syntax:
CALL RMODIND(IBUS, JBUS, CKT, SLOT, STRING, IVAL, IERR)
Where:
Integer IBUS
from bus number (input).
Integer JBUS
to bus number (input).
Character CKT
circuit identifier (input).
Integer SLOT
relay slot (1 or 2) (input).
Character STRING
string indicating the relay model quantity desired (input).
'CON'
starting CON index
'STATE'
starting STATE index
'VAR'
starting VAR index
'ICON'
starting ICON index
'NCON'
number of CON values used by the model
'NSTATE'
number of STATE values used by the model
'NVAR'
number of VAR values used by the model
'NICON'
number of ICON values used by the model
'STATUS'
bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect branch status. For
a model to be called during simulations the
branch must be in-service and the model's by-
passed flag must be not bypassed
Integer IVAL
branch model index or status (output).
Integer IERR
error code (output).
IERR = 0
no error; 'IVAL' returned
IERR = 1
branch not in network but in model tables;
'IVAL' returned
IERR = 2
branch not in network or in model tables;
'IVAL' unchanged
IERR = 3
invalid value of 'SLOT'; 'IVAL' unchanged
IERR = 4
no SLOT 'SLOT' model for this branch; 'IVAL'
unchanged
IERR = 5
invalid value of 'STRING'; 'IVAL' unchanged
IERR = 6
model does not use any of this data type;
'IVAL' = 0 returned
IERR = 9
dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.190. RMODNAM
Returns the branch relay model name.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cval = rmodnam(ibus, jbus, ickt, slot)
Fortran command syntax:
CALL RMODNAM(IBUS, JBUS, ICKT, SLOT, CVAL, IERR)
IPLAN command syntax:
CALL RMODNAM(IBUS, JBUS, ICKT, SLOT, CVAL, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character*16 ICKT
Circuit identifier (input).
Integer SLOT
Relay slot (1 or 2) (input).
Character*16 CVAL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Branch not in network but in model tables;
'CVAL' returned
IERR = 2
Branch not in network or in model tables;
'CVAL' unchanged
IERR = 3
Invalid value of 'SLOT'; 'CVAL' unchanged
IERR = 4
No SLOT 'SLOT' model for this branch; 'CVAL'
unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'CVAL' unchanged
11.191. SBSGTBKV
Use this API to get previously defined bus subsystem voltage limits. It returns BASEKV array used in the def-
inition of BSYS.
This API routine was first introduced in release 34.5.0.
Python command syntax:
bskvmn, bskvmx = sbsgtbkv(sidarg)
Fortran command syntax:
CALL SBSGTBKV(SIDARG, BSKVMN, BSKVMX)
IPLAN command syntax:
CALL SBSGTBKV(SIDARG, BSKVMN, BSKVMX)
Where:
Integer SIDARG
Previously defined valid bus subsystem ID (input; no default al-
lowed).
Real BSKVMN
Minimum basekV limit (output).
Real BSKVMX
Maximum basekV limit (output).
11.192. SC3WND
Returns the three-winding transformer short circuit currents arriving at IBUS following activity SCMU.
This API routine was first introduced in release 30.0.0.
Python command syntax:
ierr, cmpval = sc3wnd(ibus, jbus, kbus, ickt, string)
Fortran command syntax:
CALL SC3WND(IBUS, JBUS, KBUS, ICKT, STRING, CMPVAL, IERR)
IPLAN command syntax:
CALL SC3WND(IBUS, JBUS, KBUS, ICKT, STRING, P, Q, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Integer KBUS
Third bus number (input).
Character ICKT
Circuit identifier (string (input).
Character STRING
String indicating the short circuit current desired (input).
'IPOS'
Positive sequence
'INEG'
Negative sequence
'IZERO'
Zero sequence
'IA'
A-phase
'IB'
B-phase
'IC'
C-phase
Real P
Real component of the complex current indicated by STRING (out-
put).
Real Q
Reactive component of the complex current indicated by STRING
(output).
Complex CMPVAL
Complex current indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
'SCINIT' not successfully called; 'P' and 'Q' or
'CMPVAL' unchanged
IERR = 2
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 3
Branch value not found; 'P' and 'Q' or 'CMP-
VAL' unchanged
IERR = 4
Invalid 'STRING'; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 5
Branch out of service; 'P' and 'Q' of 0.0 or 'CM-
PVAL' of (0.0,0.0) returned
11.193. SCBRN2
Returns the branch short circuit currents arriving at IBUS following activity SCMU.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = scbrn2(ibus, jbus, ickt, string)
Fortran command syntax:
CALL SCBRN2(IBUS, JBUS, ICKT, STRING, CMPVAL, IERR)
IPLAN command syntax:
CALL SCBRN2(IBUS, JBUS, ICKT, STRING, P, Q, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character ICKT
Circuit identifier (input).
Character STRING
String indicating the short circuit current desired (input).
'IPOS'
Positive sequence
'INEG'
Negative sequence
'IZERO'
Zero sequence
'IA'
A-phase
'IB'
B-phase
'IC'
C-phase
Real P
Real component of the complex current indicated by STRING (out-
put).
Real Q
Reactive component of the complex current indicated by STRING
(output).
Complex CMPVAL
Complex current indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
'SCINIT' not successfully called; 'P' and 'Q' or
'CMPVAL' unchanged
IERR = 2
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 3
Branch not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 4
Bad value of 'STRING1'; 'P' and 'Q' or 'CMPVAL'
unchanged
IERR = 5
Branch out of service; 'P' and 'Q' of 0.0 or 'CM-
PVAL' of (0.0,0.0) returned
11.194. SCBUS2
Returns complex bus voltages and currents following activity SCMU.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = scbus2(ibus, string)
Fortran command syntax:
CALL SCBUS2(IBUS, STRING, CMPVAL, IERR)
IPLAN command syntax:
CALL SCBUS2(IBUS, STRING, P, Q, IERR)
Where:
Integer IBUS
Bus number (input).
Character STRING
String indicating the quantity desired (input).
'VPOS'
Positive sequence voltage
'VNEG'
Negative sequence voltage
'VZERO'
Zero sequence voltage
'VA'
A-phase voltage
'VB'
B-phase voltage
'VC'
C-phase voltage
'SHUNTP'
Positive sequence shunt current
'SHUNTN'
Negative sequence shunt current
'SHUNTZ'
Zero sequence shunt current
'SHUNTA'
A-phase shunt current
'SHUNTB'
B-phase shunt current
'SHUNTC'
C-phase shunt current
'FAULTP'
Positive sequence fault current
'FAULTN'
Negative sequence fault current
'FAULTZ'
Zero sequence fault current
'FAULTA'
A-phase fault current
'FAULTB'
B-phase fault current
'FAULTC'
C-phase fault current
Real P
Real component of the complex value indicated by STRING (output).
Real Q
Reactive component of the complex value indicated by STRING (out-
put).
Complex CMPVAL
Complex value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
'SCINIT' not successfully called; 'P' and 'Q' or
'CMPVAL' unchanged
IERR = 2
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 3
Bad value of 'STRING'; 'P' and 'Q' or 'CMPVAL'
unchanged
IERR = 4
Bus disconnected; 'P' and 'Q' of 0.0 or 'CMP-
VAL' of (0.0,0.0) returned
IERR = 5
Bus not faulted; 'P' and 'Q' of 0.0 or 'CMPVAL'
of (0.0,0.0) returned
11.195. SCDONE
Use this API to restore the working case after 'SCINIT'.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = scdone()
Fortran command syntax:
CALL SCDONE(IERR)
IPLAN command syntax:
CALL SCDONE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
'SCINIT' not successfully called
11.196. SCINIT
Use this API to initialize the short-circuit data retrieval APIs. It must be called when PSSE is at the power
flow activity level and must follow each execution of activity SCMU. Can be followed by SCBUS2, SCBRN2,
SC3WND and SCMAC2 calls. SCDONE must be called after executing these and before any other calls or
PSSE activities can be executed.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = scinit()
Fortran command syntax:
CALL SCINIT(IERR)
IPLAN command syntax:
CALL SCINIT(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Sequence data not in case
IERR = 2
Unable to access SCMU results; one of the
following occurred: -No SCMU results file is
open. -SCMU results are not compatible with
the working case. -Error reading the SCMU re-
sults file
11.197. SCMAC2
Use this API to return the machine short circuit currents following activity SCMU.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = scmac2(ibus, ickt, string)
Fortran command syntax:
CALL SCMAC2(IBUS, ICKT, STRING, CMPVAL, IERR)
IPLAN command syntax:
CALL SCMAC2(IBUS, ICKT, STRING, P, Q, IERR)
Where:
Integer IBUS
Bus number (input).
Character ICKT
Machine identifier (input).
Character STRING
String indicating the short circuit current desired (input).
'IPOS'
Positive sequence
'INEG'
Negative sequence
'IZERO'
Zero sequence
'IA'
A-phase
'IB'
B-phase
'IC'
C-phase
Real P
Real component of the complex current (output).
Real Q
Reactive component of the complex current (output).
Complex CMPVAL
Complex current (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
'SCINIT' not successfully called; 'P' and 'Q' or
'CMPVAL' unchanged
IERR = 2
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 3
Machine not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 4
Bad value of 'STRING'; 'P' and 'Q' or 'CMPVAL'
unchanged
IERR = 5
Machine out of service; 'P' and 'Q' of 0.0 or
'CMPVAL' of (0.0,0.0) returned
11.198. SELCTR
Use this API to return the activity selector indicator.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ival = selctr()
Fortran command syntax:
CALL SELCTR(IVAL)
IPLAN command syntax:
CALL SELCTR(IVAL)
Where:
Integer IVAL
Activity indicator (output).
IVAL = 0
Not at 'ACTIVITY'.
IVAL = 1
At power flow activity selector.
IVAL = 2
At dynamics activity selector.
11.199. SETHOMEPATH
Use this API to set a user's HOMEPATH directory.
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_SETHOMPTH  SFILE
Python command syntax:
sethomepath(sfile)
Fortran command syntax:
CALL SETHOMPTH(SFILE)
IPLAN command syntax:
CALL SETHOMEPATH(SFILE)
Where:
Character*260 SFILE
user's HOMEPATH directory (input).
11.200. SFILES
Use this API to return the current Saved Case and Snapshot filenames.
This API routine was first introduced in release 28.0.0.
Python command syntax:
savfilnam, snpfilnam = sfiles()
Fortran command syntax:
CALL SFILES(SAVFILNAM, SNPFILNAM)
IPLAN command syntax:
CALL SFILES(SAVFILNAM, SNPFILNAM)
Where:
Character*260 SAVFILNAM
Current Saved Case File (output).
Character*260 SNPFILNAM
Current Snapshot File (output).
11.201. SLMODIND
Use this API to return the subsystem load-related model starting array indices and status.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = slmodind(ctype, ibus, id, string1, string2)
Fortran command syntax:
CALL SLMODIND(CTYPE, ID, IBUS, STRING1, STRING2, IVAL, IERR)
IPLAN command syntax:
CALL SLMODIND(CTYPE, ID, IBUS, STRING1, STRING2, IVAL, IERR)
Where:
Character CTYPE
Subsystem type (input).
'BUS'
Subsystem specified by buses
'AREA'
Subsystem specified by areas
'ZONE'
Subsystem specified by zones
'OWNER'
Subsystem specified by owners
'ALL'
Subsystem of all loads
Integer IBUS
Number of bus, area, zone, or owner, depending on CTYPE. Not used
if CTYPE='ALL' (input).
Character ID
Load identifier (input).
Character STRING1
String indicating the type of load model desired (input).
'CHARAC'
Load characteristic model
'RELAY'
Load relay model
Character STRING2
String indicating the load model quantity desired (input).
'CON'
Starting CON index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect load status. For a
model to be called during simulations the
load must be in-service the bus type code
must be 1 or 2 and the model's bypassed flag
must be not bypassed
Integer IVAL
Load model index or status (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Invalid value of 'CTYPE'; 'IVAL' unchanged
IERR = 2
Invalid value of 'STRING1'; 'IVAL' unchanged
IERR = 3
No model of type 'STRING1' for this load;
'IVAL' unchanged
IERR = 4
Invalid value of 'STRING2'; 'IVAL' unchanged
IERR = 5
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 9
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.202. SLMODNAM
Use this API to return the subsystem load-related model name.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cval = slmodnam(ctype, ibus, id, string)
Fortran command syntax:
CALL SLMODNAM(CTYPE, IBUS, ID, STRING, CVAL, IERR)
IPLAN command syntax:
CALL SLMODNAM(CTYPE, IBUS, ID, STRING, CVAL, IERR)
Where:
Character CTYPE
Subsystem type (input).
'BUS'
Subsystem specified by buses
'AREA'
Subsystem specified by areas
'ZONE'
Subsystem specified by zones
'OWNER'
Subsystem specified by owners
'ALL'
Subsystem of all loads
Integer IBUS
Number of bus, area, zone, or owner, depending on CTYPE. Not used
if CTYPE='ALL' (input).
Character ID
Load identifier (input).
Character STRING
String indicating the type of load model desired (input).
'CHARAC'
Load characteristic model
'RELAY'
Load relay model
Character*16 CVAL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Invalid value of 'CTYPE'; 'CVAL' returned
IERR = 2
Invalid value of 'STRING'; 'CVAL' unchanged
IERR = 3
No model of type 'STRING' for this load; 'CVAL'
unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'CVAL' unchanged
11.203. SOLSTR
Use this API to return a string indicating the result of the last solution attempt.
This API routine was first introduced in release 30.1.0.
Python command syntax:
desc = solstr()
Fortran command syntax:
CALL SOLSTR(DESC)
IPLAN command syntax:
CALL SOLSTR(DESC)
Where:
Character*48 DESC
string containing the results of the last solution attempt (output).
11.204. SOLVED
Use this API to check whether the last solution attempt reached tolerance. This is not a test for whether the
working case is a solved case.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ival = solved()
Fortran command syntax:
CALL SOLVED(IVAL)
IPLAN command syntax:
CALL SOLVED(IVAL)
Where:
Integer IVAL
Solution convergence indicator (output).
IVAL = 0
Met convergence tolerance.
IVAL = 1
Iteration limit exceeded.
IVAL = 2
Blown up (only when non-divergent option
disabled).
IVAL = 3
Terminated by non-divergent option.
IVAL = 4
Terminated by console interrupt.
IVAL = 5
Singular Jacobian matrix or voltage of 0.0 de-
tected.
IVAL = 6
Inertial power flow dispatch error (INLF).
IVAL = 7
OPF solution met convergence tolerance
(NOPF).
IVAL = 9
Solution not attempted.
IVAL = 10
RSOL converged with Phase shift locked.
IVAL = 11
RSOL converged with TOLN increased.
IVAL = 12
RSOL converged with Y load conversion due
to low voltage.
11.205. SOLVED_CA
Use this API to check whether the last corrective action solution attempt reached tolerance.
This API routine was first introduced in release 33.3.0.
Python command syntax:
ival = solved_ca()
Fortran command syntax:
CALL SOLVED_CA(IVAL)
IPLAN command syntax:
CALL SOLVED_CA(IVAL)
Where:
Integer IVAL
Corrective action solution convergence indicator (output).
IVAL = 0
Removed all limit violations successfully
IVAL = 1
Exceeded iteration limit (Number of AC load
flows)
IVAL = 2
Terminated with constraint violations
IVAL = 3
Terminated because of insufficient controls
IVAL = 4
Terminated because linear programming
model cannot be setup
IVAL = 5
Terminated because Linear Programming so-
lution diverged
IVAL = 6
Terminated because AC load flow exceeded it-
eration limit
IVAL = 7
Terminated because AC load flow blown up
(only when non-divergent option disabled)
IVAL = 8
Terminated because AC load flow terminated
by non-divergent option
IVAL = 9
Terminated because AC load flow terminated
by console interrupt
IVAL = 10
Terminated because AC load flow terminat-
ed by singular jacobian matrix (FNSL) or volt-
age= 0.0 (FDNS)
IVAL = 13
Terminated because AC load flow converged
with stalled and/or tripped induction ma-
chines
IVAL = 14
Solution not attempted
11.206. STADAT
Use this API routine to return real substation values.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, rval = stadat(ista,string)
Fortran command syntax:
CALL STADAT(ISTA, STRING, RVAL, IERR)
IPLAN command syntax:
CALL STADAT(ISTA, STRING, RVAL, IERR)
Where:
Integer ISTA
Substation number (input).
Character STRING
String indicating the quantity desired (input).
'LATI'
Substation latitude in degrees
'LONG'
Substation longitude in degrees
'SRG'
Substation grounding dc resistance in ohms
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Substation not found; 'RVAL' unchanged
IERR = 2
Invalid value of 'STRING'; 'RVAL' unchanged
11.207. STAINT
Use this API routine to return integer substation values.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, ival = staint(ista, string)
Fortran command syntax:
CALL STAINT(ISTA, STRING, IVAL, IERR)
IPLAN command syntax:
CALL STAINT(ISTA, STRING, IVAL, IERR)
Where:
Integer ISTA
Substation number (input).
Character STRING
String indicating the quantity desired (input).
'NODES'
Number of nodes in the substation
'PARENTS'
Number of parent buses in the substation
'SECTIONS'
Number of bus sections in the substation
'SWDEVS'
Number of switching devices in the substa-
tion
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Substation not found; 'IVAL' unchanged
IERR = 2
Invalid value of 'STRING'; 'IVAL' unchanged
11.208. STANAME
Use this API routine to return a substation's name.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, string = staname(ista)
Fortran command syntax:
CALL STANAME(ISTA, STRING, IERR)
IPLAN command syntax:
CALL STANAME(ISTA, STRING, IERR)
Where:
Integer ISTA
Substation number (input).
Character*40 STRING
Substation name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'STRING' returned
IERR = 1
Substation not found; 'STRING' unchanged
11.209. STANODEINT
Use this API routine to return integer substation values.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, ival = stanodeint(ista, node, string)
Fortran command syntax:
CALL STANODEINT(ISTA, NODE, STRING, IVAL, IERR)
IPLAN command syntax:
CALL STANODEINT(ISTA, NODE, STRING, IVAL, IERR)
Where:
Integer ISTA
Substation number (input).
Integer NODE
Node number (input).
Character STRING
String indicating the quantity desired (input).
'BUS'
Bus number of the bus section to which the
node is connected
'SECTION'
Section number of the bus section to which
the node is connected
'STATUS'
Node status
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Substation not found; 'IVAL' unchanged
IERR = 2
Node not found; 'IVAL' unchanged
IERR = 3
Invalid value of 'STRING'; 'IVAL' unchanged
11.210. STANODENAME
Use this API routine to return the name of a substation node.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, string = stanodename(ista, node)
Fortran command syntax:
CALL STANODENAME(ISTA, NODE, STRING, IERR)
IPLAN command syntax:
CALL STANODENAME(ISTA, NODE, STRING, IERR)
Where:
Integer ISTA
Substation number (input).
Integer NODE
Node number (input).
Character*40 STRING
Node name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'STRING' returned
IERR = 1
Substation not found; 'STRING' unchanged
IERR = 2
Node not found; 'STRING' unchanged
11.211. STAREA
Use this API to restrict 'NXTBUS' to a single area. It must be called after INIBUS / INIBUX / ININAM / ININAX.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = starea(iar)
Fortran command syntax:
CALL STAREA(IAR, IERR)
IPLAN command syntax:
CALL STAREA(IAR, IERR)
Where:
Integer IAR
Area number (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Invalid area number
11.212. STASWDEVDAT
Use this API routine to return real substation switching device values.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, rval = staswdevdat(ista, inode, jnode, id, string)
Fortran command syntax:
CALL STASWDEVDAT(ISTA, INODE, JNODE, ID, STRING, RVAL, IERR)
IPLAN command syntax:
CALL STASWDEVDAT(ISTA, INODE, JNODE, ID, STRING, RVAL, IERR)
Where:
Integer ISTA
substation number (input).
Integer INODE
"from" node number (input).
Integer JNODE
"to" node number (input).
Character*2 ID
switching device identifier (input).
Character STRING
string indicating the quantity desired (input).
'X'
switching device reactance
'RATE1'
switching device first rating
'RATE2'
switching device second rating
'RATE3'
switching device third rating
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
switching device current in amps
'PUCUR'
switching device current in pu
'P'
MW flow at the INODE end
'O_P'
same as P
'Q'
MVAR flow at the INODE end
'O_Q'
same as Q
'MVA'
switching device MVA loading
'O_MVA'
same as MVA
'PCTRT1'
percent current loading of RATE1
'PCTRT2'
percent current loading of RATE2
'PCTRT3'
percent current loading of RATE3
'PCTRT4'
percent current loading of RATE4
'PCTRT5'
percent current loading of RATE5
'PCTRT6'
percent current loading of RATE6
'PCTRT7'
percent current loading of RATE7
'PCTRT8'
percent current loading of RATE8
'PCTRT9'
percent current loading of RATE9
'PCTRT10'
percent current loading of RATE10
'PCTRT11'
percent current loading of RATE11
'PCTRT12'
percent current loading of RATE12
'PCTMV1'
percent MVA loading of RATE1
'PCTMV2'
percent MVA loading of RATE2
'PCTMV3'
percent MVA loading of RATE3
'PCTMV4'
percent MVA loading of RATE4
'PCTMV5'
percent MVA loading of RATE5
'PCTMV6'
percent MVA loading of RATE6
'PCTMV7'
percent MVA loading of RATE7
'PCTMV8'
percent MVA loading of RATE8
'PCTMV9'
percent MVA loading of RATE9
'PCTMV10'
percent MVA loading of RATE10
'PCTMV11'
percent MVA loading of RATE11
'PCTMV12'
percent MVA loading of RATE12
Real RVAL
value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
no error; 'RVAL' returned
IERR = 1
substation not found; 'RVAL' unchanged
IERR = 2
node not found; 'RVAL' unchanged
IERR = 3
switching device not found; 'RVAL' unchanged
IERR = 4
invalid value of 'STRING'; 'RVAL' unchanged
11.213. STASWDEVINT
Use this API routine to return integer substation switching device values.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, ival = staswdevint(ista, inode, jnode, id, string)
Fortran command syntax:
CALL STASWDEVINT(ISTA, INODE, JNODE, ID, STRING, IVAL, IERR)
IPLAN command syntax:
CALL STASWDEVINT(ISTA, INODE, JNODE, ID, STRING, IVAL, IERR)
Where:
Integer ISTA
substation number (input).
Integer INODE
"from" node number (input).
Integer JNODE
"to" node number (input).
Character*2 ID
switching device identifier (input).
Character STRING
string indicating the quantity desired (input).
'TYPE'
switching device type (1 through 3)
'STATUS'
switching device status
'NSTATUS'
switching device normal status
Integer IVAL
value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
no error; 'IVAL' returned
IERR = 1
substation not found; 'IVAL' unchanged
IERR = 2
node not found; 'IVAL' unchanged
IERR = 3
switching device not found; 'IVAL' unchanged
IERR = 4
invalid value of 'STRING'; 'IVAL' unchanged
11.214. STASWDEVNAME
Use this API routine to return the name of a substation switching device.
This API routine was first introduced in release 34.1.0.
Python command syntax:
ierr, string = staswdevname(ista, inode, jnode, id)
Fortran command syntax:
CALL STASWDEVNAME(ISTA, INODE, JNODE, ID, STRING, IERR)
IPLAN command syntax:
CALL STASWDEVNAME(ISTA, INODE, JNODE, ID, STRING, IERR)
Where:
Integer ISTA
substation number (input).
Integer INODE
"from" node number (input).
Integer JNODE
"to" node number (input).
Character*2 ID
switching device identifier (input).
Character*40 STRING
switching device name (output).
Integer IERR
error code (output).
IERR = 0
no error; 'STRING' returned
IERR = 1
substation not found; 'STRING' unchanged
IERR = 2
node not found; 'STRING' unchanged
IERR = 3
switching device not found; 'STRING' un-
changed
11.215. STASWDEVRSETNAME
Use this API routine to return the rating set name of a substation switching device.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, string = staswdevrsetname(ista, inode, jnode, id)
Fortran command syntax:
CALL STASWDEVRSETNAME(ISTA, INODE, JNODE, ID, STRING, IERR)
IPLAN command syntax:
CALL STASWDEVRSETNAME(ISTA, INODE, JNODE, ID, STRING, IERR)
Where:
Integer ISTA
substation number (input).
Integer INODE
"from" node number (input).
Integer JNODE
"to" node number (input).
Character*2 ID
switching device identifier (input).
Character*40 STRING
switching device rating set name (output).
Integer IERR
error code (output).
IERR = 0
no error; 'STRING' returned
IERR = 1
substation not found; 'STRING' unchanged
IERR = 2
node not found; 'STRING' unchanged
IERR = 3
switching device not found; 'STRING' un-
changed
11.216. STBSKV
Use this API to restrict 'NXTBUS' to a single base voltage level. It must be called after INIBUS / INIBUX / INI-
NAM / ININAX.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = stbskv(bskv)
Fortran command syntax:
CALL STBSKV(BSKV, IERR)
IPLAN command syntax:
CALL STBSKV(BSKV, IERR)
Where:
Real BSKV
Base kV level (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Negative base voltage
11.217. STZONE
Use this API to restrict 'NXTBUS' to a single zone. It must be called after INIBUS / INIBUX / ININAM / ININAX.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr = stzone(iar)
Fortran command syntax:
CALL STZONE(IAR, IERR)
IPLAN command syntax:
CALL STZONE(IAR, IERR)
Where:
Integer IAR
Zone number (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
Invalid zone number
11.218. SWD_RATING_DESC
Use this API to get switching device table rating description
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, rdesc = swd_rating_desc (rname)
Fortran command syntax:
CALL SWD_RATING_DESC (RNAME, RDESC, IERR)
IPLAN command syntax:
CALL SWD_RATING_DESC (RNAME, RDESC, IERR)
Where:
Character*40 RNAME
Name of the switching device rating table for which the required
string has to be retrived. (input; no default allowed).
Character RDESC
The Description of the given switching device rating table entry
RNAME that is retrived. (output; blank by default).
Integer IERR
error code (output).
IERR = 0
NO ERROR; 'RDESC', RETURNED
IERR = 9
INVALID RATING TABLE NAME; 'RDESC', DOES
NOT EXIST
11.219. SWD_RATING_DESC_LENGTH
Use this API to get switching device table rating description length
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, ilen = swd_rating_desc_length (rname)
Fortran command syntax:
CALL SWD_RATING_DESC_LENGTH (RNAME, ILEN, IERR)
Where:
Character*40 RNAME
Name of the switching device rating table for which the required
string has to be retrived. (input; no default allowed).
Integer ILEN
length of the description of the given switching device rating table
entry RNAME (output).
Integer IERR
error code (output).
IERR = 0
NO ERROR; 'RDESC', RETURNED
IERR = 9
INVALID RATING TABLE NAME; 'RDESC', DOES
NOT EXIST
11.220. SWD_RATING_NAME_DATA
Use this API to return switching device rating name parameters.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr,strout = swd_rating_name_data(swdratset, strin)
Fortran command syntax:
CALL SWD_RATING_NAME_DATA(SWDRATSET,STRIN,STROUT,IERR)
IPLAN command syntax:
CALL SWD_RATING_NAME_DATA(SWDRATSET,STRIN,STROUT,IERR)
Where:
Integer SWDRATSET
switching device rating name set number (1 through 12) (input).
Character STRIN
(input).
'NAME'
column heading (6 characters).
'TYPE'
type (12 characters).
'UNIT'
unit (3 characters).
'DESC'
description (32 characters).
Character*32 STROUT
character string (output).
Integer IERR
error code (output).
IERR = 0
no error; STROUT' returned
IERR = 1
invalid switching device rating name set num-
ber; 'STROUT' unchanged
IERR = 2
bad value of 'STRIN'; 'STROUT' unchanged
11.221. SWD_RATING_VALUE
Use this API to get a rating from the switching device table rating set
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr,rating = swd_rating_value(rname, ratingnum)
Fortran command syntax:
CALL SWD_RATING_VALUE (RNAME, RATINGNUM, RATING, IERR)
IPLAN command syntax:
CALL SWD_RATING_VALUE (RNAME, RATINGNUM, RATING, IERR)
Where:
Character*40 RNAME
Name of the switching device rating table for which the rating value
has to be retrived. (input; no default allowed).
Integer RATINGNUM
Specify the required rating number. Possible values 1 thru 12. (input;
no default allowed).
Real RATING
The value of rating returned specified by the RNAME and
RATINGNUM. (output; 0.0).
Integer IERR
error code (output).
IERR = 0
NO ERROR; 'RATING', RETURNED
IERR = 9
INVALID RATING TABLE NAME; 'RATING', DOES
NOT EXIST
11.222. SWSBLK
This API routine is obsolete. It has been replaced by the API routine  SWSBLK_2 .
Use this API to return the switched shunt '1' number of steps and step size for block IBLK.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival, v = swsblk(ibus, iblk)
Fortran command syntax:
CALL SWSBLK(IBUS, IBLK, IVAL, V, IERR)
IPLAN command syntax:
CALL SWSBLK(IBUS, IBLK, IVAL, V, IERR)
Where:
Integer IBUS
Bus number (input).
Integer IBLK
Switched shunt block number (input).
Integer IVAL
Number of steps in block 'IBLK' (output).
Real V
Admittance in Mvar per step in block 'IBLK' (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' and 'V' returned
IERR > 0
SWSBLK_2 error code
11.223. SWSBLK_2
Use this API to return data for a specified block of a specified switched shunt.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, istat, nstep, rval = swsblk_2(ibus, id, iblk, string)
Fortran command syntax:
CALL SWSBLK_2(IBUS, ID, IBLK, STRING, ISTAT, NSTEP, RVAL, IERR)
IPLAN command syntax:
CALL SWSBLK_2(IBUS, ID, IBLK, STRING, ISTAT, NSTEP, RVAL, IERR)
Where:
Integer IBUS
Bus number (input).
character*2 ID
Switched shunt identifier (input).
Integer IBLK
Switched shunt block number (1 through 8) (input).
Character STRING
String indicating the switched shunt quantity desired (input).
'BSTEP'
Admittance in Mvar per step in block "IBLK"
'PU_ZSTEP'
Zero sequence admittance in pu per step in
block "IBLK"
'MVAR_ZSTEP'
Zero sequence admittance in Mvar per step in
block "IBLK"
Integer ISTAT
Status of block "IBLK" (output).
Integer NSTEP
Number of steps in block "IBLK" (output).
Real RVAL
Admittance value indicated by STRING, per step in block "IBLK" (out-
put).
Integer IERR
error code (output).
IERR = 0
No error; 'ISTAT', 'NSTEP' and 'RVAL' returned
IERR = 1
Bus not found; 'ISTAT', 'NSTEP' and 'RVAL' un-
changed
IERR = 2
Switched shunt not found; 'ISTAT', 'NSTEP' and
'RVAL' unchanged
IERR = 3
Bad value of 'IBLK'; 'ISTAT', 'NSTEP' and 'RVAL'
unchanged
IERR = 4
Bus type code greater than or equal to 4; 'IS-
TAT', 'NSTEP' and 'RVAL' returned
IERR = 5
Status is 0; 'ISTAT', 'NSTEP' and 'RVAL' returned
IERR = 6
Invalid 'STRING'; 'ISTAT', 'NSTEP' and 'RVAL' un-
changed
IERR = 7
Sequence data not in case when STRING is
'PU_ZSTEP' or 'MVAR_ZSTEP'; 'ISTAT', 'NSTEP'
and 'RVAL' returned
11.224. SWSBLZ
This API routine is obsolete. It has been replaced by the API routine  SWSBLK_2 .
Use this API to return the switched shunt '1' number of steps and zero sequence step size in per unit for
block IBLK.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival, v = swsblz(ibus, iblk)
Fortran command syntax:
CALL SWSBLZ(IBUS, IBLK, IVAL, V, IERR)
IPLAN command syntax:
CALL SWSBLZ(IBUS, IBLK, IVAL, V, IERR)
Where:
Integer IBUS
Bus number (input).
Integer IBLK
Switched shunt block number (input).
Integer IVAL
Number of steps in block 'IBLK' (output).
Real V
Admittance in pu per step in block 'IBLK' (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' and 'V' returned
IERR > 0
SWSBLK_2 error code
11.225. SWSBLZ2
This API routine is obsolete. It has been replaced by the API routine  SWSBLK_2 .
Use this API to return the switched shunt '1' number of steps and zero sequence step size in Mvar for block
IBLK.
This API routine was first introduced in release 33.0.0.
Python command syntax:
ierr, ival, v = swsblz2(ibus, iblk)
Fortran command syntax:
CALL SWSBLZ2(IBUS, IBLK, IVAL, V, IERR)
IPLAN command syntax:
CALL SWSBLZ2(IBUS, IBLK, IVAL, V, IERR)
Where:
Integer IBUS
Bus number (input).
Integer IBLK
Switched shunt block number (input).
Integer IVAL
Number of steps in block 'IBLK' (output).
Real V
Admittance in Mvar per step in block 'IBLK' (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' and 'V' returned
IERR > 0
SWSBLK_2 error code
11.226. SWSBUS
Use this API to return the switched shunt bus and id by switched shunt name.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, ibus, id = swsbus(name)
Fortran command syntax:
CALL SWSBUS(NAME, IBUS, ID, IERR)
IPLAN command syntax:
CALL SWSBUS(NAME, IBUS, ID, IERR)
Where:
Character*40 NAME
String indicating the switched shunt name (input).
Integer IBUS
Bus number (output).
Character*2 ID
switched shunt identifier (output; no default allowed).
Integer IERR
error code (output).
IERR = 0
No error; switched shunt bus and 'ID' returned
IERR = 1
Switched shunt not found
IERR = 2
Switched shunt name is empty
IERR = 3
Bus type code is not 1, 2 or 3; switched shunt
bus and 'ID' returned
IERR = 4
Switched shunt out-of-service; switched
shunt bus and 'ID' returned
11.227. SWSCHR
Use this API to return switched shunt character parameters.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, cval = swschr(ibus, id, string)
Fortran command syntax:
CALL SWSCHR(IBUS, ID, STRING, CVAL, IERR)
IPLAN command syntax:
CALL SWSCHR(IBUS, ID, STRING, CVAL, IERR)
Where:
Integer IBUS
Bus number (input).
character*2 ID
Switched shunt identifier (input).
Character STRING
String indicating the switched shunt quantity desired (input).
'RMIDNT'
Name of regulated VSCDC or FACTS (12 char-
acters).
'SWSNAME'
Name of switched shunt (40 characters).
Character*40 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Bus not found; 'CVAL' unchanged
IERR = 2
Switched shunt not found; 'CVAL' unchanged
IERR = 3
Bad value of 'STRING'; 'CVAL' unchanged
IERR = 4
Bus type code greater than or equal to 4;
'CVAL' returned
IERR = 5
Status is 0; 'CVAL' returned
11.228. SWSDAT
This API routine is obsolete. It has been replaced by the API routine  SWSDAT_2 .
Use this API to return the switched shunt '1' scheduled voltage band.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, vhi, vlo = swsdat(ibus)
Fortran command syntax:
CALL SWSDAT(IBUS, VHI, VLO, IERR)
IPLAN command syntax:
CALL SWSDAT(IBUS, VHI, VLO, IERR)
Where:
Integer IBUS
Bus number (input).
Real VHI
Desired voltage upper limit (output).
Real VLO
Desired voltage lower limit (output).
Integer IERR
error code (output).
IERR = 0
No error; 'VHI' and 'VLO' returned
IERR > 0
SWSDAT_2 error code
11.229. SWSDAT_2
Use this API to return switched shunt real data.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, rval = swsdat_2(ibus, id, string)
Fortran command syntax:
CALL SWSDAT_2(IBUS, ID, STRING, RVAL, IERR)
IPLAN command syntax:
CALL SWSDAT_2(IBUS, ID, STRING, RVAL, IERR)
Where:
Integer IBUS
Bus number (input).
character*2 ID
Switched shunt identifier (input).
Character STRING
String indicating the switched shunt quantity desired (input).
'VSWHI'
Controlled quantity upper limit
'VSWLO'
Controlled quantity lower limit
'RMPCT'
Percentage of total Mvar required to regulate
controlled bus voltage
'BINIT'
Present admittance switched on in Mvar at
unity voltage
'O_BINIT'
Same as 'BINIT' units determined by power
output option
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Switched shunt not found; 'RVAL' unchanged
IERR = 3
Invalid 'STRING'; 'RVAL' unchanged
IERR = 4
Bus type code greater than or equal to 4;
'RVAL' returned
IERR = 5
Status is 0; 'RVAL' returned
11.230. SWSDT1
This API routine is obsolete. It has been replaced by the API routine  SWSDAT_2 .
Use this API to return switched shunt '1' real data.
This API routine was first introduced in release 30.0.0.
Python command syntax:
ierr, rval = swsdt1(ibus, string)
Fortran command syntax:
CALL SWSDT1(IBUS, STRING, RVAL, IERR)
IPLAN command syntax:
CALL SWSDT1(IBUS, STRING, RVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character STRING
String indicating the switched shunt quantity desired (input).
'VSWHI'
Controlled quantity upper limit
'VSWLO'
Controlled quantity lower limit
'RMPCT'
Percentage of total Mvar required to regulate
controlled bus voltage
'BINIT'
Present admittance switched on in Mvar at
unity voltage
'O_BINIT'
Same as 'BINIT' units determined by power
output option
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR > 0
SWSDAT_2 error code
11.231. SWSINT
This API routine is obsolete. It has been replaced by the API routine  SWSINT_2 .
Use this API to return switched shunt '1' integer parameters.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = swsint(ibus, string)
Fortran command syntax:
CALL SWSINT(IBUS, STRING, IVAL, IERR)
IPLAN command syntax:
CALL SWSINT(IBUS, STRING, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character STRING
String indicating the switched shunt quantity desired (input).
'STATION'
Bus IBUS substation number (returned as 0 if
bus IBUS is not in a substation)
'SECTION'
Bus IBUS bus section number (returned as 0 if
bus IBUS is not in a substation)
'NODE'
Number of the node to which the switched
shunt is connected (returned as 0 if bus IBUS
is not in a substation)
'MODE'
Control mode
'STATUS'
Status flag
'ADJM'
Adjustment method
'REMOTE'
Bus number of regulated bus; zero for none
'IREG'
Bus number of regulated bus; zero for none
'NREG'
Node number of regulated node
'BLOCKS'
Number of blocks
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR > 0
SWSINT_2 error code
11.232. SWSINT_2
Use this API to return switched shunt integer parameters.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, ival = swsint_2(ibus, id, string)
Fortran command syntax:
CALL SWSINT_2(IBUS, ID, STRING, IVAL, IERR)
IPLAN command syntax:
CALL SWSINT_2(IBUS, ID, STRING, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
character*2 ID
Switched shunt identifier (input).
Character STRING
String indicating the switched shunt quantity desired (input).
'STATION'
Bus IBUS substation number (returned as 0 if
bus IBUS is not in a substation)
'SECTION'
Bus IBUS bus section number (returned as 0
if bus IBUS is not represented by multiple bus
sections)
'NODE'
Number of the node to which the switched
shunt is connected (returned as 0 if bus IBUS
is not represented by multiple bus sections)
'MODE'
Control mode
'STATUS'
Status flag
'ADJM'
Adjustment method
'REMOTE'
Bus number of regulated bus; zero for none
'IREG'
Bus number of regulated bus; zero for none
'NREG'
Node number of regulated node
'BLOCKS'
Number of blocks
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Switched shunt not found; 'IVAL' unchanged
IERR = 3
Bad value of 'STRING'; 'IVAL' unchanged
IERR = 4
Bus type code greater than or equal to 4;
'IVAL' returned
IERR = 5
Status is 0; 'IVAL' returned
11.233. SWSMIND
This API routine is obsolete. It has been replaced by the API routine  swsmind_2 .
In versions prior to 35.0, this API would return switched shunt model starting array indices
and status. Starting version 35.0, this API is being retained only for reasons of backward compatibility of
python scripts.
Use of this API is not recommended anymore as this will always pick the first switched shunt at a bus.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, ival = swsmind(ibus, string)
Fortran command syntax:
CALL SWSMIND(IBUS, STRING, IVAL, IERR)
IPLAN command syntax:
CALL SWSMIND(IBUS, STRING, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character STRING
String indicating the switched shunt model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect switched shunt sta-
tus. For a model to be called during simula-
tions the switched shunt must be in service
the model's bypassed flag must be not by-
passed
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Switched shunt not in network but in model
tables; 'IVAL' returned
IERR = 2
Switched shunt not in network or in model ta-
bles; 'IVAL' unchanged
IERR = 4
No model in model tables; 'IVAL' unchanged
IERR = 5
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 6
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 7
Bus not found; 'IVAL' unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.234. SWSMIND_2
Use this API to return switched shunt model starting array indices and status.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, ival = swsmind_2(ibus, id, string)
Fortran command syntax:
CALL SWSMIND_2(IBUS, ID, STRING, IVAL, IERR)
IPLAN command syntax:
CALL SWSMIND_2(IBUS, ID, STRING, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
switched shunt identifier (input; blank by default).
Character STRING
String indicating the switched shunt model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect switched shunt sta-
tus. For a model to be called during simula-
tions the switched shunt must be in service
the model's bypassed flag must be not by-
passed
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Switched shunt not in network but in model
tables; 'IVAL' returned
IERR = 2
Switched shunt not in network or in model ta-
bles; 'IVAL' unchanged
IERR = 4
No model in model tables; 'IVAL' unchanged
IERR = 5
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 6
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 7
Bus not found; 'IVAL' unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.235. SWSMNAM
This API routine is obsolete. It has been replaced by the API routine  swsmnam_2 .
In versions prior to 35.0, this API would return switched shunt model name.
Starting version 35.0, this API is being retained only for reasons of backward compatibility of python
scripts.
Use of this API is not recommended anymore as this will always pick the first switched shunt at a bus.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, cval = swsmnam(ibus)
Fortran command syntax:
CALL SWSMNAM(IBUS, CVAL, IERR)
IPLAN command syntax:
CALL SWSMNAM(IBUS, CVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character*16 CVAL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Switched shunt not in network but in model
tables; 'CVAL' returned
IERR = 2
Switched shunt not in network or in model ta-
bles; 'CVAL' unchanged
IERR = 4
No model in model tables; 'CVAL' unchanged
IERR = 7
Bus not found; 'CVAL' unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'CVAL' unchanged
11.236. SWSMNAM_2
Use this API to return switched shunt model name.
This API routine was first introduced in release 35.0.0.
Python command syntax:
ierr, cval = swsmnam_2(ibus,id)
Fortran command syntax:
CALL SWSMNAM_2(IBUS, ID, CVAL, IERR)
IPLAN command syntax:
CALL SWSMNAM_2(IBUS, ID, CVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character*2 ID
switched shunt identifier (input; blank by default).
Character*16 CVAL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Switched shunt not in network but in model
tables; 'CVAL' returned
IERR = 2
Switched shunt not in network or in model ta-
bles; 'CVAL' unchanged
IERR = 4
No model in model tables; 'CVAL' unchanged
IERR = 7
Bus not found; 'CVAL' unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'CVAL' unchanged
11.237. SYSMSM
Use this API to return the total system MVA mismatch.
This API routine was first introduced in release 28.0.0.
Python command syntax:
mva = sysmsm()
Fortran command syntax:
CALL SYSMSM(MVA)
IPLAN command syntax:
CALL SYSMSM(MVA)
Where:
Real MVA
Total system MVA mismatch (output).
11.238. SYSMVA
Use this API to return the system base MVA.
This API routine was first introduced in release 28.0.0.
Python command syntax:
mvabas = sysmva()
Fortran command syntax:
CALL SYSMVA(MVABAS)
IPLAN command syntax:
CALL SYSMVA(MVABAS)
Where:
Real MVABAS
System base MVA (output).
11.239. SYSSWDEVRSETNAM
Use this API to return the rating set name of a system switching device.
This API routine was first introduced in release 36.0.0.
Python command syntax:
ierr, string = sysswdevrsetnam(ibus, jbus, ickt)
Fortran command syntax:
CALL SYSSWDEVRSETNAM(IBUS, JBUS, ICKT, STRING, IERR)
IPLAN command syntax:
CALL SYSSWDEVRSETNAM(IBUS, JBUS, ICKT, STRING, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character ICKT
Circuit identifier (input).
Character*40 STRING
System switching device rating set name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'STRING' returned
IERR = 1
Bus not found; 'STRING' unchanged
IERR = 2
Branch not found; 'STRING' unchanged
IERR = 4
'SYSSWDEVRSETNAM' invalid with multisec-
tion line identifier; 'STRING' unchanged
11.240. SYSTOT
Use this API to return complex system-wide values.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = systot(string)
Fortran command syntax:
CALL SYSTOT(STRING, CMPVAL, IERR)
IPLAN command syntax:
CALL SYSTOT(STRING, P, Q, IERR)
Where:
Character STRING
String indicating the system total desired (input).
'LOAD'
Total system load
'GEN'
Total system generation
'LOSS'
Total system losses; I**2 * (R + jX) for ac
branches
'XFRMAG'
Total power consumed by transformer mag-
netizing admittances
'INDMAC'
Total system induction machine powers
'INDGEN'
Total system induction generator powers
'INDMOT'
Total system induction motor powers
'FACTSH'
Total of FACTS device shunt elements
'BSSHNT'
Total of bus fixed and switched shunt ele-
ments
'LNSHNT'
Total of line shunts and transformer magne-
tizing shunt elements
'ALSHNT'
Total of FACTS device fixed switched line and
transformer magnetizing shunt elements
Real P
Real component of the complex power (output).
Real Q
Reactive component of the complex power (output).
Complex CMPVAL
Complex power (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Bad 'STRING' value; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 2
No in-service buses in case; 'P' and 'Q' or 'CM-
PVAL' unchanged
11.241. TITLDT
Use this API to return the two line case title.
This API routine was first introduced in release 28.0.0.
Python command syntax:
line1, line2 = titldt()
Fortran command syntax:
CALL TITLDT(LINE1, LINE2)
IPLAN command syntax:
CALL TITLDT(LINE1, LINE2)
Where:
Character*60 LINE1
First 60-character line (output).
Character*60 LINE2
Second 60-character line (output).
11.242. TOTBUS
Use this API to return the total number of buses in the working case. Dummy buses of multisection lines
and star point buses of three-winding transformers are included.
This API routine was first introduced in release 28.0.0.
Python command syntax:
n = totbus()
Fortran command syntax:
CALL TOTBUS(N)
IPLAN command syntax:
CALL TOTBUS(N)
Where:
Integer N
Number of buses in the working case. If the working case is empty,
then the number of buses returned is zero (output).
11.243. TR3DAT
Use this API to return three-winding transformer real values.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = tr3dat(ibus, jbus, kbus, ickt, string)
Fortran command syntax:
CALL TR3DAT(IBUS, JBUS, KBUS, ICKT, STRING, RVAL, IERR)
IPLAN command syntax:
CALL TR3DAT(IBUS, JBUS, KBUS, ICKT, STRING, RVAL, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Integer KBUS
Third bus number (input).
Character ICKT
Circuit identifier (input).
Character STRING
String indicating the three-winding transformer quantity desired (in-
put).
'FRACT1'
Fraction of total ownership assigned to the
first owner
'FRACT2'
Fraction of total ownership assigned to the
second owner
'FRACT3'
Fraction of total ownership assigned to the
third owner
'FRACT4'
Fraction of total ownership assigned to the
fourth owner
'VMSTAR'
Star bus voltage magnitude
'ANSTAR'
Star bus voltage angle in degrees
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Three-winding transformer not found; 'RVAL'
unchanged
IERR = 3
Invalid 'STRING'; 'RVAL' unchanged
IERR = 4
Error fetching transformer data; 'RVAL' un-
changed
IERR = 6
With STRING = FRACTn, n > number of own-
ers; 'RVAL' unchanged
11.244. TR3DT2
Use this API to return three-winding transformer complex values.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = tr3dt2(ibus, jbus, kbus, ickt, string)
Fortran command syntax:
CALL TR3DT2(IBUS, JBUS, KBUS, ICKT, STRING, CMPVAL, IERR)
IPLAN command syntax:
CALL TR3DT2(IBUS, JBUS, KBUS, ICKT, STRING, P, Q, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Integer KBUS
Third bus number (input).
Character ICKT
Circuit identifier (input).
Character STRING
String indicating the three-winding transformer quantity desired (in-
put).
'RX1-2'
Measured impedance in per unit between the
winding 1 and 2 buses
'RX2-3'
Measured impedance in per unit between the
winding 2 and 3 buses
'RX3-1'
Measured impedance in per unit between the
winding 3 and 1 buses
'YMAGNT'
Magnetizing admittance in pu
'ZG1', 'ZGRND'
Zero-sequence winding 1 grounding imped-
ance
'Z01'
Zero-sequence winding 1 or winding 1 bus to
winding 2 bus leakage impedance
'ZG2'
Zero-sequence winding 2 grounding imped-
ance
'Z02'
Zero-sequence winding 2 or winding 2 bus to
winding 3 bus leakage impedance
'ZG3'
Zero-sequence winding 3 grounding imped-
ance
'Z03'
Zero-sequence winding 3 or winding 3 bus to
winding 1 bus leakage impedance
'ZNUTRL'
Zero-sequence common neutral grounding
impedance
Real P
Real component of complex value indicated by STRING (output).
Real Q
Reactive component of complex value indicated by STRING (output).
Complex CMPVAL
Complex value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 2
Three-winding transformer not found; 'P' and
'Q' or 'CMPVAL' unchanged
IERR = 3
Invalid 'STRING'; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 4
Error fetching transformer data; 'P' and 'Q' or
'CMPVAL' unchanged
IERR = 5
Sequence data not in case for 'STRING' =
'ZGRND', 'ZG1', 'Z01', 'ZG2', ,'Z02', 'ZG3',
'Z03', or 'ZNUTRL'; 'P' and 'Q' or 'CMPVAL' un-
changed
11.245. TR3INT
Use this API to return three-winding transformer integer values.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = tr3int(ibus, jbus, kbus, ickt, string)
Fortran command syntax:
CALL TR3INT(IBUS, JBUS, KBUS, ICKT, STRING, IVAL, IERR)
IPLAN command syntax:
CALL TR3INT(IBUS, JBUS, KBUS, ICKT, STRING, IVAL, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Integer KBUS
Third bus number (input).
Character ICKT
Circuit identifier (input).
Character STRING
String indicating the three-winding transformer quantity desired (in-
put).
'STATUS'
Three-winding transformer status
'NMETER'
Non-metered bus number
'OWNERS'
Number of owners
'OWN1'
Owner number of first owner
'OWN2'
Owner number of second owner
'OWN3'
Owner number of third owner
'OWN4'
Owner number of fourth owner
'CW'
Winding data I/O code
'CZ'
Impedance data I/O code
'CM'
Magnetizing admittance data I/O code
'CZ0'
Leakage impedance data I/O code
'CZG'
Grounding impedance data I/O code
'CNXCOD'
Winding connection code
'ZADCOD'
Impedance adjustment method code
'STATION_I'
Bus IBUS substation number (returned as 0 if
bus IBUS is not in a substation)
'STATION_J'
Bus JBUS substation number (returned as 0 if
bus JBUS is not in a substation)
'STATION_K'
Bus KBUS substation number (returned as 0 if
bus KBUS is not in a substation)
'SECTION_I'
Bus IBUS bus section number (returned as 0 if
bus IBUS is not in a substation)
'SECTION_J'
Bus JBUS bus section number (returned as 0 if
bus JBUS is not in a substation)
'SECTION_K'
Bus KBUS bus section number (returned as 0
if bus KBUS is not in a substation)
'NODE_I'
Number of the node to which the winding is
connected at the bus IBUS end (returned as 0
if bus IBUS is not in a substation)
'NODE_J'
Number of the node to which the winding is
connected at the bus JBUS end (returned as 0
if bus JBUS is not in a substation)
'NODE_K'
Number of the node to which the winding is
connected at the bus KBUS end (returned as 0
if bus KBUS is not in a substation)
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Three-winding transformer not found; 'IVAL'
unchanged
IERR = 3
Invalid 'STRING'; 'IVAL' unchanged
IERR = 4
Error fetching transformer data; 'IVAL' un-
changed
IERR = 5
Sequence data not in case for 'STRING' =
'CZ0', 'CZG' or 'CNXCOD'; 'IVAL' unchanged
IERR = 6
With 'STRING' = OWNn, n > number of own-
ers; 'IVAL' unchanged
11.246. TR3NAM
Use this API to return three-winding transformer name.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cval = tr3nam(ibus, jbus, kbus, ickt)
Fortran command syntax:
CALL TR3NAM(IBUS, JBUS, KBUS, ICKT, CVAL, IERR)
IPLAN command syntax:
CALL TR3NAM(IBUS, JBUS, KBUS, ICKT, CVAL, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Integer KBUS
Third bus number (input).
Character ICKT
Circuit identifier (input).
Character*40 CVAL
Transformer name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Bus not found; 'CVAL' unchanged
IERR = 2
Three-winding transformer not found; 'CVAL'
unchanged
IERR = 4
Error fetching transformer data; 'CVAL' un-
changed
11.247. TRNDAT
This API routine is obsolete. It has been replaced by the API routine  XFRDAT .
Return transformer Ratio and Angle.
This API routine was first introduced in release 30.3.3.
Python command syntax:
ierr, ratio, angle = trndat(ibus, jbus, ckt)
Fortran command syntax:
CALL TRNDAT(IBUS, JBUS, CKT, RATIO, ANGLE, IERR)
IPLAN command syntax:
CALL TRNDAT(IBUS, JBUS, CKT, RATIO, ANGLE, IERR)
Where:
Integer IBUS
from bus number (input).
Integer JBUS
to bus number (input).
Character*2 CKT
circuit identifier (input).
Real RATIO
tap position (output).
Real ANGLE
phase shift angle, in degrees (output).
Integer IERR
error code (output).
IERR = 0
no error; 'RATIO' and 'ANGLE' returned
IERR = 1
bus not found; 'RATIO' and 'ANGLE' un-
changed
IERR = 2
branch not found; 'RATIO' and 'ANGLE' un-
changed
IERR = 3
branch not a transformer; 'RATIO' and 'ANGLE'
unchanged
11.248. TRXDAT
Use this API to return the inter-area transfer MW.
This API routine was first introduced in release 30.0.0.
Python command syntax:
ierr, rval = trxdat(iar, jar, id)
Fortran command syntax:
CALL TRXDAT(IAR, JAR, ID, RVAL, IERR)
IPLAN command syntax:
CALL TRXDAT(IAR, JAR, ID, RVAL, IERR)
Where:
Integer IAR
From area number (input).
Integer JAR
To area number (input).
Character*1 ID
Inter-area transfer identifier (input).
Real RVAL
Value (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Area number <= 0 or > largest allowable area
number; 'RVAL' unchanged
IERR = 2
Interarea transfer not found; 'RVAL' un-
changed
11.249. TSPFPROFILECHR
Use this API to return string parameters of Time Series Power Flow profile.
This API routine was first introduced in release 35.4.0.
Python command syntax:
ierr, astring = tspfprofilechr(name,string)
Fortran command syntax:
CALL TSPFPROFILECHR(NAME, STRING, ASTRING, IERR)
IPLAN command syntax:
CALL TSPFPROFILECHR(NAME, STRING, ASTRING, IERR)
Where:
Character*160 NAME
Profile name (input).
Character*160 STRING
String indicating name of the string parameter desired. (input).
'ELEMENT'
Element key
'FIELD'
Field key
Character*160 ASTRING
Value indicated by input STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'STRING' returned
IERR = 1
Profile not found; 'STRING' unchanged
11.250. TSPFPROFILECURVECHR
Use this API to return string parameters of Time Series Power Flow profile curve.
This API routine was first introduced in release 35.4.0.
Python command syntax:
ierr, astring = tspfprofilecurvechr(curveid,string)
Fortran command syntax:
CALL TSPFPROFILECURVECHR(CURVEID, STRING, ASTRING, IERR)
IPLAN command syntax:
CALL TSPFPROFILECURVECHR(CURVEID, STRING, ASTRING, IERR)
Where:
Integer CURVEID
Curve ID (input).
Character*160 STRING
String indicating name of the string parameter desired. (input).
'START'
Start time
Character*160 ASTRING
Value indicated by input STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'STRING' returned
IERR = 1
Curveid not found; 'STRING' unchanged
11.251. TSPFPROFILECURVEINT
Use this API to return integer parameters of Time Series Power Flow profile curve.
This API routine was first introduced in release 35.4.0.
Python command syntax:
ierr, ival = tspfprofilecurveint(curveid,string)
Fortran command syntax:
CALL TSPFPROFILECURVEINT(CURVEID, STRING, IVAL, IERR)
IPLAN command syntax:
CALL TSPFPROFILECURVEINT(CURVEID, STRING, IVAL, IERR)
Where:
Integer CURVEID
Curve ID (input).
Character*160 STRING
String indicating name of the integer parameter desired. (input).
'INTERVAL'
Time interval
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Curveid not found; 'IVAL' unchanged
11.252. TSPFPROFILECURVEREAL
Use this API to return real parameters of Time Series Power Flow profile curve.
This API routine was first introduced in release 35.4.0.
Python command syntax:
ierr, rval = tspfprofilecurvereal(curveid,string)
Fortran command syntax:
CALL TSPFPROFILECURVEREAL(CURVEID, STRING, RVAL, IERR)
IPLAN command syntax:
CALL TSPFPROFILECURVEREAL(CURVEID, STRING, RVAL, IERR)
Where:
Integer CURVEID
Curve ID (input).
Character*160 STRING
String indicating name of the real parameter desired. (input).
'INTMULT'
Time Interval Multiplier
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Curveid not found; 'RVAL' unchanged
11.253. TSPFPROFILECURVEVALUE
Use this API to return real parameters of Time Series Power Flow profile data.
This API routine was first introduced in release 35.4.0.
Python command syntax:
ierr, rval = tspfprofilecurvevalue(curvesetid,curvecol,index,string)
Fortran command syntax:
CALL TSPFPROFILECURVEVALUE(CURVESETID,CURVECOL, INDEX, STRING, RVAL, IERR)
IPLAN command syntax:
CALL TSPFPROFILECURVEVALUE(CURVESETID,CURVECOL, INDEX, STRING, RVAL, IERR)
Where:
Integer CURVESETID
Curve Set ID (input).
Integer CURVECOL
Curve Column (input).
Integer INDEX
Index (input).
Character*160 STRING
String indicating name of the real parameter desired. (input).
'VALUE'
Profile value indicated by index
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Curveid not found; 'RVAL' unchanged
11.254. TSPFPROFILEINT
Use this API to return integer parameters of Time Series Power Flow profile.
This API routine was first introduced in release 35.4.0.
Python command syntax:
ierr, ival = tspfprofileint(name,string)
Fortran command syntax:
CALL TSPFPROFILEINT(NAME, STRING, IVAL, IERR)
IPLAN command syntax:
CALL TSPFPROFILEINT(NAME, STRING, IVAL, IERR)
Where:
Character*160 NAME
Profile name (input).
Character*160 STRING
String indicating name of the integer parameter desired. (input).
'MWLIMITS'
Enforce Machine MW Limits
'CURVEID'
Profile Curve Number
'ADJMODE'
Profile Adjustment Mode
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Profile not found; 'IVAL' unchanged
11.255. TSPFPROFILEREAL
Use this API to return real parameters of Time Series Power Flow profile.
This API routine was first introduced in release 35.4.0.
Python command syntax:
ierr, rval = tspfprofilereal(name,string)
Fortran command syntax:
CALL TSPFPROFILEREAL(NAME, STRING, RVAL, IERR)
IPLAN command syntax:
CALL TSPFPROFILEREAL(NAME, STRING, RVAL, IERR)
Where:
Character*160 NAME
Profile name (input).
Character*160 STRING
String indicating name of the real parameter desired. (input).
'OFFSET'
Offset
'SCALEFACTOR'
Scale factor
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Profile not found; 'RVAL' unchanged
11.256. VOLTAGEDROOPDATA
Use this API to return voltage droop control real parameters.
This API routine was first introduced in release 35.3.0.
Python command syntax:
ierr, rval = voltagedroopdata(name, string)
Fortran command syntax:
CALL VOLTAGEDROOPDATA(NAME, STRING, RVAL, IERR)
IPLAN command syntax:
CALL VOLTAGEDROOPDATA(NAME, STRING, RVAL, IERR)
Where:
Character NAME
voltage droop control name (input).
Character STRING
String indicating the voltage droop control quantity desired (input).
'STATUS'
voltage droop control status
'REGBUS'
regulated bus of voltage droop control
Real RVAL
Parameter value (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
voltage droop control 'NAME' not found;
'RVAL' unchanged
IERR = 2
Invalid 'STRING'; 'RVAL' unchanged
11.257. VOLTAGEDROOPINT
Use this API to return voltage droop control integer parameters.
This API routine was first introduced in release 35.3.0.
Python command syntax:
ierr, ival = voltagedroopint(name, string)
Fortran command syntax:
CALL VOLTAGEDROOPINT(NAME, STRING, IVAL, IERR)
IPLAN command syntax:
CALL VOLTAGEDROOPINT(NAME, STRING, IVAL, IERR)
Where:
Character NAME
voltage droop control name (input).
Character STRING
String indicating the voltage droop control quantity desired (input).
'STATUS'
voltage droop control status
'REGBUS'
regulated bus of voltage droop control
'ACTSTATUS'
actual voltage droop control status
'ACTREGBUS'
actual regulated bus of voltage droop control
Integer IVAL
Parameter value (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
voltage droop control 'NAME' not found; 'IVAL'
unchanged
IERR = 2
Invalid 'STRING'; 'IVAL' unchanged
11.258. VSCAUXMIND
Use this API to return the starting array indices and status of auxiliary signal model associated with VSC dc
line for the specified signal index.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, ival = vscauxmind(name, isgndx, string)
Fortran command syntax:
CALL VSCAUXMIND(NAME, ISGNDX, STRING, IVAL, IERR)
IPLAN command syntax:
CALL VSCAUXMIND(NAME, ISGNDX, STRING, IVAL, IERR)
Where:
Character NAME
VSC dc line name (input).
Integer ISGNDX
Auxiliary signal index (input).
Character STRING
String indicating the VSC dc line auxiliary signal model quantity de-
sired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. For a model to be called during simu-
lations the model's bypassed flag must be not
bypassed
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
dc line not in network but auxiliary signal
model in model tables; 'IVAL' returned
IERR = 2
dc line not in network and auxiliary signal
model not in model tables; 'IVAL' unchanged
IERR = 4
No model in model tables for the given auxil-
iary signal index; 'IVAL' unchanged
IERR = 5
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 6
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 9
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.259. VSCAUXMNAM
Use this API to return the auxiliary signal model name associated with a VSC dc line for the specified auxil-
iary signal index.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, cval = vscauxmnam(name, isgndx)
Fortran command syntax:
CALL VSCAUXMNAM(NAME, ISGNDX, CVAL, IERR)
IPLAN command syntax:
CALL VSCAUXMNAM(NAME, ISGNDX, CVAL, IERR)
Where:
Character NAME
VSC dc line name (input).
Integer ISGNDX
Auxiliary signal index (input).
Character*16 CVAL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
dc line not in network but auxiliary signal
model in model tables; 'CVAL' returned
IERR = 2
dc line not in network and auxiliary signal
model not in model tables; 'CVAL' unchanged
IERR = 4
No model in model tables for the given auxil-
iary signal index; 'CVAL' unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'CVAL' unchanged
11.260. VSCCDT
Use this API to return VSC dc line real parameters.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = vsccdt(id, ibus, string)
Fortran command syntax:
CALL VSCCDT(ID, IBUS, STRING, RVAL, IERR)
IPLAN command syntax:
CALL VSCCDT(ID, IBUS, STRING, RVAL, IERR)
Where:
Character ID
VSC dc line name (input).
Integer IBUS
Converter bus number (input).
Character STRING
String indicating the VSC dc line quantity desired (input).
'PAC'
Real power into dc line at converter bus in
MW
'O_PAC'
Same as 'PAC' in units determined by the pow-
er output option setting
'QAC'
Reactive power into dc line at converter bus
in MV
'O_QAC'
Same as 'QAC' in units determined by the
power output option setting
'MVA'
Apparent ac flow into the dc line in MVA
'O_MVA'
Same as 'MVA' in units determined by the
power output option setting
'PCTMVA'
ac loading percent of limit
'ACAMPS'
ac current in amps
'PUCUR'
ac current in pu
'KVDC'
Voltage at controlling converter in kV
'DCCUR'
dc current in amps
'DCSET'
dc setpoint in pu
'ACSET'
ac setpoint in pu
'RDC'
dc line resistance in ohms
Real RVAL
Parameter value (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
VSC dc line 'ID' not found; 'RVAL' unchanged
IERR = 2
Invalid 'STRNG'; 'RVAL' unchanged
IERR = 3
Bus 'IBUS' not a converter of this dc line;
'RVAL' unchanged
IERR = 4
dc line blocked; 'RVAL' returned as 0.0
IERR = 5
No base kV at bus; 'RVAL' returned as the per
unit current
11.261. VSCCIN
Use this API to return VSC dc line converter integer parameters.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = vsccin(id, ibus, string)
Fortran command syntax:
CALL VSCCIN(ID, IBUS, STRING, IVAL, IERR)
IPLAN command syntax:
CALL VSCCIN(ID, IBUS, STRING, IVAL, IERR)
Where:
Character ID
VSC dc line name (input).
Integer IBUS
Converter bus number (input).
Character STRING
String indicating the VSC dc line quantity desired (input).
'DCTYPE'
Converter dc control code
'ACMODE'
Converter ac control mode
'VSREG'
Regulated bus
'NREG'
Regulated node
Integer IVAL
Parameter value (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
VSC dc line 'ID' not found; 'IVAL' unchanged
IERR = 2
Invalid 'STRING'; 'IVAL' unchanged
IERR = 3
Bus 'IBUS' not a converter of this dc line; 'IVAL'
unchanged
11.262. VSCINT
Use this API to return VSC dc line integer parameters.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = vscint(id, string)
Fortran command syntax:
CALL VSCINT(ID, STRING, IVAL, IERR)
IPLAN command syntax:
CALL VSCINT(ID, STRING, IVAL, IERR)
Where:
Character ID
VSC dc line name (input).
Character STRING
String indicating the VSC dc line quantity desired (input).
'CONV1'
Converter 1 bus number
'CONV2'
Converter 2 bus number
'MDC'
Control mode
Integer IVAL
Parameter value (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
VSC dc line 'ID' not found; 'IVAL' unchanged
IERR = 2
Invalid 'STRING'; 'IVAL' unchanged
11.263. VSCMIND
Use this API to return VSC dc line model starting array indices and status.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, ival = vscmind(name, string)
Fortran command syntax:
CALL VSCMIND(NAME, STRING, IVAL, IERR)
IPLAN command syntax:
CALL VSCMIND(NAME, STRING, IVAL, IERR)
Where:
Character NAME
VSC dc line name (input).
Character STRING
String indicating the VSC dc line model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect dc line status. For a
model to be called during simulations the dc
line must be in service the model's bypassed
flag must be not bypassed
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
dc line not in network but in model tables;
'IVAL' returned
IERR = 2
dc line not in network or in model tables;
'IVAL' unchanged
IERR = 4
No model in model tables; 'IVAL' unchanged
IERR = 5
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 6
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 9
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.264. VSCMNAM
Use this API to return VSC dc line model name.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, cval = vscmnam(name)
Fortran command syntax:
CALL VSCMNAM(NAME, CVAL, IERR)
IPLAN command syntax:
CALL VSCMNAM(NAME, CVAL, IERR)
Where:
Character NAME
VSC dc line name (input).
Character*16 CVAL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
dc line not in network but in model tables;
'CVAL' returned
IERR = 2
dc line not in network or in model tables;
'CVAL' unchanged
IERR = 4
No model in model tables; 'CVAL' unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'CVAL' unchanged
11.265. WINDMIND
Use this API to return wind model starting array indices and status.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, ival = windmind(ibus, id, string1, string2)
Fortran command syntax:
CALL WINDMIND(IBUS, ID, STRING1, STRING2, IVAL, IERR)
IPLAN command syntax:
CALL WINDMIND(IBUS, ID, STRING1, STRING2, IVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Machine identifier (input).
Character STRING1
String indicating the type of wind model (input).
'WGEN'
Renewable Generator model
'WELEC'
Renewable Electrical model
'WMECH'
Renewable Mechanical model
'WPICH or WPITCH'
Wind Pitch model
'WAERO'
Wind Aerodynamic model
'WGUST'
Wind Gust Model
'WAUX'
Renewable Auxiliary Signal model
'WTRQ'
Wind Torque Control model
'WWGO'
Renewable Weak Grid model
'WPAUX'
Renewable Paux Control model
Character STRING2
String indicating the plant-related model quantity desired (input).
'CON'
Starting CON index
'STATE'
Starting STATE index
'VAR'
Starting VAR index
'ICON'
Starting ICON index
'NCON'
Number of CON values used by the model
'NSTATE'
Number of STATE values used by the model
'NVAR'
Number of VAR values used by the model
'NICON'
Number of ICON values used by the model
'STATUS'
Bypassed flag: 0 = bypassed; 1 = not by-
passed. Does not reflect machine status. For a
model to be called during simulations the ma-
chine must be in service the type code of the
bus must be 2 and the model's bypassed flag
must be not bypassed
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Machine not in network but in model tables;
'IVAL' returned
IERR = 2
Machine not in network or in model tables;
'IVAL' unchanged
IERR = 3
Invalid value of 'STRING1', 'IVAL' unchanged
IERR = 4
No model of type 'STRING1' for this machine;
'IVAL' unchanged
IERR = 5
Invalid value of 'STRING2'; 'IVAL' unchanged
IERR = 6
Model does not use any of this data type;
'IVAL' = 0 returned
IERR = 9
Dynamics data not present in working memo-
ry; 'IVAL' unchanged
11.266. WINDMNAM
Use this API to return wind model name.
This API routine was first introduced in release 31.0.0.
Python command syntax:
ierr, cval = windmnam(ibus, id, string)
Fortran command syntax:
CALL WINDMNAM(IBUS, ID, STRING, CVAL, IERR)
IPLAN command syntax:
CALL WINDMNAM(IBUS, ID, STRING, CVAL, IERR)
Where:
Integer IBUS
Bus number (input).
Character ID
Machine identifier (input).
Character STRING
String indicating the type of plant-related model (input).
'WGEN'
Renewable Generator model
'WELEC'
Renewable Electrical model
'WMECH'
Renewable Mechanical model
'WPICH or WPITCH'
Wind Pitch model
'WAERO'
Wind Aerodynamic model
'WGUST'
Wind Gust Model
'WAUX'
Renewable Auxiliary Signal model
'WTRQ'
Wind Torque Control model
'WWGO'
Renewable Weak Grid model
'WPAUX'
Renewable Paux Control model
Character*16 CVAL
Model name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Machine not in network but in model tables;
'CVAL' returned
IERR = 2
Machine not in network or in model tables;
'CVAL' unchanged
IERR = 3
Invalid value of 'STRING', 'CVAL' unchanged
IERR = 4
No model of type 'STRING' for this machine;
'CVAL' unchanged
IERR = 9
Dynamics data not present in working memo-
ry; 'CVAL' unchanged
11.267. WNDDAT
Use this API to return three-winding transformer real values for winding connected to bus IBUS.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = wnddat(ibus, jbus, kbus, ickt, string)
Fortran command syntax:
CALL WNDDAT(IBUS, JBUS, KBUS, ICKT, STRING, RVAL, IERR)
IPLAN command syntax:
CALL WNDDAT(IBUS, JBUS, KBUS, ICKT, STRING, RVAL, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Integer KBUS
Third bus number (input).
Character ICKT
Circuit identifier (input).
Character STRING
String indicating the transformer winding quantity desired (input).
'RATEA'
Rating set A
'RATEB'
Rating set B
'RATEC'
Rating set C
'RATE'
Default rating set
'RATIO'
Winding tap ratio
'ANGLE'
Winding phase angle shift in degrees
'SBASE'
Winding MVA base
'NOMV'
Nominal winding voltage
'RMAX'
Ratio or angle high limit
'RMIN'
Ratio or angle low limit
'VMAX'
Controlled quantity high limit
'VMIN'
Controlled quantity low limit
'STEP'
Derived tap step
'CNXANG'
Winding connection angle in degrees
'MVA'
Winding MVA flow
'O_MVA'
Same as 'MVA' in units determined by the
power output option setting
'AMPS'
Winding current in amps
'PUCUR'
Winding current in pu
'PCTRTA'
Percent current loading of RATEA
'PCTRTB'
Percent current loading of RATEB
'PCTRTC'
Percent current loading of RATEC
'PCTMVA'
Percent MVA loading of RATEA
'PCTMVB'
Percent MVA loading of RATEB
'PCTMVC'
Percent MVA loading of RATEC
'PCTCPA'
Percent current or MVA loading (according
to the transformer percent loading units pro-
gram option setting) of RATEA
'PCTCPB'
Percent current or MVA loading (according
to the transformer percent loading units pro-
gram option setting) of RATEB
'PCTCPC'
Percent current or MVA loading (according
to the transformer percent loading units pro-
gram option setting) of RATEC
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Three-winding transformer not found; 'RVAL'
unchanged
IERR = 3
Invalid 'STRING'; 'RVAL' unchanged
IERR = 4
Error fetching transformer data; 'RVAL' un-
changed
IERR = 7
Branch out of service; 'RVAL' returned set to
zero
IERR = 8
No base kV at IBUS; 'RVAL' returned = per unit
current
IERR = 9
Rating is zero; 'RVAL' returned set to zero
11.268. WNDDT2
Use this API to return three-winding transformer complex values for winding connected to bus IBUS.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = wnddt2(ibus, jbus, kbus, ickt, string)
Fortran command syntax:
CALL WNDDT2(IBUS, JBUS, KBUS, ICKT, STRING, CMPVAL, IERR)
IPLAN command syntax:
CALL WNDDT2(IBUS, JBUS, KBUS, ICKT, STRING, P, Q, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Integer KBUS
Third bus number (input).
Character ICKT
Circuit identifier (input).
Character STRING
String indicating the transformer winding quantity desired (input).
'RX'
Winding impedance in per unit
'RXZ'
Zero-sequence winding impedance
'COMPRX'
Compensating impedance
'FLOW'
Complex flow in MW/Mvar
'O_FLOW'
Same as 'FLOW' units determined by power
output option
Real P
Real component of complex value indicated by STRING (output).
Real Q
Reactive component of complex value indicated by STRING (output).
Complex CMPVAL
Complex value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Bus not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 2
Three-winding transformer not found; 'P' and
'Q' or 'CMPVAL' unchanged
IERR = 3
Invalid 'STRING'; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 4
Error fetching transformer data; 'P' and 'Q' or
'CMPVAL' unchanged
IERR = 5
Sequence data not in case for 'STRING' = 'RXZ';
'P' and 'Q' or 'CMPVAL' unchanged
IERR = 7
Branch out of service; 'P' and 'Q' of 0.0 or 'CM-
PVAL' of (0.0,0.0) returned
11.269. WNDINT
Use this API to return three-winding transformer integer values for winding connected to bus IBUS.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = wndint(ibus, jbus, kbus, ickt, string)
Fortran command syntax:
CALL WNDINT(IBUS, JBUS, KBUS, ICKT, STRING, IVAL, IERR)
IPLAN command syntax:
CALL WNDINT(IBUS, JBUS, KBUS, ICKT, STRING, IVAL, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Integer KBUS
Third bus number (input).
Character ICKT
Circuit identifier (input).
Character STRING
String indicating the transformer winding quantity desired (input).
'STATUS'
Status
'CNXCOD'
Winding connection code
'WNDNUM'
Winding number
'ICONT'
Controlled bus number
'SIDCOD'
Controlled bus side code (negative if on wind-
ing 1 side)
'NCONT'
Controlled node number
'TABLE'
Transformer impedance correction table num-
ber (0 if none)
'CNTRL'
Adjustment flag
'CNTRL2'
Transformer adjustment code
'NTPOSN'
Number of tap positions
'TPSTT'
Transformer winding ratio limit code: (-1)
low; (0) regulating; (1) high; (-2) locked
'ANSTT'
Transformer winding angle limit code: (-1)
low; (0) regulating; (1) high; (-2) locked
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Three-winding transformer not found; 'IVAL'
unchanged
IERR = 3
Invalid 'STRING'; 'IVAL' unchanged
IERR = 4
Error fetching transformer data; 'IVAL' un-
changed
IERR = 5
Sequence data not in case for 'STRING' =
'CNXCOD'; 'IVAL' unchanged
11.270. XFRDAT
Use this API to return two-winding transformer real parameters.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, rval = xfrdat(ibus, jbus, ickt, string)
Fortran command syntax:
CALL XFRDAT(IBUS, JBUS, ICKT, STRING, RVAL, IERR)
IPLAN command syntax:
CALL XFRDAT(IBUS, JBUS, ICKT, STRING, RVAL, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character ICKT
Circuit identifier (input).
Character STRING
String indicating the transformer quantity desired (input).
'RATIO'
Winding one off-nominal turns ratio
'RATIO2'
Winding two off-nominal turns ratio
'ANGLE'
Winding one-phase shift angle in degrees
'RMAX'
Winding one ratio or angle upper limit
'RMIN'
Winding one ratio or angle lower limit
'VMAX'
Controlled quantity upper limit
'VMIN'
Controlled quantity lower limit
'STEP'
Winding one ratio or angle step width
'CR'
Real component of load drop compensation
impedance
'CX'
Reactive component of load drop compensa-
tion impedance
'CNXANG'
Winding connection angle in degrees
'SBASE1'
Winding one base MVA
'NOMV1'
Winding one nominal voltage in kV
'NOMV2'
Winding two nominal voltage in kV
'GMAGNT'
Conductance component of transformer
magnetizing admittance in pu
'BMAGNT'
Susceptance component of transformer mag-
netizing admittance in pu
''RG1', 'RGRND''
Grounding resistance at the winding 1 bus
''XG1', 'XGRND''
Grounding reactance at the winding 1 bus
'R01'
Zero sequence leakage resistance connected
to the winding 1 bus
'X01'
Zero sequence leakage reactance connected
to the winding 1 bus
''RG2', 'RGRND2''
Grounding resistance at the winding 2 bus
''XG2', 'XGRND2''
Grounding reactance at the winding 1 bus
'R02'
Zero sequence leakage resistance connected
to the winding 2 bus
'X02'
Zero sequence leakage reactance connected
to the winding 2 bus
'RNUTRL'
Common neutral grounding resistance
'XNUTRL'
Common neutral grounding reactance
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Bus not found; 'RVAL' unchanged
IERR = 2
Branch not found; 'RVAL' unchanged
IERR = 3
Branch not a transformer; 'RVAL' unchanged
IERR = 4
Invalid value of 'STRING'; 'RVAL' unchanged
IERR = 5
Sequence data not in case for STRING =
'RGRND', 'XGRND', 'RGRND2', 'XGRND2', 'RG1',
'XG1', 'R01', 'X01', 'RG2', 'XG2', 'R02', 'X02',
'RNUTRL' or 'XNUTRL'; 'RVAL' unchanged
11.271. XFRINT
Use this API to return two-winding transformer integer parameters.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, ival = xfrint(ibus, jbus, ickt, string)
Fortran command syntax:
CALL XFRINT(IBUS, JBUS, ICKT, STRING, IVAL, IERR)
IPLAN command syntax:
CALL XFRINT(IBUS, JBUS, ICKT, STRING, IVAL, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character ICKT
Circuit identifier (input).
Character STRING
String indicating the transformer quantity desired (input).
'ICONT'
Controlled bus number
'NCONT'
Controlled node number
'SIDCOD'
Controlled bus side code (negative if on the
winding 1 side)
'TAPPED'
Tapped side bus number
'GCIBUS'
Bus IBUS old grounding code (derived from
CNXCOD)
'GCJBUS'
Bus JBUS old grounding code (derived from
CNXCOD)
'TABLE'
Transformer impedance correction table num-
ber (0 if none)
'CNTRL'
Adjustment enable flag
'CNTRL2'
Transformer adjustment code
'NTPOSN'
Number of tap positions
'CNXCOD'
Connection code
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
'TPSTT'
Transformer winding one ratio limit code: (-1)
low; (0) regulating; (1) high; (-2) locked; (-3)
controlling dc line
'ANSTT'
Transformer winding one angle limit code:
(-1) low; (0) regulating; (1) high; (-2) locked
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Bus not found; 'IVAL' unchanged
IERR = 2
Branch not found; 'IVAL' unchanged
IERR = 3
Branch not a transformer; 'IVAL' unchanged
IERR = 4
Invalid value of 'STRING'; 'IVAL' unchanged
IERR = 5
Sequence data not in case for STRING = 'CNX-
COD', 'CZ0', 'CZG', 'GCIBUS' or 'GCJBUS'; IVAL
unchanged
IERR = 6
Connection code is 6 or greater for STRING =
'GCIBUS' or 'GCJBUS'; IVAL unchanged
11.272. XFRNAM
Use this API to return two-winding transformer name.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, string = xfrnam(ibus, jbus, ickt)
Fortran command syntax:
CALL XFRNAM(IBUS, JBUS, ICKT, STRING, IERR)
IPLAN command syntax:
CALL XFRNAM(IBUS, JBUS, ICKT, STRING, IERR)
Where:
Integer IBUS
From bus number (input).
Integer JBUS
To bus number (input).
Character ICKT
Circuit identifier (input).
Character*40 STRING
Transformer name (output).
Integer IERR
error code (output).
IERR = 0
No error; 'STRING' returned
IERR = 1
Bus not found; 'STRING' unchanged
IERR = 2
Transformer not found; 'STRING' unchanged
IERR = 3
Branch not a transformer; 'STRING' un-
changed
11.273. ZNDAT
Use this API to return zone totals.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = zndat(iar, string)
Fortran command syntax:
CALL ZNDAT(IAR, STRING, CMPVAL, IERR)
IPLAN command syntax:
CALL ZNDAT(IAR, STRING, P, Q, IERR)
Where:
Integer IAR
Zone number (input).
Character STRING
String indicating the zone total desired (input).
'LOAD'
Total zone load by bus zone assignment (net
of load plus in-service distributed generation
on load feeder)
'LOADLD'
Total zone load by load zone assignment
'LDGN'
Total distributed generation on load feeder by
bus zone assignment
'LDGNLD'
Total distributed generation on load feeder by
load zone assignment
'GEN'
Total zone generation
'LOSS'
Total zone losses; I**2 * (R + jX) for ac
branches with non-metered end in the zone
'XFRMAG'
Magnetizing admittance powers for trans-
formers with winding 1 bus in the zone
'LNSHNT'
Powers flowing into line shunts of non-trans-
former branches with non-metered end in the
zone
'CHARGE'
Powers flowing from line charging of non-
transformer branches with non-metered end
in the zone
'INT'
Net zone interchange
'INDMAC'
Total zone induction machine powers by bus
zone assignment
'INDMACMC'
Total zone induction machine powers by ma-
chine zone assignment
'INDGEN'
Total zone induction generator powers by bus
zone assignment
'INDGENMC'
Total zone induction generator powers by ma-
chine zone assignment
'INDMOT'
Total zone induction motor powers by bus
zone assignment
'INDMOTMC'
Total zone induction motor powers by ma-
chine zone assignment
Real P
Real component of the desired complex power (output).
Real Q
Reactive component of the desired complex power (output).
Complex CMPVAL
Desired complex power (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Zone number < 0 or > largest allowable zone
number; 'P' and 'Q' or 'CMPVAL' unchanged
IERR = 2
No in-service buses with in-service loads (for
'LOAD'), no in-service loads (for 'LOADLD'), no
type 2 or type 3 buses (for 'GEN'), no branch-
es (for LOSS'), or no ties (for 'INT') in zone; 'P'
and 'Q' or 'CMPVAL' unchanged
IERR = 3
Zone not found; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 4
Bad 'STRING' value; 'P' and 'Q' or 'CMPVAL' un-
changed
11.274. ZNITOJ
Use this API to return the interchange between two zones.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cmpval = znitoj(iar, jar)
Fortran command syntax:
CALL ZNITOJ(IAR, JAR, CMPVAL, IERR)
IPLAN command syntax:
CALL ZNITOJ(IAR, JAR, P, Q, IERR)
Where:
Integer IAR
From zone number (input).
Integer JAR
To zone number (input).
Real P
Real component of the complex interchange
Real Q
Reactive component of the complex interchange
Complex CMPVAL
Complex interchange (output).
Integer IERR
error code (output).
IERR = 0
No error; 'P' and 'Q' or 'CMPVAL' returned
IERR = 1
Zone number <= 0 or > largest allowable
zone number; 'P' and 'Q' or 'CMPVAL' un-
changed
IERR = 2
No in-service branches between zones; 'P' and
'Q' or 'CMPVAL' unchanged
IERR = 3
Zone not found; 'P' and 'Q' or 'CMPVAL' un-
changed
11.275. ZONNAM
Use this API to return the zone name.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, cval = zonnam(iar)
Fortran command syntax:
CALL ZONNAM(IAR, CVAL, IERR)
IPLAN command syntax:
CALL ZONNAM(IAR, CVAL, IERR)
Where:
Integer IAR
Zone number (input).
Character*12 CVAL
Zone name (output).
Integer IERR
error code (output).
IERR = 0
No error, 'CVAL' is returned
IERR = 1
Zone number <= 0 or > largest allowable
zone number; 'CVAL' is unchanged
IERR = 2
Zone not found; 'CVAL' is unchanged
11.276. ZONNUM
Use this API to return the zone number.
This API routine was first introduced in release 28.0.0.
Python command syntax:
ierr, iar = zonnum(string)
Fortran command syntax:
CALL ZONNUM(IAR, STRING, IERR)
IPLAN command syntax:
CALL ZONNUM(IAR, STRING, IERR)
Where:
Integer IAR
Zone number (integer (output).
Character STRING
Zone name (string (input).
Integer IERR
error code (output).
IERR = 0
No error, 'IAR' is returned
IERR = 1
Zone with name 'STRING' not found
IERR > 1
Multiple zones with the name 'STRING' found,
'IAR' returned as lowest number of these
11.277. ZONUSE
Use this API to indicate whether a zone is in use.
This API routine was first introduced in release 30.0.0.
Python command syntax:
ival = zonuse(iar)
Fortran command syntax:
CALL ZONUSE(IAR, IVAL)
IPLAN command syntax:
CALL ZONUSE(IAR, IVAL)
Where:
Integer IAR
Zone number (input).
Integer IVAL
Zone status (output).
IVAL = -1
Zone number <= 0 or > largest allowable
zone number.
IVAL = 0
If no equipment is assigned to zone IAR.
IVAL = 1
If any equipment is assigned to zone IAR.
Chapter 12
Extension Data Access
This chapter defines API routines that are used to retrieve and set extension data for a single element (e.g.,
bus, branch, area, etc.) in the PSS®E engine.
These routines do not record themselves when called with recording enabled.
12.1. GET_EXT_ACLINE_CHAR
Use this API to get ac line character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_acline_char(ibus, jbus, ckt, string)
Fortran command syntax:
CALL GET_EXT_ACLINE_CHAR(IBUS, JBUS, CKT, STRING, CVAL, IERR)
Where:
Integer IBUS
ACLINE ibus (input).
Integer JBUS
ACLINE jbus (input).
Character CKT
ACLINE ckt (input).
Character STRING
String indicating the extension ACLINE field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.2. GET_EXT_ACLINE_INT
Use this API to get ac line integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_acline_int(ibus, jbus, ckt, string)
Fortran command syntax:
CALL GET_EXT_ACLINE_INT(IBUS, JBUS, CKT, STRING, IVAL, IERR)
Where:
Integer IBUS
ACLINE ibus (input).
Integer JBUS
ACLINE jbus (input).
Character CKT
ACLINE ckt (input).
Character STRING
String indicating the extension ACLINE field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.3. GET_EXT_ACLINE_LOGICAL
Use this API to get ac line logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_acline_logical(ibus, jbus, ckt, string)
Fortran command syntax:
CALL GET_EXT_ACLINE_LOGICAL(IBUS, JBUS, CKT, STRING, LVAL, IERR)
Where:
Integer IBUS
ACLINE ibus (input).
Integer JBUS
ACLINE jbus (input).
Character CKT
ACLINE ckt (input).
Character STRING
String indicating the extension ACLINE field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.4. GET_EXT_ACLINE_REAL
Use this API to get ac line real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_acline_real(ibus, jbus, ckt, string)
Fortran command syntax:
CALL GET_EXT_ACLINE_REAL(IBUS, JBUS, CKT, STRING, RVAL, IERR)
Where:
Integer IBUS
ACLINE ibus (input).
Integer JBUS
ACLINE jbus (input).
Character CKT
ACLINE ckt (input).
Character STRING
String indicating the extension ACLINE field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.5. GET_EXT_AREA_CHAR
Use this API to get area character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_area_char(iarea, string)
Fortran command syntax:
CALL GET_EXT_AREA_CHAR(IAREA, STRING, CVAL, IERR)
Where:
Integer IAREA
AREA iarea (input).
Character STRING
String indicating the extension AREA field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.6. GET_EXT_AREA_INT
Use this API to get area integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_area_int(iarea, string)
Fortran command syntax:
CALL GET_EXT_AREA_INT(IAREA, STRING, IVAL, IERR)
Where:
Integer IAREA
AREA iarea (input).
Character STRING
String indicating the extension AREA field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.7. GET_EXT_AREA_LOGICAL
Use this API to get area logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_area_logical(iarea, string)
Fortran command syntax:
CALL GET_EXT_AREA_LOGICAL(IAREA, STRING, LVAL, IERR)
Where:
Integer IAREA
AREA iarea (input).
Character STRING
String indicating the extension AREA field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.8. GET_EXT_AREA_REAL
Use this API to get area real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_area_real(iarea, string)
Fortran command syntax:
CALL GET_EXT_AREA_REAL(IAREA, STRING, RVAL, IERR)
Where:
Integer IAREA
AREA iarea (input).
Character STRING
String indicating the extension AREA field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.9. GET_EXT_BUS_CHAR
Use this API to get bus character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_bus_char(ibus, string)
Fortran command syntax:
CALL GET_EXT_BUS_CHAR(IBUS, STRING, CVAL, IERR)
Where:
Integer IBUS
BUS ibus (input).
Character STRING
String indicating the extension BUS field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.10. GET_EXT_BUS_INT
Use this API to get bus integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_bus_int(ibus, string)
Fortran command syntax:
CALL GET_EXT_BUS_INT(IBUS, STRING, IVAL, IERR)
Where:
Integer IBUS
BUS ibus (input).
Character STRING
String indicating the extension BUS field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.11. GET_EXT_BUS_LOGICAL
Use this API to get bus logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_bus_logical(ibus, string)
Fortran command syntax:
CALL GET_EXT_BUS_LOGICAL(IBUS, STRING, LVAL, IERR)
Where:
Integer IBUS
BUS ibus (input).
Character STRING
String indicating the extension BUS field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.12. GET_EXT_BUS_REAL
Use this API to get bus real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_bus_real(ibus, string)
Fortran command syntax:
CALL GET_EXT_BUS_REAL(IBUS, STRING, RVAL, IERR)
Where:
Integer IBUS
BUS ibus (input).
Character STRING
String indicating the extension BUS field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.13. GET_EXT_CHAR
Use this API to get character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_char(tblname, string, irow)
Fortran command syntax:
CALL GET_EXT_CHAR(TBLNAME, STRING, IROW, CVAL, IERR)
Where:
Character TBLNAME
Extension table name (input).
Character STRING
String indicating the extension field desired (input).
Integer IROW
Row index of desired data item (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 5
Data table row index 'IROW' out-of-bounds;
'IVAL' not set
12.14. GET_EXT_FACTS_CHAR
Use this API to get facts device character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_facts_char(name, string)
Fortran command syntax:
CALL GET_EXT_FACTS_CHAR(NAME, STRING, CVAL, IERR)
Where:
Character NAME
FACTS name (input).
Character STRING
String indicating the extension FACTS field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.15. GET_EXT_FACTS_INT
Use this API to get facts device integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_facts_int(name, string)
Fortran command syntax:
CALL GET_EXT_FACTS_INT(NAME, STRING, IVAL, IERR)
Where:
Character NAME
FACTS name (input).
Character STRING
String indicating the extension FACTS field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.16. GET_EXT_FACTS_LOGICAL
Use this API to get facts device logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_facts_logical(name, string)
Fortran command syntax:
CALL GET_EXT_FACTS_LOGICAL(NAME, STRING, LVAL, IERR)
Where:
Character NAME
FACTS name (input).
Character STRING
String indicating the extension FACTS field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.17. GET_EXT_FACTS_REAL
Use this API to get facts device real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_facts_real(name, string)
Fortran command syntax:
CALL GET_EXT_FACTS_REAL(NAME, STRING, RVAL, IERR)
Where:
Character NAME
FACTS name (input).
Character STRING
String indicating the extension FACTS field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.18. GET_EXT_FIXSHUNT_CHAR
Use this API to get fixed shunt character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_fixshunt_char(ibus, shntid, string)
Fortran command syntax:
CALL GET_EXT_FIXSHUNT_CHAR(IBUS, SHNTID, STRING, CVAL, IERR)
Where:
Integer IBUS
FIXSHUNT ibus (input).
Character SHNTID
FIXSHUNT shntid (input).
Character STRING
String indicating the extension FIXSHUNT field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.19. GET_EXT_FIXSHUNT_INT
Use this API to get fixed shunt integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_fixshunt_int(ibus, shntid, string)
Fortran command syntax:
CALL GET_EXT_FIXSHUNT_INT(IBUS, SHNTID, STRING, IVAL, IERR)
Where:
Integer IBUS
FIXSHUNT ibus (input).
Character SHNTID
FIXSHUNT shntid (input).
Character STRING
String indicating the extension FIXSHUNT field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.20. GET_EXT_FIXSHUNT_LOGICAL
Use this API to get fixed shunt logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_fixshunt_logical(ibus, shntid, string)
Fortran command syntax:
CALL GET_EXT_FIXSHUNT_LOGICAL(IBUS, SHNTID, STRING, LVAL, IERR)
Where:
Integer IBUS
FIXSHUNT ibus (input).
Character SHNTID
FIXSHUNT shntid (input).
Character STRING
String indicating the extension FIXSHUNT field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.21. GET_EXT_FIXSHUNT_REAL
Use this API to get fixed shunt real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_fixshunt_real(ibus, shntid, string)
Fortran command syntax:
CALL GET_EXT_FIXSHUNT_REAL(IBUS, SHNTID, STRING, RVAL, IERR)
Where:
Integer IBUS
FIXSHUNT ibus (input).
Character SHNTID
FIXSHUNT shntid (input).
Character STRING
String indicating the extension FIXSHUNT field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.22. GET_EXT_GENERATOR_CHAR
Use this API to get generator character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_generator_char(ibus, machid, string)
Fortran command syntax:
CALL GET_EXT_GENERATOR_CHAR(IBUS, MACHID, STRING, CVAL, IERR)
Where:
Integer IBUS
GENERATOR ibus (input).
Character MACHID
GENERATOR machid (input).
Character STRING
String indicating the extension GENERATOR field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.23. GET_EXT_GENERATOR_INT
Use this API to get generator integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_generator_int(ibus, machid, string)
Fortran command syntax:
CALL GET_EXT_GENERATOR_INT(IBUS, MACHID, STRING, IVAL, IERR)
Where:
Integer IBUS
GENERATOR ibus (input).
Character MACHID
GENERATOR machid (input).
Character STRING
String indicating the extension GENERATOR field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.24. GET_EXT_GENERATOR_LOGICAL
Use this API to get generator logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_generator_logical(ibus, machid, string)
Fortran command syntax:
CALL GET_EXT_GENERATOR_LOGICAL(IBUS, MACHID, STRING, LVAL, IERR)
Where:
Integer IBUS
GENERATOR ibus (input).
Character MACHID
GENERATOR machid (input).
Character STRING
String indicating the extension GENERATOR field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.25. GET_EXT_GENERATOR_REAL
Use this API to get generator real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_generator_real(ibus, machid, string)
Fortran command syntax:
CALL GET_EXT_GENERATOR_REAL(IBUS, MACHID, STRING, RVAL, IERR)
Where:
Integer IBUS
GENERATOR ibus (input).
Character MACHID
GENERATOR machid (input).
Character STRING
String indicating the extension GENERATOR field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.26. GET_EXT_GNE_CHAR
Use this API to get general network element device character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_gne_char(name, string)
Fortran command syntax:
CALL GET_EXT_GNE_CHAR(NAME, STRING, CVAL, IERR)
Where:
Character NAME
GNE name (input).
Character STRING
String indicating the extension GNE field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.27. GET_EXT_GNE_INT
Use this API to get general network element device integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_gne_int(name, string)
Fortran command syntax:
CALL GET_EXT_GNE_INT(NAME, STRING, IVAL, IERR)
Where:
Character NAME
GNE name (input).
Character STRING
String indicating the extension GNE field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.28. GET_EXT_GNE_LOGICAL
Use this API to get general network element device logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_gne_logical(name, string)
Fortran command syntax:
CALL GET_EXT_GNE_LOGICAL(NAME, STRING, LVAL, IERR)
Where:
Character NAME
GNE name (input).
Character STRING
String indicating the extension GNE field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.29. GET_EXT_GNE_REAL
Use this API to get general network element device real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_gne_real(name, string)
Fortran command syntax:
CALL GET_EXT_GNE_REAL(NAME, STRING, RVAL, IERR)
Where:
Character NAME
GNE name (input).
Character STRING
String indicating the extension GNE field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.30. GET_EXT_IATRANS_CHAR
Use this API to get inter-area transfer character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_iatrans_char(arfrom, arto, trid, string)
Fortran command syntax:
CALL GET_EXT_IATRANS_CHAR(ARFROM, ARTO, TRID, STRING, CVAL, IERR)
Where:
Integer ARFROM
IATRANS arfrom (input).
Integer ARTO
IATRANS arto (input).
Character TRID
IATRANS trid (input).
Character STRING
String indicating the extension IATRANS field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.31. GET_EXT_IATRANS_INT
Use this API to get inter-area transfer integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_iatrans_int(arfrom, arto, trid, string)
Fortran command syntax:
CALL GET_EXT_IATRANS_INT(ARFROM, ARTO, TRID, STRING, IVAL, IERR)
Where:
Integer ARFROM
IATRANS arfrom (input).
Integer ARTO
IATRANS arto (input).
Character TRID
IATRANS trid (input).
Character STRING
String indicating the extension IATRANS field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.32. GET_EXT_IATRANS_LOGICAL
Use this API to get inter-area transfer logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_iatrans_logical(arfrom, arto, trid, string)
Fortran command syntax:
CALL GET_EXT_IATRANS_LOGICAL(ARFROM, ARTO, TRID, STRING, LVAL, IERR)
Where:
Integer ARFROM
IATRANS arfrom (input).
Integer ARTO
IATRANS arto (input).
Character TRID
IATRANS trid (input).
Character STRING
String indicating the extension IATRANS field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.33. GET_EXT_IATRANS_REAL
Use this API to get inter-area transfer real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_iatrans_real(arfrom, arto, trid, string)
Fortran command syntax:
CALL GET_EXT_IATRANS_REAL(ARFROM, ARTO, TRID, STRING, RVAL, IERR)
Where:
Integer ARFROM
IATRANS arfrom (input).
Integer ARTO
IATRANS arto (input).
Character TRID
IATRANS trid (input).
Character STRING
String indicating the extension IATRANS field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.34. GET_EXT_INDMACH_CHAR
Use this API to get induction machine character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_indmach_char(ibus, imid, string)
Fortran command syntax:
CALL GET_EXT_INDMACH_CHAR(IBUS, IMID, STRING, CVAL, IERR)
Where:
Integer IBUS
INDMACH ibus (input).
Character IMID
INDMACH imid (input).
Character STRING
String indicating the extension INDMACH field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.35. GET_EXT_INDMACH_INT
Use this API to get induction machine integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_indmach_int(ibus, imid, string)
Fortran command syntax:
CALL GET_EXT_INDMACH_INT(IBUS, IMID, STRING, IVAL, IERR)
Where:
Integer IBUS
INDMACH ibus (input).
Character IMID
INDMACH imid (input).
Character STRING
String indicating the extension INDMACH field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.36. GET_EXT_INDMACH_LOGICAL
Use this API to get induction machine logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_indmach_logical(ibus, imid, string)
Fortran command syntax:
CALL GET_EXT_INDMACH_LOGICAL(IBUS, IMID, STRING, LVAL, IERR)
Where:
Integer IBUS
INDMACH ibus (input).
Character IMID
INDMACH imid (input).
Character STRING
String indicating the extension INDMACH field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.37. GET_EXT_INDMACH_REAL
Use this API to get induction machine real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_indmach_real(ibus, imid, string)
Fortran command syntax:
CALL GET_EXT_INDMACH_REAL(IBUS, IMID, STRING, RVAL, IERR)
Where:
Integer IBUS
INDMACH ibus (input).
Character IMID
INDMACH imid (input).
Character STRING
String indicating the extension INDMACH field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.38. GET_EXT_INT
Use this API to get integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_int(tblname, string, irow)
Fortran command syntax:
CALL GET_EXT_INT(TBLNAME, STRING, IROW, IVAL, IERR)
Where:
Character TBLNAME
Extension table name (input).
Character STRING
String indicating the extension field desired (input).
Integer IROW
Row index of desired data item (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 5
Data table row index 'IROW' out-of-bounds;
'IVAL' not set
12.39. GET_EXT_LOAD_CHAR
Use this API to get load character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_load_char(ibus, loadid, string)
Fortran command syntax:
CALL GET_EXT_LOAD_CHAR(IBUS, LOADID, STRING, CVAL, IERR)
Where:
Integer IBUS
LOAD ibus (input).
Character LOADID
LOAD loadid (input).
Character STRING
String indicating the extension LOAD field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.40. GET_EXT_LOAD_INT
Use this API to get load integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_load_int(ibus, loadid, string)
Fortran command syntax:
CALL GET_EXT_LOAD_INT(IBUS, LOADID, STRING, IVAL, IERR)
Where:
Integer IBUS
LOAD ibus (input).
Character LOADID
LOAD loadid (input).
Character STRING
String indicating the extension LOAD field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.41. GET_EXT_LOAD_LOGICAL
Use this API to get load logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_load_logical(ibus, loadid, string)
Fortran command syntax:
CALL GET_EXT_LOAD_LOGICAL(IBUS, LOADID, STRING, LVAL, IERR)
Where:
Integer IBUS
LOAD ibus (input).
Character LOADID
LOAD loadid (input).
Character STRING
String indicating the extension LOAD field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.42. GET_EXT_LOAD_REAL
Use this API to get load real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_load_real(ibus, loadid, string)
Fortran command syntax:
CALL GET_EXT_LOAD_REAL(IBUS, LOADID, STRING, RVAL, IERR)
Where:
Integer IBUS
LOAD ibus (input).
Character LOADID
LOAD loadid (input).
Character STRING
String indicating the extension LOAD field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.43. GET_EXT_LOGICAL
Use this API to get logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_logical(tblname, string, irow)
Fortran command syntax:
CALL GET_EXT_LOGICAL(TBLNAME, STRING, IROW, LVAL, IERR)
Where:
Character TBLNAME
Extension table name (input).
Character STRING
String indicating the extension field desired (input).
Integer IROW
Row index of desired data item (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 5
Data table row index 'IROW' out-of-bounds;
'LVAL' not set
12.44. GET_EXT_MSLINE_CHAR
Use this API to get multi-section line character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_msline_char(ibus, jbus, mslid, string)
Fortran command syntax:
CALL GET_EXT_MSLINE_CHAR(IBUS, JBUS, MSLID, STRING, CVAL, IERR)
Where:
Integer IBUS
MSLINE ibus (input).
Integer JBUS
MSLINE jbus (input).
Character MSLID
MSLINE mslid (input).
Character STRING
String indicating the extension MSLINE field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.45. GET_EXT_MSLINE_INT
Use this API to get multi-section line integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_msline_int(ibus, jbus, mslid, string)
Fortran command syntax:
CALL GET_EXT_MSLINE_INT(IBUS, JBUS, MSLID, STRING, IVAL, IERR)
Where:
Integer IBUS
MSLINE ibus (input).
Integer JBUS
MSLINE jbus (input).
Character MSLID
MSLINE mslid (input).
Character STRING
String indicating the extension MSLINE field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.46. GET_EXT_MSLINE_LOGICAL
Use this API to get multi-section line logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_msline_logical(ibus, jbus, mslid, string)
Fortran command syntax:
CALL GET_EXT_MSLINE_LOGICAL(IBUS, JBUS, MSLID, STRING, LVAL, IERR)
Where:
Integer IBUS
MSLINE ibus (input).
Integer JBUS
MSLINE jbus (input).
Character MSLID
MSLINE mslid (input).
Character STRING
String indicating the extension MSLINE field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.47. GET_EXT_MSLINE_REAL
Use this API to get multi-section line real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_msline_real(ibus, jbus, mslid, string)
Fortran command syntax:
CALL GET_EXT_MSLINE_REAL(IBUS, JBUS, MSLID, STRING, RVAL, IERR)
Where:
Integer IBUS
MSLINE ibus (input).
Integer JBUS
MSLINE jbus (input).
Character MSLID
MSLINE mslid (input).
Character STRING
String indicating the extension MSLINE field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.48. GET_EXT_NTERMDC_CHAR
Use this API to get multi-terminal dc line character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_ntermdc_char(name, string)
Fortran command syntax:
CALL GET_EXT_NTERMDC_CHAR(NAME, STRING, CVAL, IERR)
Where:
Character NAME
NTERMDC name (input).
Character STRING
String indicating the extension NTERMDC field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.49. GET_EXT_NTERMDC_INT
Use this API to get multi-terminal dc line integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_ntermdc_int(name, string)
Fortran command syntax:
CALL GET_EXT_NTERMDC_INT(NAME, STRING, IVAL, IERR)
Where:
Character NAME
NTERMDC name (input).
Character STRING
String indicating the extension NTERMDC field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.50. GET_EXT_NTERMDC_LOGICAL
Use this API to get multi-terminal dc line logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_ntermdc_logical(name, string)
Fortran command syntax:
CALL GET_EXT_NTERMDC_LOGICAL(NAME, STRING, LVAL, IERR)
Where:
Character NAME
NTERMDC name (input).
Character STRING
String indicating the extension NTERMDC field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.51. GET_EXT_NTERMDC_REAL
Use this API to get multi-terminal dc line real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_ntermdc_real(name, string)
Fortran command syntax:
CALL GET_EXT_NTERMDC_REAL(NAME, STRING, RVAL, IERR)
Where:
Character NAME
NTERMDC name (input).
Character STRING
String indicating the extension NTERMDC field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.52. GET_EXT_OWNER_CHAR
Use this API to get owner character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_owner_char(iowner, string)
Fortran command syntax:
CALL GET_EXT_OWNER_CHAR(IOWNER, STRING, CVAL, IERR)
Where:
Integer IOWNER
OWNER iowner (input).
Character STRING
String indicating the extension OWNER field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.53. GET_EXT_OWNER_INT
Use this API to get owner integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_owner_int(iowner, string)
Fortran command syntax:
CALL GET_EXT_OWNER_INT(IOWNER, STRING, IVAL, IERR)
Where:
Integer IOWNER
OWNER iowner (input).
Character STRING
String indicating the extension OWNER field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.54. GET_EXT_OWNER_LOGICAL
Use this API to get owner logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_owner_logical(iowner, string)
Fortran command syntax:
CALL GET_EXT_OWNER_LOGICAL(IOWNER, STRING, LVAL, IERR)
Where:
Integer IOWNER
OWNER iowner (input).
Character STRING
String indicating the extension OWNER field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.55. GET_EXT_OWNER_REAL
Use this API to get owner real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_owner_real(iowner, string)
Fortran command syntax:
CALL GET_EXT_OWNER_REAL(IOWNER, STRING, RVAL, IERR)
Where:
Integer IOWNER
OWNER iowner (input).
Character STRING
String indicating the extension OWNER field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.56. GET_EXT_RATING_CHAR
Use this API to get rating character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_rating_char(irate, string)
Fortran command syntax:
CALL GET_EXT_RATING_CHAR(IRATE, STRING, CVAL, IERR)
Where:
Integer IRATE
RATING irate (input).
Character STRING
String indicating the extension RATING field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.57. GET_EXT_RATING_INT
Use this API to get rating integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_rating_int(irate, string)
Fortran command syntax:
CALL GET_EXT_RATING_INT(IRATE, STRING, IVAL, IERR)
Where:
Integer IRATE
RATING irate (input).
Character STRING
String indicating the extension RATING field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.58. GET_EXT_RATING_LOGICAL
Use this API to get rating logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_rating_logical(irate, string)
Fortran command syntax:
CALL GET_EXT_RATING_LOGICAL(IRATE, STRING, LVAL, IERR)
Where:
Integer IRATE
RATING irate (input).
Character STRING
String indicating the extension RATING field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.59. GET_EXT_RATING_REAL
Use this API to get rating real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_rating_real(irate, string)
Fortran command syntax:
CALL GET_EXT_RATING_REAL(IRATE, STRING, RVAL, IERR)
Where:
Integer IRATE
RATING irate (input).
Character STRING
String indicating the extension RATING field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.60. GET_EXT_REAL
Use this API to get real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_real(tblname, string, irow)
Fortran command syntax:
CALL GET_EXT_REAL(TBLNAME, STRING, IROW, RVAL, IERR)
Where:
Character TBLNAME
Extension table name (input).
Character STRING
String indicating the extension field desired (input).
Integer IROW
Row index of desired data item (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 5
Data table row index 'IROW' out-of-bounds;
'RVAL' not set
12.61. GET_EXT_ROWCOUNT
Use this API to get extension data table row count.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, nrows = get_ext_rowcount(tblname)
Fortran command syntax:
CALL GET_EXT_ROWCOUNT(TBLNAME, NROWS, IERR)
Where:
Character TBLNAME
Extension table name (input).
Integer NROWS
Number of rows in table indicated by TBLNAME (output).
Integer IERR
error code (output).
IERR = 0
No error; 'NROWS' set
IERR = 1
Table not found; 'NROWS' not set
IERR = 4
Unknown error with data access; 'NROWS' not
set
12.62. GET_EXT_SUBNODE_CHAR
Use this API to get substation node character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_subnode_char(isub, inode, string)
Fortran command syntax:
CALL GET_EXT_SUBNODE_CHAR(ISUB, INODE, STRING, CVAL, IERR)
Where:
Integer ISUB
SUBNODE isub (input).
Integer INODE
SUBNODE inode (input).
Character STRING
String indicating the extension SUBNODE field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.63. GET_EXT_SUBNODE_INT
Use this API to get substation node integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_subnode_int(isub, inode, string)
Fortran command syntax:
CALL GET_EXT_SUBNODE_INT(ISUB, INODE, STRING, IVAL, IERR)
Where:
Integer ISUB
SUBNODE isub (input).
Integer INODE
SUBNODE inode (input).
Character STRING
String indicating the extension SUBNODE field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.64. GET_EXT_SUBNODE_LOGICAL
Use this API to get substation node logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_subnode_logical(isub, inode, string)
Fortran command syntax:
CALL GET_EXT_SUBNODE_LOGICAL(ISUB, INODE, STRING, LVAL, IERR)
Where:
Integer ISUB
SUBNODE isub (input).
Integer INODE
SUBNODE inode (input).
Character STRING
String indicating the extension SUBNODE field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.65. GET_EXT_SUBNODE_REAL
Use this API to get substation node real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_subnode_real(isub, inode, string)
Fortran command syntax:
CALL GET_EXT_SUBNODE_REAL(ISUB, INODE, STRING, RVAL, IERR)
Where:
Integer ISUB
SUBNODE isub (input).
Integer INODE
SUBNODE inode (input).
Character STRING
String indicating the extension SUBNODE field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.66. GET_EXT_SUBSWD_CHAR
Use this API to get substation switching device character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_subswd_char(isub, inode, jnode, swdid, string)
Fortran command syntax:
CALL GET_EXT_SUBSWD_CHAR(ISUB, INODE, JNODE, SWDID, STRING, CVAL, IERR)
Where:
Integer ISUB
SUBSWD isub (input).
Integer INODE
SUBSWD inode (input).
Integer JNODE
SUBSWD jnode (input).
Character SWDID
SUBSWD swdid (input).
Character STRING
String indicating the extension SUBSWD field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.67. GET_EXT_SUBSWD_INT
Use this API to get substation switching device integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_subswd_int(isub, inode, jnode, swdid, string)
Fortran command syntax:
CALL GET_EXT_SUBSWD_INT(ISUB, INODE, JNODE, SWDID, STRING, IVAL, IERR)
Where:
Integer ISUB
SUBSWD isub (input).
Integer INODE
SUBSWD inode (input).
Integer JNODE
SUBSWD jnode (input).
Character SWDID
SUBSWD swdid (input).
Character STRING
String indicating the extension SUBSWD field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.68. GET_EXT_SUBSWD_LOGICAL
Use this API to get substation switching device logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_subswd_logical(isub, inode, jnode, swdid, string)
Fortran command syntax:
CALL GET_EXT_SUBSWD_LOGICAL(ISUB, INODE, JNODE, SWDID, STRING, LVAL, IERR)
Where:
Integer ISUB
SUBSWD isub (input).
Integer INODE
SUBSWD inode (input).
Integer JNODE
SUBSWD jnode (input).
Character SWDID
SUBSWD swdid (input).
Character STRING
String indicating the extension SUBSWD field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.69. GET_EXT_SUBSWD_REAL
Use this API to get substation switching device real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_subswd_real(isub, inode, jnode, swdid, string)
Fortran command syntax:
CALL GET_EXT_SUBSWD_REAL(ISUB, INODE, JNODE, SWDID, STRING, RVAL, IERR)
Where:
Integer ISUB
SUBSWD isub (input).
Integer INODE
SUBSWD inode (input).
Integer JNODE
SUBSWD jnode (input).
Character SWDID
SUBSWD swdid (input).
Character STRING
String indicating the extension SUBSWD field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.70. GET_EXT_SUB_CHAR
Use this API to get substation character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_sub_char(isub, string)
Fortran command syntax:
CALL GET_EXT_SUB_CHAR(ISUB, STRING, CVAL, IERR)
Where:
Integer ISUB
SUB isub (input).
Character STRING
String indicating the extension SUB field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.71. GET_EXT_SUB_INT
Use this API to get substation integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_sub_int(isub, string)
Fortran command syntax:
CALL GET_EXT_SUB_INT(ISUB, STRING, IVAL, IERR)
Where:
Integer ISUB
SUB isub (input).
Character STRING
String indicating the extension SUB field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.72. GET_EXT_SUB_LOGICAL
Use this API to get substation logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_sub_logical(isub, string)
Fortran command syntax:
CALL GET_EXT_SUB_LOGICAL(ISUB, STRING, LVAL, IERR)
Where:
Integer ISUB
SUB isub (input).
Character STRING
String indicating the extension SUB field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.73. GET_EXT_SUB_REAL
Use this API to get substation real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_sub_real(isub, string)
Fortran command syntax:
CALL GET_EXT_SUB_REAL(ISUB, STRING, RVAL, IERR)
Where:
Integer ISUB
SUB isub (input).
Character STRING
String indicating the extension SUB field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.74. GET_EXT_SWSHUNT_CHAR
Use this API to get switched shunt character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_swshunt_char(ibus, shntid, string)
Fortran command syntax:
CALL GET_EXT_SWSHUNT_CHAR(IBUS, SHNTID, STRING, CVAL, IERR)
Where:
Integer IBUS
SWSHUNT ibus (input).
Character SHNTID
SWSHUNT shntid (input).
Character STRING
String indicating the extension SWSHUNT field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.75. GET_EXT_SWSHUNT_INT
Use this API to get switched shunt integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_swshunt_int(ibus, shntid, string)
Fortran command syntax:
CALL GET_EXT_SWSHUNT_INT(IBUS, SHNTID, STRING, IVAL, IERR)
Where:
Integer IBUS
SWSHUNT ibus (input).
Character SHNTID
SWSHUNT shntid (input).
Character STRING
String indicating the extension SWSHUNT field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.76. GET_EXT_SWSHUNT_LOGICAL
Use this API to get switched shunt logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_swshunt_logical(ibus, shntid, string)
Fortran command syntax:
CALL GET_EXT_SWSHUNT_LOGICAL(IBUS, SHNTID, STRING, LVAL, IERR)
Where:
Integer IBUS
SWSHUNT ibus (input).
Character SHNTID
SWSHUNT shntid (input).
Character STRING
String indicating the extension SWSHUNT field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.77. GET_EXT_SWSHUNT_REAL
Use this API to get switched shunt real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_swshunt_real(ibus, shntid, string)
Fortran command syntax:
CALL GET_EXT_SWSHUNT_REAL(IBUS, SHNTID, STRING, RVAL, IERR)
Where:
Integer IBUS
SWSHUNT ibus (input).
Character SHNTID
SWSHUNT shntid (input).
Character STRING
String indicating the extension SWSHUNT field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.78. GET_EXT_SYSSWD_CHAR
Use this API to get system switching device character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_sysswd_char(ibus, jbus, ckt, string)
Fortran command syntax:
CALL GET_EXT_SYSSWD_CHAR(IBUS, JBUS, CKT, STRING, CVAL, IERR)
Where:
Integer IBUS
SYSSWD ibus (input).
Integer JBUS
SYSSWD jbus (input).
Character CKT
SYSSWD ckt (input).
Character STRING
String indicating the extension SYSSWD field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.79. GET_EXT_SYSSWD_INT
Use this API to get system switching device integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_sysswd_int(ibus, jbus, ckt, string)
Fortran command syntax:
CALL GET_EXT_SYSSWD_INT(IBUS, JBUS, CKT, STRING, IVAL, IERR)
Where:
Integer IBUS
SYSSWD ibus (input).
Integer JBUS
SYSSWD jbus (input).
Character CKT
SYSSWD ckt (input).
Character STRING
String indicating the extension SYSSWD field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.80. GET_EXT_SYSSWD_LOGICAL
Use this API to get system switching device logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_sysswd_logical(ibus, jbus, ckt, string)
Fortran command syntax:
CALL GET_EXT_SYSSWD_LOGICAL(IBUS, JBUS, CKT, STRING, LVAL, IERR)
Where:
Integer IBUS
SYSSWD ibus (input).
Integer JBUS
SYSSWD jbus (input).
Character CKT
SYSSWD ckt (input).
Character STRING
String indicating the extension SYSSWD field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.81. GET_EXT_SYSSWD_REAL
Use this API to get system switching device real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_sysswd_real(ibus, jbus, ckt, string)
Fortran command syntax:
CALL GET_EXT_SYSSWD_REAL(IBUS, JBUS, CKT, STRING, RVAL, IERR)
Where:
Integer IBUS
SYSSWD ibus (input).
Integer JBUS
SYSSWD jbus (input).
Character CKT
SYSSWD ckt (input).
Character STRING
String indicating the extension SYSSWD field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.82. GET_EXT_TRANSFORMER_CHAR
Use this API to get transformer character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_transformer_char(ibus, jbus, kbus, ckt, string)
Fortran command syntax:
CALL GET_EXT_TRANSFORMER_CHAR(IBUS, JBUS, KBUS, CKT, STRING, CVAL, IERR)
Where:
Integer IBUS
TRANSFORMER ibus (input).
Integer JBUS
TRANSFORMER jbus (input).
Integer KBUS
TRANSFORMER kbus (input).
Character CKT
TRANSFORMER ckt (input).
Character STRING
String indicating the extension TRANSFORMER field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.83. GET_EXT_TRANSFORMER_INT
Use this API to get transformer integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_transformer_int(ibus, jbus, kbus, ckt, string)
Fortran command syntax:
CALL GET_EXT_TRANSFORMER_INT(IBUS, JBUS, KBUS, CKT, STRING, IVAL, IERR)
Where:
Integer IBUS
TRANSFORMER ibus (input).
Integer JBUS
TRANSFORMER jbus (input).
Integer KBUS
TRANSFORMER kbus (input).
Character CKT
TRANSFORMER ckt (input).
Character STRING
String indicating the extension TRANSFORMER field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.84. GET_EXT_TRANSFORMER_LOGICAL
Use this API to get transformer logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_transformer_logical(ibus, jbus, kbus, ckt, string)
Fortran command syntax:
CALL GET_EXT_TRANSFORMER_LOGICAL(IBUS, JBUS, KBUS, CKT, STRING, LVAL,
IERR)
Where:
Integer IBUS
TRANSFORMER ibus (input).
Integer JBUS
TRANSFORMER jbus (input).
Integer KBUS
TRANSFORMER kbus (input).
Character CKT
TRANSFORMER ckt (input).
Character STRING
String indicating the extension TRANSFORMER field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.85. GET_EXT_TRANSFORMER_REAL
Use this API to get transformer real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_transformer_real(ibus, jbus, kbus, ckt, string)
Fortran command syntax:
CALL GET_EXT_TRANSFORMER_REAL(IBUS, JBUS, KBUS, CKT, STRING, RVAL, IERR)
Where:
Integer IBUS
TRANSFORMER ibus (input).
Integer JBUS
TRANSFORMER jbus (input).
Integer KBUS
TRANSFORMER kbus (input).
Character CKT
TRANSFORMER ckt (input).
Character STRING
String indicating the extension TRANSFORMER field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.86. GET_EXT_TWOTERMDC_CHAR
Use this API to get two-terminal dc line character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_twotermdc_char(name, string)
Fortran command syntax:
CALL GET_EXT_TWOTERMDC_CHAR(NAME, STRING, CVAL, IERR)
Where:
Character NAME
TWOTERMDC name (input).
Character STRING
String indicating the extension TWOTERMDC field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.87. GET_EXT_TWOTERMDC_INT
Use this API to get two-terminal dc line integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_twotermdc_int(name, string)
Fortran command syntax:
CALL GET_EXT_TWOTERMDC_INT(NAME, STRING, IVAL, IERR)
Where:
Character NAME
TWOTERMDC name (input).
Character STRING
String indicating the extension TWOTERMDC field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.88. GET_EXT_TWOTERMDC_LOGICAL
Use this API to get two-terminal dc line logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_twotermdc_logical(name, string)
Fortran command syntax:
CALL GET_EXT_TWOTERMDC_LOGICAL(NAME, STRING, LVAL, IERR)
Where:
Character NAME
TWOTERMDC name (input).
Character STRING
String indicating the extension TWOTERMDC field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.89. GET_EXT_TWOTERMDC_REAL
Use this API to get two-terminal dc line real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_twotermdc_real(name, string)
Fortran command syntax:
CALL GET_EXT_TWOTERMDC_REAL(NAME, STRING, RVAL, IERR)
Where:
Character NAME
TWOTERMDC name (input).
Character STRING
String indicating the extension TWOTERMDC field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.90. GET_EXT_VSCDC_CHAR
Use this API to get voltage source converter dc line character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_vscdc_char(name, string)
Fortran command syntax:
CALL GET_EXT_VSCDC_CHAR(NAME, STRING, CVAL, IERR)
Where:
Character NAME
VSCDC name (input).
Character STRING
String indicating the extension VSCDC field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.91. GET_EXT_VSCDC_INT
Use this API to get voltage source converter dc line integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_vscdc_int(name, string)
Fortran command syntax:
CALL GET_EXT_VSCDC_INT(NAME, STRING, IVAL, IERR)
Where:
Character NAME
VSCDC name (input).
Character STRING
String indicating the extension VSCDC field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.92. GET_EXT_VSCDC_LOGICAL
Use this API to get voltage source converter dc line logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_vscdc_logical(name, string)
Fortran command syntax:
CALL GET_EXT_VSCDC_LOGICAL(NAME, STRING, LVAL, IERR)
Where:
Character NAME
VSCDC name (input).
Character STRING
String indicating the extension VSCDC field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.93. GET_EXT_VSCDC_REAL
Use this API to get voltage source converter dc line real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_vscdc_real(name, string)
Fortran command syntax:
CALL GET_EXT_VSCDC_REAL(NAME, STRING, RVAL, IERR)
Where:
Character NAME
VSCDC name (input).
Character STRING
String indicating the extension VSCDC field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.94. GET_EXT_ZONE_CHAR
Use this API to get zone character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, cval = get_ext_zone_char(izone, string)
Fortran command syntax:
CALL GET_EXT_ZONE_CHAR(IZONE, STRING, CVAL, IERR)
Where:
Integer IZONE
ZONE izone (input).
Character STRING
String indicating the extension ZONE field desired (input).
Character*100 CVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' returned
IERR = 1
Element not found; 'CVAL' not returned
IERR = 2
Bad value of 'STRING'; 'CVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not re-
turned
IERR = 4
Unknown error with data access; 'CVAL' not
returned
IERR = 10
API Prereqs not met; 'CVAL' not returned
12.95. GET_EXT_ZONE_INT
Use this API to get zone integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, ival = get_ext_zone_int(izone, string)
Fortran command syntax:
CALL GET_EXT_ZONE_INT(IZONE, STRING, IVAL, IERR)
Where:
Integer IZONE
ZONE izone (input).
Character STRING
String indicating the extension ZONE field desired (input).
Integer IVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' returned
IERR = 1
Element not found; 'IVAL' not returned
IERR = 2
Bad value of 'STRING'; 'IVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not re-
turned
IERR = 4
Unknown error with data access; 'IVAL' not re-
turned
IERR = 10
API Prereqs not met; 'IVAL' not returned
12.96. GET_EXT_ZONE_LOGICAL
Use this API to get zone logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, lval = get_ext_zone_logical(izone, string)
Fortran command syntax:
CALL GET_EXT_ZONE_LOGICAL(IZONE, STRING, LVAL, IERR)
Where:
Integer IZONE
ZONE izone (input).
Character STRING
String indicating the extension ZONE field desired (input).
Logical LVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' returned
IERR = 1
Element not found; 'LVAL' not returned
IERR = 2
Bad value of 'STRING'; 'LVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not re-
turned
IERR = 4
Unknown error with data access; 'LVAL' not
returned
IERR = 10
API Prereqs not met; 'LVAL' not returned
12.97. GET_EXT_ZONE_REAL
Use this API to get zone real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr, rval = get_ext_zone_real(izone, string)
Fortran command syntax:
CALL GET_EXT_ZONE_REAL(IZONE, STRING, RVAL, IERR)
Where:
Integer IZONE
ZONE izone (input).
Character STRING
String indicating the extension ZONE field desired (input).
Real RVAL
Value indicated by STRING (output).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' returned
IERR = 1
Element not found; 'RVAL' not returned
IERR = 2
Bad value of 'STRING'; 'RVAL' not returned
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not re-
turned
IERR = 4
Unknown error with data access; 'RVAL' not
returned
IERR = 10
API Prereqs not met; 'RVAL' not returned
12.98. SET_EXT_ACLINE_CHAR
Use this API to set ac line character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_acline_char(ibus, jbus, ckt, string, cval)
Fortran command syntax:
CALL SET_EXT_ACLINE_CHAR(IBUS, JBUS, CKT, STRING, CVAL, IERR)
Where:
Integer IBUS
ACLINE ibus (input).
Integer JBUS
ACLINE jbus (input).
Character CKT
ACLINE ckt (input).
Character STRING
String indicating the extension ACLINE field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.99. SET_EXT_ACLINE_INT
Use this API to set ac line integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_acline_int(ibus, jbus, ckt, string, ival)
Fortran command syntax:
CALL SET_EXT_ACLINE_INT(IBUS, JBUS, CKT, STRING, IVAL, IERR)
Where:
Integer IBUS
ACLINE ibus (input).
Integer JBUS
ACLINE jbus (input).
Character CKT
ACLINE ckt (input).
Character STRING
String indicating the extension ACLINE field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.100. SET_EXT_ACLINE_LOGICAL
Use this API to set ac line logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_acline_logical(ibus, jbus, ckt, string, lval)
Fortran command syntax:
CALL SET_EXT_ACLINE_LOGICAL(IBUS, JBUS, CKT, STRING, LVAL, IERR)
Where:
Integer IBUS
ACLINE ibus (input).
Integer JBUS
ACLINE jbus (input).
Character CKT
ACLINE ckt (input).
Character STRING
String indicating the extension ACLINE field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.101. SET_EXT_ACLINE_REAL
Use this API to set ac line real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_acline_real(ibus, jbus, ckt, string, rval)
Fortran command syntax:
CALL SET_EXT_ACLINE_REAL(IBUS, JBUS, CKT, STRING, RVAL, IERR)
Where:
Integer IBUS
ACLINE ibus (input).
Integer JBUS
ACLINE jbus (input).
Character CKT
ACLINE ckt (input).
Character STRING
String indicating the extension ACLINE field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.102. SET_EXT_AREA_CHAR
Use this API to set area character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_area_char(iarea, string, cval)
Fortran command syntax:
CALL SET_EXT_AREA_CHAR(IAREA, STRING, CVAL, IERR)
Where:
Integer IAREA
AREA iarea (input).
Character STRING
String indicating the extension AREA field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.103. SET_EXT_AREA_INT
Use this API to set area integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_area_int(iarea, string, ival)
Fortran command syntax:
CALL SET_EXT_AREA_INT(IAREA, STRING, IVAL, IERR)
Where:
Integer IAREA
AREA iarea (input).
Character STRING
String indicating the extension AREA field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.104. SET_EXT_AREA_LOGICAL
Use this API to set area logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_area_logical(iarea, string, lval)
Fortran command syntax:
CALL SET_EXT_AREA_LOGICAL(IAREA, STRING, LVAL, IERR)
Where:
Integer IAREA
AREA iarea (input).
Character STRING
String indicating the extension AREA field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.105. SET_EXT_AREA_REAL
Use this API to set area real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_area_real(iarea, string, rval)
Fortran command syntax:
CALL SET_EXT_AREA_REAL(IAREA, STRING, RVAL, IERR)
Where:
Integer IAREA
AREA iarea (input).
Character STRING
String indicating the extension AREA field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.106. SET_EXT_BUS_CHAR
Use this API to set bus character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_bus_char(ibus, string, cval)
Fortran command syntax:
CALL SET_EXT_BUS_CHAR(IBUS, STRING, CVAL, IERR)
Where:
Integer IBUS
BUS ibus (input).
Character STRING
String indicating the extension BUS field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.107. SET_EXT_BUS_INT
Use this API to set bus integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_bus_int(ibus, string, ival)
Fortran command syntax:
CALL SET_EXT_BUS_INT(IBUS, STRING, IVAL, IERR)
Where:
Integer IBUS
BUS ibus (input).
Character STRING
String indicating the extension BUS field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.108. SET_EXT_BUS_LOGICAL
Use this API to set bus logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_bus_logical(ibus, string, lval)
Fortran command syntax:
CALL SET_EXT_BUS_LOGICAL(IBUS, STRING, LVAL, IERR)
Where:
Integer IBUS
BUS ibus (input).
Character STRING
String indicating the extension BUS field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.109. SET_EXT_BUS_REAL
Use this API to set bus real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_bus_real(ibus, string, rval)
Fortran command syntax:
CALL SET_EXT_BUS_REAL(IBUS, STRING, RVAL, IERR)
Where:
Integer IBUS
BUS ibus (input).
Character STRING
String indicating the extension BUS field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.110. SET_EXT_CHAR
Use this API to set character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_char(tblname, string, irow, cval)
Fortran command syntax:
CALL SET_EXT_CHAR(TBLNAME, STRING, IROW, CVAL, IERR)
Where:
Character TBLNAME
Extension table name (input).
Character STRING
String indicating the extension field desired (input).
Integer IROW
Row index of desired data item (input).
Character CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 5
Data table row index 'IROW' out-of-bounds;
'CVAL' not set
12.111. SET_EXT_FACTS_CHAR
Use this API to set facts device character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_facts_char(name, string, cval)
Fortran command syntax:
CALL SET_EXT_FACTS_CHAR(NAME, STRING, CVAL, IERR)
Where:
Character NAME
FACTS name (input).
Character STRING
String indicating the extension FACTS field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.112. SET_EXT_FACTS_INT
Use this API to set facts device integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_facts_int(name, string, ival)
Fortran command syntax:
CALL SET_EXT_FACTS_INT(NAME, STRING, IVAL, IERR)
Where:
Character NAME
FACTS name (input).
Character STRING
String indicating the extension FACTS field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.113. SET_EXT_FACTS_LOGICAL
Use this API to set facts device logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_facts_logical(name, string, lval)
Fortran command syntax:
CALL SET_EXT_FACTS_LOGICAL(NAME, STRING, LVAL, IERR)
Where:
Character NAME
FACTS name (input).
Character STRING
String indicating the extension FACTS field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.114. SET_EXT_FACTS_REAL
Use this API to set facts device real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_facts_real(name, string, rval)
Fortran command syntax:
CALL SET_EXT_FACTS_REAL(NAME, STRING, RVAL, IERR)
Where:
Character NAME
FACTS name (input).
Character STRING
String indicating the extension FACTS field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.115. SET_EXT_FIXSHUNT_CHAR
Use this API to set fixed shunt character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_fixshunt_char(ibus, shntid, string, cval)
Fortran command syntax:
CALL SET_EXT_FIXSHUNT_CHAR(IBUS, SHNTID, STRING, CVAL, IERR)
Where:
Integer IBUS
FIXSHUNT ibus (input).
Character SHNTID
FIXSHUNT shntid (input).
Character STRING
String indicating the extension FIXSHUNT field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.116. SET_EXT_FIXSHUNT_INT
Use this API to set fixed shunt integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_fixshunt_int(ibus, shntid, string, ival)
Fortran command syntax:
CALL SET_EXT_FIXSHUNT_INT(IBUS, SHNTID, STRING, IVAL, IERR)
Where:
Integer IBUS
FIXSHUNT ibus (input).
Character SHNTID
FIXSHUNT shntid (input).
Character STRING
String indicating the extension FIXSHUNT field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.117. SET_EXT_FIXSHUNT_LOGICAL
Use this API to set fixed shunt logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_fixshunt_logical(ibus, shntid, string, lval)
Fortran command syntax:
CALL SET_EXT_FIXSHUNT_LOGICAL(IBUS, SHNTID, STRING, LVAL, IERR)
Where:
Integer IBUS
FIXSHUNT ibus (input).
Character SHNTID
FIXSHUNT shntid (input).
Character STRING
String indicating the extension FIXSHUNT field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.118. SET_EXT_FIXSHUNT_REAL
Use this API to set fixed shunt real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_fixshunt_real(ibus, shntid, string, rval)
Fortran command syntax:
CALL SET_EXT_FIXSHUNT_REAL(IBUS, SHNTID, STRING, RVAL, IERR)
Where:
Integer IBUS
FIXSHUNT ibus (input).
Character SHNTID
FIXSHUNT shntid (input).
Character STRING
String indicating the extension FIXSHUNT field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.119. SET_EXT_GENERATOR_CHAR
Use this API to set generator character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_generator_char(ibus, machid, string, cval)
Fortran command syntax:
CALL SET_EXT_GENERATOR_CHAR(IBUS, MACHID, STRING, CVAL, IERR)
Where:
Integer IBUS
GENERATOR ibus (input).
Character MACHID
GENERATOR machid (input).
Character STRING
String indicating the extension GENERATOR field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.120. SET_EXT_GENERATOR_INT
Use this API to set generator integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_generator_int(ibus, machid, string, ival)
Fortran command syntax:
CALL SET_EXT_GENERATOR_INT(IBUS, MACHID, STRING, IVAL, IERR)
Where:
Integer IBUS
GENERATOR ibus (input).
Character MACHID
GENERATOR machid (input).
Character STRING
String indicating the extension GENERATOR field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.121. SET_EXT_GENERATOR_LOGICAL
Use this API to set generator logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_generator_logical(ibus, machid, string, lval)
Fortran command syntax:
CALL SET_EXT_GENERATOR_LOGICAL(IBUS, MACHID, STRING, LVAL, IERR)
Where:
Integer IBUS
GENERATOR ibus (input).
Character MACHID
GENERATOR machid (input).
Character STRING
String indicating the extension GENERATOR field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.122. SET_EXT_GENERATOR_REAL
Use this API to set generator real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_generator_real(ibus, machid, string, rval)
Fortran command syntax:
CALL SET_EXT_GENERATOR_REAL(IBUS, MACHID, STRING, RVAL, IERR)
Where:
Integer IBUS
GENERATOR ibus (input).
Character MACHID
GENERATOR machid (input).
Character STRING
String indicating the extension GENERATOR field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.123. SET_EXT_GNE_CHAR
Use this API to set general network element device character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_gne_char(name, string, cval)
Fortran command syntax:
CALL SET_EXT_GNE_CHAR(NAME, STRING, CVAL, IERR)
Where:
Character NAME
GNE name (input).
Character STRING
String indicating the extension GNE field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.124. SET_EXT_GNE_INT
Use this API to set general network element device integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_gne_int(name, string, ival)
Fortran command syntax:
CALL SET_EXT_GNE_INT(NAME, STRING, IVAL, IERR)
Where:
Character NAME
GNE name (input).
Character STRING
String indicating the extension GNE field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.125. SET_EXT_GNE_LOGICAL
Use this API to set general network element device logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_gne_logical(name, string, lval)
Fortran command syntax:
CALL SET_EXT_GNE_LOGICAL(NAME, STRING, LVAL, IERR)
Where:
Character NAME
GNE name (input).
Character STRING
String indicating the extension GNE field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.126. SET_EXT_GNE_REAL
Use this API to set general network element device real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_gne_real(name, string, rval)
Fortran command syntax:
CALL SET_EXT_GNE_REAL(NAME, STRING, RVAL, IERR)
Where:
Character NAME
GNE name (input).
Character STRING
String indicating the extension GNE field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.127. SET_EXT_IATRANS_CHAR
Use this API to set inter-area transfer character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_iatrans_char(arfrom, arto, trid, string, cval)
Fortran command syntax:
CALL SET_EXT_IATRANS_CHAR(ARFROM, ARTO, TRID, STRING, CVAL, IERR)
Where:
Integer ARFROM
IATRANS arfrom (input).
Integer ARTO
IATRANS arto (input).
Character TRID
IATRANS trid (input).
Character STRING
String indicating the extension IATRANS field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.128. SET_EXT_IATRANS_INT
Use this API to set inter-area transfer integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_iatrans_int(arfrom, arto, trid, string, ival)
Fortran command syntax:
CALL SET_EXT_IATRANS_INT(ARFROM, ARTO, TRID, STRING, IVAL, IERR)
Where:
Integer ARFROM
IATRANS arfrom (input).
Integer ARTO
IATRANS arto (input).
Character TRID
IATRANS trid (input).
Character STRING
String indicating the extension IATRANS field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.129. SET_EXT_IATRANS_LOGICAL
Use this API to set inter-area transfer logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_iatrans_logical(arfrom, arto, trid, string, lval)
Fortran command syntax:
CALL SET_EXT_IATRANS_LOGICAL(ARFROM, ARTO, TRID, STRING, LVAL, IERR)
Where:
Integer ARFROM
IATRANS arfrom (input).
Integer ARTO
IATRANS arto (input).
Character TRID
IATRANS trid (input).
Character STRING
String indicating the extension IATRANS field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.130. SET_EXT_IATRANS_REAL
Use this API to set inter-area transfer real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_iatrans_real(arfrom, arto, trid, string, rval)
Fortran command syntax:
CALL SET_EXT_IATRANS_REAL(ARFROM, ARTO, TRID, STRING, RVAL, IERR)
Where:
Integer ARFROM
IATRANS arfrom (input).
Integer ARTO
IATRANS arto (input).
Character TRID
IATRANS trid (input).
Character STRING
String indicating the extension IATRANS field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.131. SET_EXT_INDMACH_CHAR
Use this API to set induction machine character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_indmach_char(ibus, imid, string, cval)
Fortran command syntax:
CALL SET_EXT_INDMACH_CHAR(IBUS, IMID, STRING, CVAL, IERR)
Where:
Integer IBUS
INDMACH ibus (input).
Character IMID
INDMACH imid (input).
Character STRING
String indicating the extension INDMACH field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.132. SET_EXT_INDMACH_INT
Use this API to set induction machine integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_indmach_int(ibus, imid, string, ival)
Fortran command syntax:
CALL SET_EXT_INDMACH_INT(IBUS, IMID, STRING, IVAL, IERR)
Where:
Integer IBUS
INDMACH ibus (input).
Character IMID
INDMACH imid (input).
Character STRING
String indicating the extension INDMACH field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.133. SET_EXT_INDMACH_LOGICAL
Use this API to set induction machine logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_indmach_logical(ibus, imid, string, lval)
Fortran command syntax:
CALL SET_EXT_INDMACH_LOGICAL(IBUS, IMID, STRING, LVAL, IERR)
Where:
Integer IBUS
INDMACH ibus (input).
Character IMID
INDMACH imid (input).
Character STRING
String indicating the extension INDMACH field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.134. SET_EXT_INDMACH_REAL
Use this API to set induction machine real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_indmach_real(ibus, imid, string, rval)
Fortran command syntax:
CALL SET_EXT_INDMACH_REAL(IBUS, IMID, STRING, RVAL, IERR)
Where:
Integer IBUS
INDMACH ibus (input).
Character IMID
INDMACH imid (input).
Character STRING
String indicating the extension INDMACH field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.135. SET_EXT_INT
Use this API to set integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_int(tblname, string, irow, ival)
Fortran command syntax:
CALL SET_EXT_INT(TBLNAME, STRING, IROW, IVAL, IERR)
Where:
Character TBLNAME
Extension table name (input).
Character STRING
String indicating the extension field desired (input).
Integer IROW
Row index of desired data item (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 5
Data table row index 'IROW' out-of-bounds;
'IVAL' not set
12.136. SET_EXT_LOAD_CHAR
Use this API to set load character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_load_char(ibus, loadid, string, cval)
Fortran command syntax:
CALL SET_EXT_LOAD_CHAR(IBUS, LOADID, STRING, CVAL, IERR)
Where:
Integer IBUS
LOAD ibus (input).
Character LOADID
LOAD loadid (input).
Character STRING
String indicating the extension LOAD field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.137. SET_EXT_LOAD_INT
Use this API to set load integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_load_int(ibus, loadid, string, ival)
Fortran command syntax:
CALL SET_EXT_LOAD_INT(IBUS, LOADID, STRING, IVAL, IERR)
Where:
Integer IBUS
LOAD ibus (input).
Character LOADID
LOAD loadid (input).
Character STRING
String indicating the extension LOAD field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.138. SET_EXT_LOAD_LOGICAL
Use this API to set load logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_load_logical(ibus, loadid, string, lval)
Fortran command syntax:
CALL SET_EXT_LOAD_LOGICAL(IBUS, LOADID, STRING, LVAL, IERR)
Where:
Integer IBUS
LOAD ibus (input).
Character LOADID
LOAD loadid (input).
Character STRING
String indicating the extension LOAD field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.139. SET_EXT_LOAD_REAL
Use this API to set load real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_load_real(ibus, loadid, string, rval)
Fortran command syntax:
CALL SET_EXT_LOAD_REAL(IBUS, LOADID, STRING, RVAL, IERR)
Where:
Integer IBUS
LOAD ibus (input).
Character LOADID
LOAD loadid (input).
Character STRING
String indicating the extension LOAD field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.140. SET_EXT_LOGICAL
Use this API to set logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_logical(tblname, string, irow, lval)
Fortran command syntax:
CALL SET_EXT_LOGICAL(TBLNAME, STRING, IROW, LVAL, IERR)
Where:
Character TBLNAME
Extension table name (input).
Character STRING
String indicating the extension field desired (input).
Integer IROW
Row index of desired data item (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 5
Data table row index 'IROW' out-of-bounds;
'LVAL' not set
12.141. SET_EXT_MSLINE_CHAR
Use this API to set multi-section line character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_msline_char(ibus, jbus, mslid, string, cval)
Fortran command syntax:
CALL SET_EXT_MSLINE_CHAR(IBUS, JBUS, MSLID, STRING, CVAL, IERR)
Where:
Integer IBUS
MSLINE ibus (input).
Integer JBUS
MSLINE jbus (input).
Character MSLID
MSLINE mslid (input).
Character STRING
String indicating the extension MSLINE field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.142. SET_EXT_MSLINE_INT
Use this API to set multi-section line integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_msline_int(ibus, jbus, mslid, string, ival)
Fortran command syntax:
CALL SET_EXT_MSLINE_INT(IBUS, JBUS, MSLID, STRING, IVAL, IERR)
Where:
Integer IBUS
MSLINE ibus (input).
Integer JBUS
MSLINE jbus (input).
Character MSLID
MSLINE mslid (input).
Character STRING
String indicating the extension MSLINE field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.143. SET_EXT_MSLINE_LOGICAL
Use this API to set multi-section line logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_msline_logical(ibus, jbus, mslid, string, lval)
Fortran command syntax:
CALL SET_EXT_MSLINE_LOGICAL(IBUS, JBUS, MSLID, STRING, LVAL, IERR)
Where:
Integer IBUS
MSLINE ibus (input).
Integer JBUS
MSLINE jbus (input).
Character MSLID
MSLINE mslid (input).
Character STRING
String indicating the extension MSLINE field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.144. SET_EXT_MSLINE_REAL
Use this API to set multi-section line real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_msline_real(ibus, jbus, mslid, string, rval)
Fortran command syntax:
CALL SET_EXT_MSLINE_REAL(IBUS, JBUS, MSLID, STRING, RVAL, IERR)
Where:
Integer IBUS
MSLINE ibus (input).
Integer JBUS
MSLINE jbus (input).
Character MSLID
MSLINE mslid (input).
Character STRING
String indicating the extension MSLINE field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.145. SET_EXT_NTERMDC_CHAR
Use this API to set multi-terminal dc line character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_ntermdc_char(name, string, cval)
Fortran command syntax:
CALL SET_EXT_NTERMDC_CHAR(NAME, STRING, CVAL, IERR)
Where:
Character NAME
NTERMDC name (input).
Character STRING
String indicating the extension NTERMDC field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.146. SET_EXT_NTERMDC_INT
Use this API to set multi-terminal dc line integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_ntermdc_int(name, string, ival)
Fortran command syntax:
CALL SET_EXT_NTERMDC_INT(NAME, STRING, IVAL, IERR)
Where:
Character NAME
NTERMDC name (input).
Character STRING
String indicating the extension NTERMDC field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.147. SET_EXT_NTERMDC_LOGICAL
Use this API to set multi-terminal dc line logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_ntermdc_logical(name, string, lval)
Fortran command syntax:
CALL SET_EXT_NTERMDC_LOGICAL(NAME, STRING, LVAL, IERR)
Where:
Character NAME
NTERMDC name (input).
Character STRING
String indicating the extension NTERMDC field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.148. SET_EXT_NTERMDC_REAL
Use this API to set multi-terminal dc line real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_ntermdc_real(name, string, rval)
Fortran command syntax:
CALL SET_EXT_NTERMDC_REAL(NAME, STRING, RVAL, IERR)
Where:
Character NAME
NTERMDC name (input).
Character STRING
String indicating the extension NTERMDC field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.149. SET_EXT_OWNER_CHAR
Use this API to set owner character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_owner_char(iowner, string, cval)
Fortran command syntax:
CALL SET_EXT_OWNER_CHAR(IOWNER, STRING, CVAL, IERR)
Where:
Integer IOWNER
OWNER iowner (input).
Character STRING
String indicating the extension OWNER field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.150. SET_EXT_OWNER_INT
Use this API to set owner integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_owner_int(iowner, string, ival)
Fortran command syntax:
CALL SET_EXT_OWNER_INT(IOWNER, STRING, IVAL, IERR)
Where:
Integer IOWNER
OWNER iowner (input).
Character STRING
String indicating the extension OWNER field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.151. SET_EXT_OWNER_LOGICAL
Use this API to set owner logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_owner_logical(iowner, string, lval)
Fortran command syntax:
CALL SET_EXT_OWNER_LOGICAL(IOWNER, STRING, LVAL, IERR)
Where:
Integer IOWNER
OWNER iowner (input).
Character STRING
String indicating the extension OWNER field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.152. SET_EXT_OWNER_REAL
Use this API to set owner real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_owner_real(iowner, string, rval)
Fortran command syntax:
CALL SET_EXT_OWNER_REAL(IOWNER, STRING, RVAL, IERR)
Where:
Integer IOWNER
OWNER iowner (input).
Character STRING
String indicating the extension OWNER field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.153. SET_EXT_RATING_CHAR
Use this API to set rating character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_rating_char(irate, string, cval)
Fortran command syntax:
CALL SET_EXT_RATING_CHAR(IRATE, STRING, CVAL, IERR)
Where:
Integer IRATE
RATING irate (input).
Character STRING
String indicating the extension RATING field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.154. SET_EXT_RATING_INT
Use this API to set rating integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_rating_int(irate, string, ival)
Fortran command syntax:
CALL SET_EXT_RATING_INT(IRATE, STRING, IVAL, IERR)
Where:
Integer IRATE
RATING irate (input).
Character STRING
String indicating the extension RATING field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.155. SET_EXT_RATING_LOGICAL
Use this API to set rating logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_rating_logical(irate, string, lval)
Fortran command syntax:
CALL SET_EXT_RATING_LOGICAL(IRATE, STRING, LVAL, IERR)
Where:
Integer IRATE
RATING irate (input).
Character STRING
String indicating the extension RATING field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.156. SET_EXT_RATING_REAL
Use this API to set rating real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_rating_real(irate, string, rval)
Fortran command syntax:
CALL SET_EXT_RATING_REAL(IRATE, STRING, RVAL, IERR)
Where:
Integer IRATE
RATING irate (input).
Character STRING
String indicating the extension RATING field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.157. SET_EXT_REAL
Use this API to set real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_real(tblname, string, irow, rval)
Fortran command syntax:
CALL SET_EXT_REAL(TBLNAME, STRING, IROW, RVAL, IERR)
Where:
Character TBLNAME
Extension table name (input).
Character STRING
String indicating the extension field desired (input).
Integer IROW
Row index of desired data item (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 5
Data table row index 'IROW' out-of-bounds;
'RVAL' not set
12.158. SET_EXT_SUBNODE_CHAR
Use this API to set substation node character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_subnode_char(isub, inode, string, cval)
Fortran command syntax:
CALL SET_EXT_SUBNODE_CHAR(ISUB, INODE, STRING, CVAL, IERR)
Where:
Integer ISUB
SUBNODE isub (input).
Integer INODE
SUBNODE inode (input).
Character STRING
String indicating the extension SUBNODE field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.159. SET_EXT_SUBNODE_INT
Use this API to set substation node integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_subnode_int(isub, inode, string, ival)
Fortran command syntax:
CALL SET_EXT_SUBNODE_INT(ISUB, INODE, STRING, IVAL, IERR)
Where:
Integer ISUB
SUBNODE isub (input).
Integer INODE
SUBNODE inode (input).
Character STRING
String indicating the extension SUBNODE field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.160. SET_EXT_SUBNODE_LOGICAL
Use this API to set substation node logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_subnode_logical(isub, inode, string, lval)
Fortran command syntax:
CALL SET_EXT_SUBNODE_LOGICAL(ISUB, INODE, STRING, LVAL, IERR)
Where:
Integer ISUB
SUBNODE isub (input).
Integer INODE
SUBNODE inode (input).
Character STRING
String indicating the extension SUBNODE field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.161. SET_EXT_SUBNODE_REAL
Use this API to set substation node real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_subnode_real(isub, inode, string, rval)
Fortran command syntax:
CALL SET_EXT_SUBNODE_REAL(ISUB, INODE, STRING, RVAL, IERR)
Where:
Integer ISUB
SUBNODE isub (input).
Integer INODE
SUBNODE inode (input).
Character STRING
String indicating the extension SUBNODE field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.162. SET_EXT_SUBSWD_CHAR
Use this API to set substation switching device character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_subswd_char(isub, inode, jnode, swdid, string, cval)
Fortran command syntax:
CALL SET_EXT_SUBSWD_CHAR(ISUB, INODE, JNODE, SWDID, STRING, CVAL, IERR)
Where:
Integer ISUB
SUBSWD isub (input).
Integer INODE
SUBSWD inode (input).
Integer JNODE
SUBSWD jnode (input).
Character SWDID
SUBSWD swdid (input).
Character STRING
String indicating the extension SUBSWD field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.163. SET_EXT_SUBSWD_INT
Use this API to set substation switching device integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_subswd_int(isub, inode, jnode, swdid, string, ival)
Fortran command syntax:
CALL SET_EXT_SUBSWD_INT(ISUB, INODE, JNODE, SWDID, STRING, IVAL, IERR)
Where:
Integer ISUB
SUBSWD isub (input).
Integer INODE
SUBSWD inode (input).
Integer JNODE
SUBSWD jnode (input).
Character SWDID
SUBSWD swdid (input).
Character STRING
String indicating the extension SUBSWD field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.164. SET_EXT_SUBSWD_LOGICAL
Use this API to set substation switching device logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_subswd_logical(isub, inode, jnode, swdid, string, lval)
Fortran command syntax:
CALL SET_EXT_SUBSWD_LOGICAL(ISUB, INODE, JNODE, SWDID, STRING, LVAL, IERR)
Where:
Integer ISUB
SUBSWD isub (input).
Integer INODE
SUBSWD inode (input).
Integer JNODE
SUBSWD jnode (input).
Character SWDID
SUBSWD swdid (input).
Character STRING
String indicating the extension SUBSWD field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.165. SET_EXT_SUBSWD_REAL
Use this API to set substation switching device real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_subswd_real(isub, inode, jnode, swdid, string, rval)
Fortran command syntax:
CALL SET_EXT_SUBSWD_REAL(ISUB, INODE, JNODE, SWDID, STRING, RVAL, IERR)
Where:
Integer ISUB
SUBSWD isub (input).
Integer INODE
SUBSWD inode (input).
Integer JNODE
SUBSWD jnode (input).
Character SWDID
SUBSWD swdid (input).
Character STRING
String indicating the extension SUBSWD field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.166. SET_EXT_SUB_CHAR
Use this API to set substation character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_sub_char(isub, string, cval)
Fortran command syntax:
CALL SET_EXT_SUB_CHAR(ISUB, STRING, CVAL, IERR)
Where:
Integer ISUB
SUB isub (input).
Character STRING
String indicating the extension SUB field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.167. SET_EXT_SUB_INT
Use this API to set substation integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_sub_int(isub, string, ival)
Fortran command syntax:
CALL SET_EXT_SUB_INT(ISUB, STRING, IVAL, IERR)
Where:
Integer ISUB
SUB isub (input).
Character STRING
String indicating the extension SUB field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.168. SET_EXT_SUB_LOGICAL
Use this API to set substation logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_sub_logical(isub, string, lval)
Fortran command syntax:
CALL SET_EXT_SUB_LOGICAL(ISUB, STRING, LVAL, IERR)
Where:
Integer ISUB
SUB isub (input).
Character STRING
String indicating the extension SUB field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.169. SET_EXT_SUB_REAL
Use this API to set substation real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_sub_real(isub, string, rval)
Fortran command syntax:
CALL SET_EXT_SUB_REAL(ISUB, STRING, RVAL, IERR)
Where:
Integer ISUB
SUB isub (input).
Character STRING
String indicating the extension SUB field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.170. SET_EXT_SWSHUNT_CHAR
Use this API to set switched shunt character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_swshunt_char(ibus, shntid, string, cval)
Fortran command syntax:
CALL SET_EXT_SWSHUNT_CHAR(IBUS, SHNTID, STRING, CVAL, IERR)
Where:
Integer IBUS
SWSHUNT ibus (input).
Character SHNTID
SWSHUNT shntid (input).
Character STRING
String indicating the extension SWSHUNT field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.171. SET_EXT_SWSHUNT_INT
Use this API to set switched shunt integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_swshunt_int(ibus, shntid, string, ival)
Fortran command syntax:
CALL SET_EXT_SWSHUNT_INT(IBUS, SHNTID, STRING, IVAL, IERR)
Where:
Integer IBUS
SWSHUNT ibus (input).
Character SHNTID
SWSHUNT shntid (input).
Character STRING
String indicating the extension SWSHUNT field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.172. SET_EXT_SWSHUNT_LOGICAL
Use this API to set switched shunt logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_swshunt_logical(ibus, shntid, string, lval)
Fortran command syntax:
CALL SET_EXT_SWSHUNT_LOGICAL(IBUS, SHNTID, STRING, LVAL, IERR)
Where:
Integer IBUS
SWSHUNT ibus (input).
Character SHNTID
SWSHUNT shntid (input).
Character STRING
String indicating the extension SWSHUNT field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.173. SET_EXT_SWSHUNT_REAL
Use this API to set switched shunt real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_swshunt_real(ibus, shntid, string, rval)
Fortran command syntax:
CALL SET_EXT_SWSHUNT_REAL(IBUS, SHNTID, STRING, RVAL, IERR)
Where:
Integer IBUS
SWSHUNT ibus (input).
Character SHNTID
SWSHUNT shntid (input).
Character STRING
String indicating the extension SWSHUNT field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.174. SET_EXT_SYSSWD_CHAR
Use this API to set system switching device character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_sysswd_char(ibus, jbus, ckt, string, cval)
Fortran command syntax:
CALL SET_EXT_SYSSWD_CHAR(IBUS, JBUS, CKT, STRING, CVAL, IERR)
Where:
Integer IBUS
SYSSWD ibus (input).
Integer JBUS
SYSSWD jbus (input).
Character CKT
SYSSWD ckt (input).
Character STRING
String indicating the extension SYSSWD field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.175. SET_EXT_SYSSWD_INT
Use this API to set system switching device integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_sysswd_int(ibus, jbus, ckt, string, ival)
Fortran command syntax:
CALL SET_EXT_SYSSWD_INT(IBUS, JBUS, CKT, STRING, IVAL, IERR)
Where:
Integer IBUS
SYSSWD ibus (input).
Integer JBUS
SYSSWD jbus (input).
Character CKT
SYSSWD ckt (input).
Character STRING
String indicating the extension SYSSWD field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.176. SET_EXT_SYSSWD_LOGICAL
Use this API to set system switching device logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_sysswd_logical(ibus, jbus, ckt, string, lval)
Fortran command syntax:
CALL SET_EXT_SYSSWD_LOGICAL(IBUS, JBUS, CKT, STRING, LVAL, IERR)
Where:
Integer IBUS
SYSSWD ibus (input).
Integer JBUS
SYSSWD jbus (input).
Character CKT
SYSSWD ckt (input).
Character STRING
String indicating the extension SYSSWD field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.177. SET_EXT_SYSSWD_REAL
Use this API to set system switching device real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_sysswd_real(ibus, jbus, ckt, string, rval)
Fortran command syntax:
CALL SET_EXT_SYSSWD_REAL(IBUS, JBUS, CKT, STRING, RVAL, IERR)
Where:
Integer IBUS
SYSSWD ibus (input).
Integer JBUS
SYSSWD jbus (input).
Character CKT
SYSSWD ckt (input).
Character STRING
String indicating the extension SYSSWD field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.178. SET_EXT_TRANSFORMER_CHAR
Use this API to set transformer character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_transformer_char(ibus, jbus, kbus, ckt, string, cval)
Fortran command syntax:
CALL SET_EXT_TRANSFORMER_CHAR(IBUS, JBUS, KBUS, CKT, STRING, CVAL, IERR)
Where:
Integer IBUS
TRANSFORMER ibus (input).
Integer JBUS
TRANSFORMER jbus (input).
Integer KBUS
TRANSFORMER kbus (input).
Character CKT
TRANSFORMER ckt (input).
Character STRING
String indicating the extension TRANSFORMER field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.179. SET_EXT_TRANSFORMER_INT
Use this API to set transformer integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_transformer_int(ibus, jbus, kbus, ckt, string, ival)
Fortran command syntax:
CALL SET_EXT_TRANSFORMER_INT(IBUS, JBUS, KBUS, CKT, STRING, IVAL, IERR)
Where:
Integer IBUS
TRANSFORMER ibus (input).
Integer JBUS
TRANSFORMER jbus (input).
Integer KBUS
TRANSFORMER kbus (input).
Character CKT
TRANSFORMER ckt (input).
Character STRING
String indicating the extension TRANSFORMER field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.180. SET_EXT_TRANSFORMER_LOGICAL
Use this API to set transformer logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_transformer_logical(ibus, jbus, kbus, ckt, string, lval)
Fortran command syntax:
CALL SET_EXT_TRANSFORMER_LOGICAL(IBUS, JBUS, KBUS, CKT, STRING, LVAL,
IERR)
Where:
Integer IBUS
TRANSFORMER ibus (input).
Integer JBUS
TRANSFORMER jbus (input).
Integer KBUS
TRANSFORMER kbus (input).
Character CKT
TRANSFORMER ckt (input).
Character STRING
String indicating the extension TRANSFORMER field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.181. SET_EXT_TRANSFORMER_REAL
Use this API to set transformer real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_transformer_real(ibus, jbus, kbus, ckt, string, rval)
Fortran command syntax:
CALL SET_EXT_TRANSFORMER_REAL(IBUS, JBUS, KBUS, CKT, STRING, RVAL, IERR)
Where:
Integer IBUS
TRANSFORMER ibus (input).
Integer JBUS
TRANSFORMER jbus (input).
Integer KBUS
TRANSFORMER kbus (input).
Character CKT
TRANSFORMER ckt (input).
Character STRING
String indicating the extension TRANSFORMER field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.182. SET_EXT_TWOTERMDC_CHAR
Use this API to set two-terminal dc line character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_twotermdc_char(name, string, cval)
Fortran command syntax:
CALL SET_EXT_TWOTERMDC_CHAR(NAME, STRING, CVAL, IERR)
Where:
Character NAME
TWOTERMDC name (input).
Character STRING
String indicating the extension TWOTERMDC field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.183. SET_EXT_TWOTERMDC_INT
Use this API to set two-terminal dc line integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_twotermdc_int(name, string, ival)
Fortran command syntax:
CALL SET_EXT_TWOTERMDC_INT(NAME, STRING, IVAL, IERR)
Where:
Character NAME
TWOTERMDC name (input).
Character STRING
String indicating the extension TWOTERMDC field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.184. SET_EXT_TWOTERMDC_LOGICAL
Use this API to set two-terminal dc line logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_twotermdc_logical(name, string, lval)
Fortran command syntax:
CALL SET_EXT_TWOTERMDC_LOGICAL(NAME, STRING, LVAL, IERR)
Where:
Character NAME
TWOTERMDC name (input).
Character STRING
String indicating the extension TWOTERMDC field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.185. SET_EXT_TWOTERMDC_REAL
Use this API to set two-terminal dc line real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_twotermdc_real(name, string, rval)
Fortran command syntax:
CALL SET_EXT_TWOTERMDC_REAL(NAME, STRING, RVAL, IERR)
Where:
Character NAME
TWOTERMDC name (input).
Character STRING
String indicating the extension TWOTERMDC field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.186. SET_EXT_VSCDC_CHAR
Use this API to set voltage source converter dc line character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_vscdc_char(name, string, cval)
Fortran command syntax:
CALL SET_EXT_VSCDC_CHAR(NAME, STRING, CVAL, IERR)
Where:
Character NAME
VSCDC name (input).
Character STRING
String indicating the extension VSCDC field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.187. SET_EXT_VSCDC_INT
Use this API to set voltage source converter dc line integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_vscdc_int(name, string, ival)
Fortran command syntax:
CALL SET_EXT_VSCDC_INT(NAME, STRING, IVAL, IERR)
Where:
Character NAME
VSCDC name (input).
Character STRING
String indicating the extension VSCDC field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.188. SET_EXT_VSCDC_LOGICAL
Use this API to set voltage source converter dc line logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_vscdc_logical(name, string, lval)
Fortran command syntax:
CALL SET_EXT_VSCDC_LOGICAL(NAME, STRING, LVAL, IERR)
Where:
Character NAME
VSCDC name (input).
Character STRING
String indicating the extension VSCDC field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.189. SET_EXT_VSCDC_REAL
Use this API to set voltage source converter dc line real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_vscdc_real(name, string, rval)
Fortran command syntax:
CALL SET_EXT_VSCDC_REAL(NAME, STRING, RVAL, IERR)
Where:
Character NAME
VSCDC name (input).
Character STRING
String indicating the extension VSCDC field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
12.190. SET_EXT_ZONE_CHAR
Use this API to set zone character extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_zone_char(izone, string, cval)
Fortran command syntax:
CALL SET_EXT_ZONE_CHAR(IZONE, STRING, CVAL, IERR)
Where:
Integer IZONE
ZONE izone (input).
Character STRING
String indicating the extension ZONE field desired (input).
Character*100 CVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'CVAL' set
IERR = 1
Element not found; 'CVAL' not set
IERR = 2
Bad value of 'STRING'; 'CVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'CVAL' not set
IERR = 4
Unknown error with data access; 'CVAL' not
set
IERR = 10
API Prereqs not met; 'CVAL' not set
12.191. SET_EXT_ZONE_INT
Use this API to set zone integer extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_zone_int(izone, string, ival)
Fortran command syntax:
CALL SET_EXT_ZONE_INT(IZONE, STRING, IVAL, IERR)
Where:
Integer IZONE
ZONE izone (input).
Character STRING
String indicating the extension ZONE field desired (input).
Integer IVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'IVAL' set
IERR = 1
Element not found; 'IVAL' not set
IERR = 2
Bad value of 'STRING'; 'IVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'IVAL' not set
IERR = 4
Unknown error with data access; 'IVAL' not set
IERR = 10
API Prereqs not met; 'IVAL' not set
12.192. SET_EXT_ZONE_LOGICAL
Use this API to set zone logical extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_zone_logical(izone, string, lval)
Fortran command syntax:
CALL SET_EXT_ZONE_LOGICAL(IZONE, STRING, LVAL, IERR)
Where:
Integer IZONE
ZONE izone (input).
Character STRING
String indicating the extension ZONE field desired (input).
Logical LVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'LVAL' set
IERR = 1
Element not found; 'LVAL' not set
IERR = 2
Bad value of 'STRING'; 'LVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'LVAL' not set
IERR = 4
Unknown error with data access; 'LVAL' not
set
IERR = 10
API Prereqs not met; 'LVAL' not set
12.193. SET_EXT_ZONE_REAL
Use this API to set zone real extension data.
This API routine was first introduced in release 35.1.0.
Python command syntax:
ierr = set_ext_zone_real(izone, string, rval)
Fortran command syntax:
CALL SET_EXT_ZONE_REAL(IZONE, STRING, RVAL, IERR)
Where:
Integer IZONE
ZONE izone (input).
Character STRING
String indicating the extension ZONE field desired (input).
Real RVAL
Value indicated by STRING (input).
Integer IERR
error code (output).
IERR = 0
No error; 'RVAL' set
IERR = 1
Element not found; 'RVAL' not set
IERR = 2
Bad value of 'STRING'; 'RVAL' not set
IERR = 3
Bad data type for field 'STRING'; 'RVAL' not set
IERR = 4
Unknown error with data access; 'RVAL' not
set
IERR = 10
API Prereqs not met; 'RVAL' not set
Chapter 13
Subsystem Data Retrieval
The subsystem data retrieval APIs are used to retrieve data from the PSS®E engine for elements (e.g., buses,
branches, etc.) in a subsystem. One or more input data items to each API allow the user to restrict the ele-
ments for which data is returned to a subset of subsystem elements (e.g., to omit out-of-service elements).
These APIs are grouped into families with each family containing up to six APIs:
• An API that returns the number of array entries required to hold one set of subsystem data items returned
by the data retrieval APIs in the family (e.g., GET_BUS_COUNT returns the number of buses in subsystem
SID that meet the editing criterion indicated by FLAG).
• A data retrieval API that returns an array of one or more sets of integer data values.
• A data retrieval API that returns an array of one or more sets of real data values.
• A data retrieval API that returns an array of one or more sets of complex data values.
• A data retrieval API that returns an array of one or more sets of character data values.
• An API that returns information on the data types corresponding to specified STRING values, each of which
may be specified to one or more of the data retrieval APIs in the family. STRING values that are valid input
values for both the real and complex data retrieval APIs of a family are indicated as being of type complex.
Each of the data retrieval APIs returns an array of one or more columns containing subsystem data items.
Input arguments specify the name of the array to be used, the number data items to be retrieved (which is
also the minimum number of columns required in the array), and the number of elements in each column
(which must be at least as large as the number returned by the first API listed above). Array elements beyond
those required to accommodate the requested data items are left unchanged by the data retrieval APIs.
These routines do not record themselves when called with recording enabled.

---

