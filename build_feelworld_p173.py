"""
FEELWORLD 17.3" 7RU Rack Mount Broadcast LCD Monitor (P173-9HSD-RM / B0BLCGW9W7)
and External 3-Piece Contoured Desktop U-Bracket Stand

Parametric 3D CAD & Multi-Body STEP AP214 Assemblies (ISO 10303-214)

Outputs three release STEP AP214 assemblies under ./cad/:
  1. FEELWORLD_P173-9HSD-RM_Monitor_AP214.step
       Standalone 17.3" broadcast monitor with suppressible 7RU 19" rackmount ears
       and front pull handles (X=0 center, Y=0 front bezel face, Z=0 chassis bottom).
  2. FEELWORLD_17_3_U_Bracket_AP214.step
       Standalone 3-piece contoured sheet-metal desktop U-bracket stand (contoured
       baseplate w/ upturned twin-ear flanges, L/R tapered side pivot arms, M5
       flange fasteners, 1/4"-20 pivot cap screws, friction washers, suppressible
       rubber feet; Z=0 steel baseplane ready to mate on top of VEVOR 22U cabinet).
  3. FEELWORLD_P173-9HSD_On_U_Bracket_Assy_AP214.step
       Complete mated external top-of-enclosure assembly: FEELWORLD P173-9HSD
       monitor (rack ears removed) mounted on the U-bracket at an ergonomic 8 deg
       backward viewing tilt (Z=0 bracket baseplane).

Controlled Dimensions (mm):
  - Monitor Chassis (w/o rack ears) : 426.00 W x 297.00 H x 35.10 D
  - Monitor w/ 7RU Rack Ears (-RM)  : 481.60 W x 297.00 H x 35.10 D (67.10 D w/ handles)
  - Active 17.3" 16:9 IPS Panel     : 381.90 W x 214.80 H
  - Rear VESA Mount Pattern         : 100.00 x 100.00 mm (4x M4 tapped holes) + Sony V-Mount plate
  - U-Bracket Outer Steel Envelope  : 442.00 W x 150.00 D (center) / 100.00 D (ends) x 181.00 H
  - U-Bracket Pivot Axis            : Y = 0.00, Z = 166.00 mm (13.5+ mm base clearance across tilt)
"""

from __future__ import annotations

import math
from pathlib import Path
import cadquery as cq


# ---------------------------------------------------------------------------
# Controlled Monitor Dimensions (mm) — FEELWORLD / SEETEC P173-9HSD-RM
# ---------------------------------------------------------------------------
MON_W = 426.00              # Monitor aluminum chassis width without rack ears (X: +/-213.0)
MON_H = 297.00              # Monitor overall height (Z: 0.0 to 297.0)
MON_D = 35.10               # Monitor chassis body depth (Y: 0.0 to +35.1)
MON_WALL = 2.50             # Aluminum bezel/housing thickness

# Active 17.3" 16:9 IPS display opening
PANEL_W = 381.90            # 17.3" diagonal 16:9 active width
PANEL_H = 214.80            # 17.3" diagonal 16:9 active height
BEZEL_TOP = 22.00           # Top bezel margin (Z = 275.0 to 297.0)
BEZEL_BOT = MON_H - BEZEL_TOP - PANEL_H  # 60.20 mm bottom bezel + control strip
PANEL_CENTER_Z = BEZEL_BOT + PANEL_H / 2.0  # 167.60 mm
PANEL_RECESS_Y = 2.80       # Recessed LCD face behind front bezel

# Side mounting threaded holes (for rack ears or U-bracket pivot)
SIDE_HOLE_Y = MON_D / 2.0   # 17.55 mm mid-depth
SIDE_PIVOT_Z = MON_H / 2.0  # 148.50 mm vertical centerline
SIDE_EAR_Z_OFFSETS = (-80.00, 0.00, +80.00)  # Z = 68.5, 148.5, 228.5 mm

# 7RU 19-Inch Rackmount Ears (P173-9HSD-RM)
RACK_TOTAL_W = 481.60       # Official P173-9HSD-RM width w/ ears (X: +/-240.80)
EIA_HOLE_PITCH_X = 465.125  # 18.312 in standard 19" EIA-310-D pitch (X: +/-232.5625)
EAR_T = 3.00                # Heavy-gauge aluminum/steel rack ear thickness
EAR_SIDE_D = 30.00          # Side attachment wing depth along monitor flank
EAR_SLOT_Z = (20.00, 51.75, 245.25, 277.00)  # 4x EIA mounting slots per ear
EAR_SLOT_W = 10.50
EAR_SLOT_H = 6.80
HANDLE_H = 120.00           # Front grab handle center-to-center height
HANDLE_PROJ = 32.00         # Forward projection from front ear face (-Y)
HANDLE_DIA = 10.00          # Cylindrical grab bar diameter
HANDLE_X = 225.00           # Handle centerline X (+/-225.0 mm)

# Rear VESA & V-Mount Plate
VESA_PITCH = 100.00         # 100 x 100 mm M4 VESA pattern
VESA_CENTER_Z = 165.00      # Centered on rear upper/middle zone
VMOUNT_W = 86.00
VMOUNT_H = 126.00
VMOUNT_D = 12.50

# ---------------------------------------------------------------------------
# Controlled U-Bracket Dimensions (mm) — FEELWORLD 17.3" Contoured U-Bracket
# ---------------------------------------------------------------------------
BRK_T = 3.00                # 3.0 mm powder-coated steel/aluminum sheet metal
FRICTION_WASHER_T = 2.00    # 2.0 mm nylon friction spacer between monitor & side arm
ARM_INNER_X = MON_W / 2.0 + FRICTION_WASHER_T        # 215.00 mm
ARM_OUTER_X = ARM_INNER_X + BRK_T                    # 218.00 mm
FLANGE_INNER_X = ARM_OUTER_X                         # 218.00 mm (bolts flush to arm outer face)
FLANGE_OUTER_X = FLANGE_INNER_X + BRK_T              # 221.00 mm -> 442.00 mm outer steel width
BRK_OUTER_W = 2.0 * FLANGE_OUTER_X                   # 442.00 mm

