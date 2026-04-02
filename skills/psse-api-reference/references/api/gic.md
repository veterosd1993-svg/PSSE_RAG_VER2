# Chapter 6. GIC

Total functions: 55

---

## GIC

**Python syntax**: `ierr = gic(sid, all, apioptns, values, rptoptns, gicdatafil, gicaddfil,`

This API routine is obsolete. It has been replaced by the API routine  gic_2 .
Use this API to calculate Geomagnetically Induced Currents (GIC) in electric power system network as a re-
sult of Geomagnetic Disturbance (GMD).
This API routine was first introduced in release 32.2.0 and 33.3.0.
Batch command syntax:
BAT_GIC  SID ALL APIOPTNS(1)..APIOPTNS(4) VALUES(1)..VALUES(5)
RPTOPTNS(1)..RPTOPTNS(7) GICDATAFIL GICADDFIL GICPURGFIL GICRNWKFIL
Python command syntax:
ierr = gic(sid, all, apioptns, values, rptoptns, gicdatafil, gicaddfil,
gicpurgfil, gicrnwkfil)
Fortran command syntax:
CALL GIC(SID, ALL, APIOPTNS, VALUES, RPTOPTNS, GICDATAFIL, GICADDFIL,
GICPURGFIL, GICRNWKFIL, IERR)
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
Integer APIOPTNS (4)
array of 4 elements specifying Integer Options(input).
APIOPTNS(1)
Electric Field Type (alias is efield_type) (0 by
default)
APIOPTNS(1) = 0
for uniform geoelectric field
APIOPTNS(2)
Units of Electric Field Magnitude (alias is
efield_unit) (0 by default)
APIOPTNS(2) = 0
for volts/km
APIOPTNS(2) = 1
for volts/mile
APIOPTNS(3)
Option to add GIC updates to base case (alias
is addfile_optn) (1 by default)
APIOPTNS(3) = 0
add updates to Saved Case
APIOPTNS(3) = 1
create RDCH raw file of GIC updates
APIOPTNS(4)
Number of levels of inter-tie buses to add to
study subsystem (alias is tielevels) (0 by de-
fault)
APIOPTNS(4) = 0
consider only study subsystem buses, no
buses from inter-ties
APIOPTNS(4) > 0
consider only study subsystem buses, no
buses from inter-ties
Real VALUES (5)
array of 5 elements specifying Real Options(input).
VALUES(1)
electric field magnitude in units de-
fined by charoptns(2), not used when
charoptns(1)=nonuniform (alias is
efield_mag) (0 by default)
VALUES(1) > 0
when charoptns(1)=uniform, no default al-
lowed
VALUES(1) = 0
when charoptns(1)=benchmark, when speci-
fied as 0.0, it will be set to 8.0 V/km (default
benchmark event strength)
VALUES(1) > 0
for charoptns(1)=benchmark, used as speci-
fied
VALUES(2)
electric field direction in degrees, range 0 to
360 degrees (alias is efield_deg) (0 by de-
fault)
VALUES(2) > 0
when charoptns(1)=uniform or benchmark,
not used when charoptns(1)=nonuniform
VALUES(3)
substation grounding dc resistance in ohms
(alias is substation_r) (0.1 by default)
VALUES(3) = 0
Substation is ungrounded
VALUES(3) > 0
Use specified grounding dc resistance
VALUES(4)
transmission line X/R ratio, must be >0, used
to calculate branch DC resistance if R=0.0 in
network data (alias is branch_xbyr) (30 by
default)
VALUES(4) = 0
Use default
VALUES(4) > 0
Use specified
VALUES(5)
transformer winding X/R ratio, must be >0,
used to calculate winding DC resistance
if R=0.0 in network data (alias is trans-
former_xbyr) (30 by default)
VALUES(5) = 0
Use default
VALUES(5) > 0
Use specified
Integer RPTOPTNS (7)
array of 7 elements specifying Report Options(input).
RPTOPTNS(1)
what to report (alias is rptoptn) (-1 by de-
fault)
RPTOPTNS(1) = -1
report all
RPTOPTNS(1) = 0
no report
RPTOPTNS(1) > 0
Report these many maximum values in each
category
RPTOPTNS(2)
report induced branch voltages (alias is rpt-
brn_indv) (0 by default)
RPTOPTNS(2) = 0
No
RPTOPTNS(2) = 1
Yes
RPTOPTNS(3)
report DC bus voltages (alias is rptdc_busv)
(0 by default)
RPTOPTNS(3) = 0
No
RPTOPTNS(3) = 1
Yes
RPTOPTNS(4)
report branch GIC flows (alias is rptbrn_gic)
(0 by default)
RPTOPTNS(4) = 0
No
RPTOPTNS(4) = 1
Yes
RPTOPTNS(5)
report transformer GIC flows (alias is rpt-
trn_gic) (1 by default)
RPTOPTNS(5) = 0
No
RPTOPTNS(5) = 1
Yes
RPTOPTNS(6)
report substation GIC flows (alias is rptstn_g-
ic) (0 by default)
RPTOPTNS(6) = 0
No
RPTOPTNS(6) = 1
Yes
RPTOPTNS(7)
report transformer losses (alias is rpttrn_q) (1
by default)
RPTOPTNS(7) = 0
No
RPTOPTNS(7) = 1
Yes
Character*260 GICDATAFIL
GIC data file name (input). (input; no default allowed).
Character*260 GICADDFIL
GIC updates to Base Case file name (output). (input; blank by de-
fault).
Character*260 GICPURGFIL
RDCH file to remove GIC updates from GIC updated case in working
memory to set it back to Base Case network condition (output). (in-
put; blank by default).
Character*260 GICRNWKFIL
GIC dc resistive network raw file. This represents the dc network used
to calculate GIC flow (output). (input; blank by default).
Integer IERR
error code (output).
IERR = 1
DLL not loaded or entry point not found.

---

## GIC_2

**Python syntax**: `ierr = gic_2(sid, all, intgoptns, realoptns, charoptns, ejetoptns,`

This API routine is obsolete. It has been replaced by the API routine  gic_3 .
Use this API to calculate Geomagnetically Induced Currents (GIC) in electric power system network as a re-
sult of Geomagnetic Disturbance (GMD).
This API routine was first introduced in release 33.6.0.
Batch command syntax:
BAT_GIC_2  SID ALL INTGOPTNS(1)..INTGOPTNS(4) REALOPTNS(1)..REALOPTNS(7)
CHAROPTNS(1)..CHAROPTNS(7) EJETOPTNS(1)..EJETOPTNS(5)
FILEOPTNS(1)..FILEOPTNS(4) RPTOPTNS(1)..RPTOPTNS(7)
Python command syntax:
ierr = gic_2(sid, all, intgoptns, realoptns, charoptns, ejetoptns,
fileoptns, rptoptns)
Fortran command syntax:
CALL GIC_2(SID, ALL, INTGOPTNS, REALOPTNS, CHAROPTNS, EJETOPTNS,
FILEOPTNS, RPTOPTNS, IERR)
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
Integer INTGOPTNS (4)
array of 4 elements specifying Integer Options(input).
INTGOPTNS(1)
Number of levels of inter-tie buses to add to
study subsystem (alias is tielevels) (0 by de-
fault)
INTGOPTNS(1) = 0
consider only study subsystem buses, no
buses from inter-ties
INTGOPTNS(1) > 0
consider only study subsystem buses, no
buses from inter-ties
INTGOPTNS(2)
Year number to scale benchmark event
GMD storm. These scaling factors account in
the influence of geomagnetic latitude and
earth model on the estimated geoelectric
field magnitude and are provided in NERC
TPL-007-1. (alias is study_year) (0 by default)
INTGOPTNS(2) = 0
current year, used in benchmark geoelectric
field calculations only.
INTGOPTNS(2) > 0
specific year
INTGOPTNS(3)
Subsystem sid for local GMD hot spots (alias
is sid_local) (0 by default)
INTGOPTNS(3) = 0
No local GMD hot spots
INTGOPTNS(3) > 0
subsystem number (1 - 11). Buses and
branches in this subsystem will have Efield
due to local GMD hot spots.
INTGOPTNS(4)
Option for Transformer Thermal Analy-
sis (not implemented yet) (alias is ther-
mal_ana_optn) (0 by default)
INTGOPTNS(4) = -1
perform on all transformers
INTGOPTNS(4) = 0
do not perform
INTGOPTNS(4) > 0
perform on these many top transformers or-
dered by effective GIC flow
Real REALOPTNS (7)
array of 7 elements specifying Real Options(input).
REALOPTNS(1)
electric field magnitude in units de-
fined by charoptns(2), not used when
charoptns(1)=nonuniform (alias is
efield_mag) (0 by default)
REALOPTNS(1) > 0
when charoptns(1)=uniform, no default al-
lowed
REALOPTNS(1) = 0
when charoptns(1)=benchmark, when speci-
fied as 0.0, it will be set to 8.0 V/km (default
benchmark event strength)
REALOPTNS(1) > 0
for charoptns(1)=benchmark, used as speci-
fied
REALOPTNS(2)
electric field direction in degrees, range 0 to
360 degrees (alias is efield_deg) (0 by de-
fault)
REALOPTNS(2) > 0
when charoptns(1)=uniform or benchmark,
not used when charoptns(1)=nonuniform
REALOPTNS(3)
substation grounding dc resistance in ohms
(alias is substation_r) (0.1 by default)
REALOPTNS(3) = 0
Substation is ungrounded
REALOPTNS(3) > 0
Use specified grounding dc resistance
REALOPTNS(4)
transmission line X/R ratio, must be >0, used
to calculate branch DC resistance if R=0.0 in
network data (alias is branch_xbyr) (30 by
default)
REALOPTNS(4) = 0
Use default
REALOPTNS(4) > 0
Use specified
REALOPTNS(5)
transformer winding X/R ratio, must be >0,
used to calculate winding DC resistance
if R=0.0 in network data (alias is trans-
former_xbyr) (30 by default)
REALOPTNS(5) = 0
Use default
REALOPTNS(5) > 0
Use specified
REALOPTNS(6)
local GMD hot spots electric field magnitude
in units defined by charoptns(2), not used
when charoptns(1)=nonuniform (alias is
efield_mag_local) (realoptns(1) by default)
REALOPTNS(6) > 0
when charoptns(1)=uniform or benchmark,
not used when charoptns(1)=nonuniform
REALOPTNS(7)
local GMD hot spots electric field direction
in degrees, range 0 to 360 degrees (alias is
efield_deg_local) (realoptns(2) by default)
REALOPTNS(7) > 0
when charoptns(1)=uniform or benchmark,
not used when charoptns(1)=nonuniform
Character*12 CHAROPTNS (7)
array of 7 elements specifying Character Options(input).
CHAROPTNS(1)
Electric Field Type (alias is efield_type) (uni-
form by default)
CHAROPTNS(1) = uni-
form
for uniform geoelectric field
CHAROPTNS(1) =
benchmark
for benchmark event geoelectric field
CHAROPTNS(1) =
nonuniform
for nonuniform geoelectric field
CHAROPTNS(2)
Units of Electric Field Magnitude (alias is
efield_unit) (v/km by default)
CHAROPTNS(2) = v/
km
for volts/km
CHAROPTNS(2) = v/mi for volts/mile
CHAROPTNS(3)
Option to add GIC updates to base case (alias
is addfile_optn) (rdch by default)
CHAROPTNS(3) = sav
add updates to Saved Case
CHAROPTNS(3) = rdch create RDCH raw file of GIC updates
CHAROPTNS(4)
Option to select method for GIC to Mvar Cal-
culation (alias is gic2mvar_optn) (kfactors by
default)
CHAROPTNS(4) =
kfactors
for GIC to Mvar scaling factors from GIC data
file when provided, otherwise default scaling
factors
CHAROPTNS(4) =
capchar
for GIC to Mvar scaling factors from GIC data
file when provided, otherwise scaling factors
from default transformer Mvar and GIC char-
acteristics
CHAROPTNS(5)
Earth Model Name. A Standard or User de-
fined model name must be provided when
Benchmark Event or Non-uniform electric
field is to be modeled or Transformer Ther-
mal Analysis is to be performed. (alias is
earth_model_name) ( by default)
CHAROPTNS(6)
Option to scan storm event scenarios (alias is
scan_storm_event) ( by default)
CHAROPTNS(6) =
no storm orientation and/or magnitude scan
CHAROPTNS(6) =
scan_deg
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, create report for only
orientation that gives maximum VAR losses
CHAROPTNS(6) =
scan_deg_rpt
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, create report for each
orientation scanned
CHAROPTNS(6) =
scan_mag
perform storm electric field magnitude that
yield converged power flow solution when
charoptns(1) is uniform or benchmark and
charoptns(7) specifies PF method. It uses
orienation specified and creates report for
only final electric field magnitude.
CHAROPTNS(6) =
scan_mag_rpt
perform storm electric field magnitude that
yield converged power flow solution when
charoptns(1) is uniform or benchmark and
charoptns(7) specifies PF method. It uses
orienation specified and creates report for
each scanned electric field magnitude.
CHAROPTNS(6) =
scan_d_m
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, then perform mag-
nitude scans tiil they yield converged power
flow solution, create report for only orienta-
tion that gives maximum VAR losses and final
electric field magnitude
CHAROPTNS(6) =
scan_d_m_rpt
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, then perform mag-
nitude scans till they yield converged power
flow solution, create report for all orientation
scans and mangitude scans performed
CHAROPTNS(7)
Option to solve Power Flow with GIC loss-
es added to the base case (alias is pow-
er_flow_optn) ( by default)
CHAROPTNS(7) =
do not perform power flow solution
CHAROPTNS(7) = fdns use fixed slope decoupled Newton-Raphson
method
CHAROPTNS(7) = fnsl
use Full Newton-Raphson method
CHAROPTNS(7) = nsol use Decoupled Newton-Raphson method
Real EJETOPTNS (5)
array of 5 elements specifying Electrojet Characteristics, used only if
charoptns(1)=nonuniform(input).
EJETOPTNS(1)
eletrojet current in million amperes, must be
>0 (alias is ejet_million_amps) (no default al-
lowed)
EJETOPTNS(2)
Cauchy distribution half-width in km, must
be >0 (alias is ejet_halfwidth_km) (no default
allowed)
EJETOPTNS(3)
period of variation in minutes, must be >0
(alias is ejet_period_min) (no default al-
lowed)
EJETOPTNS(4)
height of current in km, must be >0 (alias is
ejet_height_km) (no default allowed)
EJETOPTNS(5)
latitude of center of electrojet in degrees
(alias is ejet_center_deg) (no default al-
lowed)
Character*260 FILEOPTNS (4)
array of 4 elements specifying File Used(input).
FILEOPTNS(1)
GIC data file name (input). (alias is gicfile)
(no default allowed)
FILEOPTNS(2)
GIC updates to Base Case file name (output).
(alias is addfile) ( by default)
FILEOPTNS(2) =
no file created
FILEOPTNS(3)
RDCH file to remove GIC updates from GIC
updated case in working memory to set it
back to Base Case network condition (out-
put). (alias is purgfile) ( by default)
FILEOPTNS(3) =
no file created
FILEOPTNS(4)
GIC dc resistive network raw file. This repre-
sents the dc network used to calculate GIC
flow. (output) (alias is rnwkfile) ( by default)
FILEOPTNS(4) =
no file created
Integer RPTOPTNS (7)
array of 7 elements specifying Report Options(input).
RPTOPTNS(1)
what to report (alias is rptoptn) (-1 by de-
fault)
RPTOPTNS(1) = -1
report all
RPTOPTNS(1) = 0
no report
RPTOPTNS(1) > 0
Report these many maximum values in each
category
RPTOPTNS(2)
report induced branch voltages (alias is rpt-
brn_indv) (0 by default)
RPTOPTNS(2) = 0
No
RPTOPTNS(2) = 1
Yes
RPTOPTNS(3)
report DC bus voltages (alias is rptdc_busv)
(0 by default)
RPTOPTNS(3) = 0
No
RPTOPTNS(3) = 1
Yes
RPTOPTNS(4)
report branch GIC flows (alias is rptbrn_gic)
(0 by default)
RPTOPTNS(4) = 0
No
RPTOPTNS(4) = 1
Yes
RPTOPTNS(5)
report transformer GIC flows (alias is rpt-
trn_gic) (1 by default)
RPTOPTNS(5) = 0
No
RPTOPTNS(5) = 1
Yes
RPTOPTNS(6)
report substation GIC flows (alias is rptstn_g-
ic) (0 by default)
RPTOPTNS(6) = 0
No
RPTOPTNS(6) = 1
Yes
RPTOPTNS(7)
report transformer losses (alias is rpttrn_q) (1
by default)
RPTOPTNS(7) = 0
No
RPTOPTNS(7) = 1
Yes
Integer IERR
error code (output).
IERR = 1
DLL not loaded or entry point not found.

---

## GIC_3

**Python syntax**: `ierr = gic_3(sid, all, intgoptns, realoptns, charoptns, ejetoptns,`

