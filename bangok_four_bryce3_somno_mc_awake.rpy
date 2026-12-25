# MC-awake side scenes: the MC plays with a sleeping Bryce on the couch.
#
# Design rules:
#   - Anything that gets Bryce off wakes him up.
#   - Everything else doesn't.
#   - The player may leave at any time without waking him, but owes him a
#     finish (the "handjob debt") in the morning scene.

init python in bangok_four_bryce3_somno_mc_awake_store:
    # Bryce's state. The activity hub gates on this.
    # 0: "soft"      - flaccid, dick not reachable
    # 1: "hard"      - dick out, not near the edge
    # 2: "throbbing" - close to the edge
    bryce_state = 0

    # Did the MC get off during all this?
    mc_came = False

    # Supplies details. Hard to fuck with a dragon without lube.
    supplies_found = False # Whether the player located Bryce's supplies
    bryce_condom = False # Whether the player put a condom on Bryce
    mc_condom = False # Whether the player is wearing a condom
    finger_condom = False # Whether the player is wearing a condom on their hand/arm for fisting

    # Which finish woke him (for wake-scene variance). One of:
    #   None, "handjob", "blowjob", "fisting", "mc_powerbottom"
    wake_cause = None

    # One-shot activity flags, so teases don't repeat verbatim.
    finger_teased = False   # prostate exploration done; unlocks fist climax
    ass_fucked = False      # MC fucks Bryce's ass (non-climaxing, satisfies MC)
    slit_fucked = False     # docking: MC fucks Bryce's slit (non-climaxing, satisfies MC)

    # Cowgirl details
    cowgirl_hole = None     # "anal" or "vaginal"

    # Cum details
    bryce_chest_mess = None # Whose cum is on Bryce's chest, if any: "mc" or "bryce"
    mc_face_mess = False # If Bryce came on the player's face, e.g. handjob

    # How many times the player has re-entered the hub after a non-climaxing
    # activity, for pacing/variation lines if needed.
    hub_loops = 0

label bangok_four_bryce3_somno_mc_awake:
    $ renpy.pause (0.5)
    Br laugh "All that sex, and you're thinking about more already?"
    c "I just wanted to ask now, in case you weren't awake yet."
    $ renpy.pause (0.5)
    Br stern "Oh, hang on... If I'm still asleep?"
    $ renpy.pause (1.0)
    Br normal "Y'know, keep it to my lower half, I don't think I'd mind."
    Br laugh "Just don't make a mess on my couch, okay?"
    Br smirk "And if I wake up horny because of you doing that, you're fine with helping me finish?"
    c "Deal."

    # Basegame
    Br "Well, good night, then."
    c "Good night, Bryce."
    stop music fadeout 2.0
    # End basegame
    $ renpy.pause (2.5)
    # TODO: Flavor text about timeskip, slipping out from under Bryce's foreleg, seeing him still asleep.
    jump bangok_four_bryce3_somno_mc_awake_hub


# Activity hub. Loops until the player picks a finish (wakes him) or leaves.
# Deliberately a three-level structure: the top menu offers broad strokes,
# each of which expands into a submenu of concrete actions. Finishers live
# inside the submenus where they become available, not on the top level.
label bangok_four_bryce3_somno_mc_awake_hub:
    $ bangok_four_bryce3_somno_mc_awake_store.hub_loops += 1
    # TODO: ambient description of sleeping Bryce, varying on bryce_state
    #       and hub_loops so repeated laps around the hub don't read the same.
    menu:
        "Search for lube and stuff.":
            jump bangok_four_bryce3_somno_mc_awake_supplies_search

        "Play with him.":
            jump bangok_four_bryce3_somno_mc_awake_play_menu

        "Satisfy your growing erection." if bangok_four_bryce3_somno_mc_awake_store.hub_loops < 2 and bangok_four_playerhasdick == True and bangok_four_bryce3_somno_mc_awake_store.mc_came == False:
            jump bangok_four_bryce3_somno_mc_awake_self_menu

        "Satisfy your stiff erection." if bangok_four_bryce3_somno_mc_awake_store.hub_loops >= 2 and bangok_four_playerhasdick == True and bangok_four_bryce3_somno_mc_awake_store.mc_came == False:
            jump bangok_four_bryce3_somno_mc_awake_self_menu

        "Climb on to ride his dick." if bangok_four_bryce3_somno_mc_awake_store.bryce_state >= 1:
            jump bangok_four_bryce3_somno_mc_awake_ride_menu

        # --- Exit ---
        "Leave him to sleep.":
            jump bangok_four_bryce3_somno_mc_awake_leave

    jump bangok_four_bryce3_somno_mc_awake_leave


