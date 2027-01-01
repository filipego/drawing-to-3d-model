# Hair, fur and other secondary motion

## Fit the hair in gray

Apply the [feature comparison](overlay.md#verify-shape-spacing-and-direction) at rest before testing motion. Check both brow and facial hair groups against the original from roots to tips. Preserve local changes in direction, layering and thickness in the actual geometry. Inspect the gray front and both obliques before any shading.

## Diagnose the resting shape first

Freeze the body in profile and rear three-quarter with finished clothes and ink. Trace the nape, shoulder, raised seams and back. Offset the guide by the lock's inward thickness. Check the inside surface against the garment. A gap already present on the first frame needs a fit change. Preserve deliberate air under free ends.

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

Sculpt solid anatomy under fur. Map flow from brow to muzzle, nape to flank and around limbs. Use shared curved guides, staggered roots, a leading tuft and shorter followers. Vary splits and leave quiet value masses. Darken roots and break highlights across groups. If repeated diamonds survive with interior ink off, revise paths. Wrap ear rims and inspect both surfaces for holes. Compress under collars. Carry beard with jaw, ear from its base and plume with tail. Add delay mainly to exposed ends.

Pin fasteners, keep buckles rigid and let loose straps clear hands and legs. Separate pose compression from dynamic rebound in fabric and soft tissue. Try one damped control with fixed borders after braking. Add complexity only where the rendered result benefits.
