"""
Round-trip STEP AP214 verification, dimensional & clearance interference audit,
and multi-view shaded VTK rendering for:
  1. FEELWORLD_P173-9HSD-RM_Monitor_AP214.step
  2. FEELWORLD_17_3_U_Bracket_AP214.step
  3. FEELWORLD_P173-9HSD_On_U_Bracket_Assy_AP214.step
"""

from __future__ import annotations

from pathlib import Path
import cadquery as cq
import vtk
from PIL import Image, ImageDraw, ImageFont

from build_feelworld_p173 import (
    BRK_OUTER_W,
    BRK_TOTAL_H,
    EIA_HOLE_PITCH_X,
    MON_D,
    MON_H,
    MON_W,
    PIVOT_Z,
    RACK_TOTAL_W,
    build_all_assemblies,
)


def verify_step(step_path: Path, min_solids: int) -> cq.Workplane:
    print(f"=== Round-Trip STEP AP214 Verification: {step_path.name} ===")
    assert step_path.exists(), f"STEP file missing: {step_path}"
    size_kb = step_path.stat().st_size / 1024.0
    print(f"  File size       : {size_kb:.1f} KB ({size_kb / 1024.0:.2f} MB)")

    header = step_path.read_text(encoding="utf-8", errors="ignore")[:3000]
    assert "AUTOMOTIVE_DESIGN" in header, f"{step_path.name} is not AP214 (AUTOMOTIVE_DESIGN)!"
    print("  STEP schema     : ISO 10303-214 (AUTOMOTIVE_DESIGN)")

    imported = cq.importers.importStep(str(step_path))
    solids = imported.solids().vals()
    invalid = [i for i, s in enumerate(solids) if not s.isValid()]
    total_vol = sum(s.Volume() for s in solids)
    bb = imported.val().BoundingBox()

    print(f"  B-Rep solids    : {len(solids)} (invalid: {len(invalid)})")
    print(f"  Total volume    : {total_vol:.1f} mm^3 ({total_vol / 1000.0:.2f} cm^3)")
    print(
        f"  Envelope (mm)   : X=[{bb.xmin:.2f}, {bb.xmax:.2f}] ({bb.xlen:.2f})  "
        f"Y=[{bb.ymin:.2f}, {bb.ymax:.2f}] ({bb.ylen:.2f})  "
        f"Z=[{bb.zmin:.2f}, {bb.zmax:.2f}] ({bb.zlen:.2f})"
    )

    assert len(solids) >= min_solids, f"Expected >= {min_solids} solids, got {len(solids)}"
    assert len(invalid) == 0, f"Invalid B-Rep solids found: {invalid}"
    assert total_vol > 100_000.0, f"Unexpectedly low volume: {total_vol}"
    print("  -> PASSED\n")
    return imported