# Submenu: hands, mouth, fingers. Teases and finishers mixed together; the
# conditions do the gating so only what makes sense shows up.
label bangok_four_bryce3_somno_mc_awake_play_menu:
    menu:
        "Rub his slit to get his dick out." if bangok_four_bryce3_somno_mc_awake_store.bryce_state == 0:
            jump bangok_four_bryce3_somno_mc_awake_slit_rub

        "Work him by hand." if bangok_four_bryce3_somno_mc_awake_store.bryce_state == 1:
            jump bangok_four_bryce3_somno_mc_awake_handjob_tease

        "Suckle his tip." if bangok_four_bryce3_somno_mc_awake_store.bryce_state == 1:
            jump bangok_four_bryce3_somno_mc_awake_blowjob_tease

        "Finish him by hand." if bangok_four_bryce3_somno_mc_awake_store.bryce_state == 2:
            jump bangok_four_bryce3_somno_mc_awake_handjob_finish

        "Finish him by mouth." if bangok_four_bryce3_somno_mc_awake_store.bryce_state >= 1:
            jump bangok_four_bryce3_somno_mc_awake_blowjob_finish

        "Finger his ass." if bangok_four_bryce3_somno_mc_awake_store.finger_teased == False:
            jump bangok_four_bryce3_somno_mc_awake_finger_tease

        "Something else.":
            pass

    jump bangok_four_bryce3_somno_mc_awake_hub


# Submenu: male MC only. Both activities satisfy the MC without waking Bryce.
label bangok_four_bryce3_somno_mc_awake_self_menu:
    # TODO: flavor text of getting in position to fuck him
    menu:
        "Fuck his slit.":
            jump bangok_four_bryce3_somno_mc_awake_slit_fuck
        "Fuck his ass.":
            jump bangok_four_bryce3_somno_mc_awake_ass_fuck
    jump bangok_four_bryce3_somno_mc_awake_ass_fuck


# Submenu: cowgirl finishers. Hole choice happens here
label bangok_four_bryce3_somno_mc_awake_ride_menu:
    if bangok_four_bryce3_somno_mc_awake_store.supplies_found == False:
        m "Seeing his thick girth sticking up, there for me to play with, I think about how fun and dirty it would be to have it inside me."
        m "Then I grimace, thinking about how tight a fit it's going to be."
        c "(I really shouldn't do that without lube.)"
        jump bangok_four_bryce3_somno_mc_awake_hub

    # TODO: Flavor text of climbing onto his lap, feeling his dick behind you

    if bangok_four_playerhasdick == True:
        # Players with a dick only have an ass
        $ bangok_four_bryce3_somno_mc_awake_store.cowgirl_hole = "anal"
    else:
        menu:
            "Your wet lower lips.":
                $ bangok_four_bryce3_somno_mc_awake_store.cowgirl_hole = "vaginal"
            "Your ass.":
                $ bangok_four_bryce3_somno_mc_awake_store.cowgirl_hole = "anal"
    jump bangok_four_bryce3_somno_mc_awake_cowgirl


# ---------------------------------------------------------------------------
# Non-climaxing activities. None of these wake him; they only advance state
# or provide flavor. Each sets its one-shot flag and loops back to the hub.
# ---------------------------------------------------------------------------

label bangok_four_bryce3_somno_mc_awake_slit_rub:
    $ bangok_four_bryce3_somno_mc_awake_store.bryce_state = 1
    # TODO: rubbing the slit draws his dick out semi-hard. He murmurs or
    #       twitches but stays under. State -> hard.
    jump bangok_four_bryce3_somno_mc_awake_hub


label bangok_four_bryce3_somno_mc_awake_handjob_tease:
    $ bangok_four_bryce3_somno_mc_awake_store.bryce_state = 2
    # TODO: careful handjob, deliberately short of the edge. He's hard and
    #       throbbing but still asleep. State -> throbbing.
    jump bangok_four_bryce3_somno_mc_awake_hub


label bangok_four_bryce3_somno_mc_awake_finger_tease:
    $ bangok_four_bryce3_somno_mc_awake_store.finger_teased = True
    $ bangok_four_bryce3_somno_mc_awake_store.bryce_state = 2
    # TODO: fisting/prostate massage
    jump bangok_four_bryce3_somno_mc_awake_hub


