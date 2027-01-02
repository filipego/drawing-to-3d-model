"""Blender background inventory and optional isolated pose probe. Never saves the .blend."""
import argparse
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Matrix
import numpy as np


def args_from_cli():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, required=True, help="New JSON file. Refuse overwrite.")
    p.add_argument("--frame", type=int)
    p.add_argument("--rig", help="Armature object name, required in probe mode")
    p.add_argument("--bone", help="Pose bone to rotate about its head")
    p.add_argument("--axis", choices=("X", "Y", "Z"), help="Armature-space axis")
    p.add_argument("--degrees", type=float)
    p.add_argument("--watch", action="append", default=[], help="Visible mesh object. Repeat per surface.")
    a = p.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    opts = (a.rig, a.bone, a.axis, a.degrees)
    if a.watch or any(x is not None for x in opts):
        if not a.watch or any(x is None for x in opts):
            p.error("A probe needs --rig --bone --axis --degrees and at least one --watch.")
        if not 0 < abs(a.degrees) <= 180:
            p.error("Supply a nonzero angle up to 180 degrees.")
    if a.out.exists():
        p.error("Output already exists. Choose a new evidence path.")
    if not bpy.app.background:
        p.error("Use a disposable background process.")
    return a


def inventory(ob):
    """Record associations as clues, never infer functional independence from a name."""
    row = dict(name=ob.name, type=ob.type, visible=ob.visible_get(),
               render_disabled=ob.hide_render, parent=ob.parent.name if ob.parent else None,
               parent_type=ob.parent_type if ob.parent else None,
               bone_parent=ob.parent_bone or None, collections=[c.name for c in ob.users_collection],
               constraints=[dict(type=c.type, target=getattr(getattr(c,"target",None),"name",None),
                                 subtarget=getattr(c,"subtarget",None), muted=c.mute)
                            for c in ob.constraints])
    row["modifiers"] = [dict(type=m.type, name=m.name, viewport=m.show_viewport,
                             render=m.show_render, target=getattr(getattr(m,"object",None),"name",None),
                             group=getattr(m,"vertex_group",None)) for m in ob.modifiers]
    if ob.type == "ARMATURE":
        row["bones"] = {b.name: dict(parent=b.parent.name if b.parent else None,
                                     deform=b.use_deform, head=list(b.head_local),
                                     tail=list(b.tail_local)) for b in ob.data.bones}
    if ob.type == "MESH":
        m = ob.data
        row.update(mesh=m.name, vertices=len(m.vertices), polygons=len(m.polygons),
                   materials=[s.material.name if s.material else None for s in ob.material_slots],
                   groups=[g.name for g in ob.vertex_groups],
                   shape_keys=list(m.shape_keys.key_blocks.keys()) if m.shape_keys else [])
    return row


def triangles(mesh):
    mesh.calc_loop_triangles()
    a = np.empty(len(mesh.loop_triangles)*3, np.int32)
    mesh.loop_triangles.foreach_get("vertices", a)
    return a.reshape(-1,3)


def read_surfaces(rig, bone, names):
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    arm = rig.evaluated_get(graph)
    surfaces = {}
    for name in names:
        ob = bpy.context.scene.objects.get(name)
        if ob is None or ob.type != "MESH" or not ob.visible_get():
            raise ValueError(f"Need a visible mesh in the active view layer at this frame: {name}")
        item = ob.evaluated_get(graph)
        mesh = item.data
        if not mesh.vertices or not mesh.polygons:
            raise ValueError(f"Empty evaluated surface: {name}")
        xyz = np.empty(3*len(mesh.vertices), np.float32)
        mesh.vertices.foreach_get("co", xyz)
        transform = np.array(arm.matrix_world.inverted() @ item.matrix_world)
        v = xyz.reshape(-1,3) @ transform[:3,:3].T + transform[:3,3]
        if not np.isfinite(v).all():
            raise ValueError(f"Nonfinite coordinates: {name}")
        # Blender can switch a quad's display diagonal when a joint flexes.
        # Compare polygon connectivity before comparing derived triangles.
        loops = np.empty(len(mesh.loops), np.int32)
        starts = np.empty(len(mesh.polygons), np.int32)
        mesh.loops.foreach_get("vertex_index", loops)
        mesh.polygons.foreach_get("loop_start", starts)
        surfaces[name] = (v, triangles(mesh), loops, starts)
    return arm.pose.bones[bone].matrix.copy(), surfaces