This API routine is obsolete. It has been replaced by the API routine  gic_4 .
Use this API to calculate Geomagnetically Induced Currents (GIC) in electric power system network as a re-
sult of Geomagnetic Disturbance (GMD).
This API routine was first introduced in release 33.6.0.
Batch command syntax:
BAT_GIC_3  SID ALL INTGOPTNS(1)..INTGOPTNS(4) REALOPTNS(1)..REALOPTNS(7)
CHAROPTNS(1)..CHAROPTNS(7) EJETOPTNS(1)..EJETOPTNS(5)
FILEOPTNS(1)..FILEOPTNS(5) RPTOPTNS(1)..RPTOPTNS(7)
Python command syntax:
ierr = gic_3(sid, all, intgoptns, realoptns, charoptns, ejetoptns,
fileoptns, rptoptns)
Fortran command syntax:
CALL GIC_3(SID, ALL, INTGOPTNS, REALOPTNS, CHAROPTNS, EJETOPTNS,
FILEOPTNS, RPTOPTNS, IERR)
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
Integer INTGOPTNS (4)
array of 4 elements specifying Integer Options(input).
INTGOPTNS(1)
Number of levels of inter-tie buses to add to
study subsystem (alias is tielevels) (0 by de-
fault)
INTGOPTNS(1) = 0
consider only study subsystem buses, no
buses from inter-ties
INTGOPTNS(1) > 0
consider only study subsystem buses, no
buses from inter-ties
INTGOPTNS(2)
Year number to scale benchmark event
GMD storm. These scaling factors account in
the influence of geomagnetic latitude and
earth model on the estimated geoelectric
field magnitude and are provided in NERC
TPL-007-1. (alias is study_year) (0 by default)
INTGOPTNS(2) = 0
current year, used in benchmark geoelectric
field calculations only.
INTGOPTNS(2) > 0
specific year
INTGOPTNS(3)
Subsystem sid for local GMD hot spots (alias
is sid_local) (0 by default)
INTGOPTNS(3) = 0
No local GMD hot spots
INTGOPTNS(3) > 0
subsystem number (1 - 11). Buses and
branches in this subsystem will have Efield
due to local GMD hot spots.
INTGOPTNS(4)
Option for Transformer Thermal Analy-
sis (not implemented yet) (alias is ther-
mal_ana_optn) (0 by default)
INTGOPTNS(4) = -1
perform on all transformers
INTGOPTNS(4) = 0
do not perform
INTGOPTNS(4) > 0
perform on these many top transformers or-
dered by effective GIC flow
Real REALOPTNS (7)
array of 7 elements specifying Real Options(input).
REALOPTNS(1)
electric field magnitude in units de-
fined by charoptns(2), not used when
charoptns(1)=nonuniform (alias is
efield_mag) (0 by default)
REALOPTNS(1) > 0
when charoptns(1)=uniform, no default al-
lowed
REALOPTNS(1) = 0
when charoptns(1)=benchmark, when speci-
fied as 0.0, it will be set to 8.0 V/km (default
benchmark event strength)
REALOPTNS(1) > 0
for charoptns(1)=benchmark, used as speci-
fied
REALOPTNS(2)
electric field direction in degrees, range 0 to
360 degrees (alias is efield_deg) (0 by de-
fault)
REALOPTNS(2) > 0
when charoptns(1)=uniform or benchmark,
not used when charoptns(1)=nonuniform
REALOPTNS(3)
substation grounding dc resistance in ohms
(alias is substation_r) (0.1 by default)
REALOPTNS(3) = 0
Substation is ungrounded
REALOPTNS(3) > 0
Use specified grounding dc resistance
REALOPTNS(4)
transmission line X/R ratio, must be >0, used
to calculate branch DC resistance if R=0.0 in
network data (alias is branch_xbyr) (30 by
default)
REALOPTNS(4) = 0
Use default
REALOPTNS(4) > 0
Use specified
REALOPTNS(5)
transformer winding X/R ratio, must be >0,
used to calculate winding DC resistance
if R=0.0 in network data (alias is trans-
former_xbyr) (30 by default)
REALOPTNS(5) = 0
Use default
REALOPTNS(5) > 0
Use specified
REALOPTNS(6)
local GMD hot spots electric field magnitude
in units defined by charoptns(2), not used
when charoptns(1)=nonuniform (alias is
efield_mag_local) (realoptns(1) by default)
REALOPTNS(6) > 0
when charoptns(1)=uniform or benchmark,
not used when charoptns(1)=nonuniform
REALOPTNS(7)
local GMD hot spots electric field direction
in degrees, range 0 to 360 degrees (alias is
efield_deg_local) (realoptns(2) by default)
REALOPTNS(7) > 0
when charoptns(1)=uniform or benchmark,
not used when charoptns(1)=nonuniform
Character*12 CHAROPTNS (7)
array of 7 elements specifying Character Options(input).
CHAROPTNS(1)
Electric Field Type (alias is efield_type) (uni-
form by default)
CHAROPTNS(1) = uni-
form
for uniform geoelectric field
CHAROPTNS(1) =
benchmark
for benchmark event geoelectric field
CHAROPTNS(1) =
nonuniform
for nonuniform geoelectric field
CHAROPTNS(2)
Units of Electric Field Magnitude (alias is
efield_unit) (v/km by default)
CHAROPTNS(2) = v/
km
for volts/km
CHAROPTNS(2) = v/mi for volts/mile
CHAROPTNS(3)
Option to add GIC updates to base case (alias
is addfile_optn) (rdch by default)
CHAROPTNS(3) = sav
add updates to Saved Case
CHAROPTNS(3) = rdch create RDCH raw file of GIC updates
CHAROPTNS(4)
Option to select method for GIC to Mvar Cal-
culation (alias is gic2mvar_optn) (kfactors by
default)
CHAROPTNS(4) =
kfactors
for GIC to Mvar scaling factors from GIC data
file when provided, otherwise default scaling
factors
CHAROPTNS(4) =
capchar
for GIC to Mvar scaling factors from GIC data
file when provided, otherwise scaling factors
from default transformer Mvar and GIC char-
acteristics
CHAROPTNS(5)
Earth Model Name. A Standard or User de-
fined model name must be provided when
Benchmark Event or Non-uniform electric
field is to be modeled or Transformer Ther-
mal Analysis is to be performed. (alias is
earth_model_name) ( by default)
CHAROPTNS(6)
Option to scan storm event scenarios (alias is
scan_storm_event) ( by default)
CHAROPTNS(6) =
no storm orientation and/or magnitude scan
CHAROPTNS(6) =
scan_deg
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, create report for only
orientation that gives maximum VAR losses
CHAROPTNS(6) =
scan_deg_rpt
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, create report for each
orientation scanned
CHAROPTNS(6) =
scan_mag
perform storm electric field magnitude that
yield converged power flow solution when
charoptns(1) is uniform or benchmark and
charoptns(7) specifies PF method. It uses
orienation specified and creates report for
only final electric field magnitude.
CHAROPTNS(6) =
scan_mag_rpt
perform storm electric field magnitude that
yield converged power flow solution when
charoptns(1) is uniform or benchmark and
charoptns(7) specifies PF method. It uses
orienation specified and creates report for
each scanned electric field magnitude.
CHAROPTNS(6) =
scan_d_m
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, then perform mag-
nitude scans tiil they yield converged power
flow solution, create report for only orienta-
tion that gives maximum VAR losses and final
electric field magnitude
CHAROPTNS(6) =
scan_d_m_rpt
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, then perform mag-
nitude scans till they yield converged power
flow solution, create report for all orientation
scans and mangitude scans performed
CHAROPTNS(7)
Option to solve Power Flow with GIC loss-
es added to the base case (alias is pow-
er_flow_optn) ( by default)
CHAROPTNS(7) =
do not perform power flow solution
CHAROPTNS(7) = fdns use fixed slope decoupled Newton-Raphson
method
CHAROPTNS(7) = fnsl
use Full Newton-Raphson method
CHAROPTNS(7) = nsol use Decoupled Newton-Raphson method
Real EJETOPTNS (5)
array of 5 elements specifying Electrojet Characteristics, used only if
charoptns(1)=nonuniform(input).
EJETOPTNS(1)
eletrojet current in million amperes, must be
>0 (alias is ejet_million_amps) (no default al-
lowed)
EJETOPTNS(2)
Cauchy distribution half-width in km, must
be >0 (alias is ejet_halfwidth_km) (no default
allowed)
EJETOPTNS(3)
period of variation in minutes, must be >0
(alias is ejet_period_min) (no default al-
lowed)
EJETOPTNS(4)
height of current in km, must be >0 (alias is
ejet_height_km) (no default allowed)
EJETOPTNS(5)
latitude of center of electrojet in degrees
(alias is ejet_center_deg) (no default al-
lowed)
Character*260 FILEOPTNS (5)
array of 5 elements specifying File Used(input).
FILEOPTNS(1)
GIC data file name (input). (alias is gicfile)
(no default allowed)
FILEOPTNS(2)
GIC updates to Base Case file name (output).
(alias is addfile) ( by default)
FILEOPTNS(2) =
no file created
FILEOPTNS(3)
RDCH file to remove GIC updates from GIC
updated case in working memory to set it
back to Base Case network condition (out-
put). (alias is purgfile) ( by default)
FILEOPTNS(3) =
no file created
FILEOPTNS(4)
GIC dc resistive network raw file. This repre-
sents the dc network used to calculate GIC
flow. (output) (alias is rnwkfile) ( by default)
FILEOPTNS(4) =
no file created
FILEOPTNS(5)
GIC Results map data file for given Efield
magnitude and degrees OR Efield magnitude
and degrees scans which give maximum Var
losses when scans are performed (output).
This is used by GICMAPS to plot GIC results
on network map. (alias is pygicfile) ( by de-
fault)
FILEOPTNS(5) =
temporary file created
FILEOPTNS(5) =
nooutput
no file created
Integer RPTOPTNS (7)
array of 7 elements specifying Report Options(input).
RPTOPTNS(1)
what to report (alias is rptoptn) (-1 by de-
fault)
RPTOPTNS(1) = -1
report all
RPTOPTNS(1) = 0
no report
RPTOPTNS(1) > 0
Report these many maximum values in each
category
RPTOPTNS(2)
report induced branch voltages (alias is rpt-
brn_indv) (0 by default)
RPTOPTNS(2) = 0
No
RPTOPTNS(2) = 1
Yes
RPTOPTNS(3)
report DC bus voltages (alias is rptdc_busv)
(0 by default)
RPTOPTNS(3) = 0
No
RPTOPTNS(3) = 1
Yes
RPTOPTNS(4)
report branch GIC flows (alias is rptbrn_gic)
(0 by default)
RPTOPTNS(4) = 0
No
RPTOPTNS(4) = 1
Yes
RPTOPTNS(5)
report transformer GIC flows (alias is rpt-
trn_gic) (1 by default)
RPTOPTNS(5) = 0
No
RPTOPTNS(5) = 1
Yes
RPTOPTNS(6)
report substation GIC flows (alias is rptstn_g-
ic) (0 by default)
RPTOPTNS(6) = 0
No
RPTOPTNS(6) = 1
Yes
RPTOPTNS(7)
report transformer losses (alias is rpttrn_q) (1
by default)
RPTOPTNS(7) = 0
No
RPTOPTNS(7) = 1
Yes
Integer IERR
error code (output).
IERR = 1
DLL not loaded or entry point not found.

---

## GIC_4

**Python syntax**: `ierr = gic_4(sid, all, intgoptns, realoptns, charoptns, ejetoptns,`

This API routine is obsolete. It has been replaced by the API routine  gic_5 .
Use this API to calculate Geomagnetically Induced Currents (GIC) in electric power system network as a re-
sult of Geomagnetic Disturbance (GMD).
This API routine was first introduced in release 33.10.0 and 34.2.0.
Batch command syntax:
BAT_GIC_4  SID ALL INTGOPTNS(1)..INTGOPTNS(4) REALOPTNS(1)..REALOPTNS(9)
CHAROPTNS(1)..CHAROPTNS(7) EJETOPTNS(1)..EJETOPTNS(5)
FILEOPTNS(1)..FILEOPTNS(6) RPTOPTNS(1)..RPTOPTNS(7)
Python command syntax:
ierr = gic_4(sid, all, intgoptns, realoptns, charoptns, ejetoptns,
fileoptns, rptoptns)
Fortran command syntax:
CALL GIC_4(SID, ALL, INTGOPTNS, REALOPTNS, CHAROPTNS, EJETOPTNS,
FILEOPTNS, RPTOPTNS, IERR)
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
Integer INTGOPTNS (4)
array of 4 elements specifying Integer Options(input).
INTGOPTNS(1)
Number of levels of inter-tie buses to add to
study subsystem (alias is tielevels) (0 by de-
fault)
INTGOPTNS(1) = 0
consider only study subsystem buses, no
buses from inter-ties
INTGOPTNS(1) > 0
consider only study subsystem buses, no
buses from inter-ties
INTGOPTNS(2)
Year number to scale benchmark event
GMD storm. These scaling factors account
in the influence of geomagnetic latitude on
the estimated geoelectric field magnitude
and are provided in NERC TPL-007. (alias is
study_year) (0 by default)
INTGOPTNS(2) = 0
current year, used in benchmark and supple-
mental geoelectric field calculations only.
INTGOPTNS(2) > 0
specific year
INTGOPTNS(3)
Subsystem sid for supplemental GMD event
(alias is sid_supp) (0 by default)
INTGOPTNS(3) = 0
No supplemental GMD event
INTGOPTNS(3) > 0
subsystem number (1 - 11). Buses and
branches in this subsystem will have Efield
due to supplemental GMD event.
INTGOPTNS(4)
Option for Transformer Thermal Analysis
(alias is thermal_ana_optn) (0 by default)
INTGOPTNS(4) = -1
perform on all transformers
INTGOPTNS(4) = 0
do not perform
INTGOPTNS(4) > 0
perform on these many top transformers or-
dered by effective GIC flow
Real REALOPTNS (9)
array of 9 elements specifying Real Options(input).
REALOPTNS(1)
electric field magnitude in units de-
fined by charoptns(2), not used when
charoptns(1)=nonuniform or supplemental
(alias is efield_mag) (0 by default)
REALOPTNS(1) = 0
when charoptns(1)=benchmark, when speci-
fied as 0.0, it will be set to 8.0 V/km (default
benchmark event strength)
REALOPTNS(1) > 0
when charoptns(1)=uniform, no default al-
lowed
REALOPTNS(1) > 0
when charoptns(1)=benchmark, used as
specified
REALOPTNS(2)
electric field direction in degrees,
range 0 to 360 degrees, not used when
charoptns(1)=nonuniform or supplemental
(alias is efield_deg) (0 by default)
REALOPTNS(2) > 0
when charoptns(1)=uniform or benchmark
REALOPTNS(3)
substation grounding dc resistance in ohms
(alias is substation_r) (0.1 by default)
REALOPTNS(3) = 0
Substation is ungrounded
REALOPTNS(3) > 0
Use specified grounding dc resistance
REALOPTNS(4)
transmission line X/R ratio, must be >0, used
to calculate branch DC resistance if R=0.0 in
network data (alias is branch_xbyr) (30 by
default)
REALOPTNS(4) = 0
Use default
REALOPTNS(4) > 0
Use specified
REALOPTNS(5)
transformer winding X/R ratio, must be >0,
used to calculate winding DC resistance
if R=0.0 in network data (alias is trans-
former_xbyr) (30 by default)
REALOPTNS(5) = 0
Use default
REALOPTNS(5) > 0
Use specified
REALOPTNS(6)
supplemental event electric field magnitude
in units defined by charoptns(2), not used
when charoptns(1)=nonuniform (alias is
efield_mag_supp) (realoptns(1) by default)
REALOPTNS(6) > 0
when charoptns(1)=uniform or benchmark
and intgoptns(3) is not zero
REALOPTNS(6) > 0
when charoptns(1)=supplemental
REALOPTNS(7)
local GMD hot spots electric field direction in
degrees, range 0 to 360 degrees, not used
when charoptns(1)=nonuniform (alias is
efield_deg_supp) (realoptns(2) by default)
REALOPTNS(7) > 0
when charoptns(1)=uniform or benchmark
and intgoptns(3) is non-zero
REALOPTNS(7) > 0
when charoptns(1)=supplemental
REALOPTNS(8)
transmission line AC to DC resistance
conversion factor, must be >0 (alias is
branch_rac2rdc) (1.0 by default)
REALOPTNS(8) = 0
Use default
REALOPTNS(8) > 0
Use specified
REALOPTNS(9)
transformer winding AC to DC resistance
conversion factor, must be >0 (alias is trans-
former_rac2rdc) (1.0 by default)
REALOPTNS(9) = 0
Use default
REALOPTNS(9) > 0
Use specified
Character*12 CHAROPTNS (7)
array of 7 elements specifying Character Options(input).
CHAROPTNS(1)
Electric Field Type (alias is efield_type) (uni-
form by default)
CHAROPTNS(1) = uni-
form
for uniform geoelectric field and also supple-
mental event electric field when intgoptns(3)
and realoptns(6) are non-zero
CHAROPTNS(1) =
benchmark
for benchmark event geoelectric field and
beta factors (B) and also supplemental event
electric field and beta factors (Bs) when int-
goptns(3) and realoptns(6) are non-zero
CHAROPTNS(1) =
nonuniform
for nonuniform geoelectric field
CHAROPTNS(1) = sup-
plemental
for supplemental event geoelectric field and
beta factors (Bs)
CHAROPTNS(2)
Units of Electric Field Magnitude (alias is
efield_unit) (v/km by default)
CHAROPTNS(2) = v/
km
for volts/km
CHAROPTNS(2) = v/mi for volts/mile
CHAROPTNS(3)
Option to add GIC updates to base case (alias
is addfile_optn) (rdch by default)
CHAROPTNS(3) = sav
add updates to Saved Case
CHAROPTNS(3) = rdch create RDCH raw file of GIC updates
CHAROPTNS(4)
Option to select method for GIC to Mvar Cal-
culation (alias is gic2mvar_optn) (kfactors by
default)
CHAROPTNS(4) =
kfactors
for GIC to Mvar scaling factors from GIC data
file when provided, otherwise default scaling
factors
CHAROPTNS(4) =
capchar
for GIC to Mvar scaling factors from GIC data
file when provided, otherwise scaling factors
from default transformer Mvar and GIC char-
acteristics
CHAROPTNS(5)
Earth Model Name. A Standard or User de-
fined model name must be provided when
Benchmark Event or Non-uniform electric
field is to be modeled or Transformer Ther-
mal Analysis is to be performed. (alias is
earth_model_name) ( by default)
CHAROPTNS(6)
Option to scan storm event scenarios (alias is
scan_storm_event) ( by default)
CHAROPTNS(6) =
no storm orientation and/or magnitude scan
CHAROPTNS(6) =
scan_deg
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, create report for only
orientation that gives maximum VAR losses
CHAROPTNS(6) =
scan_deg_rpt
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, create report for each
orientation scanned
CHAROPTNS(6) =
scan_mag
perform storm electric field magnitude that
yield converged power flow solution when
charoptns(1) is uniform or benchmark and
charoptns(7) specifies PF method. It uses
orienation specified and creates report for
only final electric field magnitude.
CHAROPTNS(6) =
scan_mag_rpt
perform storm electric field magnitude that
yield converged power flow solution when
charoptns(1) is uniform or benchmark and
charoptns(7) specifies PF method. It uses
orienation specified and creates report for
each scanned electric field magnitude.
CHAROPTNS(6) =
scan_d_m
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, then perform mag-
nitude scans tiil they yield converged power
flow solution, create report for only orienta-
tion that gives maximum VAR losses and final
electric field magnitude
CHAROPTNS(6) =
scan_d_m_rpt
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, then perform mag-
nitude scans till they yield converged power
flow solution, create report for all orientation
scans and mangitude scans performed
CHAROPTNS(7)
Option to solve Power Flow with GIC loss-
es added to the base case (alias is pow-
er_flow_optn) ( by default)
CHAROPTNS(7) =
do not perform power flow solution
CHAROPTNS(7) = fdns use fixed slope decoupled Newton-Raphson
method
CHAROPTNS(7) = fnsl
use Full Newton-Raphson method
CHAROPTNS(7) = nsol use Decoupled Newton-Raphson method
Real EJETOPTNS (5)
array of 5 elements specifying Electrojet Characteristics, used only if
charoptns(1)=nonuniform(input).
EJETOPTNS(1)
eletrojet current in million amperes, must be
>0 (alias is ejet_million_amps) (no default al-
lowed)
EJETOPTNS(2)
Cauchy distribution half-width in km, must
be >0 (alias is ejet_halfwidth_km) (no default
allowed)
EJETOPTNS(3)
period of variation in minutes, must be >0
(alias is ejet_period_min) (no default al-
lowed)
EJETOPTNS(4)
height of current in km, must be >0 (alias is
ejet_height_km) (no default allowed)
EJETOPTNS(5)
latitude of center of electrojet in degrees
(alias is ejet_center_deg) (no default al-
lowed)
Character*260 FILEOPTNS (6)
array of 6 elements specifying File Used(input).
FILEOPTNS(1)
GIC data file name (input). (alias is gicfile)
(no default allowed)
FILEOPTNS(2)
GIC updates to Base Case file name (output).
(alias is addfile) (blank by default)
FILEOPTNS(2) = ' '
no file created
FILEOPTNS(3)
RDCH file to remove GIC updates from GIC
updated case in working memory to set it
back to Base Case network condition (out-
put). (alias is purgfile) (blank by default)
FILEOPTNS(3) = ' '
no file created
FILEOPTNS(4)
GIC dc resistive network raw file. This repre-
sents the dc network used to calculate GIC
flow (output). (alias is rnwkfile) (blank by de-
fault)
FILEOPTNS(4) = ' '
no file created
FILEOPTNS(5)
GIC Results map data file for given Efield
magnitude and degrees OR Efield magnitude
and degrees scans which give maximum Var
losses when scans are performed (output).
This is used by GICMAPS to plot GIC results
on network map. (alias is pygicfile) (noout-
put by default)
FILEOPTNS(5) = ' '
temporary file created
FILEOPTNS(5) =
nooutput
no file created
FILEOPTNS(6)
Transformer Thermal Analysis GIC(t) CSV file
(output). (alias is gictfile) (nooutput by de-
fault)
FILEOPTNS(6) = ' '
temporary file created
FILEOPTNS(6) =
nooutput
no file created
Integer RPTOPTNS (7)
array of 7 elements specifying Report Options(input).
RPTOPTNS(1)
what to report (alias is rptoptn) (-1 by de-
fault)
RPTOPTNS(1) = -1
report all
RPTOPTNS(1) = 0
no report
RPTOPTNS(1) > 0
Report these many maximum values in each
category
RPTOPTNS(2)
report induced branch voltages (alias is rpt-
brn_indv) (0 by default)
RPTOPTNS(2) = 0
No
RPTOPTNS(2) = 1
Yes
RPTOPTNS(3)
report DC bus voltages (alias is rptdc_busv)
(0 by default)
RPTOPTNS(3) = 0
No
RPTOPTNS(3) = 1
Yes
RPTOPTNS(4)
report branch GIC flows (alias is rptbrn_gic)
(0 by default)
RPTOPTNS(4) = 0
No
RPTOPTNS(4) = 1
Yes
RPTOPTNS(5)
report transformer GIC flows (alias is rpt-
trn_gic) (1 by default)
RPTOPTNS(5) = 0
No
RPTOPTNS(5) = 1
Yes
RPTOPTNS(6)
report substation GIC flows (alias is rptstn_g-
ic) (0 by default)
RPTOPTNS(6) = 0
No
RPTOPTNS(6) = 1
Yes
RPTOPTNS(7)
report transformer losses (alias is rpttrn_q) (1
by default)
RPTOPTNS(7) = 0
No
RPTOPTNS(7) = 1
Yes
Integer IERR
error code (output).
IERR = 1
DLL not loaded or entry point not found.

---

## GIC_5

**Python syntax**: `ierr = gic_5(sid, all, intgoptns, realoptns, charoptns, ejetoptns,`

