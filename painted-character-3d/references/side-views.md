# Side and back views

Ask for these before anything else when a character will be built or its likeness revised. A model made from a front picture alone tends to get a flat profile and a plain back.

## Ask first

Count the views the user supplied. If there is only a front view, make this one of your first messages:

> I have the front. Do you also have the angle views: both sides at 90 degrees, the angles in between, and the back? If not, I'll get them made with your image generator, or give you a prompt for it.

Skip the question if the views were already supplied or the user already answered. If only some exist, ask only for the missing ones.

- **They have them:** follow way A below.
- **They don't, and you have an image generator they already use:** make the views yourself with the prompt below, check them, fix the mistakes, then follow way A. Sending the art to a service they haven't used needs their permission.
- **They don't, and you can't make pictures:** offer the filled-in prompt once. If they come back with pictures, follow way A. If they can't or don't want to, follow way B.

A front picture alone never stops the build. Record which way you follow.

Ask only for the pictures. Don't ask the user to judge anatomy or fix a profile.

## The prompt

Fill in the picture, any distinctive features and where to save. Ask for both pictures.

```text
# This character from all sides

Use the attached picture as the only design. Paint the same character from the sides and from behind. A 3D model will be built from these, so every side needs to be as good as the front. Keep the attached picture unchanged.

Keep: [the 6 to 10 things that make this character who they are]

## Picture 1: the whole body

Eight views in this order, side by side. The head, chest, hips and feet all point the same way.

1. Front, 0 degrees, the same as the attached picture.
2. 45 degrees, half turned to the right of the picture. We see more of the character's own right side.
3. Exactly 90 degrees, facing the right edge. We see only the character's own right side.
4. 135 degrees, from behind, turned to the right. We see the back and the character's own right side.
5. 180 degrees, straight from behind.
6. 135 degrees, from behind, turned to the left. We see the back and the character's own left side.
7. Exactly 90 degrees, facing the left edge. We see only the character's own left side.
8. 45 degrees, half turned to the left of the picture. We see more of the character's own left side.

Standing straight, shoulders relaxed, arms down, hands empty.

## Picture 2: only the head and neck, big

The same eight views in the same order, in two rows of four.

## The profile must not be flat

- A real side view, not a front face that is squeezed or slightly turned.
- One eye only, shaped like a wedge, set back behind the bridge of the nose, looking straight ahead.
- The forehead curves, dips at the bridge, then the nose clearly sticks out with its own bridge, tip and nostril. It has the same size and character as in the front.
- Upper lip, lower lip and chin each stick out on their own. Under the chin the line goes back to the neck.
- Light and shadow make the cheekbone, cheek and jaw round. The ear sits behind the middle of the head, and the back of the skull is full.
- Chest, belly, lower back, seat, thighs, calves and heels have depth.

## The same person all around

- Same age, build, skin, hair, clothes, proportions and mood. The same expression can be read from the side.
- Eyes, nose, mouth, chin, shoulders, waist, knees and soles are at the same height in every view.
- Everything stays on its own side of the body. Never mirror one side to make the other.
- Hair, seams, straps and patterns continue around the body and meet at the back.

## Style

The same style, line, colors and amount of detail as the attached picture, on the sides and back too. Camera at chest height for the body and eye height for the head, no perspective, same light and size in every view. Transparent background, no floor, shadow or writing. Space between the views, nothing cropped.

If a nose looks flat, a 90 degree view shows two eyes, it looks like somebody else, or a side has less detail than the front, paint that view again.
```

## Check the pictures before using them

- Each angle is really the angle asked for, and both 90 degree views show one eye.
- The nose projects, and it's the same person, age, build and mood.
- Landmarks sit at the front's heights. Handedness, marks and props haven't switched sides.
- Hair, clothes and seams agree from one view to the next.
- The views fit one solid body. The outlines of 0 and 180 degrees, and of the two 90 degree views, mirror each other apart from real differences in the design. A 3D model can't match views that contradict each other, so settle this before building.

Redo only the views that fail, naming the fault in the prompt. If you can't make pictures, tell the user which views to redo and give them that short prompt. The approved front wins every conflict. The user doesn't need to approve views that pass.

If a real problem remains, such as a body no human could have, show the user that picture, name the problem in one sentence and ask whether to follow it or correct it. Do the same if you find one during the build, and carry on with the other views while you wait. Being hard to model isn't a problem with the picture.

A view that passes these checks is now a **guide** for the shape and look of that side. The front stays the exact target.

## Way A: with side and back pictures

**The side and back pictures are a guide for one solid model.** They show what shape it has from the side and behind. They aren't frames to switch between. Build one shape with one paint that stays the same from every angle, so the 360° turn is smooth all the way around. The front stays the exact target. From the sides and back, get as close to the pictures as one solid body can, and never trade the smooth turn for a higher number. Start with the [goal](../SKILL.md#the-goal-one-real-3d-person), which says what to take from which picture.

**Never do this to match a picture:**

- Change the height, size, pose or position by angle. Fix one of each before anything else, and scale the pictures to the model, never the model to a picture.
- Average several paintings of the same spot. That turns it blotchy and doubles its lines. Choose the one picture that shows it best, and hide the borders in a seam, a hair edge or under a strap.
- Change the shape by angle: corrections, shape keys, bones or parts that switch on or fade in as the model or camera turns.
- Change the paint by angle: one painting per view that swaps or blends while it turns.
- Use flat cutouts, or a separate model for each view.

Outlines and lighting may react to the camera as in any drawn style, as long as nothing pops. Shape corrections for bent joints are fine, because they follow the pose and not the viewing angle.

