# Chapter 5. Harmonics

Total functions: 76

---

## HAR_ANALYSIS

**Python syntax**: `ierr = har_analysis(sid, all, intgar, realar, filear)`

5.1. Harmonics Operation
This API routine is obsolete. It has been replaced by the API routine  har_analysis_2 .
Use this API to run harmonics analysis.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_ANALYSIS SID ALL INTGAR REALAR FILEAR
Python command syntax:
ierr = har_analysis(sid, all, intgar, realar, filear)
Fortran command syntax:
CALL HAR_ANALYSIS(SID, ALL, INTGAR, REALAR, FILEAR, IERR)
Where:
Integer SID
a valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only buses in subsystem SID.
ALL = 1
process all buses.
Integer INTGAR (8)
array of 8 elements specifying Integer Argument Inputs(input).
INTGAR(1)
Analysis Option (alias is anaoptn) (0 by de-
fault)
INTGAR(1) = 0
Frequency scan, voltage and current distor-
tion calculations
INTGAR(1) = 1
Only frequency scan calculations
INTGAR(1) = 2
Only voltage and vurrent distortion calcula-
tions
INTGAR(2)
Transmission Line Model (alias is linmdl) (0
by default)
INTGAR(2) = 0
Nominal PI Line Model, no long line effects,
no skin effects
INTGAR(2) = 1
Distributed Parameter Line Model, long line
effects and skin effects modeled
INTGAR(2) = 2
Distributed Parameter Line Model, long line
effects modeled, but skin effects not mod-
eled
INTGAR(3)
Bus report option in distortion analysis. Note-
Frequency scan is always done for study
subsystem buses only. The distortion cal-
culations are done for these buses. (alias is
dstnbuop) (0 by default)
INTGAR(3) = 0
All buses in the case
INTGAR(3) = 1
Only study subsystem buses
INTGAR(4)
Report format option in distortion analysis
(alias is dstnrptop) (0 by default)
INTGAR(4) = 0
Report voltage and current Total Harmonic
Distortion (THD) Factors
INTGAR(4) = 1
Report THDs and current contributions
INTGAR(5)
Induction Machine Impedance Option. Note
- The zero sequence impedance data always
derived from sequence data. When sequence
data is not specified, they are treated as open
circuit. (alias is imachimpop) (0 by default)
INTGAR(5) = 0
Use positive sequence impedance derived
from power flow data
INTGAR(5) = 1
Use positive sequence impedance derived
from sequence data
INTGAR(6)
Two Terminal, VSC and Multi Terminal DC
equivalent Impedance Option in frequency
scan. Note - In distortion calculations, these
are represented by either harmonic current
sources when specified or equivalent imped-
ances. (alias is dcimpop) (0 by default)
INTGAR(6) = 0
Do not add equivalent impedance to admit-
tance matrix during frequency scan
INTGAR(6) = 1
Add equivalent impedance to admittance
matrix during frequency scan
INTGAR(7)
Triplen harmonics treatment option in distor-
tion calculations (alias is triplenop) (0 by de-
fault)
INTGAR(7) = 0
Ignore triplen harmonics
INTGAR(7) = 1
Consider triplen harmonics
INTGAR(8)
Generator Impedance Option. (alias is gen-
impop) (0 by default)
INTGAR(8) = 0
Use ZSORCE impedance from power flow da-
ta
INTGAR(8) = 1
Use subtransient impedance from sequence
data
INTGAR(8) = 2
Use transient impedance from sequence data
INTGAR(8) = 3
Use synchronous impedance from sequence
data
INTGAR(8) = 4
Use negative sequence impedance from se-
quence data
Real REALAR (3)
array of 3 elements specifying Real Argument Inputs(input).
REALAR(1)
Minimum Harmonic Order, must be >0. Spec-
ify hord_min=1.0 for fundamental frequen-
cy. When hord_min=0.0, hord_min is set to
hord_stp. (alias is hord_min) (0.0 by default)
REALAR(1) = 0.0
Use default
REALAR(1) > 0
Use specified
REALAR(2)
Maximum Harmonic Order, must be >0. A
frequency range upto 50th order harmon-
ics is used in typical power quality assess-
ments. When hord_max=0.0, hord_max is
set to hord_stp. (alias is hord_max) (50.0 by
default)
REALAR(2) = 0.0
Use default
REALAR(2) > 0
Use specified
REALAR(3)
Harmonic Order Step, must be >0. Specify
hord_stp=1.0 for scan in increments of base
power frequency. (alias is hord_stp) (0.1 by
default)
REALAR(3) = 0.0
Use default
REALAR(3) > 0
Use specified
Character*260 FILEAR (3)
array of 3 elements specifying File Argument Inputs(input).
FILEAR(1)
Harmonics Analysis Results Output file name
(.hrs). (alias is hrsfile) (blank by default)
FILEAR(1) = ' '
temporary file created
FILEAR(1) = nooutput no file created
FILEAR(2)
Harmonic Analysis Distortion Calculation Re-
port File Name (.txt). (alias is dstnfile) (blank
by default)
FILEAR(2) = ' '
report created in report window
FILEAR(2) = nooutput no report file created
FILEAR(3)
Harmonic Analysis Frequency Scan Res-
onance Report File Name (.txt). (alias is
resnfile) (blank by default)
FILEAR(3) = ' '
report created in report window
FILEAR(3) = nooutput no report file created
Integer IERR
error code (output).
IERR = 0
no error occurred

---

## HAR_ANALYSIS_2

**Python syntax**: `ierr = har_analysis_2(sid, all, intgar, realar, filear)`

Use this API to run harmonics analysis. Harmonics analysis is performed to calculate (1) frequency scan
(driving point impedance scan) and (2) voltage and current distortions due to harmonics sources. The
working case impedances are recalculated considering harmonics models of network elements and equip-
ment for specified harmonic order range and driving point impedances calculated at specifed buses. The
voltage and current distortions are calculated for all harmonic sources present.
This API routine was first introduced in release 35.6.0.
Batch command syntax:
BAT_HAR_ANALYSIS_2 SID ALL INTGAR REALAR FILEAR
Python command syntax:
ierr = har_analysis_2(sid, all, intgar, realar, filear)
Fortran command syntax:
CALL HAR_ANALYSIS_2(SID, ALL, INTGAR, REALAR, FILEAR, IERR)
Where:
Integer SID
a valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only buses in subsystem SID.
ALL = 1
process all buses.
Integer INTGAR (17)
array of 17 elements specifying Integer Argument Inputs(input).
INTGAR(1)
Frequency Scan option (alias is fscanoptn) (1
by default)
INTGAR(1) = 0
No
INTGAR(1) = 1
Yes, run frequency scan calculations
INTGAR(2)
Distortion Calculations option (alias is
dstnoptn) (1 by default)
INTGAR(2) = 0
No
INTGAR(2) = 1
Yes, run voltage and current distortion calcu-
lations
INTGAR(3)
Transmission Line Model (alias is linmdl) (0
by default)
INTGAR(3) = 0
Nominal PI Line Model, no long line effects,
no skin effects
INTGAR(3) = 1
Distributed Parameter Line Model, long line
effects and skin effects modeled
INTGAR(3) = 2
Distributed Parameter Line Model, long line
effects modeled, but skin effects not mod-
eled
INTGAR(4)
Bus report option in distortion analysis. Note-
Frequency scan is always done for study
subsystem buses only. The distortion cal-
culations are done for these buses. (alias is
dstnbuop) (0 by default)
INTGAR(4) = 0
All buses in the case
INTGAR(4) = 1
Only study subsystem buses
INTGAR(5)
Report format option in distortion analysis
(alias is dstnrptop) (0 by default)
INTGAR(5) = 0
Report voltage and current Total Harmonic
Distortion (THD) Factors
INTGAR(5) = 1
Report THDs and current contributions
INTGAR(6)
Induction Machine Impedance Option. Note
- The zero sequence impedance data always
derived from sequence data. When sequence
data is not specified, they are treated as open
circuit. (alias is imachimpop) (0 by default)
INTGAR(6) = 0
Use positive sequence impedance derived
from power flow data
INTGAR(6) = 1
Use positive sequence impedance derived
from sequence data
INTGAR(7)
Two Terminal, VSC and Multi Terminal DC
equivalent Impedance Option in frequency
scan. Note - In distortion calculations, these
are represented by either harmonic current
sources when specified or equivalent imped-
ances. (alias is dcimpop) (0 by default)
INTGAR(7) = 0
Do not add equivalent impedance to admit-
tance matrix during frequency scan
INTGAR(7) = 1
Add equivalent impedance to admittance
matrix during frequency scan
INTGAR(8)
Triplen harmonics treatment option in distor-
tion calculations (alias is triplenop) (0 by de-
fault)
INTGAR(8) = 0
Ignore triplen harmonics
INTGAR(8) = 1
Consider triplen harmonics
INTGAR(9)
Generator Impedance Option. (alias is gen-
impop) (0 by default)
INTGAR(9) = 0
Use ZSORCE impedance from power flow da-
ta
INTGAR(9) = 1
Use subtransient impedance from sequence
data
INTGAR(9) = 2
Use transient impedance from sequence data
INTGAR(9) = 3
Use synchronous impedance from sequence
data
INTGAR(9) = 4
Use negative sequence impedance from se-
quence data
INTGAR(10)
Harmonics Model Type Option (alias is mdlty-
pop) (0 by default)
INTGAR(10) = 0
Use Model Type as specified in Harmonics
Data File. When specified as inherit mod-
el type, use Model Type specified in API op-
tions.
INTGAR(10) = 1
Use Model Type specified in API options. The
Model Type specified in Harmoics Data File is
ignored.
INTGAR(11)
Load Model Type Option. (alias is load_mdl-
typ) (0 by default)
INTGAR(11) = 0
No frequency dependency, R and X used as
in power flow data. R stays constant, X reac-
tance changes per frequency.
INTGAR(11) = 1
Quality R constant (serial)
INTGAR(11) = 2
Quality X/R constant (serial)
INTGAR(11) = 3
Impedance characteristics
INTGAR(11) = 4
Quality X/R constant (parallel)
INTGAR(11) = 5
CIGRE Measurements model
INTGAR(11) = 6
Quality R constant (parallel)
INTGAR(11) = 7
IEEE Measurements model
INTGAR(11) = 8
IEEE RL Series Model
INTGAR(11) = 9
IEEE RL Parallel Model
INTGAR(11) = 10
Infinite, ignored in harmonics network
INTGAR(11) = 11
IEEE Skin Effect Model
INTGAR(11) = 12
IEEE Induction Motor Model
INTGAR(11) = 13
IEEE 2RL Parallel Model
INTGAR(11) = 14
CIGRE Passive Model
INTGAR(11) = 15
CIGRE Motive Model
INTGAR(11) = 16
Large Area Asynchronous Motor Model
INTGAR(12)
Generator Model Type Option. (alias is
gen_mdltyp) (0 by default)
INTGAR(12) = 0
No frequency dependency, R and X used as
in power flow data. R stays constant, X reac-
tance changes per frequency.
INTGAR(12) = 1
quality constant R series
INTGAR(12) = 2
quality constant X/R series (generator R
data if any, ignored and R calculated from
HQUALITY)
INTGAR(12) = 3
Impedance characteristics
INTGAR(12) = 4
Model 1 IEEE
INTGAR(12) = 5
Model 2 CIGRE Electra 167
INTGAR(12) = 6
Model 3 HQ (Hydro Quebec)
INTGAR(12) = 9
Infinite, ignored in harmonics network
INTGAR(13)
Branch Shunt Model Type Option. (alias is
brnsh_mdltyp) (0 by default)
INTGAR(13) = 0
No frequency dependency, R and X used as
in power flow data. R stays constant, X reac-
tance changes per frequency.
INTGAR(13) = 1
quality constant R series
INTGAR(13) = 2
quality constant X/R series (applicable only
when branch shunt is inductive), (Line shunt
R data if any, ignored and shunt R calculated
from HQUALITY)
INTGAR(13) = 3
quality constant R parallel
INTGAR(13) = 4
quality constant X/R parallel (applicable only
when branch shunt is inductive), (Line shunt
R data if any, ignored and shunt R calculated
from HQUALITY)
INTGAR(14)
Transformer Model Type Option. (alias is
trn_mdltyp) (0 by default)
INTGAR(14) = 0
No frequency dependency, R and X used as
in power flow data. R stays constant, X reac-
tance changes per frequency.
INTGAR(14) = 1
Model 1 CIGRE Electra No. 167
INTGAR(14) = 2
Model 2 IEEE Std. 399
INTGAR(14) = 3
Model 3 CIGRE Electra No. 164
INTGAR(14) = 4
Model 4 Arrillaga
INTGAR(14) = 5
Model 5 Funk
INTGAR(14) = 6
Impedance characteristics (allowed only for 2
winding transformers)
INTGAR(15)
FACTS Device Shunt Model Type Option.
(alias is fctsh_mdltyp) (0 by default)
INTGAR(15) = 0
No frequency dependency, R and X used as
in power flow data. R stays constant, X reac-
tance changes per frequency.
INTGAR(15) = 1
Quality R constant (serial)
INTGAR(15) = 2
Quality X/R constant (serial)
INTGAR(15) = 3
Impedance characteristics
INTGAR(15) = 4
Quality X/R constant (parallel)
INTGAR(15) = 5
CIGRE Measurements model
INTGAR(15) = 6
Quality R constant (parallel)
INTGAR(15) = 9
Infinite
INTGAR(16)
FACTS Device Series Model Type Option.
(alias is fctse_mdltyp) (0 by default)
INTGAR(16) = 0
No frequency dependency, R and X used as
in power flow data. R stays constant, X reac-
tance changes per frequency.
INTGAR(16) = 1
Quality R constant (serial)
INTGAR(16) = 2
Quality X/R constant (serial)
INTGAR(16) = 3
Impedance characteristics
INTGAR(17)
Induction Machine Model Type Option. (alias
is imach_mdltyp) (0 by default)
INTGAR(17) = 0
No frequency dependency, R and X used as
in power flow data. R stays constant, X reac-
tance changes per frequency.
INTGAR(17) = 1
Quality R constant
INTGAR(17) = 2
Quality X/R constant
INTGAR(17) = 3
Impedance characteristics
INTGAR(17) = 9
Infinite
Real REALAR (3)
array of 3 elements specifying Real Argument Inputs(input).
REALAR(1)
Minimum Harmonic Order, must be >0. Spec-
ify hord_min=1.0 for fundamental frequen-
cy. When hord_min=0.0, hord_min is set to
hord_stp. (alias is hord_min) (0.0 by default)
REALAR(1) = 0.0
Use default
REALAR(1) > 0
Use specified
REALAR(2)
Maximum Harmonic Order, must be >0. A
frequency range upto 50th order harmon-
ics is used in typical power quality assess-
ments. When hord_max=0.0, hord_max is
set to hord_stp. (alias is hord_max) (50.0 by
default)
REALAR(2) = 0.0
Use default
REALAR(2) > 0
Use specified
REALAR(3)
Harmonic Order Step, must be >0. Specify
hord_stp=1.0 for scan in increments of base
power frequency. (alias is hord_stp) (0.1 by
default)
REALAR(3) = 0.0
Use default
REALAR(3) > 0
Use specified
Character*260 FILEAR (3)
array of 3 elements specifying File Argument Inputs(input).
FILEAR(1)
Harmonics Analysis Results Output file name
(.hrs). (alias is hrsfile) (blank by default)
FILEAR(1) = ' '
temporary file created
FILEAR(1) = nooutput no file created
FILEAR(2)
Harmonic Analysis Distortion Calculation Re-
port File Name (.txt). (alias is dstnfile) (blank
by default)
FILEAR(2) = ' '
report created in report window
FILEAR(2) = nooutput no report file created
FILEAR(3)
Harmonic Analysis Frequency Scan Res-
onance Report File Name (.txt). (alias is
resnfile) (blank by default)
FILEAR(3) = ' '
report created in report window
FILEAR(3) = nooutput no report file created
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
Error - Prerequisite requirements for API are
not met
IERR = 2
Topology error, bus type code and series ele-
ment status inconsistencies
IERR = 3
Error - Invalid SID value or subsystem SID is
not defined
IERR = 4
Error - Invalid ALL value
IERR = 5
Error - Invalid INTGAR value
IERR = 6
Error - Invalid REALAR value
IERR = 7
Info - No study subsystem buses, frequency
scan not done
IERR = 8
Info - No harmonics sources, distortion analy-
sis not done
IERR = 9
Error - working case generators are convert-
ed, harmonics analysis not done
IERR = 10
Error - working case is not solved power flow
case, harmonics analysis not done
IERR = 11
Info - error adding PQ loads for fundamen-
tal harmonics sources, distortion analysis not
done
IERR = 12
Info - case not converged with PQ loads
added for fundamental harmonics sources,
distortion analysis not done
IERR = 13
Error - restoring working case to start har-
monics analysis
IERR = 14
Error - Opening Binary Results (hrsfile) or Re-
port File
IERR = 15
Error - Writing to Binary Results (hrsfile) or Re-
port File
IERR = 16
Info - Frequency Scan Harmonic Order
minimum is more than maximum, values
swapped
IERR = 17
Info - Info - Frequency Scan and Distortion Re-
port file names are same, added 'fscan' and
'dstr' suffix

