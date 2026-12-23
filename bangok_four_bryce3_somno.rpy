label bangok_four_bryce3_somno_decide:
    menu:
        "I might be thinking about how I'll wake up.":
            $ renpy.pause (0.5)
        "Yeah.":
            jump bangok_four_bryce3_somno_decide_return

    Br flirty "Oh? Anything you want to share?"

    menu:
        "If I wake up horny, would you mind helping me relieve that?" if False:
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
            jump bangok_four_bryce3_somno_mc_top

        "I wouldn't mind waking up getting fucked.":
            $ renpy.pause (0.5)
            Br laugh "All that sex, and you're thinking about more already?"
            c "Well, I can't suggest it if I'm not awake yet."
            $ renpy.pause (0.5)
            Br brow "Oh, hang on... sex with you still asleep?"
            $ renpy.pause (1.0)
            Br stern "I'm not sure about that."
            Br brow "You know I'm a lot bigger than you. I wouldn't want to wake you up hurting you, if I'm doing it wrong..."
            menu:
                "Maybe you're right.":
                    c "Just forget I said anything."
                    Br "Fine by me."
                    jump bangok_four_bryce3_somno_decide_return
                "I ask you because I don't mind.":
                    pass

            c "I know you're not going to hurt me on purpose."
            c "Besides, chances are you end up waking me up to a sexy morning before you're even in."
            Br smirk "When you put it that way, you almost make it sound like a challenge."
            if bangok_four_bryce3_store.protection == True:
                c "A challenge to use me however you'd enjoy. With protection."
                Br laugh "With protection. Sure."
            else:
                c "A challenge to use me however you'd enjoy."
                Br flirty "Deal."
            m "Pressed as we are against each other, it's impossible to hide my rising heart rate at the thought of the coming morning."
            jump bangok_four_bryce3_somno_mc_bottom

        "Just feeling very comfortable.":
            $ renpy.pause (0.5)
            jump bangok_four_bryce3_somno_decide_return

label bangok_four_bryce3_somno_mc_top:
    Br "Well, good night, then."
    c "Good night, Bryce."
    stop music fadeout 2.0
    $ renpy.pause (2.5)
    jump todo_out_of_content_bangok_four_bryce3_somno

label bangok_four_bryce3_somno_mc_bottom:
    Br "Well, good night, then."
    c "Good night, Bryce."
    stop music fadeout 2.0
    $ renpy.pause (2.5)
    jump todo_out_of_content_bangok_four_bryce3_somno

label todo_out_of_content_bangok_four_bryce3_somno:
    play sound "fx/system3.wav"
    menu:
        s "Out of content. Rollback and save, or prepare to be dumped back at character select."
        "Character select":
            pass
    jump bangok_four_bryce3_somno_end