This API routine is obsolete. It has been replaced by the API routine  gic_6 .
Use this API to calculate Geomagnetically Induced Currents (GIC) in electric power system network as a re-
sult of Geomagnetic Disturbance (GMD).
This API routine was first introduced in release 34.5.0.
Batch command syntax:
BAT_GIC_5  SID ALL INTGOPTNS(1)..INTGOPTNS(5) REALOPTNS(1)..REALOPTNS(13)
CHAROPTNS(1)..CHAROPTNS(7) EJETOPTNS(1)..EJETOPTNS(5)
FILEOPTNS(1)..FILEOPTNS(6) RPTOPTNS(1)..RPTOPTNS(7)
Python command syntax:
ierr = gic_5(sid, all, intgoptns, realoptns, charoptns, ejetoptns,
fileoptns, rptoptns)
Fortran command syntax:
CALL GIC_5(SID, ALL, INTGOPTNS, REALOPTNS, CHAROPTNS, EJETOPTNS,
FILEOPTNS, RPTOPTNS, IERR)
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
Integer INTGOPTNS (5)
array of 5 elements specifying Integer Options(input).
INTGOPTNS(1)
Number of levels of inter-tie buses to add to
study subsystem (alias is tielevels) (0 by de-
fault)
INTGOPTNS(1) = 0
consider only study subsystem buses, no
buses from inter-ties
INTGOPTNS(1) > 0
1 through 5, consider study subsystem buses
+ these many levels of inter-tie buses and ig-
nore subsystem definition voltage limits for
intertie buses added
INTGOPTNS(1) < 0
-1 through -5, consider study subsystem bus-
es + these many levels of inter-tie buses and
consider subsystem definition voltage limits
for intertie buses added
INTGOPTNS(2)
Year number to scale benchmark event
GMD storm. These scaling factors account
in the influence of geomagnetic latitude on
the estimated geoelectric field magnitude
and are provided in NERC TPL-007. (alias is
study_year) (0 by default)
INTGOPTNS(2) = 0
current year, used in benchmark and supple-
mental geoelectric field calculations only.
INTGOPTNS(2) > 0
specific year
INTGOPTNS(3)
Subsystem sid for supplemental GMD event
(alias is sid_supp) (0 by default)
INTGOPTNS(3) = 0
No supplemental GMD event
INTGOPTNS(3) > 0
subsystem number (1 - 11). Buses and
branches in this subsystem will have Efield
due to supplemental GMD event.
INTGOPTNS(4)
Option for Transformer Thermal Analysis
(alias is thermal_ana_optn) (0 by default)
INTGOPTNS(4) = -1
perform on all transformers
INTGOPTNS(4) = 0
do not perform
INTGOPTNS(4) > 0
perform on these many top transformers or-
dered by effective GIC flow
INTGOPTNS(5)
Option to run power flow for each degree
scan calculation (alias is degscan_pf_optn) (0
by default)
INTGOPTNS(5) = 0
Solve power flow only for worst degree
INTGOPTNS(5) = 1
Solve power flow for each degree scan calcu-
lation
Real REALOPTNS (13)
array of 13 elements specifying Real Options(input).
REALOPTNS(1)
electric field magnitude in units de-
fined by charoptns(2), not used when
charoptns(1)=nonuniform or supplemental
(alias is efield_mag) (0 by default)
REALOPTNS(1) = 0
when charoptns(1)=benchmark, when speci-
fied as 0.0, it will be set to 8.0 V/km (default
benchmark event strength)
REALOPTNS(1) > 0
when charoptns(1)=uniform, no default al-
lowed
REALOPTNS(1) > 0
when charoptns(1)=benchmark, used as
specified
REALOPTNS(2)
electric field direction in degrees,
range 0 to 360 degrees, not used when
charoptns(1)=nonuniform or supplemental
(alias is efield_deg) (0 by default)
REALOPTNS(2) > 0
when charoptns(1)=uniform or benchmark
REALOPTNS(3)
substation grounding dc resistance in ohms
(alias is substation_r) (0.1 by default)
REALOPTNS(3) = 0
Substation is ungrounded
REALOPTNS(3) > 0
Use specified grounding dc resistance
REALOPTNS(4)
transmission line X/R ratio, must be >0, used
to calculate branch DC resistance if R=0.0 in
network data (alias is branch_xbyr) (30 by
default)
REALOPTNS(4) = 0
Use default
REALOPTNS(4) > 0
Use specified
REALOPTNS(5)
transformer winding X/R ratio, must be >0,
used to calculate winding DC resistance
if R=0.0 in network data (alias is trans-
former_xbyr) (30 by default)
REALOPTNS(5) = 0
Use default
REALOPTNS(5) > 0
Use specified
REALOPTNS(6)
supplemental event electric field magnitude
in units defined by charoptns(2), not used
when charoptns(1)=nonuniform (alias is
efield_mag_supp) (realoptns(1) by default)
REALOPTNS(6) > 0
when charoptns(1)=uniform or benchmark
and intgoptns(3) is not zero
REALOPTNS(6) > 0
when charoptns(1)=supplemental
REALOPTNS(7)
local GMD hot spots electric field direction in
degrees, range 0 to 360 degrees, not used
when charoptns(1)=nonuniform (alias is
efield_deg_supp) (realoptns(2) by default)
REALOPTNS(7) > 0
when charoptns(1)=uniform or benchmark
and intgoptns(3) is non-zero
REALOPTNS(7) > 0
when charoptns(1)=supplemental
REALOPTNS(8)
transmission line AC to DC resistance
conversion factor, must be >0 (alias is
branch_rac2rdc) (1.0 by default)
REALOPTNS(8) = 0
Use default
REALOPTNS(8) > 0
Use specified
REALOPTNS(9)
transformer winding AC to DC resistance
conversion factor, must be >0 (alias is trans-
former_rac2rdc) (1.0 by default)
REALOPTNS(9) = 0
Use default
REALOPTNS(9) > 0
Use specified
REALOPTNS(10)
Degree Scan step size, range 1.0 to 180 de-
grees (alias is degscan_step) (10.0 by de-
fault)
REALOPTNS(10) = 0
Use default
REALOPTNS(10) > 0
Use specified
REALOPTNS(11)
Magnitude Scan step size, must be >1.0 V/
km (alias is magscan_step) (4.0 by default)
REALOPTNS(11) = 0
Use default
REALOPTNS(11) > 0
Use specified
REALOPTNS(12)
Percent GMD Mvar loss step size. Total GMD
Mvar losses added incrementally to the base
case to obtain power flow solution, must
be >1.0 (alias is pf_qpct_step) (100.0 by de-
fault)
REALOPTNS(12) = 0
Use default
REALOPTNS(12) > 0
Use specified
REALOPTNS(13)
Magnitude Scan maximum storm strength,
must be >1.0 (alias is magscan_max) (20.0
by default)
REALOPTNS(13) = 0
Use default
REALOPTNS(13) > 0
Use specified
Character*12 CHAROPTNS (7)
array of 7 elements specifying Character Options(input).
CHAROPTNS(1)
Electric Field Type (alias is efield_type) (uni-
form by default)
CHAROPTNS(1) = uni-
form
for uniform geoelectric field and also supple-
mental event electric field when intgoptns(3)
and realoptns(6) are non-zero
CHAROPTNS(1) =
benchmark
for benchmark event geoelectric field and
beta factors (B) and also supplemental event
electric field and beta factors (Bs) when int-
goptns(3) and realoptns(6) are non-zero
CHAROPTNS(1) =
nonuniform
for nonuniform geoelectric field
CHAROPTNS(1) = sup-
plemental
for supplemental event geoelectric field and
beta factors (Bs)
CHAROPTNS(2)
Units of Electric Field Magnitude (alias is
efield_unit) (v/km by default)
CHAROPTNS(2) = v/
km
for volts/km
CHAROPTNS(2) = v/mi for volts/mile
CHAROPTNS(3)
Option to add GIC updates to base case (alias
is addfile_optn) (rdch by default)
CHAROPTNS(3) = sav
add updates to Saved Case
CHAROPTNS(3) = rdch create RDCH raw file of GIC updates
CHAROPTNS(4)
Option to select method for GIC to Mvar Cal-
culation (alias is gic2mvar_optn) (kfactors by
default)
CHAROPTNS(4) =
kfactors
for GIC to Mvar scaling factors from GIC data
file when provided, otherwise default scaling
factors
CHAROPTNS(4) =
capchar
for GIC to Mvar scaling factors from GIC data
file when provided, otherwise scaling factors
from default transformer Mvar and GIC char-
acteristics
CHAROPTNS(5)
Earth Model Name. A Standard or User de-
fined model name must be provided when
Benchmark Event or Non-uniform electric
field is to be modeled or Transformer Ther-
mal Analysis is to be performed. (alias is
earth_model_name) ( by default)
CHAROPTNS(6)
Option to scan storm event scenarios (alias is
scan_storm_event) ( by default)
CHAROPTNS(6) =
no storm orientation and/or magnitude scan
CHAROPTNS(6) =
scan_deg
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, create report for only
orientation that gives maximum VAR losses
CHAROPTNS(6) =
scan_deg_rpt
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, create report for each
orientation scanned
CHAROPTNS(6) =
scan_mag
perform storm electric field magnitude that
yield converged power flow solution when
charoptns(1) is uniform or benchmark and
charoptns(7) specifies PF method. It uses
orienation specified and creates report for
only final electric field magnitude.
CHAROPTNS(6) =
scan_mag_rpt
perform storm electric field magnitude that
yield converged power flow solution when
charoptns(1) is uniform or benchmark and
charoptns(7) specifies PF method. It uses
orienation specified and creates report for
each scanned electric field magnitude.
CHAROPTNS(6) =
scan_d_m
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, then perform mag-
nitude scans tiil they yield converged power
flow solution, create report for only orienta-
tion that gives maximum VAR losses and final
electric field magnitude
CHAROPTNS(6) =
scan_d_m_rpt
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, then perform mag-
nitude scans till they yield converged power
flow solution, create report for all orientation
scans and mangitude scans performed
CHAROPTNS(7)
Option to solve Power Flow with GIC loss-
es added to the base case (alias is pow-
er_flow_optn) ( by default)
CHAROPTNS(7) =
do not perform power flow solution
CHAROPTNS(7) = fdns use fixed slope decoupled Newton-Raphson
method
CHAROPTNS(7) = fnsl
use Full Newton-Raphson method
CHAROPTNS(7) = nsol use Decoupled Newton-Raphson method
Real EJETOPTNS (5)
array of 5 elements specifying Electrojet Characteristics, used only if
charoptns(1)=nonuniform(input).
EJETOPTNS(1)
eletrojet current in million amperes, must be
>0 (alias is ejet_million_amps) (no default al-
lowed)
EJETOPTNS(2)
Cauchy distribution half-width in km, must
be >0 (alias is ejet_halfwidth_km) (no default
allowed)
EJETOPTNS(3)
period of variation in minutes, must be >0
(alias is ejet_period_min) (no default al-
lowed)
EJETOPTNS(4)
height of current in km, must be >0 (alias is
ejet_height_km) (no default allowed)
EJETOPTNS(5)
latitude of center of electrojet in degrees
(alias is ejet_center_deg) (no default al-
lowed)
Character*260 FILEOPTNS (6)
array of 6 elements specifying File Used(input).
FILEOPTNS(1)
GIC data file name (input). (alias is gicfile)
(no default allowed)
FILEOPTNS(2)
GIC updates to Base Case file name (output).
(alias is addfile) (blank by default)
FILEOPTNS(2) = ' '
no file created
FILEOPTNS(3)
RDCH file to remove GIC updates from GIC
updated case in working memory to set it
back to Base Case network condition (out-
put). (alias is purgfile) (blank by default)
FILEOPTNS(3) = ' '
no file created
FILEOPTNS(4)
GIC dc resistive network raw file. This repre-
sents the dc network used to calculate GIC
flow (output). (alias is rnwkfile) (blank by de-
fault)
FILEOPTNS(4) = ' '
no file created
FILEOPTNS(5)
GIC Results map data file for given Efield
magnitude and degrees OR Efield magnitude
and degrees scans which give maximum Var
losses when scans are performed (output).
This is used by GICMAPS to plot GIC results
on network map. (alias is pygicfile) (noout-
put by default)
FILEOPTNS(5) = ' '
temporary file created
FILEOPTNS(5) =
nooutput
no file created
FILEOPTNS(6)
Transformer Thermal Analysis GIC(t) CSV file
(output). (alias is gictfile) (nooutput by de-
fault)
FILEOPTNS(6) = ' '
temporary file created
FILEOPTNS(6) =
nooutput
no file created
Integer RPTOPTNS (7)
array of 7 elements specifying Report Options(input).
RPTOPTNS(1)
what to report (alias is rptoptn) (-1 by de-
fault)
RPTOPTNS(1) = -1
report all
RPTOPTNS(1) = 0
no report
RPTOPTNS(1) > 0
Report these many maximum values in each
category
RPTOPTNS(2)
report induced branch voltages (alias is rpt-
brn_indv) (0 by default)
RPTOPTNS(2) = 0
No
RPTOPTNS(2) = 1
Yes
RPTOPTNS(3)
report DC bus voltages (alias is rptdc_busv)
(0 by default)
RPTOPTNS(3) = 0
No
RPTOPTNS(3) = 1
Yes
RPTOPTNS(4)
report branch GIC flows (alias is rptbrn_gic)
(0 by default)
RPTOPTNS(4) = 0
No
RPTOPTNS(4) = 1
Yes
RPTOPTNS(5)
report transformer GIC flows (alias is rpt-
trn_gic) (1 by default)
RPTOPTNS(5) = 0
No
RPTOPTNS(5) = 1
Yes
RPTOPTNS(6)
report substation GIC flows (alias is rptstn_g-
ic) (0 by default)
RPTOPTNS(6) = 0
No
RPTOPTNS(6) = 1
Yes
RPTOPTNS(7)
report transformer losses (alias is rpttrn_q) (1
by default)
RPTOPTNS(7) = 0
No
RPTOPTNS(7) = 1
Yes
Integer IERR
error code (output).
IERR = 1
DLL not loaded or entry point not found.

---

## GIC_6

**Python syntax**: `ierr = gic_6(sid, all, intgoptns, realoptns, charoptns, ejetoptns,`

