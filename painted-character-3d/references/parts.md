# Which parts of a character should be separate?

Use this map at planning, in gray, before paint and again on the exported model. Follow the approved design and the existing front and profile rules. Work only in the requested scope. For a revision, inventory the changed region and every neighbor it relies on. Flag unrelated findings separately.

An isolated part shows its geometry. Test movement and removal to establish how the part behaves. Document examples with generic diagrams. Keep production renders, model names and measurements in private project notes.

## Decide by behavior

Ask what has to stay together, what can move relative to it, what can leave the character, and what the camera sees in each state. Sketch the most demanding pose and a missing-item state before assigning meshes.

| Question | Decision for the editable model | Evidence to keep |
|---|---|---|
| Does a continuous surface stretch across this joint or expression? | Keep that skin continuous. Give each moving region its own weights, control or corrective shape. Model the folds, silhouette and depth. | Isolated bend and twist, then a combined pose with no seam, collapsing joint or sliding detail. |
| Is there another physical surface, opening, or a part that slides or pivots? | Build distinct geometry with thickness and clearance. A fixed trim may share its host object. Give an independent rigid part its own pivot. A flexible layer can share the skeleton and have its own weights. | Hide the host. Inspect the facing surfaces, inside and back. Move one while holding the other fixed. |
| Can this be removed, swapped, handed over, broken away or independently hidden? | Give it a stable ID and selectable assembly with its own transform or skinned state, controllable separately in the target. Keep the revealed surface. Assign each fastener to the carrier or to the moving item according to what actually comes away. Split again wherever actions differ. | Remove only this item. Show the exposed area, item from behind, transfer with the character still moving, and return. A visibility switch alone proves only visibility. |
| Is it just a printed or colored mark? | Keep pigment on the supporting material. If it changes the silhouette, creates a lip, catches light as a raised part or can peel, model that structure first. | Disable all paint, normal maps, outlines and decals. Every physical feature still reads. Restore paint and check that the mark travels with its support. |

Apply the questions from the largest assembly down to its smallest functional part. A hand can contain five individually controlled fingers on one surface. One removable glove can be made of several meshes. A belt can stretch while its buckle stays rigid and its tools detach. A separate material, UV island, vertex group, bone, object name or color ID alone proves none of these behaviors.

## Build in order

![Top view of a torso with two independently removable layers.](parts/layers.svg)

