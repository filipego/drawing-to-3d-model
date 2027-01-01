---
name: painted-character-3d
description: Build, refine, rig or animate a 3D character from generated concept art, a drawing or a painted reference. Build the unpainted head first, then the body. Require traced front overlays, gray motion tests and a three-panel review before surface painting. Use for Blender likeness overlays, stylized shading, organic hair, shoulder and gaze motion, gait, fingernail modeling, hand proportions, grasping, contact fixes and Godot playback review.
---

# Painted character in 3D

## The goal: one real 3D person

**Build one character who looks like a real person standing there while you walk around them.** Same person, same height, same hair and same clothes from every angle, turning smoothly with no jumps.

**The character has to look like the pictures all the way around. That's different from matching each picture.** The pictures show the look: this nose, this hair, these clothes, this way of painting. Give the whole model that look, also at every angle that has no picture. Don't treat the pictures as separate images to hit one after another.

## Front lock and depth guides

**Only the approved front is a tracing and overlay target. Never overlay, trace, register, project, warp or fit a profile or three-quarter drawing to the model.** This applies to the head, every body region, attachments and paint. Keep side, oblique and rear guides beside the turn. Never optimize their outline overlap, pixel differences, landmark distances or a per-angle score. Do not align a guide by changing the pose, camera, scale, floor or height.

1. Review the approved front beside a fresh render first. Then use the registered front overlay and inspect the individual forms. Save the approved front camera, pose, floor, height, outline, visible inner edges, openings, overlap order and landmarks.
2. Read the remaining views by eye for volume and construction. Separate skull depth from the nose, hair and accessories. Compare the chest, abdomen, pelvis, seat and clothing thickness in relation to the locked proportions. Use sections **of the model** to inspect depth. Treat differences in perspective and pose as uncertainty. Never chase the guide's contour.
3. Shape the shared mesh in depth. Check both profiles, halfway angles, the back and the continuous turn. The back is also a visual guide. Never overlay or trace it. A change to the rear can move the visible sides, front gaps and hem. Inspect all three after every change.
4. After every change, render again from the saved front camera. Compare beside the locked front, then overlay the fronts and check internal contours and contacts. Revert any unintended drift before continuing. Record the volume issue, what changed, what stayed fixed and any uncertainty. A conflict in the drawings is never a reason to deform the model by angle.

**Check real construction where the front leaves depth open.** Read the profile of the forehead and jaw together. Check how each ear attaches and turns back, how the hair flows over the skull and gathers at the nape, and how each layer of cloth wraps around the shoulders. Follow each visible fold or edge into the next view. Look for doubled rims, lost thickness, flattened forms and oversized masses. Keep the design’s asymmetry. Where a guide conflicts with the approved front, use anatomy and construction to resolve hidden volume. If a fix would visibly change the approved front, keep that version separate and show the tradeoff.

### Authorized anatomy corrections

Preserve the locked front by default. A generated front can contain an anatomical error that becomes clear in the turn. When the user explicitly authorizes a particular correction, allow that feature to change in front too. Apply the decision already given. If the choice is unresolved, ask about that feature before changing it. Never treat a conflicting guide alone as permission.

