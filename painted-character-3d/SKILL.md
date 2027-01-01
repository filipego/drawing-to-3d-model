---
name: painted-character-3d
description: Build, refine, rig or animate a 3D character from generated concept art, a drawing or a painted reference. Require original-image overlays and withhold unfinished model previews. Use for Blender likeness overlays, stylized shading, organic hair, shoulder and gaze motion, gait, fingernail modeling, hand proportions, grasping, contact fixes and Godot playback review.
---

# Painted character in 3D

## The goal: one real 3D person

**Build one character who looks like a real person standing there while you walk around them.** Same person, same height, same hair and same clothes from every angle, turning smoothly with no jumps.

**The character has to look like the pictures all the way around. That's different from matching each picture.** The pictures show the look: this nose, this hair, these clothes, this way of painting. Give the whole model that look, also at every angle that has no picture. Don't treat the pictures as separate images to hit one after another.

When there are pictures of the sides and back, **don't try to match all of them exactly.** They never agree with each other perfectly, so a model that copies every one jumps from picture to picture. Take from each picture what it shows best, and join it into one body:

- **The front** gives the face, the front of the clothes and the overall size. Match it exactly.
- **The two 90 degree sides** give the profile, the depth of the body and the sides of the hair and clothes.
- **The back** gives the back of the hair, head, clothes and body.
- **The angles in between** are only for looking. They should follow by themselves when the front, sides and back are right.

Where two pictures meet, make them run on as one thing. A wave of hair, a fold or a stripe that starts in the back continues into the side with the same size, direction, color and light, so nobody can see where one picture ends. The result should look almost identical to the pictures, and always like one solid person. If you can only have one of the two, choose the solid person.

## Don't stop until it's done

**A failed check means keep working. It's never a reason to end your turn.** Set the finished character as your goal at the start, with the host's goal feature if it has one. After each round go straight on to the next: compare, fix the biggest difference, render, compare again. Don't stop to report progress, show a partial result, list what's left or ask whether to continue. If the host shows progress notes while you work, keep them to one line and carry on in the same turn.

You may end your turn only when:

1. **It's finished.** It passes the [first look test](references/side-views.md#the-first-look-test) and the other delivery checks. The final message shows the 360° video first, then the [complete set](references/presentation.md).
2. **The user has to decide something** that this skill says to ask about, and you've finished everything that doesn't depend on it.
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