BASE_END_HALF_D = 50.00     # 100.00 mm front-to-back depth at L/R side flanges
BASE_FRONT_MAX = 88.00      # Contoured convex front lip sweeps forward to Y = -88.0 mm
BASE_REAR_MAX = 62.00       # Gentle convex rear contour to Y = +62.0 mm (150.0 mm center depth)
BASE_BEND_R_IN = 3.00       # Sheet-metal inner bend radius
BASE_BEND_R_OUT = BASE_BEND_R_IN + BRK_T             # 6.00 mm outer bend radius

FLANGE_BOLT_Y = 34.00       # Front & rear M5 flange bolts at Y = +/-34.0 mm (68.0 mm pitch)
FLANGE_BOLT_Z = 22.00       # Bolt height above Z = 0 baseplane
FLANGE_EAR_R = 14.00        # Rounded ear radius around each M5 flange bolt

PIVOT_Z = 166.00            # Horizontal pivot axis height above Z = 0 baseplane
ARM_BOT_Z = 6.00            # Arm bottom clears 3.0 mm baseplate + 3.0 mm inner bend radius
ARM_BOT_HALF_Y = 48.00      # 96.00 mm wide at bottom (Y: -48 to +48)
ARM_TOP_R = 15.00           # Rounded R15 top around pivot screw -> total bracket height 181.0 mm
BRK_TOTAL_H = PIVOT_Z + ARM_TOP_R                    # 181.00 mm

BRK_FOOT_H = 1.50           # Detachable non-slip EPDM rubber foot pads (Z: -1.5 to 0.0)
ASSEMBLY_TILT_DEG = 8.0     # Ergonomic backward viewing tilt in mated assembly


def _union_all(solids: list[cq.Workplane]) -> cq.Workplane:
    """Combine a list of Workplanes into a single multi-solid Compound Workplane."""
    shapes = []
    for wp in solids:
        shapes.extend(wp.solids().vals())
    return cq.Workplane(obj=cq.Compound.makeCompound(shapes))


def _xz(y_coord: float) -> cq.Workplane:
    """
    Create an XZ workplane positioned at world Y = y_coord.
    Note: CadQuery's XZ plane normal is (0, -1, 0) (-Y), so:
      - workplane(offset=-y_coord) places the plane at world Y = +y_coord
      - extrude(+L) extrudes forward toward -Y
      - extrude(-L) extrudes rearward toward +Y
    """
    return cq.Workplane("XZ").workplane(offset=-y_coord)


# ===========================================================================
# PART 1: FEELWORLD P173-9HSD-RM MONITOR
# ===========================================================================