1. Keep all the pictures beside the model. Work on the head front, sides and back first. After its gray review, repeat for the body. Hold the front heights of crown, eyes, nose base, chin, shoulders, waist, knees and soles as their forms are built.
2. Before shaping or painting a side, open its picture again. Take its shapes, profile, hair, clothes, folds and details from it. Don't flatten it, simplify it or keep an old wrong shape because it's already there.
3. Render the model at the same angle, pose, height and scale. Lay it over the picture at half opacity with the [overlay procedure](overlay.md), in plain gray. Check all views of the head first and the whole body once assembled. Repeat on the painted model after the [gray turn, movement and comparison checks](turnaround.md#before-the-first-paint).
4. Fix the biggest difference in the one shared shape. Then check the neighboring views, the front and the turn, because every change shows from all sides.
5. **When two pictures disagree,** the front wins, then what a real body and real clothes would do. Choose one shape that sits believably between them. Small differences from the pictures are fine. A jump, tear or double isn't.
6. Do the proportion double check below.

### Changing a model that already exists

First complete the [painted and gray front check](turnaround.md#lock-the-front-before-depth-work) on the unchanged approved model. Only then compare the other views and identify what the front leaves unknown. Use the side and rear pictures together to guide that depth. Recheck the locked front after every edit. If a part has the wrong shape, rebuild that part. Small tweaks or new paint on the old shape won't get there. Keep the approved front as it is.

If the model already switches shapes or paintings as it turns, don't patch it. Rebuild it as one solid model, and use its best views as extra guides.

### The smooth turn check

Begin on the unpainted model. Run this check on the complete gray turn before any paint, after each round, on the first painted version and on the final file.

```sh
python3 "$SKILL_DIR/scripts/smooth_turn.py" TURN
```

It finds sudden jumps. It can't see a slow blend, so also:

- Watch the whole turn at normal speed and then slowly, whole body and head. Follow the nose, one buckle, one lock of hair and one hand all the way around. Each stays the same object with the same shape. Nothing doubles, fades, slides or changes size.
- Look halfway between the pictures' angles, at 22, 67, 112, 157, 202, 247, 292 and 337 degrees. They have to look as good as the pictures' own angles.
- Search the model and the viewer for anything driven by the camera or turn angle. Only outlines and lighting may use it.
- Walk and bend the model. Nothing tears, because every part is whole.

### The check on all eight views

Put the eight pictures and eight new renders of the current model in two folders, named by angle, and run:

```sh
python3 "$SKILL_DIR/scripts/all_views.py" PICTURES RENDERS OUT
```

The front needs 99.5%. Both 90 degree sides and the back need 95%. The four angles in between only need 90%, because they follow from the others. These numbers catch a flat face, a wrong profile or missing volume. They aren't a target to push up. Use the head pictures for the head stage if available. Start whole-body checks at the body blockout. Repeat applicable checks after each round and on the final file.

If a view stays under its number only because the pictures disagree with each other, keep the solid shape, leave the number as it is and tell the user which view and why. Never add an angle trick to pass.

Only the model against the painted picture for that angle counts. These don't, so never report them as a match:

- The model against another render of itself, or an export against the working file.
- The front alone, or one special pose. All eight views use the same standing pose as the pictures.
- An average of the views, or the best one.
- Pictures that were changed to look like the model.

### When it's done

The turn is smooth, the front matches, and every side clearly shows the same person, clothes and details as its picture. Keep a table with one row for each view: overlap, face, hair, clothes, painted detail, and what still differs. Don't stop after one round, after the front, or because it looks better than before. If you truly can't continue, say plainly what is still wrong, and never call it finished.

### Work in big steps first

1. Set up one locked camera per picture, all around the same model and floor line.
2. Verify each part of the [gray front](overlay.md#compare-each-physical-part). Fit one continuous volume around the locked front using the other cameras as guides. Finish the gray head front, sides and back and show its comparison before building the body. Within each stage work from large volumes to individual parts. Small edits can't save a wrong large form, so rebuild it.
3. Complete the [gray turn, movement tests and three-panel reviews](turnaround.md#before-the-first-paint) first. Then paint one fixed set of textures. Take each surface from the picture that sees it most directly, and settle the places where two pictures meet in the texture itself. Make sure no paint is stretched, smeared or doubled there. The finished paint never changes with the angle.
4. Go through the cameras one by one, always fixing the worst view next, and turn the model after each fix.

### The first look test

Put each render next to its picture at normal viewing size, whole body and head, and watch the turn. Look at it as somebody who sees it for the first time. **If anything looks wrong right away, or anything jumps, it isn't ready to show.** Where the host allows it, have a fresh helper who hasn't seen the work do this look.

## Way B: with only the front

Follow the same [head-first sequence, gray turns, movement tests and three-panel reviews](turnaround.md#checks-at-every-step) before paint. Design the sides and back yourself from the front, anatomy and research, following [model](model.md) and the [360° inspection](turnaround.md). Hold them to the same standard as the front, and do the same proportion double check. Say plainly in the report that the sides are invented.

## Proportion double check

This catches mistakes in the model, and now and then in a picture. Do it for every side, in both ways:

- Head size, neck length, arm and leg length and hand size agree with the front and with each other from every angle.
- Chest, waist and seat have believable depth for this build and its front width. Nothing is a flat board, and nothing is heavier than in the front.
- Left and right agree, apart from differences in the design.
- Turn the model slowly. Shapes flow from one picture's angle to the next, without a bump or a sudden change in width.
- Look at the side and back alone, then at the front. It's the same person with the same mood.

If the model fails, correct the model and check the neighboring angles again. If the picture itself is the cause, don't quietly change the design. Flag it and ask, as described under the picture checks.
