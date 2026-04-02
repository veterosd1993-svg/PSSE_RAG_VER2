# Chapter 2. Node Breaker

Total functions: 71

---

## CONVERT_SECTION_TO_BUS

**Python syntax**: `ierr = convert_section_to_bus(ibus, inode, iarg, name)`

2.1. Node Breaker Operation
Use this API routine to convert a bus section, one that had been automatically created within a substation
due to open substation switching devices, into a main network bus. After the conversion, the new network
bus will reside in the same substation and all prior network connections will remain.
Only bus sections that are not the main parent bus can be converted.
If a plant exists at the parent bus of the bus section to be converted and if all machines are connected to
the bus section, then the plant will be removed from the parent bus once the conversion of the bus section
to a main network bus is made. The newly converted network bus will remain as a plant.
This API routine was first introduced in release 34.2.0.
Batch command syntax:
BAT_CONVERT_SECTION_TO_BUS IBUS INODE IARG 'NAME'
Python command syntax:
ierr = convert_section_to_bus(ibus, inode, iarg, name)
Fortran command syntax:
CALL CONVERT_SECTION_TO_BUS(IBUS, INODE, IARG, NAME, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Integer INODE
node number (input; no default allowed).
Integer IARG
bus number of the new network bus that is being converted from a
bus section (input; no default allowed).
Character*12 NAME
new bus name (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
invalid bus number
IERR = 4
bus not found
IERR = 5
invalid node number
IERR = 6
bus does not belong to a substation
IERR = 7
node is not found in the substation
IERR = 8
node is not connected to any bus section of
the specified bus
IERR = 9
selected bus section is the parent bus and
therefore is already a network bus
IERR = -1
data error, warning and information mes-
sages; one or more of: - Bus name is more
than 12 characters.

---

## ISOLATE2DCLINEBYBREAKER

**Python syntax**: `ierr = isolate2dclinebybreaker(namearg)`

Use this API to isolate a two-terminal DC line using system or substation breakers.
This API works in conjunction with the ISOLATE_LEVELS() API which sets the number of levels the ISO-
LATE2DCLINEBYBREAKER API can search outward into the network for breakers to open when attempting
to isolate the two-terminal dc line. If inadequate system or substation breakers are found, such that the
line is not successfully isolated, then specifying a larger ISOLATE_LEVELS() value may find enough addi-
tional breakers to open to achieve isolation of the line.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 34.3.0.
Batch command syntax:
BAT_ISOLATE2DCLINEBYBREAKER  NAMEARG
Python command syntax:
ierr = isolate2dclinebybreaker(namearg)
Fortran command syntax:
CALL ISOLATE2DCLINEBYBREAKER(NAMEARG, IERR)
Where:
Character*12 NAMEARG
Two-terminal DC line identifier (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
two-terminal dc line is not found
IERR = 2
topology error in bus branch model
IERR = 3
maximum levels reached and unable to iso-
late line
IERR = 4
prerequisite requirements for API are not met

---

## ISOLATE3WTBYBREAKER

**Python syntax**: `ierr = isolate3wtbybreaker(ibus, jbus, kbus, cktarg)`

Use this API to isolate a three-winding transformer using system or substation breakers.
This API works in conjunction with the ISOLATE_LEVELS() API which sets the number of levels the ISO-
LATE3WTBYBREAKER API can search outward into the network for breakers to open when attempting to
isolate the three-winding transformer. If inadequate system or substation breakers are found, such that
the three-winding transformer is not successfully isolated, then specifying a larger ISOLATE_LEVELS() value
may find enough additional breakers to open to achieve isolation.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_ISOLATE3WTBYBREAKER  IBUS JBUS KBUS CKTARG
Python command syntax:
ierr = isolate3wtbybreaker(ibus, jbus, kbus, cktarg)
Fortran command syntax:
CALL ISOLATE3WTBYBREAKER(IBUS, JBUS, KBUS, CKTARG, IERR)
Where:
Integer IBUS
from bus number (input).
Integer JBUS
to bus number (input).
Integer KBUS
last bus number (input).
Character*2 CKTARG
circuit identifier (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
circuit identifier may not start with &
IERR = 3
circuit identifier is more than two characters
IERR = 4
circuit is not found
IERR = 5
topology error in bus branch model
IERR = 6
maximum levels reached and unable to iso-
late line
IERR = 7
prerequisite requirements for API are not met

---

## ISOLATEBUSBYBREAKER

**Python syntax**: `ierr = isolatebusbybreaker(ibus)`

Use this API to isolate a bus using system or substation breakers.
This API works in conjunction with the ISOLATE_LEVELS() API which sets the number of levels the ISOLATE-
BUSBYBREAKER API can search outward into the network for breakers to open when attempting to success-
fully isolate the bus. If inadequate system or substation breakers are found, such that the bus is not suc-
cessfully isolated, then specifying a larger ISOLATE_LEVELS() value may find enough additional breakers to
open to achieve isolation of the bus.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_ISOLATEBUSBYBREAKER  IBUS
Python command syntax:
ierr = isolatebusbybreaker(ibus)
Fortran command syntax:
CALL ISOLATEBUSBYBREAKER(IBUS, IERR)
Where:
Integer IBUS
from bus number (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
topology error in bus branch model
IERR = 3
maximum levels reached and unable to iso-
late bus
IERR = 4
prerequisite requirements for API are not met

---

## ISOLATEFACTSBYBREAKER

**Python syntax**: `ierr = isolatefactsbybreaker(namearg)`

Use this API to isolate a FACTS device using system or substation breakers.
This API works in conjunction with the ISOLATE_LEVELS() API which sets the number of levels the ISOLATE-
FACTSBYBREAKER API can search outward into the network for breakers to open when attempting to isolate
the FACTS device. If inadequate system or substation breakers are found, such that the device is not suc-
cessfully isolated, then specifying a larger ISOLATE_LEVELS() value may find enough additional breakers to
open to achieve isolation of the FACTS device.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 34.3.0.
Batch command syntax:
BAT_ISOLATEFACTSBYBREAKER  NAMEARG
Python command syntax:
ierr = isolatefactsbybreaker(namearg)
Fortran command syntax:
CALL ISOLATEFACTSBYBREAKER(NAMEARG, IERR)
Where:
Character*12 NAMEARG
FACTS device name identifier (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
FACTS device is not found
IERR = 2
topology error in bus branch model
IERR = 3
maximum levels reached and unable to iso-
late device
IERR = 4
prerequisite requirements for API are not met

---

## ISOLATEINDMACHINEBYBREAKER

**Python syntax**: `ierr = isolateindmachinebybreaker(ibus, cktarg)`

Use this API to isolate an induction machine using system or substation breakers.
This API works in conjunction with the ISOLATE_LEVELS() API which sets the number of levels the ISOLATE-
LOADBYBREAKER API can search outward into the network for breakers to open when attempting to isolate
the induction machine. If inadequate system or substation breakers are found, such that the induction ma-
chine is not successfully isolated, then specifying a larger ISOLATE_LEVELS() value may find enough addi-
tional breakers to open to achieve isolation of the induction machine.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 34.3.0.
Batch command syntax:
BAT_ISOLATEINDMACHINEBYBREAKER  IBUS CKTARG
Python command syntax:
ierr = isolateindmachinebybreaker(ibus, cktarg)
Fortran command syntax:
CALL ISOLATEINDMACHINEBYBREAKER(IBUS, CKTARG, IERR)
Where:
Integer IBUS
from bus number (input).
Character*2 CKTARG
induction machine identifier (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
induction machine is not found
IERR = 3
topology error in bus branch model
IERR = 4
maximum levels reached and unable to iso-
late line
IERR = 5
prerequisite requirements for API are not met

---

## ISOLATELINEBYBREAKER

**Python syntax**: `ierr = isolatelinebybreaker(ibus, jbus, cktarg)`

Use this API to isolate a two-winding transformer or non-transformer line using system or substation break-
ers.
This API works in conjunction with the ISOLATE_LEVELS() API which sets the number of levels the ISO-
LATELINEBYBREAKER API can search outward into the network for breakers to open when attempting to
isolate the two-winding transformer or non-transformer line. If inadequate system or substation breakers
are found, such that the line is not successfully isolated, then specifying a larger ISOLATE_LEVELS() value
may find enough additional breakers to open to achieve isolation of the line.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_ISOLATELINEBYBREAKER  IBUS JBUS CKTARG
Python command syntax:
ierr = isolatelinebybreaker(ibus, jbus, cktarg)
Fortran command syntax:
CALL ISOLATELINEBYBREAKER(IBUS, JBUS, CKTARG, IERR)
Where:
Integer IBUS
from bus number (input).
Integer JBUS
to bus number (input).
Character*2 CKTARG
circuit identifier (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
circuit identifier may not start with &
IERR = 3
circuit identifier is more than two characters
IERR = 4
circuit is not found
IERR = 5
topology error in bus branch model
IERR = 6
maximum levels reached and unable to iso-
late line
IERR = 7
prerequisite requirements for API are not met

---

## ISOLATELOADBYBREAKER

**Python syntax**: `ierr = isolateloadbybreaker(ibus, cktarg)`

Use this API to isolate a load using system or substation breakers.
This API works in conjunction with the ISOLATE_LEVELS() API which sets the number of levels the ISOLATE-
LOADBYBREAKER API can search outward into the network for breakers to open when attempting to iso-
late the load. If inadequate system or substation breakers are found, such that the load is not suc-cessfully
isolated, then specifying a larger ISOLATE_LEVELS() value may find enough additional breakers to open to
achieve isolation of the load.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_ISOLATELOADBYBREAKER  IBUS CKTARG
Python command syntax:
ierr = isolateloadbybreaker(ibus, cktarg)
Fortran command syntax:
CALL ISOLATELOADBYBREAKER(IBUS, CKTARG, IERR)
Where:
Integer IBUS
from bus number (input).
Character*2 CKTARG
load identifier (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
load is not found
IERR = 3
topology error in bus branch model
IERR = 4
maximum levels reached and unable to iso-
late line
IERR = 5
prerequisite requirements for API are not met

---

## ISOLATEMACHINEBYBREAKER

**Python syntax**: `ierr = isolatemachinebybreaker(ibus, cktarg)`

Use this API to isolate a machine using system or substation breakers.
This API works in conjunction with the ISOLATE_LEVELS() API which sets the number of levels the ISO-
LATEMACHINEBYBREAKER API can search outward into the network for breakers to open when attempting
to isolate the machine. If inadequate system or substation breakers are found, such that the machine is not
successfully isolated, then specifying a larger ISOLATE_LEVELS() value may find enough additional breakers
to open to achieve isolation of the machine.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_ISOLATEMACHINEBYBREAKER  IBUS CKTARG
Python command syntax:
ierr = isolatemachinebybreaker(ibus, cktarg)
Fortran command syntax:
CALL ISOLATEMACHINEBYBREAKER(IBUS, CKTARG, IERR)
Where:
Integer IBUS
from bus number (input).
Character*2 CKTARG
machine identifier (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
machine is not found
IERR = 3
topology error in bus branch model
IERR = 4
maximum levels reached and unable to iso-
late line
IERR = 5
prerequisite requirements for API are not met

---

## ISOLATEMSLINEBYBREAKER

**Python syntax**: `ierr = isolatemslinebybreaker(ibus, jbus, cktarg)`

Use this API to isolate a multi-section line using system or substation breakers.
This API works in conjunction with the ISOLATE_LEVELS() API used to set the number of levels the ISO-
LATEMSLINEBYBREAKER API can search outward into the network for breakers to open when attempt-
ing to isolate the multi-section line. If inadequate system or substation breakers are found, such that the
multi-section line is not successfully isolated, then specifying a larger ISOLATE_LEVELS() value may find
enough additional breakers to open to achieve isolation of the multi-section line.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_ISOLATEMSLINEBYBREAKER  IBUS JBUS CKTARG
Python command syntax:
ierr = isolatemslinebybreaker(ibus, jbus, cktarg)
Fortran command syntax:
CALL ISOLATEMSLINEBYBREAKER(IBUS, JBUS, CKTARG, IERR)
Where:
Integer IBUS
from bus number (input).
Integer JBUS
to bus number (input).
Character*2 CKTARG
circuit identifier (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
circuit identifier is more than two characters
IERR = 3
circuit is not found
IERR = 4
topology error in bus branch model
IERR = 5
maximum levels reached and unable to iso-
late line
IERR = 6
prerequisite requirements for API are not met

---

## ISOLATEMTDCLINEBYBREAKER

**Python syntax**: `ierr = isolatemtdclinebybreaker(namearg)`

Use this API to isolate a multi-terminal dc line using system or substation breakers.
This API works in conjunction with the ISOLATE_LEVELS() API which sets the number of levels the ISO-
LATEMTDCLINEBYBREAKER API can search outward into the network for breakers to open when attempt-
ing to isolate the multi-terminal dc line. If inadequate system or substation breakers are found, such that
the line is not successfully isolated, then specifying a larger ISOLATE_LEVELS() value may find enough ad-
ditional breakers to open to achieve isolation of the line.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 34.3.0.
Batch command syntax:
BAT_ISOLATEMTDCLINEBYBREAKER  NAMEARG
Python command syntax:
ierr = isolatemtdclinebybreaker(namearg)
Fortran command syntax:
CALL ISOLATEMTDCLINEBYBREAKER(NAMEARG, IERR)
Where:
Character*12 NAMEARG
Multi-terminal dc line identifier (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
multi-terminal dc line is not found
IERR = 2
topology error in bus branch model
IERR = 3
maximum levels reached and unable to iso-
late line
IERR = 4
prerequisite requirements for API are not met

---

## ISOLATENODEBYBREAKER

**Python syntax**: `ierr = isolatenodebybreaker(istarg, iarg)`

Use this API to isolate a substation node using system or substation breakers.
This API works in conjunction with the ISOLATE_LEVELS() API which sets the number of levels the ISO-
LATENODEBYBREAKER API can search outward into the network for breakers to open when attempting to
isolate the substation node. If inadequate system or substation breakers are found, such that the node
is not successfully isolated, then specifying a larger ISOLATE_LEVELS() value may find enough additional
breakers to open to achieve isolation of the node.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_ISOLATENODEBYBREAKER  ISTARG IARG
Python command syntax:
ierr = isolatenodebybreaker(istarg, iarg)
Fortran command syntax:
CALL ISOLATENODEBYBREAKER(ISTARG, IARG, IERR)
Where:
Integer ISTARG
substation number (input).
Integer IARG
node number (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
substation in not foung
IERR = 2
node not found in substation
IERR = 3
topology error in bus branch model
IERR = 4
maximum levels reached and unable to iso-
late line
IERR = 5
prerequisite requirements for API are not met

---

## ISOLATESHUNTBYBREAKER

**Python syntax**: `ierr = isolateshuntbybreaker(ibus, cktarg)`

Use this API to isolate a fixed shunt using system or substation breakers.
This API works in conjunction with the ISOLATE_LEVELS() API which sets the number of levels the ISO-
LATESHUNTBYBREAKER API can search outward into the network for breakers to open when attempting to
successfully isolate the fixed shunt. If inadequate system or substation breakers are found, such that the
shunt is not successfully isolated, then specifying a larger ISOLATE_LEVELS() value may find enough addi-
tional breakers to open to achieve isolation of the shunt.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_ISOLATESHUNTBYBREAKER  IBUS CKTARG
Python command syntax:
ierr = isolateshuntbybreaker(ibus, cktarg)
Fortran command syntax:
CALL ISOLATESHUNTBYBREAKER(IBUS, CKTARG, IERR)
Where:
Integer IBUS
from bus number (input).
Character*2 CKTARG
fixed shunt identifier (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
fixed shunt is not found
IERR = 3
topology error in bus branch model
IERR = 4
maximum levels reached and unable to iso-
late line
IERR = 5
prerequisite requirements for API are not met

---

## ISOLATESWDBYBREAKER

**Python syntax**: `ierr = isolateswdbybreaker(station, ibus, jbus, cktarg)`

Use this API to isolate a substation switching device using system or substation breakers.
This API works in conjunction with the ISOLATE_LEVELS() API which sets the number of levels the ISO-
LATESWDBYBREAKER API can search outward into the network for breakers to open when attempting to
isolate the substation switching device. If inadequate system or substation breakers are found, such that
the substation switching device is not successfully isolated, then specifying a larger ISOLATE_LEVELS() val-
ue may find enough additional breakers to open to achieve isolation.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_ISOLATESWDBYBREAKER  STATION IBUS JBUS CKTARG
Python command syntax:
ierr = isolateswdbybreaker(station, ibus, jbus, cktarg)
Fortran command syntax:
CALL ISOLATESWDBYBREAKER(STATION, IBUS, JBUS, CKTARG, IERR)
Where:
Integer STATION
substation number (input).
Integer IBUS
from bus number (input).
Integer JBUS
to bus number (input).
Character*2 CKTARG
circuit identifier (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
substation in not foung
IERR = 2
node not found in substation
IERR = 3
circuit identifier is more than two characters
IERR = 4
circuit is not found
IERR = 5
topology error in bus branch model
IERR = 6
maximum levels reached and unable to iso-
late line
IERR = 7
prerequisite requirements for API are not met

---

## ISOLATESWSHUNTBYBREAKER

**Python syntax**: `ierr = isolateswshuntbybreaker(ibus)`

This API routine is obsolete. It has been replaced by the API routine  IsolateSwShuntByBreaker_2 .
Use this API to isolate a switched shunt using system or substation breakers.
This API works in conjunction with the ISOLATE_LEVELS() API which sets the number of levels the ISO-
LATESWSHUNTBYBREAKER API can search outward into the network for breakers to open when attempting
to successfully isolate the switched shunt. If inadequate system or substation breakers are found, such that
the switched shunt is not successfully isolated, then specifying a larger ISOLATE_LEVELS() value may find
enough additional breakers to open to achieve isolation.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_ISOLATESWSHUNTBYBREAKER  IBUS
Python command syntax:
ierr = isolateswshuntbybreaker(ibus)
Fortran command syntax:
CALL ISOLATESWSHUNTBYBREAKER(IBUS, IERR)
Where:
Integer IBUS
from bus number (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
switched shunt is not found
IERR = 3
topology error in bus branch model
IERR = 4
maximum levels reached and unable to iso-
late line
IERR = 5
prerequisite requirements for API are not met

---

## ISOLATESWSHUNTBYBREAKER_2

**Python syntax**: `ierr = isolateswshuntbybreaker_2(ibus, id)`

Use this API to isolate a switched shunt using system or substation breakers.
This API works in conjunction with the ISOLATE_LEVELS() API which sets the number of levels the ISO-
LATESWSHUNTBYBREAKER API can search outward into the network for breakers to open when attempting
to successfully isolate the switched shunt. If inadequate system or substation breakers are found, such that
the switched shunt is not successfully isolated, then specifying a larger ISOLATE_LEVELS() value may find
enough additional breakers to open to achieve isolation.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_ISOLATESWSHUNTBYBREAKER_2  IBUS, 'ID'
Python command syntax:
ierr = isolateswshuntbybreaker_2(ibus, id)
Fortran command syntax:
CALL ISOLATESWSHUNTBYBREAKER_2(IBUS, ID, IERR)
Where:
Integer IBUS
from bus number (input).
character*2 ID
Switched shunt identifier (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
switched shunt is not found
IERR = 3
topology error in bus branch model
IERR = 4
maximum levels reached and unable to iso-
late line
IERR = 5
prerequisite requirements for API are not met

---

## ISOLATEVSCDCLINEBYBREAKER

**Python syntax**: `ierr = isolatevscdclinebybreaker(namearg)`

Use this API to isolate a VSC DC line using system or substation breakers.
This API works in conjunction with the ISOLATE_LEVELS() API which sets the number of levels the ISOLAT-
EVSCDCLINEBYBREAKER API can search outward into the network for breakers to open when attempting to
isolate the VSC dc line. If inadequate system or substation breakers are found, such that the line is not suc-
cessfully isolated, then specifying a larger ISOLATE_LEVELS() value may find enough additional breakers to
open to achieve isolation of the line.
Use the RESTORESTATESFROMISOLATE API to restore the original network working case after an Isolate. It is
recommended that you save your network case prior to running any "Isolate". Multiple "Isolate" actions can
be run, and other network changes can be made, but only the original network working case prior to the
initial "Isolate", or prior to the first "Isolate" after a "Restore", will be restored.
This API routine was first introduced in release 34.3.0.
Batch command syntax:
BAT_ISOLATEVSCDCLINEBYBREAKER  NAMEARG
Python command syntax:
ierr = isolatevscdclinebybreaker(namearg)
Fortran command syntax:
CALL ISOLATEVSCDCLINEBYBREAKER(NAMEARG, IERR)
Where:
Character*12 NAMEARG
VSC DC line identifier (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
vsc dc line is not found
IERR = 2
topology error in bus branch model
IERR = 3
maximum levels reached and unable to iso-
late line
IERR = 4
prerequisite requirements for API are not met

---

## RESTORESTATESFROMISOLATE

**Python syntax**: `restorestatesfromisolate(ierr)`

Use this API to restore the network working case back to its original state; the state prior to all "Isolate By
Breaker" actions that have been taken. Caution: Any network changes that may have been made since the
initial "Isolate" action will be lost.
This API routine was first introduced in release 34.1.0.
Batch command syntax:
BAT_RESTORESTATESFROMISOLATE IERR
Python command syntax:
restorestatesfromisolate(ierr)
Fortran command syntax:
CALL RESTORESTATESFROMISOLATE(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
No error
IERR = 1
error restoring working case
IERR = 2
prerequisite requirements for API are not met

---

## STATION_AMPOUT

**Python syntax**: `ierr = station_ampout(all, station)`

Use this API to print current within a substation.
This API routine was first introduced in release 35.3.3.
Batch command syntax:
BAT_STATION_AMPOUT ALL STATION
Python command syntax:
ierr = station_ampout(all, station)
Fortran command syntax:
CALL STATION_AMPOUT(ALL, STATION, IERR)
Where:
Integer ALL
(input).
ALL = 1
report the power flows of all substations
ALL = 2
report the power flows of substation STATION
Integer STATION
substation number (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
invalid ALL value
IERR = 2
invalid STATION number
IERR = 3
STATION does not exist
IERR = 4
prerequisite requirements for API are not met

---

## STATION_BUILD_CONFIG

**Python syntax**: `ierr = station_build_config(ibus, istarg, namear, subtyp)`

Use this API to automatically build a general layout configuration for a bus being built within a substation.
Once the substation is built, the layout can be further modified within the substation diagram and substa-
tion editor in order to match specific configurations.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_BUILD_CONFIG IBUS ISTARG NAMEAR SUBTYP
Python command syntax:
ierr = station_build_config(ibus, istarg, namear, subtyp)
Fortran command syntax:
CALL BUILDBUSCONFIGURATION(IBUS, ISTARG, NAMEAR, SUBTYP, IERR)
Where:
Integer IBUS
bus being built within the substation (input).
Integer ISTARG
station number used to uniquely identify this substation (input).
Character*40 NAMEAR
station name used to uniquely identify this substation (input).
Integer SUBTYP
basic layout configuration to build for the specified bus (input; 1 by
default).
SUBTYP = 1
single bus
SUBTYP = 2
ring bus
SUBTYP = 3
double breaker, double bus
SUBTYP = 4
breaker and a half bus
SUBTYP = 5
single breaker, double bus
SUBTYP = 6
main transfer bus
SUBTYP = 7
breaker and a half bus, with odd/even nodes
in columns
SUBTYP = 8
single breaker, double bus, with odd/even
nodes in columns
Integer IERR
error code (output).
IERR = 1
bus does not exist
IERR = 2
invalid substation number
IERR = 3
substation model already exists for bus
IERR = 4
nodes to be added in the substation greater
than maximum
IERR = 5
total nodes in the substation greater than
maximum
IERR = 6
error building the substation
IERR = 7
error building the nodes and switching de-
vices
IERR = 8
Prerequisite requirements for function not
met

---

## STATION_LIST

**Python syntax**: `ierr = station_list(option, station)`

Use this API to list components in a substation.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_LIST OPTION STATION
Python command syntax:
ierr = station_list(option, station)
Fortran command syntax:
CALL SLIST(OPTION, STATION, IERR)
Where:
Integer OPTION
(input).
OPTION = 1
list all substations
OPTION = 2
list substation STATION
Integer STATION
substation number (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
invalid OPTION value
IERR = 2
invalid STATION number
IERR = 3
STATION does not exist
IERR = 4
prerequisite requirements for API are not met

---

## STATION_POUT

**Python syntax**: `ierr = station_pout(option, station)`

This API routine is obsolete. It has been replaced by the API routine  station_pout_2 .
Use this API to print power flows in a substation.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_POUT OPTION STATION
Python command syntax:
ierr = station_pout(option, station)
Fortran command syntax:
CALL SPOUT(OPTION, STATION, IERR)
Where:
Integer OPTION
(input).
OPTION = 1
report the power flows of all substations
OPTION = 2
report the power flows of substation STATION
Integer STATION
substation number (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
invalid OPTION value
IERR = 2
STATION does not exist
IERR = 3
prerequisite requirements for API are not met

---

## STATION_POUT_2

**Python syntax**: `ierr = station_pout_2(all, station, option)`

Use this API to print power flows within a substation.
This API routine was first introduced in release 34.6.0.
Batch command syntax:
BAT_STATION_POUT_2 ALL STATION OPTION
Python command syntax:
ierr = station_pout_2(all, station, option)
Fortran command syntax:
CALL SPOUT_2(ALL, STATION, OPTION, IERR)
Where:
Integer ALL
(input).
ALL = 1
report the power flows of all substations
ALL = 2
report the power flows of substation STATION
Integer STATION
substation number (input).
Integer OPTION
(input).
OPTION = 0
Do not display loop flow values
OPTION = 1
Show all flow values
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
invalid ALL value
IERR = 2
invalid STATION number
IERR = 3
STATION does not exist
IERR = 4
invalid OPTION value
IERR = 5
prerequisite requirements for API are not met

---

## STATION_TREE

**Python syntax**: `ierr = station_tree(intopt, station)`

Use this API routine to check the node breaker model and the consistency between node breaker and bus
branch models.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_TREE INTOPT STATION
Python command syntax:
ierr = station_tree(intopt, station)
Fortran command syntax:
CALL STREE(INTOPT, STATION, IERR)
Where:
Integer INTOPT
operation mode (input; 1 by default).
INTOPT = 0
check all changed substations
INTOPT = 1
check all substations
INTOPT = 2
check individual substation
Integer STATION
substation number. Used if INTOPT = 2. (input).
Integer IERR
error code (output).
IERR = 1
invalid INTOPT value
IERR = 2
invalid substation number
IERR = 3
substation does not exist
IERR = 4
topology error in bus branch model
IERR = 5
Prerequisite requirements for function not
met
This chapter describes the API routines used in PSS®E Node Breaker operations.

---

## FETCH_ADJVAR_TERM_NODE

**Python syntax**: `ierr,intgar = fetch_adjvar_term_node(ibus, cktarg)`

2.2. Node Breaker Data
Use this API to obtain the terminal node to which an OPF adjustable bus shunt is connected to.
This API routine was first introduced in release 34.8.0 and 35.2.0.
Python command syntax:
ierr,intgar = fetch_adjvar_term_node(ibus, cktarg)
Fortran command syntax:
CALL FETCH_ADJVAR_TERM_NODE(IBUS, CKTARG, INTGAR, IERR)
Where:
Integer IBUS
from bus number (input).
Character*2 CKTARG
OPF adjustable var identifier (input).
Integer INTGAR
node terminal number (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
OPF adjustable bus shunt identifier is more
than two characters
IERR = 3
OPF adjustable bus shunt not found

---

## FETCH_INDMACHINE_TERM_NODE

**Python syntax**: `ierr,intgar = fetch_indmachine_term_node(ibus, cktarg)`

Use this API to obtain the terminal node to which a machine is connected to.
This API routine was first introduced in release 34.8.0 and 35.2.0.
Python command syntax:
ierr,intgar = fetch_indmachine_term_node(ibus, cktarg)
Fortran command syntax:
CALL FETCH_INDMACHINE_TERM_NODE(IBUS, CKTARG, INTGAR, IERR)
Where:
Integer IBUS
from bus number (input).
Character*2 CKTARG
induction machine identifier (input).
Integer INTGAR
node terminal number (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
machine identifier is more than two charac-
ters
IERR = 3
machine not found

---

## FETCH_LOAD_TERM_NODE

**Python syntax**: `ierr,intgar = fetch_load_term_node(ibus, cktarg)`

Use this API to obtain the terminal node to which a load is connected to.
This API routine was first introduced in release 34.8.0 and 35.2.0.
Python command syntax:
ierr,intgar = fetch_load_term_node(ibus, cktarg)
Fortran command syntax:
CALL FETCH_LOAD_TERM_NODE(IBUS, CKTARG, INTGAR, IERR)
Where:
Integer IBUS
from bus number (input).
Character*2 CKTARG
load identifier (input).
Integer INTGAR
node terminal number (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
load identifier is more than two characters
IERR = 3
load not found

---

## FETCH_MACHINE_TERM_NODE

**Python syntax**: `ierr,intgar = fetch_machine_term_node(ibus, cktarg)`

Use this API to obtain the terminal node to which a machine is connected to.
This API routine was first introduced in release 34.8.0 and 35.2.0.
Python command syntax:
ierr,intgar = fetch_machine_term_node(ibus, cktarg)
Fortran command syntax:
CALL FETCH_MACHINE_TERM_NODE(IBUS, CKTARG, INTGAR, IERR)
Where:
Integer IBUS
from bus number (input).
Character*2 CKTARG
machine identifier (input).
Integer INTGAR
node terminal number (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
machine identifier is more than two charac-
ters
IERR = 3
machine not found

---

## FETCH_SHUNT_TERM_NODE

**Python syntax**: `ierr,intgar = fetch_shunt_term_node(ibus, cktarg)`

Use this API to obtain the terminal node to which a shunt is connected to.
This API routine was first introduced in release 34.8.0 and 35.2.0.
Python command syntax:
ierr,intgar = fetch_shunt_term_node(ibus, cktarg)
Fortran command syntax:
CALL FETCH_SHUNT_TERM_NODE(IBUS, CKTARG, INTGAR, IERR)
Where:
Integer IBUS
from bus number (input).
Character*2 CKTARG
shunt identifier (input).
Integer INTGAR
node terminal number (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
shunt identifier is more than two characters
IERR = 3
shunt not found

---

## FETCH_SWS_SHUNT_TERM_NODE

**Python syntax**: `ierr,intgar = fetch_sws_shunt_term_node(ibus)`

This API routine is obsolete. It has been replaced by the API routine  fetch_sws_shunt_term_node_2 .
Use this API to obtain the terminal node to which a switched shunt is connected to.
This API routine was first introduced in release 34.8.0.
Python command syntax:
ierr,intgar = fetch_sws_shunt_term_node(ibus)
Fortran command syntax:
CALL FETCH_SWS_SHUNT_TERM_NODE(IBUS, INTGAR, IERR)
Where:
Integer IBUS
from bus number (input).
Integer INTGAR
node terminal number (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
switched shunt not found

---

## FETCH_SWS_SHUNT_TERM_NODE_2

**Python syntax**: `ierr,intgar = fetch_sws_shunt_term_node_2(ibus, cktarg)`

Use this API to obtain the terminal node to which a switched shunt is connected to.
This API routine was first introduced in release 35.2.
Python command syntax:
ierr,intgar = fetch_sws_shunt_term_node_2(ibus, cktarg)
Fortran command syntax:
CALL FETCH_SWS_SHUNT_TERM_NODE_2(IBUS, CKTARG, INTGAR, IERR)
Where:
Integer IBUS
from bus number (input).
Character*2 CKTARG
switched shunt identifier (input).
Integer INTGAR
node terminal number (output).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
switched shunt identifier is more than two
characters
IERR = 3
switched shunt not found

---

## PLANT_BUS_SECTION_CHNG

**Python syntax**: `ierr = plant_bus_section_chng(i, node, intgar, realar)`

This API routine is obsolete. It has been replaced by the API routine  plant_chng_3 .
Use this API routine to modify the data of an existing plant in the working case (see PSSE Data Formats Ref-
erence Manual, Generator Data).
This API routine was first introduced in release 34.0.1.
Batch command syntax:
BAT_PLANT_BUS_SECTION_CHNG  I NODE INTGAR REALAR(1)..REALAR(2)
Python command syntax:
ierr = plant_bus_section_chng(i, node, intgar, realar)
Fortran command syntax:
CALL PLANT_BUS_SECTION_CHNG(I, NODE, INTGAR, REALAR, IERR)
Where:
Integer I
bus number (input; no default allowed).
Integer NODE
node number (input; no default allowed).
Integer INTGAR (1)
one element. See the PLANT_DATA_3 API routine for details (input).
Real REALAR (2)
See the PLANT_DATA_3 API routine for details (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 3
no plant at bus
IERR = 4
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - invalid scheduled
voltage - regulated bus not found - plant
specified as remotely regulating itself - type
code of regulated bus is not 1 or 2 - RMPCT is
not positive

---

## STATION_2DC_BUS_TERM_CHNG

**Python syntax**: `ierr = station_2dc_bus_term_chng(name, ibus, inode)`

Use this API to change the station two-term dc rectifier or inverter node terminal connection in the work-
ing case. This api is defined using the rectifier or inverter end bus number and the desired node number to
connect to that end.
This API routine was first introduced in release 35.5.
Batch command syntax:
STATION_2DC_BUS_TERM_CHNG NAME IBUS INODE
Python command syntax:
ierr = station_2dc_bus_term_chng(name, ibus, inode)
Fortran command syntax:
CALL STATION_2DC_BUS_TERM_CHNG(NAME, IBUS, INODE, IERR)
Where:
character*12 NAME
quoted name of the two-terminal dc line whose node terminal con-
nection data is being changed (input; no default allowed).
Integer IBUS
bus number of desired dc rectifier or inverter end being modified (in-
put; no default allowed).
Integer INODE
node number to which the dc rectifier or inverter end is to be at-
tached. Node must correspond to IBUS (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
two-terminal dc line not found
IERR = 2
bus is not part of a substation
IERR = 3
node not found in substation
IERR = 4
Invalid node number
IERR = 5
node-breaker terminal connection table is full
IERR = 6
prerequisite requirements for API are not met
IERR = 7
bus not found
IERR = 8
bus not a converter bus of dc line

---

## STATION_2DC_CONV_TERM_CHNG

**Python syntax**: `ierr = station_2dc_conv_term_chng(name, nodes)`

This API changes both node terminal connections of an existing two-term dc rectifier and inverter terminal
data in the working case.
A new API, station_2dc_bus_term_chng, has been introduced at 35.5 in which the node terminal connec-
tion at one end is changed by specifying the bus and desired node.
This API routine was first introduced in release 34.3.0.
Batch command syntax:
BAT_STATION_2DC_CONV_TERM_CHNG  NAME NODES(1) NODES(2)
Python command syntax:
ierr = station_2dc_conv_term_chng(name, nodes)
Fortran command syntax:
CALL ST_NTWOTERMDC(NAME, NODES, IERR)
Where:
character*12 NAME
quoted name of the two-terminal dc line for which node terminal da-
ta for one or both of its converters is to be specified (input; no de-
fault allowed).
Integer NODES (2)
array of elements specifying (input).
NODES(1)
node number to which the dc rectifier end is
attached
NODES(2)
node number to which the dc inverter end is
attached
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
two-terminal dc line not found
IERR = 2
bus associated with node is not part of a sub-
station
IERR = 3
node does not exist
IERR = 4
Invalid node number
IERR = 5
node-breaker terminal connection table is full
IERR = 6
prerequisite requirements for API are not met

---

## STATION_ADJVAR_TERM_CHNG

**Python syntax**: `ierr = station_adjvar_term_chng(bus, cktarg, intgar)`

Use this API to change a substation OPF adjustable bus shunt node terminal connection in the working
case.
This API routine was first introduced in release 34.2.0.
Batch command syntax:
BAT_STATION_ADJVAR_TERM_CHNG  BUS CKTARG INTGAR
Python command syntax:
ierr = station_adjvar_term_chng(bus, cktarg, intgar)
Fortran command syntax:
CALL ST_NADJVAR(BUS, CKTARG, INTGAR, IERR)
Where:
Integer BUS
from bus number (input).
Character*2 CKTARG
adjustable bus shunt identifier (input).
Integer INTGAR
node terminal number (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
OPF adjustable bus shunt identifier is more
than two characters
IERR = 3
OPF adjustable bus shunt is not found
IERR = 4
bus does not belong to a substation
IERR = 5
node not found in substation
IERR = 6
invalid node number
IERR = 7
node-breaker terminal connection table is full
IERR = 8
error when moving OPF adjustable bus shunt
terminal connection
IERR = 9
prerequisite requirements for API are not met

---

## STATION_BRANCH_TERM_CHNG

**Python syntax**: `ierr = station_branch_term_chng(ibus, jbus, cktarg, nodes)`

Use this API to access existing station branch terminal data in the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_BRANCH_TERM_CHNG  IBUS JBUS CKTARG NODES(1) NODES(2)
Python command syntax:
ierr = station_branch_term_chng(ibus, jbus, cktarg, nodes)
Fortran command syntax:
CALL ST_NBRANCH(IBUS, JBUS, CKTARG, NODES, IERR)
Where:
Integer IBUS
from bus number (input).
Integer JBUS
to bus number (input).
Character*2 CKTARG
circuit identifier (input).
Integer NODES (2)
array of 2 elements specifying (input).
NODES(1)
from node number
NODES(2)
to node number
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
bus does not belong to a substation
IERR = 3
node does not exist in substation
IERR = 4
invalid node number
IERR = 5
circuit identifier is more than two characters
IERR = 6
circuit identifier may not start with &
IERR = 7
circuit not found
IERR = 8
error when moving branch terminal connec-
tion
IERR = 9
node-breaker terminal connection table is full
IERR = 10
prerequisite requirements for API are not met

---

## STATION_BRANCH_TERM_MOVE

**Python syntax**: `ierr = station_branch_term_move(ibus, jbus, cktarg, dsnode)`

Use this API to move one terminal node connection of a branch in the working case. The second bus argu-
ment (JBUS) is the bus at which the bus at which the node connection will be moved to the node designat-
ed in the DSNODE argument.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_BRANCH_TERM_MOVE  IBUS JBUS CKTARG DSNODE
Python command syntax:
ierr = station_branch_term_move(ibus, jbus, cktarg, dsnode)
Fortran command syntax:
CALL MOVEBRANCHTERMINAL(IBUS, JBUS, CKTARG, DSNODE, IERR)
Where:
Integer IBUS
from bus number (input).
Integer JBUS
to bus number. This is the bus for which the node connection will be
moved to the node designated in DSNODE. (input).
Character*2 CKTARG
circuit identifier (input).
Integer DSNODE
new terminal node number (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
bus does not belong to a substation
IERR = 3
node not found in substation
IERR = 4
invalid node number
IERR = 5
circuit identifier is more than two characters
IERR = 6
circuit identifier may not start with &
IERR = 7
circuit not found
IERR = 8
error when moving branch terminal connec-
tion
IERR = 9
node-breaker terminal connection table is full
IERR = 10
prerequisite requirements for API are not met

---

## STATION_BUS_PURG

**Python syntax**: `ierr = station_bus_purg(station,ibus)`

This API routine was first introduced in release 34.2.0.
Batch command syntax:
BAT_STATION_BUS_PURG  STATION IBUS
Python command syntax:
ierr = station_bus_purg(station,ibus)
Fortran command syntax:
CALL PURG_STATION_BUS(STATION, IBUS, IERR)
Where:
Integer STATION
substation number (input).
Integer IBUS
bus number (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
invalid STATION number
IERR = 2
STATION does not exist
IERR = 3
BUS does not exist
IERR = 4
unable to move all connections back to origi-
nal network bus
IERR = 5
prerequisite requirements for API are not met

---

## STATION_CHNG

**Python syntax**: `ierr = station_chng(station, realar, namear)`

Use this API to modify the data of an existing substation data in the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_CHNG  STATION REALAR(1)..REALAR(3) NAMEAR
Python command syntax:
ierr = station_chng(station, realar, namear)
Fortran command syntax:
CALL STATION_CHNG(STATION, REALAR, NAMEAR, IERR)
Where:
Integer STATION
substation number (input; no default allowed).
Real REALAR (3)
array of elements specifying (input).
REALAR(1)
substation latitude
REALAR(2)
substation longitude
REALAR(3)
substation grounding resistance
Character*40 NAMEAR
substation name (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
invalid substation number
IERR = 2
substation not found
IERR = 3
substation name has been used
IERR = 4
substation table is full
IERR = 5
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - Latitude/longitude
out of range - Substation grounding dc re-
sistance is less than 0.0 - Substation name is
more than STATIONNAMLEN characters

---

## STATION_DATA

**Python syntax**: `ierr = station_data(station, realar, namear)`

Use this API to modify the data of an existing substation data in the working case, or to add a new substa-
tion to the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_DATA  STATION REALAR(1)..REALAR(3) NAMEAR
Python command syntax:
ierr = station_data(station, realar, namear)
Fortran command syntax:
CALL STATION_API(STATION, REALAR, NAMEAR, IERR)
Where:
Integer STATION
substation number (input; no default allowed).
Real REALAR (3)
array of elements specifying (input).
REALAR(1)
substation latitude
REALAR(2)
substation longitude
REALAR(3)
substation grounding resistance
Character*40 NAMEAR
substation name (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
invalid substation number
IERR = 2
substation not found
IERR = 3
substation name has been used
IERR = 4
substation table is full
IERR = 5
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - Latitude/longitude
out of range - Substation grounding dc re-
sistance is less than 0.0 - Substation name is
more than STATIONNAMLEN characters

---

## STATION_FACTS_BUS_TERM_CHNG

**Python syntax**: `ierr = station_facts_bus_term_chng(name, ibus, inode)`

Use this API to change the station FACTS device node terminal data connection in the working case.
This api is defined using the sending or terminal bus number and specifying the desired node number to
connect to at that end.
This API routine was first introduced in release 35.5.
Batch command syntax:
BAT_STATION_FACTS_BUS_TERM_CHNG  NAME IBUS INODE
Python command syntax:
ierr = station_facts_bus_term_chng(name, ibus, inode)
Fortran command syntax:
CALL STATION_FACTS_BUS_TERM_CHNG(NAME, IBUS, INODE, IERR)
Where:
character*12 NAME
quoted name of the FACTS device whose node terminal connection
data is being changed (input; no default allowed).
Integer IBUS
bus number of desired FACTS device sending or terminal end being
modified (input; no default allowed).
Integer INODE
node number to which the FACTS device sending or terminal end is
to be attached. Node must correspond to IBUS (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
FACTS device not found
IERR = 2
bus is not part of a substation
IERR = 3
node does not exist
IERR = 4
Invalid node number
IERR = 5
Node-breaker terminal connection table is full
IERR = 6
prerequisite requirements for API are not met
IERR = 7
bus not found
IERR = 8
bus not associated with FACTS device

---

## STATION_FACTS_TERM_CHNG

**Python syntax**: `ierr = station_facts_term_chng(name, intgar)`

This API changes the FACTS device sending and terminal end node terminal connections.
A new API, station_facts_bus_term_chng, has been introduced at 35.5 in which the node terminal connec-
tion at one end is changed by specifying the bus and desired node.
This API routine was first introduced in release 34.3.0.
Batch command syntax:
BAT_STATION_FACTS_TERM_CHNG  NAME INTGAR(1) INTGAR(2)
Python command syntax:
ierr = station_facts_term_chng(name, intgar)
Fortran command syntax:
CALL ST_NFACTS(NAME, INTGAR, IERR)
Where:
character*12 NAME
quoted name of the FACTS device for which node terminal data for
the sending and terminal end is to be changed (input; no default al-
lowed).
Integer INTGAR (2)
array of elements specifying (input).
INTGAR(1)
node number to which the FACTS device
sending end is attached
INTGAR(2)
node number to which the FACTS device ter-
minal end is attached
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
FACTS device not found
IERR = 2
bus associated with node does not belong to
substation
IERR = 3
node does not exist
IERR = 4
Invalid node number
IERR = 5
Node-breaker terminal connection table is full
IERR = 6
prerequisite requirements for API are not met

---

## STATION_INDMACHINE_TERM_CHNG

**Python syntax**: `ierr = station_indmachine_term_chng(ibus, cktarg, intgar)`

Use this API to change a substation induction machine node terminal connection in the working case.
This API routine was first introduced in release 34.3.0.
Batch command syntax:
BAT_STATION_INDMACHINE_TERM_CHNG  IBUS CKTARG INTGAR
Python command syntax:
ierr = station_indmachine_term_chng(ibus, cktarg, intgar)
Fortran command syntax:
CALL ST_NINDMAC(IBUS, CKTARG, INTGAR, IERR)
Where:
Integer IBUS
from bus number (input).
Character*2 CKTARG
induction machine identifier (input).
Integer INTGAR
node terminal number (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
induction machine identifier is more than two
characters
IERR = 3
induction machine not found
IERR = 4
bus does not belong to a substation
IERR = 5
node does not exist in substation
IERR = 6
invalid node number
IERR = 7
node-breaker terminal connection table is full
IERR = 8
error when moving induction machine termi-
nal connection
IERR = 9
prerequisite requirements for API are not met

---

## STATION_LOAD_TERM_CHNG

**Python syntax**: `ierr = station_load_term_chng(ibus, cktarg, intgar)`

Use this API to access existing station load terminal data in the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_LOAD_TERM_CHNG  IBUS CKTARG INTGAR
Python command syntax:
ierr = station_load_term_chng(ibus, cktarg, intgar)
Fortran command syntax:
CALL ST_NLOAD(IBUS, CKTARG, INTGAR, IERR)
Where:
Integer IBUS
from bus number (input).
Character*2 CKTARG
load identifier (input).
Integer INTGAR
node terminal number (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
load identifier is more than two characters
IERR = 3
load is not found
IERR = 4
bus does not belong to a substation
IERR = 5
node does not exist in substation
IERR = 6
invalid node number
IERR = 7
node-breaker terminal connection table is full
IERR = 8
error when moving load terminal connection
IERR = 9
prerequisite requirements for API are not met

---

## STATION_MACHINE_TERM_CHNG

**Python syntax**: `ierr = station_machine_term_chng(ibus, cktarg, intgar)`

Use this API to change a substation machine terminal connection in the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_MACHINE_TERM_CHNG  IBUS CKTARG INTGAR
Python command syntax:
ierr = station_machine_term_chng(ibus, cktarg, intgar)
Fortran command syntax:
CALL ST_NMACHINE(IBUS, CKTARG, INTGAR, IERR)
Where:
Integer IBUS
from bus number (input).
Character*2 CKTARG
machine identifier (input).
Integer INTGAR
node terminal number (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
machine identifier is more than two charac-
ters
IERR = 3
machine not found
IERR = 4
bus does not belong to a substation
IERR = 5
node does not exist in substation
IERR = 6
Invalid node number
IERR = 7
node-breaker terminal connection table is full
IERR = 8
error when moving machine terminal connec-
tion
IERR = 9
prerequisite requirements for API are not met

---

## STATION_MTDC_BUS_TERM_CHNG

**Python syntax**: `ierr = station_mtdc_bus_term_chng(name, ibus, inode)`

Use this API to change the station multi-terminal converter node terminal connection in the working case.
This api is defined using the converter bus number and desired node number to connect to at that end.
This API routine was first introduced in release 35.5.
Batch command syntax:
BAT_STATION_MTDC_BUS_TERM_CHNG  NAME IBUS INODE
Python command syntax:
ierr = station_mtdc_bus_term_chng(name, ibus, inode)
Fortran command syntax:
CALL STATION_MTDC_BUS_TERM_CHNG(NAME, IBUS, INODE, IERR)
Where:
character*12 NAME
quoted name of the multi-terminal dc line whose node terminal con-
nection data is being changed (input; no default allowed).
Integer IBUS
bus number of desired converter end being modified (input; no de-
fault allowed).
Integer INODE
node number to which the converter end is to be attached. Node
must correspond to IBUS. (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
multi-terminal dc line not found
IERR = 2
bus is not part of a substation
IERR = 3
node does not exist
IERR = 4
Invalid node number
IERR = 5
node-breaker terminal connection table is full
IERR = 6
bus not found
IERR = 7
bus is not a converter bus of this multi-term
dc line
IERR = 8
prerequisite requirements for API are not met

---

## STATION_MTDC_TERM_CHNG

**Python syntax**: `ierr = station_mtdc_term_chng(name, intgar)`

This API changes both node terminal connections of an existing multi-terminal converter in the working
case.
A new API, station_mtdc_bus_term_chng, has been introduced at 35.5 in which the node terminal connec-
tion at one end is changed by specifying the converter bus number and desired node.
This API routine was first introduced in release 34.3.0.
Batch command syntax:
BAT_STATION_MTDC_TERM_CHNG  NAME INTGAR(1) INTGAR(2)
Python command syntax:
ierr = station_mtdc_term_chng(name, intgar)
Fortran command syntax:
CALL ST_NMTDC(NAME, INTGAR, IERR)
Where:
character*12 NAME
quoted name of the multi-terminal dc line for which node terminal
data is to be specified for one of the ac converter buses (input; no de-
fault allowed).
Integer INTGAR (2)
array of elements specifying (input).
INTGAR(1)
converter bus to which the node is attached
INTGAR(2)
node number to which the converter end is
attached
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
multi-terminal dc line not found
IERR = 2
bus does not belong to substation
IERR = 3
node does not exist
IERR = 4
Invalid node number
IERR = 5
node-breaker terminal connection table is full
IERR = 6
bus not found
IERR = 7
bus is not a converter bus of this multi-term
dc line
IERR = 8
prerequisite requirements for API are not met

---

## STATION_NODE_CHNG

**Python syntax**: `ierr = station_node_chng(station, node, intgar, namear)`

Use this API to modify the data of an existing substation node in the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_NODE_CHNG  STATION NODE INTGAR(1) INTGAR(2) NAMEAR
Python command syntax:
ierr = station_node_chng(station, node, intgar, namear)
Fortran command syntax:
CALL NODE_CHNG(STATION, NODE, INTGAR, NAMEAR, IERR)
Where:
Integer STATION
substation number (input; no default allowed).
Integer NODE
node number (input; no default allowed).
Integer INTGAR (2)
array of 2 elements specifying array of two integer values(input).
INTGAR(1)
bus number to which the node is connected
INTGAR(2)
node status
INTGAR(2) = 0
out-of-service
INTGAR(2) = 1
in-service
Character*40 NAMEAR
node name (input; blank by default).
Integer IERR
error code (output).
IERR = -1
data error, warning and information mes-
sages
IERR = 0
no errors
IERR = 1
invalid substation number
IERR = 2
substation not found
IERR = 3
invalid node number
IERR = 4
node not found
IERR = 5
no bus associated with this node
IERR = 6
node number already in use
IERR = 7
prerequisite requirements for API are not met

---

## STATION_NODE_DATA

**Python syntax**: `ierr = station_node_data(station, node, intgar, namear)`

Use this API to modify the data of an existing substation node in the working case, or to add a new substa-
tion node to the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_NODE_DATA  STATION NODE INTGAR(1) INTGAR(2) NAMEAR
Python command syntax:
ierr = station_node_data(station, node, intgar, namear)
Fortran command syntax:
CALL NODE_API(STATION, NODE, INTGAR, NAMEAR, IERR)
Where:
Integer STATION
substation number (input; no default allowed).
Integer NODE
node number (input; no default allowed).
Integer INTGAR (2)
array of 2 elements specifying Array of two integer values(input).
INTGAR(1)
bus number to which the node is connected
INTGAR(2)
node status
INTGAR(2) = 0
out-of-service
INTGAR(2) = 1
in-service
Character*40 NAMEAR
Node name (input; blank by default).
Integer IERR
error code (output).
IERR = -1
data error, warning and information mes-
sages
IERR = 0
no errors
IERR = 1
invalid substation number
IERR = 2
substation not found
IERR = 3
invalid node number
IERR = 4
node not found
IERR = 5
no bus associated with this node
IERR = 6
node number already in use
IERR = 7
node table is full
IERR = 8
node-breaker terminal connection table is full
IERR = 9
prerequisite requirements for API are not met

---

## STATION_NODE_NUMBER

**Python syntax**: `ierr = station_node_number(station, node, newnode)`

Use this API to change a node number in an existing substation.
This API routine was first introduced in release 34.0.1.
Batch command syntax:
BAT_STATION_NODE_NUMBER  STATION NODE NEWNODE
Python command syntax:
ierr = station_node_number(station, node, newnode)
Fortran command syntax:
CALL NODE_NUMBER(STATION, NODE, NEWNODE, IERR)
Where:
Integer STATION
substation number (input; no default allowed).
Integer NODE
number of the node to be changed (input; no default allowed).
Integer NEWNODE
new number to be assigned to the node (input; no default allowed).
Integer IERR
error code (output).
IERR = 1
invalid substation number.
IERR = 2
substation not found.
IERR = 3
invalid node number.
IERR = 4
node not found.
IERR = 5
invalid new node number.
IERR = 6
node number is already assigned to another
node in the substation.
IERR = 7
prerequisite requirements for API are not met

---

## STATION_NODE_PURG

**Python syntax**: `ierr = station_node_purg(station, node)`

Use this API to delete a node in an existing substation.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_NODE_PURG  STATION NODE
Python command syntax:
ierr = station_node_purg(station, node)
Fortran command syntax:
CALL PURG_NODE(STATION, NODE, IERR)
Where:
Integer STATION
substation number (input; no default allowed).
Integer NODE
node number (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
working case is empty
IERR = 2
invalid substation number
IERR = 3
substation not found
IERR = 4
invalid node number
IERR = 5
node not found
IERR = 6
prerequisite requirements for API are not met

---

## STATION_NUMBER

**Python syntax**: `ierr = station_number(station, newstation)`

Use this API to change a substation number for an existing substation.
This API routine was first introduced in release 34.0.1.
Batch command syntax:
BAT_STATION_NUMBER  STATION NEWSTATION
Python command syntax:
ierr = station_number(station, newstation)
Fortran command syntax:
CALL STATION_NUMBER(STATION, NEWSTATION, IERR)
Where:
Integer STATION
substation number (input).
Integer NEWSTATION
new substation number (input).
Integer IERR
error code (output).
IERR = 1
invalid substation number.
IERR = 2
substation not found.
IERR = 3
invalid new substation number.
IERR = 4
substation number is already assigned to an-
other substation.
IERR = 5
prerequisite requirements for API are not met

---

## STATION_PURG

**Python syntax**: `ierr = station_purg(station)`

Use this API to delete a substation and all node-breaker components within that substation from the work-
ing case. All network elements will remain in the working case and any bus sections will be merged back
into the original bus.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_PURG  STATION
Python command syntax:
ierr = station_purg(station)
Fortran command syntax:
CALL PURG_STATION(STATION, IERR)
Where:
Integer STATION
substation number (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
invalid substation number
IERR = 2
substation not found
IERR = 3
unable to move all connections back to origi-
nal network bus
IERR = 4
prerequisite requirements for API are not met

---

## STATION_SHUNT_TERM_CHNG

**Python syntax**: `ierr = station_shunt_term_chng(bus, cktarg, intgar)`

Use this API to change a substation fixed shunt terminal connection in the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_SHUNT_TERM_CHNG  BUS CKTARG INTGAR
Python command syntax:
ierr = station_shunt_term_chng(bus, cktarg, intgar)
Fortran command syntax:
CALL ST_NSHUNT(BUS, CKTARG, INTGAR, IERR)
Where:
Integer BUS
from bus number (input).
Character*2 CKTARG
fixed bus shunt identifier (input).
Integer INTGAR
node terminal number (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
fixed shunt identifier is more than two char-
acters
IERR = 3
fixed shunt is not found
IERR = 4
bus does not have substation model
IERR = 5
node does not exist in substation
IERR = 6
invalid node number
IERR = 7
node-breaker terminal connection table is full
IERR = 8
error when moving fixed shunt terminal con-
nection
IERR = 9
prerequisite requirements for API are not met

---

## STATION_SWD_CHNG

**Python syntax**: `ierr = station_swd_chng(station, inode, jnode, cktarg, intgar, realar,`

This API routine is obsolete. It has been replaced by the API routine  station_swd_chng_2 .
Use this API to modify the data of an existing station switching device in the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_SWD_CHNG STATION INODE JNODE CKTARG INTGAR(1)..INTGAR(3)
REALAR(1)..REALAR(4) NAMEAR
Python command syntax:
ierr = station_swd_chng(station, inode, jnode, cktarg, intgar, realar,
namear)
Fortran command syntax:
CALL STATION_SWD_CHNG(STATION, INODE, JNODE, CKTARG, INTGAR, REALAR,
NAMEAR, IERR)
Where:
Integer STATION
substation number (input).
Integer INODE
from node number (input).
Integer JNODE
to node number (input).
Character*2 CKTARG
circuit identifier (input).
Integer INTGAR (3)
array of 3 elements specifying (input).
INTGAR(1)
device status
INTGAR(2)
device normal status
INTGAR(3)
device type
Real REALAR (4)
array of 4 elements specifying (input).
REALAR(1)
device reactance
REALAR(2)
RateA rating
REALAR(3)
RateB rating
REALAR(4)
RateC rating
Character*40 NAMEAR
substation switching device name (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
substation is not found
IERR = 2
node is not found
IERR = 3
circuit identifier is more than two characters
IERR = 4
switching device from node to itself
IERR = 5
circuit identifier is invalid
IERR = 6
switching device is not found
IERR = 7
cannot place substation switching device be-
tween nodes residing in different substations
IERR = 8
cannot place substation switching device be-
tween nodes belonging to two different bus-
es in the same substation
IERR = 9
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - switching device re-
actance is 0.0. - switching device rating is less
than 0.0. - invalid status. - switching device
name truncated to 40 characters. - switch-
ing device name contains invalid characters.
- switching device name already assigned to
another switching device in substation.

---

## STATION_SWD_CHNG_2

**Python syntax**: `ierr = station_swd_chng_2(station, inode, jnode, cktarg, intgar, realar,`

Use this API to modify the data of an existing station switching device in the working case.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STATION_SWD_CHNG_2  STATION INODE JNODE CKTARG INTGAR(1)..INTGAR(3)
REALAR(1) RSETNAM NAMEAR
Python command syntax:
ierr = station_swd_chng_2(station, inode, jnode, cktarg, intgar, realar,
rsetnam, namear)
Fortran command syntax:
CALL STATION_SWD_CHNG_2(STATION, INODE, JNODE, CKTARG, INTGAR, REALAR,
RSETNAM, NAMEAR, IERR)
Where:
Integer STATION
substation number (input).
Integer INODE
from node number (input).
Integer JNODE
to node number (input).
Character*2 CKTARG
circuit identifier (input).
Integer INTGAR (3)
array of 3 elements specifying (input).
INTGAR(1)
device status (alias is stat)
INTGAR(2)
device normal status (alias is nstat)
INTGAR(3)
device type (alias is type)
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
device reactance (alias is xpu) (0.0001 by de-
fault)
Character*40 RSETNAM
switching device rating set name (input).
Character*40 NAMEAR
substation switching device name (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
substation is not found
IERR = 2
node is not found
IERR = 3
circuit identifier is more than two characters
IERR = 4
switching device from node to itself
IERR = 5
circuit identifier is invalid
IERR = 6
switching device is not found
IERR = 7
cannot place substation switching device be-
tween nodes residing in different substations
IERR = 8
cannot place substation switching device be-
tween nodes belonging to two different bus-
es in the same substation
IERR = 9
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - switching device re-
actance is 0.0. - switching device rating is less
than 0.0. - invalid status. - switching device
name truncated to 40 characters. - switch-
ing device name contains invalid characters.
- switching device name already assigned to
another switching device in substation. - rat-
ing set name has too many characters. - rat-
ing set name is set to blank. - rating set name
is not in the SWD rating table.

---

## STATION_SWD_DATA

**Python syntax**: `ierr = station_swd_data(station, inode, jnode, cktarg, intgar, realar,`

This API routine is obsolete. It has been replaced by the API routine  station_swd_data_2 .
Use this API to modify the data of an existing substation switching device in the working case, or to add a
new substation switching device to the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_SWD_DATA STATION INODE JNODE CKTARG INTGAR(1)..INTGAR(3)
REALAR(1)..REALAR(4) NAMEAR
Python command syntax:
ierr = station_swd_data(station, inode, jnode, cktarg, intgar, realar,
namear)
Fortran command syntax:
CALL STATION_SWD_DATA(STATION, INODE, JNODE, CKTARG, INTGAR, REALAR,
NAMEAR, IERR)
Where:
Integer STATION
substation number (input).
Integer INODE
from node number (input).
Integer JNODE
to node number (input).
Character*2 CKTARG
circuit identifier (input).
Integer INTGAR (3)
array of 3 elements specifying (input).
INTGAR(1)
device status
INTGAR(2)
device normal status
INTGAR(3)
device type
Real REALAR (4)
array of 4 elements specifying (input).
REALAR(1)
device reactance
REALAR(2)
RateA rating
REALAR(3)
RateB rating
REALAR(4)
RateC rating
Character*40 NAMEAR
substation switching device name (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
substation is not found
IERR = 2
node is not found
IERR = 3
circuit identifier is more than two characters
IERR = 4
switching device from node to itself
IERR = 5
circuit identifier is invalid
IERR = 6
switching device already exists
IERR = 7
cannot place substation switching device be-
tween nodes residing in different substations
IERR = 8
cannot place substation switching device be-
tween nodes belonging to two different bus-
es in the same substation
IERR = 9
station switching device table is full
IERR = 10
system switching device table is full
IERR = 11
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - switching device re-
actance is 0.0. - switching device rating is less
than 0.0. - invalid status. - switching device
name truncated to 40 characters. - switch-
ing device name contains invalid characters.
- switching device name already assigned to
another switching device in substation.

---

## STATION_SWD_DATA_2

**Python syntax**: `ierr = station_swd_data_2(station, inode, jnode, cktarg, intgar, realar,`

Use this API to modify the data of an existing substation switching device in the working case, or to add a
new substation switching device to the working case.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_STATION_SWD_DATA_2 STATION INODE JNODE CKTARG INTGAR(1)..INTGAR(3)
REALAR(1) RSETNAM NAMEAR
Python command syntax:
ierr = station_swd_data_2(station, inode, jnode, cktarg, intgar, realar,
rsetnam, namear)
Fortran command syntax:
CALL STATION_SWD_DATA_2(STATION, INODE, JNODE, CKTARG, INTGAR, REALAR,
RSETNAM, NAMEAR, IERR)
Where:
Integer STATION
substation number (input).
Integer INODE
from node number (input).
Integer JNODE
to node number (input).
Character*2 CKTARG
circuit identifier (input).
Integer INTGAR (3)
array of 3 elements specifying (input).
INTGAR(1)
device status (alias is stat)
INTGAR(2)
device normal status (alias is nstat)
INTGAR(3)
device type (alias is type)
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
device reactance (alias is xpu) (0.0001 by de-
fault)
Character*40 RSETNAM
switching device rating set name (input).
Character*40 NAMEAR
substation switching device name (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
substation is not found
IERR = 2
node is not found
IERR = 3
circuit identifier is more than two characters
IERR = 4
switching device from node to itself
IERR = 5
circuit identifier is invalid
IERR = 6
switching device already exists
IERR = 7
cannot place substation switching device be-
tween nodes residing in different substations
IERR = 8
cannot place substation switching device be-
tween nodes belonging to two different bus-
es in the same substation
IERR = 9
station switching device table is full
IERR = 10
system switching device table is full
IERR = 11
prerequisite requirements for API are not met
IERR = -1
data error, warning and information mes-
sages; one or more of: - switching device re-
actance is 0.0. - switching device rating is less
than 0.0. - invalid status. - switching device
name truncated to 40 characters. - switch-
ing device name contains invalid characters.
- switching device name already assigned to
another switching device in substation. - rat-
ing set name has too many characters. - rat-
ing set name is set to blank. - rating set name
is not in the SWD rating table.

---

## STATION_SWD_MBID

**Python syntax**: `ierr = station_swd_mbid(station, inode, jnode, cktarg, cktnew)`

Use this API to modify the circuit identifier of an existing station switching device in the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_SWD_MBID  STATION INODE JNODE CKTARG CKTNEW
Python command syntax:
ierr = station_swd_mbid(station, inode, jnode, cktarg, cktnew)
Fortran command syntax:
CALL STATION_MSWDID(STATION, INODE, JNODE, CKTARG, CKTNEW, IERR)
Where:
Integer STATION
substation number (input).
Integer INODE
from node number (input).
Integer JNODE
to node number (input).
Character*2 CKTARG
circuit identifier (input).
Character*2 CKTNEW
new circuit identifier (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
substation is not found
IERR = 2
node is not found
IERR = 3
circuit identifier is more than two characters
IERR = 4
switching device from node to itself
IERR = 5
circuit identifier is invalid
IERR = 6
switching device is not found
IERR = 7
circuit identifier connecting these nodes al-
ready exists
IERR = 8
prerequisite requirements for API are not met

---

## STATION_SWD_MOVE

**Python syntax**: `ierr = station_swd_move(station, inode, jnode, cktarg, knode, cktnew)`

Use this API to move the "to" node of an existing substation switching device in the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_SWD_MOVE  STATION INODE JNODE CKTARG KNODE CKTNEW
Python command syntax:
ierr = station_swd_move(station, inode, jnode, cktarg, knode, cktnew)
Fortran command syntax:
CALL MOVE_STATION_SWD(STATION, INODE, JNODE, CKTARG, KNODE, CKTNEW, IERR)
Where:
Integer STATION
substation number (input).
Integer INODE
from node number (input).
Integer JNODE
to node number (input).
Character*2 CKTARG
circuit identifier (input).
Integer KNODE
new to node number (input).
Character*2 CKTNEW
new circuit identifier (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
substation is not found
IERR = 2
node not found in substation
IERR = 3
switching device not found in substation
IERR = 4
switching device from node to itself
IERR = 5
cannot place substation switching device be-
tween nodes belonging to two different bus-
es in the same substation
IERR = 6
switching device already exists
IERR = 7
prerequisite requirements for API are not met

---

## STATION_SWD_PURG

**Python syntax**: `ierr = station_swd_purg(station, inode, jnode, cktarg)`

Use this API to delete an existing substation switching device in the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_SWD_PURG  STATION INODE JNODE CKTARG
Python command syntax:
ierr = station_swd_purg(station, inode, jnode, cktarg)
Fortran command syntax:
CALL PURG_STATION_SWD(STATION, INODE, JNODE, CKTARG, IERR)
Where:
Integer STATION
substation number (input).
Integer INODE
from node number (input).
Integer JNODE
to node number (input).
Character*2 CKTARG
circuit identifier (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
working case is empty
IERR = 2
invalid substation number
IERR = 3
substation is not found
IERR = 4
invalid node number
IERR = 5
node number is not found in substation
IERR = 6
switching device is not found
IERR = 7
prerequisite requirements for API are not met

---

## STATION_SWS_SHUNT_TERM_CHNG

**Python syntax**: `ierr = station_sws_shunt_term_chng(bus, intgar)`

This API routine is obsolete. It has been replaced by the API routine  station_sws_shunt_term_chng_2 .
Use this API to change a substation switched shunt node terminal connection in the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_SWS_SHUNT_TERM_CHNG  BUS INTGAR
Python command syntax:
ierr = station_sws_shunt_term_chng(bus, intgar)
Fortran command syntax:
CALL ST_NSWSHUNT(BUS, INTGAR, IERR)
Where:
Integer BUS
(input).
Integer INTGAR
(input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
switched shunt does not exist
IERR = 3
bus does not belong to a substation
IERR = 4
node not found in substation
IERR = 5
invalid node number
IERR = 6
error when moving switched shunt terminal
connection
IERR = 7
prerequisite requirements for API are not met

---

## STATION_SWS_SHUNT_TERM_CHNG_2

**Python syntax**: `ierr = station_sws_shunt_term_chng_2(bus, id, intgar)`

Use this API to change a substation switched shunt node terminal connection in the working case.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_STATION_SWS_SHUNT_TERM_CHNG_2  BUS ID INTGAR
Python command syntax:
ierr = station_sws_shunt_term_chng_2(bus, id, intgar)
Fortran command syntax:
CALL ST_NSWSHUNT_2(BUS, ID, INTGAR, IERR)
Where:
Integer BUS
Number of the bus to which the switched shunt is connected (input).
character*2 ID
switched shunt identifier (input).
Integer INTGAR
Terminal node number (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus not found
IERR = 2
switched shunt identifier is more than two
characters
IERR = 3
switched shunt not found
IERR = 4
bus does not belong to a substation
IERR = 5
node not found in substation
IERR = 6
invalid node number
IERR = 7
node-breaker terminal connection table is full
IERR = 8
error when moving switched shunt terminal
connection
IERR = 9
prerequisite requirements for API are not met

---

## STATION_THREE_WND_TERM_CHNG

**Python syntax**: `ierr = station_three_wnd_term_chng(ibus, jbus, kbus, cktarg, intgar)`

Use this API to access existing substation three-winding transformer terminal data in the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_THREE_WND_TERM_CHNG  IBUS JBUS KBUS CKTARG
INTGAR(1)..INTGAR(3)
Python command syntax:
ierr = station_three_wnd_term_chng(ibus, jbus, kbus, cktarg, intgar)
Fortran command syntax:
CALL ST_NTHREE_WINDING(IBUS, JBUS, KBUS, CKTARG, INTGAR, IERR)
Where:
Integer IBUS
from bus number (input).
Integer JBUS
to bus number (input).
Integer KBUS
to bus number (input).
Character*2 CKTARG
circuit identifier (input).
Integer INTGAR (3)
array of 3 elements specifying (input).
INTGAR(1)
from node number
INTGAR(2)
to node number
INTGAR(3)
to node number
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
bus does not belong to a substation
IERR = 3
node does not exist
IERR = 4
node number is invalid
IERR = 5
circuit identifier is more than two characters
IERR = 6
circuit identifier may not start with &
IERR = 7
circuit does not exist
IERR = 8
error when moving winding terminal connec-
tion
IERR = 9
node-breaker terminal connection table is full
IERR = 10
prerequisite requirements for API are not met

---

## STATION_THREE_WND_TERM_MOVE

**Python syntax**: `ierr = station_three_wnd_term_move(ibus, jbus, kbus, cktarg, dsnode)`

Use this API to move one terminal node connection of a three-winding transformer in the working case.
The third bus argument (KBUS) is the bus at which the node connection will be moved to the node desig-
nated in the DSNODE argument. IBUS and JBUS are the other two three winding transformer bus connec-
tions.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_STATION_THREE_WND_TERM_MOVE  IBUS JBUS KBUS CKTARG DSNODE
Python command syntax:
ierr = station_three_wnd_term_move(ibus, jbus, kbus, cktarg, dsnode)
Fortran command syntax:
CALL MOVE3WTERMINAL(IBUS, JBUS, KBUS, CKTARG, DSNODE, IERR)
Where:
Integer IBUS
from bus number (input).
Integer JBUS
to bus number (input).
Integer KBUS
third bus number. This is the bus for which the node connection will
be moved to the node designated in DSNODE. (input).
Character*2 CKTARG
circuit identifier (input).
Integer DSNODE
new terminal node number (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
bus does not exist
IERR = 2
bus does not belong to a substation
IERR = 3
node does not exist
IERR = 4
invalid node number
IERR = 5
circuit identifier is more than two characters
IERR = 6
circuit identifier may not start with &
IERR = 7
circuit does not exist
IERR = 8
error when moving winding terminal connec-
tion
IERR = 9
node-breaker terminal connection table is full
IERR = 10
prerequisite requirements for API are not met

---

## STATION_VSCDC_BUS_TERM_CHNG

**Python syntax**: `ierr = station_vscdc_bus_term_chng(name, ibus, inode)`

Use this API to change the vsc dc converter node terminal connection in the working case.
This api is defined using the converter end bus number and desired node number to connect to at that
end.
This API routine was first introduced in release 35.5.
Batch command syntax:
BAT_STATION_VSCDC_BUS_TERM_CHNG  NAME IBUS INODE
Python command syntax:
ierr = station_vscdc_bus_term_chng(name, ibus, inode)
Fortran command syntax:
CALL STATION_VSCDC_BUS_TERM_CHNG(NAME, IBUS, INODE, IERR)
Where:
character*12 NAME
quoted name of the vsc dc line whose node terminal data is being
changed (input; no default allowed).
Integer IBUS
bus number of desired converter end being modified (input; no de-
fault allowed).
Integer INODE
node number to which the converter end is to be attached. Node
must correspond to IBUS. (input).
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
VSC DC line not found
IERR = 2
bus is not part of a substation
IERR = 3
node not found in substation
IERR = 4
Invalid node number
IERR = 5
node-breaker terminal connection table is full
IERR = 6
prerequisite requirements for API are not met
IERR = 7
bus not found
IERR = 8
bus not a converter bus of vsc dc line

---

## STATION_VSCDC_CONV_TERM_CHNG

**Python syntax**: `ierr = station_vscdc_conv_term_chng(name, intgar)`

This API changes both node terminal connections of an existing vsc dc converter in the working case.
A new API station_vscdc_bus_term_chng has been introduced at 35.5 in which the node terminal connec-
tion at one end is changed by specifying the converter bus number and desired node connection.
This API routine was first introduced in release 34.3.0.
Batch command syntax:
BAT_STATION_VSCDC_CONV_TERM_CHNG  NAME INTGAR(1) INTGAR(2)
Python command syntax:
ierr = station_vscdc_conv_term_chng(name, intgar)
Fortran command syntax:
CALL ST_NVSCDC(NAME, INTGAR, IERR)
Where:
character*12 NAME
quoted name of the vsc dc line for which node terminal data for one
or both of its converters is to be specified (input; no default allowed).
Integer INTGAR (2)
array of elements specifying (input).
INTGAR(1)
node number to which the first converter
end is attached
INTGAR(2)
node number to which the second converter
end is attached
Integer IERR
error code (output).
IERR = 0
No error
IERR > 0
fatal error occurred
IERR = 1
vsc dc line not found
IERR = 2
bus associated with node is not part of a sub-
station
IERR = 3
node does not exist
IERR = 4
Invalid node number
IERR = 5
node-breaker terminal connection table is full
IERR = 6
prerequisite requirements for API are not met

---

## SYSTEM_SWD_CHNG

**Python syntax**: `ierr = system_swd_chng(ibus, jbus, cktarg, intgar, rbrxar, realar, namear)`

This API routine is obsolete. It has been replaced by the API routine  system_swd_chng_2 .
Use this API to modify the data of an existing system switching device in the working case, or to add a new
system switching device to the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SYSTEM_SWD_CHNG IBUS JBUS CKTARG INTGAR(1)..INTGAR(4) RBRXAR
REALAR(1)..REALAR(12) NAMEAR
Python command syntax:
ierr = system_swd_chng(ibus, jbus, cktarg, intgar, rbrxar, realar, namear)
Fortran command syntax:
CALL SYSTEM_SWD_CHNG(IBUS, JBUS, CKTARG, INTGAR, RBRXAR, REALAR, NAMEAR,
IERR)
Where:
Integer IBUS
from bus number (input).
Integer JBUS
to bus number (input).
Character*2 CKTARG
circuit identifier (input).
Integer INTGAR (4)
array of 4 elements specifying (input).
INTGAR(1)
device status
INTGAR(2)
device normal status
INTGAR(3)
metered end bus number
INTGAR(4)
device type
Real RBRXAR
nominal branch reactance (input).
Real REALAR (12)
array of 12 elements specifying (input).
REALAR(1)
rating set 1 rating
REALAR(2)
rating set 2 rating
REALAR(3)
rating set 3 rating
REALAR(4)
rating set 4 rating
REALAR(5)
rating set 5 rating
REALAR(6)
rating set 6 rating
REALAR(7)
rating set 7 rating
REALAR(8)
rating set 8 rating
REALAR(9)
rating set 9 rating
REALAR(10)
rating set 10 rating
REALAR(11)
rating set 11 rating
REALAR(12)
rating set 12 rating
Character*40 NAMEAR
switching device name (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus is not found
IERR = 2
circuit identifier is more than two characters
IERR = 3
branch exists but it is a two-winding trans-
former
IERR = 4
branch exists but it is a regular, non-trans-
former barhcn
IERR = 5
switching device from bus to itself
IERR = 6
blank circuit identifier is invalid
IERR = 7
circuit identifier may not start with &
IERR = 8
branch table is full
IERR = 9
branch ownership table is full
IERR = 10
switching device table is full
IERR = 11
prerequisite requirements for API are not met
IERR = 12
zero impedance line table is full
IERR = 13
branch not found
IERR = 14
node-breaker terminal connection table is full
IERR = -1
data error, warning and information mes-
sages; one or more of: - switching device re-
actance is 0.0 or greater than zero impedance
line threshold. - invalid metered end bus. - in-
valid switching device status. - system switch-
ing device name has too many characters -
system switching device rate is negative - ze-
ro impedance line table is full - multi-section
line grouping deleted - name is already as-
signed to a branch - name contains invalid
characters

---

## SYSTEM_SWD_CHNG_2

**Python syntax**: `ierr = system_swd_chng_2(ibus, jbus, cktarg, intgar, realar, rsetnam,`

Use this API to modify the data of an existing system switching device in the working case, or to add a new
system switching device to the working case.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_SYSTEM_SWD_CHNG_2  IBUS JBUS CKTARG INTGAR(1)..INTGAR(4) REALAR(1)
RSETNAM NAMEAR
Python command syntax:
ierr = system_swd_chng_2(ibus, jbus, cktarg, intgar, realar, rsetnam,
namear)
Fortran command syntax:
CALL SYSTEM_SWD_CHNG_2(IBUS, JBUS, CKTARG, INTGAR, REALAR, RSETNAM,
NAMEAR, IERR)
Where:
Integer IBUS
from bus number (input).
Integer JBUS
to bus number (input).
Character*2 CKTARG
circuit identifier (input).
Integer INTGAR (4)
array of 4 elements specifying (input).
INTGAR(1)
device status (alias is stat)
INTGAR(2)
device normal status (alias is nstat)
INTGAR(3)
metered end bus number (alias is met)
INTGAR(4)
device type (alias is stype)
Real REALAR (1)
array of 1 elements specifying nominal branch reactance(input).
REALAR(1)
device reactance (alias is xpu) (0.0001 by de-
fault)
Character*40 RSETNAM
switching device rating set name (input).
Character*40 NAMEAR
switching device name (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus is not found
IERR = 2
circuit identifier is more than two characters
IERR = 3
branch exists but it is a two-winding trans-
former
IERR = 4
branch exists but it is a regular, non-trans-
former barhcn
IERR = 5
switching device from bus to itself
IERR = 6
blank circuit identifier is invalid
IERR = 7
circuit identifier may not start with &
IERR = 8
branch table is full
IERR = 9
branch ownership table is full
IERR = 10
switching device table is full
IERR = 11
prerequisite requirements for API are not met
IERR = 12
zero impedance line table is full
IERR = 13
branch not found
IERR = 14
node-breaker terminal connection table is full
IERR = -1
data error, warning and information mes-
sages; one or more of: - switching device re-
actance is 0.0 or greater than zero impedance
line threshold. - invalid metered end bus. - in-
valid switching device status. - system switch-
ing device name has too many characters -
system switching device rate is negative - ze-
ro impedance line table is full - multi-section
line grouping deleted - name is already as-
signed to a branch - name contains invalid
characters - rating set name has too many
characters - rating set name is set to blank -
rating set name is not in the SWD rating table

---

## SYSTEM_SWD_DATA

**Python syntax**: `ierr = system_swd_data(ibus, jbus, cktarg, intgar, rbrxar, realar, namear)`

This API routine is obsolete. It has been replaced by the API routine  system_swd_data_2 .
Use this API to add or modify the data of an existing system switching device in the working case, or to add
a new system switching device to the working case.
This API routine was first introduced in release 34.0.0.
Batch command syntax:
BAT_SYSTEM_SWD_DATA IBUS JBUS CKTARG INTGAR(1)..INTGAR(4) RBRXAR
REALAR(1)..REALAR(12) NAMEAR
Python command syntax:
ierr = system_swd_data(ibus, jbus, cktarg, intgar, rbrxar, realar, namear)
Fortran command syntax:
CALL SYSTEM_SWD_DATA(IBUS, JBUS, CKTARG, INTGAR, RBRXAR, REALAR, NAMEAR,
IERR)
Where:
Integer IBUS
from bus number (input).
Integer JBUS
to bus number (input).
Character*2 CKTARG
circuit identifier (input).
Integer INTGAR (4)
array of 4 elements specifying (input).
INTGAR(1)
device status
INTGAR(2)
device normal status
INTGAR(3)
metered end bus number
INTGAR(4)
device type
Real RBRXAR
nominal branch reactance (input).
Real REALAR (12)
array of 12 elements specifying (input).
REALAR(1)
rating set 1 rating
REALAR(2)
rating set 2 rating
REALAR(3)
rating set 3 rating
REALAR(4)
rating set 4 rating
REALAR(5)
rating set 5 rating
REALAR(6)
rating set 6 rating
REALAR(7)
rating set 7 rating
REALAR(8)
rating set 8 rating
REALAR(9)
rating set 9 rating
REALAR(10)
rating set 10 rating
REALAR(11)
rating set 11 rating
REALAR(12)
rating set 12 rating
Character*40 NAMEAR
switching device name (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus is not found
IERR = 2
circuit identifier is more than two characters
IERR = 3
branch exists but it is a two-winding trans-
former
IERR = 4
branch exists but it is a regular, non-trans-
former barhcn
IERR = 5
switching device from bus to itself
IERR = 6
blank circuit identifier is invalid
IERR = 7
circuit identifier may not start with &
IERR = 8
branch table is full
IERR = 9
branch ownership table is full
IERR = 10
switching device table is full
IERR = 11
prerequisite requirements for API are not met
IERR = 12
zero impedance line table is full
IERR = 13
branch already exists
IERR = 14
node-breaker terminal connection table is full
IERR = -1
data error, warning and information mes-
sages; one or more of: - switching device re-
actance is 0.0 or greater than zero impedance
line threshold. - invalid metered end bus. - in-
valid switching device status. - system switch-
ing device name has too many characters -
system switching device rate is negative - ze-
ro impedance line table is full - multi-section
line grouping deleted. - name is already as-
signed to a branch - name contains invalid
characters

---

## SYSTEM_SWD_DATA_2

**Python syntax**: `ierr = system_swd_data_2(ibus, jbus, cktarg, intgar, realar, rsetnam,`

Use this API to add or modify the data of an existing system switching device in the working case, or to add
a new system switching device to the working case.
This API routine was first introduced in release 36.0.0.
Batch command syntax:
BAT_SYSTEM_SWD_DATA_2  IBUS JBUS CKTARG INTGAR(1)..INTGAR(4) REALAR(1)
RSETNAM NAMEAR
Python command syntax:
ierr = system_swd_data_2(ibus, jbus, cktarg, intgar, realar, rsetnam,
namear)
Fortran command syntax:
CALL SYSTEM_SWD_DATA_2(IBUS, JBUS, CKTARG, INTGAR, REALAR, RSETNAM,
NAMEAR, IERR)
Where:
Integer IBUS
from bus number (input).
Integer JBUS
to bus number (input).
Character*2 CKTARG
circuit identifier (input).
Integer INTGAR (4)
array of 4 elements specifying (input).
INTGAR(1)
device status (alias is stat)
INTGAR(2)
device normal status (alias is nstat)
INTGAR(3)
metered end bus number (alias is met)
INTGAR(4)
device type (alias is stype)
Real REALAR (1)
array of 1 elements specifying nominal branch reactance(input).
REALAR(1)
device reactance (alias is xpu) (0.0001 by de-
fault)
Character*40 RSETNAM
switching device rating set name (input).
Character*40 NAMEAR
switching device name (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR > 0
fatal error occurred
IERR = 1
bus is not found
IERR = 2
circuit identifier is more than two characters
IERR = 3
branch exists but it is a two-winding trans-
former
IERR = 4
branch exists but it is a regular, non-trans-
former barhcn
IERR = 5
switching device from bus to itself
IERR = 6
blank circuit identifier is invalid
IERR = 7
circuit identifier may not start with &
IERR = 8
branch table is full
IERR = 9
branch ownership table is full
IERR = 10
switching device table is full
IERR = 11
prerequisite requirements for API are not met
IERR = 12
zero impedance line table is full
IERR = 13
branch already exists
IERR = 14
node-breaker terminal connection table is full
IERR = -1
data error, warning and information mes-
sages; one or more of: - switching device re-
actance is 0.0 or greater than zero impedance
line threshold. - invalid metered end bus. - in-
valid switching device status. - system switch-
ing device name has too many characters. -
system switching device rate is negative. - ze-
ro impedance line table is full. - multi-section
line grouping deleted. - name is already as-
signed to a branch. - name contains invalid
characters. - rating set name has too many
characters. - rating set name is set to blank.
- rating set name is not in the SWD rating ta-
ble.
This section describes the API routines used to add or modify power flow data pertaining to substation data.
For most categories of power flow substation data, there are a pair of API routines for specifying data; one of
these contains "_DATA" as part of the API name, and the other contains "_CHNG" in its API name. The "_DATA"
API routines may be used to add a new network element to the working case, or to modify the data of an
existing network element. The "_CHNG" API routines may be used only to modify the data of an existing
network element; specifying a network element that does not already exist in the working case to one of the
"_CHNG" API routines is treated as a fatal error by the API routine.
Generally, when an API is adding a new element to the working case, data items that are defaulted are set
to the value listed in the data item's description. When an API is modifying the data of an existing element,
defaulted data items are unchanged.
Chapter 3
Optimal Power Flow
This chapter describes the API routines used in PSS®E Optimal Power Flow, or OPF.

---