def build_monitor_chassis() -> tuple[
    cq.Workplane, cq.Workplane, cq.Workplane, cq.Workplane, cq.Workplane, cq.Workplane
]:
    """
    Build the FEELWORLD P173-9HSD aluminum broadcast monitor housing:
      - chassis_body : Main dark-anodized aluminum chassis w/ front bevel recess,
                       lower stepped control strip, cooling vents, rear I/O bay,
                       side threaded mounting holes, and 100x100 M4 VESA holes
      - lcd_panel    : 17.3" matte IPS LCD display glass
      - front_controls : 11x tactile pushbuttons, 4x rotary encoders, power rocker,
                         3.5 mm jack
      - tally_lens   : Front tri-color tally LED lens bar
      - rear_black   : Sony V-mount battery plate, DVI-I shroud, DC barrel jack
      - rear_metal   : Recessed BNCs (SDI/YPbPr/CVBS), HDMI, RCA, DB-9 Tally, USB, 4-pin XLR
    """
    hw = MON_W / 2.0

    # 1. Main aluminum outer body (X: +/-213, Y: 0..35.1, Z: 0..297)
    body = (
        cq.Workplane("XY")
        .center(0.0, MON_D / 2.0)
        .box(MON_W, MON_D, MON_H, centered=(True, True, False))
        .edges("|Y")
        .fillet(2.0)
    )

    # Recessed 17.3" active screen aperture on front face (Y = 0 rearward to +PANEL_RECESS_Y)
    screen_cut = (
        _xz(0.0)
        .center(0.0, PANEL_CENTER_Z)
        .rect(PANEL_W + 4.0, PANEL_H + 4.0)
        .extrude(-PANEL_RECESS_Y)
    )
    body = body.cut(screen_cut)

    # Stepped/chamfered lower control bezel strip (recessed 1.4 mm from Y=0 to Y=+1.4)
    ctrl_recess = (
        _xz(0.0)
        .center(0.0, 22.0)
        .rect(MON_W - 14.0, 32.0)
        .extrude(-1.4)
    )
    body = body.cut(ctrl_recess)

    # Lower speaker grille perforations (left & right of lower lip, Y=0 rearward 3.0 mm)
    vent_cuts = []
    for side in (-1, 1):
        for col in range(10):
            vx = side * (118.0 + col * 7.5)
            vent_cuts.append(
                _xz(0.0)
                .center(vx, 8.5)
                .slot2D(4.2, 1.8, 0.0)
                .extrude(-3.0)
            )
    body = body.cut(_union_all(vent_cuts))

    # Rear recessed I/O connector bay (lower rear panel: Y = MON_D forward 7.5 mm to Y = 27.6)
    rear_bay = (
        _xz(MON_D)
        .center(0.0, 46.0)
        .rect(340.0, 62.0)
        .extrude(+7.5)
    )
    body = body.cut(rear_bay)

    # Rear upper ventilation louver slots (Y = MON_D forward 4.0 mm)
    rear_vents = []
    for x_off in range(-150, 151, 12):
        if abs(x_off) < 55:
            continue  # leave center clean for V-mount plate & VESA
        for z_row in (248.0, 266.0):
            rear_vents.append(
                _xz(MON_D)
                .center(float(x_off), z_row)
                .slot2D(12.0, 3.2, 90.0)
                .extrude(+4.0)
            )
    body = body.cut(_union_all(rear_vents))

    # Top & bottom chassis cooling vents
    tb_vents = []
    for x_off in range(-140, 141, 14):
        for z_pos, extr_dir in ((MON_H, -3.5), (0.0, 3.5)):
            tb_vents.append(
                cq.Workplane("XY")
                .workplane(offset=z_pos)
                .center(float(x_off), MON_D / 2.0 + 3.0)
                .slot2D(8.0, 3.0, 0.0)
                .extrude(extr_dir)
            )
    body = body.cut(_union_all(tb_vents))

    # Rear 100x100 mm M4 VESA tapped holes (Y = MON_D forward 8.0 mm into rear wall)
    vesa_holes = []
    for sx in (-1, 1):
        for sz in (-1, 1):
            vesa_holes.append(
                _xz(MON_D)
                .center(sx * VESA_PITCH / 2.0, VESA_CENTER_Z + sz * VESA_PITCH / 2.0)
                .circle(1.8)
                .extrude(+8.0)
            )
    body = body.cut(_union_all(vesa_holes))

    # Left & right side threaded mounting holes (center pivot 1/4"-20 + upper/lower M4 ear holes)
    side_holes = []
    for sx in (-1, 1):
        for dz in SIDE_EAR_Z_OFFSETS:
            r_hole = 2.65 if abs(dz) < 1.0 else 1.75
            side_holes.append(
                cq.Workplane("YZ")
                .workplane(offset=sx * hw)
                .center(SIDE_HOLE_Y, SIDE_PIVOT_Z + dz)
                .circle(r_hole)
                .extrude(-sx * 10.0)
            )
    body = body.cut(_union_all(side_holes))

    # 2. 17.3" IPS LCD Panel (matte dark glass sitting inside recess: Y = 1.8 to 2.8)
    lcd_panel = (
        _xz(PANEL_RECESS_Y)
        .center(0.0, PANEL_CENTER_Z)
        .rect(PANEL_W + 3.6, PANEL_H + 3.6)
        .extrude(+1.0)
    )

    # 3. Front Control Panel Elements (seated at control strip floor Y = +1.4, protruding forward toward -Y)
    ctrl_solids: list[cq.Workplane] = []

    # Tally LED lens bar (left of button row, Y = +1.4 forward to -0.6)
    tally_lens = (
        _xz(1.4)
        .center(-160.0, 26.5)
        .rect(22.0, 4.5)
        .extrude(+2.0)
    )

    # 11x tactile pushbuttons across lower control bar (X = -128 to +12 mm, pitch 14 mm)
    for i in range(11):
        bx = -128.0 + i * 14.0
        btn = (
            _xz(1.4)
            .center(bx, 22.0)
            .rect(7.6, 6.2)
            .extrude(+3.6)
        )
        ctrl_solids.append(btn)

    # 4x knurled rotary encoder knobs (X = +42 to +114 mm, pitch 24 mm)
    for i in range(4):
        kx = 42.0 + i * 24.0
        knob = (
            _xz(1.4)
            .center(kx, 22.0)
            .circle(6.0)
            .extrude(+8.5)
        )
        ctrl_solids.append(knob)

    # Power rocker switch (ON/OFF at right end, X = +146 mm)
    pwr_sw = (
        _xz(1.4)
        .center(146.0, 22.0)
        .rect(11.0, 16.0)
        .extrude(+3.6)
    )
    ctrl_solids.append(pwr_sw)

    # 3.5 mm stereo headphone jack collar (X = +168 mm)
    hp_jack = (
        _xz(1.4)
        .center(168.0, 22.0)
        .circle(3.8)
        .extrude(+1.8)
    )
    ctrl_solids.append(hp_jack)

    front_controls = _union_all(ctrl_solids)

    # 4. Rear Panel Components: Sony V-Mount battery plate & recessed I/O connectors
    rear_black_solids: list[cq.Workplane] = []
    rear_metal_solids: list[cq.Workplane] = []

    # Sony V-Mount battery plate centered at (X=0, Z=165), Y = MON_D to MON_D + VMOUNT_D
    vmount = (
        cq.Workplane("XY")
        .workplane(offset=VESA_CENTER_Z - VMOUNT_H / 2.0)
        .center(0.0, MON_D + VMOUNT_D / 2.0)
        .box(VMOUNT_W, VMOUNT_D, VMOUNT_H, centered=(True, True, False))
        .edges("|Y")
        .fillet(3.5)
    )
    # V-wedge slot cutout on rear face of V-mount plate (Y = MON_D + VMOUNT_D forward 5 mm)
    v_slot = (
        _xz(MON_D + VMOUNT_D)
        .center(0.0, VESA_CENTER_Z + 12.0)
        .rect(28.0, 34.0)
        .extrude(+5.0)
    )
    vmount = vmount.cut(v_slot)
    rear_black_solids.append(vmount)

    # Recessed I/O bay floor is at Y = MON_D - 7.5 = 27.6 mm; connectors protrude rearward (+Y -> extrude negative)
    io_y0 = MON_D - 7.5

    # 10x BNC connectors (2x 3G-SDI, 6x YPbPr, 2x Composite) in 2 rows x 5 cols
    for bz in (58.0, 34.0):
        for col_idx in range(5):
            bx = -142.0 + col_idx * 22.0
            bnc_barrel = (
                _xz(io_y0)
                .center(bx, bz)
                .circle(5.5)
                .extrude(-14.0)
            )
            bnc_nut = (
                _xz(io_y0)
                .center(bx, bz)
                .polygon(6, 14.0)
                .extrude(-3.5)
            )
            rear_metal_solids.extend([bnc_barrel, bnc_nut])

    # 2x HDMI-A ports (IN/OUT)
    for hx in (-15.0, 12.0):
        hdmi = (
            _xz(io_y0)
            .center(hx, 58.0)
            .rect(15.0, 6.2)
            .extrude(-4.0)
        )
        rear_metal_solids.append(hdmi)

    # DVI-I connector
    dvi_body = (
        _xz(io_y0)
        .center(-2.0, 34.0)
        .rect(36.0, 13.0)
        .extrude(-6.5)
    )
    rear_black_solids.append(dvi_body)

    # 2x RCA Audio L/R jacks
    for rx in (40.0, 56.0):
        rca = (
            _xz(io_y0)
            .center(rx, 58.0)
            .circle(4.8)
            .extrude(-11.0)
        )
        rear_metal_solids.append(rca)

    # Tally DB-9 port
    tally_db9 = (
        _xz(io_y0)
        .center(52.0, 34.0)
        .rect(30.8, 12.5)
        .extrude(-5.8)
    )
    rear_metal_solids.append(tally_db9)

    # USB upgrade port
    usb_port = (
        _xz(io_y0)
        .center(88.0, 58.0)
        .rect(13.5, 6.0)
        .extrude(-4.0)
    )
    rear_metal_solids.append(usb_port)

    # 4-Pin XLR DC Power Connector (male chassis receptacle)
    xlr_flange = (
        _xz(io_y0)
        .center(125.0, 46.0)
        .rect(26.0, 31.0)
        .extrude(-3.0)
    )
    xlr_barrel = (
        _xz(io_y0 + 3.0)
        .center(125.0, 46.0)
        .circle(9.5)
        .extrude(-9.5)
    )
    rear_metal_solids.extend([xlr_flange, xlr_barrel])

    # DC 12V Barrel Power Jack
    dc_jack = (
        _xz(io_y0)
        .center(154.0, 46.0)
        .circle(5.0)
        .extrude(-6.0)
    )
    rear_black_solids.append(dc_jack)

    return (
        body,
        lcd_panel,
        front_controls,
        tally_lens,
        _union_all(rear_black_solids),
        _union_all(rear_metal_solids),
    )


