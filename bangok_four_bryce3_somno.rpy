label bangok_four_bryce3_somno_decide:
    menu:
        "I might be thinking about how I'll wake up.":
            $ renpy.pause (0.5)
        "Yeah.":
            jump bangok_four_bryce3_somno_decide_return

    Br flirty "Oh? Anything you want to share?"

    menu:
        "If I wake up horny, would you mind helping me relieve that?" if bangok_four_bryce3_store.mc_bottom == False:
            jump bangok_four_bryce3_somno_mc_awake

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
            jump bangok_four_bryce3_somno_mc_asleep_anal

        "Just feeling very comfortable.":
            $ renpy.pause (0.5)
            jump bangok_four_bryce3_somno_decide_return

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
    jump todo_out_of_content_bangok_four_bryce3_somno

label bangok_four_bryce3_somno_mc_asleep_anal:
    c "I know you're not going to hurt me on purpose."
    c "Besides, chances are you end up waking me up to a sexy morning before you're even in."
    Br smirk "When you put it that way, you almost make it sound like a challenge."
    if bangok_four_bryce3_store.protection == True:
        c "A challenge to use me however you'd enjoy. With protection."
        Br laugh "With protection. Sure."
    else:
        c "A challenge to use me however you'd enjoy."
        Br flirty "Deal."
    m "Pressed as Bryce and I were against each other, it was impossible to hide my rising heart rate at the thought of the coming morning."

    # Basegame
    Br "Well, good night, then."
    c "Good night, Bryce."
    stop music fadeout 2.0
    # End basegame
    $ renpy.pause (2.5)

    # Player choice: Do they want to wake up as they feel Bryce position them,
    # mid-fuck with Bryce inside, or as Bryce pulls out and they're a gaping,
    # sloppy mess?

    m "My sleep was restful and warm, comfortable despite the slight scrape of Bryce's scales as he breathed against me."
    m "Dreams took me to many places, and many other warm embraces."
    m "In one, I found myself lying on the beach again, with a towel under my hips and the smell of alcohol coloring the sand against my face."
    menu:
        "Wake up.":
            jump bangok_four_bryce3_somno_mc_asleep_anal_early
        "Drift off.":
            $ renpy.pause (0.5)
    m "My dreams took me other places, to gentle rocking motions like boats and trains and cars, before the human world changed."
    m "I felt a pressure, a distant ache in my gut, tugging me toward wakefulness."
    menu:
        "Wake up.":
            jump bangok_four_bryce3_somno_mc_asleep_anal_mid
        "Resist.":
            $ renpy.pause (0.5)
    jump bangok_four_bryce3_somno_mc_asleep_anal_late

