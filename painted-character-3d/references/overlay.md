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

## Compare each physical part

Before blocking out the character, trace the approved drawing on a separate layer at its original resolution. Give every visible physical feature its own entry, including repeated items and the gaps between them. Mark which edge belongs to which surface and which part passes in front. Separate physical forms from color, motifs, painted light and cast shadows. Keep the original visible beside the traces. Never derive the target from the model itself.

1. Record left and right separately. Measure locations, widths, heights, tilt, spacing, curve changes and counts. Trace internal boundaries such as the opening between chin and scarf, individual straps and each buckle bar, trouser folds against coat lining, and the toe cap against the boot. Mark uncertain or hidden depth as inferred.
2. From the registered camera, render the actual visible surfaces in neutral gray and a separate flat ID pass. Give each physical part or region a distinct solid color in this diagnostic pass only. Keep occlusion intact. Compare its visible mask to the corresponding trace. A part hidden behind another surface must not pass just because it exists in the file.
3. Inspect the half-opacity overlay, differences, then the gray image alone. Check silhouettes within the body, negative spaces, gaps, layer order and each landmark. Examine folds, sockets and curved surfaces in soft light, grazing light and near-front views from both sides. Use sections or depth views to verify thickness, clearance, bends and contact. A flat ID mask cannot prove volume.
4. Record one result per feature. A missing, doubled, buried, floating, wrongly angled or visibly misshapen part fails even with a perfect whole-body mask. Fix its geometry, retest the neighboring parts, then check the complete front and rotation again. Keep the full-image thresholds and all other checks.

`feature and side | art trace | visible mesh region | count and measurements | opening and overlap | depth and contact | evidence | pass or correction`

## Revise

Trace residuals in order of impact. Compare head, negative spaces, shoulder slope and stance, then lids, mouth corners, wrist creases, finger gaps, hems, curl hooks and sole thickness. Record region, direction, size in pixels, suspected cause, change and retest. For example, a red strip above a cuff and cyan below may mean a low cuff. Check the wrist center before shortening the arm. A black silhouette with a doubled pupil calls for a face check.

When side and back pictures exist, get the front right first, face included. Then fit the same shape to the sides and back as guides while the front stays exact, and use the in-between angles of the turn as the independent check. Otherwise keep a profile or rear three-quarter out of the fit. Review it after each large correction and again in motion. If used for tuning, reserve another angle. Without independent art, judge volume, construction and continuity there and call the hidden design inferred. Always compare revisions back to the approved original.

## Account for anatomy corrections

Follow the user’s recorded choice for each flagged feature. If they chose the original proportions, preserve them even if unusual. Only user-approved corrections may depart from the reference. Keep the original unmodified and the camera locked. Compare the full overlay, including the corrected areas. Record the original landmark, intended replacement, reason and verified result in the character notes. For example, an ear raised from mouth level should leave a visible offset at the ear and its attachments. Verify the new position against the neutral head and profiles. If a neck correction moves the head, account for that displacement and check that the face itself kept its proportions. Never hide differences by warping the drawing, masking regions or changing the camera.

A verified, user-approved correction counts as intentional. Preserve it through later fitting, explain it briefly at delivery and avoid claiming pixel identity. Investigate any unrelated drift under the usual likeness rules.

## Refinement loop

1. Record the requested scope, matched reference views, camera settings, mask source, milestone checks and what counts as done. Use the host’s goal feature when available. Reuse a relevant active goal and preserve unrelated goals. If unavailable, save the same criteria and progress in the working notes. Never imply work continues after the session unless it actually does.
2. Compare each complete registered view independently. Require shared foreground pixels divided by the union to be at least 0.995, before rounding. The helper reports a silhouette decision only. A 96% or 97% result requires another pass. Never average views, substitute a crop, pad the background, warp the view, or change thresholds to pass. Validate masks visually. If alpha is unusable, obtain a clean render mask and trace or segment the original faithfully. If no trustworthy comparison can be made, mark the view unverified. Do not invent a score.
3. Inspect the largest visible mismatch and the highest-impact identity detail. Record the cause, fix the model or pose, render again at the locked camera, inspect the overlay and remeasure. Compare the face, hands, nails, outline, hair, color and clothing even above the threshold. Retest other angles and motion. Keep the best verified revision and revert regressions.
4. If a method stalls, change the approach. Check registration and pose before proportions, inspect geometry without paint, isolate weights and outlines, then research the specific issue or rebuild the failing region if authorized. Continue in the same task. A progress report or a plan alone does not finish it.
5. Preserve the best revision, per-view scores, residuals, failed approaches and next concrete test at each checkpoint. Resume from that evidence after interruptions. Stop incomplete only on user direction or a concrete constraint that prevents further authorized progress, such as incompatible approved references after pose and camera checks. Finish independent work first. State the blocker and smallest decision or input needed. Never quietly lower the threshold or override approved anatomy. A review-only request reports findings without changing a model.

## Required decision before presentation

For every approved view and every checked [side or back picture](side-views.md), inspect the actual half-opacity overlay, toggle between layers and inspect the difference image. Generating files alone does not count. Check the whole figure and matching crops of the face, hair, hands, clothing, footwear and signature details. Recheck color, paint, line weight and expression with the overlay hidden. Confirm the model renders independently with reference planes disabled.

Keep a private record for each view with the revision, original, render, overlay, difference image, regions inspected and unresolved discrepancies. Repeat after any change affecting appearance. If a comparison is missing or an unintended visible discrepancy remains, withhold the model and all previews. No percentage authorizes presentation. Only show a verified visual match after the other requested delivery checks pass.

## Locate a silhouette error by height

On the already registered masks, sample horizontal bands at the same image rows through important landmarks. Compare left edge, right edge, occupied width and gaps separately. Matching widths with both edges shifted in the same direction suggests a position error. Opposing shifts suggest a width error. Split disconnected regions such as an arm beside the torso before drawing conclusions. Verify the suspect area in profile and on a held-out view. Never crop, resize or recenter the two masks independently to improve the acceptance score.