def build_rack_ears_and_handles() -> tuple[cq.Workplane, cq.Workplane, cq.Workplane]:
    """
    Build the removable 7RU 19-inch rackmount ears, front grab handles,
    and side attachment screws for the P173-9HSD-RM configuration.
    """
    hw = MON_W / 2.0
    ear_outer_x = RACK_TOTAL_W / 2.0  # 240.80 mm
    ear_w = ear_outer_x - hw          # 27.80 mm

    ear_solids: list[cq.Workplane] = []
    handle_solids: list[cq.Workplane] = []
    screw_solids: list[cq.Workplane] = []

    for side in (-1, 1):
        # Front flange (X from side*hw to side*ear_outer_x, Y: 0..EAR_T, Z: 0..MON_H)
        cx = side * (hw + ear_w / 2.0)
        flange = (
            cq.Workplane("XY")
            .center(cx, EAR_T / 2.0)
            .box(ear_w, EAR_T, MON_H, centered=(True, True, False))
        )

        # Side attachment wing along monitor flank (X from side*hw to side*(hw + EAR_T), Y: 0..EAR_SIDE_D)
        wing_cx = side * (hw + EAR_T / 2.0)
        wing = (
            cq.Workplane("XY")
            .center(wing_cx, EAR_SIDE_D / 2.0)
            .box(EAR_T, EAR_SIDE_D, MON_H, centered=(True, True, False))
        )
        ear = flange.union(wing)

        # Cut 4x EIA-310-D rack mounting slots at X = side * EIA_HOLE_PITCH_X/2 (Y=-1 rearward through flange)
        slot_x = side * (EIA_HOLE_PITCH_X / 2.0)
        for sz in EAR_SLOT_Z:
            slot = (
                _xz(-1.0)
                .center(slot_x, sz)
                .slot2D(EAR_SLOT_W, EAR_SLOT_H, 0.0)
                .extrude(-(EAR_T + 2.0))
            )
            ear = ear.cut(slot)

        # Cut 3x side mounting clearance holes in side wing
        for dz in SIDE_EAR_Z_OFFSETS:
            hcut = (
                cq.Workplane("YZ")
                .workplane(offset=side * (hw - 0.5))
                .center(SIDE_HOLE_Y, SIDE_PIVOT_Z + dz)
                .circle(2.5)
                .extrude(side * (EAR_T + 1.5))
            )
            ear = ear.cut(hcut)

        ear_solids.append(ear)

        # Side mounting pan-head screws (3 per side)
        for dz in SIDE_EAR_Z_OFFSETS:
            sh = (
                cq.Workplane("YZ")
                .workplane(offset=side * (hw + EAR_T))
                .center(SIDE_HOLE_Y, SIDE_PIVOT_Z + dz)
                .circle(4.2)
                .extrude(side * 2.5)
            )
            screw_solids.append(sh)

        # Front U-shaped cylindrical pull handle (2 horizontal standoffs + vertical grip bar)
        hx = side * HANDLE_X
        z_bot = SIDE_PIVOT_Z - HANDLE_H / 2.0
        z_top = SIDE_PIVOT_Z + HANDLE_H / 2.0
        r_bar = HANDLE_DIA / 2.0

        post_bot = (
            _xz(0.0)
            .center(hx, z_bot)
            .circle(r_bar)
            .extrude(+HANDLE_PROJ)
        )
        post_top = (
            _xz(0.0)
            .center(hx, z_top)
            .circle(r_bar)
            .extrude(+HANDLE_PROJ)
        )
        grip_bar = (
            cq.Workplane("XY")
            .workplane(offset=z_bot - r_bar)
            .center(hx, -HANDLE_PROJ + r_bar)
            .circle(r_bar)
            .extrude(HANDLE_H + 2.0 * r_bar)
        )
        handle = post_bot.union(post_top).union(grip_bar)
        handle_solids.append(handle)

    return _union_all(ear_solids), _union_all(handle_solids), _union_all(screw_solids)


def build_side_filler_screws() -> cq.Workplane:
    """
    Upper and lower M4 side pan-head screws installed directly into the monitor
    chassis flanks when the rack ears are removed for U-bracket desktop mounting
    (matching the visible upper side screw in the hardware photo).
    """
    hw = MON_W / 2.0
    screws: list[cq.Workplane] = []
    for side in (-1, 1):
        for dz in (-80.0, +80.0):
            head = (
                cq.Workplane("YZ")
                .workplane(offset=side * hw)
                .center(SIDE_HOLE_Y, SIDE_PIVOT_Z + dz)
                .circle(4.0)
                .extrude(side * 2.4)
            )
            screws.append(head)
    return _union_all(screws)


# ===========================================================================
# PART 2: FEELWORLD 17.3" EXTERNAL 3-PIECE CONTOURED U-BRACKET STAND
# ===========================================================================

def _baseplate_front_y(x: float) -> float:
    """Smooth convex sweeping front edge of contoured U-bracket baseplate."""
    ax = abs(x)
    span = FLANGE_INNER_X - 10.0  # straight 10 mm lead-in to side bend line
    if ax >= span:
        return -BASE_END_HALF_D
    t = math.cos(0.5 * math.pi * ax / span)
    return -BASE_END_HALF_D - (BASE_FRONT_MAX - BASE_END_HALF_D) * (t * t)