def paired_edges(tri):
    edges = tri[:,[0,1,1,2,2,0]].reshape(-1,2)
    pairs, count = np.unique(np.sort(edges,axis=1), axis=0, return_counts=True)
    if len(pairs)==0 or np.any(count != 2):
        return False
    return len(np.unique(edges, axis=0)) == len(edges)


def volume_center(x, tri):
    # Signed tetrahedra about a local origin for numerical stability.
    origin = x.mean(axis=0)
    t = (x-origin)[tri]
    w = np.einsum("ij,ij->i",t[:,0],np.cross(t[:,1],t[:,2]))
    if abs(w.sum()) <= 1e-10 * np.abs(w).sum():
        return None
    return origin + np.average(t.sum(axis=1)/4,axis=0,weights=w)


def difference(before, after, delta):
    x, tx, lx, sx = before
    y, ty, ly, sy = after
    if x.shape != y.shape or not np.array_equal(lx,ly) or not np.array_equal(sx,sy):
        return {"status":"Polygon topology or order changed. Inspect corresponding landmarks manually."}
    predicted = x @ delta[:3,:3].T + delta[:3,3]
    row = dict(status="Measured. Interpret against the part record.",
               start_span=np.ptp(x, axis=0).tolist(),
               mean_vertex_position_travel=float(np.linalg.norm(y.mean(axis=0)-x.mean(axis=0))),
               max_vertex_travel=float(np.linalg.norm(y-x,axis=1).max()),
               max_residual_from_rigid_bone_motion=float(np.linalg.norm(y-predicted,axis=1).max()),
               edges_paired=paired_edges(tx), same_display_triangles=np.array_equal(tx,ty))
    if row["edges_paired"] and row["same_display_triangles"]:
        p, q = volume_center(x, tx), volume_center(y, ty)
        if p is not None and q is not None:
            row.update(start_volume_center=p.tolist(), end_volume_center=q.tolist(),
                       volume_center_travel=float(np.linalg.norm(q-p)))
    return row


def probe(a):
    rig = bpy.context.scene.objects.get(a.rig)
    if rig is None or rig.type != "ARMATURE" or a.bone not in rig.pose.bones:
        raise ValueError(f"Unknown armature or pose bone: {a.rig} / {a.bone}")
    bone = rig.pose.bones[a.bone]
    old = bone.matrix_basis.copy()
    start, before = read_surfaces(rig,a.bone,a.watch)
    center = start.translation.copy()
    desired = (Matrix.Translation(center) @ Matrix.Rotation(math.radians(a.degrees),4,a.axis)
               @ Matrix.Translation(-center))
    try:
        bone.matrix = desired @ start
        end, after = read_surfaces(rig,a.bone,a.watch)
    finally:
        bone.matrix_basis = old
        bpy.context.view_layer.update()
    actual = end @ start.inverted()
    err = float(np.max(np.abs(np.array(actual)-np.array(desired))))
    return dict(rig=a.rig,bone=a.bone,axis=a.axis,requested_degrees=a.degrees,
                space="armature",pivot=list(center),evaluated_delta=np.array(actual).tolist(),
                max_transform_error=err,
                note=("Requested rotation differs from evaluated motion. Check constraints and controls."
                      if err>1e-5 else "Direct pose reached. This does not certify attachment quality."),
                meshes={k:difference(before[k],after[k],np.array(actual)) for k in before})


def main():
    a = args_from_cli()
    sc = bpy.context.scene
    if a.frame is not None:
        sc.frame_set(a.frame)
    bpy.context.view_layer.update()
    report = dict(blender=bpy.app.version_string, source=Path(bpy.data.filepath).name,
                  scene=sc.name, frame=sc.frame_current, view_layer=bpy.context.view_layer.name,
                  autoexec_failed=bool(bpy.app.autoexec_fail),
                  objects=[inventory(o) for o in sc.objects if o.type not in {"CAMERA","LIGHT"}],
                  note="Source object inventory. It does not expand generated instances or validate motion.")
    if a.watch:
        report["probe"] = probe(a)
    data = json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False)
    with a.out.open("x",encoding="utf-8") as file:
        file.write(data+"\n")
    print("Wrote",a.out,"objects",len(report["objects"]))


if __name__ == "__main__":
    main()
