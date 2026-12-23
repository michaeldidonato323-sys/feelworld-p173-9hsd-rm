# FEELWORLD 17.3" 7RU Broadcast LCD Monitor (`P173-9HSD-RM` / `B0BLCGW9W7`) & External Contoured U-Bracket — STEP AP214 CAD Models

Parametric 3D CAD models and **STEP AP214 (`ISO 10303-214 / AUTOMOTIVE_DESIGN`)** releases for:

1. **FEELWORLD 17.3" 7RU Rack Mount Broadcast LCD Monitor (`P173-9HSD-RM` / ASIN `B0BLCGW9W7`)** — `481.6 × 297.0 × 35.1 mm` w/ removable 7RU 19-inch rack ears and front pull handles (`426.0 × 297.0 × 35.1 mm` chassis without ears), 17.3" 16:9 IPS panel, front tactile buttons & rotary encoders, rear `100 × 100 mm` M4 VESA pattern, Sony V-mount battery plate, and recessed 3G-SDI / HDMI / YPbPr / DVI-I / Composite / Audio / Tally DB-9 / 4-pin XLR I/O bay.
2. **FEELWORLD / SEETEC 17.3" External 3-Piece Contoured Desktop U-Bracket Stand** — `442.0 × 150.0 × 181.0 mm` black powder-coated `3.0 mm` sheet-metal desktop stand with sweeping convex contoured baseplate, bent-up twin-ear M5 side flanges, left & right tapered vertical pivot arms, stainless `1/4"-20` socket-head cap pivot screws, `2.0 mm` nylon friction washers, and suppressible EPDM rubber feet. Designed to sit externally on top of the **VEVOR 22U Network Cabinet (`SPT-604-22`)**.
3. **Mated External Top-of-Enclosure Assembly (`P173-9HSD` on U-Bracket, `8°` Tilt)** — Monitor (rack ears removed) mounted cleanly on the U-bracket pivot axis at an ergonomic `8°` backward viewing tilt with `Z = 0.00 mm` at the steel baseplane for direct mating onto the VEVOR 22U roof (`Z = 1165.10 mm`).

![Mated FEELWORLD P173-9HSD on External U-Bracket 4-View](renders/FEELWORLD_P173_On_U_Bracket_4View.png)

![FEELWORLD P173-9HSD-RM Monitor 4-View](renders/FEELWORLD_P173-9HSD-RM_Monitor_4View.png)

![FEELWORLD 17.3" External Contoured U-Bracket 4-View](renders/FEELWORLD_17_3_U_Bracket_4View.png)

## Release STEP AP214 Files

All three **STEP AP214** multi-body assemblies are stored in `cad/` and attached to GitHub Releases:

| STEP File | Purpose | Coordinate Datum (`X, Y, Z`) |
| --- | --- | --- |
| [`cad/FEELWORLD_P173-9HSD-RM_Monitor_AP214.step`](cad/FEELWORLD_P173-9HSD-RM_Monitor_AP214.step) | Standalone 17.3" monitor w/ suppressible `RACKMOUNT_EARS_7RU_AND_HANDLES` sub-assembly | `X=0` center, `Y=0` front bezel (`+Y` rear), `Z=0` chassis bottom |
| [`cad/FEELWORLD_17_3_U_Bracket_AP214.step`](cad/FEELWORLD_17_3_U_Bracket_AP214.step) | Standalone 3-piece contoured external U-bracket stand | `X=0` center, `Y=0` pivot plane (`-Y` front lip), `Z=0` steel base bottom |
| [`cad/FEELWORLD_P173-9HSD_On_U_Bracket_Assy_AP214.step`](cad/FEELWORLD_P173-9HSD_On_U_Bracket_Assy_AP214.step) | Complete mated top-of-enclosure assembly (monitor tilted `8°` back on U-bracket) | `X=0` center, `Y=0` pivot plane, `Z=0` bracket steel baseplane |

## Controlled Mechanical Dimensions

### FEELWORLD `P173-9HSD-RM` 17.3" Broadcast Monitor

| Feature | Metric (mm) | Imperial (in) | Notes |
| --- | --- | --- | --- |
| Chassis Width (w/o Rack Ears) | `426.00 mm` | `16.77 in` | `X ∈ [-213.00, +213.00]` |
| Overall Width (w/ 7RU Rack Ears) | `481.60 mm` | `18.96 in` | `X ∈ [-240.80, +240.80]` (`EIA-310-D` slot pitch `465.125 mm`) |
| Overall Height (`7RU`) | `297.00 mm` | `11.69 in` | `Z ∈ [0.00, 297.00]` |
| Chassis Body Depth | `35.10 mm` | `1.38 in` | `Y ∈ [0.00, +35.10]` (`+47.60 mm` incl. Sony V-mount plate) |
| Front Pull Handle Projection | `32.00 mm` | `1.26 in` | `Y ∈ [-32.00, 0.00]` (part of suppressible rack-ear sub-assembly) |
| Active 17.3" 16:9 IPS Panel | `381.90 × 214.80 mm` | `15.04 × 8.46 in` | Recessed `2.80 mm` behind front bezel |
| Side Pivot Bosses (`1/4"-20`) | `Y = +17.55, Z = 148.50 mm` | `0.69", 5.85"` | Left & right vertical/depth centerlines (`±80 mm` M4 rack-ear holes) |
| Rear VESA Pattern | `100.00 × 100.00 mm` | `3.94 × 3.94 in` | `4× M4` tapped holes centered at `Z = 165.00 mm` |

