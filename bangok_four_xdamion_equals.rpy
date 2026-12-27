# Damion and the player have just entered Damion's lab. Damion locked the door.
# It's a proper chemistry-looking lab with black work surfaces and off-blue cabinets,
# along with various pieces of equipment for microbiology.
# They're here to blow off steam in commiseration over their crap jobs.
# And by blow off steam (given this mod) obviously they're going to be fucking.

init python in bangok_four_xdamion_store:
    breasts_allowed = True
    cervpen_allowed = False
    protection_asked = False
    stripped = False


label bangok_four_xdamion_equals_fuck:
    Dm arrogant bangok "I don't want to make too many assumptions about your species."
    Dm "But I assume you need to remove some of those layers for us to do this?"
    if bangok_four_playerhasdick == False:
        jump bangok_four_xdamion_equals_fuck_femaleplayer
    else:
        jump bangok_four_xdamion_equals_fuck_maleplayer

label bangok_four_xdamion_equals_fuck_maleplayer:
    menu:
        "Strip.":
            $ renpy.pause (0.5)
            $ bangok_four_xdamion_store.stripped = True
            play sound "fx/undress.ogg"
            m "I stripped off my clothes, dumping them on the floor, showing Damion my naked body and hardening erection."
        "Just the dick.":
            $ renpy.pause (0.5)
            $ bangok_four_xdamion_store.stripped = False
            play sound "fx/undress.ogg"
            m "I opened just enough to let my cock spring free, giving it a pump to encourage my hardening erection."
            c "Depending on what we're doing, we don't need much more than this, right?"

    Dm face bangok "..."
    m "Damion looked at my erection with an annoyed expression."
    c "What?"
    Dm normal bangok "I don't usually seek out men."
    Dm face bangok "I didn't know what to expect."
    Dm normal bangok "But I should have assumed from your eagerness."
    c "Are you saying you don't want to?"
    Dm face bangok "No."
    Dm normal bangok "I'm trying to set expectations. I want to get off, but I am not willing to stick my cock in your ass."
    Dm normal bangok "Suck me off and I'll be fine with you doing what you want after."
    Dm normal bangok "Does that work for you? Or should I get back to work?"
    label .workit:
    menu:
        "So you're fine with being fucked? But not fucking?" if bangok_four_xdamion_store.ass_offered == False:
            $ bangok_four_xdamion_store.ass_offered = True
            if persistent.bangok_cloacas == True:
                Dm face bangok "I'm perfectly happy to take the reproductive side of a cloaca to pound town."
            else:
                Dm face bangok "I'm perfectly happy to take a vagina to pound town."
            Dm normal bangok "It's the excratory side of a partner that I'm concerned about."
            Dm face bangok "I don't want their crap on my dick."
            Dm normal bangok "But if you don't care about that from mine, then I don't mind receiving there."
            jump .workit
        "What about protection?" if bangok_four_xdamion_store.protection_asked == False:
            $ bangok_four_xdamion_store.protection_asked = True
            if bangok_four_xdamion_store.ass_offered == True:
                c "If we get a condom on you, would that solve your concerns about giving anal?"
            else:
                c "Shouldn't we get condoms on?"
            Dm face bangok "You must not have seen many dragon cocks, then."
            Dm normal bangok "Mine isn't the most common style, which makes condoms that stay on {i}fucking expensive.{/i}"
            c "So... you don't have any condoms?"
            Dm normal bangok "Not any that fit me. Nor you, for that matter. Not in here."
            jump .workit
        "I'm not sure I want to do this.":
            $ renpy.pause (0.5)
            Dm face bangok "Really? You came in here, shoved your dick in my face, and you're going to back out now?"
            menu:
                "Without protection, not happening." if bangok_four_xdamion_store.protection_asked == True:
                    $ renpy.pause (0.5)
                "It's just... not the right time.":
                    $ renpy.pause (0.5)
                "You're just... too much.":
                    $ renpy.pause (0.5)

            Dm "Tch. For fuck's sake. I've got work to do."
            if bangok_four_xdamion_store.stripped == False:
                Dm face bangok "Get out."
                play sound ["fx/door/hallwaydoor.ogg", "fx/door/lock.ogg", "fx/undress.ogg"]
                scene black with dissolve
                m "I hastily put my dick away as Damion shoved me out the door."
            else:
                show damion normal bangok:
                    ypos 1.0
                    ease 0.5 ypos 1.8
                    ease 0.7 ypos 1.0
                    ypos 1.0
                with None
                m "Damion ducked down to the floor to grab my clothes, stuffing them into a pile and then shoving them at me."
                Dm face bangok "Get out."
                play sound ["fx/door/hallwaydoor.ogg", "fx/door/lock.ogg"]
                scene black with dissolve
                m "He shoved me out the door without time to dress, forcing me to hurriedly put my clothes back on in the corridor."
            jump bangok_four_xdamion_canon_interrogation_over
        "I'm up for blowing you.":
            jump todo_out_of_content_bangok_four_xdamion_equals

