# Tamping station A

### Download and print

- [Combined Bambu Studio project](print/Espresso%20station%20-%20selected%20print%20plates.3mf)
  includes the tray, cradle and baskets, selected knock bin, matching
  ballast base, and optional flat-deck fit test. Use Plate 3 to replace
  only the bin. See the [slice check](print/combined-project-slice-check.json).
- [Selected knock-bin replacement](print/Knock%20box%20-%2016.1%20mm%20sockets.3mf)
  uses the two-dot fit on all four sockets. It prints the bin by itself
  for the ballast base you already printed.
- [Tighter knock-box socket samples](print/Knock%20box%20-%20snug%20socket%20fit%20samples.3mf)
  compares two deeper fits on the printed ballast base before another bin
  reprint.
- [First knock-box socket retrofit](print/Knock%20box%20-%20post%20socket%20retrofit.3mf)
  pairs a revised bin with the existing ballast base. The project includes
  a small fit sample and the full replacement bin on separate plates.
- [Flat-deck fit test](print/Espresso%20station%20-%20flat%20deck%20fit%20test.3mf)
  prints a single, nearly solid insert for the existing keyed cradle. Use it
  to establish where the actual portafilter bears before sizing the liner
  and basket relief. See the [preview](print/solid-deck-test-preview.png).
- [Earlier floor-supported sleeve project](print/Espresso%20station%20-%20floor-supported%20sleeve.3mf)
  has the replaceable, floor-supported sleeve. The editable CAD is
  [layout-a-floor-sleeve.sc](layout-a-floor-sleeve.sc).
- [Integral-seat revision](print/Espresso%20station%20-%20integral%20seat.3mf)
  is the one-piece cradle option.
- [Reinforced removable-seat revision](print/Espresso%20station%20-%20reinforced%20seat.3mf)
  is the previous four-plate project.
- [First rounded insert revision](print/Espresso%20station%20-%20soft%20insert%20rims.3mf)
  is the previous four-plate project.
- [Earlier fit-test baseline](print/Espresso%20station%20-%20swept%20rim.3mf)
  is the four-plate project with the original brown insert lips.
- The projects target the P1S with a 0.4 mm nozzle and Textured PEI. See the
  [slice check](print/floor-sleeve-slice-check.json) and
  [CAD fit checks](print/floor-sleeve-fit-check.json) for the current version.

The release notes below describe the design history. Paths under `build/`
refer to local development exports.

## Combined print project and dowel

Use a smooth Ø25 × 140 mm hardwood dowel in the Ø25.7 mm bores. Centered
in the 120 mm-wide bin, it projects about 10 mm on each side. Ease the ends
to help them enter the bores. The printed socket retrofit matches the
original ballast base.

The combined project uses the P1S, 0.4 mm nozzle, Textured PEI, 0.20 mm
layers and the verified three-wall PLA profile. All five plates dry-sliced.
The bin uses snug supports and estimates 4 hours 44 minutes and 223 g.

| Plate | Parts | Filament |
| --- | --- | --- |
| 1 | Tray | Charcoal PLA |
| 2 | Cradle and both baskets | Brown PLA |
| 3 | Selected knock bin with Ø16.1 mm sockets | Charcoal PLA |
| 4 | Original ballast base | Charcoal PLA |
| 5 | Optional flat-deck fit prototype | Charcoal PLA |

The flat deck is still a fit prototype. The final liner and basket relief
depend on that test. Full four-post fit and retention of the knock bin under
impacts still need a physical check.

## Selected knock-bin replacement

The user preferred the two-dot sample on the printed ballast base. The
replacement bin applies that Ø16.1 mm bore and 7 mm engagement at all four
posts. The walls are 3.45 mm thick before the tapered entry. The plate
contains just the bin. Reuse the original ballast base and 25 mm dowel.
The CAD source is [layout-a-selected-sockets.sc](layout-a-selected-sockets.sc).
The P1S dry-slice estimates 4 hours 44 minutes and 223 g of PLA. The geometry
matches the bin used to crop the two-dot sample. Simultaneous
fit across all four posts and retention under impacts need a physical test.

## Deeper knock-box socket fit samples

The first Ø16.4 mm sample had more play than desired. Both new samples use
7 mm of post engagement instead of 5. The tapered entrance carries over.
One dot identifies the Ø16.2 mm sample. Two dots identify the Ø16.1 mm sample.
The wall thicknesses are 3.4 mm and 3.45 mm, respectively.

