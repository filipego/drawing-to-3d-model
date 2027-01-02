# Hair, fur and other secondary motion

## Plan growth and flow

Start with the [bare support and wearable states](parts.md#hair-and-headwear). Record which roots follow skin, which tips have their own controls and what is revealed when headwear comes off.

Use this before making hair, fur or facial hair, including a revision to one lock. Keep the reference hairstyle and its intentional asymmetry.

1. **Map roots on the bare support.** Mark the hairline, crown, partings, ear clearances, direction changes and tie points. Use independent growth masks or vertex groups for the regions present. Separate brows, lashes, scalp sections, beard and moustache. Plan clear skin and trim boundaries around lips and lids.
2. **Lay sparse editable guides.** Shape the main locks from fixed roots through the bend to the tips. Separate the layer resting on the body from the outer sweep. Follow side locks behind the ears into the back or tie. Rotate the gray model before increasing density. Check for doubled volumes, abrupt direction changes and flattened backs.
3. **Fill one region at a time.** For Blender curves, keep partings independent and restrict interpolation to the intended growth area. Use Resting Surface when Interpolate Hair Curves precedes Deform Curves on Surface. Check the root binding on the moving surface. Vary length, taper, spacing and clumping locally. Preserve distinct tips from the drawing. For stylized meshes, use the guides to shape a smaller set of solid locks. Keep the editable source.
4. **Fit the motion before painting.** Lashes follow lids, brows follow brow controls, the moustache follows the upper lip and beard roots follow the underlying cheek or jaw. Test blink, smile, lip curl, jaw opening, nod and turn as applicable. Adjust trim masks and guide arcs where they meet. Use the [contact plan](review.md#plan-contact-before-modeling) with the full outfit. Recheck the exported shape and root attachment at the intended viewing size.

See the [public grooming previews and lesson outline](https://anatomy4sculptors.com/product/hair-tutorial-blender/) and the [Blender interpolation guide](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/generation/interpolate_hair_curves.html).

## Fit the hair in gray

Apply the [feature comparison](overlay.md#verify-shape-spacing-and-direction) at rest before testing motion. Check both brow and facial hair groups against the original from roots to tips. Preserve local changes in direction, layering and thickness in the actual geometry. Inspect the gray front and both obliques before any shading.

## Long and curly hair from every side

1. **Compare the width.** Put the front, sides and back next to their pictures. Measure the hair's width in front and behind at the same heights. If the front is much wider, separate bundles will show beside the back hair and it looks doubled. Bring the front bundles in and run them behind the shoulder into the back hair.
   **When the front has more volume than the back picture, [explain the tradeoff first](../SKILL.md#when-two-rules-pull-in-different-directions).** Work within the approved scope. The back may be a little fuller than its picture, the front a little slimmer.
2. **Let it fall like real hair.** From the head it comes down close to the neck, rests on the shoulders and goes on down behind them, with soft waves along the edge. Reject hair that puffs out beside the neck and curves back in at the shoulder, because it looks like a short round haircut and not like long hair. Check this outline from the front and the back.
3. **Same amount on both sides,** unless the design clearly says otherwise. Keep deliberate isolated curls and remove accidental duplicates.
4. **Take the curl from the picture:** how long one wave is, how far it swings and how wide a lock is. Build each lock as its own unbroken piece from root to tip.
5. **Let neighboring curls swing together** and drift slowly out of step. Curls that each follow their own rhythm cut through each other and look like scales. Curls that are all equal look like a pattern.
6. Keep bends round. Set the cross section partly across the curl, so a tight bend doesn't fold over. Thin both ends. No blunt tops, stubs or ball-shaped tips.
7. **The same curls go all the way around.** Check beside the neck, behind the ears and over the shoulders. Locks traced from the front often turn into straight ribs there. Lay side curls close over them.
8. Dark between the locks, light on the outer curve, soft strands along the curl.

## Diagnose the resting shape first

Freeze the body in profile and rear three-quarter with finished clothes and ink. Inspect cross sections of the model at the nape, shoulder, raised seams and back. Never trace a profile or rear drawing. Offset the guide by the lock's inward thickness. Check the inside surface against the garment. A gap already present on the first frame needs a fit change. Preserve deliberate air under free ends.

Build an anchored scalp mass, supporting inner locks and freer outer groups. Pin roots under the hat or scarf. Let inner surfaces gradually follow the torso where they rest, while the outer curves bend. Keep the curl's hook in a local rest shape carried along a bending guide. Preserve spacing along that guide. Short spikes can pivot near the root with a flexible end. A heavy braid needs a broader arc and less independent tip flutter.

## Author the response

1. Save the body take with hair rigid. Turn the head with the chest still, reverse, nod and stop. Repeat with a raised shoulder and then a full turn. The touching lock should slide, lift with the shoulder, drop when support leaves and settle.
2. Mark acceleration, reversal and stop in seconds. In head space let the free length lag the driving turn, swing through as it brakes and lose energy. Key the middle response first and the distal bend later. Offset neighboring groups according to length and support. Preserve a few quiet locks. Avoid shifting the entire skull animation down the chain.
3. Compare the same frames against the rigid take. Plot local rotation relative to rest for base, middle and tip. Record peak times per beat and tip delay as frame difference divided by fps. Check the signed bend as well as magnitude. For a rigid-looking tip, check its final control and vertex weights before adding amplitude. For rubbery stretches check segment distances.
4. For contact diagnostics, cast rays outward on a chest-local grid from inside the torso. Subtract the outer garment depth from the first relevant inner hair depth. Report hit coverage, negative gaps, median and worst frames at rest and equal turn angles. Missing rays are unknown. Inspect shoulder edges, trim and lock-to-lock intersections separately on evaluated surfaces.

## If live motion is needed

Use one test chain on a supported Godot build. Put SpringBoneSimulator3D under Skeleton3D, start below the fixed root and supply a child tip or correctly directed extended end. Check unit scale. Bind rounded collision proxies to the dressed chest and shoulders, allowing for strand radius. Begin with the rest curve and zero gravity. Tune stiffness for recovery, drag for damping and gravity for bias, one variable per replay. Oversized proxies can hold hair away.

Disable overlapping baked bend or limit the solver to a small residual. A skeleton-relative center can remove travel input. Moving a viewport sprite alone gives no 3D acceleration. Test starts and stops in the actual reference frame. Reset after evaluating a teleport or cut, preserve momentum through ordinary steps. Sample after the modifier stack and replay captured frames for slow review.

## Coats and attachments

Sculpt solid anatomy under fur. Map flow from brow to muzzle, nape to flank and around limbs. Use shared curved guides, staggered roots, a leading tuft and shorter followers. Vary splits and leave quiet value masses. Darken roots and break highlights across groups. If repeated diamonds survive with interior ink off, revise paths. Wrap ear rims and inspect both surfaces for holes. Compress under collars. Bind beard roots to the actual cheek or jaw surface, ears to their bases and plumes to their supports. Add delay mainly to exposed ends.

Pin fasteners, keep buckles rigid and let loose straps clear hands and legs. Separate pose compression from dynamic rebound in fabric and soft tissue. Try one damped control with fixed borders after braking. Add complexity only where the rendered result benefits.
