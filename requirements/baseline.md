# CX-1 — Engineering migration baseline

**Record:** CX1-BASE-000 | **Revision:** R000 migration draft | **Date:** 2026-11-29

**Purpose:** The single consolidated ChatGPT project source for transferring the pertinent legacy aircraft development into the CX-1 parametric engineering program. Replaces the earlier AIRFRAME-001 migration document. The original Opal project remains a historical archive. CX-1 is the owner-selected current name; the neutral stable prefix `CX1` is proposed for internal component IDs. This is a migration of design intent, not a released CAD model, verified structural design, or airworthiness determination. No benchmark geometry has been inspected for this record.

## 1. Configuration control and authority

- Current name: CX-1. Legacy alias: Opal (historical reference only; distinguish CX-1 from Scott's original Opal). Do not silently import legacy drawings, guesses, or rejected concepts.
- Owner-approved requirements govern design intent; immutable, owner-designated benchmark governs protected exterior reference geometry. Conflicts are reported and resolved by the owner, not silently overwritten. The repository's approved release is the authoritative mathematical definition once established. Chat memory is not an engineering database.
- Status vocabulary: `legacy_intent` (carried forward, not reverified), `proposed`, `measured` (with source and method), `approved` (owner decision), `verified` (specific test and evidence), `superseded`, `unknown`. Approval and verification are separate properties; neither implies airworthiness.
- Internal units proposed: millimeters, kilograms, seconds, radians for calculations; degrees where explicitly stated. Preserve original imperial inputs and conversions. All conversions below are arithmetic, not measurements. STL has no inherent units.
- Proposed aircraft body axes: X forward, Y right, Z down (right-handed). Origin and benchmark-to-body transform TBD. Component-local coordinate frames and datum IDs required. Do not move or rescale original benchmark bytes.

## 2. Retained configuration and dimensions

All entries are legacy design intent unless otherwise noted; approximate, conceptual and unverified dimensions must not be treated as manufacturing specifications. Benchmark extraction may reveal discrepancies. Blank/TBD values are deliberately not invented.

| Stable proposed ID | Assembly / parameter | Original value or intent | Metric equivalent / qualification |
|---|---|---|---|
| CX1-100 | Aircraft exterior | Single-seat composite sport aircraft; pusher architecture; smooth tapered aft fuselage; twin vertical stabilizers and rudders | Propulsion selection, exact dimensions and flight envelope TBD |
| CX1-101 | Nose/chines | F-22-inspired side chines extending to wing leading edge; smooth exterior except intentional features | Preserve benchmark feature curves |
| CX1-120 | Canopy | Low rounded acrylic dome; F-35-inspired frame; dome flush with frame and frame flush with fuselage | Geometry and joint definition to extract |
| CX1-120-P01 | Dome acrylic thickness | 0.25 in nominal | 6.35 mm |
| CX1-120-P02 | Frame rim thickness | 1.00 in | 25.40 mm; confirm measurement direction |
| CX1-120-P03 | Frame band height | 3.25 in (replaces 4.25 in) | 82.55 mm |
| CX1-110-P01 | Fuselage nominal shell thickness | 0.25 in | 6.35 mm; conceptual envelope, not laminate schedule |
| CX1-111-P01 | Continuous rectangular keel | 2 in tall × 4 in wide, nose to tail | 50.8 × 101.6 mm; structural form TBD |
| CX1-112-P01 | Bulkheads | 3: B1 near canopy trailing edge; B2 mid; B3 aft near 3/4 chord | Exact stations TBD |
| CX1-112-P02 | Bulkhead nominal thickness | 2.00 in each | 50.8 mm; conceptual envelope |
| CX1-113-P01 | Floor plates | 4: P1 nose–B1, P2 B1–B2, P3 B2–B3, P4 B3–tail | Exact boundaries TBD |
| CX1-113-P02 | Floor plate nominal thickness | 1.00 in each, previously modeled solid | 25.4 mm; actual structural buildup TBD |
| CX1-114 | Seat | Integrated, moderately reclined, above keel near B1/B2 | Pilot fit and restraint geometry TBD; latest reference dummy 6 ft (1828.8 mm) |
| CX1-200 | Wings | Straight rectangular planform intent; fixed span in flight; entire left/right wings removable at fuselage root extensions for storage/transport | No folding, telescoping, or in-flight span change |
| CX1-200-P01 | Individual removable wing span | Approximately 10 ft | 3048 mm approximate; not total aircraft span |
| CX1-200-P02 | Chord | Historical 5 ft | 1524 mm provisional; measure actual benchmark |
| CX1-210 | Permanent wing box | Fuselage-integrated channel accepts interleaving left/right main spar extensions | Geometry, load paths, dimensions TBD |
| CX1-220 | Main spar interface | Sailplane-style interleaving extensions: left mates into right, both seat in permanent wing box; two structural pins | Pin spacing, diameter, materials, load transfer, retention and assembly access TBD |
| CX1-230 | Secondary structure | Wing ribs, front/rear spar locating interfaces; carbon locating dowels proposed | Dowel load-bearing capability not established; rib count/stations and spar sizes TBD |
| CX1-231 | Removable connections | Quick-connect fuel and electrical interfaces at roots; dual connections discussed | Number, redundancy, sealing, fail-safe behavior and allocation TBD |
| CX1-240 | Leading-edge slats | Near-full-span slats; conformal flush retracted pocket with smooth chamfered aft transition; rounded main-wing nose; rounded/blunt underside of slat; trimmed thin slat tail | Preserve airflow entry; do not infer slot gap, angle, stroke or track path |
| CX1-240-P01 | Slat coverage | Approx. 6 in root-side and 6 in tip-side allowances; historical wording at root ambiguous | 152.4 mm each as legacy input; confirm datum and direction before use |
| CX1-241-P01 | Preliminary slat braces | 1 in tall × 0.5 in wide; 2–3 per span in visual model; curved to conform | 25.4 × 12.7 mm; illustrative only, not verified structural supports |
| CX1-250 | Trailing-edge controls | Six locations: 2 outboard ailerons, 2 inboard wing flaps between rudders and fuselage, 2 central fuselage trailing-edge surfaces | Exact spans, chord fractions and hinge axes TBD; do not confuse location count with actuator count |
| CX1-251 | Central split brakes | Proposed linked upper/lower carbon-sandwich clamshell panels, one linear actuator per assembly; pitch-control capability desired | Kinematic feasibility, redundancy and authority TBD |
| CX1-251-P01 | Lower-only camber mode | Desired lower panel deflection 15–50 degrees with upper held neutral | Proposed mode, not a flight limit; linkage design unresolved |
| CX1-300 | Twin vertical rudders | Investigate centrally pivoted all-moving rudder/torque-tube topology versus balanced hinged rudder; internal hardware preferred | Final selection, bearings, tabs, stability and actuator sizing TBD |
| CX1-260 | Fuel architecture | Center fuselage tank feeds engine; optional left/right wing tanks transfer evenly and simultaneously into center tank | Tank capacity, usable volume, pumps/vents, monitoring, fire protection and failure behavior TBD |
| CX1-400 | Landing gear | Lightweight retractable gear; integrated oleo with spring/damping, shimmy control and conformal flush fairing; central or bicycle gear with outriggers under study | No final gear layout or design dimensions selected |
| CX1-500 | Propulsion | Pusher prop; Hirth 3503 was earlier structural reference; alternative engines studied | No final engine, propeller or mounting release |

## 3. Single dorsal speed brake — retained geometry

Component `CX1-130`. This is the only accepted dorsal brake location: fuselage centerline immediately aft of canopy and forward of B1. It retracts into a close-fitting housing, with cap flush with the external skin (not hidden beneath an extra cover). Deployed/retracted configurations are generated from one definition when mechanism is established.

| Parameter ID | Original value | Metric equivalent |
|---|---|---|
| CX1-130-P01 | Width along curved surface arc: 20.00 in, centered | 508.0 mm arc length, not projected width |
| CX1-130-P02 | Total deployed height above surface: 3.50 in | 88.90 mm |
| CX1-130-P03 | Main perforated web height: 3.00 in | 76.20 mm |
| CX1-130-P04 | Web fore-aft thickness: 0.50 in | 12.70 mm |
| CX1-130-P05 | Cap fore-aft thickness: 1.00 in | 25.40 mm |
| CX1-130-P06 | Two outer circular holes: 2.00 in diameter each | 50.80 mm |
| CX1-130-P07 | One center circular hole: 2.50 in diameter | 63.50 mm |

Cap vertical height, exact hole centers, cross section, housing, bracing, actuator and travel path remain undefined; do not infer these from fore-aft thicknesses or subtract dimensions without verifying their datum. Coordinate with central split brakes to study pitching moments and control allocation, not assume cancellation or safe in-flight operation. Prior local fairing allowance: up to 1 mm for minor mismatches only within authorized scope; log the correction and protect intentional edges/gaps. No alternate aft-fuselage brake.

## 4. Systems requirements and open studies

- CX1-600 flight controls: investigate fly-by-wire, independent actuation where justified, position sensing, redundancy, trim, autopilot, load/limit protection, fault detection and degraded modes. Actuator counts, control allocation and architecture remain unresolved. Flight-critical control software is not approved for use.
- CX1-700 multifunction display: airspeed, altitude, attitude, maps and glide radius; autopilot course/altitude settings and trim; engine RPM and temperatures; center and wing tank levels and transfer status; actual/requested positions of slats/flaps/ailerons/brakes; environmental control; supplemental oxygen level/flow; lighting; communications; fault codes/warnings/alarms; interactive checklists; protected ground-only control testing; data logging and interfaces. HUD (retractable/foldable, high visibility and flight symbology) and supplemental oxygen/vital monitoring are study items, not validated low-visibility flight capability or medical/oxygen control systems.
- CX1-800 electrical: power distribution, wiring, connectors, sensor networks, redundancy, failure modes and electromagnetic compatibility TBD. No specific bus, fiber network, power budget or device count approved.
- CX1-900 analysis: develop mass/balance, aerodynamic, structural, aeroelastic, fatigue, mechanism, thermal, systems safety and manufacturing models with explicit assumptions, traceable material properties, validation and qualified review. Historical cruise ~200 mph, stall targets and empty weight ~240 lb were aspirations; do not adopt as requirements or achieved performance. No approved aerobatic envelope or flight limits.
- Materials intent: lightweight composite structure; titanium/carbon hybrids, titanium control surfaces, sandwich panels and alternative materials were explored. No laminate schedules, load allowables or validated material selections established by this handoff.

## 5. Superseded and excluded

- Telescopic and folding wings; fixed-span removable wings supersede these concepts.
- Any alternate dorsal or aft fuselage drag brake; only CX1-130 retained.
- Earlier 4.25 in canopy band; use 3.25 in legacy design input.
- Rejected canopy recess/step, altered chines, distorted wing edges and rudders; preserve benchmark rather than recreate rejected imagery.
- Prior four-elevon architecture is not current; use six trailing-edge locations above and reassess control authority.
- Do not treat proposed split rudder drag brakes, perforated split panels, reverse-prop dives, extreme low-visibility landing capability, or historical performance targets as approved capabilities.
- Do not upload duplicate old STL files, intermediate renderings, long chat transcripts, or previous migration documents as active sources. Archive them outside current project.

## 6. Mathematical CAD workflow

1. **Ingest:** owner supplies one definitive original STL. Record filename, SHA-256, original units (independently confirm), mesh bounds, triangle counts, disconnected components, watertightness, geometry defects and configuration (slat/brake positions). Unknown source details remain unknown. Store raw bytes immutable, with an explicit benchmark-to-body coordinate transform.
2. **Extract:** obtain section coordinate arrays, local feature curves, wing airfoils, fuselage cross sections, root junctions, chines, canopy perimeter and mechanism interfaces. Initial fuselage section spacing 12 in (304.8 mm), supplemented at critical stations and where fit error requires. Preserve sampled data, units, plane and provenance.
3. **Fit:** use appropriate Bézier or B-spline curves and NURBS surfaces; retain degree, control points, knots, weights, trims and fitting settings. Loft coherent sections with intentional feature continuity. Do not assume a mesh recovers the exact original CAD definition. Retain exact mesh for protected regions until fitted replacement is explicitly approved.
4. **Derive:** surface offsets define provisional inner envelopes (handle self-intersections/thin areas); plane intersections produce ribs/bulkheads; Boolean operations create cuts and openings; constraints and transforms define assembly interfaces; kinematic laws define moving parts and swept volumes. Store dependency graph and equations rather than duplicate geometry files.
5. **Check:** checksum original file; compare protected geometry to benchmark and previous release; evaluate bidirectional sampled deviation (maximum observed, RMS, sample resolution), cross-section fit, feature alignment, curvature continuity, solid validity, clearances, intended overlaps, symmetry/asymmetry, mass properties where material definitions exist, and configuration regressions. Set numerical tolerances only after inspecting reference quality; distinguish CAD tolerance, fit tolerance and manufacturing tolerance. Do not claim exact Hausdorff bounds from sampling alone.
6. **Review:** preliminary brief and explicit implementation approval; run deterministic generator and tests; independently inspect failures; provide actual CAD-derived JPEG previews with overlays and measured change report; obtain final approval before merging/releasing. STEP/STL only when needed; preview approval required before STL generation. Use high-poly smooth watertight exports where solid closure is intended and feasible; file-size cap set per request. No illustrative generated image may substitute for an accurate CAD preview.
7. **Release:** tag approved revisions, record commit hash, change scope, affected parameters, tests and limitations. Structural, aerodynamic and airworthiness validation are separate from geometry checks.

## 7. Technical drawing and routine deliverables

Legacy standard OPAL-TDS-001 is carried forward as proposed `CX1-TDS-001`: top, bottom, left side, right side, front, rear orthographic; front, rear and underside isometric; fuselage centerline section; wing cross section; transverse fuselage sections. Default technical scale 1:32 if requested. Use black variable engineering line weights, transparent interior/background on outlines, individually export SVG/transparent PNG/scaled PDF as requested. Include canopy installed/open states; slat and brake deployed/retracted states; root/midspan/tip airfoil sections; relevant internal overlays (keel, bulkheads, floors, spars, ribs); hinge and intended feature lines. CAD-derived views only. DAT requests require copy-paste coordinate strings with coordinate convention and normalization stated. Do not use JPG for transparency; use PNG or SVG instead.

Default change deliverable: one compact brief, parameter diff, affected dependencies, numerical verification report and lightweight CAD-derived views. Store generated exports only if necessary. Do not recreate the full aircraft STL for routine iterations.

## 8. Engineering database and repository

Proposed private repository: `cx-1-engineering` (not created by this record). GitHub is durable version control, not the geometry solver. Codex runs scripts in a configured environment. Use minimal initial stack: Python, NumPy, SciPy, Trimesh, CadQuery/Open CASCADE and Pytest; add visualization, FreeCAD and specialized simulation software only as required. Pin package versions and record reproducible commands.

Initial repository layout (create only when needed):
- `README.md` — identity, scope, setup, build/release instructions.
- `AGENTS.md` — persistent Codex engineering rules: protect reference, enforce approval boundaries, run checks, report evidence and limitations.
- `requirements/baseline.md` — this migration source, retained unchanged; subsequent approved decisions separate.
- `parameters/aircraft.yaml` — machine-readable typed parameters: stable ID, name, value, units, original input, source/revision, approval/verification status, constraints and dependencies. Unknown values explicitly null. Store only confirmed facts as measured/verified; seed legacy records as legacy_intent.
- `benchmark/manifest.yaml` — reference URI/location, original filename, checksum, units, transform, mesh inspection and configuration. Large binary stored privately using appropriate storage or Git LFS when available; no public disclosure or duplication.
- `geometry/` — mathematical definitions and deterministic generators; reusable section arrays and fit data.
- `assemblies/` — datums, interfaces, dependency graph and kinematics.
- `tests/` — benchmark, geometry, interface, motion, consistency and regression tests.
- `decisions/` — engineering change requests, rejected alternatives, approval evidence and revisions.
- `reports/` — concise measurements and verification summaries; additional analysis/materials folders when needed. Generated caches, exports and bulky simulation results excluded from routine commits.

Use a protected approved branch where possible; separate development branches for alternative geometry. Agents submit changes via pull requests; independent checks and owner approval precede merge. GitHub connector access does not automatically grant Codex environment execution or access to a new repository. Verify permissions and setup. Do not commit confidential data to a public repository.

## 9. First engineering milestone

CX1-M00: establish reference and reproducibility before structural development. Inspect and hash supplied benchmark; confirm units, coordinate axes, component segmentation, and whether geometry is deployed or retracted. Produce measured geometry inventory, feature/datum map, sectional arrays and a prioritized fitting/verification plan. Freeze only explicitly approved values. No exterior changes or STL export.

CX1-M01: establish a hybrid master by preserving original exterior and generating a small parametric internal reference component using measured geometry. Demonstrate repeatable regeneration, dimensional comparison and regression tests. Do not infer structural sufficiency.

CX1-M02: develop permanent wing box, interleaving removable main spars and locating interfaces, ribs/secondary spars and aileron cutouts; reserve slat track and fuel envelopes; evaluate load paths, access, assembly, clearances and material choices. Only then develop actual slat tracks around the structural framework. Do not release geometry without review or freeze structural sizes without appropriate loads/analysis.

## 10. Transfer instructions

Create a new ChatGPT project named `CX-1 | Digital Engineering`. Project-only memory is recommended for clean isolation; default memory is an option if outside conversations or ChatGPT Work are needed. Upload only this baseline and the owner-designated benchmark STL initially. Save concise project instructions in Project settings. Keep legacy project as archive. Create or select a private GitHub repository, grant connector access, provide its URL in the new project and configure Codex separately. Record migration approval and benchmark details before starting implementation. This document is a best-effort synthesis of available legacy context and earlier handoff, not an exhaustive audit of every old chat, drawing or file. If an important decision is missing or conflicts with the benchmark, retrieve the specific archive evidence rather than importing everything.
