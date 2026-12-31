# Export and review

Keep all captures private until the final [mandatory overlay check](overlay.md) and [complete presentation checklist](presentation.md) both pass. If likeness remains unresolved, keep working and show nothing.

Require an independent [full-turn inspection](turnaround.md) in the delivery renderer. Log incomplete regions and transition faults even if the original-image comparison passed.

## From Blender to Godot

1. Save an editable source and a separate delivery copy. Record software versions, units, axes, rest pose, action names and ranges, effective fps, root owner and expected mesh/material variants. Pack or resolve textures. Remove reference planes and diagnostic geometry from the export selection.
2. Evaluate constraints and drivers. Where runtime lacks equivalents, bake visual transforms to deform bones in the copy. Include required sockets, root tracks and shape keys. Ensure the baked copy plays with redundant drivers disabled. Check rotations across wraparound, corrective weights and first/last samples. Keep live and authored contributions explicit.
3. Export a test glTF/GLB with skin, required animations, morphs and textures. Reimport into a clean viewer. In Godot inspect the skeleton hierarchy, bind pose, bone map, clip durations, root track, loop flags and animation blending. Rebuild custom ink and paint shaders where needed. Compare neutral, maximum bend, contact and release at identical seconds. Check missing tracks, axis flips, sRGB conversion, filtering, transparency and influence pruning before changing source art.
4. Verify actual controller playback in the target scene. Check that procedural breathing, hair, joint helpers and root displacement each run once. For an orthographic viewport composite, lock the foot anchor, scale presentation for depth and sample down with area coverage. Inspect thin lines at the far end. Capture final posed meshes after modifiers.

## Evidence to keep

- Match the original camera for the final overlay. Compare the reserved view and turntable. Then hold the camera fixed while the character turns. Inspect both profiles, rear three-quarter and low angles that reveal palm or sole surfaces.
- Watch the whole shot unguided at game size and normal speed. Can you identify the thought, supporting foot, effort and stop? Compare rhythm against footage. Replay the same captured frames slowly. Follow one chain at a time from eyes to shoulders, sleeve to fingers, belt to sole and root to curl tip.
- Scrub before, at and after each contact, reversal, cut and control switch. Plot evaluated paths beside visible skin. Test suspected mesh pairs in common coordinates with triangle intersection checks. Narrow a sparse scan to every intervening frame around hits. Check containment, near misses, ink seams and apparent detachment visually. A sampled pass cannot certify unsampled frames.
- Loop several cycles with no duplicated terminal sample. Compare pose and velocity across the seam. Interrupt mid-step, reverse, resume, stop on a slope and wait past the expected idle. Check the actual interactive path separately from recorded playback.
- For video delivery decode the result. Check fps, duration, frame count, framing and unexpected freezes or jumps. Inspect flagged frames and watch the encoded result. Distinguish decoded counts, sampled visual checks and full-speed viewing.

Run the [mandatory hand release check](hands.md#mandatory-release-check) and [nail check](nails.md#mandatory-nail-check) before delivery. Record each hand separately at close range and full-body scale, including collision checks and matched before-and-after results.

## Revision record

Copy into working notes and fill only applicable rows.

| Evidence | Record |
|---|---|
| Identity | Approved image/version, corrections, lineup, inferred views |
| Fit | Camera, pose, floor, bilateral measurements, masks, crops, overlay and holdout |
| Motion | Footage and time range, support events, rig map, action clock, travel owner |
| Failure | First frame, view, measured drift or gap with units, visible symptom |
| Repair | Changed control or surface, preserved behavior, before/after paths |
| Delivery | Source and export versions, runtime capture, playback speeds, tests run, remaining uncertainty |

Keep numerical tolerances tied to character scale, intended stretch and visible pixel error. Report unresolved differences plainly. Preserve earlier approvals and promote only reusable findings into shared guidance.

## Did an export silently change the surface?

For two uncompressed GLB 2.0 files with unique mesh names, embedded positions and triangle lists, run the optional local check from the skill directory with Python 3 and NumPy.

```sh
python3 scripts/check_surface.py before.glb after.glb
```

The JSON lists added, missing and changed meshes. Exit code 0 means the named triangle surfaces match exactly in mesh-local coordinates. A difference returns 1 with a report. Treat errors or absent reports as unverified. After an intentional edit, compare the changed list against the intended regions. A paint-only pass should leave the surface unchanged. Reordered triangles and duplicate vertices at UV seams are allowed. Tiny rounding changes and retriangulation can flag a difference. This check ignores winding, transforms, materials, normals, UVs, skinning and morph targets. Check those independently, then compare actual poses in the engine.

## Paint and outline continuity

- At every visible join, compare the final render at game scale and close up. Include the forearm to wrist to hand, neck to face, ankles, modular clothing and mechanical parts. Preserve intentional seams, cuffs, paint boundaries and changes of material.
- Inspect the front, profiles and shadow side with the same pose, camera, lighting and color transform. Check a neutral unlit pass and an ink-free pass to isolate geometry, painted color and outlines. Verify texture versus vertex color, color space, normals, material settings and painted light direction before changing scene lighting.
- For continuous skin, compare neighboring samples on the same plane on both sides of the join. Match highlights and shadows separately. Blend locally across a narrow region that follows the joint. Preserve the skin tone, painted form, brushwork and nail contrast. Avoid flat color bands, visible seams and shading that slides during rotation.
- Compare the outer contour with neighboring forms. If a thick arm meets faint fingers, test a softer forearm, a stronger hand and a gradual taper. Pick the treatment that connects the silhouette while preserving finger gaps and delicate nail edges. Keep values character-specific.
- Repeat the matched comparison in the target viewer during the full turn, wrist twist, walk and contact poses. Check for flicker, double outlines or a visible jump. Record whether the fix lives in the asset or the viewer. Retest any other required export path independently.

## Compare the export against an inventory

Record expected dimensions, rig hierarchy, deform groups, material and image assignments, sockets, morphs, triangle budget and required clips before export. Inspect a fresh import in an empty scene. Compare counts and names with allowance for documented splits, merges and external runtime clips. Calculate clip time with the effective frame rate and verify events at matched seconds. Report unexpected differences even if the importer succeeds.

For skinned meshes, count zero-weight vertices, weights outside the project's normalization tolerance, orphaned groups and vertices exceeding the target influence limit. Count only groups bound to deforming bones. Separate rigid attachments and intentional masks. Inspect suspect vertices before changing weights. Repeat after export since importers can prune or normalize them. Even perfect sums require visual tests at maximum flexion, twist and reach.