def _baseplate_rear_y(x: float) -> float:
    """Gentle convex rear contour of U-bracket baseplate."""
    ax = abs(x)
    span = FLANGE_INNER_X - 10.0
    if ax >= span:
        return BASE_END_HALF_D
    t = math.cos(0.5 * math.pi * ax / span)
    return BASE_END_HALF_D + (BASE_REAR_MAX - BASE_END_HALF_D) * (t * t)


def build_u_bracket() -> dict[str, cq.Workplane]:
    """
    Build the 3-piece heavy-duty black sheet-metal U-bracket desktop stand:
      1. base_plate   : Contoured 3.0 mm flat base w/ sweeping arched front lip,
                        90 deg bent-up twin-ear side flanges, 1/4"-20 & M5 holes
      2. side_arms    : Left & right 3.0 mm tapered vertical pivot arms bolted
                        flush to inside of baseplate flanges
      3. hardware     : 4x stainless M5 flange bolts + washers, 2x stainless
                        1/4"-20 socket-head cap pivot screws + washers
      4. friction_washers : 2x 2.0 mm black nylon friction washers (monitor-to-arm)
      5. rubber_feet  : 4x 1.5 mm non-slip EPDM base pads (suppressible for bolting)
    """
    # --- 1. Contoured Horizontal Base Plate (Z = 0.0 to BRK_T = 3.0) ---
    # Use straight end lead-ins (|X| in [206, 221]) + C1 tangent-continuous splines
    # across the sweeping convex front lip (Y = -50 to -88) and rear contour (Y = +50 to +62).
    span = FLANGE_INNER_X - 10.0  # 208.0 mm
    n_curve = 17
    curve_xs = [-span + i * (2.0 * span) / (n_curve - 1) for i in range(n_curve)]
    front_curve = [(x, _baseplate_front_y(x)) for x in curve_xs]
    rear_curve = [(x, _baseplate_rear_y(x)) for x in reversed(curve_xs)]

    base_flat = (
        cq.Workplane("XY")
        .moveTo(-FLANGE_OUTER_X, -BASE_END_HALF_D)
        .lineTo(*front_curve[0])
        .spline(front_curve[1:], tangents=((1.0, 0.0), (1.0, 0.0)), includeCurrent=True)
        .lineTo(FLANGE_OUTER_X, -BASE_END_HALF_D)
        .lineTo(FLANGE_OUTER_X, BASE_END_HALF_D)
        .lineTo(*rear_curve[0])
        .spline(rear_curve[1:], tangents=((-1.0, 0.0), (-1.0, 0.0)), includeCurrent=True)
        .lineTo(-FLANGE_OUTER_X, BASE_END_HALF_D)
        .close()
        .extrude(BRK_T)
    )

    # Add 90-degree bent-up twin-ear sheet-metal side flanges at X = +/-FLANGE_INNER_X..+/-FLANGE_OUTER_X
    # Built analytically from rounded ear cylinders + base web - smooth center arch scallop.
    base_piece = base_flat
    for side in (-1, 1):
        x_start = FLANGE_INNER_X if side > 0 else -FLANGE_OUTER_X

        # Lower vertical web from Z = BRK_T - 0.5 (overlaps base flat for clean union) up to Z = 22
        flange_web = (
            cq.Workplane("YZ")
            .workplane(offset=x_start)
            .moveTo(-BASE_END_HALF_D, 1.0)
            .lineTo(BASE_END_HALF_D, 1.0)
            .lineTo(BASE_END_HALF_D, FLANGE_BOLT_Z)
            .lineTo(-BASE_END_HALF_D, FLANGE_BOLT_Z)
            .close()
            .extrude(BRK_T)
        )
        # Upper bridge between the two bolt centers (Z = 22..32), sculpted with a smooth arch dip
        flange_mid = (
            cq.Workplane("YZ")
            .workplane(offset=x_start)
            .moveTo(-FLANGE_BOLT_Y, FLANGE_BOLT_Z - 1.0)
            .lineTo(FLANGE_BOLT_Y, FLANGE_BOLT_Z - 1.0)
            .lineTo(FLANGE_BOLT_Y, FLANGE_BOLT_Z + 11.0)
            .threePointArc((0.0, FLANGE_BOLT_Z + 2.0), (-FLANGE_BOLT_Y, FLANGE_BOLT_Z + 11.0))
            .close()
            .extrude(BRK_T)
        )
        # Front & rear rounded mounting ears (R = FLANGE_EAR_R = 14 mm centered on M5 bolts)
        ear_f = (
            cq.Workplane("YZ")
            .workplane(offset=x_start)
            .center(-FLANGE_BOLT_Y, FLANGE_BOLT_Z)
            .circle(FLANGE_EAR_R)
            .extrude(BRK_T)
        )
        ear_r = (
            cq.Workplane("YZ")
            .workplane(offset=x_start)
            .center(FLANGE_BOLT_Y, FLANGE_BOLT_Z)
            .circle(FLANGE_EAR_R)
            .extrude(BRK_T)
        )
        # Smooth transition cheeks from Y = +/-50 into the R14 ears (clipped cleanly to Y in [-50, +50])
        flange_side = flange_web.union(flange_mid).union(ear_f).union(ear_r)
        base_piece = base_piece.union(flange_side)

        # Cut 2x M5 clearance holes (Ø5.4 mm) through the upturned flange
        for by in (-FLANGE_BOLT_Y, FLANGE_BOLT_Y):
            b_cut = (
                cq.Workplane("YZ")
                .workplane(offset=x_start - 1.0)
                .center(by, FLANGE_BOLT_Z)
                .circle(2.7)
                .extrude(BRK_T + 2.0)
            )
            base_piece = base_piece.cut(b_cut)

    # Cut 3x 1/4"-20 rigging holes along baseplate centerline (X = -100, 0, +100, Y = 0)
    for hx in (-100.0, 0.0, 100.0):
        base_piece = base_piece.cut(
            cq.Workplane("XY")
            .workplane(offset=-1.0)
            .center(hx, 0.0)
            .circle(3.3)
            .extrude(BRK_T + 2.0)
        )

    # Cut 4x M5 cabinet top-roof bolt-down holes near corners (X = +/-165, Y = +/-30)
    for hx in (-165.0, 165.0):
        for hy in (-30.0, 30.0):
            base_piece = base_piece.cut(
                cq.Workplane("XY")
                .workplane(offset=-1.0)
                .center(hx, hy)
                .circle(2.75)
                .extrude(BRK_T + 2.0)
            )

    # --- 2. Left & Right Tapered Vertical Side Pivot Arms ---
    arm_solids: list[cq.Workplane] = []
    for side in (-1, 1):
        x_start = ARM_INNER_X if side > 0 else -ARM_OUTER_X
        # Smooth tapered side arm silhouette in YZ plane:
        # Bottom flat at Z = ARM_BOT_Z (6.0 mm), rounded corners R12 into Y = +/-48 at Z=22,
        # smooth taper up to semi-circular top R15 around pivot (Y=0, Z=166).
        # Tangent angle of taper from (48, 22) to R15 circle at (0, 166):
        dy = ARM_BOT_HALF_Y - ARM_TOP_R
        dz = PIVOT_Z - FLANGE_BOLT_Z
        # Build clean tangent polygon + top circular boss + bottom rounded lobes
        arm_outline = (
            cq.Workplane("YZ")
            .workplane(offset=x_start)
            .moveTo(-ARM_BOT_HALF_Y + 12.0, ARM_BOT_Z)
            .lineTo(ARM_BOT_HALF_Y - 12.0, ARM_BOT_Z)
            .radiusArc((ARM_BOT_HALF_Y, ARM_BOT_Z + 12.0), -12.0)
            .lineTo(ARM_BOT_HALF_Y, FLANGE_BOLT_Z + 4.0)
            .lineTo(ARM_TOP_R, PIVOT_Z)
            .radiusArc((-ARM_TOP_R, PIVOT_Z), -ARM_TOP_R)
            .lineTo(-ARM_BOT_HALF_Y, FLANGE_BOLT_Z + 4.0)
            .lineTo(-ARM_BOT_HALF_Y, ARM_BOT_Z + 12.0)
            .radiusArc((-ARM_BOT_HALF_Y + 12.0, ARM_BOT_Z), -12.0)
            .close()
            .extrude(BRK_T)
        )

        # Cut 2x lower M5 tapped holes (Ø4.2 mm tap) at Y = +/-34, Z = 22
        for by in (-FLANGE_BOLT_Y, FLANGE_BOLT_Y):
            arm_outline = arm_outline.cut(
                cq.Workplane("YZ")
                .workplane(offset=x_start - 1.0)
                .center(by, FLANGE_BOLT_Z)
                .circle(2.15)
                .extrude(BRK_T + 2.0)
            )

        # Cut upper 1/4"-20 pivot through-hole (Ø6.6 mm) at Y = 0, Z = PIVOT_Z
        arm_outline = arm_outline.cut(
            cq.Workplane("YZ")
            .workplane(offset=x_start - 1.0)
            .center(0.0, PIVOT_Z)
            .circle(3.3)
            .extrude(BRK_T + 2.0)
        )
        arm_solids.append(arm_outline)

    side_arms = _union_all(arm_solids)

    # --- 3. Stainless Steel Mounting Hardware (Flange Bolts + Pivot Cap Screws) ---
    hw_solids: list[cq.Workplane] = []
    for side in (-1, 1):
        # 2x lower M5 stainless socket/button-head flange bolts + washers
        for by in (-FLANGE_BOLT_Y, FLANGE_BOLT_Y):
            washer = (
                cq.Workplane("YZ")
                .workplane(offset=side * FLANGE_OUTER_X)
                .center(by, FLANGE_BOLT_Z)
                .circle(5.5)
                .extrude(side * 1.0)
            )
            head = (
                cq.Workplane("YZ")
                .workplane(offset=side * (FLANGE_OUTER_X + 1.0))
                .center(by, FLANGE_BOLT_Z)
                .circle(4.5)
                .extrude(side * 3.5)
            )
            # Hex socket recess in screw head
            hex_rec = (
                cq.Workplane("YZ")
                .workplane(offset=side * (FLANGE_OUTER_X + 4.5))
                .center(by, FLANGE_BOLT_Z)
                .polygon(6, 3.6)
                .extrude(-side * 2.0)
            )
            head = head.cut(hex_rec)
            # Bolt shank passing through flange + arm (flush at ARM_INNER_X -> zero monitor interference!)
            shank = (
                cq.Workplane("YZ")
                .workplane(offset=side * ARM_INNER_X)
                .center(by, FLANGE_BOLT_Z)
                .circle(2.1)
                .extrude(side * (2.0 * BRK_T))
            )
            hw_solids.extend([washer, head, shank])

        # Upper 1/4"-20 stainless socket-head cap pivot screw + flat washer
        p_washer = (
            cq.Workplane("YZ")
            .workplane(offset=side * ARM_OUTER_X)
            .center(0.0, PIVOT_Z)
            .circle(7.5)
            .extrude(side * 1.5)
        )
        p_head = (
            cq.Workplane("YZ")
            .workplane(offset=side * (ARM_OUTER_X + 1.5))
            .center(0.0, PIVOT_Z)
            .circle(5.6)
            .extrude(side * 6.5)
        )
        p_hex = (
            cq.Workplane("YZ")
            .workplane(offset=side * (ARM_OUTER_X + 8.0))
            .center(0.0, PIVOT_Z)
            .polygon(6, 5.4)
            .extrude(-side * 3.5)
        )
        p_head = p_head.cut(p_hex)
        # Pivot screw shank extending from arm outer face into monitor side boss
        p_shank = (
            cq.Workplane("YZ")
            .workplane(offset=side * (MON_W / 2.0 - 8.0))
            .center(0.0, PIVOT_Z)
            .circle(3.15)
            .extrude(side * (8.0 + FRICTION_WASHER_T + BRK_T))
        )
        hw_solids.extend([p_washer, p_head, p_shank])

    hardware = _union_all(hw_solids)

    # --- 4. Nylon Friction Washers (2.0 mm thick between monitor chassis & side arms) ---
    fw_solids: list[cq.Workplane] = []
    for side in (-1, 1):
        x0 = MON_W / 2.0 if side > 0 else -ARM_INNER_X
        fw = (
            cq.Workplane("YZ")
            .workplane(offset=x0)
            .center(0.0, PIVOT_Z)
            .circle(11.0)
            .circle(3.3)
            .extrude(FRICTION_WASHER_T)
        )
        fw_solids.append(fw)
    friction_washers = _union_all(fw_solids)

    # --- 5. Detachable Non-Slip EPDM Rubber Pads (Z = -1.5 to 0.0) ---
    ft_solids: list[cq.Workplane] = []
    for fx in (-185.0, 185.0):
        for fy in (-32.0, 32.0):
            ft = (
                cq.Workplane("XY")
                .workplane(offset=-BRK_FOOT_H)
                .center(fx, fy)
                .circle(10.0)
                .extrude(BRK_FOOT_H)
            )
            ft_solids.append(ft)
    rubber_feet = _union_all(ft_solids)

    return {
        "base_plate": base_piece,
        "side_arms": side_arms,
        "hardware": hardware,
        "friction_washers": friction_washers,
        "rubber_feet": rubber_feet,
    }


