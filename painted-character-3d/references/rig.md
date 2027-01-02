# Rig, shoulders and acting

## Test motion in gray

Use [isolated control tests](parts-checks.md#gray-checks) before combined acting. Test the eye centers, lid corners, upper-lip support and dental arches directly. A correct expression produced by shape keys can conceal an unused or misplaced pivot.

Follow the [contact plan](review.md#plan-contact-before-modeling) before setting pivots or weights. Use the actual anatomy. Apply the examples below only to features in the design.

1. **Plan before detailing.** Map each physical feature to its intended movement, neighbors and attachment. Record which parts move rigidly, bend continuously, slide, rotate independently or stay fixed. Identify the pivot, axis, range, clearance and support each requires. Preserve asymmetry, uneven spacing, wear and handmade shapes from the drawing. Compare local thickness in front sections and obliques. Label hidden thickness as inferred. Ask when the design leaves a consequential movement ambiguous.
2. **Fit joints before fine detail.** Use a working copy. Fit a compatible skeleton or provisional bones to each gray volume as it is built. Place every joint at its anatomical center for this body, including hidden joints. For example, locate the knee between the thigh and shin beneath the trousers. Inspect both sides in front, profile and oblique views with transparent bone overlays and clothing hidden, then dressed. Bind rigid parts to their supports. Weight continuous skin across moving joints. Separate controls need no visible cuts. Preserve approved rigs and actions.
3. **Build moving eyes and lids.** Seat each natural eye as a complete sphere rotating about its center. Very large drawn eyes may use a [ball flattened in depth](face-profile.md#the-eye-from-the-side). Carry the iris and pupil with it. Give each upper and each lower eyelid **3–4 rows of vertices** following the globe from the lid margin into the surrounding skin. Make the lids meet fully. Test left, right, up, down, lid tracking, blink and neutral return. Check both profiles for exposed edges or an unintended second eye behind a device. Preserve designed replacements. Check brow movement and fixed or sliding attachments through their intended range.
4. **Build the inside of the mouth.** Give the lips thickness, a continuous rim and a lined mouth cavity with teeth and a tongue. Place the jaw pivot anatomically. Check that the lower teeth follow the jaw. Open and close through intermediate poses, checking lip contact, corners, tongue clearance, facial hair and the view into the mouth from below and both sides.
5. **Support every bend.** Use **at least 3 rows of vertices** across every deforming joint, one at the bend and one on either side. Check overlapping clothing too. Count the actual deforming rows in wireframe before subdivision. Record the counts for each lid and bend. Rigid hinges need physical clearance. Follow the approved anatomy for intentionally absent or mechanical features.
6. **Exercise every joint in gray.** Test each joint separately, then in combination on both sides. Include head, neck, spine, shoulders, elbows, forearm twist, wrists, every digit, hips, knees, ankles and toes. Test reach, fist, spread, pinch, thumb opposition, release and supported leg bends. Repeat with hair, cuffs, belts, clothing, footwear and equipment restored. Inspect the head-to-shoulder connection when the body is assembled.
7. **Verify before paint.** Test rough forms and repeat with detailed geometry. Save neutral, intermediate, extreme and return frames per movement. Watch the transitions. Reject clipping, tearing, unintended holes, slipping attachments or collapsed volume at any frame. Fix, retest and compare the restored neutral against the locked front. Record each joint, tested range, evidence and result. A static turn cannot certify motion. During a head-only stage test every head control and leave body tests pending until assembly. Any untested required movement blocks paint. Repeat with final controls, weights and exported assets later.

## Facial performance test

**Before the gray head review**, save a short, reusable test action on the actual rig. Keep it separate from approved performances and the still turntable. Use the character’s intended range and anatomy. Record any inapplicable movement and why. A missing control for an intended movement is a failure.

1. Start in the locked neutral pose. Key each brow independently, then test a squint, blink, gaze change, smile, frown, lip curl, pucker and cheek puff. Test tongue movement when the design or performance calls for it. Use bones or shape keys as appropriate.
2. Combine controls into a readable expression. For example, look sideways, raise one brow, lift one corner of the mouth and let the cheek push up the lower lid. Hold briefly, release in stages and return to neutral. Watch at speed and step through the transitions from the front and both three-quarter views.
3. Check lid and lip contact, cheek volume, wrinkles, teeth, tongue, facial hair and attached hardware. Reject clipping, gaps, sliding, popping, unintended asymmetry or loss of likeness. Fix the rig or geometry and replay the same action. Compare the final neutral frame with the locked front. Repeat on the assembled gray character with clothing and hair present before painting.
4. Save the action, rig revision, camera settings, frame rate, frame range and gray renders. Mark the onset, peak and release of each expression. Record the result and any corrections. Keep the test private unless requested.

**After painting**, replay the saved action on the same rig with identical keys, interpolation, timing, cameras and framing. Inspect gray and painted footage side by side at matching frames. Check expression timing, silhouette, contact and whether painted features stay attached through the motion. Fix any drift and repeat both passes after a geometry or rig change. Repeat the comparison on the exported character in the target runtime. Generated video is optional for visual exploration and cannot verify rig motion or timing.

## Bind and stress test

On a working copy settle object scale and axes before binding. Record rest transforms, bone roll, forward direction and handedness. Separate travel root, pelvis, spine, rib cage, clavicles, neck and head. Provide independent eye aim, lids, jaw, wrists, foot roll and attachment sockets. Match the project's skeleton names through a map. Keep control bones distinct from deform bones.

Start with rigid assignments for hardware and blended weights for skin. Inspect unweighted vertices, unintended influences from nearby limbs, normalized sums and the target's influence limit. Rotate one joint at a time, then combine extreme poses. Smooth across successive loops, pin stable borders, spread twist along the limb and restore lost volume with a helper or pose corrective. Check the reverse bend and intermediate angles. A half-angle helper can distribute a sharp fold. Ensure it runs once after export.

**Choose helpers by the visible failure.** Check pivots, edge loops, existing drivers and weights first. On a rig copy, drive extra deform bones from the solved pose. Keep them out of the control chain so reach and contacts stay fixed. Use only as many as the mesh needs.

- **Forearm.** Isolate rotation around the forearm’s long axis from wrist flexion. Increase the share of twist from elbow to wrist. Test palm up and down with a straight and a bent elbow. Check for pinching under the cuff and doubled hand roll.
- **Elbow or knee.** Try three influences across the fold using the upper segment, a helper at the pivot following half the relative bend in a common rest frame, and the lower segment. Weight the middle loops to hold the outer point while the inside compresses. Check shallow and deep bends.
- **Shoulder.** Establish clavicle and shoulder blade motion first. If the cap still caves in, test a local helper or pose corrective for the affected lift direction. Sweep forward, sideways and across the chest with arm rotation. Check the armpit and sleeve.
- **Fingers.** Where a knuckle rounds off, try one local bend helper at that joint. Support the outer corner and leave room for the inner fold. Check open hand, partial curl, fist, prop grip and release. Preserve pad contact and keep rigid plates on their hinges.

Compare against a well-weighted baseline at identical poses. Document weight changes, inspect intermediate frames and verify the exported result with only one source driving each helper.

For each frame evaluate the dependency graph after constraints. Transform bone heads and tails into a common space. For each rigid segment log rest distance, maximum absolute fractional change and its frame. Measure intended coincident parent tail to child head independently. Exclude designed offsets and document stretch. Flag missing chains and zero lengths. Draw front and side paths over skin for eye, socket, elbow, wrist, pelvis, knee and sole. Use the project's skeleton checker when available. A bone endpoint may lie inside the glove. Inspect the surface too.

Apply the [mandatory Blender hand setup](hands.md#rig-in-blender). Verify three articulated segments per human digit, mirrored local bends, independent thumb opposition and forearm twist before keying the relaxed pose.

## Shoulders and arms

- Seat the collar end near the sternum. Carry each arm socket with the rib cage, clavicle and shoulder blade. In a forward reach slide the blade around the ribs. As elevation increases let the socket rise and rotate upward as needed. On return let it settle along the ribs. Match the actual gesture and load. Avoid a fixed shoulder-to-arm ratio.
- Compare the acromion, collar seam, upper arm cap and armpit from front, side and behind. A moving sleeve should preserve the shoulder slope and overlap the torso. At a flicker, isolate competing surfaces and duplicate ink before retiming the arm.
- Guide the elbow through a continuous arc. Keep its pole on the intended side and leave a soft bend near extension. Move the chest closer if the target is unreachable. Share palm roll through the forearm. Relax the fingers and wrist after release. For a weight-bearing hand, solve back from the planted palm and let the trunk move around it.
- For rigid chains lock each link to its hinge. Distribute curvature across rings within stops, check piston alignment and cable slack. Assign each hand an explicit job, contact face and recovery path. Test simultaneous work with actual props. A strike needs clearance, approach, impact and rebound.

## Attention and intention

Choose a world target and mark the thought that initiates the look. A quick glance may finish with the eyes. For a listening turn try eyes, upper neck and head, then ribs carrying the shoulder line. One shoulder recedes as the other advances. Let relaxed arms trail. For a large look recruit pelvis and a step. Choose onset from the reference. For a nod pivot high, let the lower neck yield, trace a chin arc and keep the collar seated.

For cumulative orientations in the same frame, compute child local rotation as inverse(parent world) times desired child world. Convert through rest axes before keying pose deltas. For a shared yaw axis, a chest at 10 degrees and head at 30 require only 20 more across the intervening chain. Verify the evaluated world aim through the catch-up.

Aim each eye from its own center at the same target. Ease the pupils back as the head arrives. Check distant parallelism, close convergence, lid coverage and profile readability separately. Preserve the important glance. Try a quick blink closure and softer return at attention release. Keep breath, mouth and blinks independent of the stride. Let a quiet hold stay quiet.
