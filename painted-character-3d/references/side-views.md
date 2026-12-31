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

A view that passes these checks is now a **target**, exactly like the front.

## Way A: with side and back pictures

**The 3D model must look identical to every picture, from every side, just as it must from the front.** The pictures aren't inspiration or a loose guide. Put the model at the picture's angle and it should look like the same picture: the same outline, face, nose, hair shapes, clothes, folds, seams, props, colors, line and painted detail.

1. List all the views as targets, with the front. Keep them beside the model from the first blockout. Match crown, eyes, nose base, chin, shoulders, waist, knees and soles in height.
2. Before shaping or painting a side, open its picture again. Build what is in it. Don't simplify it, invent something else or keep an old shape because it's already there.
3. Render the model at the same angle, pose, height and scale. Lay it over the picture at half opacity with the [overlay procedure](overlay.md), first in plain gray and then painted. Do this separately for all the views, for the whole body and for the head up close.
4. Fix the biggest difference, render again and compare again. Each view must reach the same 99.5% outline overlap as the front, and also match inside the outline. A good outline with a different nose, hair or painting fails.
5. After a fix, check the neighboring views and the front again, so one side doesn't get better while another gets worse.
6. Do the proportion double check below.

### Changing a model that already exists

New pictures of the sides mean the sides get rebuilt to match them. Compare every view first and list all the differences. If a part has the wrong shape, rebuild that part. Small tweaks or new paint on the old shape won't get there. Keep the approved front as it is.

### When it's done

Keep a table with one row for each view: overlap, face, hair, clothes, painted detail, and what still differs. Every row has to pass. Don't stop after one round, after the front, or because it looks better than before. "Closer" isn't done. If you truly can't continue, say plainly which views don't match yet, and never call it finished.

### Work in big steps first

With pictures from every side there's little left to guess. Use them directly:

1. Set up one locked camera per picture, all around the same model and floor line.
2. Shape the model until its outline fits the picture in every camera. Do the large forms first, then the head, hair, hands and clothes. Small edits can't save a wrong large form, so rebuild it.
3. Paint each surface from the picture that sees it most directly. Blend where two pictures meet, and make sure no paint is stretched or smeared in between.
4. Go through the cameras one by one, always fixing the worst view next.

### The first look test

Put each render next to its picture at normal viewing size, whole body and head. Look at it as somebody who sees it for the first time. **If anything looks wrong or different right away, it isn't ready to show.** Where the host allows it, have a fresh helper who hasn't seen the work do this look, with only the two images.

- Any view below 90% outline overlap is nowhere near ready. Rebuild the part that's off.
- Above 90% still isn't a pass. Keep going toward 100%. The usual limit of 99.5% applies, and the first look test has to pass as well.
- Test the turn too. Nothing may look flat, smeared, broken or like another person between the pictures.

## Way B: with only the front

Work as this skill always has. Design the sides and back yourself from the front, anatomy and research, following [model](model.md) and the [360° inspection](turnaround.md). Hold them to the same standard as the front, and do the same proportion double check. Say plainly in the report that the sides are invented.

## Proportion double check

This catches mistakes in the model, and now and then in a picture. Do it for every side, in both ways:

- Head size, neck length, arm and leg length and hand size agree with the front and with each other from every angle.
- Chest, waist and seat have believable depth for this build and its front width. Nothing is a flat board, and nothing is heavier than in the front.
- Left and right agree, apart from differences in the design.
- Turn the model slowly. Shapes flow from one picture's angle to the next, without a bump or a sudden change in width.
- Look at the side and back alone, then at the front. It's the same person with the same mood.

If the model fails, correct the model and check the neighboring angles again. If the picture itself is the cause, don't quietly change the design. Flag it and ask, as described under the picture checks.