# ===========================================================================
# ASSEMBLY BUILDERS (3 RELEASE STEP AP214 FILES)
# ===========================================================================

def _colors() -> dict[str, cq.Color]:
    return {
        "chassis_al": cq.Color(0.14, 0.15, 0.17, 1.0),      # Dark anodized aluminum housing
        "lcd_screen": cq.Color(0.05, 0.06, 0.08, 1.0),      # Matte IPS LCD display glass
        "controls": cq.Color(0.10, 0.11, 0.12, 1.0),        # Tactile buttons & rotary knobs
        "tally_led": cq.Color(0.82, 0.85, 0.88, 1.0),       # Diffused white/clear tally lens
        "rear_black": cq.Color(0.09, 0.10, 0.11, 1.0),      # V-mount battery plate & DVI
        "rear_metal": cq.Color(0.76, 0.78, 0.82, 1.0),      # Nickel/chrome BNC, HDMI, XLR, DB9
        "rack_ears": cq.Color(0.16, 0.17, 0.19, 1.0),       # Black anodized 7RU rack ears
        "handles": cq.Color(0.20, 0.21, 0.24, 1.0),         # Front pull handles
        "stainless": cq.Color(0.82, 0.84, 0.87, 1.0),       # Stainless steel screws & washers
        "brk_black": cq.Color(0.11, 0.12, 0.13, 1.0),       # Matte black powder-coated U-bracket
        "nylon": cq.Color(0.22, 0.22, 0.24, 1.0),           # Dark nylon friction washers
        "rubber": cq.Color(0.06, 0.06, 0.07, 1.0),          # EPDM rubber foot pads
    }