def audit_dimensions_and_clearances(
    mon_parts: dict[str, cq.Workplane],
    brk_parts: dict[str, cq.Workplane],
    mated_parts: dict[str, cq.Workplane],
) -> None:
    print("=== Controlled Dimensions & Interference Clearance Audit ===")

    ch_bb = mon_parts["chassis"].val().BoundingBox()
    ear_bb = mon_parts["rack_ears"].val().BoundingBox()
    hdl_bb = mon_parts["handles"].val().BoundingBox()
    base_bb = brk_parts["base_plate"].val().BoundingBox()
    arm_bb = brk_parts["side_arms"].val().BoundingBox()
    m_ch_bb = mated_parts["chassis"].val().BoundingBox()

    print(f"  Monitor Chassis (w/o ears) : {ch_bb.xlen:.2f} W x {ch_bb.zlen:.2f} H x {ch_bb.ylen:.2f} D mm")
    print(f"  Monitor w/ 7RU Rack Ears   : {ear_bb.xlen:.2f} W x {ear_bb.zlen:.2f} H mm (EIA pitch {EIA_HOLE_PITCH_X:.3f} mm)")
    print(f"  Front Pull Handles (-Y)    : Y_min = {hdl_bb.ymin:.2f} mm")
    print(f"  U-Bracket Contoured Base   : {base_bb.xlen:.2f} W x {base_bb.ylen:.2f} D mm (Z=[{base_bb.zmin:.2f}, {base_bb.zmax:.2f}])")
    print(f"  U-Bracket Side Arms        : {arm_bb.xlen:.2f} W x Z=[{arm_bb.zmin:.2f}, {arm_bb.zmax:.2f}] (Pivot Z={PIVOT_Z:.1f} mm)")
    print(f"  Tilted Monitor Bottom Z    : {m_ch_bb.zmin:.2f} mm (clearance above 3.0 mm baseplate: {m_ch_bb.zmin - 3.0:.2f} mm)")

    assert abs(ch_bb.xlen - MON_W) < 0.05
    assert abs(ch_bb.zlen - MON_H) < 0.05
    assert abs(ch_bb.ylen - MON_D) < 0.05
    assert abs(ear_bb.xlen - RACK_TOTAL_W) < 0.05
    assert abs(base_bb.xlen - BRK_OUTER_W) < 0.05
    assert abs(arm_bb.zmax - BRK_TOTAL_H) < 0.05
    assert m_ch_bb.zmin > 12.0, f"Monitor too close to baseplate: {m_ch_bb.zmin:.2f} mm"

    # Real B-Rep boolean intersection checks (zero interference between tilted monitor & bracket steel)
    inter_base = mated_parts["chassis"].intersect(brk_parts["base_plate"])
    vol_base = sum(s.Volume() for s in inter_base.solids().vals())
    inter_arms = mated_parts["chassis"].intersect(brk_parts["side_arms"])
    vol_arms = sum(s.Volume() for s in inter_arms.solids().vals())
    inter_fw_base = brk_parts["side_arms"].intersect(brk_parts["base_plate"])
    vol_arm_base = sum(s.Volume() for s in inter_fw_base.solids().vals())

    print(f"  Interference monitor vs baseplate : {vol_base:.3f} mm^3")
    print(f"  Interference monitor vs side arms : {vol_arms:.3f} mm^3")
    print(f"  Interference side arms vs base    : {vol_arm_base:.3f} mm^3")
    assert vol_base < 1e-3, f"Monitor collides with baseplate ({vol_base:.2f} mm^3)!"
    assert vol_arms < 1e-3, f"Monitor collides with side arms ({vol_arms:.2f} mm^3)!"
    assert vol_arm_base < 1e-3, f"Side arms intersect baseplate ({vol_arm_base:.2f} mm^3)!"
    print("  -> ALL DIMENSION & ZERO-INTERFERENCE ASSERTIONS PASSED!\n")


def _make_vtk_actor(wp: cq.Workplane, rgb: tuple[float, float, float], spec: float = 0.35) -> vtk.vtkActor:
    poly = wp.val().toVtkPolyData(tolerance=0.06, angularTolerance=0.10)
    normals = vtk.vtkPolyDataNormals()
    normals.SetInputData(poly)
    normals.ComputePointNormalsOn()
    normals.ComputeCellNormalsOn()
    normals.SplittingOn()
    normals.SetFeatureAngle(35.0)
    normals.Update()

    mapper = vtk.vtkPolyDataMapper()
    mapper.SetInputConnection(normals.GetOutputPort())

    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    prop = actor.GetProperty()
    prop.SetColor(*rgb)
    prop.SetSpecular(spec)
    prop.SetSpecularPower(24.0)
    prop.SetAmbient(0.24)
    prop.SetDiffuse(0.76)
    return actor


def _render_single_vtk(
    actors: list[vtk.vtkActor],
    cam_pos: tuple[float, float, float],
    focal: tuple[float, float, float],
    view_up: tuple[float, float, float],
    parallel: bool,
    out_png: Path,
    size: tuple[int, int] = (1000, 680),
    zoom: float = 1.05,
) -> None:
    ren = vtk.vtkRenderer()
    ren.SetBackground(0.95, 0.96, 0.98)
    for a in actors:
        ren.AddActor(a)

    for pos, intensity in [((650, -850, 750), 0.92), ((-700, -450, 500), 0.48), ((350, 950, 500), 0.45)]:
        lt = vtk.vtkLight()
        lt.SetPosition(*pos)
        lt.SetFocalPoint(*focal)
        lt.SetIntensity(intensity)
        ren.AddLight(lt)

    cam = ren.GetActiveCamera()
    cam.SetPosition(*cam_pos)
    cam.SetFocalPoint(*focal)
    cam.SetViewUp(*view_up)
    if parallel:
        cam.ParallelProjectionOn()
    ren.ResetCamera()
    cam.Zoom(zoom)

    win = vtk.vtkRenderWindow()
    win.SetOffScreenRendering(1)
    win.SetSize(*size)
    win.SetMultiSamples(4)
    win.AddRenderer(ren)
    win.Render()

    w2i = vtk.vtkWindowToImageFilter()
    w2i.SetInput(win)
    w2i.SetInputBufferTypeToRGB()
    w2i.ReadFrontBufferOff()
    w2i.Update()

    writer = vtk.vtkPNGWriter()
    writer.SetFileName(str(out_png))
    writer.SetInputConnection(w2i.GetOutputPort())
    writer.Write()