---

## HAR_CREATE_PFCASE

**Python syntax**: `ierr = har_create_pfcase(hord, linmdl, savoutfile)`

Use this API to save working case updated for harmonic frequency and passive filters added as fixed
shunts. The working case impedances are recalculated considering harmonics models of network elements
and equipment for specified harmonic order.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_CREATE_PFCASE HORD LINMDL SAVOUTFILE
Python command syntax:
ierr = har_create_pfcase(hord, linmdl, savoutfile)
Fortran command syntax:
CALL HAR_CREATE_PFCASE(HORD, LINMDL, SAVOUTFILE, IERR)
Where:
Real HORD
Harmonic order (=HarmonicFrequency/BaseFrequency), must be
>0.0. Specify HORD=1.0 for fundamental frequency. (input; no de-
fault allowed).
Integer LINMDL
Transmission Line Model (input; 0 by default).
LINMDL = 0
nominal PI Line Model, no long line effects,
no skin effects
LINMDL = 1
distributed Parameter Line Model, long line
effects and skin effects modeled
LINMDL = 2
distributed Parameter Line Model, long line
effects modeled, but skin effects not modeled
Character*260 SAVOUTFILE
File name to save output file. If SAVOUTFILE exists, it will be overwrit-
ten. (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
Error - Invalid harmonic order (HORD) value,
must be >0.0
IERR = 2
Error - SAVOUTFILE name not provided
IERR = 3
Error - Prerequisite requirements for API are
not met
IERR = 4
Error opening SAVOUTFILE
IERR = 5
Error writing to SAVOUTFILE

---

## HAR_EXISTS_DSTN_RESULTS

**Python syntax**: `ival = har_exists_dstn_results()`

Check if Harmonics Distortion Calculation results available in PSSE working memory from previously run
harmonic analysis activity.
This API routine was first introduced in release 35.5.3.
Batch command syntax:
BAT_HAR_EXISTS_DSTN_RESULTS
Python command syntax:
ival = har_exists_dstn_results()
Fortran command syntax:
CALL HAR_EXISTS_DSTN_RESULTS(IVAL)
Where:
Integer IVAL
Flag value (output).
IVAL = 0
PSSE working memory does not have Distor-
tion Calculation results
IVAL = 1
PSSE working memory has Distortion Calcula-
tion results

---

## HAR_EXISTS_FSCAN_RESULTS

**Python syntax**: `ival = har_exists_fscan_results()`

Check if Harmonics Frequency Scan results available in PSSE working memory from previously run harmon-
ic analysis activity.
This API routine was first introduced in release 35.5.3.
Batch command syntax:
BAT_HAR_EXISTS_FSCAN_RESULTS
Python command syntax:
ival = har_exists_fscan_results()
Fortran command syntax:
CALL HAR_EXISTS_FSCAN_RESULTS(IVAL)
Where:
Integer IVAL
Flag value (output).
IVAL = 0
PSSE working memory does not have Fre-
quency Scan results
IVAL = 1
PSSE working memory has Frequency Scan re-
sults

---

## HAR_EXPORT_DSTN

**Python syntax**: `ierr = har_export_dstn(csvname, intgar)`

Use this API to export harmonics distortion calculation results to comma separated (.csv) file. The harmon-
ic analysis must be previously performed and working memory contains those results. Three CSV files are
created with '_volt', '_flow' and '_cursrc' suffixes added to the input file name. File with '_volt' suffix con-
tains bus voltages. File with'_flow' suffix contains flows in all network elements and equipment. File with
'_cursrc' suffix contains harmonic current source spectrum applied in distortion calculations. For harmon-
ic order 1, the column "%THDor%INDV" provides %THD (percent total harmonic distortion) and for all other
harmonic orders it provides %INDV (percent individual harmonic in terms of fundamental).
This API routine was first introduced in release 35.4.2.
Batch command syntax:
BAT_HAR_EXPORT_DSTN CSVNAME INTGAR
Python command syntax:
ierr = har_export_dstn(csvname, intgar)
Fortran command syntax:
CALL HAR_EXPORT_DSTN(CSVNAME, INTGAR, IERR)
Where:
Character*260 CSVNAME
name of the file to which harmonics distortion calculation results are
exported. (input; no default allowed).
Integer INTGAR (3)
array of 3 elements specifying Integer Options for quantities to ex-
port(input).
INTGAR(1)
Bus Voltage Export Option (alias is voltoptn)
(1 by default)
INTGAR(1) = 0
No bus voltage export
INTGAR(1) = 1
Export bus voltages for HORD=1 (only THDs
exported)
INTGAR(1) = 2
Export bus voltages for all HORD (THDs and
individual harmonic levels exported)
INTGAR(2)
Current Flow Export Option (alias is
flowoptn) (0 by default)
INTGAR(2) = 0
No current flows export
INTGAR(2) = 1
Export flows for HORD=1 (only THDs export-
ed)
INTGAR(2) = 2
Export flows for all HORD (THDs and individ-
ual harmonic levels exported)
INTGAR(3)
Harmonic Current Source Spectrum Option
(alias is cursrcoptn) (0 by default)
INTGAR(3) = 0
No harmonic current source export
INTGAR(3) = 1
Export harmonic current sources for HORD=1
(only THDs exported)
INTGAR(3) = 2
Export harmonic current sources for all HORD
(THDs and individual harmonic levels export-
ed)
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met
IERR = 2
no harmonics results exists
IERR = 3
error opening CSVNAME file
IERR = 4
CSVNAME is blank
IERR = 5
invalid INTGAR value
IERR = 6
error opening all output CSV files
IERR = 7
error no INTGAR option to export specified

---

## HAR_EXPORT_FSCAN

**Python syntax**: `ierr = har_export_fscan(csvname)`

Use this API to export harmonics frequency scan results to comma separated (.csv) file. The harmonic
analysis must be previously performed and working memory contains those results.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_EXPORT_FSCAN CSVNAME
Python command syntax:
ierr = har_export_fscan(csvname)
Fortran command syntax:
CALL HAR_EXPORT_FSCAN(CSVNAME, IERR)
Where:
Character*260 CSVNAME
name of the file to which harmonics frequency scan results are ex-
ported (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
prerequisite requirements for API are not met
IERR = 2
no harmonics results exists
IERR = 3
error opening CSVNAME file
IERR = 4
CSVNAME is blank

---

## HAR_LIMITS_SC_CURRENTS

**Python syntax**: `ierr = har_limits_sc_currents(sid, all)`

Use this API to calculate maximum short circuit currents to be used by api HAR_LIMITS_VIOLATIONS_CUR-
RENT. The current violations report created for buses in this file, so define subsystem accordingly. The
short circuit calculations are run by activity ASCC for the working case in the memory with default argu-
ments of activity ASCC and only three phase fault.
This API routine was first introduced in release 36.1.0.
Batch command syntax:
BAT_HAR_LIMITS_SC_CURRENTS SID ALL
Python command syntax:
ierr = har_limits_sc_currents(sid, all)
Fortran command syntax:
CALL HAR_LIMITS_SC_CURRENTS(SID, ALL, IERR)
Where:
Integer SID
a valid subsystem identifier. Valid subsystem identifiers range from 0
to 11. Subsystem SID must have been previously defined (input; 0 by
default).
Integer ALL
all buses or specified subsystem flag (input; no default allowed).
ALL = 0
process only buses in subsystem SID.
ALL = 1
process all buses.
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
Error - Prerequisite requirements for API are
not met
IERR = 2
Error - Invalid SID value or subsystem SID is
not defined
IERR = 3
Error - Invalid ALL value
IERR = 4
Error - No study subsystem buses, fault cur-
rents calculation not done
IERR = 5
Error - ASCC activity error

---

## HAR_LIMITS_VIOLATIONS_CURRENT

**Python syntax**: `ierr = har_limits_violations_current(intgar, filear)`

Use this API to export harmonics current distortion limits violations to text file, csv file or report tab. The
harmonic analysis must be previously performed and working memory contains those results.
This API routine was first introduced in release 36.1.0.
Batch command syntax:
BAT_HAR_LIMITS_VIOLATIONS_CURRENT INTGAR(1) INTGAR(2) INTGAR(3) FILEAR(1)
Python command syntax:
ierr = har_limits_violations_current(intgar, filear)
Fortran command syntax:
CALL HAR_LIMITS_VIOLATIONS_CURRENT(INTGAR, FILEAR, IERR)
Where:
Integer INTGAR (3)
array of 3 elements specifying Integer Argument Inputs(input).
INTGAR(1)
harmonic limits standard option (alias is
stdoptn) (1 by default)
INTGAR(1) = 0
no standard [this reports THD and INDV for
all buses]
INTGAR(1) = 1
IEEE 519
INTGAR(2)
report violations option (alias is viooptn) (1
by default)
INTGAR(2) = 0
report all buses
INTGAR(2) = 1
report only violated buses
INTGAR(3)
report file option (alias is rptoptn) (0 by de-
fault)
INTGAR(3) = 0
Combine THD and Individual Limits violations
report in one file
INTGAR(3) = 1
Separate THD and Individual Limits violations
report but in in separate files. Added _thd
and _indv suffix to filename. Used only when
FILEAR name is specified.
Character*260 FILEAR (1)
array of 1 elements specifying name of the file to which harmon-
ics current distortion limits violations report is written. For blank file
name, report directed to Report Device. When file name extension is
csv, comma separated values file is created.(input).
FILEAR(1)
name of the file to which harmonics current
distortion limits violations report is written.
For blank file name, report directed to Re-
port Device. When file name extension is csv,
comma separated values file is created. (alias
is rptfil) (blank by default)
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
Error - Prerequisite requirements for API are
not met
IERR = 2
Error - No harmonics results exists
IERR = 3
Error - Opening output file, output saved to
report device
IERR = 4
Invalid INTGAR value, set to default

---

## HAR_LIMITS_VIOLATIONS_VOLTAGE

**Python syntax**: `ierr = har_limits_violations_voltage(intgar, rptfil)`

Use this API to export harmonics voltage distortion limits violations to text file, csv file or report tab. The
harmonic analysis must be previously performed and working memory contains those results.
This API routine was first introduced in release 36.1.0.
Batch command syntax:
BAT_HAR_LIMITS_VIOLATIONS_VOLTAGE INTGAR(1) INTGAR(2) INTGAR(3) RPTFIL
Python command syntax:
ierr = har_limits_violations_voltage(intgar, rptfil)
Fortran command syntax:
CALL HAR_LIMITS_VIOLATIONS_VOLTAGE(INTGAR, RPTFIL, IERR)
Where:
Integer INTGAR (3)
array of 3 elements specifying Integer Argument Inputs(input).
INTGAR(1)
harmonic limits standard option (alias is
stdoptn) (1 by default)
INTGAR(1) = 0
no standard [this reports THD and INDV for
all buses]
INTGAR(1) = 1
IEEE 519
INTGAR(1) = 2
IEEE 2800
INTGAR(2)
report violations option (alias is viooptn) (1
by default)
INTGAR(2) = 0
report all buses
INTGAR(2) = 1
report only violated buses
INTGAR(3)
report file option (alias is rptoptn) (0 by de-
fault)
INTGAR(3) = 0
Combine THD and Individual Limits violations
report in one file
INTGAR(3) = 1
Separate THD and Individual Limits violations
report but in in separate files. Added _thd
and _indv suffix to filename. Used only when
RPTFIL name is specified.
Character*260 RPTFIL
name of the file to which harmonics voltage distortion limits viola-
tions report is written. For blank file name, report directed to Report
Device. When file name extension is csv, comma separated values file
is created. (input; blank by default).
Integer IERR
error code (output).
IERR = 0
no error
IERR = 1
Error - Prerequisite requirements for API are
not met
IERR = 2
Error - No harmonics results exists
IERR = 3
Error opening output file, output saved to re-
port device
IERR = 4
Invalid INTGAR value, set to default

---

## HAR_NEW

**Python syntax**: `ierr = har_new()`

Use this API to initialize all data records required for Harmonics analysis. It must be called prior to introduc-
ing any Harmonics data records. It has no effect if Harmonics data already exists in the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_NEW
Python command syntax:
ierr = har_new()
Fortran command syntax:
CALL HAR_NEW(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_PURG

**Python syntax**: `ierr = har_purg()`

Use this API to purge all harmonics data from the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_PURG
Python command syntax:
ierr = har_purg()
Fortran command syntax:
CALL HAR_PURG(IERR)
Where:
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_SET_RESN_THRESHOLDS

**Python syntax**: `har_set_resn_thresholds(realar)`

Use this API to set parameters to filter resonances from harmonic analysis frequency scan response. Two
criterions are used to filters peaks that could be considered as resonances. Criterion 1: Slow rising reso-
nance peak, specifiy PCTMX1 and DPCTPN1. Criterion 2: Fast rising resonance peak, specifiy PCTMX2 and
DPCTPN2.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_SET_RESN_THRESHOLDS REALAR(1) REALAR(2) REALAR(3) REALAR(4)
Python command syntax:
har_set_resn_thresholds(realar)
Fortran command syntax:
CALL HAR_SET_RESN_THRESHOLDS(REALAR)
Where:
Real REALAR (4)
array of 4 elements specifying Real Argument Inputs(input).
REALAR(1)
current point in percent of maximum peak
value (alias is PCTMX1) (60.0 by default)
REALAR(1) = 0.0
Use default
REALAR(1) > 0
Use specified
REALAR(2)
delta previous and delta next points in per-
cent of current point (alias is DPCTPN1) (75.0
by default)
REALAR(2) = 0.0
Use default
REALAR(2) > 0
Use specified
REALAR(3)
current point in percent of maximum peak
value (alias is PCTMX2) (20.0 by default)
REALAR(3) = 0.0
Use default
REALAR(3) > 0
Use specified
REALAR(4)
delta previous and delta next points in per-
cent of current point (alias is DPCTPN2) (85.0
by default)
REALAR(4) = 0.0
Use default
REALAR(4) > 0
Use specified

---

## HAR_SET_RESN_THRESHOLDS_DEFAULT

**Python syntax**: `har_set_resn_thresholds_default()`

Use this API to set default parameters to filter resonances from harmonic analysis frequency scan response.
Two criterions are used to filters peaks that could be considered as resonances. Criterion 1: Slow rising res-
onance peaks. Criterion 2: Fast rising resonance peaks.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_SET_RESN_THRESHOLDS_DEFAULT
Python command syntax:
har_set_resn_thresholds_default()
Fortran command syntax:
CALL HAR_SET_RESN_THRESHOLDS_DEFAULT
Harmonics Operation APIs contains API routines corresponding to the operational functions of the Harmonics
features of PSS®E.

---

## HAR_2TDC

**Python syntax**: `ierr = har_2tdc(name,ibus,intgar,charar)`

5.2. Harmonics Data
Use this API to modify or add new harmonics Two Terminal DC data to the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_2TDC NAME IBUS INTGAR(1) CHARAR(1) CHARAR(2)
Python command syntax:
ierr = har_2tdc(name,ibus,intgar,charar)
Fortran command syntax:
CALL HAR_2TDC(NAME,IBUS,INTGAR,CHARAR,IERR)
Where:
Character*12 NAME
two term dc line name (input; no default allowed).
Integer IBUS
rectifier or inverter bus number (input; no default allowed).
Integer INTGAR (1)
array of 1 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
Character*40 CHARAR (2)
array of 2 elements specifying (input).
CHARAR(1)
Harmonics Voltage Source Table Name
CHARAR(2)
Harmonics Current Source Table Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_2TDC_CHNG

**Python syntax**: `ierr = har_2tdc_chng(name,ibus,intgar,charar)`

Use this API to modify harmonics Two Terminal DC data in the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_2TDC_CHNG NAME IBUS INTGAR(1) CHARAR(1) CHARAR(2)
Python command syntax:
ierr = har_2tdc_chng(name,ibus,intgar,charar)
Fortran command syntax:
CALL HAR_2TDC_CHNG(NAME,IBUS,INTGAR,CHARAR,IERR)
Where:
Character*12 NAME
two term dc line name (input; no default allowed).
Integer IBUS
rectifier or inverter bus number (input; no default allowed).
Integer INTGAR (1)
array of 1 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
Character*40 CHARAR (2)
array of 2 elements specifying (input).
CHARAR(1)
Harmonics Voltage Source Table Name
CHARAR(2)
Harmonics Current Source Table Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_2TDC_PURG

**Python syntax**: `ierr = har_2tdc_purg(name, ibus)`

Use this API to purge specified harmonics Two Terminal DC data from the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_2TDC_PURG NAME IBUS
Python command syntax:
ierr = har_2tdc_purg(name, ibus)
Fortran command syntax:
CALL HAR_2TDC_PURG(NAME, IBUS, IERR)
Where:
Character*12 NAME
two term dc line name (input; no default allowed).
Integer IBUS
rectifier or inverter bus number (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_BRN

**Python syntax**: `ierr = har_brn(ibus,jbus,ckt,intgar,realar,charar)`

Use this API to modify or add new harmonics branch data to the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_BRN IBUS JBUS CKT INTGAR(1)..INTGAR(2) REALAR(1) CHARAR(1)
Python command syntax:
ierr = har_brn(ibus,jbus,ckt,intgar,realar,charar)
Fortran command syntax:
CALL HAR_BRN(IBUS,JBUS,CKT,INTGAR,REALAR,CHARAR,IERR)
Where:
Integer IBUS
bus number of from bus (input; no default allowed).
Integer JBUS
bus number of to bus (input; no default allowed).
Character*2 CKT
branch identifier (input; '1' by default).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
INTGAR(2)
Harmonics Type (1 by default)
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
Harmonics Quality (1.0 by default)
Character*40 CHARAR (1)
array of 1 elements specifying (input).
CHARAR(1)
Harmonics Impedance Characteristics Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_BRN_CHNG

**Python syntax**: `ierr = har_brn_chng(ibus,jbus,ckt,intgar,realar,charar)`

Use this API to modify harmonics branch data to the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_BRN_CHNG IBUS JBUS CKT INTGAR(1)..INTGAR(2) REALAR(1) CHARAR(1)
Python command syntax:
ierr = har_brn_chng(ibus,jbus,ckt,intgar,realar,charar)
Fortran command syntax:
CALL HAR_BRN_CHNG(IBUS,JBUS,CKT,INTGAR,REALAR,CHARAR,IERR)
Where:
Integer IBUS
bus number of from bus (input; no default allowed).
Integer JBUS
bus number of to bus (input; no default allowed).
Character*2 CKT
branch identifier (input; '1' by default).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
INTGAR(2)
Harmonics Type (1 by default)
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
Harmonics Quality (1.0 by default)
Character*40 CHARAR (1)
array of 1 elements specifying (input).
CHARAR(1)
Harmonics Impedance Characteristics Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_BRN_PURG

**Python syntax**: `ierr = har_brn_purg(ibus,jbus,ckt)`

Use this API to purge specified harmonics branch data from the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_BRN_PURG IBUS JBUS CKT
Python command syntax:
ierr = har_brn_purg(ibus,jbus,ckt)
Fortran command syntax:
CALL HAR_BRN_PURG(IBUS, JBUS, CKT, IERR)
Where:
Integer IBUS
bus number of from bus (input; no default allowed).
Integer JBUS
bus number of to bus (input; no default allowed).
Character*2 CKT
circuit identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_CURSRC

**Python syntax**: `ierr = har_cursrc(name, npts, intgar, har, iar, anar)`

Use this API to modify or add new harmonics current source table data to the working case. This API is used
to add new table of current and angle type data, harmonic numbers and corresponding I/I0 and Angle da-
ta points. This can be used to add a new data point of harmonic number, I/I0 and Angle data to existing ta-
ble. This can be used to change current and angle type data, I/I0 and Angle data points of existing harmon-
ic number in the table. This API cannot be used to change table name and harmonic numbers.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_CURSRC NAME NPTS INTGAR(1) INTGAR(2) HAR(1)..HAR(NPTS)
IAR(1)..IAR(NPTS) ANAR(1)..ANAR(NPTS)
Python command syntax:
ierr = har_cursrc(name, npts, intgar, har, iar, anar)
Fortran command syntax:
CALL HAR_CURSRC(NAME, NPTS, INTGAR, HAR, IAR, ANAR, IERR)
Where:
Character*40 NAME
Harmonics current Source Data table name (input; no default al-
lowed).
Integer NPTS
number of data points specified in the table (input; no default al-
lowed).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
CRTYP, Harmonics current Source type (1 by
default)
INTGAR(2)
ANTYP, Harmonics current Source angle type
(1 by default)
Real HAR (NPTS)
array of 'NPTS' values specifying harmonic numbers. All the harmonic
numbers in HAR array must be non zero. (input).
Real IAR (NPTS)
array of 'NPTS' values specifying current magnitude (input).
Real ANAR (NPTS)
array of 'NPTS' values specifying angle (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_CURSRC_CHNG

**Python syntax**: `ierr = har_cursrc_chng(name, npts, intgar, har, iar, anar)`

Use this API to change harmonics current source table data in the working case. This API is used to change
current and angle type data, I/I0 and Angle data points of existing harmonic number and existing table in
working case harmonics data. This API cannot be used to change table name and harmonic numbers. All
the harmonic numbers in HAR array must be non zero.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_CURSRC_CHNG NAME NPTS INTGAR(1) INTGAR(2) HAR(1)..HAR(NPTS)
IAR(1)..IAR(NPTS) ANAR(1)..ANAR(NPTS)
Python command syntax:
ierr = har_cursrc_chng(name, npts, intgar, har, iar, anar)
Fortran command syntax:
CALL HAR_CURSRC_CHNG(NAME, NPTS, INTGAR, HAR, IAR, ANAR, IERR)
Where:
Character*40 NAME
Harmonics current Source Data table name (input; no default al-
lowed).
Integer NPTS
number of data points specified in the table (input; no default al-
lowed).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
CRTYP, Harmonics current Source type (1 by
default)
INTGAR(2)
ANTYP, Harmonics current Source angle type
(1 by default)
Real HAR (NPTS)
array of 'NPTS' values specifying harmonic numbers. All the harmonic
numbers in HAR array must be non zero. (input).
Real IAR (NPTS)
array of 'NPTS' values specifying current magnitude (input).
Real ANAR (NPTS)
array of 'NPTS' values specifying angle (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_CURSRC_CHNG_NAME

**Python syntax**: `ierr = har_cursrc_chng_name(name, namnew, intgar)`

Use this API to change harmonics current source table name in the working case. This API is used to
change table name from working case harmonics data. NAMNEW must not exist in working case har-
monics data. NAME must be provided and it must exist in working case harmonics data, then table name
changed from NAME to NAMNEW.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_CURSRC_CHNG_NAME  'NAME'  'NAMNEW' INTGAR
Python command syntax:
ierr = har_cursrc_chng_name(name, namnew, intgar)
Fortran command syntax:
CALL HAR_CURSRC_CHNG_NAME(NAME, NAMNEW, INTGAR, IERR)
Where:
Character*40 NAME
Harmonics current Source table name whose name is to be changed.
NAME must be provided and it must exist in working case harmonics
data. (input; no default allowed).
Character*40 NAMNEW
New Harmonics current Source table name to be assigned. NAMNEW
must not exist in working case harmonics data. (input; no default al-
lowed).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
CRTYP, Harmonics current Source type (1 by
default)
INTGAR(2)
ANTYP, Harmonics current Source angle type
(1 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_CURSRC_CHNG_ONEPT

**Python syntax**: `ierr = har_cursrc_chng_onept(name, hptold, hpt, ipt, anpt)`

Use this API to modify one data point to harmonics current source table in the working case. This API is
used to change H, I/I0, and Angle data of existing harmonic number (HPTOLD) in the existing working case
harmonics data table. This API cannot be used to change table name.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_CURSRC_CHNG_ONEPT NAME HPTOLD HPT IPT ANPT
Python command syntax:
ierr = har_cursrc_chng_onept(name, hptold, hpt, ipt, anpt)
Fortran command syntax:
CALL HAR_CURSRC_CHNG_ONEPT(NAME, HPTOLD, HPT, IPT, ANPT, IERR)
Where:
Character*40 NAME
Harmonics current Source Data table name (input; no default al-
lowed).
Real HPTOLD
Harmonics number at point in data table where provided data is
changed (input; no default allowed).
Real HPT
New Harmonics number to be changed (input; 1 by default).
Real IPT
current Source magnitude for harmonics number HPT to be changed
(input; 1 by default).
Real ANPT
current Source angle for harmonics number HPT to be changed (in-
put; 1 by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_CURSRC_NAME

**Python syntax**: `ierr = har_cursrc_name(name, namnew, intgar)`

Use this API to add or change harmonics current source table name in the working case. This API is used to
add new table name with no harmonics data points or change table name from working case harmonics
data.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_CURSRC_CHNG_NAME  'NAME'  'NAMNEW' INTGAR
Python command syntax:
ierr = har_cursrc_name(name, namnew, intgar)
Fortran command syntax:
CALL HAR_CURSRC_NAME(NAME, NAMNEW, INTGAR, IERR)
Where:
Character*40 NAME
Harmonics current Source table name whose name is to be changed.
When NAME is provided, it must exist in working case harmonics da-
ta, then table name changed from NAME to NAMNEW. If NAME is
blank, a new table NAMNEW will be added with no harmonics data
points. (input; '' by default).
Character*40 NAMNEW
New Harmonics current Source table name to be assigned. NAMNEW
must not exist in working case harmonics data. (input; no default al-
lowed).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
CRTYP, Harmonics current Source type (1 by
default)
INTGAR(2)
ANTYP, Harmonics current Source angle type
(1 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_CURSRC_ONEPT

**Python syntax**: `ierr = har_cursrc_onept(name, hptold, hpt, ipt, anpt)`

Use this API to modify or add new one data point to harmonics current source table in the working case.
This API is used to add one new data point of H, I/I0, and Angle data to existing table of existing working
case harmonics data. This can be used to change H, V/V0, and Angle data points of existing harmonic num-
ber in the table. This API cannot be used to change table name.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_CURSRC_ONEPT NAME HPTOLD HPT IPT ANPT
Python command syntax:
ierr = har_cursrc_onept(name, hptold, hpt, ipt, anpt)
Fortran command syntax:
CALL HAR_CURSRC_ONEPT(NAME, HPTOLD, HPT, IPT, ANPT, IERR)
Where:
Character*40 NAME
Harmonics current Source Data table name (input; no default al-
lowed).
Real HPTOLD
Harmonics number at point in data table where provided data is
added or changed. When HPTOLD is specified and found, the H, I/
I0, and Angle values specified will be used to change existing data.
When HPTOLD is zero, the H, I/I0, and Angle values specified will be
used to add data point to existing data. (input; no default allowed).
Real HPT
New Harmonics number to be added or changed at specified data
point (input; no default allowed).
Real IPT
current Source magnitude for harmonics number HPT to be added or
changed (input; 1 by default).
Real ANPT
current source angle for harmonics number HPT to be added or
changed (input; 1 by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_CURSRC_PURG

**Python syntax**: `ierr = har_cursrc_purg(name)`

Use this API to purge specified harmonics current source table data from the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_CURSRC_PURG NAME
Python command syntax:
ierr = har_cursrc_purg(name)
Fortran command syntax:
CALL HAR_CURSRC_PURG(NAME, IERR)
Where:
Character*40 NAME
Harmonics current source table name (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_CURSRC_PURG_ONEPT

**Python syntax**: `ierr = har_cursrc_purg_onept(name, hpt)`

Use this API to purge specified data point in harmonics current source table.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_CURSRC_PURG_ONEPT NAME HPT
Python command syntax:
ierr = har_cursrc_purg_onept(name, hpt)
Fortran command syntax:
CALL HAR_CURSRC_PURG_ONEPT(NAME, HPT, IERR)
Where:
Character*40 NAME
Harmonics current source table name (input; no default allowed).
Real HPT
Harmonic number (H) at a point in data table where H, R/R0, L/) and
C/C0 data is purged (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_FACTS

**Python syntax**: `ierr = har_facts(name,sendbus,termbus,intgar,realar,charar)`

Use this API to modify or add new harmonics FACTS device data to the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_FACTS NAME SENDBUS SENDBUS INTGAR(1) INTGAR(2) CHARAR(1) CHARAR(2)
CHARAR(3)
Python command syntax:
ierr = har_facts(name,sendbus,termbus,intgar,realar,charar)
Fortran command syntax:
CALL HAR_FACTS(NAME,SENDBUS,TERMBUS,INTGAR,REALAR,CHARAR,IERR)
Where:
Character*12 NAME
FACTS device name (input; no default allowed).
Integer SENDBUS
FACTS Device sending bus number (input; no default allowed).
Integer TERMBUS
FACTS Device terminal bus number (input; 0 by default).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
Harmonics State (1 by default)
INTGAR(2)
Harmonics Type (1 by default)
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
Harmonics Quality (1.0 by default)
Character*40 CHARAR (3)
array of 3 elements specifying (input).
CHARAR(1)
Harmonics Impedance Characteristics Name
CHARAR(2)
Harmonics Voltage Source Table Name
CHARAR(3)
Harmonics Current Source Table Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_FACTS_CHNG

**Python syntax**: `ierr = har_facts_chng(name,sendbus,termbus,intgar,realar,charar)`

Use this API to modify harmonics FACTS device data in the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_FACTS_CHNG NAME SENDBUS SENDBUS INTGAR(1) INTGAR(2) CHARAR(1)
CHARAR(2) CHARAR(3)
Python command syntax:
ierr = har_facts_chng(name,sendbus,termbus,intgar,realar,charar)
Fortran command syntax:
CALL HAR_FACTS_CHNG(NAME,SENDBUS,TERMBUS,INTGAR,REALAR,CHARAR,IERR)
Where:
Character*12 NAME
FACTS device name (input; no default allowed).
Integer SENDBUS
FACTS Device sending bus number (input; no default allowed).
Integer TERMBUS
FACTS Device terminal bus number (input; 0 by default).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
Harmonics State (1 by default)
INTGAR(2)
Harmonics Type (1 by default)
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
Harmonics Quality (1.0 by default)
Character*40 CHARAR (3)
array of 3 elements specifying (input).
CHARAR(1)
Harmonics Impedance Characteristics Name
CHARAR(2)
Harmonics Voltage Source Table Name
CHARAR(3)
Harmonics Current Source Table Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_FACTS_PURG

**Python syntax**: `ierr = har_facts_purg(name,sendbus,termbus)`

Use this API to purge specified harmonics FACTS device data from the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_FACTS_PURG NAME SENDBUS TERMBUS
Python command syntax:
ierr = har_facts_purg(name,sendbus,termbus)
Fortran command syntax:
CALL HAR_FACTS_PURG(NAME,SENDBUS,TERMBUS,IERR)
Where:
Character*12 NAME
FACTS device name (input; no default allowed).
Integer SENDBUS
FACTS Device sending bus number (input; no default allowed).
Integer TERMBUS
FACTS Device terminal bus number (input; 0 by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_IMPCHAR

**Python syntax**: `ierr = har_impchar(name, npts, har, rar, lar, car)`

Use this API to modify or add new harmonics impedance characteristics table data to the working case.
This API is used to add new table of harmonic numbers and corresponding R/R0, L/L0 and C/C0 data points.
This can be used to add a new data point of harmonic number, R/R0, L/L0 and C/C0 data to existing table.
This can be used to change R/R0, L/L0 and C/C0 data points of existing harmonic number in the table. This
API cannot be used to change table name and harmonic numbers.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_IMPCHAR NAME NPTS HAR(1)..HAR(NPTS) RAR(1)..RAR(NPTS)
LAR(1)..LAR(NPTS) CAR(1)..CAR(NPTS)
Python command syntax:
ierr = har_impchar(name, npts, har, rar, lar, car)
Fortran command syntax:
CALL HAR_IMPCHAR(NAME, NPTS, HAR, RAR, LAR, CAR, IERR)
Where:
Character*40 NAME
Harmonics Impedance Characteristics Data table name (input; no de-
fault allowed).
Integer NPTS
number of data points specified in the table (input; no default al-
lowed).
Real HAR (NPTS)
array of 'NPTS' values specifying harmonic numbers. All the harmonic
numbers in HAR array must be non zero. (input).
Real RAR (NPTS)
array of 'NPTS' values specifying R/R0 ratio (input).
Real LAR (NPTS)
array of 'NPTS' values specifying L/L0 ratio (input).
Real CAR (NPTS)
array of 'NPTS' values specifying C/C0 ratio (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_IMPCHAR_CHNG

**Python syntax**: `ierr = har_impchar_chng(name, npts, har, rar, lar, car)`

Use this API to change harmonics impedance characteristics table data in the working case. This API is used
to change R/R0, L/L0 and C/C0 data points of existing harmonic number and existing table in working case
harmonics data. This API cannot be used to change table name and harmonic numbers. All the harmonic
numbers in HAR array must be non zero.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_IMPCHAR_CHNG NAME NPTS HAR(1)..HAR(NPTS) RAR(1)..RAR(NPTS)
LAR(1)..LAR(NPTS) CAR(1)..CAR(NPTS)
Python command syntax:
ierr = har_impchar_chng(name, npts, har, rar, lar, car)
Fortran command syntax:
CALL HAR_IMPCHAR_CHNG(NAME, NPTS, HAR, RAR, LAR, CAR, IERR)
Where:
Character*40 NAME
Harmonics Impedance Characteristics Data table name (input; no de-
fault allowed).
Integer NPTS
number of data points specified in the table (input; no default al-
lowed).
Real HAR (NPTS)
array of 'NPTS' values specifying harmonic numbers. All the harmonic
numbers in HAR array must be non zero. (input).
Real RAR (NPTS)
array of 'NPTS' values specifying R/R0 ratio (input).
Real LAR (NPTS)
array of 'NPTS' values specifying L/L0 ratio (input).
Real CAR (NPTS)
array of 'NPTS' values specifying C/C0 ratio (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_IMPCHAR_CHNG_NAME

**Python syntax**: `ierr = har_impchar_chng_name(name, namnew)`

Use this API to change harmonics impedance characteristics table name in the working case. This API is
used to change table name from working case harmonics data. NAMNEW must not exist in working case
harmonics data. NAME must be provided and it must exist in working case harmonics data, then table
name changed from NAME to NAMNEW.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_IMPCHAR_CHNG_NAME  'NAME'  'NAMNEW'
Python command syntax:
ierr = har_impchar_chng_name(name, namnew)
Fortran command syntax:
CALL HAR_IMPCHAR_CHNG_NAME(NAME, NAMNEW, IERR)
Where:
Character*40 NAME
Harmonics impedance characteristics table name whose name is to
be changed. NAME must be provided and it must exist in working
case harmonics data. (input; no default allowed).
Character*40 NAMNEW
New Harmonics Impedance Characteristics table name to be as-
signed. NAMNEW must not exist in working case harmonics data. (in-
put; no default allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_IMPCHAR_CHNG_ONEPT

**Python syntax**: `ierr = har_impchar_chng_onept(name, hptold, hpt, rpt, lpt, cpt)`

Use this API to modify one data point to harmonics impedance characteristics table in the working case.
This API is used to change H, R/R0, L/L0 and C/C0 data of existing harmonic number (HPTOLD) in the exist-
ing working case harmonics data table. This API cannot be used to change table name.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_IMPCHAR_CHNG_ONEPT NAME HPTOLD HPT RPT LPT CPT
Python command syntax:
ierr = har_impchar_chng_onept(name, hptold, hpt, rpt, lpt, cpt)
Fortran command syntax:
CALL HAR_IMPCHAR_CHNG_ONEPT(NAME, HPTOLD, HPT, RPT, LPT, CPT, IERR)
Where:
Character*40 NAME
Harmonics Impedance Characteristics Data table name (input; no de-
fault allowed).
Real HPTOLD
Harmonics number at point in data table where provided data is
changed (input; no default allowed).
Real HPT
New Harmonics number to be changed (input; 1 by default).
Real RPT
Impedance characteristics R/R0 for harmonics number HPT to be
changed (input; 1 by default).
Real LPT
Impedance characteristics L/L0 for harmonics number HPT to be
changed (input; 1 by default).
Real CPT
Impedance characteristics C/C0 for harmonics number HPT to be
changed (input; 1 by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_IMPCHAR_NAME

**Python syntax**: `ierr = har_impchar_name(name, namnew)`

Use this API to add or change harmonics impedance characteristics table name in the working case. This
API is used to add new table name with no harmonics data points or change table name from working case
harmonics data.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_IMPCHAR_CHNG_NAME  'NAME'  'NAMNEW'
Python command syntax:
ierr = har_impchar_name(name, namnew)
Fortran command syntax:
CALL HAR_IMPCHAR_NAME(NAME, NAMNEW, IERR)
Where:
Character*40 NAME
Harmonics Impedance Characteristics table name whose name is to
be changed. When NAME is provided, it must exist in working case
harmonics data, then table name changed from NAME to NAMNEW.
If NAME is blank, a new table NAMNEW will be added with no har-
monics data points. (input; '' by default).
Character*40 NAMNEW
New Harmonics Impedance Characteristics table name to be as-
signed. NAMNEW must not exist in working case harmonics data. (in-
put; no default allowed).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_IMPCHAR_ONEPT

**Python syntax**: `ierr = har_impchar_onept(name, hptold, hpt, rpt, lpt, cpt)`

Use this API to modify or add new one data point to harmonics impedance characteristics table in the
working case. This API is used to add one new data point of H, R/R0, L/L0 and C/C0 data to existing table of
existing working case harmonics data. This can be used to change H, R/R0, L/L0 and C/C0 data points of ex-
isting harmonic number in the table. This API cannot be used to change table name.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_IMPCHAR_ONEPT NAME HPTOLD HPT RPT LPT CPT
Python command syntax:
ierr = har_impchar_onept(name, hptold, hpt, rpt, lpt, cpt)
Fortran command syntax:
CALL HAR_IMPCHAR_ONEPT(NAME, HPTOLD, HPT, RPT, LPT, CPT, IERR)
Where:
Character*40 NAME
Harmonics Impedance Characteristics Data table name (input; no de-
fault allowed).
Real HPTOLD
Harmonics number at point in data table where provided data is
added or changed. When HPTOLD is specified and found, the H, R/
R0, L/L0 and C/C0 values specified will be used to change existing da-
ta. When HPTOLD is zero, the H, R/R0, L/L0 and C/C0 values specified
will be used to add data point to existing data. (input; no default al-
lowed).
Real HPT
New Harmonics number to be added or changed at specified data
point (input; no default allowed).
Real RPT
Impedance characteristics R/R0 for harmonics number HPT to be
added or changed (input; 1 by default).
Real LPT
Impedance characteristics L/L0 for harmonics number HPT to be
added or changed (input; 1 by default).
Real CPT
Impedance characteristics C/C0 for harmonics number HPT to be
added or changed (input; 1 by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_IMPCHAR_PURG

**Python syntax**: `ierr = har_impchar_purg(name)`

Use this API to purge specified harmonics impedance characteristics table data from the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_IMPCHAR_PURG NAME
Python command syntax:
ierr = har_impchar_purg(name)
Fortran command syntax:
CALL HAR_IMPCHAR_PURG(NAME, IERR)
Where:
Character*40 NAME
Harmonics impedance characteristics table name (input; no default
allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_IMPCHAR_PURG_ONEPT

**Python syntax**: `ierr = har_impchar_purg_onept(name, hpt)`

Use this API to purge specified data point in harmonics impedance characteristics table.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_IMPCHAR_PURG_ONEPT NAME HPT
Python command syntax:
ierr = har_impchar_purg_onept(name, hpt)
Fortran command syntax:
CALL HAR_IMPCHAR_PURG_ONEPT(NAME, HPT, IERR)
Where:
Character*40 NAME
Harmonics impedance characteristics table name (input; no default
allowed).
Real HPT
Harmonic number (H) at a point in data table where H, R/R0, L/) and
C/C0 data is purged (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_INDMC

**Python syntax**: `ierr = har_indmc(ibus,id,intgar,realar,charar)`

Use this API to modify or add new harmonics induction machine data to the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_INDMC IBUS ID INTGAR(1)..INTGAR(2) REALAR(1) CHARAR(1)..CHARAR(3)
Python command syntax:
ierr = har_indmc(ibus,id,intgar,realar,charar)
Fortran command syntax:
CALL HAR_INDMC(IBUS,ID,INTGAR,REALAR,CHARAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
induction machine identifier (input; '1' by default).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
INTGAR(2)
Harmonics Type (1 by default)
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
Harmonics Quality (1.0 by default)
Character*40 CHARAR (3)
array of 3 elements specifying (input).
CHARAR(1)
Harmonics Impedance Characteristics Name
CHARAR(2)
Harmonics Voltage Source Table Name
CHARAR(3)
Harmonics Current Source Table Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_INDMC_CHNG

**Python syntax**: `ierr = har_indmc_chng(ibus,id,intgar,realar,charar)`

Use this API to modify harmonics induction machine data to the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_INDMC_CHNG IBUS ID INTGAR(1)..INTGAR(2) REALAR(1)
CHARAR(1)..CHARAR(3)
Python command syntax:
ierr = har_indmc_chng(ibus,id,intgar,realar,charar)
Fortran command syntax:
CALL HAR_INDMC_CHNG(IBUS,ID,INTGAR,REALAR,CHARAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
induction machine identifier (input; '1' by default).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
INTGAR(2)
Harmonics Type (1 by default)
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
Harmonics Quality (1.0 by default)
Character*40 CHARAR (3)
array of 3 elements specifying (input).
CHARAR(1)
Harmonics Impedance Characteristics Name
CHARAR(2)
Harmonics Voltage Source Table Name
CHARAR(3)
Harmonics Current Source Table Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_INDMC_PURG

**Python syntax**: `ierr = har_indmc_purg(ibus,id)`

Use this API to purge specified harmonics induction machine data from the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_INDMC_PURG IBUS ID
Python command syntax:
ierr = har_indmc_purg(ibus,id)
Fortran command syntax:
CALL HAR_INDMC_PURG(IBUS, ID, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
induction machine identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_LOAD

**Python syntax**: `ierr = har_load(ibus,id,intgar,realar,charar)`

Use this API to modify or add new harmonics load data to the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_LOAD IBUS ID INTGAR(1)..INTGAR(2) REALAR(1) CHARAR(1)..CHARAR(3)
Python command syntax:
ierr = har_load(ibus,id,intgar,realar,charar)
Fortran command syntax:
CALL HAR_LOAD(IBUS,ID,INTGAR,REALAR,CHARAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
load identifier (input; '1' by default).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
INTGAR(2)
Harmonics Type (1 by default)
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
Harmonics Quality (1.0 by default)
Character*40 CHARAR (3)
array of 3 elements specifying (input).
CHARAR(1)
Harmonics Impedance Characteristics Name
CHARAR(2)
Harmonics Voltage Source Table Name
CHARAR(3)
Harmonics Current Source Table Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_LOAD_CHNG

**Python syntax**: `ierr = har_load_chng(ibus,id,intgar,realar,charar)`

Use this API to modify harmonics load data to the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_LOAD_CHNG IBUS ID INTGAR(1)..INTGAR(2) REALAR(1)
CHARAR(1)..CHARAR(3)
Python command syntax:
ierr = har_load_chng(ibus,id,intgar,realar,charar)
Fortran command syntax:
CALL HAR_LOAD_CHNG(IBUS,ID,INTGAR,REALAR,CHARAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
load identifier (input; '1' by default).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
INTGAR(2)
Harmonics Type (1 by default)
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
Harmonics Quality (1.0 by default)
Character*40 CHARAR (3)
array of 3 elements specifying (input).
CHARAR(1)
Harmonics Impedance Characteristics Name
CHARAR(2)
Harmonics Voltage Source Table Name
CHARAR(3)
Harmonics Current Source Table Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_LOAD_PURG

**Python syntax**: `ierr = har_load_purg(ibus,id)`

Use this API to purge specified harmonics load data from the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_LOAD_PURG IBUS ID
Python command syntax:
ierr = har_load_purg(ibus,id)
Fortran command syntax:
CALL HAR_LOAD_PURG(IBUS, ID, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
load identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_MACH

**Python syntax**: `ierr = har_mach(ibus,id,intgar,realar,charar)`

Use this API to modify or add new harmonics machine data to the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_MACH IBUS ID INTGAR(1)..INTGAR(2) REALAR(1) CHARAR(1)..CHARAR(3)
Python command syntax:
ierr = har_mach(ibus,id,intgar,realar,charar)
Fortran command syntax:
CALL HAR_MACH(IBUS,ID,INTGAR,REALAR,CHARAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
INTGAR(2)
Harmonics Type (1 by default)
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
Harmonics Quality (1.0 by default)
Character*40 CHARAR (3)
array of 3 elements specifying (input).
CHARAR(1)
Harmonics Impedance Characteristics Name
CHARAR(2)
Harmonics Voltage Source Table Name
CHARAR(3)
Harmonics Current Source Table Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_MACH_CHNG

**Python syntax**: `ierr = har_mach_chng(ibus,id,intgar,realar,charar)`

Use this API to modify harmonics machine data to the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_MACH_CHNG IBUS ID INTGAR(1)..INTGAR(2) REALAR(1)
CHARAR(1)..CHARAR(3)
Python command syntax:
ierr = har_mach_chng(ibus,id,intgar,realar,charar)
Fortran command syntax:
CALL HAR_MACH_CHNG(IBUS,ID,INTGAR,REALAR,CHARAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
machine identifier (input; '1' by default).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
INTGAR(2)
Harmonics Type (1 by default)
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
Harmonics Quality (1.0 by default)
Character*40 CHARAR (3)
array of 3 elements specifying (input).
CHARAR(1)
Harmonics Impedance Characteristics Name
CHARAR(2)
Harmonics Voltage Source Table Name
CHARAR(3)
Harmonics Current Source Table Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_MACH_PURG

**Python syntax**: `ierr = har_mach_purg(ibus,id)`

Use this API to purge specified harmonics machine data from the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_MACH_PURG IBUS ID
Python command syntax:
ierr = har_mach_purg(ibus,id)
Fortran command syntax:
CALL HAR_MACH_PURG(IBUS, ID, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
mach identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_MTDC

**Python syntax**: `ierr = har_mtdc(name,ibus,intgar,charar)`

Use this API to modify or add new harmonics Multi Terminal DC data to the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_MTDC NAME IBUS INTGAR(1) CHARAR(1) CHARAR(2)
Python command syntax:
ierr = har_mtdc(name,ibus,intgar,charar)
Fortran command syntax:
CALL HAR_MTDC(NAME,IBUS,INTGAR,CHARAR,IERR)
Where:
Character*12 NAME
multi term dc line name (input; no default allowed).
Integer IBUS
converter bus number (input; no default allowed).
Integer INTGAR (1)
array of 1 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
Character*40 CHARAR (2)
array of 2 elements specifying (input).
CHARAR(1)
Harmonics Voltage Source Table Name
CHARAR(2)
Harmonics Current Source Table Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_MTDC_CHNG

**Python syntax**: `ierr = har_mtdc_chng(name,ibus,intgar,charar)`

Use this API to modify harmonics Multi Terminal DC data in the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_MTDC_CHNG NAME IBUS INTGAR(1) CHARAR(1) CHARAR(2)
Python command syntax:
ierr = har_mtdc_chng(name,ibus,intgar,charar)
Fortran command syntax:
CALL HAR_MTDC_CHNG(NAME,IBUS,INTGAR,CHARAR,IERR)
Where:
Character*12 NAME
multi term dc line name (input; no default allowed).
Integer IBUS
converter bus number (input; no default allowed).
Integer INTGAR (1)
array of 1 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
Character*40 CHARAR (2)
array of 2 elements specifying (input).
CHARAR(1)
Harmonics Voltage Source Table Name
CHARAR(2)
Harmonics Current Source Table Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_MTDC_PURG

**Python syntax**: `ierr = har_mtdc_purg(name, ibus)`

Use this API to purge specified harmonics Multi Terminal DC data from the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_MTDC_PURG NAME IBUS
Python command syntax:
ierr = har_mtdc_purg(name, ibus)
Fortran command syntax:
CALL HAR_MTDC_PURG(NAME, IBUS, IERR)
Where:
Character*12 NAME
multi term dc line name (input; no default allowed).
Integer IBUS
converter bus number (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_PASSIVE_FILTER

**Python syntax**: `ierr = har_passive_filter(ibus,id,intgar,realar)`

Use this API to modify or add new harmonics passive filter data to the working case. The passive filter
added gets represented as the fixed bus shunt in the power flow case. Therefore, the passive filter identifi-
er (ibus, id) specified should not exist as the fixed bus shunt identifier (ibus, id) in the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_PASSIVE_FILTER IBUS ID INTGAR(1) INTGAR(2) INTGAR(3) REALAR(1)
REALAR(2) REALAR(3)
Python command syntax:
ierr = har_passive_filter(ibus,id,intgar,realar)
Fortran command syntax:
CALL HAR_PASSIVE_FILTER(IBUS,ID,INTGAR,REALAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
passive filter identifier (input; no default allowed).
Integer INTGAR (3)
array of 3 elements specifying (input).
INTGAR(1)
Current Control State (alias is HSTATE) (1 by
default)
INTGAR(1) = 0
Not active in harmonics
INTGAR(1) = 1
Active in harmonics
INTGAR(2)
units in which impedance or admittance data
(RG, XB1, XB2) are specified (alias is CZY) (0
by default)
INTGAR(2) = 0
Impedance expressed in PU on bus voltage
and system MVA base
INTGAR(2) = 1
Admittance expressed in PU on bus voltage
and system MVA base
INTGAR(2) = 2
Admittance expressed in MW and MVAR at 1
PU voltage
INTGAR(2) = 3
Impedance expressed in ohms (XB1 and XB2
expressed as positive for inductive and nega-
tive for capacitive reactances)
INTGAR(2) = 4
RG is resistance, XB1 is inductive reactance
and XB2 is capacitive susceptance expressed
in PU on bus voltage and system MVA base
INTGAR(3)
configuration of impedance or admittance
data (RG, XB1, XB2) (alias is CFG) (0 by de-
fault)
INTGAR(3) = 0
RG, XB1, XB2 are connected in series
INTGAR(3) = 1
RG, XB1, XB2 are connected in parallel
INTGAR(3) = 2
RG and XB1 are connected in parallel and
that equivalent in series with XB2
INTGAR(3) = 3
RG and XB2 are connected in parallel and
that equivalent in series with XB1
Real REALAR (3)
array of 3 elements specifying (input).
REALAR(1)
RG, passive filter resistance or conductance
or MW at fundamental frequency (alias is RG)
(0.0 by default)
REALAR(2)
XB1, passive filter reactance or susceptance
or MVAR at fundamental frequency. Spec-
ify positive for inductive reactance, induc-
tive susceptance or capacitive MVAR. Specify
negative for capacitive reactance, capacitive
susceptance or inductive MVAR. (alias is XB1)
(0.0 by default)
REALAR(3)
XB2, passive filter reactance or susceptance
or MVAR at fundamental frequency. Spec-
ify positive for inductive reactance, induc-
tive susceptance or capacitive MVAR. Specify
negative for capacitive reactance, capacitive
susceptance or inductive MVAR. (alias is XB2)
(0.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_PASSIVE_FILTER_CHNG

**Python syntax**: `ierr = har_passive_filter_chng(ibus,id,intgar,realar)`

Use this API to modify harmonics passive filter data in the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_PASSIVE_FILTER_CHNG IBUS ID INTGAR(1) INTGAR(2) INTGAR(3)
REALAR(1) REALAR(2) REALAR(3)
Python command syntax:
ierr = har_passive_filter_chng(ibus,id,intgar,realar)
Fortran command syntax:
CALL HAR_PASSIVE_FILTER_CHNG(IBUS,ID,INTGAR,REALAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
passive filter identifier (input; no default allowed).
Integer INTGAR (3)
array of 3 elements specifying (input).
INTGAR(1)
Current Control State (alias is HSTATE) (1 by
default)
INTGAR(1) = 0
Not active in harmonics
INTGAR(1) = 1
Active in harmonics
INTGAR(2)
units in which impedance or admittance data
(RG, XB1, XB2) are specified (alias is CZY) (0
by default)
INTGAR(2) = 0
Impedance expressed in PU on bus voltage
and system MVA base
INTGAR(2) = 1
Admittance expressed in PU on bus voltage
and system MVA base
INTGAR(2) = 2
Admittance expressed in MW and MVAR at 1
PU voltage
INTGAR(2) = 3
Impedance expressed in ohms (XB1 and XB2
expressed as positive for inductive and nega-
tive for capacitive reactances)
INTGAR(2) = 4
RG is resistance, XB1 is inductive reactance
and XB2 is capacitive susceptance expressed
in PU on bus voltage and system MVA base
INTGAR(3)
configuration of impedance or admittance
data (RG, XB1, XB2) (alias is CFG) (0 by de-
fault)
INTGAR(3) = 0
RG, XB1, XB2 are connected in series
INTGAR(3) = 1
RG, XB1, XB2 are connected in parallel
INTGAR(3) = 2
RG and XB1 are connected in parallel and
that equivalent in series with XB2
INTGAR(3) = 3
RG and XB2 are connected in parallel and
that equivalent in series with XB1
Real REALAR (3)
array of 3 elements specifying (input).
REALAR(1)
RG, passive filter resistance or conductance
or MW at fundamental frequency (alias is RG)
(0.0 by default)
REALAR(2)
XB1, passive filter reactance or susceptance
or MVAR at fundamental frequency. Spec-
ify positive for inductive reactance, induc-
tive susceptance or capacitive MVAR. Specify
negative for capacitive reactance, capacitive
susceptance or inductive MVAR. (alias is XB1)
(0.0 by default)
REALAR(3)
XB2, passive filter reactance or susceptance
or MVAR at fundamental frequency. Spec-
ify positive for inductive reactance, induc-
tive susceptance or capacitive MVAR. Specify
negative for capacitive reactance, capacitive
susceptance or inductive MVAR. (alias is XB2)
(0.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_PASSIVE_FILTER_PURG

**Python syntax**: `ierr = har_passive_filter_purg(ibus,id)`

Use this API to purge specified harmonics passive filter data from the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_PASSIVE_FILTER_PURG IBUS ID
Python command syntax:
ierr = har_passive_filter_purg(ibus,id)
Fortran command syntax:
CALL HAR_PASSIVE_FILTER_PURG(IBUS, ID, IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
passive filter identifier (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_SET_PAR_LODMDL_CIGRE_MEASUREMENT

**Python syntax**: `ierr = har_set_par_lodmdl_cigre_measurement(ibus,id,realar)`

5.2.41. HAR_SET_PAR_LODMDL_CIGRE_MEASURE-
MENT
Use this API to set parameters for harmonics load data user model CIGRE_MEASUREMENT.
This API routine was first introduced in release 35.5.0.
Batch command syntax:
BAT_HAR_SET_PAR_LODMDL_CIGRE_MEASUREMENT IBUS ID REALAR(1)..REALAR(4)
Python command syntax:
ierr = har_set_par_lodmdl_cigre_measurement(ibus,id,realar)
Fortran command syntax:
CALL HAR_SET_PAR_LODMDL_CIGRE_MEASUREMENT(IBUS,ID,REALAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
load identifier (input; '1' by default).
Real REALAR (4)
array of 4 elements specifying Refer model schematic diagram in PAG
Harmonics chapter for information on each real constant.(input).
REALAR(1)
Real Constant K1 (alias is K1) (0.073 by de-
fault)
REALAR(2)
Real Constant K2 (alias is K2) (6.7 by default)
REALAR(3)
Real Constant K3 (alias is K3) (0.74 by de-
fault)
REALAR(4)
Real Constant K4 (alias is K4) (0.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met
IERR = 2
Harmonics load model parameters not set:
load not found
IERR = 3
Harmonics load model parameters not set:
model HTYP not allowed
IERR = 4
Harmonics load model parameters not set:
model does not take parameters

---

## HAR_SET_PAR_LODMDL_CIGRE_MOTIVE

**Python syntax**: `ierr = har_set_par_lodmdl_cigre_motive(ibus,id,realar)`

Use this API to set parameters for harmonics load data user model CIGRE_MOTIVE.
This API routine was first introduced in release 35.5.0.
Batch command syntax:
BAT_HAR_SET_PAR_LODMDL_CIGRE_MOTIVE IBUS ID REALAR(1)..REALAR(2)
Python command syntax:
ierr = har_set_par_lodmdl_cigre_motive(ibus,id,realar)
Fortran command syntax:
CALL HAR_SET_PAR_LODMDL_CIGRE_MOTIVE(IBUS,ID,REALAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
load identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying Refer model schematic diagram in PAG
Harmonics chapter for information on each real constant.(input).
REALAR(1)
Real Constant K1 (alias is K1) (1.0 by default)
REALAR(2)
Real Constant K2 (alias is K2) (1.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met
IERR = 2
Harmonics load model parameters not set:
load not found
IERR = 3
Harmonics load model parameters not set:
model HTYP not allowed
IERR = 4
Harmonics load model parameters not set:
model does not take parameters

---

## HAR_SET_PAR_LODMDL_CIGRE_PASSIVE

**Python syntax**: `ierr = har_set_par_lodmdl_cigre_passive(ibus,id,realar)`

Use this API to set parameters for harmonics load data user model CIGRE_PASSIVE.
This API routine was first introduced in release 35.5.0.
Batch command syntax:
BAT_HAR_SET_PAR_LODMDL_CIGRE_PASSIVE IBUS ID REALAR(1)..REALAR(1)
Python command syntax:
ierr = har_set_par_lodmdl_cigre_passive(ibus,id,realar)
Fortran command syntax:
CALL HAR_SET_PAR_LODMDL_CIGRE_PASSIVE(IBUS,ID,REALAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
load identifier (input; '1' by default).
Real REALAR (1)
array of 1 elements specifying Refer model schematic diagram in PAG
Harmonics chapter for information on each real constant.(input).
REALAR(1)
Real Constant K1 (alias is K1) (1.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met
IERR = 2
Harmonics load model parameters not set:
load not found
IERR = 3
Harmonics load model parameters not set:
model HTYP not allowed
IERR = 4
Harmonics load model parameters not set:
model does not take parameters

---

## HAR_SET_PAR_LODMDL_IEEE_2RL_PARALLEL

**Python syntax**: `ierr = har_set_par_lodmdl_ieee_2rl_parallel(ibus,id,realar)`

Use this API to set parameters for harmonics load data user model IEEE_2RL_PARALLEL.
This API routine was first introduced in release 35.5.0.
Batch command syntax:
BAT_HAR_SET_PAR_LODMDL_IEEE_2RL_PARALLEL IBUS ID REALAR(1)..REALAR(5)
Python command syntax:
ierr = har_set_par_lodmdl_ieee_2rl_parallel(ibus,id,realar)
Fortran command syntax:
CALL HAR_SET_PAR_LODMDL_IEEE_2RL_PARALLEL(IBUS,ID,REALAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
load identifier (input; '1' by default).
Real REALAR (5)
array of 5 elements specifying Refer model schematic diagram in PAG
Harmonics chapter for information on each real constant.(input).
REALAR(1)
Real Constant K1 (alias is K1) (0.8 by default)
REALAR(2)
Real Constant KM (alias is KM) (1.2 by de-
fault)
REALAR(3)
Real Constant XM (alias is XM) (0.15 by de-
fault)
REALAR(4)
Real Constant K2 (alias is K2) (0.1 by default)
REALAR(5)
Real Constant K3 (alias is K3) (8.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met
IERR = 2
Harmonics load model parameters not set:
load not found
IERR = 3
Harmonics load model parameters not set:
model HTYP not allowed
IERR = 4
Harmonics load model parameters not set:
model does not take parameters

---

## HAR_SET_PAR_LODMDL_IEEE_IM

**Python syntax**: `ierr = har_set_par_lodmdl_ieee_im(ibus,id,realar)`

Use this API to set parameters for harmonics load data user model IEEE_IM.
This API routine was first introduced in release 35.5.0.
Batch command syntax:
BAT_HAR_SET_PAR_LODMDL_IEEE_IM IBUS ID REALAR(1)..REALAR(3)
Python command syntax:
ierr = har_set_par_lodmdl_ieee_im(ibus,id,realar)
Fortran command syntax:
CALL HAR_SET_PAR_LODMDL_IEEE_IM(IBUS,ID,REALAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
load identifier (input; '1' by default).
Real REALAR (3)
array of 3 elements specifying Refer model schematic diagram in PAG
Harmonics chapter for information on each real constant.(input).
REALAR(1)
Real Constant K1 (alias is K1) (0.8 by default)
REALAR(2)
Real Constant KM (alias is KM) (1.2 by de-
fault)
REALAR(3)
Real Constant XM (alias is XM) (0.15 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met
IERR = 2
Harmonics load model parameters not set:
load not found
IERR = 3
Harmonics load model parameters not set:
model HTYP not allowed
IERR = 4
Harmonics load model parameters not set:
model does not take parameters

---

## HAR_SET_PAR_LODMDL_IEEE_MEASUREMENT

**Python syntax**: `ierr = har_set_par_lodmdl_ieee_measurement(ibus,id,realar)`

Use this API to set parameters for harmonics load data user model IEEE_MEASUREMENT.
This API routine was first introduced in release 35.5.0.
Batch command syntax:
BAT_HAR_SET_PAR_LODMDL_IEEE_MEASUREMENT IBUS ID REALAR(1)..REALAR(4)
Python command syntax:
ierr = har_set_par_lodmdl_ieee_measurement(ibus,id,realar)
Fortran command syntax:
CALL HAR_SET_PAR_LODMDL_IEEE_MEASUREMENT(IBUS,ID,REALAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
load identifier (input; '1' by default).
Real REALAR (4)
array of 4 elements specifying Refer model schematic diagram in PAG
Harmonics chapter for information on each real constant.(input).
REALAR(1)
Real Constant K1 (alias is K1) (0.073 by de-
fault)
REALAR(2)
Real Constant K2 (alias is K2) (6.7 by default)
REALAR(3)
Real Constant K3 (alias is K3) (0.74 by de-
fault)
REALAR(4)
Real Constant K4 (alias is K4) (0.0 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met
IERR = 2
Harmonics load model parameters not set:
load not found
IERR = 3
Harmonics load model parameters not set:
model HTYP not allowed
IERR = 4
Harmonics load model parameters not set:
model does not take parameters

---

## HAR_SET_PAR_LODMDL_IEEE_SKIN

**Python syntax**: `ierr = har_set_par_lodmdl_ieee_skin(ibus,id,realar)`

Use this API to set parameters for harmonics load data user model IEEE_SKIN.
This API routine was first introduced in release 35.5.0.
Batch command syntax:
BAT_HAR_SET_PAR_LODMDL_IEEE_SKIN IBUS ID REALAR(1)..REALAR(2)
Python command syntax:
ierr = har_set_par_lodmdl_ieee_skin(ibus,id,realar)
Fortran command syntax:
CALL HAR_SET_PAR_LODMDL_IEEE_SKIN(IBUS,ID,REALAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
load identifier (input; '1' by default).
Real REALAR (2)
array of 2 elements specifying Refer model schematic diagram in PAG
Harmonics chapter for information on each real constant.(input).
REALAR(1)
Real Constant K1 (alias is K1) (0.1 by default)
REALAR(2)
Real Constant K2 (alias is K2) (0.9 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met
IERR = 2
Harmonics load model parameters not set:
load not found
IERR = 3
Harmonics load model parameters not set:
model HTYP not allowed
IERR = 4
Harmonics load model parameters not set:
model does not take parameters

---

## HAR_SET_PAR_LODMDL_LARGE_ASYNC_MOTOR

**Python syntax**: `ierr = har_set_par_lodmdl_large_async_motor(ibus,id,realar)`

5.2.48. HAR_SET_PAR_LODMDL_LARGE_ASYNC_MO-
TOR
Use this API to set parameters for harmonics load data user model LARGE_ASYNC_MOTOR.
This API routine was first introduced in release 35.5.0.
Batch command syntax:
BAT_HAR_SET_PAR_LODMDL_LARGE_ASYNC_MOTOR IBUS ID REALAR(1)..REALAR(7)
Python command syntax:
ierr = har_set_par_lodmdl_large_async_motor(ibus,id,realar)
Fortran command syntax:
CALL HAR_SET_PAR_LODMDL_LARGE_ASYNC_MOTOR(IBUS,ID,REALAR,IERR)
Where:
Integer IBUS
bus number (input; no default allowed).
Character*2 ID
load identifier (input; '1' by default).
Real REALAR (7)
array of 7 elements specifying Refer model schematic diagram in PAG
Harmonics chapter for information on each real constant.(input).
REALAR(1)
Real Constant K1 (alias is K1) (0.8 by default)
REALAR(2)
Real Constant K2 (alias is K2) (0.05 by de-
fault)
REALAR(3)
Real Constant K3 (alias is K3) (0.5 by default)
REALAR(4)
Real Constant K4 (alias is K4) (0.5 by default)
REALAR(5)
Real Constant K5 (alias is K5) (-0.15 by de-
fault)
REALAR(6)
Real Constant XM (alias is XM) (0.15 by de-
fault)
REALAR(7)
Real Constant RM (alias is RM) (0.03 by de-
fault)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met
IERR = 2
Harmonics load model parameters not set:
load not found
IERR = 3
Harmonics load model parameters not set:
model HTYP not allowed
IERR = 4
Harmonics load model parameters not set:
model does not take parameters

---

## HAR_TRN

**Python syntax**: `ierr = har_trn(ibus,jbus,kbus,ckt,intgar,realar,charar)`

Use this API to modify or add new harmonics transformer data to the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_TRN IBUS JBUS KBUS CKT INTGAR(1)..INTGAR(2) REALAR(1)
CHARAR(1)..CHARAR(2)
Python command syntax:
ierr = har_trn(ibus,jbus,kbus,ckt,intgar,realar,charar)
Fortran command syntax:
CALL HAR_TRN(IBUS,JBUS,KBUS,CKT,INTGAR,REALAR,CHARAR,IERR)
Where:
Integer IBUS
bus number of from bus (input; no default allowed).
Integer JBUS
bus number of to bus (input; no default allowed).
Integer KBUS
bus number of third bus (input; 0 by default).
Character*2 CKT
transformer identifier (input; '1' by default).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
INTGAR(2)
Harmonics Type (1 by default)
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
Harmonics Quality (1.0 by default)
Character*40 CHARAR (2)
array of 2 elements specifying (input).
CHARAR(1)
Harmonics Impedance Characteristics Name
CHARAR(2)
Harmonics Current Source Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_TRN_CHNG

**Python syntax**: `ierr = har_trn_chng(ibus,jbus,kbus,ckt,intgar,realar,charar)`

Use this API to modify harmonics transformer data to the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_TRN_CHNG IBUS JBUS KBUS CKT INTGAR(1)..INTGAR(2) REALAR(1)
CHARAR(1)..CHARAR(2)
Python command syntax:
ierr = har_trn_chng(ibus,jbus,kbus,ckt,intgar,realar,charar)
Fortran command syntax:
CALL HAR_TRN_CHNG(IBUS,JBUS,KBUS,CKT,INTGAR,REALAR,CHARAR,IERR)
Where:
Integer IBUS
bus number of from bus (input; no default allowed).
Integer JBUS
bus number of to bus (input; no default allowed).
Integer KBUS
bus number of third bus (input; 0 by default).
Character*2 CKT
transformer identifier (input; '1' by default).
Integer INTGAR (2)
array of 2 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
INTGAR(2)
Harmonics Type (1 by default)
Real REALAR (1)
array of 1 elements specifying (input).
REALAR(1)
Harmonics Quality (1.0 by default)
Character*40 CHARAR (2)
array of 2 elements specifying (input).
CHARAR(1)
Harmonics Impedance Characteristics Name
CHARAR(2)
Harmonics Current Source Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_TRN_PURG

**Python syntax**: `ierr = har_trn_purg(ibus,jbus,kbus,ckt)`

Use this API to purge specified harmonics transformer data from the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_TRN_PURG IBUS JBUS KBUS CKT
Python command syntax:
ierr = har_trn_purg(ibus,jbus,kbus,ckt)
Fortran command syntax:
CALL HAR_TRN_PURG(IBUS, JBUS, KBUS, CKT, IERR)
Where:
Integer IBUS
bus number of from bus (input; no default allowed).
Integer JBUS
bus number of to bus (input; no default allowed).
Integer KBUS
bus number of third bus (input; 0 by default).
Character*2 CKT
circuit identifier (input; '1' by default).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_VLTSRC

**Python syntax**: `ierr = har_vltsrc(name, npts, intgar, har, var, anar)`

Use this API to modify or add new harmonics voltage source table data to the working case. This API is
used to add new table of angle type data, harmonic numbers and corresponding V/V0 and Angle data
points. This can be used to add a new data point of harmonic number, V/V0 and Angle data to existing ta-
ble. This can be used to change angle type data, V/V0 and Angle data points of existing harmonic number
in the table. This API cannot be used to change table name and harmonic numbers.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_VLTSRC NAME NPTS INTGAR(1) HAR(1)..HAR(NPTS) VAR(1)..VAR(NPTS)
ANAR(1)..ANAR(NPTS)
Python command syntax:
ierr = har_vltsrc(name, npts, intgar, har, var, anar)
Fortran command syntax:
CALL HAR_VLTSRC(NAME, NPTS, INTGAR, HAR, VAR, ANAR, IERR)
Where:
Character*40 NAME
Harmonics Voltage Source Data table name (input; no default al-
lowed).
Integer NPTS
number of data points specified in the table (input; no default al-
lowed).
Integer INTGAR (1)
array of 1 elements specifying (input).
INTGAR(1)
ANTYP, Harmonics Voltage Source angle type
(1 by default)
Real HAR (NPTS)
array of 'NPTS' values specifying harmonic numbers. All the harmonic
numbers in HAR array must be non zero. (input).
Real VAR (NPTS)
array of 'NPTS' values specifying R/R0 ratio (input).
Real ANAR (NPTS)
array of 'NPTS' values specifying L/L0 ratio (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_VLTSRC_CHNG

**Python syntax**: `ierr = har_vltsrc_chng(name, npts, intgar, har, var, anar)`

Use this API to change harmonics voltage source table data in the working case. This API is used to change
angle type data, V/V0 and Angle data points of existing harmonic number and existing table in working
case harmonics data. This API cannot be used to change table name and harmonic numbers. All the har-
monic numbers in HAR array must be non zero.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_VLTSRC_CHNG NAME NPTS INTGAR(1) HAR(1)..HAR(NPTS)
VAR(1)..VAR(NPTS) ANAR(1)..ANAR(NPTS)
Python command syntax:
ierr = har_vltsrc_chng(name, npts, intgar, har, var, anar)
Fortran command syntax:
CALL HAR_VLTSRC_CHNG(NAME, NPTS, INTGAR, HAR, VAR, ANAR, IERR)
Where:
Character*40 NAME
Harmonics Voltage Source Data table name (input; no default al-
lowed).
Integer NPTS
number of data points specified in the table (input; no default al-
lowed).
Integer INTGAR (1)
array of 1 elements specifying (input).
INTGAR(1)
ANTYP, Harmonics Voltage Source angle type
(1 by default)
Real HAR (NPTS)
array of 'NPTS' values specifying harmonic numbers. All the harmonic
numbers in HAR array must be non zero. (input).
Real VAR (NPTS)
array of 'NPTS' values specifying magnitude (input).
Real ANAR (NPTS)
array of 'NPTS' values specifying angle (input).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_VLTSRC_CHNG_NAME

**Python syntax**: `ierr = har_vltsrc_chng_name(name, namnew, intgar)`

Use this API to change harmonics voltage source table name in the working case. This API is used to
change table name from working case harmonics data. NAMNEW must not exist in working case har-
monics data. NAME must be provided and it must exist in working case harmonics data, then table name
changed from NAME to NAMNEW.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_VLTSRC_CHNG_NAME  'NAME'  'NAMNEW' INTGAR
Python command syntax:
ierr = har_vltsrc_chng_name(name, namnew, intgar)
Fortran command syntax:
CALL HAR_VLTSRC_CHNG_NAME(NAME, NAMNEW, INTGAR, IERR)
Where:
Character*40 NAME
Harmonics Voltage Source table name whose name is to be changed.
NAME must be provided and it must exist in working case harmonics
data. (input; no default allowed).
Character*40 NAMNEW
New Harmonics Voltage Source table name to be assigned. NAMNEW
must not exist in working case harmonics data. (input; no default al-
lowed).
Integer INTGAR (1)
array of 1 elements specifying (input).
INTGAR(1)
ANTYP, Harmonics Voltage Source angle type
(1 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_VLTSRC_CHNG_ONEPT

**Python syntax**: `ierr = har_vltsrc_chng_onept(name, hptold, hpt, vpt, anpt)`

Use this API to modify one data point to harmonics voltage source table in the working case. This API is
used to change H, V/V0, and Angle data of existing harmonic number (HPTOLD) in the existing working
case harmonics data table. This API cannot be used to change table name.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_VLTSRC_CHNG_ONEPT NAME HPTOLD HPT VPT ANPT
Python command syntax:
ierr = har_vltsrc_chng_onept(name, hptold, hpt, vpt, anpt)
Fortran command syntax:
CALL HAR_VLTSRC_CHNG_ONEPT(NAME, HPTOLD, HPT, VPT, ANPT, IERR)
Where:
Character*40 NAME
Harmonics Voltage Source Data table name (input; no default al-
lowed).
Real HPTOLD
Harmonics number at point in data table where provided data is
changed (input; no default allowed).
Real HPT
New Harmonics number to be changed (input; no default allowed).
Real VPT
Voltage Source magnitude for harmonics number HPT to be changed
(input; 1 by default).
Real ANPT
Voltage Source angle for harmonics number HPT to be changed (in-
put; 1 by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_VLTSRC_NAME

**Python syntax**: `ierr = har_vltsrc_name(name, namnew, intgar)`

Use this API to add or change harmonics voltage source table name in the working case. This API is used to
add new table name with no harmonics data points or change table name from working case harmonics
data.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_VLTSRC_CHNG_NAME  'NAME'  'NAMNEW' INTGAR
Python command syntax:
ierr = har_vltsrc_name(name, namnew, intgar)
Fortran command syntax:
CALL HAR_VLTSRC_NAME(NAME, NAMNEW, INTGAR, IERR)
Where:
Character*40 NAME
Harmonics Voltage Source table name whose name is to be changed.
When NAME is provided, it must exist in working case harmonics da-
ta, then table name changed from NAME to NAMNEW. If NAME is
blank, a new table NAMNEW will be added with no harmonics data
points. (input; '' by default).
Character*40 NAMNEW
New Harmonics Voltage Source table name to be assigned. NAMNEW
must not exist in working case harmonics data. (input; no default al-
lowed).
Integer INTGAR (1)
array of 1 elements specifying (input).
INTGAR(1)
ANTYP, Harmonics Voltage Source angle type
(1 by default)
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_VLTSRC_ONEPT

**Python syntax**: `ierr = har_vltsrc_onept(name, hptold, hpt, vpt, anpt)`

Use this API to modify or add new one data point to harmonics voltage source table in the working case.
This API is used to add one new data point of H, V/V0, and Angle data to existing table of existing working
case harmonics data. This can be used to change H, V/V0, and Angle data points of existing harmonic num-
ber in the table. This API cannot be used to change table name.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_VLTSRC_ONEPT NAME HPTOLD HPT VPT ANPT
Python command syntax:
ierr = har_vltsrc_onept(name, hptold, hpt, vpt, anpt)
Fortran command syntax:
CALL HAR_VLTSRC_ONEPT(NAME, HPTOLD, HPT, VPT, ANPT, IERR)
Where:
Character*40 NAME
Harmonics Voltage Source Data table name (input; no default al-
lowed).
Real HPTOLD
Harmonics number at point in data table where provided data is
added or changed. When HPTOLD is specified and found, the H, V/
V0, and Angle values specified will be used to change existing data.
When HPTOLD is zero, the H, V/V0, and Angle values specified will be
used to add data point to existing data. (input; no default allowed).
Real HPT
New Harmonics number to be added or changed at specified data
point (input; no default allowed).
Real VPT
Voltage Source magnitude for harmonics number HPT to be added or
changed (input; 1 by default).
Real ANPT
Voltage Source angle for harmonics number HPT to be added or
changed (input; 1 by default).
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_VLTSRC_PURG

**Python syntax**: `ierr = har_vltsrc_purg(name)`

Use this API to purge specified harmonics voltage source table data from the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_VLTSRC_PURG NAME
Python command syntax:
ierr = har_vltsrc_purg(name)
Fortran command syntax:
CALL HAR_VLTSRC_PURG(NAME, IERR)
Where:
Character*40 NAME
Harmonics voltage source table name (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_VLTSRC_PURG_ONEPT

**Python syntax**: `ierr = har_vltsrc_purg_onept(name, hpt)`

Use this API to purge specified data point in harmonics voltage source table.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_VLTSRC_PURG_ONEPT NAME HPT
Python command syntax:
ierr = har_vltsrc_purg_onept(name, hpt)
Fortran command syntax:
CALL HAR_VLTSRC_PURG_ONEPT(NAME, HPT, IERR)
Where:
Character*40 NAME
Harmonics voltage source table name (input; no default allowed).
Real HPT
Harmonic number (H) at a point in data table where H, magnitude,
L/) and C/C0 data is purged (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_VSCDC

**Python syntax**: `ierr = har_vscdc(name,ibus,intgar,charar)`

Use this API to modify or add new harmonics VSCDC data to the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_VSCDC NAME IBUS INTGAR(1) CHARAR(1) CHARAR(2)
Python command syntax:
ierr = har_vscdc(name,ibus,intgar,charar)
Fortran command syntax:
CALL HAR_VSCDC(NAME,IBUS,INTGAR,CHARAR,IERR)
Where:
Character*12 NAME
VSC DC line name (input; no default allowed).
Integer IBUS
converter bus number (input; no default allowed).
Integer INTGAR (1)
array of 1 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
Character*40 CHARAR (2)
array of 2 elements specifying (input).
CHARAR(1)
Harmonics Voltage Source Table Name
CHARAR(2)
Harmonics Current Source Table Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_VSCDC_CHNG

**Python syntax**: `ierr = har_vscdc_chng(name,ibus,intgar,charar)`

Use this API to modify harmonics VSCDC data in the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_VSCDC_CHNG NAME IBUS INTGAR(1) CHARAR(1) CHARAR(2)
Python command syntax:
ierr = har_vscdc_chng(name,ibus,intgar,charar)
Fortran command syntax:
CALL HAR_VSCDC_CHNG(NAME,IBUS,INTGAR,CHARAR,IERR)
Where:
Character*12 NAME
VSC DC line name (input; no default allowed).
Integer IBUS
converter bus number (input; no default allowed).
Integer INTGAR (1)
array of 1 elements specifying (input).
INTGAR(1)
Harmonics Mode (1 by default)
Character*40 CHARAR (2)
array of 2 elements specifying (input).
CHARAR(1)
Harmonics Voltage Source Table Name
CHARAR(2)
Harmonics Current Source Table Name
Integer IERR
error code (output).
IERR = 0
no errors occurred
IERR = 1
prerequisite requirements for API are not met

---

## HAR_VSCDC_PURG

**Python syntax**: `ierr = har_vscdc_purg(name, ibus)`

Use this API to purge specified harmonics VSCDC data from the working case.
This API routine was first introduced in release 35.4.0.
Batch command syntax:
BAT_HAR_VSCDC_PURG NAME IBUS
Python command syntax:
ierr = har_vscdc_purg(name, ibus)
Fortran command syntax:
CALL HAR_VSCDC_PURG(NAME, IBUS, IERR)
Where:
Character*12 NAME
VSC DC line name (input; no default allowed).
Integer IBUS
converter bus number (input; no default allowed).
Integer IERR
error code (output).
IERR = 0
no error occurred
IERR = 1
prerequisite requirements for API are not met
Harmonics Data Changing APIs contains API routines specific to adding, modifying, and deleting Harmonics
data.
Chapter 6
GIC
This chapter describes the API routines used in PSS®E GIC.

---