This API routine is obsolete. It has been replaced by the API routine  gic_7 .
Use this API to calculate Geomagnetically Induced Currents (GIC) in electric power system network as a re-
sult of Geomagnetic Disturbance (GMD).
This API routine was first introduced in release 34.6.0.
Batch command syntax:
BAT_GIC_6  SID ALL INTGOPTNS(1)..INTGOPTNS(10) REALOPTNS(1)..REALOPTNS(17)
CHAROPTNS(1)..CHAROPTNS(7) EJETOPTNS(1)..EJETOPTNS(5)
FILEOPTNS(1)..FILEOPTNS(6) RPTOPTNS(1)..RPTOPTNS(8)
Python command syntax:
ierr = gic_6(sid, all, intgoptns, realoptns, charoptns, ejetoptns,
fileoptns, rptoptns)
Fortran command syntax:
CALL GIC_6(SID, ALL, INTGOPTNS, REALOPTNS, CHAROPTNS, EJETOPTNS,
FILEOPTNS, RPTOPTNS, IERR)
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
Integer INTGOPTNS (10)
array of 10 elements specifying Integer Options(input).
INTGOPTNS(1)
Number of levels of inter-tie buses to add to
study subsystem (alias is tielevels) (0 by de-
fault)
INTGOPTNS(1) = 0
consider only study subsystem buses, no
buses from inter-ties
INTGOPTNS(1) > 0
1 through 5, consider study subsystem buses
+ these many levels of inter-tie buses and ig-
nore subsystem definition voltage limits for
intertie buses added
INTGOPTNS(1) < 0
-1 through -5, consider study subsystem bus-
es + these many levels of inter-tie buses and
consider subsystem definition voltage limits
for intertie buses added
INTGOPTNS(2)
Year number to scale benchmark event
GMD storm. These scaling factors account
in the influence of geomagnetic latitude on
the estimated geoelectric field magnitude
and are provided in NERC TPL-007. (alias is
study_year) (0 by default)
INTGOPTNS(2) = 0
current year, used in benchmark and supple-
mental geoelectric field calculations only.
INTGOPTNS(2) > 0
specific year
INTGOPTNS(3)
Subsystem sid for supplemental GMD event
(alias is sid_supp) (0 by default)
INTGOPTNS(3) = 0
No supplemental GMD event
INTGOPTNS(3) > 0
subsystem number (1 - 11). Buses and
branches in this subsystem will have Efield
due to supplemental GMD event.
INTGOPTNS(4)
Option for Transformer Thermal Analysis
(alias is thermal_ana_optn) (0 by default)
INTGOPTNS(4) = -1
perform on all transformers
INTGOPTNS(4) = 0
do not perform
INTGOPTNS(4) > 0
perform on these many top transformers or-
dered by effective GIC flow
INTGOPTNS(5)
Option to run power flow for each degree
scan calculation (alias is degscan_pf_optn) (0
by default)
INTGOPTNS(5) = 0
Solve power flow only for worst degree
INTGOPTNS(5) = 1
Solve power flow for each degree scan calcu-
lation
INTGOPTNS(6)
Option to include buses of boundary trans-
formers in study subsystem (alias is bound-
ary_trn) (0 by default)
INTGOPTNS(6) = 0
consider only study subsystem buses
INTGOPTNS(6) = 1
Include buses of boundary transformers con-
sidering subsystem definition voltage limits
INTGOPTNS(6) = 2
Include buses of boundary transformers ig-
noring subsystem definition voltage limits
INTGOPTNS(7)
Option for Transformers to include in worst
case determination (alias is worstcase_trn) (0
by default)
INTGOPTNS(7) = 0
All transformers in study subsystem
INTGOPTNS(7) = 1
All transformers in report subsystem
INTGOPTNS(8)
Option for Supplemental event Moving Box
(alias is supp_evt) (0 by default)
INTGOPTNS(8) = 0
No supplemental event
INTGOPTNS(8) = 1
Use supplemental event subsytem SID as the
moving box. For CHAROPTNS(6)='', Orienta-
tion of Efield=REALOPTNS(2), Orientation of
Supplemental Efield=REALOPTNS(7)
INTGOPTNS(8) = 2
Rank substations with maximum GIC flows
as center of the moving box from storm ori-
entation scans that results in maximum VAR
losses. For CHAROPTNS(6)='', Orientation of
Efield=Supplemental Efield=Orienation that
gives Maximum VAR losses
INTGOPTNS(8) = 3
Rank transformers with maximum GIC flows
as center of the moving box from storm ori-
entation scans. For CHAROPTNS(6)='', Orien-
tation of Efield=Orienation that gives Maxi-
mum VAR losses, Orientation of Supplemen-
tal Efield=Orienation that gives Maximum
GICs in transformer
INTGOPTNS(8) = 4
Use substation number provided as center of
the moving box. For CHAROPTNS(6)='', Ori-
entation of Efield=REALOPTNS(2), Orienta-
tion of Supplemental Efield=REALOPTNS(7)
INTGOPTNS(8) = 5
Use location provided as center of the mov-
ing box. For CHAROPTNS(6)='', Orientation of
Efield=REALOPTNS(2), Orientation of Supple-
mental Efield=REALOPTNS(7)
INTGOPTNS(9)
Option for number of Supplemental event
moving boxes. It is not used when int-
goptns(8)=0 and intgoptns(8)=4 (alias is sup-
p_box_num) (0 by default)
INTGOPTNS(9) = 0
Do not perform moving box calculations
when when intgoptns(8)=1, 2, 3
INTGOPTNS(9) > 0
When intgoptns(8)=1, number of substations
to consider for center of moving box
INTGOPTNS(9) > 0
When intgoptns(8)=2, number of transform-
ers to consider for center of moving box
INTGOPTNS(9) > 0
When intgoptns(8)=3, valid substation num-
ber to consider for center of moving box
INTGOPTNS(10)
Option for treatment of the transmission line
that intersect with Supplemental event mov-
ing box (alias is brn_seg_efld) (0 by default)
INTGOPTNS(10) = 0
Apply Supplemental event Efield to line seg-
ment inside the box and Benchmark event
Efield to line segments outside the box
INTGOPTNS(10) = 1
Apply Supplemental event Efield to entire
line when any segment of the line is inside
the box
Real REALOPTNS (17)
array of 17 elements specifying Real Options(input).
REALOPTNS(1)
electric field magnitude in units de-
fined by charoptns(2), not used when
charoptns(1)=nonuniform or supplemental
(alias is efield_mag) (0 by default)
REALOPTNS(1) = 0
when charoptns(1)=benchmark, when speci-
fied as 0.0, it will be set to 8.0 V/km (default
benchmark event strength)
REALOPTNS(1) > 0
when charoptns(1)=uniform, no default al-
lowed
REALOPTNS(1) > 0
when charoptns(1)=benchmark, used as
specified
REALOPTNS(2)
electric field direction in degrees,
range 0 to 360 degrees, not used when
charoptns(1)=nonuniform or supplemental
(alias is efield_deg) (0 by default)
REALOPTNS(2) > 0
when charoptns(1)=uniform or benchmark
REALOPTNS(3)
substation grounding dc resistance in ohms
(alias is substation_r) (0.1 by default)
REALOPTNS(3) = 0
Substation is ungrounded
REALOPTNS(3) > 0
Use specified grounding dc resistance
REALOPTNS(4)
transmission line X/R ratio, must be >0, used
to calculate branch DC resistance if R=0.0 in
network data (alias is branch_xbyr) (30 by
default)
REALOPTNS(4) = 0
Use default
REALOPTNS(4) > 0
Use specified
REALOPTNS(5)
transformer winding X/R ratio, must be >0,
used to calculate winding DC resistance
if R=0.0 in network data (alias is trans-
former_xbyr) (30 by default)
REALOPTNS(5) = 0
Use default
REALOPTNS(5) > 0
Use specified
REALOPTNS(6)
supplemental event electric field magnitude
in units defined by charoptns(2), not used
when charoptns(1)=nonuniform (alias is
efield_mag_supp) (realoptns(1) by default)
REALOPTNS(6) > 0
when charoptns(1)=uniform or benchmark
and intgoptns(3) is not zero
REALOPTNS(6) > 0
when charoptns(1)=supplemental
REALOPTNS(7)
local GMD hot spots electric field direction in
degrees, range 0 to 360 degrees, not used
when charoptns(1)=nonuniform (alias is
efield_deg_supp) (realoptns(2) by default)
REALOPTNS(7) > 0
when charoptns(1)=uniform or benchmark
and intgoptns(3) is non-zero
REALOPTNS(7) > 0
when charoptns(1)=supplemental
REALOPTNS(8)
transmission line AC to DC resistance
conversion factor, must be >0 (alias is
branch_rac2rdc) (1.0 by default)
REALOPTNS(8) = 0
Use default
REALOPTNS(8) > 0
Use specified
REALOPTNS(9)
transformer winding AC to DC resistance
conversion factor, must be >0 (alias is trans-
former_rac2rdc) (1.0 by default)
REALOPTNS(9) = 0
Use default
REALOPTNS(9) > 0
Use specified
REALOPTNS(10)
Degree Scan step size, range 1.0 to 180 de-
grees (alias is degscan_step) (10.0 by de-
fault)
REALOPTNS(10) = 0
Use default
REALOPTNS(10) > 0
Use specified
REALOPTNS(11)
Magnitude Scan step size, must be >1.0 V/
km (alias is magscan_step) (4.0 by default)
REALOPTNS(11) = 0
Use default
REALOPTNS(11) > 0
Use specified
REALOPTNS(12)
Percent GMD Mvar loss step size. Total GMD
Mvar losses added incrementally to the base
case to obtain power flow solution, must
be >1.0 (alias is pf_qpct_step) (100.0 by de-
fault)
REALOPTNS(12) = 0
Use default
REALOPTNS(12) > 0
Use specified
REALOPTNS(13)
Magnitude Scan maximum storm strength,
must be >1.0 (alias is magscan_max) (20.0
by default)
REALOPTNS(13) = 0
Use default
REALOPTNS(13) > 0
Use specified
REALOPTNS(14)
Supplemental event moving box North-South
length in km, must be >1.0, used when
intgoptns(8)>0 (alias is supp_box_ns_km)
(100.0 by default)
REALOPTNS(14) = 0
Use default
REALOPTNS(14) > 0
Use specified
REALOPTNS(15)
Supplemental event moving box East-West
length in km, must be >1.0, used when int-
goptns(8)>0 (alias is supp_box_ew_km)
(500.0 by default)
REALOPTNS(15) = 0
Use default
REALOPTNS(15) > 0
Use specified
REALOPTNS(16)
Supplemental event moving box center point
longitude in degrees, used only when int-
goptns(8)=4 (alias is supp_box_lon_c) (0.0
by default)
REALOPTNS(16) = 0
Use default
REALOPTNS(16) > 0
Use specified
REALOPTNS(17)
Supplemental event moving box center point
latitude in degrees, used only when int-
goptns(8)=4 (alias is supp_box_lat_c) (0.0 by
default)
REALOPTNS(17) = 0
Use default
REALOPTNS(17) > 0
Use specified
Character*12 CHAROPTNS (7)
array of 7 elements specifying Character Options(input).
CHAROPTNS(1)
Electric Field Type (alias is efield_type) (uni-
form by default)
CHAROPTNS(1) = uni-
form
for uniform geoelectric field and also supple-
mental event electric field when intgoptns(3)
and realoptns(6) are non-zero
CHAROPTNS(1) =
benchmark
for benchmark event geoelectric field and
beta factors (B) and also supplemental event
electric field and beta factors (Bs) when int-
goptns(3) and realoptns(6) are non-zero
CHAROPTNS(1) =
nonuniform
for nonuniform geoelectric field
CHAROPTNS(1) = sup-
plemental
for supplemental event geoelectric field and
beta factors (Bs)
CHAROPTNS(2)
Units of Electric Field Magnitude (alias is
efield_unit) (v/km by default)
CHAROPTNS(2) = v/
km
for volts/km
CHAROPTNS(2) = v/mi for volts/mile
CHAROPTNS(3)
Option to add GIC updates to base case (alias
is addfile_optn) (rdch by default)
CHAROPTNS(3) = sav
add updates to Saved Case
CHAROPTNS(3) = rdch create RDCH raw file of GIC updates
CHAROPTNS(4)
Option to select method for GIC to Mvar Cal-
culation (alias is gic2mvar_optn) (kfactors by
default)
CHAROPTNS(4) =
kfactors
for GIC to Mvar scaling factors from GIC data
file when provided, otherwise default scaling
factors
CHAROPTNS(4) =
capchar
for GIC to Mvar scaling factors from GIC data
file when provided, otherwise scaling factors
from default transformer Mvar and GIC char-
acteristics
CHAROPTNS(5)
Earth Model Name. A Standard or User de-
fined model name must be provided when
Benchmark Event or Non-uniform electric
field is to be modeled or Transformer Ther-
mal Analysis is to be performed. (alias is
earth_model_name) ( by default)
CHAROPTNS(6)
Option to scan storm event scenarios (alias is
scan_storm_event) ( by default)
CHAROPTNS(6) =
no storm orientation and/or magnitude scan
CHAROPTNS(6) =
scan_deg
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, create report for only
orientation that gives maximum VAR losses
CHAROPTNS(6) =
scan_deg_rpt
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, create report for each
orientation scanned
CHAROPTNS(6) =
scan_mag
perform storm electric field magnitude that
yield converged power flow solution when
charoptns(1) is uniform or benchmark and
charoptns(7) specifies PF method. It uses
orienation specified and creates report for
only final electric field magnitude.
CHAROPTNS(6) =
scan_mag_rpt
perform storm electric field magnitude that
yield converged power flow solution when
charoptns(1) is uniform or benchmark and
charoptns(7) specifies PF method. It uses
orienation specified and creates report for
each scanned electric field magnitude.
CHAROPTNS(6) =
scan_d_m
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, then perform mag-
nitude scans tiil they yield converged power
flow solution, create report for only orienta-
tion that gives maximum VAR losses and final
electric field magnitude
CHAROPTNS(6) =
scan_d_m_rpt
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, then perform mag-
nitude scans till they yield converged power
flow solution, create report for all orientation
scans and mangitude scans performed
CHAROPTNS(7)
Option to solve Power Flow with GIC loss-
es added to the base case (alias is pow-
er_flow_optn) ( by default)
CHAROPTNS(7) =
do not perform power flow solution
CHAROPTNS(7) = fdns use fixed slope decoupled Newton-Raphson
method
CHAROPTNS(7) = fnsl
use Full Newton-Raphson method
CHAROPTNS(7) = nsol use Decoupled Newton-Raphson method
Real EJETOPTNS (5)
array of 5 elements specifying Electrojet Characteristics, used only if
charoptns(1)=nonuniform(input).
EJETOPTNS(1)
eletrojet current in million amperes, must be
>0 (alias is ejet_million_amps) (no default al-
lowed)
EJETOPTNS(2)
Cauchy distribution half-width in km, must
be >0 (alias is ejet_halfwidth_km) (no default
allowed)
EJETOPTNS(3)
period of variation in minutes, must be >0
(alias is ejet_period_min) (no default al-
lowed)
EJETOPTNS(4)
height of current in km, must be >0 (alias is
ejet_height_km) (no default allowed)
EJETOPTNS(5)
latitude of center of electrojet in degrees
(alias is ejet_center_deg) (no default al-
lowed)
Character*260 FILEOPTNS (6)
array of 6 elements specifying File Used(input).
FILEOPTNS(1)
GIC data file name (input). (alias is gicfile)
(no default allowed)
FILEOPTNS(2)
GIC updates to Base Case file name (output).
(alias is addfile) (blank by default)
FILEOPTNS(2) = ' '
no file created
FILEOPTNS(3)
RDCH file to remove GIC updates from GIC
updated case in working memory to set it
back to Base Case network condition (out-
put). (alias is purgfile) (blank by default)
FILEOPTNS(3) = ' '
no file created
FILEOPTNS(4)
GIC dc resistive network raw file. This repre-
sents the dc network used to calculate GIC
flow (output). (alias is rnwkfile) (blank by de-
fault)
FILEOPTNS(4) = ' '
no file created
FILEOPTNS(5)
GIC Results map data file for given Efield
magnitude and degrees OR Efield magnitude
and degrees scans which give maximum Var
losses when scans are performed (output).
This is used by GICMAPS to plot GIC results
on network map. (alias is pygicfile) (noout-
put by default)
FILEOPTNS(5) = ' '
temporary file created
FILEOPTNS(5) =
nooutput
no file created
FILEOPTNS(6)
Transformer Thermal Analysis GIC(t) CSV file
(output). (alias is gictfile) (nooutput by de-
fault)
FILEOPTNS(6) = ' '
temporary file created
FILEOPTNS(6) =
nooutput
no file created
Integer RPTOPTNS (8)
array of 8 elements specifying Report Options(input).
RPTOPTNS(1)
what to report (alias is rptoptn) (-1 by de-
fault)
RPTOPTNS(1) = -1
report all
RPTOPTNS(1) = 0
no report
RPTOPTNS(1) > 0
Report these many maximum values in each
category
RPTOPTNS(2)
report induced branch voltages (alias is rpt-
brn_indv) (0 by default)
RPTOPTNS(2) = 0
No
RPTOPTNS(2) = 1
Yes
RPTOPTNS(3)
report DC bus voltages (alias is rptdc_busv)
(0 by default)
RPTOPTNS(3) = 0
No
RPTOPTNS(3) = 1
Yes
RPTOPTNS(4)
report branch GIC flows (alias is rptbrn_gic)
(0 by default)
RPTOPTNS(4) = 0
No
RPTOPTNS(4) = 1
Yes
RPTOPTNS(5)
report transformer GIC flows (alias is rpt-
trn_gic) (1 by default)
RPTOPTNS(5) = 0
No
RPTOPTNS(5) = 1
Yes
RPTOPTNS(6)
report substation GIC flows (alias is rptstn_g-
ic) (0 by default)
RPTOPTNS(6) = 0
No
RPTOPTNS(6) = 1
Yes
RPTOPTNS(7)
report transformer losses (alias is rpttrn_q) (1
by default)
RPTOPTNS(7) = 0
No
RPTOPTNS(7) = 1
Yes
RPTOPTNS(8)
Subsystem sid for report (alias is rpt_sid) (0
by default)
RPTOPTNS(8) = 0
Use study subsystem as report subsystem
RPTOPTNS(8) = 1
Subsystem number (1 - 11). GIC report creat-
ed for buses and branches in this subsystem.
Integer IERR
error code (output).
IERR = 1
DLL not loaded or entry point not found.

---

## GIC_7

**Python syntax**: `ierr = gic_7(sid, all, intgoptns, realoptns, charoptns, ejetoptns,`

This API routine is obsolete. It has been replaced by the API routine  gic_8 .
Use this API to calculate Geomagnetically Induced Currents (GIC) in electric power system network as a re-
sult of Geomagnetic Disturbance (GMD).
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_7  SID ALL INTGOPTNS(1)..INTGOPTNS(10) REALOPTNS(1)..REALOPTNS(17)
CHAROPTNS(1)..CHAROPTNS(7) EJETOPTNS(1)..EJETOPTNS(5)
FILEOPTNS(1)..FILEOPTNS(5) RPTOPTNS(1)..RPTOPTNS(8)
Python command syntax:
ierr = gic_7(sid, all, intgoptns, realoptns, charoptns, ejetoptns,
fileoptns, rptoptns)
Fortran command syntax:
CALL GIC_7(SID, ALL, INTGOPTNS, REALOPTNS, CHAROPTNS, EJETOPTNS,
FILEOPTNS, RPTOPTNS, IERR)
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
Integer INTGOPTNS (10)
array of 10 elements specifying Integer Options(input).
INTGOPTNS(1)
Number of levels of inter-tie buses to add to
study subsystem (alias is tielevels) (0 by de-
fault)
INTGOPTNS(1) = 0
consider only study subsystem buses, no
buses from inter-ties
INTGOPTNS(1) > 0
1 through 5, consider study subsystem buses
+ these many levels of inter-tie buses and ig-
nore subsystem definition voltage limits for
intertie buses added
INTGOPTNS(1) < 0
-1 through -5, consider study subsystem bus-
es + these many levels of inter-tie buses and
consider subsystem definition voltage limits
for intertie buses added
INTGOPTNS(2)
Year number to scale benchmark event
GMD storm. These scaling factors account
in the influence of geomagnetic latitude on
the estimated geoelectric field magnitude
and are provided in NERC TPL-007. (alias is
study_year) (0 by default)
INTGOPTNS(2) = 0
current year, used in benchmark and supple-
mental geoelectric field calculations only.
INTGOPTNS(2) > 0
specific year
INTGOPTNS(3)
Subsystem sid for supplemental GMD event
(alias is sid_supp) (0 by default)
INTGOPTNS(3) = 0
No supplemental GMD event
INTGOPTNS(3) > 0
subsystem number (1 - 11). Buses and
branches in this subsystem will have Efield
due to supplemental GMD event.
INTGOPTNS(4)
Option for Transformer Thermal Analysis
(alias is thermal_ana_optn) (0 by default)
INTGOPTNS(4) = -1
perform on all transformers
INTGOPTNS(4) = 0
do not perform
INTGOPTNS(4) > 0
perform on these many top transformers or-
dered by effective GIC flow
INTGOPTNS(5)
Option to run power flow for each degree
scan calculation (alias is degscan_pf_optn) (0
by default)
INTGOPTNS(5) = 0
Solve power flow only for worst degree
INTGOPTNS(5) = 1
Solve power flow for each degree scan calcu-
lation
INTGOPTNS(6)
Option to include buses of boundary trans-
formers in study subsystem (alias is bound-
ary_trn) (0 by default)
INTGOPTNS(6) = 0
consider only study subsystem buses
INTGOPTNS(6) = 1
Include buses of boundary transformers con-
sidering subsystem definition voltage limits
INTGOPTNS(6) = 2
Include buses of boundary transformers ig-
noring subsystem definition voltage limits
INTGOPTNS(7)
Option for Transformers to include in worst
case determination (alias is worstcase_trn) (0
by default)
INTGOPTNS(7) = 0
All transformers in study subsystem
INTGOPTNS(7) = 1
All transformers in report subsystem
INTGOPTNS(8)
Option for Supplemental event Moving Box
(alias is supp_evt) (0 by default)
INTGOPTNS(8) = 0
No supplemental event
INTGOPTNS(8) = 1
Use supplemental event subsytem SID as the
moving box. For CHAROPTNS(6)='', Orienta-
tion of Efield=REALOPTNS(2), Orientation of
Supplemental Efield=REALOPTNS(7)
INTGOPTNS(8) = 2
Rank substations with maximum GIC flows
as center of the moving box from storm ori-
entation scans that results in maximum VAR
losses. For CHAROPTNS(6)='', Orientation of
Efield=Supplemental Efield=Orienation that
gives Maximum VAR losses
INTGOPTNS(8) = 3
Rank transformers with maximum GIC flows
as center of the moving box from storm ori-
entation scans. For CHAROPTNS(6)='', Orien-
tation of Efield=Orienation that gives Maxi-
mum VAR losses, Orientation of Supplemen-
tal Efield=Orienation that gives Maximum
GICs in transformer
INTGOPTNS(8) = 4
Use substation number provided as center of
the moving box. For CHAROPTNS(6)='', Ori-
entation of Efield=REALOPTNS(2), Orienta-
tion of Supplemental Efield=REALOPTNS(7)
INTGOPTNS(8) = 5
Use location provided as center of the mov-
ing box. For CHAROPTNS(6)='', Orientation of
Efield=REALOPTNS(2), Orientation of Supple-
mental Efield=REALOPTNS(7)
INTGOPTNS(9)
Option for number of Supplemental event
moving boxes. It is not used when int-
goptns(8)=0 and intgoptns(8)=4 (alias is sup-
p_box_num) (0 by default)
INTGOPTNS(9) = 0
Do not perform moving box calculations
when when intgoptns(8)=1, 2, 3
INTGOPTNS(9) > 0
When intgoptns(8)=1, number of substations
to consider for center of moving box
INTGOPTNS(9) > 0
When intgoptns(8)=2, number of transform-
ers to consider for center of moving box
INTGOPTNS(9) > 0
When intgoptns(8)=3, valid substation num-
ber to consider for center of moving box
INTGOPTNS(10)
Option for treatment of the transmission line
that intersect with Supplemental event mov-
ing box (alias is brn_seg_efld) (0 by default)
INTGOPTNS(10) = 0
Apply Supplemental event Efield to line seg-
ment inside the box and Benchmark event
Efield to line segments outside the box
INTGOPTNS(10) = 1
Apply Supplemental event Efield to entire
line when any segment of the line is inside
the box
Real REALOPTNS (17)
array of 17 elements specifying Real Options(input).
REALOPTNS(1)
electric field magnitude in units de-
fined by charoptns(2), not used when
charoptns(1)=nonuniform or supplemental
(alias is efield_mag) (0 by default)
REALOPTNS(1) = 0
when charoptns(1)=benchmark, when speci-
fied as 0.0, it will be set to 8.0 V/km (default
benchmark event strength)
REALOPTNS(1) > 0
when charoptns(1)=uniform, no default al-
lowed
REALOPTNS(1) > 0
when charoptns(1)=benchmark, used as
specified
REALOPTNS(2)
electric field direction in degrees,
range 0 to 360 degrees, not used when
charoptns(1)=nonuniform or supplemental
(alias is efield_deg) (0 by default)
REALOPTNS(2) > 0
when charoptns(1)=uniform or benchmark
REALOPTNS(3)
substation grounding dc resistance in ohms
(alias is substation_r) (0.1 by default)
REALOPTNS(3) = 0
Substation is ungrounded
REALOPTNS(3) > 0
Use specified grounding dc resistance
REALOPTNS(4)
transmission line X/R ratio, must be >0, used
to calculate branch DC resistance if R=0.0 in
network data (alias is branch_xbyr) (30 by
default)
REALOPTNS(4) = 0
Use default
REALOPTNS(4) > 0
Use specified
REALOPTNS(5)
transformer winding X/R ratio, must be >0,
used to calculate winding DC resistance
if R=0.0 in network data (alias is trans-
former_xbyr) (30 by default)
REALOPTNS(5) = 0
Use default
REALOPTNS(5) > 0
Use specified
REALOPTNS(6)
supplemental event electric field magnitude
in units defined by charoptns(2), not used
when charoptns(1)=nonuniform (alias is
efield_mag_supp) (realoptns(1) by default)
REALOPTNS(6) > 0
when charoptns(1)=uniform or benchmark
and intgoptns(3) is not zero
REALOPTNS(6) > 0
when charoptns(1)=supplemental
REALOPTNS(7)
local GMD hot spots electric field direction in
degrees, range 0 to 360 degrees, not used
when charoptns(1)=nonuniform (alias is
efield_deg_supp) (realoptns(2) by default)
REALOPTNS(7) > 0
when charoptns(1)=uniform or benchmark
and intgoptns(3) is non-zero
REALOPTNS(7) > 0
when charoptns(1)=supplemental
REALOPTNS(8)
transmission line AC to DC resistance
conversion factor, must be >0 (alias is
branch_rac2rdc) (1.0 by default)
REALOPTNS(8) = 0
Use default
REALOPTNS(8) > 0
Use specified
REALOPTNS(9)
transformer winding AC to DC resistance
conversion factor, must be >0 (alias is trans-
former_rac2rdc) (1.0 by default)
REALOPTNS(9) = 0
Use default
REALOPTNS(9) > 0
Use specified
REALOPTNS(10)
Degree Scan step size, range 1.0 to 180 de-
grees (alias is degscan_step) (10.0 by de-
fault)
REALOPTNS(10) = 0
Use default
REALOPTNS(10) > 0
Use specified
REALOPTNS(11)
Magnitude Scan step size, must be >1.0 V/
km (alias is magscan_step) (4.0 by default)
REALOPTNS(11) = 0
Use default
REALOPTNS(11) > 0
Use specified
REALOPTNS(12)
Percent GMD Mvar loss step size. Total GMD
Mvar losses added incrementally to the base
case to obtain power flow solution, must
be >1.0 (alias is pf_qpct_step) (100.0 by de-
fault)
REALOPTNS(12) = 0
Use default
REALOPTNS(12) > 0
Use specified
REALOPTNS(13)
Magnitude Scan maximum storm strength,
must be >1.0 (alias is magscan_max) (20.0
by default)
REALOPTNS(13) = 0
Use default
REALOPTNS(13) > 0
Use specified
REALOPTNS(14)
Supplemental event moving box North-South
length in km, must be >1.0, used when
intgoptns(8)>0 (alias is supp_box_ns_km)
(100.0 by default)
REALOPTNS(14) = 0
Use default
REALOPTNS(14) > 0
Use specified
REALOPTNS(15)
Supplemental event moving box East-West
length in km, must be >1.0, used when int-
goptns(8)>0 (alias is supp_box_ew_km)
(500.0 by default)
REALOPTNS(15) = 0
Use default
REALOPTNS(15) > 0
Use specified
REALOPTNS(16)
Supplemental event moving box center point
longitude in degrees, used only when int-
goptns(8)=4 (alias is supp_box_lon_c) (0.0
by default)
REALOPTNS(16) = 0
Use default
REALOPTNS(16) > 0
Use specified
REALOPTNS(17)
Supplemental event moving box center point
latitude in degrees, used only when int-
goptns(8)=4 (alias is supp_box_lat_c) (0.0 by
default)
REALOPTNS(17) = 0
Use default
REALOPTNS(17) > 0
Use specified
Character*12 CHAROPTNS (7)
array of 7 elements specifying Character Options(input).
CHAROPTNS(1)
Electric Field Type (alias is efield_type) (uni-
form by default)
CHAROPTNS(1) = uni-
form
for uniform geoelectric field and also supple-
mental event electric field when intgoptns(3)
and realoptns(6) are non-zero
CHAROPTNS(1) =
benchmark
for benchmark event geoelectric field and
beta factors (B) and also supplemental event
electric field and beta factors (Bs) when int-
goptns(3) and realoptns(6) are non-zero
CHAROPTNS(1) =
nonuniform
for nonuniform geoelectric field
CHAROPTNS(1) = sup-
plemental
for supplemental event geoelectric field and
beta factors (Bs)
CHAROPTNS(2)
Units of Electric Field Magnitude (alias is
efield_unit) (v/km by default)
CHAROPTNS(2) = v/
km
for volts/km
CHAROPTNS(2) = v/mi for volts/mile
CHAROPTNS(3)
Option to add GIC updates to base case (alias
is addfile_optn) (rdch by default)
CHAROPTNS(3) = sav
add updates to Saved Case
CHAROPTNS(3) = rdch create RDCH raw file of GIC updates
CHAROPTNS(4)
Option to select method for GIC to Mvar Cal-
culation (alias is gic2mvar_optn) (kfactors by
default)
CHAROPTNS(4) =
kfactors
for GIC to Mvar scaling factors from GIC data
file when provided, otherwise default scaling
factors
CHAROPTNS(4) =
capchar
for GIC to Mvar scaling factors from GIC data
file when provided, otherwise scaling factors
from default transformer Mvar and GIC char-
acteristics
CHAROPTNS(5)
Earth Model Name. A Standard or User de-
fined model name must be provided when
Benchmark Event or Non-uniform electric
field is to be modeled or Transformer Ther-
mal Analysis is to be performed. (alias is
earth_model_name) ( by default)
CHAROPTNS(6)
Option to scan storm event scenarios (alias is
scan_storm_event) ( by default)
CHAROPTNS(6) =
no storm orientation and/or magnitude scan
CHAROPTNS(6) =
scan_deg
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, create report for only
orientation that gives maximum VAR losses
CHAROPTNS(6) =
scan_deg_rpt
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, create report for each
orientation scanned
CHAROPTNS(6) =
scan_mag
perform storm electric field magnitude that
yield converged power flow solution when
charoptns(1) is uniform or benchmark and
charoptns(7) specifies PF method. It uses
orienation specified and creates report for
only final electric field magnitude.
CHAROPTNS(6) =
scan_mag_rpt
perform storm electric field magnitude that
yield converged power flow solution when
charoptns(1) is uniform or benchmark and
charoptns(7) specifies PF method. It uses
orienation specified and creates report for
each scanned electric field magnitude.
CHAROPTNS(6) =
scan_d_m
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, then perform mag-
nitude scans tiil they yield converged power
flow solution, create report for only orienta-
tion that gives maximum VAR losses and final
electric field magnitude
CHAROPTNS(6) =
scan_d_m_rpt
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, then perform mag-
nitude scans till they yield converged power
flow solution, create report for all orientation
scans and mangitude scans performed
CHAROPTNS(7)
Option to solve Power Flow with GIC loss-
es added to the base case (alias is pow-
er_flow_optn) ( by default)
CHAROPTNS(7) =
do not perform power flow solution
CHAROPTNS(7) = fdns use fixed slope decoupled Newton-Raphson
method
CHAROPTNS(7) = fnsl
use Full Newton-Raphson method
CHAROPTNS(7) = nsol use Decoupled Newton-Raphson method
Real EJETOPTNS (5)
array of 5 elements specifying Electrojet Characteristics, used only if
charoptns(1)=nonuniform(input).
EJETOPTNS(1)
eletrojet current in million amperes, must be
>0 (alias is ejet_million_amps) (no default al-
lowed)
EJETOPTNS(2)
Cauchy distribution half-width in km, must
be >0 (alias is ejet_halfwidth_km) (no default
allowed)
EJETOPTNS(3)
period of variation in minutes, must be >0
(alias is ejet_period_min) (no default al-
lowed)
EJETOPTNS(4)
height of current in km, must be >0 (alias is
ejet_height_km) (no default allowed)
EJETOPTNS(5)
latitude of center of electrojet in degrees
(alias is ejet_center_deg) (no default al-
lowed)
Character*260 FILEOPTNS (5)
array of 5 elements specifying File Used(input).
FILEOPTNS(1)
GIC updates to Base Case file name (output).
(alias is addfile) (blank by default)
FILEOPTNS(1) = ' '
no file created
FILEOPTNS(2)
RDCH file to remove GIC updates from GIC
updated case in working memory to set it
back to Base Case network condition (out-
put). (alias is purgfile) (blank by default)
FILEOPTNS(2) = ' '
no file created
FILEOPTNS(3)
GIC dc resistive network raw file. This repre-
sents the dc network used to calculate GIC
flow (output). (alias is rnwkfile) (blank by de-
fault)
FILEOPTNS(3) = ' '
no file created
FILEOPTNS(4)
GIC Results map data file for given Efield
magnitude and degrees OR Efield magnitude
and degrees scans which give maximum Var
losses when scans are performed (output).
This is used by GICMAPS to plot GIC results
on network map. (alias is pygicfile) (noout-
put by default)
FILEOPTNS(4) = ' '
temporary file created
FILEOPTNS(4) =
nooutput
no file created
FILEOPTNS(5)
Transformer Thermal Analysis GIC(t) CSV file
(output). (alias is gictfile) (nooutput by de-
fault)
FILEOPTNS(5) = ' '
temporary file created
FILEOPTNS(5) =
nooutput
no file created
Integer RPTOPTNS (8)
array of 8 elements specifying Report Options(input).
RPTOPTNS(1)
what to report (alias is rptoptn) (-1 by de-
fault)
RPTOPTNS(1) = -1
report all
RPTOPTNS(1) = 0
no report
RPTOPTNS(1) > 0
Report these many maximum values in each
category
RPTOPTNS(2)
report induced branch voltages (alias is rpt-
brn_indv) (0 by default)
RPTOPTNS(2) = 0
No
RPTOPTNS(2) = 1
Yes
RPTOPTNS(3)
report DC bus voltages (alias is rptdc_busv)
(0 by default)
RPTOPTNS(3) = 0
No
RPTOPTNS(3) = 1
Yes
RPTOPTNS(4)
report branch GIC flows (alias is rptbrn_gic)
(0 by default)
RPTOPTNS(4) = 0
No
RPTOPTNS(4) = 1
Yes
RPTOPTNS(5)
report transformer GIC flows (alias is rpt-
trn_gic) (1 by default)
RPTOPTNS(5) = 0
No
RPTOPTNS(5) = 1
Yes
RPTOPTNS(6)
report substation GIC flows (alias is rptstn_g-
ic) (0 by default)
RPTOPTNS(6) = 0
No
RPTOPTNS(6) = 1
Yes
RPTOPTNS(7)
report transformer losses (alias is rpttrn_q) (1
by default)
RPTOPTNS(7) = 0
No
RPTOPTNS(7) = 1
Yes
RPTOPTNS(8)
Subsystem sid for report (alias is rpt_sid) (0
by default)
RPTOPTNS(8) = 0
Use study subsystem as report subsystem
RPTOPTNS(8) = 1
Subsystem number (1 - 11). GIC report creat-
ed for buses and branches in this subsystem.
Integer IERR
error code (output).
IERR = 1
DLL not loaded or entry point not found.