label bangok_four_xdamion_equals_fuck_femaleplayer:
    $ renpy.pause (0.5)
    play sound "fx/undress.ogg"
    m "I stripped off my top and its undergarments first, exposing my bare breasts to Damion and the slight chill of the lab air."
    Dm normal bangok "Hm. Mammaries. I suppose that makes sense."
    Dm arrogant bangok "I assume they're sensitive?"
    show damion normal bangok:
        zoom 1.3
        ypos 1.0
        ease 0.5 zoom 2.0 ypos 1.5
        zoom 2.0
        ypos 1.5
    with None
    m "He moved a little closer, clearly angling to fondle my chest."
    menu:
        "[[Let him.]":
            label .fondle:
            $ bangok_four_xdamion_store.breasts_allowed = True
            m "Damion cupped my breasts with his hands, feeling them up, before roughly running his scaly thumbs over my nipples."
            Dm "... surprisingly soft."
            m "He pinched one of my nipples, tugging and teasing, his claws digging in slightly."
            m "It was hard to resist making a noise at the stimulation."
        "They're very sensitive. Careful.":
            $ renpy.pause (0.5)
            jump .fondle
        "[[Lie that they're not sensitive.]":
            c "Not really, no. They're not sensitive. Definitely not worth touching."
            m "Damion cupped my breasts with his hands, feeling them up, before roughly running his scaly thumbs over my nipples."
            show damion arrogant bangok with dissolve
            m "Watching my face, he pinched one of my nipples, tugging and teasing, his claws digging in slightly."
            m "He smirked when I reacted."
            Dm "Uh huh. Sure."
            if persistent.bangok_balls == True:
                Dm "I'm going to be balls-deep in you in a minute. There's no need to lie to me."
            else:
                Dm "I'm going to be slit-deep in you in a minute. There's no need to lie to me."
            menu:
                "O-okay, they are sensitive.":
                    $ bangok_four_xdamion_store.breasts_allowed = True
                    $ renpy.pause (0.5)
                    m "You let a noise slip as he pinched again."
                    Dm normal bangok "Mm. That's what I thought."
                "[[Lie again.]":
                    $ bangok_four_xdamion_store.breasts_allowed = True
                    c "They're not. Let's move on."
                    m "Damion released my chest, but still smirked."
                    Dm "I'm sure you won't mind me playing with them a little later, then."
                "Stop.":
                    $ bangok_four_xdamion_store.breasts_allowed = False
                    m "I brushed his hands off my chest."
                    c "I'd rather you not play with those."
                    Dm face bangok "Fine."
        "Don't touch me there.":
            $ renpy.pause (0.5)
            if persistent.bangok_balls == True:
                Dm arrogant bangok "I'm going to be balls-deep in you in a minute. Are you really drawing a line at your chest?"
            else:
                Dm arrogant bangok "I'm going to be slit-deep in you in a minute. Are you really drawing a line at your chest?"
            menu:
                "[[Let him touch them.]":
                    $ renpy.pause (0.5)
                    jump .fondle
                "Are you going to respect me or not?":
                    $ bangok_four_xdamion_store.breasts_allowed = False
                    show damion face bangok
                    m "Damion looked at me, clearly annoyed, but he pulled his hands back."
                    Dm "Fine. But you'd better be ready for me down below, or this'll be a waste of time for both of us."

    show damion normal bangok with dissolve
    show damion normal bangok:
        ypos 1.5
        ease 0.5 ypos 1.6
        ypos 1.6
    with None

    m "His hands moved down to my hips, clearly eager to finish undressing me."
    menu:
        "Let him.":
            play sound "fx/undress.ogg"
            m "I held still as Damion stripped me of the rest of my clothing, leaving me completely nude before him."
        "Help him.":
            play sound "fx/undress.ogg"
            m "I reached out and helped Damion remove the rest of my clothing, leaving it on the floor in a pile."
        "Do it yourself.":
            show damion face bangok with dissolve
            m "I flicked Damion's hands away, then proceeded to remove my own clothing, leaving it in a pile on the floor."
            Dm "Tsk. Control issues, much? I thought you wanted this."
            c "At my own pace."
            Dm normal bangok "Whatever."

    show damion normal bangok:
        zoom 2.0
        ypos 1.6
        ease 0.5 zoom 1.3 ypos 1.0
        zoom 1.3
        ypos 1.0
    with None

    m "Damion stepped back to look at me as he gave his tapered length a few strokes, getting himself wet with his own pre."
    Dm arrogant bangok "Want to give this a taste first? Or let me bend you over something and get to what we both really want?"
    label .first_taste:
    menu:
        "What about protection?" if bangok_four_xdamion_store.protection_asked == False:
            $ bangok_four_xdamion_store.protection_asked = True
            c "Shouldn't we get a condom on you, first?"
            Dm face bangok "You must not have seen many dragon cocks, then."
            Dm normal bangok "Mine isn't the most common style, which makes condoms that stay on {i}fucking expensive.{/i}"
            Dm arrogant bangok "Much as I'll try, I also can't exactly stuff you with a clutch."
            Dm normal bangok "We established you're mammalian, which is at the very least a different species from me."
            c "So... you don't have any condoms?"
            Dm normal bangok "Not any that fit me."
            Dm arrogant bangok "So do you want to see what this tastes like, or do you want to get on with it?"
            jump .first_taste

        "I'm not sure I want to do this.":
            $ renpy.pause (0.5)
            Dm face bangok "Really? You came in here, stripped off all this stuff for me, and you're going to back out now?"
            menu:
                "Without protection, not happening." if bangok_four_xdamion_store.protection_asked == True:
                    $ renpy.pause (0.5)
                "It's just... not the right time.":
                    $ renpy.pause (0.5)
                "You're just... too much.":
                    $ renpy.pause (0.5)

            Dm "Tch. For fuck's sake. I've got work to do."
            show damion normal bangok:
                ypos 1.0
                ease 0.5 ypos 1.8
                ease 0.7 ypos 1.0
                ypos 1.0
            with None
            m "Damion ducked down to the floor to grab my clothes, stuffing them into a pile and then shoving them at me."
            Dm face bangok "Get out."
            play sound ["fx/door/hallwaydoor.ogg", "fx/door/lock.ogg"]
            scene black with dissolve
            m "He shoved me out the door without time to dress, forcing me to hurriedly put my clothes back on in the corridor."
            jump bangok_four_xdamion_canon_interrogation_over

        "You taste me first.":
            $ bangok_four_malepartners += 1
            $ renpy.pause (0.5)
            Dm face bangok "What?"
            c "If you want me to taste you, you can taste me first."
            c "Or is it not as fun when it's not all about you?"
            show damion normal bangok with dissolve
            $ renpy.pause (0.5)
            show damion arrogant bangok with dissolve
            m "For a moment he looked offended, then his expression changed."
            Dm arrogant bangok "Oh I'll show you a good time."
            hide damion with dissolve
            show crapannalab:
                ease 0.5 zoom 2.0 yanchor 0.0 ypos 0.0
            with None
            m "Damion pushed me roughly against a work surface, pushing my chest forward over it."
            m "For a brief moment, I worried he was about to bend me over and just take what he wanted."
            m "Instead, I felt his hands sliding down my legs as he got on his knees behind me."
            m "He parted my thighs, then pressed his mouth against my slit, kissing my folds before panting hot breath against my clit."
            Dm arrogant "Feel free to get off on my tongue. I'll be going to town on you when it's my turn either way."
            m "Then he hugged my legs and pressed his scaly snout between my thighs again, licking and tasting me."
            m "His rough scales chafed my sensitive skin rapidly, but his tongue was deceptively smooth and skilled."
            m "He probed all around my entrance before pushing inside, tasting me, lapping up my wetness."
            c "Nnngh...!"
            m "It was an intensely intimate sensation, especially as he tugged me closer to him by my legs, putting a bit more of my weight on his snout."
            m "His claws scratched lightly against my thighs, digging in enough to sting, but in a way that was clearly deliberate and added sparks of stimulation to the feeling of his tongue."
            m "He probed inside me again, sliding his tongue up and down my inner walls, lapping at my clit, teasing me in a way that made it clear he was going to keep going until I came."
            c "Nnngh... D-Damion..."
            menu:
                "Keep going...":
                    m "He didn't answer, instead moving a hand up one thigh to my now-dripping folds, slipping a rough, scaly finger inside next to his probing snout."
                    m "His finger found my clit while his tongue was still lapping at me, and he pinched and rubbed at the bud, stimulating me in a way that was rapidly becoming too much."
                    c "T-too much...!"
                    m "He didn't stop, but he did pull his finger out, raising that hand to grip my ass, teasing my skin with his claws."
                    m "Then he tugged me backwards again, pressing his snout further into my folds, and I finally broke."
                    play sound "fx/extinguish.ogg"
                    show white with dissolve
                    c "Nnnnngggghhhhhhh..."
                    m "I came hard, my thighs shaking, my whole body tensing up as I shuddered in Damion's grasp."
                    m "He pulled his snout out of me, licking his lips as he let the tremors in my legs pass."
                    hide white with dissolveslow
                    play sound "fx/undress.ogg"
                    m "Then, without a word, he stood and took hold of my hips with both hands."
                    menu:
                        "H-hang on...":
                            c "I-I need a second."
                            m "He bent over me, his belly against my ass, wet breathing hot against my back."
                            Dm face bangok "Sure. Here's a second."
                            $ renpy.pause (1.5)
                            Dm normal bangok "Second's over. Get ready."
                        "Fuck yes.":
                            m "I nodded, panting, still shaking slightly, my thighs weak."
                            c "Nnn... I'm... ready..."
                            Dm arrogant bangok "Good."
                "F-Fuck me, I'm ready.":
                    m "Damion's snout left my folds with a wet pop and one last flick of his tongue against one of my thighs."
                    Dm arrogant bangok "Good. Get ready."
                    m "He stood up, then took hold of my hips with both hands."

            jump .fuck

        "I'm up for a little oral.":
            $ bangok_four_malepartners += 1
            $ renpy.pause (0.5)
            show damion arrogant bangok:
                ease 0.5 zoom 2.4
            show crapannalab:
                ease 0.5 zoom 2.2
            with None
            $ renpy.pause (0.8)
            m "I sank to my knees, letting him step forward to put his length right up to my face."
            m "It already smelled of the musk of cum. His tapered length was glistening with his pre he'd smeared all over it."
            Dm "Mmm. I knew you were going to like this."
            m "I took one of his thighs and tugged him closer, opening my mouth to let his tapered tip slip inside."
            $ renpy.pause (0.3)
            show black with dissolve
            $ renpy.pause (0.5)
            m "As I began to explore with my tongue, I realized with some amount of surprise it almost felt like his tip was exploring back, his cockflesh malleable and motile, not hard and spongy like anything I'd experienced before."
            m "I suckled at his slit-juice-coated teat for a few moments, until I felt a different taste on my tongue -- sweet drops of fresh pre."
            $ renpy.pause (0.8)
            m "He pushed his length further into my mouth, the taste of his pre spreading on my tongue."
            Dm normal bangok "That's the stuff. Keep going."
            m "Impatiently, Damion took hold of my head, pulling my mouth further along his shaft."
            m "I gagged on the tip as it pressed against the back of my throat. His scaly claws dug slightly into my scalp."
            # Action menu: deepthroat, mouth only, pull out and proceed to next thing.
            menu:
                "Let him into your throat.":
                    m "I inhaled the thick scent of his crotch, getting some air before letting him push deeper."
                    m "Then I took him as far as I could manage, gagging on his shaft as it pressed into my throat."
                    m "Damion grunted, stroking his claws against my scalp, before pulling back, then pushing in again."
                    menu:
                        "Endure it.":
                            m "I endured it, letting him push his length into my throat, letting him have complete control."
                            m "I choked and gagged a few times, and he stopped when I seemed to be having trouble breathing, but he never pulled back far."
                            if persistent.bangok_balls == False:
                                m "It wasn't long before my nose was pressing into his scaly slit with each stroke, his sweet-smelling pre coating my tongue."
                            else:
                                m "It wasn't long before my nose was pressing into his scaly slit with each stroke, his balls hitting my chin, my tongue coated with his sweet-smelling pre."
                            m "Finally, after what felt like ages, he pulled out of my mouth, stroking his own length a few times with a satisfied groan."
                            show damion face bangok
                            hide black
                            with dissolve
                            Dm "Fuuuck, I hope your lower half's as good as your mouth. I'm going to enjoy filling you up."
                            jump .after_taste
                        "Pull him out.":
                            m "I tapped Damion's thigh to get his attention. He looked down at me, annoyed, but he pulled back, letting me take a few coughing gasps of air."
                            show damion normal bangok
                            hide black
                            with dissolve
                            c "Nn... That was... a lot..."
                            Dm "It's a shame you didn't take it all. But I won't complain."
                            jump .after_taste
                "Limit it to your mouth.":
                    m "I put a hand on Damion's thigh and pushed him back, keeping his shaft in my mouth, not letting him push further in."
                    Dm normal bangok "Tsk. Fine."
                    m "He pushed his length in and out of my mouth a few more times, stroking his claws against my scalp, before pulling out."
                    hide black with dissolve
                    Dm normal bangok "That'll do. If you don't want to take it deep, I won't force you."
                    jump .after_taste
                "Pull him out.":
                    m "I pulled back, pre and saliva bubbling at the corners of my mouth as I pushed his cock out of my mouth."
                    show damion face bangok
                    hide black
                    with dissolve
                    Dm "Come on. You're not even trying."
                    c "You said you wanted me to taste you, not let you throatfuck me."
                    Dm normal bangok "Hmph. Fine."
                    jump .after_taste

            label .after_taste:
            show damion normal bangok:
                ease 0.5 zoom 1.3
            show crapannalab:
                ease 0.5 zoom 1.2
            with None
            m "Damion stepped back from me, letting me get back to my feet."
            show damion arrogant bangok with dissolve
            show damion normal bangok:
                zoom 1.3
                ypos 1.0
                ease 0.5 zoom 2.0 ypos 1.5
                zoom 2.0
                ypos 1.5
            with None
            m "Then, to my confusion, he stepped up close to me again."
            Dm "Mind if I taste myself in that mouth of yours?"
            menu:
                "[[Let him kiss you.]":
                    c "Sure."
                    $ renpy.pause (0.5)
                    show black with dissolve
                    m "He pressed his scaly snout against my mouth, his tongue slipping inside, his lips firmly pressed against mine."
                    m "He was aggressive, but not rough, his tongue tangling with mine as he tasted himself on me."
                    if bangok_four_xdamion_store.breasts_allowed == True:
                        m "One of his hands moved up to squeeze my breasts, his claws tugging their sensitive flesh."
                    else:
                        m "One of his hands moved toward my chest then, as if thinking better of trying to fondle me, moved instead to my back."
                    m "Then his other hand slid down to my thigh, before sliding between us to touch my folds."
                    m "He pressed his fingers against my clit, rubbing, before pushing one of them inside me."
                    c "Nnn..."
                    m "I let out a surprised noise into his mouth, which he took advantage of to push his tongue further inside."
                    m "Then he broke the kiss, and the fingering, pushing me up against one of the lab's work surfaces."
                    scene crapannalab:
                        zoom 2.0 yanchor 0.0 ypos 0.0
                    with dissolve
                    m  "He bent me over it, taking hold of my hips as he pressed himself against my ass."
                    Dm arrogant bangok "Now we get to the real fun."
                "Can we just get on with it?":
                    $ renpy.pause (0.5)
                    Dm face bangok "Needy, aren't we?"
                    Dm arrogant bangok "You really have a problem with a kiss after sucking my cock?"
                    c "Can you stop focusing on yourself and get to what we'll both enjoy?"
                    Dm normal bangok "Whatever."
                    hide damion with dissolve
                    show crapannalab:
                        ease 0.5 zoom 2.0 yanchor 0.0 ypos 0.0
                    with None
                    m "Damion pushed me up against one of the lab's work surfaces, pressing himself against my back."
                    Dm normal bangok "Getting to the point, then."
            jump .fuck

        "Let's get right to it.":
            $ renpy.pause (0.5)
            pass

    Dm arrogant bangok "Don't let me hear you complaining about a lack of foreplay, then."
    hide damion with dissolve
    show crapannalab:
        ease 0.5 zoom 2.0 yanchor 0.0 ypos 0.0
    with None
    m "Damion pushed me up against one of the lab's work surfaces, pressing himself against my back."
    label .fuck:
    if persistent.bangok_inflation == True:
        Dm arrogant bangok "I'm going to bend you over this and make you look stuffed with a clutch. You ready?"
    else:
        if persistent.bangok_cervpen == True:
            Dm "I'm going to bend you over this and paint your cunt white. Maybe even your womb, too. You ready?"
        else:
            Dm "I'm going to bend you over this and paint your cunt white. You ready?"
    menu:
        "Only been waiting this whole time.":
            $ renpy.pause (0.5)
        "Please.":
            $ renpy.pause (0.5)
        "Take it easy.":
            $ renpy.pause (0.5)
            Dm normal bangok "Relax. I'm not going to hurt you."
            Dm arrogant bangok "I'm going to fill you up, though. That's a given."
    m "He grabbed my hips, and I braced myself against the work surface, gripping the edge."
    m "Then he pressed his tip against my wet lower lips, pushing inside most of the way in one stroke."
    c "Nnnghh!"
    m "I gasped out in surprise, my hole wholly unprepared for the smooth, sinuous transition from small tip to thick, stretching base."
    m "I covered my mouth with a hand. It wasn't his size. He was far from too big for me at any point along his length. What got me was the way it became so much bigger as he pushed deeper."
    m "My breathing was hot and heavy, my cunt spasming as he held my hips, pressing his thicker girth near his base against my entrance."
    m "Then he pulled out, and I lowered my hand, panting for a moment."
    Dm arrogant bangok "That's it. Spread those thighs a little wider for me."
    m "I did as I was told, spreading my legs a little wider."
    if persistent.bangok_cervpen == True:
        m "Then he pressed back into me, this time not stopping until he'd pushed his tip up against my cervix, his slit just a little ways short of my entrance."
        c "Nnn...! T-that's..."
        m "He put a little more pressure on, his tip twitching seemingly of its own accord, exploring my innermost gate."
        m "I yelped as my hole spasmed painfully."
        Dm arrogant bangok "Yeah. That's the spot, isn't it?"
        menu:
            "T-Too deep!":
                Dm face bangok "Really? You can't handle my tip against your cervix?"
                menu:
                    "It's too much.":
                        label .cervpen_reject:
                        $ bangok_four_xdamion_store.cervpen_allowed = False
                        c "S-stop pushing on it."
                        Dm face bangok "Tch. Fine."
                    "It's just... unusual.":
                        c "It's not something humans usually do. Can you give me a second?"
                        Dm face bangok "Tch. If you're going to tell me to stop all throughout this, it's going to be a problem."
                        Dm normal bangok "Can you handle me going through it or not?"
                        menu:
                            "Accept.":
                                c "I want to."
                                jump .cervpen_accept
                            "Reject.":
                                c "No, I don't think I can."
                                jump .cervpen_reject
                    "I want to feel it.":
                        c "It's fine, I just... wasn't expecting it."
                        jump .cervpen_accept
            "Y-you're gonna break me pushing like that!":
                $ renpy.pause (0.5)
                m "Damion pushed his tip against my innermost gate again, making me yelp in pain."
                Dm arrogant bangok "In a good way, I hope."
                menu:
                    "G-good...":
                        jump .cervpen_accept
                    "Not good!":
                        jump .cervpen_reject
            "[[Moan.]":
                label .cervpen_accept:
                $ bangok_four_xdamion_store.cervpen_allowed = True
                m "I moaned, shivering under his hands as I felt his tip probing my cervix."
                Dm "That's what I thought. Now let me... in."

        if bangok_four_xdamion_store.cervpen_allowed == True:
            m "I felt his whole shaft shudder as his tip found the center of my cervix, the slickness of his pre almost masking the increase in pain as he pushed harder."
            c "Nnnnggghhh...!"
            m "My innermost gate painfully spread open. Damion pushed the last inch of his length inside, shoving his tip past my cervix and into my womb."
            m "I yelped in pain, my hole clenching uselessly around him as he held me in place, his slit lips making out with my nether lips."
            m "My cervix was spread painfully open, and I could feel the smooth, slippery tip of his cock dripping his pre inside my womb."
            Dm arrogant bangok "That's it. F-Fuck, you're so tight and wet. You feel amazing."
        else:
            m "With a disappointed huff, Damion pulled back a little, letting the pressure off my cervix, but still leaving most of his length inside me."
            m "Then I felt his tip twitch and curl a little, probing my inner walls gently."
            m "With a frustrated grunt, he eased in again. To my surprise, his tip didn't hit my cervix before he bottomed out this time, his entire length inside me."
            m "I moaned in pleasure, this time, feeling the stretch of his full length without the pain of him pressing on my cervix."
            Dm arrogant bangok "Fine. You won't miss out on a nice deep fuck either way."
    else:
        m "Then he pressed back into me, this time not stopping until he bottomed out inside me, his slit to mine as his base stretched my outer lips."
    m "I panted, my hole spasming as he held me there."
    m "He leaned against my back, panting hot breath against my neck as his hands slid up to hug my waist."
    Dm arrogant bangok "You feel good like this. Is this what you wanted? My cock buried in you?"
    menu:
        "Nnn...! Y-yes...":
            $ renpy.pause (0.5)
            m "I panted, my hands shaking as I gripped the work surface."
            Dm normal bangok "Good. Then I'm going to give you what you want."
        "J-just get on with it?":
            $ renpy.pause (0.5)
            m "I was getting tired of him stopping to tease me or talk."
            Dm arrogant bangok "Oh, you want it? You're going to get it."
        "S-so deep..." if persistent.bangok_cervpen == True and bangok_four_xdamion_store.cervpen_allowed == True:
            $ renpy.pause (0.5)
            m "My cervix throbbed in pain as his tip flexed inside it some more."
            Dm face bangok "You're fine. Relax. You'll be begging me to go harder and deeper in a minute."
        "It's fine.":
            $ renpy.pause (0.5)
            Dm face bangok "Fine? That's it?"
            Dm arrogant bangok "I'll just have to make it better than fine, then."
    if persistent.bangok_cervpen == True and bangok_four_xdamion_store.cervpen_allowed == True:
         m "He pulled his hips back, drawing his tip out of my womb, then shoved back in, pushing his tip directly through my cervix again."
         c "Nnnnggghhh!"
         m "My legs shuddered, involuntarily clenching together as he roughly bottomed out inside me, his hilt slapping my wet folds."
    else:
        m "He pulled out most of the way, then slammed back in, pushing his thick base into my wet folds."
        c "Nnnnggghhh!"
        m "My legs shuddered, hole clenching, as he bottomed out inside me with a wet slap."
    play sound "fx/bangok_poundofsalt.ogg"
    m "He did it again, and again, establishing a rhythm that squeezed my thighs and my mound against the work surface."
    if bangok_four_xdamion_store.breasts_allowed == True:
        m "One of his hands left my waist to squeeze my breasts, roughly kneading their sensitive flesh and rubbing his scaly palm over my nipples."
    m "My clit brushed against the surface with every stroke, and I panted as my hole clenched around him."
    if persistent.bangok_cervpen == True and bangok_four_xdamion_store.cervpen_allowed == True:
        m "My cervix stretched painfully around his tip with every stroke, then contracted as he pulled out, only to be forced open again as he shoved back in."
        m "Even the short bit of his length that was able to punch into my deepest center was enough to leave my belly and thighs lost in a sea of a electric, spasming pain and pleasure."
        m "I panted and whimpered as the sensations took hold, my cunt clenching helplessly around him as I edged closer to climax."
    else:
        m "The sliding of his slick length past my inner walls left me shaking with sensation, my clit buzzing, my thighs shaking."
        m "The unusual shape of his shaft slipped over different spots inside of me with each stroke, each one stimulating me in a different way."
        m "I panted and whimpered as I teetered on the edge of an orgasm, my hole squeezing him."

    m "Then he suddenly grabbed my hips and pulled me further forward, putting more of my weight on the work surface."
    if persistent.bangok_balls == True:
        m "He slammed back into me harder, slapping my clit against the table, his hips against my ass, and his balls against my mound."
    else:
        m "He slammed back into me harder, slapping my clit against the table and his hips against my ass."
    Dm normal bangok "Keep clenching like that. F-fuck. You feel too good. You're going to make me come inside you."
    menu:
        "F-fill me...!":
            m "I was panting, my head swimming with pleasure, my clit buzzing, my hole clenching around him."
            Dm arrogant bangok "That's right. Keep that up."
        "S-Slow down...!":
            $ renpy.pause (0.5)
            Dm normal bangok "N-Ngh, just a little longer..."
        "M-My cervix can't take..." if persistent.bangok_cervpen == True and bangok_four_xdamion_store.cervpen_allowed == True:
            $ renpy.pause (0.5)
            m "My womb throbbed in pain as he pushed his tip into it, then pulsed in pleasure as he retreated."
            Dm normal bangok "N-Ngh, just wait a little longer..."
        "T-Too much! Pull out!":
            m "I tried to squirm out of his grip, but my lower body was numb and shaking too much, my legs useless."
            if persistent.bangok_cervpen == True:
                Dm normal bangok "Nnn. I promised I'd... paint your womb white..."
            else:
                Dm normal bangok "Nnn. I promised I'd... paint your cunt white..."

    Dm "N-Not long... now..."
    m "He shoved deep into me again, and this time the dam broke for both of us."
    play sound "fx/extinguish.ogg"
    show white with dissolve
    m "I came hard, my thighs shaking and my whole body tensing up as my climax slammed through me."
    m "Damion grunted, his grip on my hips tightening, then his hips went rigid against my spasming nethers."
    if persistent.bangok_cervpen == True and bangok_four_xdamion_store.cervpen_allowed == True:
        m "His base stretched my outer lips taut as his whole length pulsed, painfully twitching through my cervix right up to his tip in my womb."
        if persistent.bangok_inflation == True:
            m "Then I felt the first jolt of seed deep in my core, the heat and warmth of his cum spreading through my belly as he shot inside me."
            m "Spurt after spurt of his thick, sticky seed splattered into my innermost walls, until I could feel the load pooling, swelling, then stretching my womb."
            m "I gasped, my climax fading into a sea of heat and pressure inside me, my hole clenching helplessly around his length as he fulfilled his promise to stuff my womb."
        else:
            m "Then I felt the first spurt of seed deep in my core, the heat and warmth of his cum splattering against the inside of my womb."
            m "It was the most intense feeling, his cum coating my most sensitive flesh, the first few spurts stinging a little, before his orgasm died down."
            m "My hole clenched helplessly around him as his seed fulfilled his promise to paint my womb white."
    else:
        m "His base stretched my outer lips taut as his whole length pulsed, his slit to mine."
        m "Then I felt the first spurt of seed deep in my passage, stinging as it splattered my cervix, the heat and warmth of his cum spreading through my insides."
        if persistent.bangok_inflation == True:
            m "Spurt after spurt of his thick, sticky seed plastered my cunt's walls, until the end of my canal felt tight, stretched full."
            m "I gasped, hissing as the pressure of his load pushed deeper, seeping through my packed tubes into my womb, staining my deepest parts."
            m "My hole clenching helplessly around his length as he fulfilled his promise to fill my cunt with cum."
        else:
            m "My hole clenched helplessly around his length as he fulfilled his promise to paint my cunt white."

    hide white with dissolveslow
    if bangok_four_xdamion_store.breasts_allowed == True:
        m "He let go of my hips, then leaned on my back, taking hold of my breasts again, kneading them as his cum settled inside me."
    else:
        m "His hands slid from my hips to my ass, squeezing my cheeks as his cum settled inside me."
    Dm "Fuuuck... that was worth all the trouble."
    menu:
        "Nnn... that was...":
            $ renpy.pause (0.5)
            Dm arrogant bangok "Good? Great?"
            menu:
                "G-good...":
                    c "It was... good..."
                "Great...":
                    c "It was... great..."
                "Amazing...":
                    c "It was... amazing..."
                "F-fine...":
                    c "I-it was... fine..."
                    Dm face bangok "Fine? Just fine?"
                    Dm arrogant bangok "Next time, you try putting some effort into making it more than that, then."
                "T-too much...":
                    c "It was... too much..."
                    Dm arrogant bangok "If you can't handle it, you shouldn't have been so eager to get my cock up your slit."
                    jump .pullout
        "[[Moan.]":
            $ renpy.pause (0.5)
            Dm arrogant bangok "That's what I like to hear."
        "I want more...":
            $ renpy.pause (0.5)
            Dm face bangok "You want more?"
            Dm arrogant bangok "You're a greedy little thing, aren't you?"
        "P-please let go...":
            $ renpy.pause (0.5)
            Dm face bangok "Hm? Fine."
            jump .pullout
    if persistent.bangok_inflation == True:
        m "His hands slid to my belly, stroking my slightly swollen skin."
        Dm normal bangok "That's quite a load, isn't it? Making you look like you've got a few eggs in there."
        Dm arrogant bangok "I'm sure you'll feel it leaking out of you for hours."
    elif persistent.bangok_cervpen == True:
        m "His hands slid to my belly, stroking my skin."
        Dm normal bangok "That's quite a load in your womb, isn't it? Coating your walls?"
        Dm arrogant bangok "I'm sure you'll be feeling that dripping out of your fucked cervix for a while."
    else:
        m "His hands slid to my belly, stroking my skin."
        Dm normal bangok "That's quite a load in your cunt, isn't it? Coating your walls?"
        Dm arrogant bangok "I'm sure you'll be feeling that dribbling out of your slit for a while."
    label .pullout:
    m "Then he pulled out of me, and I nearly buckled, my legs shaking and my hole empty."
    if persistent.bangok_inflation == True:
        m "I felt the first drops of his thick seed leak out of my passage, running down my thighs."
        Dm arrogant bangok "And there it goes. You can't even hold it in."
    elif persistent.bangok_cervpen == True:
        m "I felt a trickle of cum start to leak from my cervix, my womb struggling to expel the thick load."
    else:
        m "I felt a trickle of cum start to bead in my folds, my spent hole doing little to keep it inside."
    Dm normal bangok "Do you want something to help keep that in, or do you want to walk out of here leaking?"
    # Reusing protection_asked for the plug because we don't need it anymore
    $ bangok_four_xdamion.protection_asked = False
    menu:
        "Accept.":
            c "I'd rather not be dripping everywhere..."
            m "Smirking, Damion opened a drawer, retrieving a black rubber stopper, as if for one of the lab's flasks."
            menu:
                "Let him plug you.":
                    $ bangok_four_xdamion.protection_asked = True
                    m "I spread my weak thighs for him, and he pushed the cold, stiff rubber stopper into my passage, my hole clenching against it."
                    m "It was uncomfortable, but it did its job, sealing my passage against leaks."
                    m "I shuddered as he ran his fingers over my folds, smearing my juices and his cum over my outer lips and his fingers."
                    m "Then he held his fingers up to his snout, licking my juices and his own seed off them, his eyes meeting mine."
                    Dm arrogant bangok "Mm. Hope you give this a taste later."
                "Plug yourself.":
                    $ bangok_four_xdamion.protection_asked = True
                    # show damion face bangok
                    m "Before he could reach down to plug me himself, I took it from his hand."
                    m "The stopper was cold and stiff, with an uncomfortable, rough texture and relatively hard edges."
                    m "It took a few attempts to push the thing past my slick outer lips, my hole clenching against it as it pushed inside."
                    m "Finally it was in, and I felt my hole squeeze shut around it, keeping the cum inside."
                "Refuse that.":
                    c "That does not look comfortable."
                    Dm face bangok "Fine. Let it leak out, then. I'm sure you're going to be finding it on your thighs soon enough."
        "Reject.":
            c "I don't mind a little leaking."
            $ renpy.pause (0.5)
            Dm arrogant bangok "That's the spirit."

    Dm normal bangok "Well, I'm just about satisfied."
    Dm arrogant bangok "You look satisfied too."
    m "I was still weak on my legs, but I nodded, shivering."
    Dm normal bangok "While you get your stuff back on..."
    jump bangok_four_xdamion_canon_whatdidyouwant

label todo_out_of_content_bangok_four_xdamion_equals:
    play sound "fx/system3.wav"
    menu:
        s "Out of content. Rollback and save, or prepare to be dumped back at character select."
        "Crash":
            $ renpy.error ("Unimplemented")