def _transform_monitor_to_bracket(wp: cq.Workplane, tilt_deg: float = ASSEMBLY_TILT_DEG) -> cq.Workplane:
    """
    Transform a monitor sub-part from native monitor coordinates
    (pivot at Y=SIDE_HOLE_Y, Z=SIDE_PIVOT_Z) onto the U-bracket pivot axis
    (Y=0, Z=PIVOT_Z) and apply ergonomic backward tilt (-tilt_deg around X).
    """
    shifted = wp.translate((0.0, -SIDE_HOLE_Y, -SIDE_PIVOT_Z))
    tilted = shifted.rotate((0.0, 0.0, 0.0), (1.0, 0.0, 0.0), -tilt_deg)
    return tilted.translate((0.0, 0.0, PIVOT_Z))


def build_all_assemblies() -> tuple[
    tuple[cq.Assembly, dict[str, cq.Workplane]],
    tuple[cq.Assembly, dict[str, cq.Workplane]],
    tuple[cq.Assembly, dict[str, cq.Workplane]],
]:
    c = _colors()

    print("Building FEELWORLD P173-9HSD-RM monitor geometry...", flush=True)
    chassis, lcd_panel, front_controls, tally_lens, rear_black, rear_metal = build_monitor_chassis()
    rack_ears, handles, ear_screws = build_rack_ears_and_handles()
    side_filler_screws = build_side_filler_screws()

    print("Building FEELWORLD 17.3\" 3-piece contoured U-bracket geometry...", flush=True)
    brk = build_u_bracket()

    # -----------------------------------------------------------------------
    # Assembly 1: Standalone FEELWORLD P173-9HSD-RM Monitor (7RU Rackmount)
    # -----------------------------------------------------------------------
    mon_unit = cq.Assembly(name="P173_9HSD_MONITOR_CHASSIS")
    mon_unit.add(chassis, name="ALUMINUM_CHASSIS_HOUSING", color=c["chassis_al"])
    mon_unit.add(lcd_panel, name="IPS_LCD_PANEL_17_3IN", color=c["lcd_screen"])
    mon_unit.add(front_controls, name="FRONT_BUTTONS_AND_KNOBS", color=c["controls"])
    mon_unit.add(tally_lens, name="FRONT_TALLY_LED_LENS", color=c["tally_led"])
    mon_unit.add(rear_black, name="REAR_VMOUNT_AND_DVI", color=c["rear_black"])
    mon_unit.add(rear_metal, name="REAR_SDI_HDMI_XLR_IO", color=c["rear_metal"])

    ears_sub = cq.Assembly(name="RACKMOUNT_EARS_7RU_AND_HANDLES")
    ears_sub.add(rack_ears, name="RACK_EARS_7RU_19IN", color=c["rack_ears"])
    ears_sub.add(handles, name="FRONT_PULL_HANDLES", color=c["handles"])
    ears_sub.add(ear_screws, name="RACK_EAR_SCREWS_M4", color=c["stainless"])

    mon_assy = cq.Assembly(name="FEELWORLD_P173_9HSD_RM_ASSY")
    mon_assy.add(mon_unit, name="P173_9HSD_MONITOR_CHASSIS")
    mon_assy.add(ears_sub, name="RACKMOUNT_EARS_7RU_AND_HANDLES")

    mon_parts = {
        "chassis": chassis,
        "lcd_panel": lcd_panel,
        "front_controls": front_controls,
        "tally_lens": tally_lens,
        "rear_black": rear_black,
        "rear_metal": rear_metal,
        "rack_ears": rack_ears,
        "handles": handles,
        "ear_screws": ear_screws,
    }

    # -----------------------------------------------------------------------
    # Assembly 2: Standalone FEELWORLD 17.3" Contoured U-Bracket Stand
    # -----------------------------------------------------------------------
    brk_assy = cq.Assembly(name="FEELWORLD_17_3_U_BRACKET_ASSY")
    brk_assy.add(brk["base_plate"], name="U_BRACKET_CONTOURED_BASE", color=c["brk_black"])
    brk_assy.add(brk["side_arms"], name="U_BRACKET_SIDE_PIVOT_ARMS", color=c["brk_black"])
    brk_assy.add(brk["hardware"], name="STAINLESS_MOUNTING_HARDWARE", color=c["stainless"])
    brk_assy.add(brk["friction_washers"], name="NYLON_FRICTION_WASHERS", color=c["nylon"])
    brk_assy.add(brk["rubber_feet"], name="EPDM_RUBBER_FEET_4X", color=c["rubber"])

    # -----------------------------------------------------------------------
    # Assembly 3: Mated Monitor on External U-Bracket (8 deg tilt, Z=0 base)
    # -----------------------------------------------------------------------
    m_chassis = _transform_monitor_to_bracket(chassis)
    m_lcd = _transform_monitor_to_bracket(lcd_panel)
    m_ctrl = _transform_monitor_to_bracket(front_controls)
    m_tally = _transform_monitor_to_bracket(tally_lens)
    m_rblk = _transform_monitor_to_bracket(rear_black)
    m_rmet = _transform_monitor_to_bracket(rear_metal)
    m_side_scr = _transform_monitor_to_bracket(side_filler_screws)

    mated_mon_sub = cq.Assembly(name="P173_9HSD_MONITOR_TILTED_8DEG")
    mated_mon_sub.add(m_chassis, name="ALUMINUM_CHASSIS_HOUSING", color=c["chassis_al"])
    mated_mon_sub.add(m_lcd, name="IPS_LCD_PANEL_17_3IN", color=c["lcd_screen"])
    mated_mon_sub.add(m_ctrl, name="FRONT_BUTTONS_AND_KNOBS", color=c["controls"])
    mated_mon_sub.add(m_tally, name="FRONT_TALLY_LED_LENS", color=c["tally_led"])
    mated_mon_sub.add(m_rblk, name="REAR_VMOUNT_AND_DVI", color=c["rear_black"])
    mated_mon_sub.add(m_rmet, name="REAR_SDI_HDMI_XLR_IO", color=c["rear_metal"])
    mated_mon_sub.add(m_side_scr, name="SIDE_CHASSIS_SCREWS_M4", color=c["stainless"])

    mated_brk_sub = cq.Assembly(name="EXTERNAL_U_BRACKET_STAND")
    mated_brk_sub.add(brk["base_plate"], name="U_BRACKET_CONTOURED_BASE", color=c["brk_black"])
    mated_brk_sub.add(brk["side_arms"], name="U_BRACKET_SIDE_PIVOT_ARMS", color=c["brk_black"])
    mated_brk_sub.add(brk["hardware"], name="STAINLESS_MOUNTING_HARDWARE", color=c["stainless"])
    mated_brk_sub.add(brk["friction_washers"], name="NYLON_FRICTION_WASHERS", color=c["nylon"])
    mated_brk_sub.add(brk["rubber_feet"], name="EPDM_RUBBER_FEET_4X", color=c["rubber"])

    mated_assy = cq.Assembly(name="FEELWORLD_P173_ON_U_BRACKET_ASSY")
    mated_assy.add(mated_mon_sub, name="P173_9HSD_MONITOR_TILTED_8DEG")
    mated_assy.add(mated_brk_sub, name="EXTERNAL_U_BRACKET_STAND")

    mated_parts = {
        "chassis": m_chassis,
        "lcd_panel": m_lcd,
        "front_controls": m_ctrl,
        "tally_lens": m_tally,
        "rear_black": m_rblk,
        "rear_metal": m_rmet,
        "side_screws": m_side_scr,
        "base_plate": brk["base_plate"],
        "side_arms": brk["side_arms"],
        "hardware": brk["hardware"],
        "friction_washers": brk["friction_washers"],
        "rubber_feet": brk["rubber_feet"],
    }

    return (mon_assy, mon_parts), (brk_assy, brk), (mated_assy, mated_parts)


