# Verify the parts before approving the character

Use the [separation map](parts.md). These checks apply in any modeling tool. Use the Blender inspector below where available. Record behavior in the character's working notes. Keep individual production measurements and approval decisions in the character’s notes.

## Part record

Before editing, inventory what the reference and actions require independently of what already exists in the file. Walk from crown to soles, both sides, front and back. Include hidden surfaces, attachments and every item that can change state. Then reconcile the inventory against gray geometry, actual controls and the exported asset. Record one row per independent part or region. Count repeats explicitly and split left and right when they can differ. A group can list fixed subparts together.

Copy this table. Replace the examples with the actual character's data.

| Part and intended states | Source geometry and support | Control and expected follower | What stays fixed or becomes visible | Proof in source and target | Result |
|---|---|---|---|---|---|
| Left upper lid, open through closed | Face loops at the upper rim | Left blink and partial gaze follow | Corners seated, globe center fixed | Wireframe, closure frames, profile and neutral return | Untested |
| Right glove, worn, tugged and off | Independent skinned glove on right hand | Grip, cuff pull, release | Sleeve stays, wrist and full hand emerge | Tug plus wrist twist, glove alone, fitted return | Untested |
| Left badge, worn, loose, picked up | Badge assembly on jacket socket | Shoulder, then world, then hand | Fastener stays on jacket | Three transforms at each switch and clip in engine | Untested |

Record the actual file revision, IDs, bone names or regions, camera, frame range, action, engine scene and evidence paths. Use **verified**, **failed**, **untested**, or **absent by design** with rationale. A hidden part that an action reveals is required. A pending later-stage test stays pending. A body-part record may list a clear anatomical region with its own vertex selections, landmarks and controls on a continuous mesh. Use object IDs for interchangeable parts. Do not invent a second set of teeth, separate fingers for a mitten or a fleshy elbow for a hinge merely to fill out the table.

## Gray checks

