# Natural hands from blockout to playback

Use this checklist for every character from the first build and on revisions. Apply the human mechanics below to humanlike hands. For gloves, mechanical grippers, paws or a different digit count, preserve the approved design and use the corresponding joints, limits and contact surfaces. Check every hand independently.

Apply the [fingernail workflow](nails.md) before fingertip detailing and repeat its checks after rigging. Include separate nail meshes in motion and contact tests.

## Before implementation

For [gloves or removable hand equipment](parts.md#clothing-and-equipment), verify the actual hand underneath, the worn state and any requested partial pull, removal and return on each side.

Study real standing people from the front and side in relaxed poses and consult Blender hand-rigging references before modeling or changing the rig. Record the sources, viewing angles and observations. Use footage of the actual action for timing. Compare palm orientation, thumb direction, wrist line and finger curvature separately. If research is unavailable, record the missing evidence and keep the check open.

- Compare a real standing photo or clip with the [standing posture illustration](https://www.dst.defence.gov.au/sites/default/files/publications/documents/DST-Group-TR-3564_0.pdf#page=141). Use the illustration for orientation. Scan poses often straighten the digits deliberately.
- Study [hand shape and thumb structure](https://www.proko.com/course-lesson/how-to-draw-expressive-hands) and the [resting finger cascade](https://accessmedicine.mhmedical.com/content.aspx?bookid=506&sectionid=42584966). Look for changes from index to little finger.
- Consult the Blender [Rigify bone positioning guide](https://docs.blender.org/manual/en/latest/addons/rigify/bone_positioning.html) on finger joints, bend axes, thumb roll and palm placement. Check the actual rig's conventions before keying.

Save the approved model, rig, paint, animations and contacts. Capture a matched baseline for revisions. Separate the skeleton bind pose, the painted pose, the relaxed standing pose and each task grip. If the painting only shows a held prop, keep that pose for the overlay and build a separate empty-handed rest. Never claim that a prop-free pose directly matches art showing a grip.

## Blockout and rest

1. Mark both elbows, wrist creases, palm centers, knuckle arcs, thumb bases, finger joints and tips. Use the character's own left and right. Check forearm length, palm width and wrist alignment before sculpting detail.
2. With shoulders settled and elbows soft, face the palms mostly toward the outer thighs. Point the thumbs predominantly forward with a small inward angle. A broad hand back facing the front camera with a thumb pointing across the torso indicates excessive rotation. The front should show a narrower hand and the side should reveal more of its back. Check against body axes, independent of camera yaw.
3. Follow the forearm into the wrist and palm in two planes. Allow a gentle deviation without a kink. Share axial rotation through the forearm. Keep the cuff continuous and leave room around the thigh, belt and clothing.
4. Shape a transverse arch across the palm, with a shallow cup, raised pads and a distinct mobile thumb base and web. Preserve the volume from the edge view. Give each digit its own length, thickness, joint spacing and natural gaps. Stagger knuckle heights and fingertip endpoints.
5. Establish a relaxed cascade. Start with a softer bend in the index and increase the curl toward the little finger. Vary the middle and tip joints individually. Avoid straight parallel fingers, cloned bends, rigid spacing and a splayed fan. Check the silhouette during a rough turn before finishing the skin.

## Four-view proportion sheet

At blockout and after export, capture each hand separately in a comfortably open measurement pose. Lock the pose and orthographic scale. Orbit around the wrist-to-middle-knuckle axis. Align the wrist center and baseline across all four panels, fingertips up. Label the character’s left or right. Never stretch a panel, mirror one profile to create the other or count a cuff as palm length.

| Panel order | Compare |
| --- | --- |
| 1. Back | Wrist width, palm breadth across the knuckles, staggered joint heights, finger taper and nail coverage |
| 2. Thumb side | Thumb base depth, opposition, visible tip reach relative to the index knuckle and wrist alignment |
| 3. Little finger side | Palm thickness and cup, outer edge, little finger offset, overlapping fingertips and pad depth |
| 4. Palm | Thumb mound, web depths, pad volume, gaps and the arc across the finger bases |

Carry guides for the wrist, middle knuckle and fingertip heights across the sheet. For revisions, compare each panel beside its baseline and overlay only the approved front. Verify any apparent shortening against the 3D joint chain and adjacent angles. Use the character’s actual hand references for proportions. Mechanical hands can illustrate the camera setup. Their pivots, shell gaps and cuff dimensions apply only to the corresponding design.

Restore the relaxed pose and repeat the turn and contact checks. Keep the open measurement pose separate from idle animation.

## Mandatory digit measurements

1. Before detailing, compare each hand with real hands of similar build in an open pose and a relaxed pose. Use matched front, side and oblique views at the same scale. Record palm length and width, each digit’s joint positions, segment lengths, pad thickness and tip shape. Compare each finger with its neighbors and palm. Check the thumb’s distinct base, web, two phalanges and tip reach relative to the index knuckle. Preserve individual variation and approved mechanical designs. Avoid universal ratios.
2. Save a baseline on each side. Measure along the joints from base to tip in 3D and separately measure the visible reach from the web to the tip in matched renders. Check nail and pad volume. A projected distance can change with curl and perspective. Never use a single foreshortened drawing to set physical length. Flag conflicts with approved human anatomy before changing proportions.
3. Never reduce thumb or finger length, girth or scale to clear a prop, hide clipping or simplify a silhouette. Keep pose scales at unity. If a digit looks stubby, inspect base placement, opposition, curl, camera angle, overlapping geometry and skin weights. Resolve the cause without stretching the digit or moving the joint outside its anatomical socket. Check the palm web for gaps and pinching.
4. Repeat measurements after rigging and in the exported viewer. Compare previous and revised hands close up in both true profiles, adjacent angles and the full turn at game scale. Check rest, walking, grasp and release. Inspect the deformed surface even when every bone retains its length. Block delivery if any digit looks truncated, undersized or collapsed, or if any unexplained dimension change remains.

## Finger taper and webbing

- Match finger fullness to this character’s build. Compare both hands with the approved palm, wrist, forearm and age-appropriate hand references. Where supported, give fuller hands deeper pads, softer knuckle relief and broader roots. On leaner hands, retain the pads while showing more joint definition. Body weight alone cannot determine finger width. Never scale all digits together or shorten them to suggest fullness. Check thumb bulk and reach independently, then refit each nail to its own pad.

- Inspect the approved hand and a real hand of similar build from both surfaces and edge-on. Mark knuckles, the skin between fingers, widest pads and nail roots. Follow the staggered knuckle arc. The skin continues beyond the joints, particularly on the palm side. Shape rounded valleys at different depths. Check the slope from thumb mound to index finger. See [Anatomy for Sculptors on the hand](https://anatomy4sculptors.com/blog/hand-anatomy-for-artists/) and [Proko on hand structure](https://www.proko.com/course-lesson/how-to-draw-hand-bones-anatomy-for-artists/).
- Compare cross-sections at the base, between joints, over joints and at the pad. Vary the width and depth independently. Preserve slight joint fullness, a flatter nail side and rounded pads. Avoid uniform tubes, repeated constrictions and a single scale factor for all fingers. For a requested change in build, move the skin around the existing joint centers. Keep reach, thumb opposition and length intact.
- Connect finger loops into a continuous palm where practical. Inspect [the Blender finger connection demonstration at 8m46s](https://www.youtube.com/watch?v=Bg5hzFZALQk&t=526s) and [Blender Secrets on hand topology](https://www.youtube.com/watch?v=2knh1quR_OE). Preserve bend loops and isolate adjacent digits. If rebuilding an existing surface, work on a copy, transfer weights and inspect web folds in gray motion tests. Transfer paint only after the [gray checks](turnaround.md#before-the-first-paint) pass. Remeshing can fuse fingers, lose UVs and distort weights.
- Compare clay, paint and final ink at matched scale. A separate outline on each closed finger mesh can draw a false line across the base. Fix the join first, then tune contour thickness and use soft painted planes at knuckles. Retain real gaps and the outer silhouette. Check isolated hands alongside the normal full-body view.
- Test for intersections between nonadjacent faces on the same mesh as well as between objects. Sample the whole walk and finger spread, especially between key poses. Smooth weights locally at a pinching web and rerun the same failing frames. Recheck [nail coverage](nails.md#fit-each-plate-in-blender) after every change to the pads.

## Rig in Blender

- For a new human hand place three articulated bones along each finger, one per phalanx. For the thumb use the mobile first metacarpal, proximal phalanx and distal phalanx. Give the thumb independent opposition, spread and flexion. Test thumb-to-fingertip contact and a wrap around a real handle.
- Show local axes in the armature. Inspect bone roll and bend one joint at a time before applying rotations. Each finger must close toward the palm. Compare mirrored motion in anatomical space. Copying signed Euler angles across hands can reverse a bend or twist a thumb.
- Define an aligned hand frame using the wrist-to-middle-knuckle axis and the line across the index and little knuckles. Check palm facing against the thumb side. Apply forearm twist first, then solve the remaining hand rotation in its parent space. Measure the evaluated palm orientation and wrist deviation separately.
- Blend twist across the forearm and support loops around the wrist and knuckles. Test the palm arch, thumb web and finger roots through open, relaxed and closed poses. Correct pinching, collapsing volume and unwanted influence on adjacent digits.
- On existing rigs preserve the bind pose, bone names and approved actions. Use equivalent existing controls and a separate relaxed pose or action. If articulation is missing, test additions in a versioned copy and rerun the existing interactions before adopting it.

## Worked example from one approved standing pose

These are starting values for the source character only. For another character derive the pose from proportions, artwork, local axes and measured behavior. Never force the example values onto a different skeleton.

| Measurement | Value |
| --- | --- |
| Total palm rotation from the aligned hand frame | About 72° including 24° of forearm twist |
| Angle between forearm and hand axes | About 8° |
| Middle-joint flexion, index through little | 12.8°, 14.9°, 18.8°, 23° |
| Distal-joint flexion, index through little | 13.3°, 13.9°, 16.2°, 17.9° |

Count inherited rotation once. Only for a common aligned twist axis would the remaining rotation be about 48°. Measure the resulting angle between neighboring segments after constraints. Tune thumb opposition separately.

## Movement and contact

Keep the relaxed curl during idle and walking. Let the wrist follow a forearm reversal and the digits settle with slight differences in timing. Keep quiet holds quiet. Avoid synchronized opening, repetitive finger flutter or a rigid hand swinging as a block.

Move from rest into a reach by aiming the palm and shaping the opening for the object. Close fingers onto opposing surfaces as the wrist slows, establish thumb contact, then take the weight. Keep the grasp stable. Transfer weight to the support before release, clear the prop and ease back into the resting cascade. Blend the relaxed pose out of active grips. Test both directions of the transition and preserve approved contact frames.

## Mandatory release check

- Inspect each hand from front, rear, both profiles, front and rear three-quarter angles, above and below. Move a limb temporarily for diagnosis if the body hides a digit, then restore the actual pose. Distinguish natural occlusion from missing or fused fingers.
- Watch the complete 360° turn twice, once with close-ups of both hands and once at full-body game scale. Inspect the loop seam, passing silhouettes and transitions between angles. Repeat in the exported viewer. A sheet of selected angles cannot establish continuous behavior.
- Scrub idle, walk reversals, approach, first touch, loaded grip, release and recovery. Check finger intersections, thumb collisions, wrist pinching, knuckle collapse, cuff seams, clothing penetration and prop collisions on the evaluated surfaces. Separate deliberate contact from penetration.
- For revisions compare matched before-and-after renders at the same camera, pose, light and time. Overlay only the approved front at half opacity. Keep angle guides beside the renders. Verify that likeness, paint, proportions, rig behavior and existing interactions survived. Record left and right results, faults, repairs and retests.
- Withhold completion and presentation until every hand reads convincingly through the whole turn and tested movements. Missing evidence remains an open check. Keep working until they pass.