---

## GIC_8

**Python syntax**: `ierr = gic_8(sid, all, intgoptns, realoptns, charoptns, ejetoptns,`

Use this API to calculate Geomagnetically Induced Currents (GIC) in electric power system network as a re-
sult of Geomagnetic Disturbance (GMD).
This API routine was first introduced in release 34.8.0 and 35.1.0.
Batch command syntax:
BAT_GIC_8  SID ALL INTGOPTNS(1)..INTGOPTNS(10) REALOPTNS(1)..REALOPTNS(19)
CHAROPTNS(1)..CHAROPTNS(7) EJETOPTNS(1)..EJETOPTNS(5)
FILEOPTNS(1)..FILEOPTNS(5) RPTOPTNS(1)..RPTOPTNS(8)
Python command syntax:
ierr = gic_8(sid, all, intgoptns, realoptns, charoptns, ejetoptns,
fileoptns, rptoptns)
Fortran command syntax:
CALL GIC_8(SID, ALL, INTGOPTNS, REALOPTNS, CHAROPTNS, EJETOPTNS,
FILEOPTNS, RPTOPTNS, IERR)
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
Integer INTGOPTNS (10)
array of 10 elements specifying Integer Options(input).
INTGOPTNS(1)
Number of levels of inter-tie buses to add to
study subsystem (alias is tielevels) (0 by de-
fault)
INTGOPTNS(1) = 0
consider only study subsystem buses, no
buses from inter-ties
INTGOPTNS(1) > 0
1 through 5, consider study subsystem buses
+ these many levels of inter-tie buses and ig-
nore subsystem definition voltage limits for
intertie buses added
INTGOPTNS(1) < 0
-1 through -5, consider study subsystem bus-
es + these many levels of inter-tie buses and
consider subsystem definition voltage limits
for intertie buses added
INTGOPTNS(2)
Year number to scale benchmark event
GMD storm. These scaling factors account
in the influence of geomagnetic latitude on
the estimated geoelectric field magnitude
and are provided in NERC TPL-007. (alias is
study_year) (0 by default)
INTGOPTNS(2) = 0
current year, used in benchmark and supple-
mental geoelectric field calculations only.
INTGOPTNS(2) > 0
specific year
INTGOPTNS(3)
Subsystem sid for supplemental GMD event
(alias is sid_supp) (0 by default)
INTGOPTNS(3) = 0
No supplemental GMD event
INTGOPTNS(3) > 0
subsystem number (1 - 11). Buses and
branches in this subsystem will have Efield
due to supplemental GMD event.
INTGOPTNS(4)
Option for Transformer Thermal Analysis
(alias is thermal_ana_optn) (0 by default)
INTGOPTNS(4) = -1
perform on all transformers
INTGOPTNS(4) = 0
do not perform
INTGOPTNS(4) > 0
perform on these many top transformers or-
dered by effective GIC flow
INTGOPTNS(5)
Option to run power flow for each degree
scan calculation (alias is degscan_pf_optn) (0
by default)
INTGOPTNS(5) = 0
Solve power flow only for worst degree
INTGOPTNS(5) = 1
Solve power flow for each degree scan calcu-
lation
INTGOPTNS(6)
Option to include buses of boundary trans-
formers in study subsystem (alias is bound-
ary_trn) (0 by default)
INTGOPTNS(6) = 0
consider only study subsystem buses
INTGOPTNS(6) = 1
Include buses of boundary transformers con-
sidering subsystem definition voltage limits
INTGOPTNS(6) = 2
Include buses of boundary transformers ig-
noring subsystem definition voltage limits
INTGOPTNS(7)
Option for Transformers to include in worst
case determination (alias is worstcase_trn) (0
by default)
INTGOPTNS(7) = 0
All transformers in study subsystem
INTGOPTNS(7) = 1
All transformers in report subsystem
INTGOPTNS(8)
Option for Supplemental event Moving Box
(alias is supp_evt) (0 by default)
INTGOPTNS(8) = 0
No supplemental event
INTGOPTNS(8) = 1
Use supplemental event subsytem SID as the
moving box. For CHAROPTNS(6)='', Orienta-
tion of Efield=REALOPTNS(2), Orientation of
Supplemental Efield=REALOPTNS(7)
INTGOPTNS(8) = 2
Rank substations with maximum GIC flows
as center of the moving box from storm ori-
entation scans that results in maximum VAR
losses. For CHAROPTNS(6)='', Orientation of
Efield=Supplemental Efield=Orienation that
gives Maximum VAR losses
INTGOPTNS(8) = 3
Rank transformers with maximum GIC flows
as center of the moving box from storm ori-
entation scans. For CHAROPTNS(6)='', Orien-
tation of Efield=Orienation that gives Maxi-
mum VAR losses, Orientation of Supplemen-
tal Efield=Orienation that gives Maximum
GICs in transformer
INTGOPTNS(8) = 4
Use substation number provided as center of
the moving box. For CHAROPTNS(6)='', Ori-
entation of Efield=REALOPTNS(2), Orienta-
tion of Supplemental Efield=REALOPTNS(7)
INTGOPTNS(8) = 5
Use location provided as center of the mov-
ing box. For CHAROPTNS(6)='', Orientation of
Efield=REALOPTNS(2), Orientation of Supple-
mental Efield=REALOPTNS(7)
INTGOPTNS(9)
Option for number of Supplemental event
moving boxes. It is not used when int-
goptns(8)=0 and intgoptns(8)=4 (alias is sup-
p_box_num) (0 by default)
INTGOPTNS(9) = 0
Do not perform moving box calculations
when when intgoptns(8)=1, 2, 3
INTGOPTNS(9) > 0
When intgoptns(8)=1, number of substations
to consider for center of moving box
INTGOPTNS(9) > 0
When intgoptns(8)=2, number of transform-
ers to consider for center of moving box
INTGOPTNS(9) > 0
When intgoptns(8)=3, valid substation num-
ber to consider for center of moving box
INTGOPTNS(10)
Option for treatment of the transmission line
that intersect with Supplemental event mov-
ing box (alias is brn_seg_efld) (0 by default)
INTGOPTNS(10) = 0
Apply Supplemental event Efield to line seg-
ment inside the box and Benchmark event
Efield to line segments outside the box
INTGOPTNS(10) = 1
Apply Supplemental event Efield to entire
line when any segment of the line is inside
the box
Real REALOPTNS (19)
array of 19 elements specifying Real Options(input).
REALOPTNS(1)
electric field magnitude in units de-
fined by charoptns(2), not used when
charoptns(1)=nonuniform or supplemental
(alias is efield_mag) (0 by default)
REALOPTNS(1) = 0
when charoptns(1)=benchmark, when speci-
fied as 0.0, it will be set to 8.0 V/km (default
benchmark event strength)
REALOPTNS(1) > 0
when charoptns(1)=uniform, no default al-
lowed
REALOPTNS(1) > 0
when charoptns(1)=benchmark, used as
specified
REALOPTNS(2)
electric field direction in degrees,
range 0 to 360 degrees, not used when
charoptns(1)=nonuniform or supplemental
(alias is efield_deg) (0 by default)
REALOPTNS(2) > 0
when charoptns(1)=uniform or benchmark
REALOPTNS(3)
substation grounding dc resistance in ohms
(alias is substation_r) (0.1 by default)
REALOPTNS(3) = 0
Substation is ungrounded
REALOPTNS(3) > 0
Use specified grounding dc resistance
REALOPTNS(4)
transmission line X/R ratio, must be >0, used
to calculate branch DC resistance if R=0.0 in
network data (alias is branch_xbyr) (30 by
default)
REALOPTNS(4) = 0
Use default
REALOPTNS(4) > 0
Use specified
REALOPTNS(5)
transformer winding X/R ratio, must be >0,
used to calculate winding DC resistance
if R=0.0 in network data (alias is trans-
former_xbyr) (30 by default)
REALOPTNS(5) = 0
Use default
REALOPTNS(5) > 0
Use specified
REALOPTNS(6)
supplemental event electric field magnitude
in units defined by charoptns(2), not used
when charoptns(1)=nonuniform (alias is
efield_mag_supp) (realoptns(1) by default)
REALOPTNS(6) > 0
when charoptns(1)=uniform or benchmark
and intgoptns(3) is not zero
REALOPTNS(6) > 0
when charoptns(1)=supplemental
REALOPTNS(7)
local GMD hot spots electric field direction in
degrees, range 0 to 360 degrees, not used
when charoptns(1)=nonuniform (alias is
efield_deg_supp) (realoptns(2) by default)
REALOPTNS(7) > 0
when charoptns(1)=uniform or benchmark
and intgoptns(3) is non-zero
REALOPTNS(7) > 0
when charoptns(1)=supplemental
REALOPTNS(8)
transmission line AC to DC resistance
conversion factor, must be >0 (alias is
branch_rac2rdc) (1.0 by default)
REALOPTNS(8) = 0
Use default
REALOPTNS(8) > 0
Use specified
REALOPTNS(9)
transformer winding AC to DC resistance
conversion factor, must be >0 (alias is trans-
former_rac2rdc) (1.0 by default)
REALOPTNS(9) = 0
Use default
REALOPTNS(9) > 0
Use specified
REALOPTNS(10)
Degree Scan step size, range 1.0 to 180 de-
grees (alias is degscan_step) (10.0 by de-
fault)
REALOPTNS(10) = 0
Use default
REALOPTNS(10) > 0
Use specified
REALOPTNS(11)
Magnitude Scan step size, must be >1.0 V/
km (alias is magscan_step) (4.0 by default)
REALOPTNS(11) = 0
Use default
REALOPTNS(11) > 0
Use specified
REALOPTNS(12)
Percent GMD Mvar loss step size. Total GMD
Mvar losses added incrementally to the base
case to obtain power flow solution, must
be >1.0 (alias is pf_qpct_step) (100.0 by de-
fault)
REALOPTNS(12) = 0
Use default
REALOPTNS(12) > 0
Use specified
REALOPTNS(13)
Magnitude Scan maximum storm strength,
must be >1.0 (alias is magscan_max) (20.0
by default)
REALOPTNS(13) = 0
Use default
REALOPTNS(13) > 0
Use specified
REALOPTNS(14)
Supplemental event moving box North-South
length in km, must be >1.0, used when
intgoptns(8)>0 (alias is supp_box_ns_km)
(100.0 by default)
REALOPTNS(14) = 0
Use default
REALOPTNS(14) > 0
Use specified
REALOPTNS(15)
Supplemental event moving box East-West
length in km, must be >1.0, used when int-
goptns(8)>0 (alias is supp_box_ew_km)
(500.0 by default)
REALOPTNS(15) = 0
Use default
REALOPTNS(15) > 0
Use specified
REALOPTNS(16)
Supplemental event moving box center point
longitude in degrees, used only when int-
goptns(8)=4 (alias is supp_box_lon_c) (0.0
by default)
REALOPTNS(16) = 0
Use default
REALOPTNS(16) > 0
Use specified
REALOPTNS(17)
Supplemental event moving box center point
latitude in degrees, used only when int-
goptns(8)=4 (alias is supp_box_lat_c) (0.0 by
default)
REALOPTNS(17) = 0
Use default
REALOPTNS(17) > 0
Use specified
REALOPTNS(18)
Branch segment length in km, used to cal-
culate branch induced voltage from Efield
Grid, must be >0.0. Branch is subdivided in-
to number of segements (points along the
branch route) and NN algorithm finds near-
est geoelectric efield grid data point to ar-
rive efield at that branch route point. (alias is
brn_segkm) (5.0 by default)
REALOPTNS(18) = 0.0 Use default
REALOPTNS(18) > 0
Use specified
REALOPTNS(19)
Branch subsegment length in km, used to
calculate branch induced voltage from Efield
Grid, range 0.02 to 1.0 km. When efield
value at branch route point changes, that
branch segment is further subdivided into
smaller segments to arrive at branch route
point where NN algorithm efield change oc-
curs. (alias is brn_subsegkm) (0.1 by default)
REALOPTNS(19) = 0.0 Use default
REALOPTNS(19) > 0
Use specified
Character*12 CHAROPTNS (7)
array of 7 elements specifying Character Options(input).
CHAROPTNS(1)
Electric Field Type (alias is efield_type) (uni-
form by default)
CHAROPTNS(1) = uni-
form
for uniform geoelectric field and also supple-
mental event electric field when intgoptns(3)
and realoptns(6) are non-zero
CHAROPTNS(1) =
benchmark
for benchmark event geoelectric field and
beta factors (B) and also supplemental event
electric field and beta factors (Bs) when int-
goptns(3) and realoptns(6) are non-zero
CHAROPTNS(1) =
nonuniform
for nonuniform geoelectric field per elctrojet
characteristics and complex image method
CHAROPTNS(1) = sup-
plemental
for supplemental event geoelectric field and
beta factors (Bs)
CHAROPTNS(1) =
efieldgrid
for nonuniform geoelectric field per specified
efield grid data and nearest neighbor algo-
rithm
CHAROPTNS(2)
Units of Electric Field Magnitude (alias is
efield_unit) (v/km by default)
CHAROPTNS(2) = v/
km
for volts/km
CHAROPTNS(2) = v/mi for volts/mile
CHAROPTNS(3)
Option to add GIC updates to base case (alias
is addfile_optn) (rdch by default)
CHAROPTNS(3) = sav
add updates to Saved Case
CHAROPTNS(3) = rdch create RDCH raw file of GIC updates
CHAROPTNS(4)
Option to select method for GIC to Mvar Cal-
culation (alias is gic2mvar_optn) (kfactors by
default)
CHAROPTNS(4) =
kfactors
for GIC to Mvar scaling factors from GIC data
file when provided, otherwise default scaling
factors
CHAROPTNS(4) =
capchar
for GIC to Mvar scaling factors from GIC data
file when provided, otherwise scaling factors
from default transformer Mvar and GIC char-
acteristics
CHAROPTNS(5)
Earth Model Name. A Standard or User de-
fined model name must be provided when
Benchmark Event or Non-uniform electric
field is to be modeled or Transformer Ther-
mal Analysis is to be performed. (alias is
earth_model_name) ( by default)
CHAROPTNS(6)
Option to scan storm event scenarios (alias is
scan_storm_event) ( by default)
CHAROPTNS(6) =
no storm orientation and/or magnitude scan
CHAROPTNS(6) =
scan_deg
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, create report for only
orientation that gives maximum VAR losses
CHAROPTNS(6) =
scan_deg_rpt
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, create report for each
orientation scanned
CHAROPTNS(6) =
scan_mag
perform storm electric field magnitude that
yield converged power flow solution when
charoptns(1) is uniform or benchmark and
charoptns(7) specifies PF method. It uses
orienation specified and creates report for
only final electric field magnitude.
CHAROPTNS(6) =
scan_mag_rpt
perform storm electric field magnitude that
yield converged power flow solution when
charoptns(1) is uniform or benchmark and
charoptns(7) specifies PF method. It uses
orienation specified and creates report for
each scanned electric field magnitude.
CHAROPTNS(6) =
scan_d_m
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, then perform mag-
nitude scans tiil they yield converged power
flow solution, create report for only orienta-
tion that gives maximum VAR losses and final
electric field magnitude
CHAROPTNS(6) =
scan_d_m_rpt
perform storm orientation scan that give
maximum Var losses when charoptns(1) is
uniform or benchmark, then perform mag-
nitude scans till they yield converged power
flow solution, create report for all orientation
scans and mangitude scans performed
CHAROPTNS(7)
Option to solve Power Flow with GIC loss-
es added to the base case (alias is pow-
er_flow_optn) ( by default)
CHAROPTNS(7) =
do not perform power flow solution
CHAROPTNS(7) = fdns use fixed slope decoupled Newton-Raphson
method
CHAROPTNS(7) = fnsl
use Full Newton-Raphson method
CHAROPTNS(7) = nsol use Decoupled Newton-Raphson method
CHAROPTNS(7) = rsol
use Robust solution method
CHAROPTNS(7) = last
use solution method used in input Saved
case file
Real EJETOPTNS (5)
array of 5 elements specifying Electrojet Characteristics, used only if
charoptns(1)=nonuniform(input).
EJETOPTNS(1)
eletrojet current in million amperes, must be
>0 (alias is ejet_million_amps) (no default al-
lowed)
EJETOPTNS(2)
Cauchy distribution half-width in km, must
be >0 (alias is ejet_halfwidth_km) (no default
allowed)
EJETOPTNS(3)
period of variation in minutes, must be >0
(alias is ejet_period_min) (no default al-
lowed)
EJETOPTNS(4)
height of current in km, must be >0 (alias is
ejet_height_km) (no default allowed)
EJETOPTNS(5)
latitude of center of electrojet in degrees
(alias is ejet_center_deg) (no default al-
lowed)
Character*260 FILEOPTNS (5)
array of 5 elements specifying File Used(input).
FILEOPTNS(1)
GIC updates to Base Case file name (output).
(alias is addfile) (blank by default)
FILEOPTNS(1) = ' '
no file created
FILEOPTNS(2)
RDCH file to remove GIC updates from GIC
updated case in working memory to set it
back to Base Case network condition (out-
put). (alias is purgfile) (blank by default)
FILEOPTNS(2) = ' '
no file created
FILEOPTNS(3)
GIC dc resistive network raw file. This repre-
sents the dc network used to calculate GIC
flow (output). (alias is rnwkfile) (blank by de-
fault)
FILEOPTNS(3) = ' '
no file created
FILEOPTNS(4)
GIC Results map data file for given Efield
magnitude and degrees OR Efield magnitude
and degrees scans which give maximum Var
losses when scans are performed (output).
This is used by GICMAPS to plot GIC results
on network map. (alias is pygicfile) (noout-
put by default)
FILEOPTNS(4) = ' '
temporary file created
FILEOPTNS(4) =
nooutput
no file created
FILEOPTNS(5)
Transformer Thermal Analysis GIC(t) CSV file
(output). (alias is gictfile) (nooutput by de-
fault)
FILEOPTNS(5) = ' '
temporary file created
FILEOPTNS(5) =
nooutput
no file created
Integer RPTOPTNS (8)
array of 8 elements specifying Report Options(input).
RPTOPTNS(1)
what to report (alias is rptoptn) (-1 by de-
fault)
RPTOPTNS(1) = -1
report all
RPTOPTNS(1) = 0
no report
RPTOPTNS(1) > 0
Report these many maximum values in each
category
RPTOPTNS(2)
report induced branch voltages (alias is rpt-
brn_indv) (0 by default)
RPTOPTNS(2) = 0
No
RPTOPTNS(2) = 1
Yes
RPTOPTNS(3)
report DC bus voltages (alias is rptdc_busv)
(0 by default)
RPTOPTNS(3) = 0
No
RPTOPTNS(3) = 1
Yes
RPTOPTNS(4)
report branch GIC flows (alias is rptbrn_gic)
(0 by default)
RPTOPTNS(4) = 0
No
RPTOPTNS(4) = 1
Yes
RPTOPTNS(5)
report transformer GIC flows (alias is rpt-
trn_gic) (1 by default)
RPTOPTNS(5) = 0
No
RPTOPTNS(5) = 1
Yes
RPTOPTNS(6)
report substation GIC flows (alias is rptstn_g-
ic) (0 by default)
RPTOPTNS(6) = 0
No
RPTOPTNS(6) = 1
Yes
RPTOPTNS(7)
report transformer losses (alias is rpttrn_q) (1
by default)
RPTOPTNS(7) = 0
No
RPTOPTNS(7) = 1
Yes
RPTOPTNS(8)
Subsystem sid for report (alias is rpt_sid) (0
by default)
RPTOPTNS(8) = 0
Use study subsystem as report subsystem
RPTOPTNS(8) = 1
Subsystem number (1 - 11). GIC report creat-
ed for buses and branches in this subsystem.
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
Invalid SID value or subsystem SID is not de-
fined
IERR = 2
Invalid ALL value
IERR = 3
Topology error, bus type code and series ele-
ment status inconsistencies
IERR = 4
Invalid INTGOPTNS value, set to default
IERR = 5
Invalid REALOPTNS value, no default allowed
IERR = 6
Invalid REALOPTNS value, set to default
IERR = 7
Invalid RPTOPTNS value, set to default value
IERR = 8
Electric Field Value must be greater than 0.0
IERR = 9
Error opening GIC File
IERR = 10
Error opening GIC ADD File
IERR = 11
Error opening GIC PURG File
IERR = 12
Error opening GIC DC NETWORK File
IERR = 13
No substation data provided
IERR = 14
No substation data specified for following GIC
study subsystem buses
IERR = 15
No buses in GIC study subsystem
IERR = 16
No GIC data input file provided
IERR = 17
No non-transformer branches in working case
IERR = 18
No non-transformer branches in GIC study
subsystem
IERR = 19
Prerequisite requirements for API are not met
IERR = 20
Invalid localized GMD hot spots subsystem
SID
IERR = 21
No buses in local GMD hot spots subsystem
IERR = 22
Invalid CHAROPTNS value, set to default
IERR = 23
Invalid EJETOPTNS value
IERR = 24
Benchmark Event default GMD strength dif-
ferent than standard strength
IERR = 25
Invalid REALOPTNS value, set to default value
IERR = 26
Transformer T model GIC data: WRI, WRJ and
WRK dc resistances must be specified for T
model
IERR = 27
Info - The Geographic Coordinates of the
magnetic dipole axis for study year %% are
not defined, used data from year %%
IERR = 28
gic.dll not loaded or entry point not found
IERR = 29
Error - All transformers must have vector
group specified
IERR = 30
Invalid Magnitude Scan maximum storm
strength
IERR = 31
Error - No substations exist in specified mov-
ing box
IERR = 32
Error - Specified moving box center substa-
tion does not exist in the case
IERR = 33
Error - No Geoelectric Efield Grid Data provid-
ed

