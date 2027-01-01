# Register once, compare repeatedly

At blockout, near completion and after export, save the original, render, camera settings, pose and revision. Keep reference left, render right. For a painted action pose, make a dedicated pose and include the correct props. Keep a separate relaxed rig pose. Exclude scenery, guides, shadows and overlays from both masks. Preserve holes between fingers and curls. Check transparency against black and white. A painted checkerboard is opaque.

## Match the camera

- Use the same pixel canvas, pixel aspect, orientation and color transform. Record projection, lens and sensor or orthographic scale, camera transform, shift, crop, floor row and horizontal anchor. Fix pose, yaw, pitch and roll using centerline, sole plane, visible top surfaces and overlap order. Perspective changes near/far ratios. If the drawing compresses depth, try orthographic first.
- Set uniform scale from the approved height with the same endpoints. For a square-pixel portrait camera using vertical fit, world height in frame equals subject height in world units times canvas height divided by subject height in pixels. Confirm with a render. Translate the planted sole and a stable horizontal landmark into register. Use a third landmark to detect error. Do not stretch axes, align each feature separately or auto-fit each new bounding box.
- If all edges double in the same direction, check registration. Opposing drift above and below the anchor suggests scale. A near hand too large with the far hand too small suggests lens or pose. Once calibrated, freeze the camera. If the camera must change, re-render the baseline too.

## Compare

In an editor, stack the render over the original at half opacity. Blink the top layer, inspect Difference mode and toggle back to normal color. Or use Python 3 with Pillow installed in an isolated environment. From the skill folder, substitute your own paths and a fresh output directory.

```sh
python3 scripts/overlay.py original.png render.png checks/v1
python3 scripts/overlay.py original.png render.png checks/v1-face --crop 100 80 350 310
```

Use same-size sRGB PNGs. Crop coordinates run from top left to exclusive bottom right and apply to both. The helper preserves registration. Inspect pair.png, overlay.png and difference.png on neutral gray. For usable alpha masks, silhouette.png shows missing shape in red and excess in cyan. Black includes both shared shape and empty space. metrics.json reports pixel counts, intersection divided by union and mean absolute RGB channel error on shared foreground in 8-bit values. Null means unavailable. Opaque inputs still give visual comparisons. Check masks manually for stray marks and use the same --threshold across revisions (default 128). Color error includes lighting and stroke changes.

## Fit the mesh to the tracing

For each stage, block the large masses first. Place the front painting over the gray model at 50% opacity in the fixed camera. Trace on a separate layer registered to the original, never to the model. Follow this loop for **each** visible feature on both sides, including small or repeated parts. Keep the same front registration across the entire model.

1. With the original at native resolution, trace the entire visible contour of each physical form independently. Include each eyebrow, upper and lower eyelid, eye, nose, lip, ear, earring, facial crease, lock of hair and every cloth fold. Preserve asymmetry. Trace both boundaries of each band or fold, its taper, changes in curvature, endpoints, enclosed spaces and overlap order. Mark the centers, sizes and spacing of individual fasteners. Identify uncertain marks separately from physical parts. A shine spot can be a reflection.
2. In the fixed front camera, lay the drawing at half opacity over the unpainted gray model as a non-rendering reference. Fit the actual geometry to the complete trace, section by section. Trace the upper and lower arches of each brow, both lid margins and the visible iris arc under the lid. Follow separate creases to their ends. Repeat for every garment edge, opening, seam with relief and accessory. Keep connected anatomy continuous where appropriate.
3. Compare a fresh visible part mask against the art tracing. Inspect the boundary around the full perimeter and across sections through each bend and narrow point. Record the worst local deviation and where it occurs. A matching box, centerline, spacing or outer silhouette alone cannot pass. If an edge disappears, identify what covers it and fix the surfaces that meet there. Never shift the reference per part, mirror an asymmetric feature, evenly distribute irregular repeats or deform a rendered image to fit.
4. Hide the painting in the modeling view. Put the traced lines beside the untouched original. Use its light and shadow, overlaps and side pictures to infer the depth of each element. Check how far the brows project, how deeply the eyes sit, how full the lips are and how each lock and fold turns away. Give each form its own thickness, curvature and attachment. Join continuous surfaces where they bend together. Inspect both halfway views at ±45°, both profiles and the angles between them under neutral and grazing light. Check sections for support and clearance. Keep purely painted accents for the paint pass. Never leave flat cutouts or camera-dependent geometry.
5. Re-render through the locked camera. Inspect the fresh half-opacity overlay, the difference, the isolated visible edges and gray alone. Correct the largest mismatch, then retest adjacent features and the whole front. Save the trace, comparison, depth evidence and unresolved discrepancies. Do not advance with a visible shape error or an unverified feature.

