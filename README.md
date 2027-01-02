# Drawing to 3D Model

**Painted Character 3D** is a skill for Codex, Claude Code, and other assistants that can read a skill folder. It guides an assistant through turning a drawing or generated character image into a fully modeled, rigged character, then checking the result from every angle and in motion.

**Required before painting** — Build the gray head first, then the body. [Test movement in gray](painted-character-3d/references/rig.md#test-motion-in-gray) and show the [original, gray sculpt and flat-color model together](painted-character-3d/references/overlay.md#three-panel-gray-review) at both stages. Save a short [facial performance test](painted-character-3d/references/rig.md#facial-performance-test) in gray. Compare the same action side by side after painting. A feature that needs paint to look like the right shape goes back to modeling.

A front render can match the drawing while the profile reveals a flat cheek, the back has stretched paint, or a hand is missing a finger. The workflow checks four things separately.

- **Likeness** — Compare the whole figure and matching close-ups [side by side](painted-character-3d/references/overlay.md#side-by-side-shape-review) before and after edits. Then overlay only the approved front at 50% opacity.
- **Anatomy** — Before modeling, the assistant checks ear placement and neck proportions. If either looks unusual after accounting for the pose, it asks whether to keep the drawing exactly as shown or adjust the flagged feature. It waits for your choice and uses it during the final overlay review.
- **Volume** — Inspect both sides, the back and the transitions between them. Check geometry without paint, then watch the finished model rotate. Side and back pictures guide one solid model, so the turn stays smooth.
- **Movement** — Follow weight, gaze, hair, feet and hands through an action. Check the exported character in the intended viewer.

[Read the skill](painted-character-3d/SKILL.md) · [Review the 360° checklist](painted-character-3d/references/turnaround.md) · [See the delivery format](painted-character-3d/references/presentation.md)

## Which parts should move independently?

The [illustrated construction guide](painted-character-3d/references/parts.md) covers the face, hair, joints, hands, footwear, clothing and equipment. Keep skin continuous across a bending joint. Give each eye its own aim. Build a changeable garment separately and keep the body it can reveal.

![A camera releases from a mounting plate and moves on its own](painted-character-3d/references/parts/release.svg)

Use the [part record and Blender inspector](painted-character-3d/references/parts-checks.md) to check what moves, what stays fixed and what appears underneath. Repeat each transfer after export. The [research notes](painted-character-3d/references/parts-sources.md) link to production examples and tutorials.

## Before making a part

Start with the [construction order for the task](painted-character-3d/SKILL.md#before-building-any-part), even on a single repair. Establish the supporting forms, attachment, thickness and movement envelope in gray before working on detail. A physical feature must read without paint. A stripe or color change can remain a surface detail.

- [Shape the entire head in profile](painted-character-3d/references/face-profile.md) including the dental arch, lips, chin, jaw and throat. Only trace the approved front.
- [Plan hair growth and flow](painted-character-3d/references/hair.md#plan-growth-and-flow) with independent regions and editable guides. Position the roots and main locks before adding density.
- [Plan contact](painted-character-3d/references/review.md#plan-contact-before-modeling) for any parts that can meet, including the environment. Reserve clearance and test combined movements before detailing.
- [Resolve conflicts before editing](painted-character-3d/SKILL.md#when-two-rules-pull-in-different-directions). Explain why the rules compete, what would go wrong and what the smallest adjustment changes. Preserve approved choices and ask before a consequential change outside their scope.

## What you need

The skill supplies instructions, review checklists and local image and mesh comparison scripts. Your assistant needs access to the reference images, a working folder and the software required for the task. The modeling instructions use Blender and the runtime checks cover Godot. The skill does not install those applications or generate a mesh on its own.

For a first build, provide the approved full-resolution image. If available, include side and rear views, a scale chart, relevant movement footage, the target camera and the desired action. For a revision, include the editable model and identify what must stay unchanged. A single drawing leaves some depth and rear details open to interpretation. The assistant should record those choices and check them in rotation.

## Install

Download [the repository ZIP](https://github.com/filipego/drawing-to-3d-model/archive/refs/heads/main.zip) and extract it, or clone the repository.

```sh
git clone https://github.com/filipego/drawing-to-3d-model.git
cd drawing-to-3d-model
```

Copy the **entire** `painted-character-3d` folder into your personal skills directory. Keep the references, agent metadata and script beside `SKILL.md` in their original layout. The README stays outside the installed folder.

| Assistant | Installed entry point | Invoke in chat |
| --- | --- | --- |
| Codex | `~/.agents/skills/painted-character-3d/SKILL.md` | `$painted-character-3d` |
| Claude Code | `~/.claude/skills/painted-character-3d/SKILL.md` | `/painted-character-3d` |

On macOS or Linux, run the block for your assistant from the repository root. These commands skip an existing installation.

**Codex**

```sh
mkdir -p "$HOME/.agents/skills"
test -e "$HOME/.agents/skills/painted-character-3d" || cp -R painted-character-3d "$HOME/.agents/skills/"
```

**Claude Code**

```sh
mkdir -p "$HOME/.claude/skills"
test -e "$HOME/.claude/skills/painted-character-3d" || cp -R painted-character-3d "$HOME/.claude/skills/"
```

If both directories point to the same location, install once. Start a fresh session and check the skill list. To update, pull the latest repository changes, back up any local edits and replace the installed folder. For another assistant, import the skill folder or ask it to read `SKILL.md` and its linked references.

## Try it

Attach your own files or give the assistant their paths. Use the invocation for your assistant followed by a request like one of these.

**Build from a drawing**

> Use the attached painting as the identity reference. Build a character in Blender for Godot. Keep the asymmetrical jacket and the hairstyle. For the performance, have the character pick up a mug, take a sip and set it down. Keep drafts private until the full presentation passes review.

**Repair a model**

> The front looks right, but the cheek flattens in profile and the hair floats above the shoulders. Preserve the face and timing. Inspect the entire rotation, repair the forms, then repeat the original overlay and the turn.

**Review without editing**

> Review my model and exported turntable. Give me a text report with the first bad frame, affected angle, likely cause and suggested fix for each problem. Leave the files unchanged.

## How the workflow works

The skill requires a [fresh review at every step](painted-character-3d/references/turnaround.md#checks-at-every-step), including retries and resumed work. The agent rereads the relevant guides before each change and checks the result afterward. Starting at blockout, it records both profiles, the back and how hair rests on the body. Even a perfect front overlay cannot clear a flat profile, unfinished back or floating hair. Failed or missing checks keep the step open until corrected and verified.

1. [Trace the physical parts and openings](painted-character-3d/references/overlay.md#compare-each-physical-part) against the original drawing. [Match proportions and build the volume](painted-character-3d/references/model.md). Establish the floor, scale, camera and pose. Measure both sides independently. Separate the visible edges of garments from the joints underneath.
2. Build the gray head from the front, starting with the main volumes. [Trace each feature under the overlay](painted-character-3d/references/overlay.md#fit-the-mesh-to-the-tracing). Check [shape, gaps, bends and hair direction](painted-character-3d/references/overlay.md#verify-shape-spacing-and-direction) in close-up. Hide the drawing, check thickness and attachment from halfway views and lock the front. Complete the sides and back. Test gaze, blink and jaw opening with the teeth, tongue and mouth interior in place. Key a smile, squint, lip curl, cheek puff and any required tongue movement. Combine expressions and check the return to neutral. Show the three-panel head comparison.
3. Repeat for the body. Place joints beneath clothing, bend each one and inspect for clipping, tears and holes. [Verify the full gray turn](painted-character-3d/references/turnaround.md#before-the-first-paint). Show the three-panel comparison again with a face close-up. Replay the facial test on the assembled gray model. Apply paint to the verified geometry. Replay the same keyframes with the same timing and cameras, then check the exported character in motion. [Check the complete turn](painted-character-3d/references/turnaround.md). Inspect the front, back, both sides, crown and underside. Compare the facial contour against each available profile drawing. Inspect 24 angles at 15° intervals and watch the continuous rotation, including the loop seam. Examine both hands digit by digit and check hidden areas with props removed.
4. [Retest the rig and acting](painted-character-3d/references/rig.md). Coordinate eyes, head, neck and shoulders. Check joint paths against visible skin, then test [walking, weight transfer and object contacts](painted-character-3d/references/action.md).
5. [Fit hair, fur and accessories](painted-character-3d/references/hair.md). Establish the resting shape against the finished clothing before adding lag, lift and settling. Use the [movement studies](painted-character-3d/references/studies.md) to choose references.
6. [Verify the export](painted-character-3d/references/review.md). Compare the source and runtime at the same times. Watch the encoded performance and inspect contacts frame by frame.

## Why the hands get a separate check

A character can match the painting and still look stiff when the prop comes out of their hands. The [natural hands checklist](painted-character-3d/references/hands.md) starts at blockout. Relaxed palms face mostly toward the thighs, thumbs point forward and the fingers curl progressively toward the little finger. The assistant checks both hands throughout the full turn, close up and at game scale, then verifies that reaching, gripping and releasing still work. Existing approved grips stay separate from the relaxed pose.

Thumbs and fingers must keep their natural size. The workflow measures each digit against the palm and checks how much remains visible in profile after posing and export. A thumb can look cut short even when its bones are unchanged. The assistant checks the pose and skin deformation before accepting the result.

The [paint and outline review](painted-character-3d/references/review.md#paint-and-outline-continuity) checks for color jumps and abrupt line-weight changes across joints in close-ups, at game size and in motion.

A [four-view hand sheet](painted-character-3d/references/hands.md#four-view-proportion-sheet) shows the back, thumb side, little finger side and palm at the same scale. Comparing these views at blockout and after export helps catch a flat palm or a thumb that disappears in profile.

The [hand shape checks](painted-character-3d/references/hands.md#finger-taper-and-webbing) look for fingers that stay the same thickness from base to tip, ink seams across knuckles and pinching between fingers. Finger fullness follows the individual’s build and hand references. When fingertip shape changes, the workflow checks nail coverage again in motion.

The [fingernail guide](painted-character-3d/references/nails.md) covers adult and child proportions, natural trims, manicures, Blender modeling and YouTube demonstrations. The approved design determines nail shape and grooming. Each nail must fit its own fingertip and stay attached through a turn and a grip.

For a finished character, try “Use the painted-character-3d nail guide on this character. Refine only exposed fingernails. Preserve the hands, animation and approved design. Compare matching close-ups and check the full turn and prop contacts after export.”

## Check the bare head and every attachment

Inspect [skull width, depth and height](painted-character-3d/references/model.md#separate-skull-depth-from-hair-volume) with the hair hidden. Check the [ear attachment and tilt](painted-character-3d/references/model.md#place-each-ear-on-the-skull) in profile, then the distance from the scalp from above and behind. Restore the hair and accessories. Check what remains visible from the front and during a head turn. Preserve the approved front except for [explicitly authorized corrections](painted-character-3d/SKILL.md#authorized-anatomy-corrections).

[Compare in both directions](painted-character-3d/references/overlay.md#two-way-comparison) to find missing parts and invented details. Count repeated pieces and follow each connector to both ends. Check whether every [fold rises or recedes](painted-character-3d/references/overlay.md#verify-relief-and-retest-the-assembly). Repeat the check on the assembled model after every fix.

## Run the overlay helper yourself

The written workflow can use an image editor. For reproducible comparisons, the included script uses Python 3 and Pillow. Run these commands from the repository root on macOS or Linux. Substitute your own image paths.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install Pillow
python painted-character-3d/scripts/overlay.py --view front original.png render.png checks/v1
```

Use **same-size, aligned sRGB PNGs** with matching pose, camera, scale and floor. The script preserves the alignment you give it. It refuses unequal canvas sizes and requires a new output directory for each run. Use genuine transparent backgrounds for silhouette measurements.

| Output | How to read it |
| --- | --- |
| `pair.png` | Original on the left and render on the right. |
| `overlay.png` | A 50/50 blend. Doubled edges reveal misalignment or shape differences. |
| `difference.png` | Absolute color differences on neutral gray. Matching pixels are black. |
| `silhouette.png` | With usable alpha masks, red marks missing shape and cyan marks excess. |
| `metrics.json` | Mask overlap, pixel counts and mean RGB error on shared foreground when available. |

To inspect a region, append `--crop 100 80 350 310` and choose another output folder. These example coordinates select the same rectangle in both images, measured from the top left with the right and bottom boundaries excluded. Use `--threshold` to change the alpha cutoff from 128. Keep it consistent across revisions.

For a character build or likeness revision, the [refinement loop](painted-character-3d/references/overlay.md#refinement-loop) uses **99.5% front silhouette overlap (IoU)** as the default numerical threshold. A [documented, user-authorized source correction](painted-character-3d/references/overlay.md#source-error-review) may justify accepting a lower raw score for one model. Record it as an exception and keep the original measurement. Only the registered front is scored. Never trace, overlay, fit or score side, oblique or rear guides. The assistant keeps correcting and rendering, changes approach if progress stalls and tracks the best version with a persistent goal where available or local notes otherwise. A blocked or unmeasurable view stays incomplete. Face, paint, hand detail and movement still need visual review.

**A score cannot approve a model.** A silhouette can overlap perfectly while the eyes point in different directions. Inspect the actual images and motion. The helper only compares two images and cannot judge hidden geometry or certify likeness.

## Use side and back pictures as a guide

The character has to look like the pictures all the way around. That's different from matching each picture. Pictures of the sides and back help a lot, but they never agree with each other perfectly. A model that tries to copy every one of them ends up changing its shape or paint as it turns, so it jumps from picture to picture and tears when it moves. The skill builds [one solid model](painted-character-3d/references/side-views.md) with one shape and one paint, and takes from each picture what it shows best. Keep the approved front fixed except for changes you authorize. The two sides and the back guide the profile, hair, clothes and body. Use halfway angles to catch errors in depth and attachment. The result should look like [one real 3D person](painted-character-3d/SKILL.md#the-goal-one-real-3d-person).

Two scripts help check this. They need Pillow and NumPy, and the first one needs ffmpeg to read a video.

```sh
python -m pip install Pillow numpy
python painted-character-3d/scripts/smooth_turn.py name-turn.mp4
python painted-character-3d/scripts/all_views.py pictures renders checks/sides
```

`smooth_turn.py` screens every frame of the turn, including the loop seam, for abrupt changes or holds. Inspect flagged transitions in context. It can't see a slow blend between two shapes, so watch the turn as well. `all_views.py` compares eight pictures with eight renders, named `000.png` to `315.png` in steps of 45. It writes unblended pairs to `sides.png` and a review checklist to `sides.json`. Inspect each pair visually and record any unresolved differences.

## Check a GLB revision locally

If a paint or UV edit accidentally changes the shape, the optional surface checker lists which meshes changed, disappeared or were added. Run it in the Python environment above.

```sh
python -m pip install numpy
python painted-character-3d/scripts/check_surface.py before.glb after.glb
```

Use uncompressed GLB 2.0 files with embedded triangle geometry and unique mesh names. The checker compares exact mesh-local triangle coordinates while allowing vertex reordering and duplicated seam vertices. Review the JSON report against the parts you meant to change. A clean result still needs a visual review of materials, normals, transforms, rigging and motion. See the [export checks](painted-character-3d/references/review.md) for limitations.

## What a finished presentation contains

Each complete delivery uses the character's name in place of `name`. The two required gray comparisons precede painting and are separate from final delivery. Unfinished visuals stay private unless requested or needed for a design decision. Label them as previews.

| Group | Files | Content |
| --- | --- | --- |
| 1 | `name-turn.mp4` | One full, smooth 360° revolution, always shown first |
| 2 | `name-1.png` and `name-overlay.png` | Matched side-by-side comparison and separate 50% overlay |
| 3 | `name-2.png` | Eight relaxed full-body views with empty hands |
| 4 | `name-3.png` | Expressions and close-ups of both hands in action |
| 5 | `name-4.png` | Signature action, relaxed carry and seated or supported rest |
| 6 | `name-5.png` | Lineup using approved scale references |
| 7 | `name-moves.mp4` | A character-specific performance at normal speed |

With additional reference angles, include a supplemental `name-sides.png` showing the available references beside their corresponding renders. Mark any missing angles. This sheet is additional to the eight core files.

Each video is **8 seconds at 60 fps**, with 480 rendered frames. The additional 24-angle inspection sheet is for internal review. The [presentation checklist](painted-character-3d/references/presentation.md) explains how to adapt the poses and props to different characters.
