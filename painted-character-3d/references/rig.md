# Rig, shoulders and acting

## Bind and stress test

On a working copy settle object scale and axes before binding. Record rest transforms, bone roll, forward direction and handedness. Separate travel root, pelvis, spine, rib cage, clavicles, neck and head. Provide independent eye aim, lids, jaw, wrists, foot roll and attachment sockets. Match the project's skeleton names through a map. Keep control bones distinct from deform bones.

Start with rigid assignments for hardware and blended weights for skin. Inspect unweighted vertices, unintended influences from nearby limbs, normalized sums and the target's influence limit. Rotate one joint at a time, then combine extreme poses. Smooth across successive loops, pin stable borders, spread twist along the limb and restore lost volume with a helper or pose corrective. Check the reverse bend and intermediate angles. A half-angle helper can distribute a sharp fold. Ensure it runs once after export.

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
