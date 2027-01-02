---
name: painted-character-3d
description: Build, refine, rig or animate a 3D character from generated concept art, a drawing or a painted reference. Build the unpainted head first, then the body. Require traced front overlays, gray motion tests and a three-panel review before surface painting. Use for gray anatomy, mesh separation, removable clothing, detachable equipment, facial rigs, Blender likeness overlays, stylized shading, organic hair, shoulder and gaze motion, gait, fingernail modeling, hand proportions, grasping, contact fixes and Godot playback review.
---

# Painted character in 3D

## The goal: one real 3D person

**Build one coherent character that holds up from every angle.** Keep the design, anatomy, proportions and attachments consistent throughout the turn.

**The character has to look like the pictures all the way around. That's different from matching each picture.** The pictures show the look: this nose, this hair, these clothes, this way of painting. Give the whole model that look, also at every angle that has no picture. Don't treat the pictures as separate images to hit one after another.

## Keep examples generic

Keep production artwork, character and project names, private paths, asset files, rig reports and screenshots in the project. Use only original, generic examples in the reusable skill. Check the final file list, diagrams, metadata, archive contents and Git diff before sharing an update.

## Before building any part

**Model each physical form in gray first.** If hiding the art and paint removes a buckle, fold, nail bed, eyelid or other structural form, the part is incomplete. Use real openings, thickness and attachments. Continuous surfaces can share topology. Give independent motion its own control. Reserve pigment, printed motifs and surface color for paint.