Print both samples on the single test plate, clear the supports and try
each on the same post. The preferred fit seats all the way and can still
be pulled off by hand. The plate dry-sliced at 17 minutes and 8.4 g of PLA.
The checks use the original base and ballast volume.
The saved SolidCraft source opens at Ø16.2 mm. Set `knock_socket_bore` to
16.1 mm to reproduce the second sample. The selected replacement uses the
second sample's dimensions.

## Knock-box sockets for the existing ballast base

The first print could move on the ballast base. Four sockets on the underside
of the revised bin fit the existing Ø16 mm posts. The sockets have a Ø16.4 mm
bore, 3.3 mm walls, a tapered entry and 5 mm of engagement. Each opens toward
the ballast so the original 72 × 80 × 15 mm weight envelope remains available.
The post tops still bear directly on the bin floor.

[The underside view](print/knock-bin-post-socket-preview.png) shows how the
sockets match the base. Print Plate 1 and clear the supports from the sample
before trying it on an existing post. The sample is a crop of the actual
bin corner. Plate 2 prints the entire revised bin. Reuse the base and dowel.
The P1S dry-slice estimates 8 minutes and 3.7 g for the sample, and 4 hours
35 minutes and 217 g for the bin with snug supports.
The assembled meshes cleared the base and dowel through the sampled motions.
Printed grip, simultaneous fit and retention under impacts need testing.

## Flat-deck fit test

The first physical sleeve test showed that the portafilter could still rock.
The fit prototype replaces the open sleeve with a continuous flat bearing
surface at the same 25 mm seating height. The rear key and lower relief fit
the existing floor-sleeve cradle. A short front opening clears the handle,
and a larger cut below it clears the fixed sill during insertion.

The file contains only the prototype insert. It prints face down to keep the
contact surface flat. The P1S dry-slice estimates 37 minutes and 36.7 g of PLA.
The mesh passed the lift-out and guide checks against the exact cradle mate.
Use the empty portafilter and check for rocking, then use paper strips to see
where the metal rim, basket, and handle make contact. The final basket relief
and liner recess depend on that test.

## Floor-supported portafilter sleeve

The C-shaped sleeve carries the portafilter on a 25 mm wall that rests flat
on the cradle floor. The rear guide aligns the sleeve with the handle slot.
There is 0.45 mm nominal radial clearance around the sleeve. The handle sill
is 2.5 mm higher than the first rounded cradle, and the 39 mm slot and
Ø73.2 mm head opening carry over from the integral-seat version.

The [assembled and lifted views](print/floor-sleeve-preview.png) use a lighter
colour for the sleeve so its outline is easy to see. Plate 2 includes the
matching cradle and sleeve, each set to five wall loops. Print both when
switching from an older cradle. The existing tray and baskets still fit.
The sleeve prints flat with supports off. All four plates dry-sliced on the
P1S. Lift-out, floor contact, guide engagement and tool clearance passed
the mesh checks. Print fit and tamping strength still need physical testing.

## Integral portafilter seat

The removable ring and all ledges are replaced by a seat built into the
cradle at the original 41.5 mm seating plane. The stepped bore leaves a
radial shoulder 6.35 mm wide before the edge round. Solid backing runs down
to the floor along the shoulder, with a break for the handle opening.
Mesh sections at 3° intervals measured 30 mm of continuous material at
the sampled shoulder radius throughout the 288° supported arc.

The portafilter bore is Ø73.2 mm and the center well is Ø60.5 mm, each 1 mm
wider. The handle slot is 39 mm wide and its sill is 2.5 mm higher. The
measured head gauge clears at 0.85 mm offsets in each cardinal direction.
The actual handle shape determines where it rests on the sill. Tapping
and tamping loads still need physical testing.

Only the cradle needs reprinting. The P1S project applies five wall loops
to the cradle and keeps the existing global profile. Plate 2 contains
three parts and dry-slices at about 110 g of brown PLA. The tray interface,
baskets and knock box are compatible with the prior version.

## Reinforced seat and fuller basket rims

The brown print test showed that the first rim rounds were subtle and the
seat supports looked thin. The basket walls are now 3.2 mm thick, with a
1.45 mm round inside and out. The basket bores, drop-in plugs and height
are the same. The wider walls leave 9.8 mm between cradle and leveler and
8.6 mm between the baskets.