- **With side and back pictures:** The side and back pictures are a guide for one solid model. They show what shape it has from the side and behind. They aren't frames to switch between. Build one shape with one paint that stays the same from every angle, so the 360° turn is smooth all the way around. Never swap or blend shapes or paintings by viewing angle. Open the matching picture before building each side and overlay the render on it. Better than before isn't done. The [smooth turn check](references/side-views.md#the-smooth-turn-check) and the [check on all eight views](references/side-views.md#the-check-on-all-eight-views) have to pass, and the smooth turn wins over a higher number. A comparison of the model with itself, or only the front, never counts. Small differences needed to keep one solid body are fine. If a picture has a real fault, such as impossible anatomy, flag it and ask the user first.
- **With only the front:** continue with the normal workflow and design the sides yourself.

Both ways end each side with the proportion double check in that guide. Don't ask again if they were supplied or the user already answered.

## Mandatory at every step

**Geometry comes before paint.** On a new build, trace the artwork, sculpt and verify every visible front part in gray, lock the front, then finish and inspect the whole gray turn. Only then paint. Follow the [front check](references/turnaround.md#lock-the-front-before-depth-work) on every build, likeness revision and resume. On an existing model, first capture the approved model with and without paint. This preserves evidence of its starting state. It does not clear the underlying sculpt. Missing evidence or a failed part blocks advancement.

**Protect the approved version on every revision.** Before editing, follow the [revision checks](references/review.md#revision-checks). Lock everything outside the requested change, including the original front and existing performances unless the user asks to change them. Compare the actual rendered result with the approved version at matched angles and times. Unexplained differences or missing checks block delivery.

**Before each workflow step, subtask and correction**, reopen this SKILL.md, [the stage checks](references/turnaround.md#checks-at-every-step) and the linked guides for that work. Do this again after a resume, context reset or handoff. Identify the current revision, the last verified step and what must be visible to pass this one. A prior read or summary cannot clear a step.

**After each step**, reread its criteria and inspect the actual evidence from this revision. Record separate findings for left profile, right profile, back and hair contact. A front overlay, even at 100%, cannot clear any of these. Stop advancement on missing evidence or a failed check. Repair the cause, render again and repeat until the step passes. Recheck any earlier or downstream result affected by the edit. If one part is blocked, keep its step open and work on the others.

## Mandatory before showing any model

Use [height bands](references/overlay.md#locate-a-silhouette-error-by-height) to diagnose contour errors. Check [painted depth](references/model.md#local-depth-without-changing-the-painting) before adding shading and [compare the export inventory](references/review.md#compare-the-export-against-an-inventory) after reimport.

**Keep revising until the likeness passes.** For character builds and likeness revisions, set a completion goal before modeling. Require at least **99.5% silhouette intersection over union (IoU) on the front and every other exact target**. Side and back pictures are guides with [lower numbers](references/side-views.md#the-check-on-all-eight-views). Also require verified visual likeness, a smooth full turn and required motion checks. When the host supports a persistent task goal, use it within the authorized scope. Otherwise maintain a project-local progress record and resume it on continuation. Follow [the refinement loop](references/overlay.md#refinement-loop) after every failure. A low score, stalled approach, elapsed effort or iteration count never completes the task. Keep working while a useful authorized correction remains. Respect user stops and genuine blockers. Never claim a percentage for overall likeness.

**Inspect the source before any modeling, including the first blockout or revision.** Use the [ear and neck checks](references/model.md#ear-and-neck-checks). If ear placement or neck proportions look questionable after accounting for pose, ask the user whether to match the image exactly or correct the specific feature. Wait for their choice before building or editing the model. Only ask about flagged features and respect any decision already given. If neither is flagged, proceed without asking. Record the choice and verify it at blockout and after export.

**Check [paint and outline continuity](references/review.md#paint-and-outline-continuity) across visible joins.** Inspect both lit and shadow sides at close range and game size, including moving wrists. Preserve intentional material changes.

**Review hand shape and nails together.** Make a [four-view proportion sheet](references/hands.md#four-view-proportion-sheet) for each hand at blockout and after export. Check [finger taper and webbing](references/hands.md#finger-taper-and-webbing) with final outlines enabled. Reject cylindrical fingers, dark seams across knuckles and undersized nail beds. Match fullness to the individual’s build, palm, wrist and reference. If the user requests slimmer fingers, preserve joint lengths and refit each nail to the revised pad.

**Check every exposed fingernail.** Follow the [nail guide](references/nails.md) from blockout through export. Fit each plate to its own fingertip. Check profiles, surface attachment and nail contact during motion before delivery.

**Preserve thumb and finger size.** Never shorten, shrink or bury a thumb or finger to solve a pose, silhouette or collision. Establish human proportions for each digit on both hands. Verify physical length, thickness and visible reach in both profiles and through the turn after posing, skinning and export. A correct bone length alone cannot pass this check.

**Natural hands are mandatory from the first blockout.** Read [natural hands](references/hands.md) before implementation. Research real standing hands and Blender rigging, then resolve the empty-handed pose, palm volume, thumb opposition and individual finger bends before detailing. Preserve approved grips separately. Withhold completion until both hands pass a continuous 360° review close up and at full-body game scale, including movement and contact checks.

Keep every work in progress private. Before presenting a new or revised character, **superimpose the actual 3D render on the approved original, and on every side and back picture, at 50% opacity** using the [overlay procedure](references/overlay.md). Match camera, pose, scale and floor. Do this at blockout, during refinement and on the exact delivery revision after export. For an existing model, start with the current render. Inspect the composite and difference image yourself at full resolution and game size. Side-by-side viewing alone is insufficient.

**Withhold all visuals and model links until the character matches the supplied views apart from user-approved, verified anatomy corrections.** This includes previews, comparisons, overlays, turntables, animations, opening a viewer for the user and sharing draft files. Even 100% silhouette overlap can hide different eyes, hands, colors or ink. If any unintended likeness discrepancy remains, correct it and repeat the comparison privately. Check the result in rotation and motion for regressions.

**The full 360° inspection is mandatory and independent of front likeness.** Follow [turnaround inspection](references/turnaround.md) from blockout through final export. Give both profiles, the back and every angle between them the same depth, detail and finish as the front. Check the crown and underside in addition to the horizontal turn. Inspect both hands digit by digit, hair against the dressed shoulders and back, and the entire continuous rotation including the loop seam. Withhold the complete presentation if any angle fails or remains unchecked.

If evidence is missing, the overlay is unverified or an unexplained mismatch remains, keep working where possible. Don't end your turn over it unless you truly can't continue. Never present a provisional model as a way to request approval. Record the exact revision, reference views, checks and outcome privately before showing the result.

## Mandatory presentation format

**Always end with the 360° video.** The final message shows it first, playing in the chat, then all the other views. A file left in a folder doesn't count, and the character isn't finished until the user can watch it turn.

Every finished character presentation, including revisions, must follow the [seven-part presentation checklist](references/presentation.md). Prepare six PNGs and two MP4s privately. Show them together in order only after all checks pass. Include the original-left comparison and separate 50% overlay, eight relaxed views, expression and hand close-ups, three full-body poses, a scale lineup, one 360-degree turn and a signature performance. Each video runs 8 seconds at 60 fps. Use the character's own name, props, actions and project scale references.

## Workflow

Start at the stage the user needs. For a review, diagnose before editing. For a full build, follow the sequence below. Keep approved files intact and give each experiment a new revision. Follow local art direction, delivery requirements and the latest approved corrections. Store measurements and tuning in that character's notes. Never transfer one cast member's dimensions or timings by default.

1. **Establish the evidence.** Choose the way for the [side and back views](references/side-views.md). Read [modeling and paint](references/model.md). Identify the approved original for identity, lineup for relative size, footage for mechanics, approved take for timing and deployment camera for readability. Record conflicts, unseen areas and inferred choices. Use existing rigs or a simple proxy to test movement when helpful. Keep proxy shapes out of the design.
2. **Build the front in gray first.** Trace the physical parts and openings in the original drawing before modeling. Use the [part-by-part comparison](references/overlay.md#compare-each-physical-part) throughout. Match the camera and pose. Sculpt the front with plain gray material and real volume. Keep the artwork off the mesh, including the face. Compare at 50% opacity in the image editor and at full size with the overlay hidden. Resolve internal contours, attachment, thickness and folds as well as the silhouette. Record the front heights of the eyes, nose, mouth and chin. Scale the other references to this front. For existing work check the approved model before touching a side and report any existing front mismatch.

   **Match the image early.** Before detailing limbs, measure both sides, build the major volumes and reproduce the painted pose. Run the [overlay procedure](references/overlay.md) at blockout. Correct camera and stance before anatomy. Overlay available side and back pictures to diagnose volume at blockout. Preserve the front while doing so. Reserve an in-between angle or action for independent review.
   **Required before step 3.** Save the [front comparison and geometry check](references/turnaround.md#lock-the-front-before-depth-work). Resolve any missing sculpted forms first. Keep the approved front fixed through the rest of the build.

3. **Finish the gray model, then paint.** Use the profiles and back together to estimate how the locked front continues in depth. Finish the sculpt, deformation topology, hair, hands, clothing and attachments without artwork on the mesh. Repeat the front comparison after every adjustment. Check the intervening angles and do the [proportion double check](references/side-views.md#proportion-double-check). Pass the [complete gray turn](references/turnaround.md#before-the-first-paint) before applying any character paint or ink.

   **Paint the verified surfaces.** Apply color and surface detail to the same geometry. Repeat the front overlay region by region and inspect the painted turn. If removing the paint changes the apparent count, placement or shape of a physical feature, reopen that feature in gray and repeat both checks.
4. **Prove the rig.** Use [rig and acting](references/rig.md) to test both sides, a look and nod, reach and recovery. Then use [travel and interaction](references/action.md) for a start, turn, stop and weighted pickup, or the relevant requested shot. Block with loose parts quiet. Work in seconds, on a fixed camera.
5. **Restore secondary motion.** Read [hair, fur and attachments](references/hair.md). Establish support at rest, then add follow-through group by group. Compare against the same body take.
6. **Verify delivery.** Follow [export and review](references/review.md). Require the revision comparison, including the surface check for supported GLBs or an equivalent comparison for other formats. Repeat the locked overlay on the final render and inspect the reserved view. Watch the performance in context. Report what you viewed, what was measured, what still differs and what could not be tested. If the engine or reference is missing, complete the available checks and keep the result private until verification is possible.
7. **Present the complete set.** Verify the [filenames, shots and playback](references/presentation.md) against the final revision. Withhold partial or unverified sets and keep working until the set is complete.

For a correction, reproduce the first bad frame, identify which layer introduced it, change one cause and rerun its test and neighboring poses. Preserve the user's preferred parts of the performance. Use the [study index](references/studies.md) when choosing movement references. All paths here are relative to this skill.