label bangok_four_bryce3_somno_mc_asleep_anal_early:
    if bangok_four_playerhasdick == True:
        m "The sensation of my towel being adjusted underneath me, rough fabric sliding against my sensitive member, tugged me from my dreams."
    else:
        m "The sensation of my towel being adjusted underneath me, rough fabric sliding against my sensitive mound, tugged me from my dreams."
    c "H-hey..."
    m "I mumbled groggily, grabbing weakly at my towel."
    Br smirk "Sshh, shh, you're alright. Just making sure we don't make a mess on my couch, yeah?"
    m "I felt his breath at the back of my neck, the occasional scrape of his belly plates against my back as he tried and failed to avoid contact."
    m "It was a pleasant sensation, one that I enjoyed immensely, even as my brain began to connect with what was happening."
    m "The scent of the beach faded, replaced with alcohol and dragon, as I realized my face was against his couch rather than sand."
    if bangok_four_bryce3_store.protection == True:
        m "Then I felt the frigid sensation of lube over rubber prodding between my cheeks, and my breath caught."
    else:
        m "Then I felt the lukewarm sensation of lube on flesh prodding between my cheeks, and my breath caught."
    Br flirty "Shh, go back to sleep. I've got you."
    c "Mmnnn..."
    if bangok_four_bryce3_store.protection == True:
        m "I felt pressure against my hole, and then a cold, slick, pressure inside me, sliding past my rim and into my body."
    else:
        m "I felt pressure against my hole, and then a warm, slick, pressure inside me, sliding past my rim and into my body."
    if bangok_four_bryce3_store.mavcondomleftin == True and persistent.bangok_inflation == True:
        m "It was a large, hot, pulsing presence, one that filled my guts, that pushed me forward onto my already-bulging, stuffed belly."
    else:
        m "It was a large, hot, pulsing presence, one that filled my guts, that pushed me forward onto my towel."
    m "I felt his hips against my ass, felt his breathing hitch at my tightness. Then his forepaws moved to my shoulders, pinning me in place."
    if bangok_four_playerhasdick == True:
        m "He moved inside me now, his length sliding in and out of my body, pressing against my prostate with each slow thrust, sending jolts of pleasure through my body."
        m "My own member was hard against the towel, leaking drops of pre, my arousal building with each push into my body as his size squeezed me from within."
    else:
        if bangok_four_bryce3_store.mavcondomleftin == True and persistent.bangok_inflation == True:
            m "He moved inside me now, his length sliding in and out of my body."
            m "His girth would be shaping my guts to its shape, if my insides weren't already straining against the condom full of Maverick's cum still stuffed into my cunt."
            m "Instead, he was squeezing that cum against the couch, sending jolts of pain through my body that I'm sure made me even wetter."
        else:
            m "He moved inside me now, his length sliding in and out of my body, shaping my guts to his girth, sending jolts of pleasure through my body."
            m "I felt my own arousal building with each push into my body, my wetness slicking the toweled area underneath me, my clit rubbing against the rough fabric with each thrust."
    Br normal "Don't clench up. Just relax."
    c "Mnn... I'm trying..."
    Br laugh "Oh, so you are awake."
    if bangok_four_bryce3_store.mavcondomleftin == True and persistent.bangok_inflation == True:
        m "I whimpered, the pain and pleasure making me feel so much more sensitive than I could handle."
    c "Kinda hard not to be..."
    Br smirk "Well, you said you wouldn't mind waking up to this."
    m "I felt my guts tighten around him, squeezing him, as my body continued to wake up to the sensations."
    if bangok_four_bryce3_store.mavcondomleftin == True and persistent.bangok_inflation == True:
        c "Mnnn... Maybe... didn't think it through... this full..."
    else:
        c "Mnnn... I don't mind at all..."
    jump bangok_four_bryce3_somno_mc_asleep_anal_mid_merge

label bangok_four_bryce3_somno_mc_asleep_anal_mid:
    # Player wakes up face-down on Bryce's couch, getting anal from Bryce
    m "As I awoke, though, sensations come to me in the wrong order."
    m "My neck was crooked, hard. My cheek was pressed against the couch's fabric."
    m "Its scent of Bryce and alcohol invadeed my nostrils, replacing the memory of the sand."
    if bangok_four_bryce3_store.mavcondomleftin == True and persistent.bangok_inflation == True:
        m "I was pressed belly-first against the couch, my cunt's walls stretched to their limits by the condom full of Maverick's cum inside me as a weight pressed on my back and into my rear."
    else:
        m "My hips pressed into the couch as I felt a weight bear down on, and in, me."
    c "Mmmngh..."
    m "My ass smarted, stretched around a thick, hard girth that was slowly sliding in and out of my guts."
    if bangok_four_playerhasdick == True:
        m "My own cock was hard and leaking, pressed into the couch, smearing pre into a rough towel with each push of someone's hips into my ass."
    else:
        m "My mound was swollen, sensitive, dripping into the towel with each push of someone's hips into my ass."
    if bangok_four_bryce3_store.mavcondomleftin == True and persistent.bangok_inflation == True:
        m "The condom inside me sloshed around, pressing against my cervix, sending jolts of pain and pleasure through my pinned body."
    else:
        m "I felt a pressure inside me, a stretching, a dragging of skin against my insides, and the realization that I'm being fucked."
        m "I felt his forepaws on my shoulders, felt his hips ghosting my ass, felt the weight of his belly on my back."
    m "I heard a breathy grunt from behind me, then felt the thrusts become deeper, harder."
    c "Oh, fuck..."
    Br normal "Is that you awake?"
    c "I... y-yeah... now I am..."
    Br smirk  "Thought you might enjoy waking up like this."
    Br flirty "Just relax, enjoy the ride."
    c "Mmnn... f-fuck... okay..."
    jump bangok_four_bryce3_somno_mc_asleep_anal_mid_merge

