# Fingernails from reference to export

Inspect every exposed human fingertip, including each thumb, from the first hand blockout. For an existing model save a baseline and isolate the nail work. Keep approved finger size, pose, paint, rig and interactions. Preserve gloves, prosthetics, claws and intentionally absent nails according to the design.

## Choose the look

Use the approved drawing first. Find a matching real hand from the back, true side and fingertip end. Check the palm side for overhang. Record age, work, grooming, nail shape, free edge and finish. Separate the attached bed from the part that can grow past the fingertip. Changing a manicure should leave the finger and attached bed intact.

- **Adult men.** When the artwork and brief leave grooming unspecified, default to short, natural, unpolished nails. Follow the pad with softly rounded corners and very little free edge. Keep the full attached bed, subtle skin-derived color and a soft satin highlight. Shorten only the exposed edge. Preserve polish, length or other grooming when part of the character design.
- **Adult women.** For a feminine working manicure, try a short oval or softly squared shape with rounded corners (squoval), a fine edge near the pad and a sheer tint if approved. Natural unpolished nails also work for any adult. Treat grooming as a design choice. Measure the actual hand. Never infer a manicure from ethnicity or enforce a gender ratio.
- **Young children.** Use an age-matched hand. Fit the nail to the small fingertip and its rounded pad. Start with a short, soft contour, quiet highlights and minimal exposed edge. Keep the nail readable in close-up. Infants have especially thin, soft nails. Avoid copying an adult manicure at reduced scale.
- **Different designs.** Round follows the fingertip. Oval narrows gradually. Square has a flatter tip and straighter corners. Squoval softens those corners. Almond tapers to a rounded point and needs enough length. Model extensions, strong polish, chips or wear only when supported by the brief. Test long tips against the actual grip before committing.

## Fit each plate in Blender

Measure the width of the visible plate relative to its own pad and compare the attached length with the last joint-to-tip span. Use matching projections before and after. If a nail looks tiny, check for a buried root, an oversized pad or an overly short bed before adding overhang. Retain side folds. Review all five together at the same zoom. Use the character’s own proportions instead of fixed percentages.

During bending, check the exposed plate separately from its tucked edge and underside. Look for skin breaking through the polish between keyframes. Compare the plate’s bone influence with the skin directly under it. Stabilize the bed locally on the last phalanx while preserving the joint crease and pad deformation.

1. In each last finger bone’s local frame mark the base fold, side folds, end of attached bed, tip of pad and outer nail edge. Measure bed width against fingertip width, visible bed length against the last segment, and free edge separately. Compare all digits side by side. Fit the broader thumbnail in its own rotated frame. Never stamp five identical ovals or shorten a digit for clearance.
2. Shape the fleshy pad first. In dorsal view give the root a soft arc and retain skin on both sides. In end view arch the plate across the finger. In profile use a shallow lengthwise curve with a thin rim. Tuck the base under the proximal fold. Keep the pad visibly rounded below it. Only the free edge should overhang.
3. For continuous topology, inset a dorsal patch with enough loops for the folds, recess the bed slightly, then raise and gently bevel the plate. Keep the surrounding ridge subtle. For a separate plate, duplicate the fitted patch and refine the outline. If using Shrinkwrap, isolate the matching digit, limit projection to the bed, verify normals and use the smallest stable offset. Leave the projecting tip out of the wrap. Add thin edge thickness and inspect a cross-section. Avoid a bulky capsule, a floating decal or coplanar flicker.
4. In gray, bind a separate plate to its own terminal phalanx. Check for double transforms and influence from neighboring fingers. Keep the plate stable while the pad deforms. Test contact, bends and release before surface painting.
5. Only after the [gray checks and reviews](turnaround.md#before-the-first-paint) pass, shade the attached plate with a muted variation of the local skin and a soft highlight following the arch. Add a narrow lighter edge only where the nail is free. Keep the pale crescent at the root subtle or absent as observed. Avoid white tips across the whole plate, heavy black rings and identical bright dots. Preserve painted light direction. At distance simplify contrast before changing anatomy. Inspect the evaluated pose in Blender and the exported asset with final shading, culling and mipmaps.

## Mandatory nail check

- Compare matched before and after close-ups from the back of the hand, both profiles, fingertip end, palm and oblique angles. Overlay only the approved front. Inspect other nail references separately. Rotate through 360° at close range and game scale. A nail hidden by perspective can be correct. Verify it on the isolated digit.
- Check a section through the center and both side margins. The buried underside and root of a closed mesh are expected. Inspect the exposed face separately for disappearing patches, skin breaking through, gaps or flickering. Never judge fit by counting all vertices inside the finger.
- Include nail geometry explicitly in collision checks. Exclude intentional bed attachment only. Test neighboring fingertips, thumb opposition, clothing, props and palm during open hand, relaxed idle, walk, fist, grasp and release. Preserve existing contact timing. Check the free edge at maximum curl and scrub adjacent frames.
- Record each hand and any untested poses. Block completion on missing, misplaced, floating, clipping or visually oversized nails. Confirm unchanged finger dimensions and approved gestures after export.

## Research and demonstrations

- [Cleveland Clinic nail anatomy](https://my.clevelandclinic.org/health/body/nail-anatomy) identifies the plate, bed, folds and cuticle. [Adult fingernail measurements](https://pmc.ncbi.nlm.nih.gov/articles/PMC4659990/) and [curvature research](https://pubmed.ncbi.nlm.nih.gov/21615423/) give context for variation between digits and people. Group averages are unsuitable as fixed character presets.
- [Pediatric nail development](https://pmc.ncbi.nlm.nih.gov/articles/PMC11460841/) and [newborn nail characteristics](https://pmc.ncbi.nlm.nih.gov/articles/PMC6219237/) inform age-specific scale. [Essie’s shape guide](https://www.essie.com/inspiration/nail-shapes) illustrates grooming choices.
- [Blender hand modeling at 6m25s](https://www.youtube.com/watch?v=q86fVaSJMQQ&t=385s) covers the nail stage in context. [Short Blender nail sculpting tutorial](https://www.youtube.com/watch?v=A-HWmnfexDA) demonstrates a sculpted approach. Check the [Blender Shrinkwrap manual](https://docs.blender.org/manual/en/5.3/modeling/modifiers/deform/shrinkwrap.html) for projection and offset behavior.
