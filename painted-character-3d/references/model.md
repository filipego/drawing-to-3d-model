# From image to a painted volume

Start the [360° inspection](turnaround.md) with the first volumes. Recheck each front adjustment from both sides and behind before proceeding.

## Establish identity

Keep the full-resolution source untouched. Note the exact version and any later design corrections. If generating a missing view, supply the approved art and describe the same pose, camera height, handedness, expression, costume, visible landmarks, light direction and requested angle. Ask for the complete figure, margin, clean background and no cast shadow. Check for mirrored details, new seams, inconsistent fingers and drifting proportions. Treat an unapproved generation as a hypothesis. Resolve contradictions against the approved view.

Record image dimensions, top including headwear, crown, chin, eye line, floor and accessory bounds separately. Compare both head size and whole height against the lineup. Use character left/right, plus screen side. In a local measurement sheet record view, landmark, x, y, confidence, projected distance to next point and inferred depth. Mark hidden pivots explicitly.

- Mark neck base, sockets inside the arms, elbows, wrist creases, knuckles and fingertips on both sides before detail. Separate cuff from wrist and mitten volume from palm. Measure socket to elbow, elbow to wrist and wrist to knuckles independently.
- Mark pelvis, hip centers, knees, ankles, heel, ball and toe. For a quadruped use species footage and include moving shoulder blades, carpi, stifles, hocks and pads. For mechanical parts use axle centers, travel limits and clearances.
- Measure projected lengths between like landmarks. Resolve foreshortening with another angle. Check full reach against the sum of physical segments. A correct sum can hide a misplaced elbow.

## Build the volume

1. Set scale, axes, floor and camera. Establish a neutral bind pose with space for skinning, then pose a duplicate or controls to the source. Start from pelvis, rib cage, skull and feet. Block negative spaces under arms, between legs and under hat brims. Run the early overlay.
2. Shape cross sections at changes of direction and thickness. Rotate through both profiles and the rear. Round the back of the skull, jaw, seat, heels and underside of the toe. Build real rim thickness, recesses and overlaps. Check eye sockets, nose projection and ear height in silhouette. Preserve designed asymmetry after mirroring.
3. Place loops around lids, mouth, armpits, elbows, groin, knees and knuckles. Give the compression side room to fold and the outer bend enough spans to maintain volume. Join exposed skin across wrist and palm, shape thumb webbing and separate finger bases. For modular pieces, extend surfaces under sleeves and cuffs throughout the bend. Remove internal ink caps. Keep props detachable.
4. Test bends before detail. Add load-bearing seams, garment thickness, compressed folds, contact shadows and worn edges where they explain the form. Check the clothing against the body with accessories hidden and restored.
5. For a small screen-space correction, project the visible vertices in the matched pose. Unproject corrected pixels at each original camera depth and transform back through the part's pose into local space. For skinned regions sculpt a corrective or transfer the displacement back through deformation. Feather into neighboring rings. Recheck the rest mesh and holdout angle before committing.

## Carry the painting around the model

Unwrap with seams in hidden folds. Check texel density and orientation using a grid, especially palms, eyelids, ear rims and narrow straps. Reserve distinct islands for asymmetric markings. Bake approved visible color into UV space using nearest visible depth and front-facing coverage. Mask occluders and grazing angles. Never project a front hand onto the shirt behind it. Paint newly exposed areas around the form, extend island borders for mipmaps and inspect the back under rotation. Disable all reference planes before judging.

Separate broad value masses, local color, brush variation and ink. Match swatches under the delivery display transform. Start with unlit paint to isolate texture error, then add only the directional response the style needs. Avoid relighting painted shadows twice. Keep brush grain attached to UVs or object space and seed procedural variation by persistent part ID. Use a tapered outer line and lighter interior marks where the drawing calls for them. If using an expanded backface hull, inspect hard normals, overlapping sleeves and small eye outlines. Toggle ink, texture and lighting individually to locate flicker. Review the actual output at near and far scales.