label bangok_four_bryce3_somno_mc_awake_ass_fuck:
    $ bangok_four_bryce3_somno_mc_awake_store.ass_fucked = True
    $ bangok_four_bryce3_somno_mc_awake_store.mc_came = True
    # TODO: MC spreads his hindlegs and fucks Bryce's ass. Explicitly *doesn't*
    #       tip Bryce over the edge. The MC gets his own release here;
    #       no state change to Bryce (or optionally nudges a soft Bryce to hard).
    jump bangok_four_bryce3_somno_mc_awake_hub


label bangok_four_bryce3_somno_mc_awake_slit_fuck:
    $ bangok_four_bryce3_somno_mc_awake_store.slit_fucked = True
    $ bangok_four_bryce3_somno_mc_awake_store.mc_came = True
    # TODO: docking. MC squeezes his dick into Bryce's genital slit to his own
    #       release. Doesn't wake Bryce. Will move Bryce from soft to hard or
    #       hard to throbbing
    jump bangok_four_bryce3_somno_mc_awake_hub


# ---------------------------------------------------------------------------
# Finishers: these wake him. Each sets wake_cause, resolves Bryce's climax,
# and falls into the shared wake scene.
# ---------------------------------------------------------------------------

label bangok_four_bryce3_somno_mc_awake_handjob_finish:
    $ bangok_four_bryce3_somno_mc_awake_store.wake_cause = "handjob"
    # TODO: the promised finish. Ride it out; he comes around shortly after
    #       cumming all over himself or the player or in a condom.
    jump bangok_four_bryce3_somno_mc_awake_wake


label bangok_four_bryce3_somno_mc_awake_blowjob_finish:
    $ bangok_four_bryce3_somno_mc_awake_store.wake_cause = "blowjob"
    # TODO: blowjob finish. Available even from "hard"
    jump bangok_four_bryce3_somno_mc_awake_wake


label bangok_four_bryce3_somno_mc_awake_fist_climax:
    $ bangok_four_bryce3_somno_mc_awake_store.wake_cause = "fisting"
    # TODO: prostate climax through anal fisting. Cums on himself.
    jump bangok_four_bryce3_somno_mc_awake_wake


label bangok_four_bryce3_somno_mc_awake_cowgirl:
    # cowgirl_hole is already set by the ride menu ("anal" or "vaginal").
    # TODO: powerbottom him. Player can't take him all the way in this position,
    #       so persistent.bangok_knot gets a bit of flavortext and nada else.
    $ bangok_four_bryce3_somno_mc_awake_store.wake_cause = "mc_powerbottom"
    jump bangok_four_bryce3_somno_mc_awake_wake


# ---------------------------------------------------------------------------
# Shared wake scene. One generic wake that references wake_cause for its
# opening variance, then converges.
# ---------------------------------------------------------------------------

label bangok_four_bryce3_somno_mc_awake_wake:
    # TODO: wake variance on wake_cause -- how he surfaces differs whether
    #       he was mid-handjob, fist-climaxing, or getting powerbottomed.
    #       Then converge: post-climax dialogue, cleanup, the "don't make a
    #       mess on my couch" callback.
    jump bangok_four_bryce3_somno_mc_awake_morning


# ---------------------------------------------------------------------------
# Exit without waking him. Sets the debt; the morning scene collects it.
# ---------------------------------------------------------------------------

label bangok_four_bryce3_somno_mc_awake_leave:
    # TODO: MC slips out. If bryce_state was "hard"/"throbbing" when the
    #       player left, note it here -- the morning debt scene should
    #       acknowledge he's already half-hard
    jump bangok_four_bryce3_somno_mc_awake_morning


# ---------------------------------------------------------------------------
# Morning scene. Shared tail for both the woken path and the debt path.
# ---------------------------------------------------------------------------

label bangok_four_bryce3_somno_mc_awake_morning:
    if bangok_four_bryce3_somno_mc_awake_store.bryce_state > 0 and bangok_four_bryce3_somno_mc_awake_store.wake_cause is None:
        # TODO: Bryce wakes; the debt is collected.
        pass
    else:
        # TODO: post-wake morning afterglow. No debt.
        pass

    jump todo_out_of_content_bangok_four_bryce3_somno