def main() -> None:
    out_dir = Path(__file__).resolve().parent / "cad"
    out_dir.mkdir(parents=True, exist_ok=True)

    (mon_assy, mon_parts), (brk_assy, brk_parts), (mated_assy, mated_parts) = build_all_assemblies()

    exports = [
        ("FEELWORLD_P173-9HSD-RM_Monitor_AP214.step", mon_assy, mon_parts),
        ("FEELWORLD_17_3_U_Bracket_AP214.step", brk_assy, brk_parts),
        ("FEELWORLD_P173-9HSD_On_U_Bracket_Assy_AP214.step", mated_assy, mated_parts),
    ]

    for fname, assy, parts in exports:
        step_path = out_dir / fname
        print(f"\n=== {fname} ===")
        for name, wp in parts.items():
            bb = wp.val().BoundingBox()
            print(
                f"  {name:18s}: X=[{bb.xmin:7.2f}, {bb.xmax:7.2f}] ({bb.xlen:6.2f})  "
                f"Y=[{bb.ymin:7.2f}, {bb.ymax:7.2f}] ({bb.ylen:6.2f})  "
                f"Z=[{bb.zmin:7.2f}, {bb.zmax:7.2f}] ({bb.zlen:6.2f})"
            )
        print(f"Exporting STEP AP214 -> {step_path}", flush=True)
        assy.export(str(step_path), exportType="STEP")
        header = step_path.read_text(encoding="utf-8", errors="ignore")[:2500]
        assert "AUTOMOTIVE_DESIGN" in header, f"{fname} is not STEP AP214!"
        size_kb = step_path.stat().st_size / 1024.0
        print(f"Confirmed ISO 10303-214 (AUTOMOTIVE_DESIGN) — {size_kb:.1f} KB", flush=True)


if __name__ == "__main__":
    main()