**Decide what is separate before editing.** Read [the full-body part map](references/parts.md) and start the [part record](references/parts-checks.md#part-record). For every applicable region identify the actual geometry, control, support, what stays still, what can come off and what must appear underneath. Include both sides. On a revision limit changes to the requested scope and test its dependencies. Reopen the relevant rows during construction, at both gray reviews and after export.

- Keep organic skin continuous across moving joints. Sculpt each form and give it the controls it needs. Count actual surfaces and behaviors independently from Blender objects.
- For playable or changeable characters keep a complete poseable body underneath the clothes in the editable source, including hands and feet. Each wearable or removable item needs an independent assembly. Keep the mount, the object and its moving mechanisms distinct where their actions differ.
- Test one control at a time, then combinations. Hide and restore each layer. For anything detachable, prove release, independent movement and reattachment. Verify the actual target. A list of names, separate colors or a successful posed render alone cannot pass these checks.

Start here on a new build, a revision or a single part. Use the approved design for anatomy, proportions, grooming and movement. Apply human examples only to corresponding features. For a creature, mechanical character or stylized design, preserve intentional differences and use the actual joints, surfaces and supports. Never add a feature just to satisfy an example.

1. **Plan before editing.** Read the applicable guides below. Identify the fixed landmarks, shape, thickness, layer order, attachment, movement and room each neighbor needs. Count repeated pieces separately. For each fold or opening, decide which side rises, which recedes and what shows behind it. Check the reference at full size. Research any unfamiliar construction before committing.
2. **Build from the support out.** Place the supporting form and pivot first. Reserve space for the layers and their motion. Block the adjacent parts together in gray. Try the tightest bend or contact while the shapes are cheap to change. Fit the actual parts before adding seams, texture or fine strands.
3. **Advance only with evidence.** Check the assembled result at rest, through the movement and on return. Keep the previous verified version. Carry unresolved choices forward explicitly and keep dependent work on hold. Reopen the relevant row before changing a neighboring part.

| Starting work on | Construction order |
|---|---|
| [Parts and attachments](references/parts.md) | Map the body, layers, controls, sockets and state changes. Inspect existing geometry. Test the relevant [part checks](references/parts-checks.md) in gray and in the target. |
| [Gray form](references/turnaround.md#checks-at-every-step) | Set scale, camera, floor and pose. Map outer and inner shapes on the approved front. Block large masses, then openings, thickness and connections. Hide the art and check volume from halfway angles. Finish the gray head before the body. |
| [Face and ears](references/model.md#ear-and-neck-checks) | Separate bare skull depth from hair first. Place sockets, eyes and jaw before lids and lips. Allow for the mouth interior. [Shape the mouth and chin](references/face-profile.md#build-the-mouth-chin-and-jaw-in-profile) over the jaw before adding creases. Fit the ear root, angle and projection independently. Recheck visible ear thickness from the front with each profile adjustment. |
| [Hair, brows, facial hair or fur](references/hair.md#plan-growth-and-flow) | Mark growth regions and partings. Lay sparse guides from anchored roots to tips. Plan support, clearance and movement before adding thickness, clumps and individual hairs. |
| [Body and joints](references/rig.md#test-motion-in-gray) | Locate the real pivot beneath each layer. Plan bend loops and weights. Keep continuous skin across articulated joints. Fit independent controls for parts that actually move separately. |
| [Hands](references/hands.md#before-implementation) and [nails](references/nails.md#fit-each-plate-in-blender) | Measure each hand. Build the palm, thumb base, finger arcs, webs and pads. Seat each plate in its bed. Allow space for a grip and the nail edge before closing the fingers. |
| [Footwear](references/model.md#foot-and-shoe-contact) | Establish floor, ankle, heel and ball. Seat the foot on the footbed with room for the arch. Build the sole, heel support and tread, then fit the upper and closure around the foot. Check both profiles, underside and toe roll before detailing. |
| [Clothing, attachments and props](references/review.md#plan-contact-before-modeling) | Establish what passes over, under or through a real opening. Route each connection from end to end. Reserve space for hems, seams, fasteners and moving neighbors before forming outer layers. |
| [Paint](references/model.md#material-color-checks) | After gray approval, sample corresponding materials under consistent color management. Separate local color, highlights and shadow. Carry each material across the same surface through the turn. |
| [Animation](references/action.md) and [export](references/review.md#from-blender-to-godot) | Define support, timing, contacts and joint limits from reference. Prove the main poses with the fitted rig before secondary motion. Record the export inventory and test the actual playback target. |

## Front lock and depth guides

**Only the approved front is a tracing and overlay target. Never overlay, trace, register, project, warp or fit a profile or three-quarter drawing to the model.** This applies to the head, every body region, attachments and paint. Keep side, oblique and rear guides beside the turn. Never optimize their outline overlap, pixel differences, landmark distances or a per-angle score. Do not align a guide by changing the pose, camera, scale, floor or height.

1. Review the approved front beside a fresh render first. Then use the registered front overlay and inspect the individual forms. Save the approved front camera, pose, floor, height, outline, visible inner edges, openings, overlap order and landmarks.
2. Read the remaining views by eye for volume and construction. Separate skull depth from the nose, hair and accessories. Compare the chest, abdomen, pelvis, seat and clothing thickness in relation to the locked proportions. Use sections **of the model** to inspect depth. Treat differences in perspective and pose as uncertainty. Never chase the guide's contour.
3. Shape the shared mesh in depth. Check both profiles, halfway angles, the back and the continuous turn. The back is also a visual guide. Never overlay or trace it. A change to the rear can move the visible sides, front gaps and hem. Inspect all three after every change.
4. After every change, render again from the saved front camera. Compare beside the locked front, then overlay the fronts and check internal contours and contacts. Revert any unintended drift before continuing. Record the volume issue, what changed, what stayed fixed and any uncertainty. A conflict in the drawings is never a reason to deform the model by angle.

**Check real construction where the front leaves depth open.** Read the profile of the forehead and jaw together. Check how each ear attaches and turns back, how the hair flows over the skull and gathers at the nape, and how each layer of cloth wraps around the shoulders. Follow each visible fold or edge into the next view. Look for doubled rims, lost thickness, flattened forms and oversized masses. Keep the design’s asymmetry. Where a guide conflicts with the approved front, use anatomy and construction to resolve hidden volume. If a fix would visibly change the approved front, keep that version separate and show the tradeoff.

### Same person, natural balance

**The front has to stay the same person: the same face, nose, eyes, body and clothes. It doesn't have to keep the painting's mistakes.** A painting isn't perfect. Once the front is close, look at all views together and find the balance where the character looks as much as possible like the painting and as much as possible like a real human.

1. **Check the angle of the front painting first.** Many "front" paintings are turned a little. Then one ear, one side of the hair or one shoulder shows more than in a straight view. Your straight model can't and shouldn't match that outline exactly. Compare heights there, and expect the widths to differ.
2. **Look for too much or too little.** Hair that is far wider in front than in the back picture, hair that is fuller on one side, an ear at the wrong height. Copying it makes the sides and back worse, because everything wide in front also shows from behind.
3. **Choose the amount in between** that works from the front, the sides and the back. Adjust depth within the approved appearance. Apply the [conflict procedure](#when-two-rules-pull-in-different-directions) before changing a locked feature. Face, expression, clothes and design stay. Larger changes follow the corrections below.
4. **Tell the user before you change it.** As soon as the pictures disagree, say so in plain words and give the reason. For example: "The front painting has a lot more hair than the generated back picture. If I copy both, the hair looks doubled from behind. I'm making it something in between, so it falls naturally from every side." Do this when you first compare the pictures, before building. Never let the user discover it in the result, and never explain a mismatch afterwards with "the front shows it".
5. Show the front before and after next to the painting, and say what you changed and why. Never call it fixed while the side-by-side still shows a clear difference.

### When two rules pull in different directions

Use this decision process for every guide, including conflicts absent from the examples. A rule about likeness protects identity. A rule about volume or movement protects a single working model. Diagnose camera, pose, scale and construction first. A modeling error needs a correction, not an exception.

**Before a consequential change**, explain the competing requirements, what each protects, the likely failure if applied literally, the smallest workable compromise and what the user will see. State what stays fixed and how the result will be verified. Give this explanation before editing the affected part, even on a trial copy. Never silently relax a check.

- Follow the latest explicit user choice within its scope. Carry forward existing authorizations without asking again.
- When the design and locked landmarks stay intact, make the smallest reversible adjustment within scope. Use a copy. Continue unrelated work when a decision is pending.
- If the choice changes approved identity, intentional stylization, anatomy, an agreed contact or a delivery requirement, ask one focused question first unless already authorized. When uncertain whether the difference is deliberate, preserve it pending that decision.
- Compare against the saved baseline in gray, through the turn and in affected poses. Revert regressions. Log the reason, authorization, observed tradeoff and remaining differences. Keep numerical results unchanged. An exception applies only to the agreed area and cannot clear a separate failure.

| One rule says | The other says | What to do |
| --- | --- | --- |
| Meet the 99.5% front target | Preserve coherent volume | Keep the measured result. If matching the source would require a physical error, use the [source error review](references/overlay.md#source-error-review). Only an authorized, documented exception can release a below-target front. |
| Lock the front | Improve the turn | Change depth first. If a visible front change is essential, apply the decision process above. A side drawing alone cannot unlock the front. |
| Make it look like the side and back pictures | Never trace or fit them | Aim for the same look by eye. The heights and the person come from the front. |
| Don't use distances from the side pictures | Compare the hair's width, check where the nose tip sits | Measuring may find what's wrong. It can't pull the model into the picture's outline or become a score. |
| The front wins every conflict | The anatomy must support the intended movement | The front decides who it is and how high things sit. The body decides what nobody could see in the front. If the front itself is impossible, follow the corrections below. |
| Preserve the approved design | Resolve questionable anatomy | Fit depth within the approved silhouette. Ask about a suspected source error before changing the intended ear, neck or other landmark unless already authorized. |
| Keep working until every difference is gone | Good enough for how it will be seen | Fix everything a person notices at the size it will be used. When the user says a detail is good enough, write it down and stop working on it. |

**Explain it before you do it,** in two or three plain sentences:

1. What disagrees: "The front painting has much more hair than the back picture."
2. What goes wrong if both are followed: "If I copy both, it looks doubled from behind."
3. What you're doing and what changes: "I'm making it something in between. The hair in front gets a little slimmer. The face stays the same."

Use the same process for every conflict. A requested preview can be shown as work in progress. Reserve final delivery and numerical pass claims for verified results.

### Authorized anatomy corrections

Preserve the locked front by default. A drawing can contain an anatomical error, an unintended viewing angle or incompatible contact points. Check the camera and pose first. If the source is wrong and a correction makes the same model more believable through the turn, follow the [source error review](references/overlay.md#source-error-review). Apply a user-authorized correction within its stated scope. If the difference could be intentional stylization and the choice is unresolved, ask before changing that feature. Never treat a conflicting guide alone as permission.

Save the original, mark the affected region and describe the intended change. Adjust the shared geometry using anatomy and the neighboring forms. Check [ear attachment and projection](references/model.md#place-each-ear-on-the-skull) when relevant. Keep unrelated features fixed. Show the original and revised fronts side by side, check the front overlay and inspect both profiles, rear and intermediate angles without overlays. Report the intended differences separately from accidental drift, including any change in occlusion. Revert unrelated changes. Retain the original whole-front measurement and record the corrected target once accepted. Never erase a mismatch by masking the score or moving the camera.

Use each view for the information it supplies.

- **The front** gives the face, the front of the clothes and the overall size. Match it exactly, except where the [views need balancing](#same-person-natural-balance).
- **The two 90 degree sides** give the profile, the depth of the body and the sides of the hair and clothes.
- **The back** gives the back of the hair, head, clothes and body.
- **Halfway views** reveal depth, thickness and attachment errors hidden from the front. Inspect the same geometry at these angles. Reserve an additional oblique for an independent check.

Where two pictures meet, make them run on as one thing. A wave of hair, a fold or a stripe that starts in the back continues into the side with the same size, direction, color and light, so nobody can see where one picture ends. Use one solid character throughout. If a reference conflicts with that, apply the decision process above.

## Don't stop until it's done

**A failed check blocks advancement.** Keep working within the requested scope. Set the requested deliverable as the goal, using the host’s goal feature if available. A review, research request or single repair does not authorize a full rebuild. After each round go straight on to the next: compare, fix the biggest difference, render, compare again. Show the required gray comparisons as each stage passes. Continue unless the user requested a pause or a decision is needed. Keep routine progress brief. Explain consequential tradeoffs before acting.

You may end your turn only when:

1. **It's finished.** It passes the [first look test](references/side-views.md#the-first-look-test) and the other delivery checks. The final message shows the 360° video first, then the [complete set](references/presentation.md).
2. **A requested checkpoint is complete** or the user needs to decide something and all independent work is finished. A gray review never certifies a finished character.
3. **You truly can't continue,** such as a missing file or program. Say in one or two sentences what's missing. Difficult, slow or "good progress so far" doesn't count.

If the session is cut off, save where you were and continue from there next time without asking.

## Keep the screen free

Never take over the user's screen while working on a model. Do all the work in the background. Only open a window when the user asks for one.

- Always run Blender in the background with `blender -b file.blend --python script.py`.
- On supported macOS setups, for every Godot render, test or video, use the bundled [background runner](scripts/run.sh). Keep [listener.py](scripts/listener.py) beside it. Set `SKILL_DIR` to the directory containing this SKILL.md, independent of the project. The helper uses the GPU on macOS and requires zsh, Python 3 and Godot at `/Applications/Godot.app`. Set the size as needed.

  ```sh
  SIZE=1200x1200 zsh "$SKILL_DIR/scripts/run.sh" --path "/path/to/project" res://Scene.tscn
  ```

- Have the scene or script save its own images or frames and quit when finished. Never use Godot’s `--headless` for pictures because it disables rendering. If the helper fails, keep the screen free and diagnose the failure without launching a visible window.
- On other platforms use a verified offscreen renderer that supports the required visuals. If unavailable, report the missing render check. Inspect saved images by reading the files directly. Do not open a viewer or bring an application to the foreground.

## Ask for the side and back views first

**When the user supplies only a front picture for a build or likeness revision, one of your first messages asks whether they also have the angle views: both sides at 90 degrees, the angles in between and the back.** Use an authorized generator or offer a prompt if wanted. With no additional pictures, continue from the approved front and label inferred depth. Read [side and back views](references/side-views.md), then follow one way:

- **With side and back pictures** follow [front lock and depth guides](#front-lock-and-depth-guides). Run the [eight-view visual review](references/side-views.md#the-check-on-all-eight-views) and [smooth turn check](references/side-views.md#the-smooth-turn-check). Investigate impossible anatomy before adopting it.
- **With only the front:** continue with the normal workflow and design the sides yourself.

Both ways end each side with the proportion double check in that guide. Don't ask again if they were supplied or the user already answered.

## Mandatory at every step

**Prevent interpenetration.** Follow the [contact plan](references/review.md#plan-contact-before-modeling) for every part that can meet another, including the environment. Apply it before building, while fitting and after changes to geometry, rigging, motion or export.

**Judge the shapes side by side first.** Run the [independent side-by-side review](references/overlay.md#side-by-side-shape-review) on the whole character and every region, before and after each revision. View two unobstructed images at one scale without blending them. For the approved front, follow the visual review with the registered overlay. Correct discrepancies across the authorized scope, including ones the user did not point out. Report unrelated issues without altering approved areas.

**Shape the whole profile.** Follow [eyes, nose, lips, chin and jaw](references/face-profile.md) after the front face is right and before any profile passes.

**Check every feature in both directions.** Follow the [two-way comparison](references/overlay.md#two-way-comparison). On the approved front, trace openings, curved returns and connectors as well as outer contours. Measure each repeated piece separately. Find both missing forms and invented ones. Sample points, grouped edges and overall scores cannot approve a feature. Keep it open until the entire visible shape and its attachment have been checked.

**Prove which way the surface bends.** At every gray pass, [verify relief and retest the assembly](references/overlay.md#verify-relief-and-retest-the-assembly). A ridge can match the outline of a hollow. Compare the actual depth across each feature and count its visible layers. A study, a status question or a list of remaining faults does not complete a revision. Keep correcting and testing the assembled model until the requested scope passes or a stop condition above applies.

**Build and test in gray before painting.** Follow the [required sequence](#workflow) and [stage checks](references/turnaround.md#checks-at-every-step). Start with the front of the head, finish the head around both sides and back, then build the body. Show the [three-panel comparison](references/overlay.md#three-panel-gray-review) for the verified gray head and again for the complete gray character. Any missing form, failed movement or missing evidence blocks painting. On a revision, preserve the [unchanged baseline](references/turnaround.md#lock-the-front-before-depth-work) first. Apply the same checks to the authorized scope, including affected connections. Resume from the last verified stage.

**Verify [shape, spacing and direction](references/overlay.md#verify-shape-spacing-and-direction) in gray for every feature.** On the approved front, trace how each form bends, tapers, overlaps and sits against its neighbors. Follow individual hair paths and skin folds, including the gaps between them. A correct position and outline can hide the wrong relief or flow. Require local comparisons before locking the front, after depth changes and after movement returns to neutral.

**Protect the approved version on every revision.** Before editing, follow the [revision checks](references/review.md#revision-checks). Lock everything outside the requested change, including the original front and existing performances unless the user asks to change them. Compare the actual rendered result with the approved version at matched angles and times. Unexplained differences or missing checks block delivery.

**Before each workflow step, subtask and correction**, reopen this SKILL.md, [the stage checks](references/turnaround.md#checks-at-every-step) and the linked guides for that work. Do this again after a resume, context reset or handoff. Identify the current revision, the last verified step and what must be visible to pass this one. A prior read or summary cannot clear a step.

**After each step**, reread its criteria and inspect the actual evidence from this revision. Record separate findings for left profile, right profile, back and hair contact. A front overlay, even at 100%, cannot clear any of these. Stop advancement on missing evidence or a failed check. Repair the cause, render again and repeat until the step passes. Recheck any earlier or downstream result affected by the edit. If one part is blocked, work only on independent checks within the current stage.

## Gray review and final delivery

**Show the verified gray comparison before advancing.** This is required even when no other previews were requested. Show only the checked stage and identify its scope. Apply the checks below to parts as they are built. Painted, export and final presentation requirements apply at their respective later stages.


Use [height bands](references/overlay.md#locate-a-silhouette-error-by-height) to diagnose contour errors. Check [painted depth](references/model.md#local-depth-without-changing-the-painting) before adding shading and [compare the export inventory](references/review.md#compare-the-export-against-an-inventory) after reimport.

**Keep revising until the likeness passes.** For character builds and likeness revisions, set a completion goal before modeling. The default is **99.5% silhouette intersection over union (IoU) on the approved front only**. Hair volume or a turned source can trigger a [conflict review](#when-two-rules-pull-in-different-directions). A [documented source error](references/overlay.md#source-error-review) can justify accepting a lower raw front score for that model. Keep the measured result and distinguish an accepted correction from a numerical pass. Use [visual checks of volume](references/side-views.md#the-check-on-all-eight-views) at other angles. Also require verified visual likeness, a smooth full turn and required motion checks. When the host supports a persistent task goal, use it within the authorized scope. Otherwise maintain a project-local progress record and resume it on continuation. Follow [the refinement loop](references/overlay.md#refinement-loop) after every failure. A low score, stalled approach, elapsed effort or iteration count never completes the task. Keep working while a useful authorized correction remains. Respect user stops and genuine blockers. Never claim a percentage for overall likeness.

**Inspect the source before any modeling, including the first blockout or revision.** Use the [ear and neck checks](references/model.md#ear-and-neck-checks). If ear placement or neck proportions look questionable after accounting for pose, ask the user whether to match the image exactly or correct the specific feature. Wait for their choice before building or editing the affected form and anything that depends on it. Continue independent work. Only ask about flagged features and respect any decision already given. If neither is flagged, proceed without asking. Record the choice and verify it at blockout and after export.

**Check [paint and outline continuity](references/review.md#paint-and-outline-continuity) across visible joins.** Inspect both lit and shadow sides at close range and game size, including moving wrists. Preserve intentional material changes.

**Review hand shape and nails together.** Make a [four-view proportion sheet](references/hands.md#four-view-proportion-sheet) for each hand at blockout and after export. Check [finger taper and webbing](references/hands.md#finger-taper-and-webbing) with final outlines enabled. Reject cylindrical fingers, dark seams across knuckles and undersized nail beds. Match fullness to the individual’s build, palm, wrist and reference. If the user requests slimmer fingers, preserve joint lengths and refit each nail to the revised pad.

**Check every exposed fingernail.** Follow the [nail guide](references/nails.md) from blockout through export. Fit each plate to its own fingertip. Check profiles, surface attachment and nail contact during motion before delivery.

**Preserve thumb and finger size.** Never shorten, shrink or bury a thumb or finger to solve a pose, silhouette or collision. Establish each digit’s proportions from the design and applicable anatomy on both sides. Verify physical length, thickness and visible reach in both profiles and through the turn after posing, skinning and export. A correct bone length alone cannot pass this check.

**Natural hands are mandatory from the first hand blockout.** Read [natural hands](references/hands.md) before implementation. Research real standing hands and Blender rigging, then resolve the empty-handed pose, palm volume, thumb opposition and individual finger bends before detailing. Preserve approved grips separately. Withhold completion until both hands pass a continuous 360° review close up and at full-body game scale, including movement and contact checks.

Keep drafts private. At each gray review and before final delivery, inspect the approved front and actual render side by side, then at 50% opacity using the [front overlay procedure](references/overlay.md). Match the front camera, pose, scale and floor. Inspect the registered head crop until the body exists, each region during refinement and the full exported front. Check the composite and difference image at full resolution and game size. Keep all profile and oblique comparisons unblended.

**Outside the required gray reviews, explicit preview requests and evidence needed for a user decision, keep unfinished visuals private.** Label any interim evidence with its limited scope. This includes previews, comparisons, overlays, turntables, animations, opening a viewer for the user and sharing draft files. Even 100% silhouette overlap can hide different eyes, hands, colors or ink. If any unintended likeness discrepancy remains, correct it and repeat the comparison privately. Check the result in rotation and motion for regressions.

**The full 360° inspection is mandatory and independent of front likeness.** Follow [turnaround inspection](references/turnaround.md) from blockout through final export. Give both profiles, the back and every angle between them the same depth, detail and finish as the front. Check the crown and underside in addition to the horizontal turn. Inspect both hands digit by digit, hair against the dressed shoulders and back, and the entire continuous rotation including the loop seam. Withhold the complete presentation if any angle fails or remains unchecked.

If evidence is missing, the overlay is unverified or an unexplained mismatch remains, keep working where possible. Don't end your turn over it unless you truly can't continue. Never present a failed check as a pass. Label requested diagnostics and design choices clearly. Record the exact revision, reference views, checks and outcome privately before showing the result.

## Mandatory presentation format

**For finished character delivery, lead with the 360° video.** Show it first in the final message, followed by the other views. Use the [video link fallback](references/presentation.md#the-final-message-must-show-the-set) when inline playback is unavailable. A file left in a folder doesn't count, and the character isn't finished until the user can watch it turn.

Every finished character presentation, including revisions, must follow the [seven-part presentation checklist](references/presentation.md). Prepare six core PNGs and two MP4s privately, plus a supplemental paired sheet when additional guide views exist. Show them together in order only after all checks pass. Include the original-left comparison and separate 50% overlay, eight relaxed views, expression and hand close-ups, three full-body poses, a scale lineup, one 360-degree turn and a signature performance. Each video runs 8 seconds at 60 fps. Use the character's own name, props, actions and project scale references.

## Workflow

Start at the stage the user needs. For a review, diagnose before editing. For a full build, follow the sequence below. Keep approved files intact and give each experiment a new revision. Follow local art direction, delivery requirements and the latest approved corrections. Store measurements and tuning in that character's notes. Never transfer one cast member's dimensions or timings by default.

1. **Establish the evidence.** Record the [parts and states](references/parts-checks.md#part-record) before shaping. Choose the way for the [side and back views](references/side-views.md). Read [modeling and paint](references/model.md). Identify the approved original for identity, lineup for relative size, footage for mechanics, approved take for timing and deployment camera for readability. Record conflicts, unseen areas and inferred choices. Use existing rigs or a simple proxy to test movement when helpful. Keep proxy shapes out of the design.
2. **Build the gray head first.** Verify [face and scalp construction](references/parts.md#face-and-scalp). Test actual eye and jaw pivots independently of expression shapes. Set the full drawing scale, camera, pose and floor once. Measure body landmarks now, but leave body construction until the head passes. Plan movement and [all contact pairs](references/review.md#plan-contact-before-modeling) before each volume. Fit provisional controls as it is built.
   - **Front.** Start with the skull and jaw. [Plan hair growth and flow](references/hair.md#plan-growth-and-flow) before building large hair masses. Put the front painting over the gray model at 50% opacity. [Trace and fit every element](references/overlay.md#fit-the-mesh-to-the-tracing), including the shapes inside the face. Give each physical element its own volume and thickness. Hide the overlay, compare the traces beside the original and use painted light, shadow and side references to set depth. Inspect halfway views and [lock the gray front](references/turnaround.md#lock-the-front-before-depth-work).
   - **Sides and back.** Complete the same head around the fixed front. Check profiles, rear, obliques and continuous rotation. [Test movement in gray](references/rig.md#test-motion-in-gray), including eye aim, blinks and mouth opening. Run the [facial performance test](references/rig.md#facial-performance-test) with individual and combined expressions. Save the action and gray renders. Return to neutral and show the [three-panel head review](references/overlay.md#three-panel-gray-review) before starting the body.
3. **Build the gray body, then paint last.**
   - **Body.** Check [torso and limbs](references/parts.md#torso-and-limbs) without clothing, then [clothing and equipment](references/parts.md#clothing-and-equipment) layer by layer. Measure both sides. Build the large anatomical volumes first, fit joints beneath clothing and test bends. Repeat the traced front, hidden-overlay depth check and front lock for the body, then finish the sides and back. Fit hands, clothing, folds and attachments. Retest the head with neck, shoulders and costume connected. Run the [proportion double check](references/side-views.md#proportion-double-check).
   - **Fit footwear in gray.** Follow [foot and shoe contact](references/model.md#foot-and-shoe-contact). Check the heel and both sides of the ball against the inner footbed, then the outsole against the floor. Record gaps and penetration separately. Repeat in motion.
   - **Before paint.** Close every applicable source row with [isolation and motion evidence](references/parts-checks.md#gray-checks). Pass the [complete gray turn](references/turnaround.md#before-the-first-paint), [every joint test](references/rig.md#test-motion-in-gray) and restored front. Replay the saved facial action on the assembled gray character. Show the [three-panel review](references/overlay.md#three-panel-gray-review) of the complete gray model with a face close-up. Honor any requested approval stop.
   - **Sample before painting.** Use [material color checks](references/model.md#material-color-checks) on the original and the rendered result. Compare each material’s shadows, midtones and highlights in matching regions. Isolate unexplained marks by hiding the relevant part, then disabling paint.
   - **Paint the verified surfaces.** Only now apply color, surface detail and ink to that same geometry. [Compare gray and painted expressions](references/rig.md#facial-performance-test) side by side using the same action, frames and cameras. Repeat the front overlay region by region and inspect the painted turn. If a physical feature depends on paint for its shape, repair the geometry and repeat the affected gray checks before resuming paint.
4. **Recheck the production rig after surfacing.** Use [rig and acting](references/rig.md) to test both sides, a look and nod, reach and recovery. Then use [travel and interaction](references/action.md) for a start, turn, stop and weighted pickup, or the relevant requested shot. Block with loose parts quiet. Work in seconds, on a fixed camera.
5. **Restore secondary motion.** Read [hair, fur and attachments](references/hair.md). Establish support at rest, then add follow-through group by group. Compare against the same body take.
6. **Verify delivery.** Reopen the part record on a fresh import, repeat the tests and check [release and return](references/parts-checks.md#release-and-return) in the actual target. Follow [export and review](references/review.md). Require the revision comparison, including the surface check for supported GLBs or an equivalent comparison for other formats. Repeat the locked overlay on the final render and inspect the reserved view. Watch the performance in context. Report what you viewed, what was measured, what still differs and what could not be tested. If the engine or reference is missing, complete the available checks and keep the result private until verification is possible.
7. **Present the complete set.** Verify the [filenames, shots and playback](references/presentation.md) against the final revision. Withhold partial or unverified sets and keep working until the set is complete.

For a correction, reproduce the first bad frame, identify which layer introduced it, change one cause and rerun its test and neighboring poses. Preserve the user's preferred parts of the performance. Use the [study index](references/studies.md) when choosing movement references. All paths here are relative to this skill.