label bangok_four_bryce3_somno_mc_asleep_anal_mid_merge:
    m "With a chuckle, Bryce began to thrust faster, his length pushing deeper inside of me with each movement, his hips pressing all the way against my rear."
    if bangok_four_bryce3_store.mavcondomleftin == True and persistent.bangok_inflation == True:
        m "I clearly hadn't thought through getting fucked while still stuffed with Maverick's condom full of cum."
        m "My insides were being stretched and kneaded, forced to accommodate the added shaft rutting against the condom, squeezing my inner walls between the two foreign objects."
        c "Hnnnngggghhh..."
        m "I couldn't help moaning, my body caught between pain and pleasure, between the feeling of being stretched to my limits and the feeling of being filled and used."
        Br flirty "Oh? That good, hm?"
        Br pantflirt "You're really that much of a slut for waking up getting your hole fucked?"
    elif bangok_four_bryce3_store.protection == True:
        m "I felt the condom bunch and stretch with each thrust of his hips, the rubber sliding against my groggy insides."
        m "The lube made obscene squelching noises as he rutted into my hole, his length pushing deeper inside with each movement."
        c "Mmn...f-fuck... Bryce... "
        Br pantflirt "You really wanted this, huh? Wanted to wake up getting fucked?"
        Br flirty "Wanted me to use your hole, to please myself with your body?"
    else:
        m "I could make out every ridge, every vein on his length as it moved inside of my groggy insides, the lube making obscene squelching noises as he rutted into my hole."
        c "Mmn...f-fuck... Bryce... "
        Br pantflirt "You really wanted this, huh? Wanted to wake up getting fucked?"
        Br flirty "Wanted me to use your hole, to wake you up with my cum inside you?"

    menu:
        "I wasn't using it... so...":
            $ renpy.pause (0.5)
            m "Bryce guffawed at my weak joke, his hips stuttering against my rear as he laughed."
            Br laugh "Fair enough. You're not wrong."
            Br smirk "I mean, it is a nice hole. Worth sharing, huh?"
        "Mmn... I'm not complaining...":
            $ renpy.pause (0.5)
            Br pantflirt "Good. Just keep enjoying it, then."
        "[[Moan.]":
            $ renpy.pause (0.5)
            Br pantflirt "That's it. Fuck, your moans are hot."
            Br flirty  "Keep making those noises..."
        "Happy to be of service.":
            $ renpy.pause (0.5)
            Br pantflirt "Oh, you are. You're being a very good hole right now."
            Br smirk "I'm enjoying this service very much."
        "I want you in me all the time.":
            $ renpy.pause (0.5)
            Br pantflirt "If only, huh?"
            Br flirty "I think your job and mine get in the way of that."
            Br smirk "But I'd definitely enjoy it."

    if bangok_four_bryce3_store.mavcondomleftin == True and persistent.bangok_inflation == True:
        m "My own arousal was building, stuffed cunny growing all the more slick and swollen with each jostle of the condom against my cervix, despite the pain."
        m "I was being fucked senseless, and all I could think about was getting filled again, with even more cum."
    else:
        m "My own arousal was building, my hips rocking back to meet Bryce's thrust as best they could pinned beneath him."
    if bangok_four_playerhasdick == True:
        m "I leaked all over the towel, smearing it with my pre, my cock pulsing with each push of Bryce's hips into my rear."
    else:
        m "I leaked all over the towel, smearing it with my arousal, my clit throbbing with each push of Bryce's hips into my rear."
    m "My guts were sore, stretched, but I didn't want it to stop. I didn't want him to pull out."

    Br pantflirt "Gonna... fuck... I'm close..."
    if bangok_four_bryce3_store.mavcondomleftin == True and persistent.bangok_inflation == True:
        m "I yelped as he bore down, pushing his hips forward, his length sinking deep, deep inside my guts, squeezing my full belly all the harder."
    else:
        m "I groaned as he bore down, pushing his hips forward, his length sinking deep, deep inside my guts."

    if persistent.bangok_knot == True:
        m "With a grunt he stuttered back, pulling just enough out before the base of his shaft swelled, barely avoiding locking himself inside."
    Br flirty "Fuck, fuck, fuck..."
    if bangok_four_bryce3_store.mavcondomleftin == True and persistent.bangok_inflation == True:
        m "I felt him swell, felt his length pulse, and then he came inside his condom, spurting warmth filling the second rubber inside me."
    elif bangok_four_bryce3_store.protection == True:
        m "I felt him swell, felt his length pulse, and then he came inside his condom, spurting warmth filling the rubber inside me."
    else:
        m "I felt him swell, felt his length pulse, and then he came inside me, his spurting warmth filling my insides."
    c "Mmn...f-fuck... "
    if bangok_four_bryce3_store.mavcondomleftin == True and persistent.bangok_inflation == True:
         m "My guts were stuffed, stretched, kneaded, squeezed, and I could feel more cum pulsing into me."
         m "The pain was making me even hornier."
         m "I could barely handle the feeling of the second condom stretching to fill my large intestine fully, squeezing its way around Maverick's cum stuffing my front passage."
         m "Despite the give of the couch cushions and the weight of Bryce's belly on my back, I felt myself lifted slightly by my bloated gut and the sheer fullness of my body."
         c "Hnnn... f-fucking hell..."
         c "So... stuffed..."
    if persistent.bangok_inflation == True:
        if bangok_four_bryce3_store.protection == True:
            m "I clenched around him, milking him, feeling the condom fill and fill until my guts were straining and I felt my belly press hard against the couch, bulging with his load."
        else:
            m "I clenched around him, milking him, feeling my guts swell with each spurt of his seed. My belly pressed hard against the couch, bulging with his load."
        m "The pressure of his cum inside me, the warmth of his release, drowned out the heat from his fucking."
        m "It was more than I was prepared for this early morning. I let out a soft groan at the sensation."
    else:
        m "I clenched around him, milking him, feeling each spurt of his seed as he emptied himself inside me."

    Br pantflirt "Fuck... you took that so well..."
    Br normal "You okay down there?"
    jump bangok_four_bryce3_somno_mc_asleep_anal_late_merge

