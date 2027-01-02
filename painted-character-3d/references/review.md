# Export and review

Show the verified [three-panel gray reviews](overlay.md#three-panel-gray-review) during construction. Keep final delivery captures private, apart from explicitly requested diagnostics or evidence needed for a decision, until the final [mandatory overlay check](overlay.md) and [complete presentation checklist](presentation.md) both pass. While likeness remains unresolved, continue working. Limit interim visuals to required reviews, requested previews and decisions.

Require an independent [full-turn inspection](turnaround.md) in the delivery renderer. Log incomplete regions and transition faults even if the original-image comparison passed.

## Plan contact before modeling

Every solid part needs a place to sit and room to move. This applies to any pair of objects, to nonadjacent surfaces within a mesh and to contact with the environment. A clean outline or a hidden crossing cannot establish clearance.

1. **Before either part is detailed**, list each pair that can meet through its range. Record the supporting surface, the supported part, the intended relation (clear, touching, sliding, hinged or joined), thickness, pivot and closest pose. Check the space swept between poses. Include hidden surfaces, closures, fasteners, seams, raised details and props.
2. **Build the support first.** Fit the inner surface of the next part to that support, then add the actual thickness. Form openings for anything passing through a layer. Route straps and strands from root to end. Use section cuts along and across contact. Design a join as a shared boundary, socket or real opening. A hidden crossing through solid material is still a failure.
3. **While blocking in gray**, move one part at a time, then combine the motions. Test rest, approach, contact, maximum bend, reversal, release and return. Check both sides, underneath and the full turn with every neighboring part restored. Correct pressure by shaping the contact surfaces or deformation. Keep intentional air gaps and avoid floating supports.
4. **Before advancing**, inspect evaluated meshes in one coordinate system. Test triangle crossings, self-intersections between nonadjacent faces and containment. Distinguish touching from penetration with sections and signed clearance where surface orientation is reliable. A missed ray is unknown. Use actual scale and justify numerical tolerances. Check all delivered frames and the loop boundary for moving contacts. Subdivide fast transitions where a part could pass through between samples. Report untested ranges explicitly.
5. **After changing either part**, repeat the affected pairs and assembled movement with final modifiers, thickness and export. Record the pair, pose or frame, contact evidence, worst clearance and outcome. A failed pair blocks dependent work. Fix construction, weights or motion and retest. Never hide a breach with paint, framing, outlines or a disabled mesh.

## From Blender to Godot

1. Save an editable source and a separate delivery copy. Record software versions, units, axes, rest pose, action names and ranges, effective fps, root owner and expected mesh/material variants. Pack or resolve textures. Remove reference planes and diagnostic geometry from the export selection.
2. Evaluate constraints and drivers. Where runtime lacks equivalents, bake visual transforms to deform bones in the copy. Include required sockets, root tracks and shape keys. Ensure the baked copy plays with redundant drivers disabled. Check rotations across wraparound, corrective weights and first/last samples. Keep live and authored contributions explicit.
3. Export a test glTF/GLB with skin, required animations, morphs and textures. Reimport into a clean viewer. In Godot inspect the skeleton hierarchy, bind pose, bone map, clip durations, root track, loop flags and animation blending. Rebuild custom ink and paint shaders where needed. Compare neutral, maximum bend, contact and release at identical seconds. Check missing tracks, axis flips, sRGB conversion, filtering, transparency and influence pruning before changing source art.
4. Verify actual controller playback in the target scene. Check that procedural breathing, hair, joint helpers and root displacement each run once. For an orthographic viewport composite, lock the foot anchor, scale presentation for depth and sample down with area coverage. Inspect thin lines at the far end. Capture final posed meshes after modifiers.

## Evidence to keep

- Match the original camera for the final overlay. Compare the reserved view and turntable. Then hold the camera fixed while the character turns. Inspect both profiles, rear three-quarter and low angles that reveal palm or sole surfaces.
- Watch the whole shot unguided at game size and normal speed. Can you identify the thought, supporting foot, effort and stop? Compare rhythm against footage. Replay the same captured frames slowly. Follow one chain at a time from eyes to shoulders, sleeve to fingers, belt to sole and root to curl tip.
- Scrub before, at and after each contact, reversal, cut and control switch. Plot evaluated paths beside visible skin. Apply the [contact plan](#plan-contact-before-modeling) to all pairs that can meet. Use sparse scans only for diagnosis. Check containment, near misses, ink seams and apparent detachment visually. A sampled pass cannot certify unsampled frames.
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

## Revision checks

1. **Set the baseline before editing.** Keep the approved source, exported asset, front painting and rendered clips intact. Work on a copy. Record the requested changes, allowed parts and shared dependencies. Preserve the last approved appearance per pose. If approval is unclear, keep the supplied starting version as a separate baseline and label it accurately.
   For modeling or likeness work, capture the [unchanged painted and gray front](turnaround.md#lock-the-front-before-depth-work) first. Record pre-existing shape errors against the artwork separately from later drift. For every affected physical part, require the [gray and ID comparison](overlay.md#compare-each-physical-part) before painting and after export. Matching geometry between shading modes cannot establish likeness.

2. **Contain the change.** Isolate shared materials, shaders and rig controls before editing them. Compare the source and export against the baseline after each pass. Run the surface check below when supported. Otherwise compare evaluated geometry in the authoring tool. Also check transforms, normals, UVs, textures, shader code and parameters, weights, joints, constraints, shape keys, animation curves, timing and runtime overrides. Automate these diffs where possible. Review every difference against the allowed parts. Restore unrelated changes in the working copy, then repeat the checks.
3. **Compare identical shots.** Render before and after in the delivery engine with the same camera, lighting, pose, scale and time. Include the approved front pose with props and a separate relaxed front. Compare each with its own baseline and the applicable original painting. Inspect color and detail inside the silhouette, including facial hair, cloth folds, stitching, shadows and outlines. Check the full body at game scale and affected areas at full resolution.
4. **Check the angles between poses.** Inspect a continuous turn, both profiles and the views just behind each ear. Review the ear rim and lobe, hairline, brow, eyelids, nose, lips, facial hair, neck and collar. Look for slivers, gaps, disconnected contours, texture stretching and visible intersections. Trace both wrists and knees through their clothing. Use unlit and outline-free views to isolate faults, then verify with final paint and ink. A single contact point cannot establish a natural anatomical join.
5. **Check animation separately.** Play each affected performance alongside its baseline at normal speed. Step through transitions, peak bends, abrupt changes and the loop. Inspect close-ups at matching times. Check hair roots and ties relative to the skull, loose ends through follow-through, cloth layers during movement and grip contact. Compare motion between consecutive frames locally on each affected part. A smooth standing turn, constant frame rate or unchanged rest mesh cannot clear a moving pose.
6. **Keep evidence and stop regressions.** Record matched frame paths, changed parts, measurements, visual findings and untested cases. Separate pre-existing defects from new ones. A visible regression blocks release even if numerical checks pass. Restore the last verified state of affected parts and retry the scoped edit. Never mark a check passed based on a different pose, revision or region.

## Did an export silently change the surface?

For two uncompressed GLB 2.0 files with unique mesh names, embedded positions and triangle lists, run the required local check from the skill directory with Python 3 and NumPy.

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

Compare [the part record](parts-checks.md#part-record) with the reimport. Test each combination of layers that the brief requires and each change of owner. Verify a released item stays independent while its former support moves.

Record expected dimensions, rig hierarchy, deform groups, material and image assignments, sockets, morphs, triangle budget and required clips before export. Inspect a fresh import in an empty scene. Compare counts and names with allowance for documented splits, merges and external runtime clips. Calculate clip time with the effective frame rate and verify events at matched seconds. Report unexpected differences even if the importer succeeds.

For skinned meshes, count zero-weight vertices, weights outside the project's normalization tolerance, orphaned groups and vertices exceeding the target influence limit. Count only groups bound to deforming bones. Separate rigid attachments and intentional masks. Inspect suspect vertices before changing weights. Repeat after export since importers can prune or normalize them. Even perfect sums require visual tests at maximum flexion, twist and reach.