Three tapered ribs widen the seat support to 14 mm per ledge and add
backing into the cradle wall. The sections 0.5 mm inside the wall at the
centre of the ledges measure 7.9 mm thick. The seat stays at the same
height. The existing C-ring and tray fit the revised cradle in the CAD
checks. Reprint the cradle and the two baskets for this revision. The
P1S dry-slice uses 98.5 g of brown PLA for all of Plate 2. The rim feel and
cradle strength under tamping pressure still need a physical test.

## Soft insert rims

`layout-a-soft-inserts.sc` adds a 0.85 mm round to the inner basket rims
and the top edges at the finger cutouts. The cradle bore entrance and top
edges at the handle notch have a 1 mm round. The existing outer rounds,
tray locators, screw and seating ledges are retained.

`build/tamping-station-a/soft-inserts/Espresso station - soft insert rims.3mf`
updates the three parts on Plate 2. The swept-rim project remains the fit
baseline. The reloaded exports passed the existing tool, seat, basket and
screw motion gauges. The revised project dry-sliced all four plates on the
P1S with brown PLA at 93.2 g on Plate 2. Physical fit is unverified.

## Swept-rim bin and Bambu project

`layout-a-swept-rim.sc` reshapes the knock bin rim to sweep up from
about 101 mm at the front to 120 mm at the rear. Both edges of the rim
have a 1 mm round. The Ø25 mm dowel and the lift-out ballast base were
verified on the reloaded mesh. Physical impact testing is still pending.
The box and base use the same charcoal filament in the project.

`build/tamping-station-a/swept-rim/Espresso station - swept rim.3mf`
contains all four plates and the revised bin. All four were reimported and
dry-sliced on the P1S with their saved placements. The removable C-shaped
seat on the brown inserts plate rests on the ledges inside the cradle.

## Bambu Studio project

Open `build/tamping-station-a/bambu-project/Espresso station - P1S.3mf`
as a Bambu Studio project. It contains four plates, with the measured
tool-fit tray and inserts, the V4.1 rounded knock bin, and the V4 ballast
base. Filament 1 is charcoal Bambu PLA Basic. Filament 2 is brown Bambu
PLA Basic. Each plate uses one colour.

The machine profile is P1S with a 0.4 mm nozzle and Textured PEI.
The process uses 0.20 mm layers, three walls and 15% infill. The inserts
use tree supports from the bed. The bin uses tree supports for the
dowel holes. The tray and the ballast base have supports off.
The project is editable and remains unsliced. The exact file was
reimported and all four plates dry-sliced with arrangement disabled.
See `verification.json` alongside the project for bed, colour, and
plate evidence. The visible Bambu window stayed on a different project.

## Tool-fit draft

`layout-a-tool-fit.sc` uses the retakes in IMG_0268 and IMG_0269. The
tamper's widest flange is 63.9 mm, and its basket opens to 65.1 mm.
The round portafilter head is 71.0 mm, the lug span is 82.0 mm, and
the head depth is 28.3 mm. The cradle has a 72.2 mm bore, two lug reliefs,
and a lower removable seat with a trial 59.5 mm center opening.
A 250 × 184 mm tray accommodates the wider cradle and retains 11 mm
between both pairs of front holders.

The reloaded parts passed round gauges for the tools, assumed lug and
handle envelopes, and sampled screw-out and lift-out motion. Actual
seating and stability require a physical check. The two-piece
`portafilter-fit-test.3mf` uses the real cradle top and seat to check
the fit without printing the tray. Hold it while checking seating.
The shortened test piece is a dimensional gauge. The fit-test, tray
and insert plates were resliced on the P1S with their saved placement.
See `build/tamping-station-a/tool-fit` for the files and checks.

## Photo fit draft

`layout-a-measurements.sc` uses the 63.2 mm leveler body reading and
95.4 mm WDT base reading from the supplied photos. Both openings have
1.2 mm diametral allowance. The 246 × 184 mm tray gives the wider WDT
base room and preserves both 11 mm front gaps. The tamper bore is still
provisional. IMG_0257 appears to measure its separate rest, and IMG_0258
shows an axial reading. Photo interpretation and CAD gauge checks are in
`build/tamping-station-a/measurement-draft/photo-fit-notes.json`.

## Even-spaced basket study