label bangok_four_bryce3_somno_mc_asleep_anal_late:
    m  "My dreams became more vivid, raising memories of partners I'd had, of hands and hips and soft moans."
    if bangok_four_playerhasdick == True:
        m "I felt the ache in my groin, the heat of arousal, my hardness stiffening to my emotions."
    else:
        m "I felt the ache in my groin, the heat of arousal, my wetness slicking my thighs."
    m "I heard a voice, distant, but recognizable, and felt the pressure change, the tug increase, and heat pool in my gut."
    m "The heat in my gut blossomed into an ache, a soreness that was both painful and pleasurable."
    if persistent.bangok_inflation == True:
        m "I felt stuffed and heavy, memories surfacing of the heftiest meals of my life... but they couldn't compare to the weight in my belly."
    else:
        m "I felt warmth, momentarily surfacing memories of homecooked meals... but they couldn't compare to the feelings low inside me."
    m "The pressure and ache and heat nudged me closer to wakefulness, and I groaned, before inhaling the scent of alcohol and dragon."
    c "Ah... Mm... Bryce...?"
    m "I felt the pressure shift, the weight on my back move, and then a squelching, sliding between my asscheeks."
    m "I clenched instinctively, halting the feeling's retreat, but my stretched ass smarted from the effort."
    Br smirk "Is that you waking up? Or are you just enjoying your dream?"
    if bangok_four_bryce3_store.mavcondomleftin == True and persistent.bangok_inflation == True:
        m "My insides didn't register at first how full they were. How stretched and stuffed."
        m "Then they did, and I yelped in surprise and pain as my gut cramped."
        m "Both Maverick's enormous condom of cum stuffed into my cunt and Bryce's own contribution filling my large intestine had stretched me to my, quite painful, limits."
        c "Aah...! Hnnngg...!"
        c "F-fuck...!"
        m "I was pinned beneath him, my gut pressing against the couch, and I couldn't stop my own moans of discomfort and arousal from escaping my mouth."
    else:
        c "I... I don't know... I can't tell..."
        Br laugh "That sounds pretty awake to me."
    Br smirk "I can't believe you slept through all of that."
    if bangok_four_bryce3_store.mavcondomleftin == True and persistent.bangok_inflation == True:
        pass
    elif persistent.bangok_inflation == True:
        m "I felt the pressure inside my gut, the heaviness, the heat, the fullness, all at once."
    else:
        if bangok_four_bryce3_store.protection == True:
            m "I felt the warmth inside my gut, the stretch at my sphincter, and the tug of the condom against my rim."
        else:
            m "I felt the warmth inside my gut, the stretch at my sphincter, and the dripping and pooling of his seed inside me."
    m "My eyes snapped open, the room blurrily coming into focus."
    c "Guh... y-you came already?"
    Br smirk "I tried to drag it out, but you were huffing and moaning in your sleep."
    Br flirty "Didn't want to wake you up."
    Br normal "You okay down there?"
    if bangok_four_bryce3_store.mavcondomleftin == True and persistent.bangok_inflation == True:
        m "The pain and pressure was making me feel so sensitive, my gut cramped at the slightest movement."
        c "N-no! Fuck. This is... too much... I can't..."
        m "I couldn't stop my voice from shaking, my body from trembling, as my overfull gut shifted on the couch."
        m "I was squirming beneath him, trying to get comfortable, trying to avoid the pain of my overstuffed gut."
        Br brow "What's wrong?"
        m "Bryce's girth flexed inside me and I squeaked in pain."
        c "I wanted to wake up getting fucked! Not... r-right into being stuffed full of your cum..."
        m "I was so embarrassed, so sorry, so stupid for not thinking through the consequences of getting fucked while stuffed with Maverick's load."
        Br stern "Whoa, whoa. Hey, breathe."
        m "I did, inhaling deeply, and I felt my gut squeeze even harder, my insides pressed against each other."
        m "I whimpered, my body trembling with the effort."
        Br stern "You're okay. Just breathe, yeah?"
        c "I... I'm trying..."
        m "I felt a warm, soft paw on my shoulder. After a few moments, between his backrubs and his encouragement, I felt many of my muscles relax."
        Br flirty "How's that feel now?"
        c "Mnn... b-better. Still... a lot..."

    jump bangok_four_bryce3_somno_mc_asleep_anal_late_merge