### External 3-Piece Contoured U-Bracket Stand

| Feature | Metric (mm) | Imperial (in) | Notes |
| --- | --- | --- | --- |
| Outer Steel Width (`X`) | `442.00 mm` | `17.40 in` | `X ∈ [-221.00, +221.00]` (`452.00 mm` over stainless bolt heads; fits `600 mm` VEVOR 22U roof) |
| Inner Clearance Between Arms (`X`) | `430.00 mm` | `16.93 in` | `426.00 mm` monitor + `2× 2.00 mm` nylon friction washers |
| Baseplate Center Depth (`Y`) | `150.00 mm` | `5.91 in` | Sweeping convex front lip `Y = -88.00 mm` to rear `Y = +62.00 mm` |
| Baseplate End / Flange Depth (`Y`) | `100.00 mm` | `3.94 in` | `Y ∈ [-50.00, +50.00]` at left & right upturned flanges |
| Sheet-Metal Thickness | `3.00 mm` | `0.118 in` | Powder-coated steel/aluminum baseplate & tapered side arms |
| Pivot Axis Height (`Z`) | `166.00 mm` | `6.54 in` | `1/4"-20` stainless socket-head cap screws (`181.00 mm` overall arm height) |
| Flange Mounting Bolts (`2×/side`) | `Y = ±34.00, Z = 22.00 mm` | `±1.34", 0.87"` | `4× M5` stainless socket/button-head screws (flush inside arm for zero tilt interference) |
| Baseplate Mounting Holes | `3× 1/4"-20` + `4× M5` | `Ø6.6 mm` / `Ø5.5 mm` | Centerline rigging (`X = 0, ±100`) & cabinet roof bolt-down (`X = ±165, Y = ±30`) |
| Mated Monitor Clearance (`8°` Tilt) | `13.50 mm` min | `0.53 in` | Verified zero B-Rep interference across monitor, arms, hardware, and baseplate |

## Mating onto VEVOR 22U Network Cabinet (`SPT-604-22`)

- Mate the `Z = 0.00 mm` baseplane of `FEELWORLD_P173-9HSD_On_U_Bracket_Assy_AP214.step` (or suppress `EPDM_RUBBER_FEET_4X` if hard-bolting) directly onto the top roof of the VEVOR 22U cabinet (`Z = 1165.10 mm`, `600 × 600 mm` top deck).
- Position at `X = 0.00 mm` (centered horizontally with `79 mm` margin on each side) and `Y ≈ -180 to -140 mm` (forward of the top rear cable port and clearing the two `120 mm` top fan cutouts).

## Regenerating Locally

```powershell
uv venv .venv --python 3.12
uv pip install --python .venv\Scripts\python.exe cadquery pillow matplotlib numpy
.venv\Scripts\python.exe build_feelworld_p173.py
.venv\Scripts\python.exe verify_and_render.py
```