`layout-a-baskets-spaced.sc` gives the cradle and baskets two equal 11 mm
edge-to-edge gaps on the 246 × 170 mm tray, with 9 mm outer side margins.
The row adapts to independent basket bore sizes through the
`basket_edge_gap` parameter. The existing tray-only and first basket-study
files are preserved. Basket bore and rim sizing are provisional.
The plan and fit checks are in `build/tamping-station-a/baskets-spaced`.

## Lift-out basket study

`layout-a-baskets-study.sc` is a clone of `layout-a-centered-v2.sc`. Two
drop-in dishes use the existing wells, with solid bottoms to catch coffee
grounds and 24 mm finger cutouts facing front and rear. The trial baskets
are Ø66 mm outside and Ø62 mm inside. Each bore is separately adjustable.
There is 7 mm between the baskets and 3 mm to the cradle at the closest
point. Mesh checks confirmed lift-out and clearance while turning the
cradle. Final bore, rim height and printed fit need the actual tools.
See `build/tamping-station-a/baskets-study` for the render and checks.

## Centered wide layout V2

`layout-a-centered-v2.sc` aligns the puck-screen slot with the cradle centerline
and moves the rack 11 mm in from the previous rear position. The rack has
18.7 mm to the inner rear rim and 44 mm to the nominal cradle envelope.
The existing cradle cleared its screw path on the exported mesh. The
246 × 170 mm tray re-sliced on the P1S. The plate and verification record
are in `build/tamping-station-a/centered-v2`.

## Centered wide layout

`layout-a-centered.sc` uses the 246 × 170 mm wide tray. The front row has
73 mm between centers and equal 16.375 mm outer margins. The WDT center is
halfway between the leveler and tamper centers, with approximately 5.5 mm
of nominal clearance to each tool envelope in plan. The puck-screen rack
has 55 mm of clearance from the cradle envelope. The original cradle
cleared the sampled screw path at its new location. The P1S tray dry-slice
and layout verification are in `build/tamping-station-a/centered`.
The nominal tool envelopes still need physical checks.

## Wide option · Aligned tools

`layout-a-wide.sc` is a 246 × 170 mm alternative to the 234 × 160 mm V4.1 tray.
The leveler and tamper centers share a row with 69 mm center spacing.
The screen now sits behind the leveler. Its rack is at least 56.8 mm from
the cradle envelope in plan, up from 35 mm. V4's threaded cradle passed
the sampled twist-off path in the wide tray. The wide 3MF dry-sliced on
the P1S and was resliced with the saved placement. The tool dimensions
are still provisional.

## V4.1 · Rounded knock-box rim

`layout-a-v4-1.sc` has a 1.6 mm outside round and a 1 mm inside round
around the entire bin rim. The hardwood reference has 1.5 mm end rounds.
Round the ends of the actual dowel separately. The bin fits the V4 ballast
shoe and uses the same Ø25 mm bar. The CAD checks covered axial dowel fit
and the bin lift-off path. The revised bin plate re-sliced on the P1S.
Files and the check record are in `build/tamping-station-a/v4-1`.

## V4 · Hidden screw mount and knock box

`layout-a-v4.sc` is the selected design. The cradle has an integral,
right-hand screw with a 4.5 mm lead. Turn it clockwise to seat it, and
counterclockwise up to about two turns to lift it out. The two hidden stop
surfaces register the handle notch at the front. The cup shoulder seats
on the tray. This release uses the cradle itself as the handle.

The 120 × 130 × 120 mm knock box uses a nominal Ø25 × 140 mm hardwood
dowel in Ø25.7 mm bores. Slip-on collars outside the walls can limit
sideways drift. The bin lifts off a rubber-footed ballast base for cleaning.
The base has a verified 72 × 80 × 15 mm clear envelope for removable, sealed
ballast. The attached Admiralo 3MF supplied the wooden bar and weighted-base
idea. V4 uses original geometry, with access to the ballast after printing.

The exports in `build/tamping-station-a/v4` include the four P1S projects
and `thread-fit-coupons.3mf`, a pair cut directly from the threaded parts.
Bambu Studio 2.9.2.62 dry-sliced the files in PLA at 0.20 mm and then resliced
the saved layouts. The cradle and coupon hub use build-plate-only tree
supports. The knock-bin plate uses removable tree supports for the bores.