label bangok_four_bryce3_somno_mc_asleep_anal_late_merge:
    if persistent.bangok_inflation == True:
        m "My very full, very sore gut cramped, and I let out a pained groan."
    else:
        m "My stretched sphincter clenched again, smarting, and I let out a pained groan."
    Br smirk "Don't worry, I'm pulling out now."
    $ bangok_four_bryce3_somno_pullout_attempts = 0
    label .pullout:
    menu:
        "N-not yet." if bangok_four_bryce3_somno_pullout_attempts == 0 and not (bangok_four_bryce3_store.mavcondomleftin == True and persistent.bangok_inflation == True):
            $ bangok_four_bryce3_somno_pullout_attempts = 1
            c "I'd like to just... enjoy this."
            Br smirk "Enjoying the afterglow?"
            if persistent.bangok_knot == True:
                m "With a grunt, Bryce gingerly pushed back into me up to his knot, pressing the thick bulb of flesh between my cheeks, against my rim."
            else:
                m "With a grunt, Bryce gingerly pushed back into me, his length sinking into my guts once more until his hips pressed against my ass."
            if persistent.bangok_inflation == True:
                m "Then he set the rest of his weight down on my back, pressing me into the couch, his own belly a heavy weight on my sore gut."
                m "I hissed in pain at the added pressure, my belly straining to contain Bryce's seed."
                c "Ow-- H-Hey... careful... I'm... I'm stuffed..."
            else:
                m "Then he set the rest of his weight down on my back, pressing me into the couch, his belly heavy on my spine."
                c "H-hey... you're kinda heavy..."
            Br normal "Sorry, my legs are pretty tired from standing over you to fuck you."
            Br flirty "Want me to pull out now?"
            jump .pullout
        "N-not yet." if bangok_four_bryce3_somno_pullout_attempts == 1:
            $ bangok_four_bryce3_somno_pullout_attempts = 2
            $ renpy.pause (0.5)
            if persistent.bangok_inflation:
                m "Bryce's weight settled, as did the pressure of his seed. I found myself settling back into the afterglow I'd asked him to stay in for."
                m "I felt immensely satisfied, full and heavy and pinned in warmth that encompassed me inside and out."
            else:
                m "Bryce's weight settled. I found myself settling back into the afterglow I'd asked him to stay in for."
                m "I felt the ache in my guts, the pulse of his heart against my back, the heat of his belly, the pressure of his cock inside me, and I felt immensely satisfied."
            $ renpy.pause (1.0)
            m "Bryce yawned."
            Br normal "We do have to get up sometime."
            Br smirk "I've gotta get cleaned up from all this."
            Br brow "And I'm sure you'll be missed."
            jump .pullout
        "N-not yet." if bangok_four_bryce3_somno_pullout_attempts == 2:
            $ bangok_four_bryce3_somno_pullout_attempts = 3
            Br laugh "Nah, I think you've had enough dragon in you for one night."
            Br normal "I'm getting up, okay?"
            jump .pullout
        "Sure." if bangok_four_bryce3_somno_pullout_attempts == 0:
            $ renpy.pause (0.5)
            jump bangok_four_bryce3_somno_mc_asleep_anal_pullout
        "I guess it's been long enough." if bangok_four_bryce3_somno_pullout_attempts > 0:
            $ renpy.pause (0.5)
            jump bangok_four_bryce3_somno_mc_asleep_anal_pullout
        "Leave the condom in?" if bangok_four_bryce3_store.protection == True:
            m "Bryce laughed at my request."
            if bangok_four_bryce3_store.mavcondomleftin == True:
                Br laugh "Are you collecting these things?"
                Br smirk "Maverick's up front, now mine in the back?"
                c "I can't walk home with all that."
                c "Just let me feel it for a few more minutes."
            else:
                Br laugh "You want that full feeling to last longer?"
            Br smirk "I'm not going to say no."
            m "Bryce shifted his weight back, gently easing his length out of my sore hole."
            m "Then, taking hold of the base of the condom, he pulled it off."
            m "Before anything could leak out, Bryce managed to knot it shut, though his claws scraped my backside in the process."
            m "Then he let the stretched condom slip back inside my parted sphincter, leaving its warmth inside me."
            m "He patted my ass with a paw."
            Br normal "There. Enjoy."
    jump todo_out_of_content_bangok_four_bryce3_somno