## Verify shape, spacing and direction

Before locking the front, compare matched close-ups of the original, the unpainted render and the flat part colors at the same scale. Use the original to mark starts, bends, peaks, ends and the gaps to neighboring landmarks. Measure those points on the render independently. Check the direction at each end and through the bend. Compare widths and relief along the path. Use the obliques to confirm depth and attachment. Keep one camera registration throughout.

- **Hair.** Trace from root to tip on each side. Follow the sweep, individual tapered hairs, split tips, crossings, gaps and which lock lies on top. Include eyebrows, the upper lip, short tufts below the lip and stray hairs visible in the design. Model distinct overlapping strands wherever they define structure. Reject a single smooth lump or uniform parallel grooves that lose the original flow. Leave mere color strokes for paint.
- **Skin.** Follow both sides of each crease and the volume it bounds. Check the distance from each inner brow to its nearest crease as well as the gap between creases. Check the lower lid and the separate soft fold beneath it, cheek fullness, ear size, inner ear bends and lobe attachment. Match where each fold starts, deepens and fades. Preserve continuous skin. Never extend a nearby rim into a circular groove on the cheek without evidence.
- **Clothing and hardware.** Trace the bend and return of each fold, thickness of edges, and the spacing, size, tilt and count of each repeated detail. Preserve uneven construction. Distinguish a physical edge from a glint by checking the surrounding form and other views. Record unresolved marks instead of inventing or dropping parts.

Save the local comparison and record the largest mismatch for each feature. Wrong direction, missing layers, misplaced bends, changed gaps or extra ridges block approval even when the part mask matches. Correct the geometry, then repeat the local and overall checks after depth edits and after returning from motion to neutral.

## Compare each physical part

Before blockout, inventory the elements in the approved drawing. Trace them at original resolution over the large gray masses for each stage. Give every visible physical feature its own entry, including repeated items and the gaps between them. Mark which edge belongs to which surface and which part passes in front. Separate physical forms from color, motifs, painted light and cast shadows. Keep the original visible beside the traces. Never derive the target from the model itself.

1. Record left and right separately. Measure locations, widths, heights, tilt, spacing, curve changes and counts. Trace internal boundaries such as the opening between chin and scarf, individual straps and each buckle bar, trouser folds against coat lining, and the toe cap against the boot. Mark uncertain or hidden depth as inferred.
2. From the registered camera, render the actual visible surfaces in neutral gray and a separate flat ID pass. Give each physical part or region a distinct solid color in this diagnostic pass only. Keep occlusion intact. Compare its visible mask to the corresponding trace. A part hidden behind another surface must not pass just because it exists in the file.
3. Inspect the half-opacity overlay, differences, then the gray image alone. Check silhouettes within the body, negative spaces, gaps, layer order and each landmark. Examine folds, sockets and curved surfaces in soft light, grazing light and near-front views from both sides. Use sections or depth views to verify thickness, clearance, bends and contact. A flat ID mask cannot prove volume.
4. Record one result per feature. A missing, doubled, buried, floating, wrongly angled or visibly misshapen part fails even with a perfect whole-body mask. Fix its geometry, retest the neighboring parts, then check the complete front and rotation again. Keep the full-image thresholds and all other checks.

`feature and side | art trace | visible mesh region | count and measurements | path, bends, taper and gaps | opening and overlap | depth and contact | evidence | pass or correction`

## Three-panel gray review

Show these three panels side by side in this order after the head passes its gray turn and motion tests, then again after the assembled body passes and before any surface painting. For a scoped revision show the checked region in context. Include a matching face close-up for the head and full-character reviews.

1. **Left — approved painting.** Use the untouched source at the registered scale.
2. **Center — neutral gray.** Hide the reference, tracing, textures, painted shadows and ink. Use soft studio light so the actual relief remains visible.
3. **Right — the same gray model with plain colors.** Assign distinct flat, unlit diagnostic colors to the actual visible parts or regions. Keep occlusion, holes and overlaps. Never draw a missing edge into this pass or sample the painting onto it.

Keep camera, crop, pose, expression, scale and landmark registration identical. Both renders must use the same evaluated geometry and visibility. Inspect the face internally at full resolution, then the whole stage at game size. Only color and shading may differ. Check the count, spacing, angle, thickness, openings, attachments and overlaps of every physical feature. If something reads correctly only in the painting or plain-color pass, fix the mesh, rerun the overlays, turn and movement tests and regenerate all affected panels. Record the revision and evidence. Show the verified comparison in chat. Pause if the user asked to approve that stage, otherwise continue.

## Revise