---

## GIC_BRANCH_EFIELD_NN

**Python syntax**: `ierr = gic_branch_efield_nn(sid, all, intgoptns, realoptns)`

Use this API to calculate geoelectric efield induced in the network branches from specified geoelectric
efield grid data using nearest neigbor (NN) alogorithm.
This API routine was first introduced in release 34.8.0 and 35.1.0.
Batch command syntax:
BAT_GIC_BRANCH_EFIELD_NN  SID ALL INTGOPTNS(1)..INTGOPTNS(3)
REALOPTNS(1)..REALOPTNS(2)
Python command syntax:
ierr = gic_branch_efield_nn(sid, all, intgoptns, realoptns)
Fortran command syntax:
CALL GIC_BRANCH_EFIELD_NN(SID, ALL, INTGOPTNS, REALOPTNS, IERR)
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
Integer INTGOPTNS (4)
array of 4 elements specifying Integer Options(input).
INTGOPTNS(1)
Number of levels of inter-tie buses to add to
study subsystem (alias is tielevels) (0 by de-
fault)
INTGOPTNS(1) = 0
consider only study subsystem buses, no
buses from inter-ties
INTGOPTNS(1) > 0
1 through 5, consider study subsystem buses
+ these many levels of inter-tie buses and ig-
nore subsystem definition voltage limits for
intertie buses added
INTGOPTNS(1) < 0
-1 through -5, consider study subsystem bus-
es + these many levels of inter-tie buses and
consider subsystem definition voltage limits
for intertie buses added
INTGOPTNS(2)
Flag to do branch route segment scan to
find efield grid index same as previous route
point efield grid index (alias is brn_segscan)
(1 by default)
INTGOPTNS(2) = 0
no branch segment scan, efield grid index at
each segment point is used to get segment
induced voltage
INTGOPTNS(2) = 1
perform branch segment scan
INTGOPTNS(3)
Flag to merge branch route segments with
same efield grid index. This only affects how
the branch route induced voltage is reported.
(alias is brn_segmerge) (1 by default)
INTGOPTNS(3) = 0
do not merge segments
INTGOPTNS(3) = 1
merge segments
INTGOPTNS(4)
Report Option (alias is rptoptn) (1 by default)
INTGOPTNS(4) = 0
no report
INTGOPTNS(4) = 1
summary report
INTGOPTNS(4) = 2
detailed report
INTGOPTNS(4) = 3
both summary and detailed reports
Real REALOPTNS (2)
array of 2 elements specifying Real Options(input).
REALOPTNS(1)
Branch segment length in km, used to cal-
culate branch induced voltage from Efield
Grid, must be >0.0. Branch is subdivided in-
to number of segements (points along the
branch route) and NN algorithm finds near-
est geoelectric efield grid data point to ar-
rive efield at that branch route point. (alias is
brn_segkm) (5.0 by default)
REALOPTNS(1) = 0.0
Use default
REALOPTNS(1) > 0
Use specified
REALOPTNS(2)
Branch subsegment length in km, used to
calculate branch induced voltage from Efield
Grid, range 0.02 to 1.0 km. When efield
value at branch route point changes, that
branch segment is further subdivided into
smaller segments to arrive at branch route
point where NN efield change occurs. (alias
is brn_subsegkm) (0.1 by default)
REALOPTNS(2) = 0.0
Use default
REALOPTNS(2) > 0
Use specified
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
Invalid SID value or subsystem SID is not de-
fined
IERR = 2
Invalid ALL value
IERR = 3
Invalid INTGOPTNS value, set to default
IERR = 4
Invalid REALOPTNS value, set to default
IERR = 5
Topology error, bus type code and series ele-
ment status inconsistencies
IERR = 6
No Efield Grid Data provided'
IERR = 7
No substations in the working case (or added
from GIC data)
IERR = 8
No buses in GIC study subsystem

---

## GIC_EARTH1D_USR_PURG

**Python syntax**: `ierr = gic_earth1d_usr_purg(name)`