1. **Map the use cases.** List the actions, wardrobe combinations, hidden surfaces, camera distances and target engine. Preserve approved versions. For each side and repeated item, start a row in the [part record](parts-checks.md#part-record). Separate current facts, intended behavior and unknowns.
2. **Block the supports.** Construct the gray head first. Fit temporary pivots and test working eyes, lids and jaw immediately. Then build the body beneath the clothing, with the real joint centers, hands and feet. Loose sculpting blocks are useful. Resolve the joins before approving the deformation mesh.
3. **Fit outward.** Add inner layers, outer layers, mounts, then carried objects. At each layer test the underlying surface alone, isolated item, assembly and return. Include partly worn states where required. Preserve the head-first and full-body gray reviews in [the workflow](../SKILL.md#workflow).
4. **Prove each relationship.** Read the relevant rows below as you work. Run the [construction checks](parts-checks.md) on actual geometry. Record exact controls and evidence. Hold dependent work for missing geometry, unknown attachments or failed tests. A good front outline cannot resolve a structural failure.
5. **Preserve behavior through export.** Keep one editable source with the full construction. Optimize a copy. Only combine parts if you can still perform each required action in the runtime. Recheck after reimport, including any hidden-body masks and rigid attachments.

## Face and scalp

![A forward gaze, a side glance and a blink share fixed lid corners and a centered globe.](parts/aim.svg)

The cheek and chin can share skin. Each eye needs its own aim. Test the jaw with lip controls at rest, then test a smile with the jaw still.

| Area | What to construct | How to drive and check it |
|---|---|---|
| Skull, forehead, temples, brow ridge, sockets, cheek pads | One continuous deforming surface by default. Give each plane true volume. Build a separate internal skull object only if the design or performance needs it. | Brow up on one side, frown, squint, cheek puff and smile. The cheek lifts the lower lid without pulling the whole eye. |
| Nose and nostrils | Flow bridge, tip, wings, septum and nostril returns into the face. A stylized separate nose is valid with a stable, blended root and a modeled underside. | Inspect from below and at both obliques during a sneer and smile. Avoid a moving seam across the bridge or a flat painted hole. |
| Ears | Model the rim, bowl, folds, lobe and attachment. Join to the head or fit a separate ear into the root. Separate hinged ears or removable devices. | Check front thickness, back of root and jaw clearance. Animate any ear motion without separating the root. |
| Eyes one per side | Seat a complete globe in each socket with a center pivot. Keep iris and pupil on the curved eye. They can share a material or be fitted geometry. A separate cornea is useful when optics require it. | Aim the eyes at a common target. Rotate about each center. For exaggerated oval eyes, test rotation before the flattening deformation and preserve the intended envelope in the engine. Avoid double transforms. |
| Upper and lower lids, corners, tear line | Provide actual upper and lower margins, their thickness, folds and return into skin. Integrated loops are the default. Fitted stylized lids need stable corner attachment, the same closure and their own control. | Follow [lid rows and gray tests](rig.md#test-motion-in-gray). Check left, right, up, down, near focus and full blink. Moving a globe must leave the lid corners seated. |
| Brows, lashes, beard, moustache | Sculpt the underlying flesh. Raised hair has separate growth regions or geometry following those surfaces. Match the motion of brow skin, lid edge, upper lip or chin. | Lift one brow, blink, curl the lip and turn the jaw. No lash across the pupil, floating brow or beard pulling on teeth. |
| Jaw, cheeks, chin, lips | Put the hinge under the skin. Keep chin and jawline continuous. Build upper and lower lip volumes with a rim, inward turn, corners and oral lining. Integrate with the face or fit a sealed stylized assembly. | Open the jaw alone. The lower lip and chin follow the jaw, the upper lip remains supported by the upper face. Use separate expression controls for lip roll, smile, purse and lip seal. |
| Oral cavity, gums, teeth, tongue | Join or closely fit the lining to the lip rim around the opening. Separate the upper and lower dental arches when both are present. Each row can move as one unit. Keep teeth stable during lip movement unless a deliberate dental pose is part of the design. Give a loose tooth its own control. Fit a tongue with an anchored base and movable tip. | Upper teeth follow the skull, lower teeth follow the jaw. Test speech, open vowel, lip closure and tongue lift from below. Keep intentionally concealed parts concealed. Record any absent row and whether upcoming actions need it. |

See [facial depth](face-profile.md), [ear attachment](model.md#place-each-ear-on-the-skull) and [the combined performance test](rig.md#facial-performance-test). Preserve intentional anatomy such as a missing eye, beak, mask or artificial jaw.

## Hair and headwear

![An anchored hair lock trails a moving scalp and then settles.](parts/lock.svg)

- Separate scalp support, hair coverage, major locks and loose tips by function. Build a complete bare head first. Fit roots to the moving scalp. Distinguish the inner mass from outer clumps and freely moving ends. Use separate controls for groups that lag differently. Keep tied sections, hairpins and neighboring roots fixed where the design anchors them. A mesh per strand is unnecessary.
- Bind short fur to the skin underneath. Give silhouette tufts, whiskers, braids and long strands appropriate guides or chains. Test the jaw, ears, nape and shoulders before adding dynamics. Keep the bend near the root small. Let neighboring tips settle at slightly different times.
- Give a hat, glasses, wig, patch, headset or mask its own thickness, seating surfaces and attachment. Hinged temples and moving ornaments need independent pivots. For headwear removal, preserve full hair and the compressed state. Test the transition with hair collisions active and check ears, brows, lenses and lashes. See [hair](hair.md).

## Torso and limbs

![Elbow pivots under unbroken skin with loops for compression and extension.](parts/bend.svg)

For a dressing or playable character keep a complete, poseable neutral body in the source. Include what opening a jacket, pulling a glove or changing shoes could reveal. Keep hidden areas simple and appropriate to the design. Clothing can conceal geometry in the runtime. Restore the correct skin regions for every state. A permanently covered background figure may use a reduced body when its brief permits it. Document missing regions and keep accurate joint landmarks. Preserve any deliberately detachable anatomy. A deliberate costume change includes the back and underside of the replacement pieces and the skin that becomes visible.

| Area | Skin and controls | Stress test |
|---|---|---|
| Head base, neck, throat, shoulders | Continue skin into upper chest and back. A swappable head needs a repeatable neck join with matching rings, rest positions, normals and deformation. Provide head, neck, chest and clavicle controls. | Nod, turn and lift one shoulder. Check under the jaw and behind the collar with hair hidden. |
| Rib cage, chest, abdomen, waist, back | Distinct masses on a continuous torso. Use spine, ribs and pelvis controls. Use local secondary motion for soft tissue only when it serves the action. | Breathe, reach, bend and twist. Test both stretched and compressed sides. Check the belt and garment clearance. |
| Shoulder, armpit, upper arm | Carry skin from chest and back over the shoulder into the arm. Fit the clavicle and upper arm independently. Keep the armpit fold clear. | Reach across, overhead and behind. The shoulder blade region follows without a torn armpit or detached shoulder cap. |
| Elbow, forearm, wrist | Keep skin continuous around the elbow tip and inner crease. Distribute twist down the forearm. Do not cut an organic elbow into rigid cylinders. | Deep bend plus palm-up to palm-down rotation. Inspect loss of volume, sleeve folds and wrist alignment. |
| Palm, thumb, fingers | Continue exposed wrist into palm, thumb mound, webs, pads and fingers. Shape the palm arch. Control each finger chain and thumb opposition. Fit nail plates to individual beds on the end segments. | Show empty hands, spread, fist, pinch, weighted grip, floor support and release. Check both sides and every nail. See [hands](hands.md) and [nails](nails.md). |
| Pelvis, seat, hip, groin | Continue torso into both thighs. Keep distinct hip centers, soft seat transitions and the crease beneath each side. | Sit, crouch, step high and kneel. Inspect the underside, outer seat and waist in profile and behind. |
| Thigh, knee, shin and calf | Shape the kneecap, back-of-knee fold and calf on continuous skin. Control hip, knee and ankle separately. Reserve space for compression. | Check a loaded step, deep kneel and rise. Inspect both kneecaps and the fold against the calf. |
| Ankle, heel, foot and toes | Continue leg into heel, arch and ball. Shape toe roots and individual visible toes. Give the foot its roll pivots. Separate toe controls according to use. | Plant, pivot, lift heel, roll through the ball and release. Check underfoot and toe contact with and without footwear. |

For a prosthetic, robot or armor, split rigid shells at actual hinges, sliding joints and service seams. Model pins, sockets, travel stops and what is exposed at the limit. Weight flexible seals and cables between rigid mounts. For animals, preserve continuous skin across the species' actual joints, then fit pads, claws, horns, ears, tail, fur and removable tack by the same movement tests.

## Clothing and equipment

![A neutral hand inside a glove, with a pulled cuff, and after glove removal.](parts/fit.svg)

**Gloves.** Keep the full underlying hand or designed replacement. Fit a separate glove per side with a real cuff opening, inside rim, thumb and finger volume. Follow the skeleton while worn. To show a tug, hold the hand still and move the fabric from the contact point, with folds and a limit. Reveal the underlying wrist, sleeve, liner or prosthesis before a gap opens. For full removal, continue until the fingers clear, then transfer a complete free glove with its final shape. Test tug, release, hand opening and re-dressing individually.

![A sectional foot, an empty shoe and a fitted shoe reveal two contact surfaces.](parts/sole.svg)

**Footwear.** Keep socks and shoes independently wearable when they can change. Construct an opening, upper, tongue or shaft, lining, footbed, sole, heel and closure as the design requires. Parts that move together may form one assembly. Separate flaps, loose laces, removable spurs and moving plates. Check heel and ball against the actual inner footbed separately from sole-to-floor contact. See [footwear checks](model.md#foot-and-shoe-contact).

**Garments.** Give each changeable item a selectable layer. An undershirt that can be exposed must continue under the jacket. An insert at the collar alone fails that state. A sewn sleeve can share the jacket surface. A detachable sleeve needs its own finished ends. Form real neck, wrist, waist and ankle openings, backs, hems, cuffs and folded collars. Give a working pocket a mouth, lining and clearance for the hand. Separate moving flaps, buttons that undo, zipper pulls, ties and dangling cloth. Stitched patches follow the fabric. Peelable patches need a finished underside. Shape raised stitches and folds in gray. Leave dyes and printed patterns on the cloth.

**Belts and tools.** Wrap the band around the waist with inside and outside faces, edges, fastening and a stable print layout. Separate rigid buckle, bendable strap, hanging ends, holsters, tools and moving mechanisms by their actions. Check the spacing of any woven or printed pattern during a twist, crouch and walk. Prevent either thigh from dragging the whole band. For sliding mechanisms, check the guides, clearance and stops throughout travel.

![A camera lifts off a platform. The mounting base stays behind.](parts/release.svg)

**Attachments.** Identify which hardware stays and which travels. A camera can lift off a tripod while its base remains on the stand. A pin integral to a badge travels with it. Keep the removable unit together, including rear, underside and edge details. Set separate pivots for the mount, grip and any moving mechanism. Keep earrings, chains, cap straps, loose trim and secondary motion subordinate to the right support. Run the [release and return procedure](parts-checks.md#release-and-return).

Use [the research notes](parts-sources.md) for worked examples and tradeoffs. Record dimensions, exceptions, screenshots and timing in the character's own notes.