Trace residuals in order of impact. Compare head, negative spaces, shoulder slope and stance, then lids, mouth corners, wrist creases, finger gaps, hems, curl hooks and sole thickness. Record region, direction, size in pixels, suspected cause, change and retest. For example, a red strip above a cuff and cyan below may mean a low cuff. Check the wrist center before shortening the arm. A black silhouette with a doubled pupil calls for a face check.

When side and back pictures exist, get the front right first, face included. Then fit the same shape to the sides and back as guides while the front stays exact, and use the in-between angles of the turn as the independent check. Otherwise keep a profile or rear three-quarter out of the fit. Review it after each large correction and again in motion. If used for tuning, reserve another angle. Without independent art, judge volume, construction and continuity there and call the hidden design inferred. Always compare revisions back to the approved original.

## Account for anatomy corrections

Follow the user’s recorded choice for each flagged feature. If they chose the original proportions, preserve them even if unusual. Only user-approved corrections may depart from the reference. Keep the original unmodified and the camera locked. Compare the full overlay, including the corrected areas. Record the original landmark, intended replacement, reason and verified result in the character notes. For example, an ear raised from mouth level should leave a visible offset at the ear and its attachments. Verify the new position against the neutral head and profiles. If a neck correction moves the head, account for that displacement and check that the face itself kept its proportions. Never hide differences by warping the drawing, masking regions or changing the camera.

A verified, user-approved correction counts as intentional. Preserve it through later fitting, explain it briefly at delivery and avoid claiming pixel identity. Investigate any unrelated drift under the usual likeness rules.

## Refinement loop

1. Record the requested scope, matched reference views, camera settings, mask source, milestone checks and what counts as done. Use the host’s goal feature when available. Reuse a relevant active goal and preserve unrelated goals. If unavailable, save the same criteria and progress in the working notes. Never imply work continues after the session unless it actually does.
2. Compare each complete registered view independently. The following threshold applies to the front and other exact targets. Use the [guide thresholds](side-views.md#the-check-on-all-eight-views) for side, back and intermediate drawings. During head work examine registered head boundaries separately and reserve whole-body scores for the assembled character. Require shared foreground pixels divided by the union to be at least 0.995, before rounding. The helper reports a silhouette decision only. A 96% or 97% result requires another pass. Never average views, substitute a crop, pad the background, warp the view, or change thresholds to pass. Validate masks visually. If alpha is unusable, obtain a clean render mask and trace or segment the original faithfully. If no trustworthy comparison can be made, mark the view unverified. Do not invent a score.
3. Inspect the largest visible mismatch and the highest-impact identity detail. Record the cause, fix the model or pose, render again at the locked camera, inspect the overlay and remeasure. Compare the face, hands, nails, outline, hair, color and clothing even above the threshold. Retest other angles and motion. Keep the best verified revision and revert regressions.
4. If a method stalls, change the approach. Check registration and pose before proportions, inspect geometry without paint, isolate weights and outlines, then research the specific issue or rebuild the failing region if authorized. Continue in the same task. A progress report or a plan alone does not finish it.
5. Preserve the best revision, per-view scores, residuals, failed approaches and next concrete test at each checkpoint. Resume from that evidence after interruptions. Stop incomplete only on user direction or a concrete constraint that prevents further authorized progress, such as incompatible approved references after pose and camera checks. Finish independent work first. State the blocker and smallest decision or input needed. Never quietly lower the threshold or override approved anatomy. A review-only request reports findings without changing a model.

## Required decision before presentation

The following checks govern final delivery. For the earlier gray reviews, use the [three panels](#three-panel-gray-review) and check the current scope without paint.

For every approved view and every checked [side or back picture](side-views.md), inspect the actual half-opacity overlay, toggle between layers and inspect the difference image. Generating files alone does not count. Check the whole figure and matching crops of the face, hair, hands, clothing, footwear and signature details. Recheck color, paint, line weight and expression with the overlay hidden. Confirm the model renders independently with reference planes disabled.

Keep a private record for each view with the revision, original, render, overlay, difference image, regions inspected and unresolved discrepancies. Repeat after any change affecting appearance. If a comparison is missing or an unintended visible discrepancy remains, withhold the model and all previews. No percentage authorizes presentation. Only show a verified visual match after the other requested delivery checks pass.

## Locate a silhouette error by height

On the already registered masks, sample horizontal bands at the same image rows through important landmarks. Compare left edge, right edge, occupied width and gaps separately. Matching widths with both edges shifted in the same direction suggests a position error. Opposing shifts suggest a width error. Split disconnected regions such as an arm beside the torso before drawing conclusions. Verify the suspect area in profile and on a held-out view. Never crop, resize or recenter the two masks independently to improve the acceptance score.