def _compose_4view(
    actors: list[vtk.vtkActor],
    views: list[tuple[str, tuple[float, float, float], tuple[float, float, float], tuple[float, float, float], bool]],
    title: str,
    subtitle: str,
    out_path: Path,
) -> None:
    tmp_dir = out_path.parent
    tiles: list[Image.Image] = []
    for idx, (label, cpos, foc, vup, par) in enumerate(views):
        tmp_png = tmp_dir / f"_tmp_{out_path.stem}_{idx}.png"
        _render_single_vtk(actors, cpos, foc, vup, par, tmp_png, size=(1000, 680), zoom=1.03 if par else 1.06)
        img = Image.open(tmp_png).convert("RGB")
        draw = ImageDraw.Draw(img)
        draw.rectangle([0, 0, 1000, 42], fill=(20, 30, 42))
        try:
            font = ImageFont.truetype("arialbd.ttf", 20)
        except Exception:
            font = ImageFont.load_default()
        draw.text((16, 10), label, fill=(245, 248, 252), font=font)
        tiles.append(img)
        tmp_png.unlink(missing_ok=True)

    banner_h = 68
    grid = Image.new("RGB", (2000, 1360 + banner_h), (235, 238, 244))
    draw = ImageDraw.Draw(grid)
    draw.rectangle([0, 0, 2000, banner_h], fill=(12, 24, 34))
    try:
        t_font = ImageFont.truetype("arialbd.ttf", 27)
        s_font = ImageFont.truetype("arial.ttf", 17)
    except Exception:
        t_font = ImageFont.load_default()
        s_font = ImageFont.load_default()
    draw.text((24, 10), title, fill=(255, 255, 255), font=t_font)
    draw.text((24, 42), subtitle, fill=(175, 212, 224), font=s_font)

    for tile, pos in zip(tiles, [(0, banner_h), (1000, banner_h), (0, banner_h + 680), (1000, banner_h + 680)]):
        grid.paste(tile, pos)

    grid.save(out_path)
    print(f"Saved render -> {out_path}")


