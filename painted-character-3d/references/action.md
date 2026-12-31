# Travel, support and interaction

## Set the clock

Watch footage of the specific action at real speed and frame by frame. Log reference fps, first frame, support changes, releases, reversals and holds. Use seconds = (frame − first frame) / fps. Put extra poses inside those intervals. Record intentional changes to the approved rhythm. Use a fixed camera to distinguish character motion from camera movement.

Apply the [hand movement and contact checks](hands.md#movement-and-contact) throughout idle, walking, reach and release. Preserve active grips and keep the relaxed finger cascade through reversals.

## Walk from rest to a stop

1. Choose the first swing foot. Move weight toward the other support, begin forward travel and clear the foot. Follow one foot from contact to its next contact. Count two steps per full biped cycle.
2. For a typical heel-led walk, roll onto the sole with a yielding knee, pass the pelvis over support, rise as the opposite knee passes, lift the heel and pivot on the forefoot. Transfer load during brief double support. Release the toe last. Fold the swing knee, clear the floor, extend and slow before landing. Match footwear, task and species to footage.
3. Trace the belt in front and profile. Let weight travel across the supporting side and rise and fall with the leg. Counter the pelvis with the ribs, bring the opposite arm forward, soften elbows and let hands trail reversals. Adapt swing to loads. Keep the gaze stable. Vary pace gradually over several steps and through bends. Random per-step offsets can read as a limp.
4. Look into a planned turn and angle upcoming landings along the bend. For a late turn shorten travel and regain balance. Choose a consistent signed arc through a half turn. Route the free toe around the planted heel. Brake with a shorter step, absorb weight, close the free foot and let ribs and accessories settle.
5. For quadrupeds log each paw's stance and swing from footage of that gait. Follow scapular travel, spine, hocks and pad roll. Check diagonal or lateral support against the actual animal and speed before adding tail response.

## Keep phase and travel together

Use one displacement owner, controller or extracted root motion. Measure a full cycle's travel in the deployed coordinate system. Accumulate cycles by summing each ground increment divided by the local distance per cycle. For a painted slope, convert screen deltas through the floor mapping, accounting for foreshortening and local character scale. Remove camera scroll and zoom first. Compare authoring and runtime stride definitions. Plan actual landing positions for starts, turns and arrivals. Maintain phase across direction changes.

Mark heel, ball and toe on the visible sole. For each active pivot store the world point at plant, then log maximum tangential displacement and signed floor distance until its release. For moving supports use support-local coordinates. Switch pivots as the foot rolls. Compare lowest evaluated mesh points and boot clearance at passing. Both feet sliding suggests stride, scale or double travel. A single drifting toe suggests pivot timing. Fix swing clearance during flight.

## Rise, grasp and release

- Mark the final supported frame separately for seat, knee, palm and foot. For a low rise establish a brace or bring a foot underneath, carry the chest over support, extend hips and knees together and stabilize. Reverse with control for sitting. Check belly, belt, tools and thighs in profile. For crawling log each diagonal transfer and test the loaded shoulder over the palm.
- Mark the actual prop surface and contact normal. Approach with the palm oriented and fingers opening. Close onto opposing faces as the wrist slows. Hold briefly on the support before lifting. Match incoming free pose to the IK target before blending. Match outgoing pose and velocity on release. Keep the grip transform relative to the hand during transport.
- For a compressible prop, pin the floor point independent of image padding, shadows or center. Transform grip targets with the deforming surface. At release sample the evaluated held transform and velocity, then start free motion there. Test the lowest rotated rim, handle or body against the floor. Track any state change per hand at actual contact.
- Separate attention, commitment and recovery. Test a long idle, turn away, refusal without reaching, repeated input, interruption and return to the selected target. Keep action time separate from edit time across inserts. Put poses on both sides of a cut in the same floor coordinates. Check the last held frame, first free frame and immediate neighbors.