Save the original, mark the affected region and describe the intended change. Adjust the shared geometry using anatomy and the neighboring forms. Check [ear attachment and projection](references/model.md#place-each-ear-on-the-skull) when relevant. Keep unrelated features fixed. Show the original and revised fronts side by side, check the front overlay and inspect both profiles, rear and intermediate angles without overlays. Report the intended differences separately from accidental drift, including any change in occlusion. Revert unrelated changes. Retain the original whole-front measurement and record the corrected target once accepted. Never erase a mismatch by masking the score or moving the camera.

Use each view for the information it supplies.

- **The front** gives the face, the front of the clothes and the overall size. Match it exactly.
- **The two 90 degree sides** give the profile, the depth of the body and the sides of the hair and clothes.
- **The back** gives the back of the hair, head, clothes and body.
- **Halfway views** reveal depth, thickness and attachment errors hidden from the front. Inspect the same geometry at these angles. Reserve an additional oblique for an independent check.

Where two pictures meet, make them run on as one thing. A wave of hair, a fold or a stripe that starts in the back continues into the side with the same size, direction, color and light, so nobody can see where one picture ends. The result should look almost identical to the pictures, and always like one solid person. If you can only have one of the two, choose the solid person.

## Don't stop until it's done

**A failed check means keep working. It's never a reason to end your turn.** Set the finished character as your goal at the start, with the host's goal feature if it has one. After each round go straight on to the next: compare, fix the biggest difference, render, compare again. Show the required gray comparisons as each stage passes. Continue unless the user requested a pause or a decision is needed. If the host shows progress notes while you work, keep them to one line and carry on in the same turn.

You may end your turn only when:

1. **It's finished.** It passes the [first look test](references/side-views.md#the-first-look-test) and the other delivery checks. The final message shows the 360° video first, then the [complete set](references/presentation.md).
2. **A requested checkpoint is complete** or the user needs to decide something and all independent work is finished. A gray review never certifies a finished character.
3. **You truly can't continue,** such as a missing file or program. Say in one or two sentences what's missing. Difficult, slow or "good progress so far" doesn't count.

If the session is cut off, save where you were and continue from there next time without asking.

## Keep the screen free

Never take over Filipe's screen while working on a model. Do all the work in the background. Only open a window when Filipe asks to see something.

- Always run Blender in the background with `blender -b file.blend --python script.py`.
- For every Godot render, test or video, use the bundled [background runner](scripts/run.sh). Keep [listener.py](scripts/listener.py) beside it. Set `SKILL_DIR` to the directory containing this SKILL.md, independent of the project. The helper uses the GPU on macOS and requires zsh, Python 3 and Godot at `/Applications/Godot.app`. Set the size as needed.

  ```sh
  SIZE=1200x1200 zsh "$SKILL_DIR/scripts/run.sh" --path "/path/to/project" res://Scene.tscn
  ```

- Have the scene or script save its own images or frames and quit when finished. Never use Godot’s `--headless` for pictures because it disables rendering. If the helper fails, keep the screen free and diagnose the failure without launching a visible window.
- Inspect saved images by reading the files directly. Do not open a viewer or bring an application to the foreground.

## Ask for the side and back views first

**When the user supplies only a front picture for a build or likeness revision, one of your first messages asks whether they also have the angle views: both sides at 90 degrees, the angles in between and the back.** If they don't, make them with the image generator in use, or offer the user the ready-made prompt. Read [side and back views](references/side-views.md), then follow one way:

- **With side and back pictures** follow [front lock and depth guides](#front-lock-and-depth-guides). Run the [eight-view visual review](references/side-views.md#the-check-on-all-eight-views) and [smooth turn check](references/side-views.md#the-smooth-turn-check). Investigate impossible anatomy before adopting it.
- **With only the front:** continue with the normal workflow and design the sides yourself.

Both ways end each side with the proportion double check in that guide. Don't ask again if they were supplied or the user already answered.

## Mandatory at every step

**Judge the shapes side by side first.** Run the [independent side-by-side review](references/overlay.md#side-by-side-shape-review) on the whole character and every region, before and after each revision. View two unobstructed images at one scale without blending them. For the approved front, follow the visual review with the registered overlay. Correct discrepancies across the figure, including ones the user did not point out.

**Check every feature in both directions.** Follow the [two-way comparison](references/overlay.md#two-way-comparison). On the approved front, trace openings, curved returns and connectors as well as outer contours. Measure each repeated piece separately. Find both missing forms and invented ones. Sample points, grouped edges and overall scores cannot approve a feature. Keep it open until the entire visible shape and its attachment have been checked.

**Prove which way the surface bends.** At every gray pass, [verify relief and retest the assembly](references/overlay.md#verify-relief-and-retest-the-assembly). A ridge can match the outline of a hollow. Compare the actual depth across each feature and count its visible layers. A study, a status question or a list of remaining faults does not complete a revision. Keep correcting and testing the assembled model until the requested scope passes or a stop condition above applies.

**Build and test in gray before painting.** Follow the [required sequence](#workflow) and [stage checks](references/turnaround.md#checks-at-every-step). Start with the front of the head, finish the head around both sides and back, then build the body. Show the [three-panel comparison](references/overlay.md#three-panel-gray-review) for the verified gray head and again for the complete gray character. Any missing form, failed movement or missing evidence blocks painting. On a revision, preserve the [unchanged baseline](references/turnaround.md#lock-the-front-before-depth-work) first. Apply the same checks to the authorized scope, including affected connections. Resume from the last verified stage.

**Verify [shape, spacing and direction](references/overlay.md#verify-shape-spacing-and-direction) in gray for every feature.** On the approved front, trace how each form bends, tapers, overlaps and sits against its neighbors. Follow individual hair paths and skin folds, including the gaps between them. A correct position and outline can hide the wrong relief or flow. Require local comparisons before locking the front, after depth changes and after movement returns to neutral.

**Protect the approved version on every revision.** Before editing, follow the [revision checks](references/review.md#revision-checks). Lock everything outside the requested change, including the original front and existing performances unless the user asks to change them. Compare the actual rendered result with the approved version at matched angles and times. Unexplained differences or missing checks block delivery.

**Before each workflow step, subtask and correction**, reopen this SKILL.md, [the stage checks](references/turnaround.md#checks-at-every-step) and the linked guides for that work. Do this again after a resume, context reset or handoff. Identify the current revision, the last verified step and what must be visible to pass this one. A prior read or summary cannot clear a step.

**After each step**, reread its criteria and inspect the actual evidence from this revision. Record separate findings for left profile, right profile, back and hair contact. A front overlay, even at 100%, cannot clear any of these. Stop advancement on missing evidence or a failed check. Repair the cause, render again and repeat until the step passes. Recheck any earlier or downstream result affected by the edit. If one part is blocked, work only on independent checks within the current stage.

## Gray review and final delivery

**Show the verified gray comparison before advancing.** This is the required exception to private work in progress. Show only the checked stage and identify its scope. Apply the checks below to parts as they are built. Painted, export and final presentation requirements apply at their respective later stages.


Use [height bands](references/overlay.md#locate-a-silhouette-error-by-height) to diagnose contour errors. Check [painted depth](references/model.md#local-depth-without-changing-the-painting) before adding shading and [compare the export inventory](references/review.md#compare-the-export-against-an-inventory) after reimport.

**Keep revising until the likeness passes.** For character builds and likeness revisions, set a completion goal before modeling. Require at least **99.5% silhouette intersection over union (IoU) on the approved front only**. Use [visual checks of volume](references/side-views.md#the-check-on-all-eight-views) at other angles. Also require verified visual likeness, a smooth full turn and required motion checks. When the host supports a persistent task goal, use it within the authorized scope. Otherwise maintain a project-local progress record and resume it on continuation. Follow [the refinement loop](references/overlay.md#refinement-loop) after every failure. A low score, stalled approach, elapsed effort or iteration count never completes the task. Keep working while a useful authorized correction remains. Respect user stops and genuine blockers. Never claim a percentage for overall likeness.

**Inspect the source before any modeling, including the first blockout or revision.** Use the [ear and neck checks](references/model.md#ear-and-neck-checks). If ear placement or neck proportions look questionable after accounting for pose, ask the user whether to match the image exactly or correct the specific feature. Wait for their choice before building or editing the model. Only ask about flagged features and respect any decision already given. If neither is flagged, proceed without asking. Record the choice and verify it at blockout and after export.

**Check [paint and outline continuity](references/review.md#paint-and-outline-continuity) across visible joins.** Inspect both lit and shadow sides at close range and game size, including moving wrists. Preserve intentional material changes.

**Review hand shape and nails together.** Make a [four-view proportion sheet](references/hands.md#four-view-proportion-sheet) for each hand at blockout and after export. Check [finger taper and webbing](references/hands.md#finger-taper-and-webbing) with final outlines enabled. Reject cylindrical fingers, dark seams across knuckles and undersized nail beds. Match fullness to the individual’s build, palm, wrist and reference. If the user requests slimmer fingers, preserve joint lengths and refit each nail to the revised pad.

**Check every exposed fingernail.** Follow the [nail guide](references/nails.md) from blockout through export. Fit each plate to its own fingertip. Check profiles, surface attachment and nail contact during motion before delivery.

**Preserve thumb and finger size.** Never shorten, shrink or bury a thumb or finger to solve a pose, silhouette or collision. Establish human proportions for each digit on both hands. Verify physical length, thickness and visible reach in both profiles and through the turn after posing, skinning and export. A correct bone length alone cannot pass this check.

**Natural hands are mandatory from the first hand blockout.** Read [natural hands](references/hands.md) before implementation. Research real standing hands and Blender rigging, then resolve the empty-handed pose, palm volume, thumb opposition and individual finger bends before detailing. Preserve approved grips separately. Withhold completion until both hands pass a continuous 360° review close up and at full-body game scale, including movement and contact checks.

Keep drafts private. At each gray review and before final delivery, inspect the approved front and actual render side by side, then at 50% opacity using the [front overlay procedure](references/overlay.md). Match the front camera, pose, scale and floor. Inspect the registered head crop until the body exists, each region during refinement and the full exported front. Check the composite and difference image at full resolution and game size. Keep all profile and oblique comparisons unblended.

**Outside the required gray reviews, withhold visuals and model links until the final checks pass.** This includes previews, comparisons, overlays, turntables, animations, opening a viewer for the user and sharing draft files. Even 100% silhouette overlap can hide different eyes, hands, colors or ink. If any unintended likeness discrepancy remains, correct it and repeat the comparison privately. Check the result in rotation and motion for regressions.

**The full 360° inspection is mandatory and independent of front likeness.** Follow [turnaround inspection](references/turnaround.md) from blockout through final export. Give both profiles, the back and every angle between them the same depth, detail and finish as the front. Check the crown and underside in addition to the horizontal turn. Inspect both hands digit by digit, hair against the dressed shoulders and back, and the entire continuous rotation including the loop seam. Withhold the complete presentation if any angle fails or remains unchecked.

If evidence is missing, the overlay is unverified or an unexplained mismatch remains, keep working where possible. Don't end your turn over it unless you truly can't continue. Never present a failed check for approval. Record the exact revision, reference views, checks and outcome privately before showing the result.

## Mandatory presentation format

**For finished character delivery, lead with the 360° video.** The final message shows it first, playing in the chat, then all the other views. A file left in a folder doesn't count, and the character isn't finished until the user can watch it turn.

Every finished character presentation, including revisions, must follow the [seven-part presentation checklist](references/presentation.md). Prepare six PNGs and two MP4s privately. Show them together in order only after all checks pass. Include the original-left comparison and separate 50% overlay, eight relaxed views, expression and hand close-ups, three full-body poses, a scale lineup, one 360-degree turn and a signature performance. Each video runs 8 seconds at 60 fps. Use the character's own name, props, actions and project scale references.

## Workflow

Start at the stage the user needs. For a review, diagnose before editing. For a full build, follow the sequence below. Keep approved files intact and give each experiment a new revision. Follow local art direction, delivery requirements and the latest approved corrections. Store measurements and tuning in that character's notes. Never transfer one cast member's dimensions or timings by default.

1. **Establish the evidence.** Choose the way for the [side and back views](references/side-views.md). Read [modeling and paint](references/model.md). Identify the approved original for identity, lineup for relative size, footage for mechanics, approved take for timing and deployment camera for readability. Record conflicts, unseen areas and inferred choices. Use existing rigs or a simple proxy to test movement when helpful. Keep proxy shapes out of the design.
2. **Build the gray head first.** Set the full drawing scale, camera, pose and floor once. Measure body landmarks now, but leave body construction until the head passes. Plan movement and fit provisional controls as each volume is built.
   - **Front.** Start with the skull, jaw and large hair masses. Put the front painting over the gray model at 50% opacity. [Trace and fit every element](references/overlay.md#fit-the-mesh-to-the-tracing), including the shapes inside the face. Give each physical element its own volume and thickness. Hide the overlay, compare the traces beside the original and use painted light, shadow and side references to set depth. Inspect halfway views and [lock the gray front](references/turnaround.md#lock-the-front-before-depth-work).
   - **Sides and back.** Complete the same head around the fixed front. Check profiles, rear, obliques and continuous rotation. [Test movement in gray](references/rig.md#test-motion-in-gray), including eye aim, blinks and mouth opening. Run the [facial performance test](references/rig.md#facial-performance-test) with individual and combined expressions. Save the action and gray renders. Return to neutral and show the [three-panel head review](references/overlay.md#three-panel-gray-review) before starting the body.
3. **Build the gray body, then paint last.**
   - **Body.** Measure both sides. Build the large anatomical volumes first, fit joints beneath clothing and test bends. Repeat the traced front, hidden-overlay depth check and front lock for the body, then finish the sides and back. Fit hands, clothing, folds and attachments. Retest the head with neck, shoulders and costume connected. Run the [proportion double check](references/side-views.md#proportion-double-check).
   - **Before paint.** Pass the [complete gray turn](references/turnaround.md#before-the-first-paint), [every joint test](references/rig.md#test-motion-in-gray) and restored front. Replay the saved facial action on the assembled gray character. Show the [three-panel review](references/overlay.md#three-panel-gray-review) of the complete gray model with a face close-up. Honor any requested approval stop.
   - **Paint the verified surfaces.** Only now apply color, surface detail and ink to that same geometry. [Compare gray and painted expressions](references/rig.md#facial-performance-test) side by side using the same action, frames and cameras. Repeat the front overlay region by region and inspect the painted turn. If a physical feature depends on paint for its shape, repair the geometry and repeat the affected gray checks before resuming paint.
4. **Recheck the production rig after surfacing.** Use [rig and acting](references/rig.md) to test both sides, a look and nod, reach and recovery. Then use [travel and interaction](references/action.md) for a start, turn, stop and weighted pickup, or the relevant requested shot. Block with loose parts quiet. Work in seconds, on a fixed camera.
5. **Restore secondary motion.** Read [hair, fur and attachments](references/hair.md). Establish support at rest, then add follow-through group by group. Compare against the same body take.
6. **Verify delivery.** Follow [export and review](references/review.md). Require the revision comparison, including the surface check for supported GLBs or an equivalent comparison for other formats. Repeat the locked overlay on the final render and inspect the reserved view. Watch the performance in context. Report what you viewed, what was measured, what still differs and what could not be tested. If the engine or reference is missing, complete the available checks and keep the result private until verification is possible.
7. **Present the complete set.** Verify the [filenames, shots and playback](references/presentation.md) against the final revision. Withhold partial or unverified sets and keep working until the set is complete.

For a correction, reproduce the first bad frame, identify which layer introduced it, change one cause and rerun its test and neighboring poses. Preserve the user's preferred parts of the performance. Use the [study index](references/studies.md) when choosing movement references. All paths here are relative to this skill.