Use this API to purge GIC User 1D Earth Model data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_EARTH1D_USR_PURG NAME
Python command syntax:
ierr = gic_earth1d_usr_purg(name)
Fortran command syntax:
CALL GIC_EARTH1D_USR_PURG(NAME,IERR)
Where:
Character*32 NAME
1D Earth Model name. The non-blank alphanumeric identifier as-
signed to earth model. The name should be unique and different
than standard earth model names defined in TPL-007. (input; no de-
fault allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_EFIELD_WAVESHAPE

**Python syntax**: `ierr = gic_efield_waveshape(efldfile)`

For Transformer Thermal Impact assessement due to geomagnetic disturbance event, set the geoelectric
field waveshape as provided in EFLDFILE.
This API routine was first introduced in release 33.10.0 and 34.2.0.
Batch command syntax:
BAT_GIC_EFIELD_WAVESHAPE  EFLDFILE
Python command syntax:
ierr = gic_efield_waveshape(efldfile)
Fortran command syntax:
CALL GIC_EFIELD_WAVESHAPE(EFLDFILE, IERR)
Where:
Character*260 EFLDFILE
name of the Geoelectric Field Waveshape data points file (input; no
default allowed).
Integer IERR
error code (output).
IERR = 1
Prerequisite requirements for API are not met,
GIC(t) calculations not done
IERR = 2
Error opening GIC Electric Field Waveshape
Data file, GIC(t) calculations not done
IERR = 3
Error reading GIC Electric Field Waveshape
Data file, GIC(t) calculations not done

---

## GIC_EFIELD_WAVESHAPE_REF

**Python syntax**: `ierr = gic_efield_waveshape_ref()`

For Transformer Thermal Impact assessement due to geomagnetic disturbance event, set the geoelectric
field waveshape as NERC TPL-007-2 benhcmark event.
This API routine was first introduced in release 33.10.0 and 34.2.0.
Batch command syntax:
BAT_GIC_EFIELD_WAVESHAPE_REF
Python command syntax:
ierr = gic_efield_waveshape_ref()
Fortran command syntax:
CALL GIC_EFIELD_WAVESHAPE_REF(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
DLL not loaded or entry point not found.

---

## GIC_EFIELD_WAVESHAPE_SUPP

**Python syntax**: `ierr = gic_efield_waveshape_supp()`

For Transformer Thermal Impact assessement due to geomagnetic disturbance event, set the geoelectric
field waveshape as NERC TPL-007-2 supplemental event.
This API routine was first introduced in release 33.12.0 and 34.4.0.
Batch command syntax:
BAT_GIC_EFIELD_WAVESHAPE_SUPP
Python command syntax:
ierr = gic_efield_waveshape_supp()
Fortran command syntax:
CALL GIC_EFIELD_WAVESHAPE_SUPP(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
DLL not loaded or entry point not found.

---

## GIC_MVARLOSS_SCALING_FACTORS

**Python syntax**: `ierr = gic_mvarloss_scaling_factors(kfactors)`

Specify KFACTORS to determine transformer reactive power losses due to geomagnetic currents (GICs)
flow.
This API routine was first introduced in release 32.2.1.
Batch command syntax:
BAT_GIC_MVARLOSS_SCALING_FACTORS  KFACTORS(1)..KFACTORS(9)
Python command syntax:
ierr = gic_mvarloss_scaling_factors(kfactors)
Fortran command syntax:
CALL GIC_MVARLOSS_SCALING_FACTORS(KFACTORS, IERR)
Where:
Real KFACTORS (9)
array of elements specifying Kfactor values. The values are as fol-
lows.(input).
KFACTORS(1)
Voltage level at which these kfactors are
specified
KFACTORS(2)
kfactor value for Shell form transformers
KFACTORS(3)
kfactor value for core design - Single Phase
(three separate cores) transformers
KFACTORS(4)
kfactor value for core design - Three Phase 3
legged core form transformers
KFACTORS(5)
kfactor value for core design - Three Phase 5
legged core form transformers
KFACTORS(6)
kfactor value for core design - Three Phase 7
legged core form transformers
KFACTORS(7)
kfactor value for unknown core, voltage level
of <=200 kV
KFACTORS(8)
kfactor value for unknown core, voltage level
of <200 kV and <=400 kV
KFACTORS(9)
kfactor value for unknown core, voltage level
of >400 kV
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
DLL not loaded or entry point not found.

---

## GIC_NEW

**Python syntax**: `ierr = gic_new()`

Use this API to initialize all data records required for GIC analysis. It must be called prior to introducing any
GIC data records. It has no effect if GIC data already exists in the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_NEW
Python command syntax:
ierr = gic_new()
Fortran command syntax:
CALL GIC_NEW(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met
IERR = 2
error initializing GIC data

---

## GIC_PF_OPTIONS

**Python syntax**: `ierr = gic_pf_options(options)`

Use this API to specify the Newton-Raphson power flow solution options used in GIC.
This API routine was first introduced in release 34.5.0.
Batch command syntax:
BAT_GIC_PF_OPTIONS OPTIONS(1)..OPTIONS(8)
Python command syntax:
ierr = gic_pf_options(options)
Fortran command syntax:
CALL GIC_PF_OPTIONS(OPTIONS, IERR)
Where:
Integer OPTIONS (8)
array of 8 elements specifying Newton-Raphson power flow solution
options(input).
OPTIONS(1)
tap adjustment flag (use tap adjustment op-
tion setting by default)
OPTIONS(1) = 0
disable
OPTIONS(1) = 1
enable stepping adjustment
OPTIONS(1) = 2
enable direct adjustment
OPTIONS(2)
area interchange adjustment flag (use area
interchange adjustment option setting by de-
fault)
OPTIONS(2) = 0
disable
OPTIONS(2) = 1
enable using tie line flows only in calculating
area interchange
OPTIONS(2) = 2
enable using tie line flows and loads in calcu-
lating area interchange
OPTIONS(3)
phase shift adjustment flag (use phase shift
adjustment option setting by default)
OPTIONS(3) = 0
disable
OPTIONS(3) = 1
enable
OPTIONS(4)
dc tap adjustment flag (use dc tap adjust-
ment option setting by default)
OPTIONS(4) = 0
disable
OPTIONS(4) = 1
enable
OPTIONS(5)
switched shunt adjustment flag (use
switched shunt adjustment option setting by
default)
OPTIONS(5) = 0
disable
OPTIONS(5) = 1
enable
OPTIONS(5) = 2
enable continuous mode, disable discrete
mode
OPTIONS(6)
flat start flag (0 by default)
OPTIONS(6) = 0
do not flat start
OPTIONS(6) = 1
flat start
OPTIONS(6) = 2
flat start, then estimate voltage magnitudes
OPTIONS(6) = 3
flat start, then estimate voltage phase angles
OPTIONS(6) = 4
flat start, then estimate voltage magnitudes
and phase angles
OPTIONS(7)
var limit flag (99 by default)
OPTIONS(7) = 0
apply var limits immediately
OPTIONS(7) > 0
apply var limits on iteration n (or sooner if
mismatch gets small)
OPTIONS(7) = -1
ignore var limits
OPTIONS(8)
non-divergent solution flag (use non-diver-
gent solution option setting by default)
OPTIONS(8) = 0
disable
OPTIONS(8) = 1
enable
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
invalid OPTIONS value
IERR = 2
prerequisite requirements for API are not met

---

## GIC_PURG

**Python syntax**: `ierr = gic_purg()`

Use this API to purge all GIC data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_PURG
Python command syntax:
ierr = gic_purg()
Fortran command syntax:
CALL GIC_PURG(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_READ

**Python syntax**: `ierr = gic_read(rfile)`

Use this API to read GIC Data Text (.gic) File into the working case memory.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_READ RFILE
Python command syntax:
ierr = gic_read(rfile)
Fortran command syntax:
CALL GIC_READ(RFILE, IERR)
Where:
Character*260 RFILE
GIC Data File name (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
error opening file
IERR = 2
prerequisite requirements for API are not met

---

## GIC_READ_EFIELD_GRID

**Python syntax**: `ierr = gic_read_efield_grid(ftyp, fnam)`

Use this API to read Geoelectric Efield Grid Data File into the working case memory.
This API routine was first introduced in release 34.8.0 and 35.1.0.
Batch command syntax:
BAT_GIC_READ_EFIELD_GRID FTYP, FNAM
Python command syntax:
ierr = gic_read_efield_grid(ftyp, fnam)
Fortran command syntax:
CALL GIC_READ_EFIELD_GRID(FTYP, FNAM, IERR)
Where:
Integer FTYP
File format type (input; 0 by default).
FTYP = 0
csv format, column order: latitude (deg), lon-
gitude (deg), Ee (V/km), En (V/km)
FTYP = 1
USGS json format [coordinates [lon, lat] in
deg, Ex(=En) and Ey(=Ee) in mV/km
Character*260 FNAM
Efield Grid Data File name (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met
IERR = 2
error opening Efield Grid data file
IERR = 3
error reading Efield Grid data file

---

## GIC_THERMAL_IMPACT

**Python syntax**: `ierr = gic_thermal_impact(gicearg, gicnarg, xmerlbl, gictfarg)`

This API routine is obsolete. It has been replaced by the API routine  gic_thermal_impact_1 .
Use this API to calculate Transformer Thermal Impact assessement GIC(t) curve using specified effective
Eastward GIC(E) and Nortward GIC(N) for one specific transformer. The geoelectric field waveshape used
could be NERC TPL-007-2 Benchmark event, NERC TPL-007-2 Supplemental event or User specified event.
This API routine was first introduced in release 33.10.0 and 34.2.0.
Batch command syntax:
BAT_GIC_THERMAL_IMPACT GICEARG, GICNARG, XMERLBL, GICTFARG
Python command syntax:
ierr = gic_thermal_impact(gicearg, gicnarg, xmerlbl, gictfarg)
Fortran command syntax:
CALL GIC_THERMAL_IMPACT(GICEARG, GICNARG, XMERLBL, GICTFARG, IERR)
Where:
Real GICEARG
Transfomer effective per phase GIC due to Eastward geoelectic field,
GIC(E) due to Ee=1 V/km and En=0, with alpha and beta factors ap-
plied (input; 0 by default).
Real GICNARG
Transfomer effective per phase GIC due to Northward geoelectic
field, GIC(N) due to En=1 V/km and Ee=0, with alpha and beta factors
applied (input; 0 by default).
Character*40 XMERLBL
Transfomer Name (input; '' by default).
Character*260 GICTFARG
Transformer Thermal Analysis GIC(t) CSV file (output) (input; '' by de-
fault).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
No or invalid GICEARG value provided
IERR = 1
No or invalid GICNARG value provided
IERR = 3
No GMD Event EE(t) and EN(t) data available
IERR = 4
Error opening GIC(t) File

---

## GIC_THERMAL_IMPACT_1

**Python syntax**: `ierr = gic_thermal_impact_1(gicearg, gicnarg, xmerlbl, gictfarg, ievt)`

Use this API to calculate Transformer Thermal Impact assessement GIC(t) curve using specified effective
Eastward GIC(E) and Nortward GIC(N) for one specific transformer. The geoelectric field waveshape used
could be NERC TPL-007 Benchmark event, NERC TPL-007 Supplemental event or User specified event.
This API routine was first introduced in release 34.8.0 and 35.1.0.
Batch command syntax:
BAT_GIC_THERMAL_IMPACT_1 GICEARG, GICNARG, XMERLBL, GICTFARG IEVT
Python command syntax:
ierr = gic_thermal_impact_1(gicearg, gicnarg, xmerlbl, gictfarg, ievt)
Fortran command syntax:
CALL GIC_THERMAL_IMPACT_1(GICEARG, GICNARG, XMERLBL, GICTFARG, IEVT, IERR)
Where:
Real GICEARG
Transfomer effective per phase GIC due to Eastward geoelectic field,
GIC(E) due to Ee=1 V/km and En=0, with alpha and beta factors ap-
plied (input; 0 by default).
Real GICNARG
Transfomer effective per phase GIC due to Northward geoelectic
field, GIC(N) due to En=1 V/km and Ee=0, with alpha and beta factors
applied (input; 0 by default).
Character*40 XMERLBL
Transfomer Name (input; '' by default).
Character*260 GICTFARG
Transformer Thermal Analysis GIC(t) CSV file (output) (input; '' by de-
fault).
Integer IEVT
GMD Event Type (input; 0 by default).
IEVT = 0
TPL-007 Benchmark or User Specified Refer-
ence GMD Event
IEVT = 1
TPL-007 Supplemental GMD Event
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
No or invalid GICEARG value provided
IERR = 1
No or invalid GICNARG value provided
IERR = 3
No GMD Event EE(t) and EN(t) data available
IERR = 4
Error opening GIC(t) File
IERR = 5
No or invalid IEVT value provided

---

## GIC_WRITE

**Python syntax**: `ierr = gic_write(rfile)`

Use this API to write working case GIC Data to text (.gic) file.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_WRITE RFILE
Python command syntax:
ierr = gic_write(rfile)
Fortran command syntax:
CALL GIC_WRITE(RFILE, IERR)
Where:
Character*260 RFILE
GIC Data File name (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
error opening file
IERR = 2
prerequisite requirements for API are not met

---

## GIC_WRITE_STN

**Python syntax**: `ierr = gic_write_stn(rfile)`

Use this API to write working case GIC Data to text (.gic) file version 4 that has substation data.
This API routine was first introduced in release 35.0.0.
Batch command syntax:
BAT_GIC_WRITE_STN RFILE
Python command syntax:
ierr = gic_write_stn(rfile)
Fortran command syntax:
CALL GIC_WRITE_STN(RFILE, IERR)
Where:
Character*260 RFILE
GIC Data File name (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
error opening file
IERR = 2
prerequisite requirements for API are not met
GIC Operation APIs contains API routines corresponding to the operational functions of the GIC features of
PSS®E.

---

## GIC_2TDC

**Python syntax**: `ierr = gic_2tdc(name,bus,ckt,realar)`

6.2. GIC Data
Use this API to modify or add new two terminal dc GIC shunt data to the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_2TDC NAME BUS CKT REALAR(1) REALAR(2)
Python command syntax:
ierr = gic_2tdc(name,bus,ckt,realar)
Fortran command syntax:
CALL GIC_2TDC(NAME,BUS,CKT,REALAR,IERR)
Where:
Character*12 NAME
DC line name, must exist in the working case (input; no default al-
lowed).
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
GIC DC shunt circuit identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
DC resistance in ohms/phase. R must be > 0.
When R is not specified or R=0, two terminal
dc shunt is ignored in DC network. (alias is r)
(0.0 by default)
REALAR(2)
Grounding DC resistance in ohms/phase.
When RG is not specified or RG=0, two ter-
minal dc is treated as solidly grounded when
part of DC network. (alias is rg) (0.0 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_2TDC_CHNG

**Python syntax**: `ierr = gic_2tdc_chng(name,bus,ckt,realar)`

Use this API to modify new two terminal dc GIC shunt data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_2TDC_CHNG NAME BUS CKT REALAR(1) REALAR(2)
Python command syntax:
ierr = gic_2tdc_chng(name,bus,ckt,realar)
Fortran command syntax:
CALL GIC_2TDC_CHNG(NAME,BUS,CKT,REALAR,IERR)
Where:
Character*12 NAME
DC line name, must exist in the working case (input; no default al-
lowed).
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
GIC DC shunt circuit identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
DC resistance in ohms/phase. R must be > 0.
When R is not specified or R=0, two terminal
dc shunt is ignored in DC network. (alias is r)
(0.0 by default)
REALAR(2)
Grounding DC resistance in ohms/phase.
When RG is not specified or RG=0, two ter-
minal dc is treated as solidly grounded when
part of DC network. (alias is rg) (0.0 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_2TDC_PURG

**Python syntax**: `ierr = gic_2tdc_purg(name,bus,ckt)`

Use this API to purge new two terminal dc GIC shunt data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_2TDC_PURG NAME BUS CKT
Python command syntax:
ierr = gic_2tdc_purg(name,bus,ckt)
Fortran command syntax:
CALL GIC_2TDC_PURG(NAME,BUS,CKT,IERR)
Where:
Character*12 NAME
DC line name, must exist in the working case (input; no default al-
lowed).
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
GIC DC shunt circuit identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_BRN

**Python syntax**: `ierr = gic_brn(ibus,jbus,ckt,realar)`

Use this API to modify or add new GIC branch data to the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_BRN IBUS JBUS CKT REALAR(1)..REALAR(5)
Python command syntax:
ierr = gic_brn(ibus,jbus,ckt,realar)
Fortran command syntax:
CALL GIC_BRN(IBUS,JBUS,CKT,REALAR,IERR)
Where:
Integer IBUS
From bus number of the branch as in the working case. (input; no de-
fault allowed).
Integer JBUS
To bus number of the branch as in the working case. (input; no de-
fault allowed).
Character*2 CKT
branch circuit identifier (input; '1' by default).
Real REALAR (5)
array of 5 elements specifying (input).
REALAR(1)
DC resistance of the branch in ohms/phase.
When RBRN is not specified, working case re-
sistance is used to determine RBRN. (alias is
rbrn) (0.0 by default)
REALAR(2)
Real part of total branch GMD-induced geo-
electric field in volts. When INDVP is not
specified, it is calculated as per GMD event.
(alias is indvp) (no default allowed)
REALAR(3)
Imaginary part of total branch GMD-induced
geoelectric field in volts. When INDVP is not
specified, it is calculated as per GMD event.
(alias is indvq) (no default allowed)
REALAR(4)
DC resistance in ohms/phase of the line
shunt at bus IBUS end of the branch. When
RLNSHI=0.0 or not specified, there is no
ground path this line shunt in DC network.
(alias is rlnshi) (0.0 by default)
REALAR(5)
DC resistance in ohms/phase of the line
shunt at bus JBUS end of the branch. When
RLNSHJ=0.0 or not specified, there is no
ground path this line shunt in DC network.
(alias is rlnshj) (0.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_BRN_CHNG

**Python syntax**: `ierr = gic_brn_chng(ibus,jbus,ckt,realar)`

Use this API to modify new GIC branch data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_BRN_CHNG IBUS JBUS CKT REALAR(1)..REALAR(5)
Python command syntax:
ierr = gic_brn_chng(ibus,jbus,ckt,realar)
Fortran command syntax:
CALL GIC_BRN_CHNG(IBUS,JBUS,CKT,REALAR,IERR)
Where:
Integer IBUS
From bus number of the branch as in the working case. (input; no de-
fault allowed).
Integer JBUS
To bus number of the branch as in the working case. (input; no de-
fault allowed).
Character*2 CKT
branch circuit identifier (input; '1' by default).
Real REALAR (5)
array of 5 elements specifying (input).
REALAR(1)
DC resistance of the branch in ohms/phase.
When RBRN is not specified, working case re-
sistance is used to determine RBRN. (alias is
rbrn) (0.0 by default)
REALAR(2)
Real part of total branch GMD-induced geo-
electric field in volts. When INDVP is not
specified, it is calculated as per GMD event.
(alias is indvp) (no default allowed)
REALAR(3)
Imaginary part of total branch GMD-induced
geoelectric field in volts. When INDVP is not
specified, it is calculated as per GMD event.
(alias is indvq) (no default allowed)
REALAR(4)
DC resistance in ohms/phase of the line
shunt at bus IBUS end of the branch. When
RLNSHI=0.0 or not specified, there is no
ground path this line shunt in DC network.
(alias is rlnshi) (0.0 by default)
REALAR(5)
DC resistance in ohms/phase of the line
shunt at bus JBUS end of the branch. When
RLNSHJ=0.0 or not specified, there is no
ground path this line shunt in DC network.
(alias is rlnshj) (0.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_BRN_PURG

**Python syntax**: `ierr = gic_brn_purg(ibus,jbus,ckt)`

Use this API to purge GIC branch data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_BRN_PURG IBUS JBUS CKT
Python command syntax:
ierr = gic_brn_purg(ibus,jbus,ckt)
Fortran command syntax:
CALL GIC_BRN_PURG(IBUS,JBUS,CKT,IERR)
Where:
Integer IBUS
From bus number of the branch as in the working case. (input; no de-
fault allowed).
Integer JBUS
To bus number of the branch as in the working case. (input; no de-
fault allowed).
Character*2 CKT
branch circuit identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_EARTH1D_USR

**Python syntax**: `ierr = gic_earth1d_usr(name,desc,realar,layers,rho,thickness)`

Use this API to modify or add new GIC User 1D Earth Model data to the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_EARTH1D_USR NAME DESC REALAR(1) REALAR(2) LAYERS RHO(1)..RHO(N)
THICKNESS(1)..THICKNESS(N)
Python command syntax:
ierr = gic_earth1d_usr(name,desc,realar,layers,rho,thickness)
Fortran command syntax:
CALL GIC_EARTH1D_USR(NAME,DESC,REALAR,LAYERS,RHO,THICKNESS,IERR)
Where:
Character*32 NAME
1D Earth Model name. The non-blank alphanumeric identifier as-
signed to earth model. The name should be unique and different
than standard earth model names defined in TPL-007. (input; no de-
fault allowed).
Character*32 DESC
Earth Model description. It is used for information purpose only.. (in-
put; blank).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
Benchmark event scaling factor (alias is beta)
(1.0 by default)
REALAR(2)
Supplemental event scaling factor (alias is
betas) (1.0 by default)
Integer LAYERS
number of layers of earth model rho and thickness (input; no default
allowed).
Real RHO (layers)
array of 'layers' values specifying earth model layer resistivity in ohm-
m. All values must be > 0. (input; no default allowed).
Real THICKNESS (layers)
array of 'layers' values specifying earth model layer thickness in km.
All values must be > 0 except last layer. The last layer thickness is in-
finity, specified as any number < 0. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_EARTH1D_USR_CHNG

**Python syntax**: `ierr = gic_earth1d_usr_chng(name,desc,realar,layers,rho,thickness)`

Use this API to modify GIC User 1D Earth Model data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_EARTH1D_USR_CHNG NAME DESC REALAR(1) REALAR(2) LAYERS
RHO(1)..RHO(N) THICKNESS(1)..THICKNESS(N)
Python command syntax:
ierr = gic_earth1d_usr_chng(name,desc,realar,layers,rho,thickness)
Fortran command syntax:
CALL GIC_EARTH1D_USR_CHNG(NAME,DESC,REALAR,LAYERS,RHO,THICKNESS,IERR)
Where:
Character*32 NAME
1D Earth Model name. The non-blank alphanumeric identifier as-
signed to earth model. The name should be unique and different
than standard earth model names defined in TPL-007. (input; no de-
fault allowed).
Character*32 DESC
Earth Model description. It is used for information purpose only.. (in-
put; blank).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
Benchmark event scaling factor (alias is beta)
(1.0 by default)
REALAR(2)
Supplemental event scaling factor (alias is
betas) (1.0 by default)
Integer LAYERS
number of layers of earth model rho and thickness (input; no default
allowed).
Real RHO (layers)
array of 'layers' values specifying earth model layer resistivity in ohm-
m. All values must be > 0. (input; no default allowed).
Real THICKNESS (layers)
array of 'layers' values specifying earth model layer thickness in km.
All values must be > 0 except last layer. The last layer thickness is in-
finity, specified as any number < 0. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_FACTS

**Python syntax**: `ierr = gic_facts(name,bus,ckt,realar)`

Use this API to modify or add new FACTS device GIC shunt data to the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_FACTS NAME BUS CKT REALAR(1) REALAR(2)
Python command syntax:
ierr = gic_facts(name,bus,ckt,realar)
Fortran command syntax:
CALL GIC_FACTS(NAME,BUS,CKT,REALAR,IERR)
Where:
Character*12 NAME
FACTS device name, must exist in the working case (input; no default
allowed).
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
GIC DC shunt circuit identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
DC resistance in ohms/phase. R must be > 0.
When R is not specified or R=0, FACTS device
shunt is ignored in DC network. (alias is r)
(0.0 by default)
REALAR(2)
Grounding DC resistance in ohms/phase.
When RG is not specified or RG=0, FACTS de-
vice is treated as solidly grounded when part
of DC network. (alias is rg) (0.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_FACTS_CHNG

**Python syntax**: `ierr = gic_facts_chng(name,bus,ckt,realar)`

Use this API to modify new FACTS device GIC shunt data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_FACTS_CHNG NAME BUS CKT REALAR(1) REALAR(2)
Python command syntax:
ierr = gic_facts_chng(name,bus,ckt,realar)
Fortran command syntax:
CALL GIC_FACTS_CHNG(NAME,BUS,CKT,REALAR,IERR)
Where:
Character*12 NAME
FACTS device name, must exist in the working case (input; no default
allowed).
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
GIC DC shunt circuit identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
DC resistance in ohms/phase. R must be > 0.
When R is not specified or R=0, FACTS device
shunt is ignored in DC network. (alias is r)
(0.0 by default)
REALAR(2)
Grounding DC resistance in ohms/phase.
When RG is not specified or RG=0, FACTS de-
vice is treated as solidly grounded when part
of DC network. (alias is rg) (0.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_FACTS_PURG

**Python syntax**: `ierr = gic_facts_purg(name,bus,ckt)`

Use this API to purge new FACTS device GIC shunt data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_FACTS_PURG NAME BUS CKT
Python command syntax:
ierr = gic_facts_purg(name,bus,ckt)
Fortran command syntax:
CALL GIC_FACTS_PURG(NAME,BUS,CKT,IERR)
Where:
Character*12 NAME
FACTS device name, must exist in the working case (input; no default
allowed).
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
GIC DC shunt circuit identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_FXSH

**Python syntax**: `ierr = gic_fxsh(bus,ckt,realar)`

Use this API to modify or add new fixed shunt GIC shunt data to the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_FXSH BUS CKT REALAR(1) REALAR(2)
Python command syntax:
ierr = gic_fxsh(bus,ckt,realar)
Fortran command syntax:
CALL GIC_FXSH(BUS,CKT,REALAR,IERR)
Where:
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
circuit identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
DC resistance in ohms/phase. R must be > 0.
When R is not specified or R=0, fixed shunt is
ignored in DC network. (alias is r) (0.0 by de-
fault)
REALAR(2)
Grounding DC resistance in ohms/phase.
When RG is not specified or RG=0, fixed
shunt is treated as solidly grounded when
part of DC network. (alias is rg) (0.0 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_FXSH_CHNG

**Python syntax**: `ierr = gic_fxsh_chng(bus,ckt,realar)`

Use this API to modify fixed shunt GIC shunt data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_FXSH_CHNG BUS CKT REALAR(1) REALAR(2)
Python command syntax:
ierr = gic_fxsh_chng(bus,ckt,realar)
Fortran command syntax:
CALL GIC_FXSH_CHNG(BUS,CKT,REALAR,IERR)
Where:
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
circuit identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
DC resistance in ohms/phase. R must be > 0.
When R is not specified or R=0, fixed shunt is
ignored in DC network. (alias is r) (0.0 by de-
fault)
REALAR(2)
Grounding DC resistance in ohms/phase.
When RG is not specified or RG=0, fixed
shunt is treated as solidly grounded when
part of DC network. (alias is rg) (0.0 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_FXSH_PURG

**Python syntax**: `ierr = gic_fxsh_purg(bus,ckt)`

Use this API to purge fixed shunt GIC shunt data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_FXSH_PURG BUS CKT
Python command syntax:
ierr = gic_fxsh_purg(bus,ckt)
Fortran command syntax:
CALL GIC_FXSH_PURG(BUS,CKT,IERR)
Where:
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
circuit identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_LOAD

**Python syntax**: `ierr = gic_load(bus,ckt,realar)`

Use this API to modify or add new load GIC shunt data to the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_LOAD BUS CKT REALAR(1) REALAR(2)
Python command syntax:
ierr = gic_load(bus,ckt,realar)
Fortran command syntax:
CALL GIC_LOAD(BUS,CKT,REALAR,IERR)
Where:
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
circuit identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
DC resistance in ohms/phase. R must be > 0.
When R is not specified or R=0, fixed shunt is
ignored in DC network. (alias is r) (0.0 by de-
fault)
REALAR(2)
Grounding DC resistance in ohms/phase.
When RG is not specified or RG=0, fixed
shunt is treated as solidly grounded when
part of DC network. (alias is rg) (0.0 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_LOAD_CHNG

**Python syntax**: `ierr = gic_load_chng(bus,ckt,realar)`

Use this API to modify load GIC shunt data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_LOAD_CHNG BUS CKT REALAR(1) REALAR(2)
Python command syntax:
ierr = gic_load_chng(bus,ckt,realar)
Fortran command syntax:
CALL GIC_LOAD_CHNG(BUS,CKT,REALAR,IERR)
Where:
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
circuit identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
DC resistance in ohms/phase. R must be > 0.
When R is not specified or R=0, fixed shunt is
ignored in DC network. (alias is r) (0.0 by de-
fault)
REALAR(2)
Grounding DC resistance in ohms/phase.
When RG is not specified or RG=0, fixed
shunt is treated as solidly grounded when
part of DC network. (alias is rg) (0.0 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_LOAD_PURG

**Python syntax**: `ierr = gic_load_purg(bus,ckt)`

Use this API to purge load GIC shunt data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_LOAD_PURG BUS CKT
Python command syntax:
ierr = gic_load_purg(bus,ckt)
Fortran command syntax:
CALL GIC_LOAD_PURG(BUS,CKT,IERR)
Where:
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
circuit identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_MTDC

**Python syntax**: `ierr = gic_mtdc(name,bus,ckt,realar)`

Use this API to modify or add new multi terminal dc GIC shunt data to the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_MTDC NAME BUS CKT REALAR(1) REALAR(2)
Python command syntax:
ierr = gic_mtdc(name,bus,ckt,realar)
Fortran command syntax:
CALL GIC_MTDC(NAME,BUS,CKT,REALAR,IERR)
Where:
Character*12 NAME
mtdc line name, must exist in the working case (input; no default al-
lowed).
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
GIC DC shunt circuit identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
DC resistance in ohms/phase. R must be > 0.
When R is not specified or R=0, multi termi-
nal dc shunt is ignored in DC network. (alias
is r) (0.0 by default)
REALAR(2)
Grounding DC resistance in ohms/phase.
When RG is not specified or RG=0, multi ter-
minal dc is treated as solidly grounded when
part of DC network. (alias is rg) (0.0 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_MTDC_CHNG

**Python syntax**: `ierr = gic_mtdc_chng(name,bus,ckt,realar)`

Use this API to modify new multi terminal dc GIC shunt data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_MTDC_CHNG NAME BUS CKT REALAR(1) REALAR(2)
Python command syntax:
ierr = gic_mtdc_chng(name,bus,ckt,realar)
Fortran command syntax:
CALL GIC_MTDC_CHNG(NAME,BUS,CKT,REALAR,IERR)
Where:
Character*12 NAME
mtdc line name, must exist in the working case (input; no default al-
lowed).
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
GIC DC shunt circuit identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
DC resistance in ohms/phase. R must be > 0.
When R is not specified or R=0, multi termi-
nal dc shunt is ignored in DC network. (alias
is r) (0.0 by default)
REALAR(2)
Grounding DC resistance in ohms/phase.
When RG is not specified or RG=0, multi ter-
minal dc is treated as solidly grounded when
part of DC network. (alias is rg) (0.0 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_MTDC_PURG

**Python syntax**: `ierr = gic_mtdc_purg(name,bus,ckt)`

Use this API to purge new multi terminal dc GIC shunt data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_MTDC_PURG NAME BUS CKT
Python command syntax:
ierr = gic_mtdc_purg(name,bus,ckt)
Fortran command syntax:
CALL GIC_MTDC_PURG(NAME,BUS,CKT,IERR)
Where:
Character*12 NAME
mtdc line name, must exist in the working case (input; no default al-
lowed).
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
GIC DC shunt circuit identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_SUBSTN

**Python syntax**: `ierr = gic_substn(subnum,realar,charar,earthmdl)`

Use this API to modify or add new GIC sub station data to the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_SUBSTN SUBNUM REALAR(1) CHARAR(1) EARTHMDL
Python command syntax:
ierr = gic_substn(subnum,realar,charar,earthmdl)
Fortran command syntax:
CALL GIC_SUBSTN(SUBNUM,REALAR,CHARAR,EARTHMDL,IERR)
Where:
Integer SUBNUM
sub station number (input; no default allowed).
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
Substation grounding DC resistance in ohms.
For ungrounded substation RG <=0 or RG
>=99 (alias is rg) (0.1 by default)
Character*40 CHARAR (1)
array of 1 elements specifying (input).
CHARAR(1)
Method used to specify RG value, RGFLAG
may be up to 40 characters. It is used for in-
formational purposes only. (alias is rgflag)
Character*32 EARTHMDL
sub station earth conductivity model name (input; '' by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_SUBSTN_CHNG

**Python syntax**: `ierr = gic_substn_chng(subnum,realar,charar,earthmdl)`

Use this API to modify GIC sub station data to the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_SUBSTN_CHNG SUBNUM REALAR(1) CHARAR(1) EARTHMDL
Python command syntax:
ierr = gic_substn_chng(subnum,realar,charar,earthmdl)
Fortran command syntax:
CALL GIC_SUBSTN_CHNG(SUBNUM,REALAR,CHARAR,EARTHMDL,IERR)
Where:
Integer SUBNUM
sub station number (input; no default allowed).
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
Substation grounding DC resistance in ohms.
For ungrounded substation RG <=0 or RG
>=99 (alias is rg) (0.1 by default)
Character*40 CHARAR (1)
array of 1 elements specifying (input).
CHARAR(1)
Method used to specify RG value, RGFLAG
may be up to 40 characters. It is used for in-
formational purposes only. (alias is rgflag)
Character*32 EARTHMDL
sub station earth conductivity model name (input; '' by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_SUBSTN_PURG

**Python syntax**: `ierr = gic_substn_purg(subnum)`

Use this API to purge GIC sub station data to the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_SUBSTN_PURG SUBNUM
Python command syntax:
ierr = gic_substn_purg(subnum)
Fortran command syntax:
CALL GIC_SUBSTN_PURG(SUBNUM,IERR)
Where:
Integer SUBNUM
sub station number (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_SWSH

**Python syntax**: `ierr = gic_swsh(bus,ckt,realar)`

Use this API to modify or add new GIC switched shunt data to the working case. Use this when switched
shunt is described by the bus number and its circuit identifier.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_SWSH BUS CKT REALAR(1) REALAR(2)
Python command syntax:
ierr = gic_swsh(bus,ckt,realar)
Fortran command syntax:
CALL GIC_SWSH(BUS,CKT,REALAR,IERR)
Where:
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
circuit identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
DC resistance in ohms/phase. R must be >
0. When R is not specified or R=0, switched
shunt is ignored in DC network. (alias is r)
(0.0 by default)
REALAR(2)
Grounding DC resistance in ohms/phase.
When RG is not specified or RG=0, switched
shunt is treated as solidly grounded when
part of DC network. (alias is rg) (0.0 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_SWSH_CHNG

**Python syntax**: `ierr = gic_swsh_chng(bus,ckt,realar)`

Use this API to modify GIC switched shunt data from the working case. Use this when switched shunt is de-
scribed by the bus number and its circuit identifier.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_SWSH_CHNG BUS CKT REALAR(1) REALAR(2)
Python command syntax:
ierr = gic_swsh_chng(bus,ckt,realar)
Fortran command syntax:
CALL GIC_SWSH_CHNG(BUS,CKT,REALAR,IERR)
Where:
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
circuit identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
DC resistance in ohms/phase. R must be >
0. When R is not specified or R=0, switched
shunt is ignored in DC network. (alias is r)
(0.0 by default)
REALAR(2)
Grounding DC resistance in ohms/phase.
When RG is not specified or RG=0, switched
shunt is treated as solidly grounded when
part of DC network. (alias is rg) (0.0 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_SWSH_PURG

**Python syntax**: `ierr = gic_swsh_purg(bus,ckt)`

Use this API to purge GIC switched shunt data from the working case. Use this when switched shunt is de-
scribed by the bus number and its circuit identifier.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_SWSH_PURG BUS CKT
Python command syntax:
ierr = gic_swsh_purg(bus,ckt)
Fortran command syntax:
CALL GIC_SWSH_PURG(BUS,CKT,IERR)
Where:
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
circuit identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_TRN

**Python syntax**: `ierr = gic_trn(ibus,jbus,kbus,ckt,intgar,realar,vecgrp)`

Use this API to modify or add new GIC transformer data to the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_TRN IBUS JBUS KBUS CKT INTGAR(1)..INTGAR(5) REALAR(1)..REALAR(7)
VECGRP
Python command syntax:
ierr = gic_trn(ibus,jbus,kbus,ckt,intgar,realar,vecgrp)
Fortran command syntax:
CALL GIC_TRN(IBUS,JBUS,KBUS,CKT,INTGAR,REALAR,VECGRP,IERR)
Where:
Integer IBUS
The bus number of the bus to which Winding 1 is connected. It must
be same Winding 1 bus of the same transformer in the working case.
(input; no default allowed).
Integer JBUS
The bus number of the bus to which Winding 2 is connected. It must
be same Winding 2 bus of the same transformer in the working case.
(input; no default allowed).
Integer KBUS
The bus number of the bus to which Winding 3 is connected. It must
be same Winding 3 bus of the same transformer in the working case.
KBUS=0 for two winding transformers. No default allowed for three
winding transformers. (input; 0 by default).
Character*2 CKT
transformer circuit identifier (input; '1' by default).
Integer INTGAR (5)
array of 5 elements specifying (input).
INTGAR(1)
GIC blocking device in neutral of Winding 1.
For an auto-transformers, if either BDI=1 or
BDJ=1, that auto-transformer is treated as if
it has GIC blocking device present. (alias is
bdi) (0 by default)
INTGAR(1) = 0
no GIC blocking device present
INTGAR(1) = 1
GIC blocking device present
INTGAR(2)
GIC blocking device in neutral of Winding 2.
For an auto-transformers, if either BDI=1 or
BDJ=1, that auto-transformer is treated as if
it has GIC blocking device present. (alias is
bdj) (0 by default)
INTGAR(2) = 0
no GIC blocking device present
INTGAR(2) = 1
GIC blocking device present
INTGAR(3)
GIC blocking device in neutral of Winding 3.
(alias is bdk) (0 by default)
INTGAR(3) = 0
no GIC blocking device present
INTGAR(3) = 1
GIC blocking device present
INTGAR(4)
Number of cores in transformer core design.
This information is used to calculate trans-
former reactive power loss from GIC flowing
its winding. (alias is core) (0 by default)
INTGAR(4) = -1
three phase shell form
INTGAR(4) = 0
unknown core design
INTGAR(4) = 1
single phase core
INTGAR(4) = 3
three phase 3-legged core form
INTGAR(4) = 5
three phase 5-legged core form
INTGAR(5)
Model transformer as T-model in GIC DC Net-
work (alias is tmodel) (0 by default)
INTGAR(5) = 0
two/three/auto transformer model as defined
by its vector group
INTGAR(5) = 1
transformer as T-model in DC network
Real REALAR (7)
array of 7 elements specifying (input).
REALAR(1)
DC resistance of Winding 1 in ohms/phase.
When WRI is not specified, working case re-
sistance is used to determine WRI. (alias is
wri) (0.0 by default)
REALAR(2)
DC resistance of Winding 2 in ohms/phase.
When WRJ is not specified, working case re-
sistance is used to determine WRJ. (alias is
wrj) (0.0 by default)
REALAR(3)
DC resistance of Winding 2 in ohms/phase.
When WRK is not specified, working case re-
sistance is used to determine WRK. (alias is
wrk) (0.0 by default)
REALAR(4)
Factor to calculate transformer reactive
power loss from the GIC flow in its winding
(MVAR/AMP) (alias is kfactor) (0.0 by default)
REALAR(5)
Winding 1 grounding DC resistance in ohms.
When GRDWRI=0.0, there is no grounding
resistance and winding is solidly grounded.
(alias is grdwri) (0.0 by default)
REALAR(6)
Winding 2 grounding DC resistance in ohms.
When GRDWRJ=0.0, there is no grounding
resistance and winding is solidly grounded.
(alias is grdwrj) (0.0 by default)
REALAR(7)
Winding 3 grounding DC resistance in ohms.
When GRDWRK=0.0, there is no grounding
resistance and winding is solidly grounded.
(alias is grdwrk) (0.0 by default)
Character*12 VECGRP
Alphanumeric identifier specifying vector group based on trans-
former winding connections and phase angles. When vector group is
blank, its value is taken form power flow data. (input; '' by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_TRN_CHNG

**Python syntax**: `ierr = gic_trn_chng(ibus,jbus,kbus,ckt,intgar,realar,vecgrp)`

Use this API to modify GIC transformer data to the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_TRN_CHNG IBUS JBUS KBUS CKT INTGAR(1)..INTGAR(5)
REALAR(1)..REALAR(7) VECGRP
Python command syntax:
ierr = gic_trn_chng(ibus,jbus,kbus,ckt,intgar,realar,vecgrp)
Fortran command syntax:
CALL GIC_TRN_CHNG(IBUS,JBUS,KBUS,CKT,INTGAR,REALAR,VECGRP,IERR)
Where:
Integer IBUS
The bus number of the bus to which Winding 1 is connected. It must
be same Winding 1 bus of the same transformer in the working case.
(input; no default allowed).
Integer JBUS
The bus number of the bus to which Winding 2 is connected. It must
be same Winding 2 bus of the same transformer in the working case.
(input; no default allowed).
Integer KBUS
The bus number of the bus to which Winding 3 is connected. It must
be same Winding 3 bus of the same transformer in the working case.
KBUS=0 for two winding transformers. No default allowed for three
winding transformers. (input; 0 by default).
Character*2 CKT
transformer circuit identifier (input; '1' by default).
Integer INTGAR (5)
array of 5 elements specifying (input).
INTGAR(1)
GIC blocking device in neutral of Winding 1.
For an auto-transformers, if either BDI=1 or
BDJ=1, that auto-transformer is treated as if
it has GIC blocking device present. (alias is
bdi) (0 by default)
INTGAR(1) = 0
no GIC blocking device present
INTGAR(1) = 1
GIC blocking device present
INTGAR(2)
GIC blocking device in neutral of Winding 2.
For an auto-transformers, if either BDI=1 or
BDJ=1, that auto-transformer is treated as if
it has GIC blocking device present. (alias is
bdj) (0 by default)
INTGAR(2) = 0
no GIC blocking device present
INTGAR(2) = 1
GIC blocking device present
INTGAR(3)
GIC blocking device in neutral of Winding 3.
(alias is bdk) (0 by default)
INTGAR(3) = 0
no GIC blocking device present
INTGAR(3) = 1
GIC blocking device present
INTGAR(4)
Number of cores in transformer core design.
This information is used to calculate trans-
former reactive power loss from GIC flowing
its winding. (alias is core) (0 by default)
INTGAR(4) = -1
three phase shell form
INTGAR(4) = 0
unknown core design
INTGAR(4) = 1
single phase core
INTGAR(4) = 3
three phase 3-legged core form
INTGAR(4) = 5
three phase 5-legged core form
INTGAR(5)
Model transformer as T-model in GIC DC Net-
work (alias is tmodel) (0 by default)
INTGAR(5) = 0
two/three/auto transformer model as defined
by its vector group
INTGAR(5) = 1
transformer as T-model in DC network
Real REALAR (7)
array of 7 elements specifying (input).
REALAR(1)
DC resistance of Winding 1 in ohms/phase.
When WRI is not specified, working case re-
sistance is used to determine WRI. (alias is
wri) (0.0 by default)
REALAR(2)
DC resistance of Winding 2 in ohms/phase.
When WRJ is not specified, working case re-
sistance is used to determine WRJ. (alias is
wrj) (0.0 by default)
REALAR(3)
DC resistance of Winding 2 in ohms/phase.
When WRK is not specified, working case re-
sistance is used to determine WRK. (alias is
wrk) (0.0 by default)
REALAR(4)
Factor to calculate transformer reactive
power loss from the GIC flow in its winding
(MVAR/AMP) (alias is kfactor) (0.0 by default)
REALAR(5)
Winding 1 grounding DC resistance in ohms.
When GRDWRI=0.0, there is no grounding
resistance and winding is solidly grounded.
(alias is grdwri) (0.0 by default)
REALAR(6)
Winding 2 grounding DC resistance in ohms.
When GRDWRJ=0.0, there is no grounding
resistance and winding is solidly grounded.
(alias is grdwrj) (0.0 by default)
REALAR(7)
Winding 3 grounding DC resistance in ohms.
When GRDWRK=0.0, there is no grounding
resistance and winding is solidly grounded.
(alias is grdwrk) (0.0 by default)
Character*12 VECGRP
Alphanumeric identifier specifying vector group based on trans-
former winding connections and phase angles. When vector group is
blank, its value is taken form power flow data. (input; '' by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_TRN_PURG

**Python syntax**: `ierr = gic_trn_purg(ibus,jbus,kbus,ckt)`

Use this API to purge GIC transformer data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_TRN_PURG IBUS JBUS KBUS CKT
Python command syntax:
ierr = gic_trn_purg(ibus,jbus,kbus,ckt)
Fortran command syntax:
CALL GIC_TRN_PURG(IBUS,JBUS,KBUS,CKT,IERR)
Where:
Integer IBUS
The bus number of the bus to which Winding 1 is connected. It must
be same Winding 1 bus of the same transformer in the working case.
(input; no default allowed).
Integer JBUS
The bus number of the bus to which Winding 2 is connected. It must
be same Winding 2 bus of the same transformer in the working case.
(input; no default allowed).
Integer KBUS
The bus number of the bus to which Winding 3 is connected. It must
be same Winding 3 bus of the same transformer in the working case.
KBUS=0 for two winding transformers. No default allowed for three
winding transformers. (input; 0 by default).
Character*2 CKT
transformer circuit identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_VSCDC

**Python syntax**: `ierr = gic_vscdc(name,bus,ckt,realar)`

Use this API to modify or add new vscdc GIC shunt data to the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_VSCDC NAME BUS CKT REALAR(1) REALAR(2)
Python command syntax:
ierr = gic_vscdc(name,bus,ckt,realar)
Fortran command syntax:
CALL GIC_VSCDC(NAME,BUS,CKT,REALAR,IERR)
Where:
Character*12 NAME
vscdc line name, must exist in the working case (input; no default al-
lowed).
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
GIC DC shunt circuit identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
DC resistance in ohms/phase. R must be > 0.
When R is not specified or R=0, vscdc shunt is
ignored in DC network. (alias is r) (0.0 by de-
fault)
REALAR(2)
Grounding DC resistance in ohms/phase.
When RG is not specified or RG=0, vscdc is
treated as solidly grounded when part of DC
network. (alias is rg) (0.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_VSCDC_CHNG

**Python syntax**: `ierr = gic_vscdc_chng(name,bus,ckt,realar)`

Use this API to modify new vscdc GIC shunt data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_VSCDC_CHNG NAME BUS CKT REALAR(1) REALAR(2)
Python command syntax:
ierr = gic_vscdc_chng(name,bus,ckt,realar)
Fortran command syntax:
CALL GIC_VSCDC_CHNG(NAME,BUS,CKT,REALAR,IERR)
Where:
Character*12 NAME
vscdc line name, must exist in the working case (input; no default al-
lowed).
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
GIC DC shunt circuit identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying (input).
REALAR(1)
DC resistance in ohms/phase. R must be > 0.
When R is not specified or R=0, vscdc shunt is
ignored in DC network. (alias is r) (0.0 by de-
fault)
REALAR(2)
Grounding DC resistance in ohms/phase.
When RG is not specified or RG=0, vscdc is
treated as solidly grounded when part of DC
network. (alias is rg) (0.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## GIC_VSCDC_PURG

**Python syntax**: `ierr = gic_vscdc_purg(name,bus,ckt)`

Use this API to purge new vscdc GIC shunt data from the working case.
This API routine was first introduced in release 34.8.0.
Batch command syntax:
BAT_GIC_VSCDC_PURG NAME BUS CKT
Python command syntax:
ierr = gic_vscdc_purg(name,bus,ckt)
Fortran command syntax:
CALL GIC_VSCDC_PURG(NAME,BUS,CKT,IERR)
Where:
Character*12 NAME
vscdc line name, must exist in the working case (input; no default al-
lowed).
Integer BUS
base case bus number, must exist in the working case (input; no de-
fault allowed).
Character*2 CKT
GIC DC shunt circuit identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met
GIC Data Changing APIs contains API routines specific to adding, modifying, and deleting GIC data.
Chapter 7
Time Series Power Flow
This chapter describes the API routines used in PSS®E Time Series Power Flow.

---