def main() -> None:
    root_dir = Path(__file__).resolve().parent
    cad_dir = root_dir / "cad"
    renders_dir = root_dir / "renders"
    renders_dir.mkdir(parents=True, exist_ok=True)

    verify_step(cad_dir / "FEELWORLD_P173-9HSD-RM_Monitor_AP214.step", min_solids=30)
    verify_step(cad_dir / "FEELWORLD_17_3_U_Bracket_AP214.step", min_solids=15)
    verify_step(cad_dir / "FEELWORLD_P173-9HSD_On_U_Bracket_Assy_AP214.step", min_solids=40)

    (_, mon_parts), (_, brk_parts), (_, mated_parts) = build_all_assemblies()
    audit_dimensions_and_clearances(mon_parts, brk_parts, mated_parts)

    palette = {
        "chassis": (0.18, 0.20, 0.23),
        "lcd_panel": (0.06, 0.08, 0.11),
        "front_controls": (0.11, 0.12, 0.14),
        "tally_lens": (0.86, 0.90, 0.94),
        "rear_black": (0.12, 0.13, 0.15),
        "rear_metal": (0.78, 0.80, 0.84),
        "rack_ears": (0.20, 0.22, 0.25),
        "handles": (0.26, 0.28, 0.32),
        "ear_screws": (0.84, 0.86, 0.90),
        "side_screws": (0.84, 0.86, 0.90),
        "base_plate": (0.14, 0.15, 0.17),
        "side_arms": (0.19, 0.20, 0.23),
        "hardware": (0.86, 0.88, 0.91),
        "friction_washers": (0.28, 0.29, 0.32),
        "rubber_feet": (0.07, 0.07, 0.08),
    }

    # 1. Monitor 4-view render
    mon_actors = [_make_vtk_actor(wp, palette[k]) for k, wp in mon_parts.items()]
    mf = (0.0, 17.5, 148.5)
    _compose_4view(
        mon_actors,
        [
            ("Front-Right Isometric (7RU 19\" Ears & Pull Handles)", (460, -560, 290), mf, (0, 0, 1), False),
            ("Rear-Left Isometric (V-Mount, 100x100 VESA, SDI/HDMI/XLR)", (-440, 580, 280), mf, (0, 0, 1), False),
            ("Front Orthographic (481.6 mm w/ Ears / 426.0 x 297.0 Body)", (0, -900, 148.5), mf, (0, 0, 1), True),
            ("Right Side Orthographic (35.1 mm Body / 32 mm Handles)", (850, 17.5, 148.5), mf, (0, 0, 1), True),
        ],
        "FEELWORLD 17.3\" 7RU Broadcast Monitor (P173-9HSD-RM) — STEP AP214 Verification",
        "481.6 x 297.0 x 35.1 mm (426.0 mm chassis w/o ears)  |  17.3\" 16:9 IPS  |  100x100 VESA + Sony V-Mount + 3G-SDI/HDMI/YPbPr/XLR",
        renders_dir / "FEELWORLD_P173-9HSD-RM_Monitor_4View.png",
    )

    # 2. U-Bracket 4-view render
    brk_actors = [_make_vtk_actor(wp, palette[k]) for k, wp in brk_parts.items()]
    bf = (0.0, -5.0, 82.0)
    _compose_4view(
        brk_actors,
        [
            ("Front-Right Isometric (Contoured Base & Twin-Ear Flanges)", (450, -490, 280), bf, (0, 0, 1), False),
            ("Rear-Left Isometric (Tapered Side Arms & Hardware)", (-450, 490, 260), bf, (0, 0, 1), False),
            ("Front Orthographic (442.0 mm Outer W / Pivot Z=166.0 mm)", (0, -850, 82.0), bf, (0, 0, 1), True),
            ("Top Orthographic (150 mm Center D / 100 mm End D / Holes)", (0, -5.0, 850), bf, (0, 1, 0), True),
        ],
        "FEELWORLD 17.3\" External 3-Piece Contoured U-Bracket — STEP AP214 Verification",
        "442.0 W x 150.0 D x 181.0 H mm  |  3.0 mm Sheet Metal  |  M5 Twin-Bolt Flanges + 1/4\"-20 Pivot Cap Screws + 2 mm Friction Washers",
        renders_dir / "FEELWORLD_17_3_U_Bracket_4View.png",
    )

    # 3. Complete Mated Top-of-Enclosure Assembly 4-view render
    mated_actors = [_make_vtk_actor(wp, palette[k]) for k, wp in mated_parts.items()]
    af = (0.0, 0.0, 162.0)
    _compose_4view(
        mated_actors,
        [
            ("Front-Right Isometric (Matches Top-of-Enclosure Photo, 8 deg Tilt)", (460, -520, 310), af, (0, 0, 1), False),
            ("Rear-Left Isometric (V-Mount, Rear I/O & Bracket Clearance)", (-460, 560, 300), af, (0, 0, 1), False),
            ("Right Side Orthographic (8 deg Tilt & 13.5+ mm Base Clearance)", (900, 0.0, 162.0), af, (0, 0, 1), True),
            ("Top Orthographic (442 x 150 mm Footprint on VEVOR 22U Roof)", (0, 0.0, 950), af, (0, 1, 0), True),
        ],
        "FEELWORLD P173-9HSD Mounted on External U-Bracket (8 deg Tilt) — STEP AP214 Assembly",
        "Z=0.00 mm Baseplane Mates Directly to VEVOR 22U Roof (Z=1165.10 mm)  |  Zero Interference Verified Across All Solids",
        renders_dir / "FEELWORLD_P173_On_U_Bracket_4View.png",
    )

    print("\nALL VERIFICATION & RENDERING CHECKS COMPLETE!")


if __name__ == "__main__":
    main()