Mesh verification sampled two complete release turns in increments of
10° or smaller and found no interference. A 0.8 mm straight pull hit the
thread. A 2° turn beyond the seated angle hit the stop. The bin, dowel and
ballast were also checked on the reloaded geometry. These are motion checks.
Printed thread fit, wear, tamping load, dowel retention and impact stability
need a prototype. The actual portafilter and WDT base still set their
final fit dimensions.

The SolidCraft replay rebuilt all six closed bodies, including the wood
dowel reference. All five printed bodies reload as watertight meshes.
SolidCraft reported small triangle angles near the screw and notches.
See `verification.json` and `production-checks.json` in the export folder.

V3 explored a pin lock and is superseded.

## V2 · SolidCraft

`layout-a-v2.sc` is the selected, editable design. The front edge is Y = 0.
The cradle is at X = 43 mm on the left as viewed from that edge. The V1
OpenSCAD prototype had the opposite handedness in physical use.

The tray has a rounded rim, first-layer edge relief and entry bevels on the
four pad recesses. The cradle has a tapered heel, rounded notch roots and
chamfered seat ledges. The exposed shell height is 54 mm. All three bodies have
print faces assigned. The foot-pad, WDT pocket and seat dimensions are
named SolidCraft parameters. The flat on the lift-out locator indexes the
handle opening.

The export folder is `build/tamping-station-a/v2-solidcraft`. It contains the
assembled STEP, print-oriented STLs, and two Bambu Studio 3MF projects.
Both projects reimported and resliced in Bambu Studio 2.9.2.62 with their
saved placements. They use a P1S, 0.4 mm nozzle, 0.20 mm layers,
three walls and PLA. The cradle plate uses build-plate-only tree supports.
The tray plate uses a single colour without generated supports. The native
project GUI could not be observed after opening the tray file.

| Plate | Model time | PLA |
| --- | --- | --- |
| Tray | 3 h 00 min | 166.6 g |
| Cradle and sample seat | 2 h 00 min | 52.0 g |

`verification.json` records the mesh and interface checks.
`production-checks.json` records the plate identities, package hashes and
slice evidence. Replay `layout-a-v2-replay.json` with `solidcraft-cli eval`.
Run `python tamping-station-a/verify_solidcraft.py build/tamping-station-a/v2-solidcraft`
against the exported files with the pinned Python environment.

The sample seat and WDT pocket still need physical dimensions. Tamping
stability, the foot-pocket bridges and rubber adhesion need a physical test.

## V1 · OpenSCAD prototype

The selected A layout uses a 234 × 160 mm tray, a deep front-left cradle,
two shallow tool wells and a rear-right WDT dock. The separate 120 × 130 mm
knock box from the brief can stand beside it. The planned footprint with
an 8 mm gap is 362 × 160 mm before accounting for the portafilter handle.

The 54 mm cradle shell lifts straight up. A D-flat on its plug aligns the
38 mm front notch. The shell bears on the deck around the locator. Three
internal shelves hold a replaceable C-shaped seat. The exported sample
seat uses a provisional 60.5 mm opening and 4 mm thickness. Set the seat
opening, height and notch clearance from the actual basket, head and
handle before relying on it for tamping. Check the fit and stability with
the real portafilter before loading it.

The tray has four Ø16.4 × 2.2 mm recesses for nominal Ø16 × 3 mm adhesive
rubber pads. A pad of that thickness projects 0.8 mm below the tray.
The WDT pocket uses a provisional Ø76 mm for the silicone base, and the
tamper and leveler wells are Ø60.5 mm. Each well has a finger scoop.
The puck-screen rack has a 61.5 × 3.2 mm vertical slot with a front
finger notch sized around the brief's 58.5 × 0.8 mm screen.

Keep the tray flat and the cradle upright. Evaluate the foot-pocket
bridges and the cradle's support shelves when slicing. Nominal bounding
boxes fit the P1S bed individually. Slicing, actual tool clearance,
adhesion of the rubber pads and tamping under load are pending.

### Rebuild V1

From the repository root, with Node and a Python environment using
`requirements-cutlery.txt`:

```sh
npm ci
node tamping-station-a/export.mjs
node tamping-station-a/export.mjs build/tamping-station-a/foot-parameter-check 18
python tamping-station-a/verify.py build/tamping-station-a/v1 build/tamping-station-a/foot-parameter-check
```

The second export changes only the foot-pad diameter for the parameter
check. The normal output contains the tray, cradle and sample seat as
separate files for independent colour and fit changes.