label bangok_four_bryce3_somno_mc_asleep_anal_pullout:
    if bangok_four_bryce3_store.protection == True:
        m "Bryce shifted his weight off of me, and I felt the condom's tug as he began to ease himself out of my body."
        if persistent.bangok_inflation == True:
            m "My guts strained, bulging with his load, the condom barely tugging along with him as he slipped free."
            m "I could feel the thick girth of just cum sliding out, even once the condom was out, and I sagged with relief as Bryce pulled away."
        else:
            m "The condom tugged against my rim, but then slid free."
    else:
        m "Bryce shifted his weight off of me, and I felt the tug of his length against my rim as he began to ease himself out of my body."
        if persistent.bangok_inflation == True:
            m "My guts gurgled dimly, the pressure following his retreating length, before he finally popped free."
            m "Cum poured out of my stretched sphincter, staining my thighs and the towel beneath me, but I sagged with relief as my belly finally relaxed."
    m "I let out a long groan, stretching my arms, arching my back, wiggling my hips."
    if persistent.bangok_inflation == True:
        m "I felt my gut slosh, and I clamped my hand over my mouth to keep from groaning again."
        Br smirk "You okay? That a lot for you?"
        c "Mnnn... y-yeah..."
    Br smirk "Well, I've got a lot of cleaning up to do in the bathroom."
    Br flirty "See you in there?"
    c "Yeah..."

    $ renpy.pause (1.0)
    jump todo_out_of_content_bangok_four_bryce3_somno


label todo_out_of_content_bangok_four_bryce3_somno:
    play sound "fx/system3.wav"
    menu:
        s "Out of content. Rollback and save, or prepare to be dumped back at character select."
        "Character select":
            pass
    jump bangok_four_bryce3_somno_end