1. **Strip the display.** Turn off materials, imagery, decals, ink, displacement from paint and normal maps. Preserve actual geometry modifiers. Examine lit clay, wireframe, part colors and isolated backs. Hide an alleged attachment. Check that the surface beneath is finished. Look for open boundaries that should close, false caps, duplicate faces, missing thickness and exposed interiors. An open border may be intentional at a join.
2. **Probe one control.** Hold the parent pose. Record the intended mover, a neighbor that must follow and a neighbor that must stay. Test both directions in the intended range. Inspect evaluated geometry in a common parent space. Repeat with other controls engaged. Return to neutral. A morph can be a valid expression. A pose animated entirely with morphs doesn't test an unused hinge.
3. **Face.** In a head-fixed view, move only eye aim. Measure the globe centers relative to the sockets, lid corners and iris contact. Hold gaze and move only the camera to catch view-driven corrections hiding an unfitted eye or lip. Inspect near/far convergence and blink at extremes. Open the jaw by itself. Check the upper dental arch and upper-lip support against the skull, lower arch against the jaw, mouth lining at both rims and tongue against teeth. Follow with [facial acting](rig.md#facial-performance-test).
4. **Body.** With clothing hidden, test twist plus flexion at the neck, shoulder, forearm, wrist, torso, hip, knee and ankle. Verify palm, thumb, fingertip and toe motion. Look at the compression fold and stretched side. Add one garment at a time. Repeat dressed. Record both sides and a combined action such as crouch, planted reach, grip, rise and turn.
5. **Neighbors.** Hold a tool while twisting the wrist. Bend knees while turning the waist and inspect belt lettering, holders and tool clearance. Pull one cuff while carrying the other hand through a grip. Turn and nod with hair free, then under headwear. Check the exit and return as closely as the extreme. Preserve the saved pose, scale and front camera.
6. **Record the gray review.** Keep a supported-body view, isolated layers, attachment states and the skill's required panels. Recheck the weak frame from another angle. Repeat the same tests after paint and reimport. The [delivery checks](review.md#compare-the-export-against-an-inventory) still apply.

## Clothing changes

- Keep a clean, fully deforming source body for characters that change outfits. At rest fit the garment over that body. Transfer initial weights only from the intended region. Correct opposite-limb, chest-to-sleeve, thumb-to-palm and thigh-to-belt contamination. Add local folds and corrective shapes for the hard bends. Check radiating detail and outlines on top.
- For runtime coverage, mark which surfaces each layer hides in each state. Hide only regions covered throughout that state. Derive visibility from **all active layers**. Removing a coat over a shirt reveals the shirt. Removing both reveals the torso. Set the skin mask, garment, outline, shadow and collision state together. Test both removal orders and switching during motion.
- If a mask cannot survive export, use matching skinned sections or a target-supported mask. Keep boundaries under real overlaps in every pose. Preserve rest coordinates, weights, shape deltas, normals, tangents and UV alignment across any split. Inspect the exposed join with no costume. A cut across a visible joint needs a tested join or a continuous alternative.
- A pulled glove deforms while it remains worn. A detached glove no longer follows the hand. Keep enough geometry beneath it for the whole transition. For removal, test the last finger leaving the glove, the exposed hand, the empty cuff and the reverse motion.

## Release and return

1. Identify the item's root, local grip, moving components, support socket, collision shape and persistent item ID. Separate the mount from the payload. Establish which node owns translation, rotation, scale and physics in each state.
2. At release, evaluate the current pose after animation. Capture the item's world transform. Stop the previous driver, then make the new local transform equal to `inverse(new parent world) × captured world`. For world space use the captured transform directly. Handle nonuniform parent scale explicitly. Preserve the pose of any nested mechanism.
3. Check for residual skinning. Reparenting a mesh that still reads the old skeleton can leave it following the character. For a soft release, use a free rig or a matched posed copy with the same silhouette, paint and pivot. Keep exactly one visible item and one active owner. Only enable physics once the attachment stops controlling it. If needed carry the release velocity.
4. Continue moving the character. The released object must stay in the world or follow its new owner. For pickup align the grip to the reaching hand before switching. Guide the mount back into contact before reattachment. Keep the second hand following its grip target. Avoid a dependency cycle.
5. Inspect the frame before, at and after each change plus the entire action at speed. Check world pose, apparent scale, velocity, shadow, collisions, holder occupancy and state after replay. Test every supported side and release while the wearer turns. Test asymmetric items on their designed side. A reset alone does not demonstrate pickup.

In Blender use a bone parent for fixed rigid gear or animated Child Of constraints for changing ownership. Test inverses at the switch. In Godot a BoneAttachment3D can follow a bone. Reparent a rigid Node3D with world transform preserved and confirm the engine actually updates it in the intended order. Export ordinary transforms, bone motion and supported morphs or implement equivalent runtime state changes. Verify masks, constraints, drivers, simulations and handoffs individually.

## Inspection tool

Use the optional [Blender inspector](../scripts/inspect_parts.py) on a copy in a background process. It writes a new JSON file and never saves the scene. Substitute real paths and names. Start with the inventory.

```sh
blender -b --disable-autoexec character.blend --python-exit-code 1 \
  -P "$SKILL_DIR/scripts/inspect_parts.py" -- --out inventory.json
```

For a direct pivot test use a visible neutral frame and choose the rotation axis in **armature space**. Name each complete mesh to measure. For a partial skin check, measure a named region in the DCC separately. The script measures complete objects. Example only, replace names with those in the inventory.

```sh
blender -b --disable-autoexec character.blend --python-exit-code 1 \
  -P "$SKILL_DIR/scripts/inspect_parts.py" -- --out eye-test.json \
  --frame 1 --rig Hero --bone Eye.L --axis Z --degrees 12 \
  --watch Globe.L --watch Lid.L --watch Brow.L
```

Check the active action and the visible state first. If the item is hidden, choose a frame or a disposable file with it visible. A missing or hidden target should stop the probe. Check achieved rotation before interpreting the displacement. A locked control, IK or constraint can cancel a direct pose. Use its animator control instead. Compare displacements in the same units and relative to the local size of the part. The rigid residual is the maximum difference between actual vertex positions and those predicted if every vertex followed the bone exactly. A near-zero rigid residual means the whole measured surface closely followed the tested bone. This is expected on a rigid clasp and suspicious on a full lid during eye aim. Compare with a stationary neighbor. Vertex mean is sampling-dependent. Use the volume center only for a single closed solid with consistent winding. The script omits it for unpaired edges and changing triangulation. A closed mesh alone does not establish that it is a correctly shaped globe. Handle topology-changing effects separately. If a source depends on disabled custom drivers, mark those measurements unverified. Never enable embedded scripts from an untrusted source.

The inventory describes source objects and their bindings. It cannot certify the required parts exist, prove a socket works, judge artistic quality or validate an export. When Blender or the helper is unavailable, run the same isolation, pivot, neighbor, layer and release tests using the host's tools. Record any test you could not run. Keep character design files unchanged during this inspection.
