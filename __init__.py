# -*- coding: utf-8 -*-
# pylint: disable=import-error
import renpy.exports

from modloader import modinfo
from modloader.modclass import Mod, loadable_mod

def make_dev(cond):
    return '('+cond+') and (persistent.bangok_dev == True)'


def adine1(ml):
    ( ml.find_label('nextsc')
        .search_say("Truth or dare.")
        .hook_to('bangok_four_adine1', condition=('persistent.nsfwtoggle == True'))
        .search_say("Yeah, that's great.")
        .link_behind_from('bangok_four_adine1_normal_ending_return')
    )


def adine4(ml):
    ( ml.find_label('a4shower')
        .search_say("Is that... are you purring?")
        .hook_to('bangok_four_adine4_shower_purring', condition=('persistent.nsfwtoggle == True and bangok_four_playerhasdick != False'))
        .search_hide('adineshower')
        .link_from('bangok_four_adine4_leave_the_shower')
        .search_say("When she turned off the water again, I realized that it didn't cling to her much at all. After she shook herself for a bit, she stepped out again, nearly dry.")
        .link_from('bangok_four_adine4_when_she_turned_off_the_water_again')
    )


def anna12(ml):
    # Anna1
    ml.find_label('_call_skiptut_7') \
        .search_menu("Yes. I want to skip ahead.") \
        .branch() \
        .hook_to('bangok_four_anna1_skipmenu', condition='persistent.nsfwtoggle == True')

    ml.find_label('_call_skiptut_7') \
        .search_menu("I see.") \
        .search_menu("What a lucky coincidence.") \
        .search_menu("It would be my pleasure.") \
        .search_menu("I'll also take a coffee, please.") \
        .search_menu("I know, she can be pretty annoying.") \
        .search_menu("I've only seen glimpses, but it already sounds like a fascinating place.") \
        .search_menu("Yes, totally. You can call your lawyer if you like.") \
        .search_menu("Alright, I'll finish my drink quietly, then, if that's what you'd prefer.") \
        .search_menu("I'm being cute and spontaneous?") \
        .search_say("What do you have in mind?") \
        .hook_to('bangok_four_anna1_winmenu', condition='persistent.nsfwtoggle == True') \
        .search_menu("If that's what you want, so be it.") \
        .link_from('bangok_four_anna1_winmenu_afterannablood')

    ml.find_label('_call_syscheck_36') \
        .search_say("I say we both get our rewards. After all, we each made a good effort to get them.") \
        .hook_to('bangok_four_anna1_ending_merge', condition='bangok_four_anna1_sexrequested == True and persistent.nsfwtoggle == True', return_link=False) \
        .search_say("Thank you.") \
        .search_show("anna normal flip") \
        .link_from('bangok_four_anna1_goodending_after_thankyou') \
        .search_say("Despite all odds, I managed to match her perfect score in the game we played.") \
        .hook_to('bangok_four_anna1_goodending_nvl',condition='bangok_four_anna1_sexrequested == True and persistent.nsfwtoggle == True', return_link=False) \
        .search_say("Whether anything good would come of this, I wasn't sure, either.") \
        .link_from('bangok_four_anna1_goodending_nvl_end')

    ml.find_label('anna1skip') \
        .search_say("I'm quite sure you will.") \
        .hook_to('bangok_four_anna1_medending', condition='bangok_four_anna1_sexrequested == True and persistent.nsfwtoggle == True', return_link=False) \
        .search_say("Well, it's up to you. Call me if you're interested.") \
        .link_from('bangok_four_anna1_medending_uptoyou') \
        .search_say("I was not sure what I had expected out of this encounter, but it certainly wasn't this.") \
        .hook_to('bangok_four_anna1_medending_nvl', condition='bangok_four_anna1_sexrequested == True and persistent.nsfwtoggle == True') \
        .search_say("Even though I lost the bet, she didn't seem to mind going on a date with me, as long as she got what she wanted. Whether I would follow up on it was up to me, though.") \
        .link_behind_from('bangok_four_anna1_medending_nvl_end')

    ml.find_label('cont4') \
        .search_if() \
        .branch_else() \
        .search_say("And you're about the worst winner I've ever met.") \
        .hook_to('bangok_four_anna1_badending', condition='bangok_four_anna1_sexrequested == True and persistent.nsfwtoggle == True', return_link=False) \
        .search_say("Maybe you should step down from your high horse for once.") \
        .link_from('bangok_four_anna1_badending_end')

    # Chap2store
    ( ml.find_label('chap2storebrowsemenu')
        .search_menu("Look at the health aisle.")
        .branch()
        .search_say("(I think these ones could fit on my arm.)")
        .hook_to('bangok_four_chap2storehealth_anna12', condition='bangok_four_anna1_sexrequested == True and persistent.nsfwtoggle == True')
    )

    ( ml.find_label('chap2storeques')
        .search_menu("[[Leave.]")
        .branch()
        .search_say("(I suppose that's all I can do here.)")
        .hook_to('bangok_four_chap2storehealth_checkout_anna12', condition='bangok_four_anna1_sexrequested == True and bangok_four_anna2.boughtcondoms == True and persistent.nsfwtoggle == True')
    )

    # Anna2
    sorry_menu = ml.find_label('anna2') \
        .search_menu("Go home.") \
        .branch() \
        .hook_to('bangok_four_anna2_nomorewaiting', condition='bangok_four_anna1_sexrequested == True and persistent.nsfwtoggle == True', return_link=False) \
        .search_python('annastatus = "bad"') \
        .link_from('bangok_four_anna2_nomorewaiting_end') \
        .search_menu("Go home.") \
        .branch() \
        .hook_to('bangok_four_anna2_nomorewaiting', condition='bangok_four_anna1_sexrequested == True and persistent.nsfwtoggle == True', return_link=False) \
        .search_menu("You better be.")

    sorry_menu.branch("You better be.") \
        .search_python('renpy.pause (0.5)') \
        .hook_to('bangok_four_anna2_wantthisornot', condition='bangok_four_anna1_sexrequested == True and persistent.nsfwtoggle == True', return_link=False) \
        .search_say("I suppose so.") \
        .link_from('bangok_four_anna2_wantthisornot_end')

    evening_menu = sorry_menu \
        .hook_to('bangok_four_anna2_whatnow', condition='bangok_four_anna1_sexrequested == True and persistent.nsfwtoggle == True', return_link=False) \
        .search_say("I guess that's better than nothing.") \
        .link_from('bangok_four_anna2_alley') \
        .search_say("Let's just enjoy our romantic date in the back alley of a coffee shop.") \
        .hook_to('bangok_four_anna2_romanticdate_alley', condition='bangok_four_anna1_sexrequested == True and persistent.nsfwtoggle == True', return_link=False) \
        .search_menu("I already have my own dirt.") \
        .link_behind_from('bangok_four_anna2_romanticdate_alley_end') \
        .search_menu("You're a bad girl, Anna.") \
        .search_menu("Offal.") \
        .search_menu("I have no idea.") \
        .search_menu("That'd be wicked cool.") \
        .search_menu("You're a wild one, Anna.") \
        .search_menu("I can see your point. This was unusual, but fun.")

    evening_menu.branch("I can see your point. This was unusual, but fun.") \
        .search_say("I can see your point. This certainly isn't how I thought the evening would go, but it was pretty fun.") \
        .hook_to('bangok_four_anna2_romanticdate_unusualbutfun', condition='persistent.nsfwtoggle == True')

    evening_menu.search_say("We should probably leave before that senile has-been wakes up from his evening nap.") \
        .hook_to('bangok_four_anna2_romanticdate_conclusion', condition='persistent.nsfwtoggle == True') \
        .search_say("Yeah, let's go.") \
        .link_behind_from('bangok_four_anna2_romanticdate_conclusion_end')

    anna2endings = ml.find_label('anna2skip').search_if('anna2mood > 6')
    ( anna2endings
        .branch('anna2mood > 6')
        .search_say("Today was kinda fun, so maybe I should make the effort to get out every once in a while.")
        .hook_to('bangok_four_anna2_lab_good_hookupover', condition='persistent.nsfwtoggle == True and bangok_four_anna2.position is not None', return_link=False)
        .search_say("Of course.")
        .link_from('bangok_four_anna2_lab_good_hookupover_end')
    )
    ( anna2endings
        .branch('anna2mood > 1')
        .search_say("I'll think about it.")
        .hook_to('bangok_four_anna2_lab_normal_hookupover', condition='persistent.nsfwtoggle == True and bangok_four_anna2.position is not None', return_link=False)
        .search_say("Of course you didn't forget about that.")
        .link_from('bangok_four_anna2_lab_normal_hookupover_end')
    )

def anna3(ml):
    ( ml.find_label('anna3')
        .search_say("Well, what's next?", depth=400)
        .hook_to('bangok_four_anna3_orifices', condition='(persistent.nsfwtoggle == True) and (bangok_four_anna2.unplayed == False)', return_link=False)
        .search_say(u"To be fair, I haven’t heard of anyone I’ve been in contact with getting any strange diseases thus far.")
        .link_from('bangok_four_anna3_orifices_end')
        .search_say("As in... intimately close.")
        .hook_to('bangok_four_anna3_intimately_close', condition='(persistent.nsfwtoggle == True) and ((bangok_four_malepartners > 0) or (bangok_four_femalepartners > 0))', return_link=True)
    )

def anna4(ml):
    ml.find_label("a4romance") \
        .search_menu("If you say so.").branch() \
        .search_say("Alright, alright. So fussy.") \
        .hook_to("bangok_anon_anna4_skipmenu", condition="persistent.nsfwtoggle == True")

def anna_x_damion(ml):
    ( ml.find_label('chap2facility')
        .search_say("(Reza was allegedly here at some point. Maybe I should ask Anna.)")
        .hook_to('bangok_four_annaxdamion', condition=("(persistent.bangok_voyeurism == True) and (persistent.nsfwtoggle == True)"))
        .search_say("What exactly did you want, again?")
        .link_behind_from('bangok_four_annaxdamion_canon_questions')
    )

def anna_x_damion2(ml):
    ( ml.find_label('anna2')
        .search_menu('Wait.')
        .add_choice("Look for her.", jump='bangok_four_annaxdamion2',condition='(chapter3unplayed == True) and (persistent.bangok_voyeurism == True) and (persistent.nsfwtoggle == True)')
        .branch()
        .search_say("(Still no sign of her, though.)")
        .link_from('bangok_four_annaxdamion2_nosign_return')
        .search_menu("You better be.")
        .add_choice("Was sucking that Damion so much more important?", jump='bangok_four_annaxdamion2_confrontation',condition='(bangok_four_xdamion_store.annaxdamion2_seen == True) and (persistent.bangok_voyeurism == True) and (persistent.nsfwtoggle == True)')
        .branch()
        .search_say("I just told you that I am, so get off my back. Do you want this date now or not?")
        .hook_to('bangok_four_annaxdamion2_confrontation_choice',condition='(bangok_four_xdamion_store.annaxdamion2_seen == True) and (persistent.bangok_voyeurism == True) and (persistent.nsfwtoggle == True)', return_link=False)
    )

def bryce1_afterparty(ml):
    ml.find_label('_call_skiptut_8') \
        .search_menu("Yes. I want to skip ahead.") \
        .branch() \
        .hook_to('bangok_four_bryce1_skipmenu', condition='persistent.nsfwtoggle == True')

    wake_menu = ml.find_label('waitmenu') \
        .search_menu("I would, but I don't think I can beat someone like you.") \
        .search_menu("I'm not buzzed.") \
        .search_menu("I'm having a drinking contest with a dragon. How could I not love this?") \
        .search_menu("That's my tactic, make you think that I'm struggling so you'll let your guard down.") \
        .search_menu("Maybe. Having a lil' fun doesn't hurt, right?") \
        .search_menu("Why are you so damn attractive?") \
        .search_menu("Mine.") \
        .search_menu("S-Suck on this, you ssscaly bastard.") \
        .search_menu("If you think I'm giving up, you're mistaken. This isn't over.") \
        .search_menu("I know when I've had enough, and it's now.") \
        .search_menu("Fine...") \
        .search_menu("Put some pepper on his nose.")

    wake_menu.add_choice("Poke him someplace special.",jump='bangok_four_bryce1_poke',condition='persistent.nsfwtoggle == True')

    wake_menu.link_behind_from('bangok_four_bryce1_nevermind')

    ml.find_label('bryce2cont2') \
        .search_say("Good question. If you're just talking about my species, some of us can. At least a little.") \
        .search_say("The runners lean forward and use their big tails for balance, whereas you have yours tucked into whatever that is you are wearing.") \
        .search_say("Are you kidding me?") \
        .hook_to('bangok_four_bryce1_bryce2fix',condition='bangok_four_bryce1_unplayed == False', return_link=False) \
        .search_menu("That's just the way we are.") \
        .link_from('bangok_four_bryce1_bryce2fix_end')


def bryce2_feet(ml):

    ( ml.find_label('_call_skiptut_6')
        .search_menu("Yes. I want to skip ahead.")
        .branch()
        .hook_to('bangok_four_bryce2_skipmenu', condition='persistent.nsfwtoggle == True')
    )

    ( ml.find_label('bryce2')
        .search_menu("Color me impressed.")
        .add_choice("[[Feel more of his foreleg.]", jump='bangok_four_bryce2_explorepaw')
        .link_behind_from('bangok_four_bryce2_explorepaw_end')
        .search_say("Hey, I'm gonna grab myself a beer. You want one?")
        .link_from('bangok_four_bryce2_canon_beer')
        .search_say("You know what? I don't believe you.")
        .hook_to('bangok_four_bryce2_show_bryce_no_tail', condition='bangok_four_bryce2_unplayed == False', return_link=False)
        .search_menu("[[Show him.]")
        .link_behind_from('bangok_four_bryce2_show_bryce_no_tail_end')
        .search_say("Man, look at the time. We spent all afternoon talking.", depth=400)
        .hook_to('bangok_four_bryce2_talking_otherthings', condition='bangok_four_bryce2_unplayed == False')
        .search_if('bryce2mood > 10')
        .branch_else()
        .search_say("Really? Is that how you are going to talk to me?")
        .link_from('bangok_four_bryce2_canon_jerk_ending')
        .search_say("Don't let the door hit your tail on the way out.")
        .link_from('bangok_four_bryce2_canon_jerk_ending_departure')
    )


def bryce3_afterparty(ml):
    ( ml.find_label('_call_skiptut_26')
        .search_menu("Yes. I want to skip ahead.")
        .branch()
        .hook_to('bangok_four_bryce3_skipmenu', condition=make_dev('persistent.nsfwtoggle == True'))
    )

    ( ml.find_label('bryce3')
        .search_say("Yeah, I should also be heading off. You know I'm starting early tomorrow.", depth=1800)
        .hook_to('bangok_four_bryce3_intro', condition=make_dev('persistent.nsfwtoggle == True'))
        .search_say("I suppose I should be heading off as well.")
        .link_from('bangok_four_bryce3_playershouldleave')
        .search_say("Damn, now everyone left without cleaning up. At least you're still here to help me.")
        .link_from('bangok_four_bryce3_canon_trash')
        .search_say("Hey, do you want to know where I got these scars? I bet you're curious.")
        .link_from('bangok_four_bryce3_wannaknowscars')
        .search_python('renpy.pause (1.5)')
        .hook_to('bangok_four_bryce3_mcbottom_mav_bryce_mp_bryce_knotted_speech_continue', return_link=False, condition=make_dev('(persistent.nsfwtoggle==True) and (bangok_four_bryce3_store.unplayed == False) and (bangok_four_bryce3_store.knotted == True)'))
        .search_with()
        .link_behind_from('bangok_four_bryce3_mcbottom_mav_bryce_mp_bryce_knotted_speech_continue_end')
        .search_say("Having been saved by police sure did a lot to make me want to follow the same path. Turns out, I was good enough to even become chief.")
        .hook_to('bangok_four_bryce3_mcbottom_mav_bryce_mp_bryce_knotted_epilogue', return_link=False, condition=make_dev('(persistent.nsfwtoggle == True) and (bangok_four_bryce3_store.unplayed == False) and (bangok_four_bryce3_store.knotted == True)'))
        .search_say("Guess that's all of the trash. Thanks for the help.")
        .hook_to('bangok_four_bryce3_mcbottom_train_epilogue', return_link=False, condition=make_dev('(persistent.nsfwtoggle == True) and (bangok_four_bryce3_store.unplayed == False) and (bangok_four_bryce3_store.mc_bottom == True and bangok_four_bryce3_store.mavbackout == False)'))
    )

    clothes_fix = ( ml.find_label('bryce3skip')
        .search_menu("There's no need for you to sleep on the floor.")
        .branch()
        .search_menu("The couch is big enough for both of us.")
        .branch()
        .search_say("There we go.")
    )

    ( clothes_fix
        # Clothes fix first part
        .search_say("Is it okay for you to sleep like this?")
        .link_from('bangok_four_bryce3_ok_to_sleep')
        # Bryce3 somno hook
        .hook_to(
            'bangok_four_bryce3_somno_decide',
            return_link=True,
            condition=make_dev('(persistent.nsfwtoggle == True) and (bangok_four_bryce3_store.unplayed == False)'),
        )
        .search_say("Good night, Bryce.")
        .link_behind_from('bangok_four_bryce3_somno_end')
    )

    ( clothes_fix
        # Clothes fix second part
        .hook_to(
            'bangok_four_bryce3_ok_to_sleep',
            return_link=False,
            condition=make_dev('(persistent.nsfwtoggle == True) and (bangok_four_bryce3_store.unplayed == False) and (bangok_four_bryce3_store.mc_bottom == True)'),
        )
    )

def bryce4(ml):
    ( ml.find_label('bryce4skip')
        .search_if('brycestatus == "good"')
        .branch()
        .search_say("I'm not surprised. They can set the mood for a romantic evening.")
        .hook_to('bangok_four_bryce4_bangnokay', condition=('(persistent.nsfwtoggle == True) and (bangok_four_common.bangnokay.check())'), return_link=False)
    )

    oh_my = ( ml.find_label('b4romance')
        .search_menu("Accept.")
        .branch()
        .search_say("Oh my.")
        .link_from('bangok_four_bryce4_accept_return')
    )
    ( oh_my
        .search_say("Mmm-hmmm.")
        .link_from('bangok_four_bryce4_skip_size')
    )
    ( oh_my
        .search_say("No, that was fine. Don't stop.")
        .hook_to(
            'bangok_four_bryce4_skip_size',
            return_link=False,
            condition='(persistent.nsfwtoggle == True) and ((bangok_four_bryce3_store.unplayed == False) or (bangok_four_bryce2_unplayed == False) or (bangok_four_bryce1_unplayed == False))',
        )
    )
    ( oh_my
        .search_say("Alright.")
        .hook_to(
            "bangok_four_bryce4_intro",
            return_link = True,
            condition=make_dev('(persistent.nsfwtoggle == True)'),
        )
    )

def bryce_x_sebastian(ml):
    ( ml.find_label('c3go')
        .search_python('renpy.pause (0.5)')
        .hook_to('bangok_four_brycexsebastian', condition=("(persistent.bangok_voyeurism == True) and (persistent.nsfwtoggle == True)"))
    )


def kalinth_c3arc(ml):
    ( ml.find_label('nohelp')
        .search_say("Anyway, you can find all the files here. I'll leave the rest to you.")
        .search_python('renpy.pause (0.3)')
        .hook_to('bangok_four_kalinth_c3arc', condition=make_dev('persistent.nsfwtoggle == True'))
    )


def lorem4(ml):
    ( ml.find_label('lorem4skip')
        .search_say("You've made me feel a lot better, though.")
        .hook_to('bangok_four_lorem4_feelbetter', condition='persistent.nsfwtoggle==True')
        .search_say("Hey, do you still want to see the fireworks show together?")
        .link_from('bangok_four_lorem4_canon_fireworks')
    )

    ( ml.find_label('lorem4skip')
        .search_menu("I'm not sure what to say.")
        .branch()
        .search_say("You can give me a call in a few days when you've had the time to mull it over or want to talk.")
        .link_from('bangok_four_lorem4_canon_callmelater')
    )


def remy4(ml):
    kiss_choice = ( ml.find_label('remy4skip2')
        .search_if()
        .branch_else()
        .search_menu("Look away.")
    )
    ( kiss_choice
        .branch()
        .search_say("Well, it's getting late, so I should probably go now.")
        .link_from('bangok_four_remy4_canon_shouldprobablygo')
    )
    ( kiss_choice
        .branch("Kiss him.")
        .search_say("Maybe I shouldn't wear the tie anymore if this is what happens when I take it off.")
        .hook_to('bangok_four_remy4_more', condition=make_dev('persistent.nsfwtoggle == True'))
    )


def xdamion(ml):
    ( ml.find_label('chap2facility')
        .search_say("And you are?")
        .hook_to('bangok_four_xdamion', condition=('(persistent.nsfwtoggle==True)'))
        .search_say("What exactly did you want, again?")
        .link_from('bangok_four_xdamion_canon_whatdidyouwant')
        # ml.find_label('chap2facques') # We're literally right here.
        .search_menu("That's all.")
        .add_choice("[[Attempt to stand.]", jump='bangok_four_xdamion_questions_getup', condition=('(persistent.nsfwtoggle==True) and (bangok_four_xdamion_store.equals == False) and (bangok_four_xdamion_store.position) and (bangok_four_xdamion_store.standing_unattempted == True)'), before="That's all.")
        .branch("That's all.").search_say("Thanks for your help.")
        .hook_to('bangok_four_xdamion_cleanup', condition=('(persistent.nsfwtoggle==True) and (bangok_four_xdamion_store.position)'))
        .search_hide('damion').search_with()
        .link_behind_from('bangok_four_xdamion_canon_interrogation_over')
    )


def xipsum(ml):
    ( ml.find_label('lorem2')
        .search_if('persistent.lorem2skip == True')
        .branch()
        .search_menu("Yes. I want to skip ahead.")
        .branch()
        .hook_to('bangok_four_xipsum_lorem2_skipmenu', condition='persistent.nsfwtoggle==True')
    )

    ( ml.find_label('lorem2')
        .search_hide('meetingipsum', depth=400)
        .search_menu("I see how it is.")
        .add_choice("I could take them off...", condition='persistent.nsfwtoggle == True', jump='bangok_four_xipsum_takeemoff')
        .search_say("And my scientific curiosity shall remain unsatisfied.")
        .link_from('bangok_four_xipsum_unsatisfied')
        .search_say("We actually have a pretty big variety of \"vestments\". I could tell you about it.")
        .link_from('bangok_four_xipsum_vestment_variety')
        .search_menu("Sounds interesting.")
        .search_menu("Same as mine, then.")
        .add_choice("Cute.", jump='bangok_four_xipsum_cute', condition='bangok_four_xipsum.unplayed == False')
        .link_behind_from('bangok_four_xipsum_cute_end')
        .search_say("Alright, I'm done with this one. You can turn around.")
        .hook_to('bangok_four_xipsum_donewithclothed',condition='bangok_four_xipsum.clothesoff == True and persistent.nsfwtoggle == True')
        .search_say("How dynamic are we talking about?")
        .link_from('bangok_four_xipsum_dynamicdrawing')
        .search_say("By the way, did you get the groceries when you came home from work?")
        .link_from('bangok_four_xipsum_donewithclothed_end')
        .search_say("I'm not even going to deny that. When I'm not working on something at the office, I do so here.")
        .hook_to('bangok_four_xipsum_awkward',condition='bangok_four_xipsum.clothesoff == True and persistent.nsfwtoggle == True')
        .search_say("If I wasn't sure, I wouldn't have said it.",depth=400)
        .hook_to('bangok_four_xipsum_littlelong', condition='bangok_four_xipsum.clothesoff == True and persistent.nsfwtoggle == True and bangok_four_playerhasdick == True')
        .search_menu("He sounds fun.")
        .add_choice("What about our...?", condition='bangok_four_xipsum.unplayed == False and persistent.nsfwtoggle == True', jump='bangok_four_xipsum_whataboutour')
        .link_behind_from('bangok_four_xipsum_whataboutour_end')
        .search_say("Anyway, looks like we're done here.")
        .hook_to('bangok_four_xipsum_loremdone', condition='bangok_four_xipsum.unplayed == False and persistent.nsfwtoggle == True')
        .search_if('lorem2mood >= 9')
        .branch_else()
        .search_say("I should be going now, anyway. It's getting late.")
        .hook_to('bangok_four_xipsum_lorembad', condition='bangok_four_xipsum.unplayed == False and persistent.nsfwtoggle == True')
    )


def xipsum2(ml):
    ml.add_answ_machine_message('bangok_four_xipsum2_answ_machine', condition=make_dev('persistent.nsfwtoggle == True and bangok_four_xipsum.unplayed == False and (loremstatus == "good" or loremstatus == "neutral")'), chapters=[4])

    ( ml.find_label('chapter4chars2')
        .search_menu("Meet with Remy.")
        .add_choice("Meet Ipsum for something stimulating.", condition=make_dev('persistent.nsfwtoggle == True and bangok_four_xipsum.unplayed == False and (loremstatus == "good" or loremstatus == "neutral")'), jump='bangok_four_xipsum2')
    )

    ( ml.find_label('chapter5')
        .search_say("After a night of turbulent dreams, my consciousness returned to the shores of the waking world.")
        .hook_to('bangok_four_xipsum2_ipsum_sharing3', condition=make_dev('persistent.nsfwtoggle == True and bangok_four_xipsum2_store.shared_with == "ipsum" and bangok_four_xipsum2_store.sharing == 3'))
        .hook_to('bangok_four_xipsum2_ipsum_sharing3_unsanitary', condition=make_dev('persistent.nsfwtoggle == True and bangok_four_xipsum2_store.shared_with == "ipsum" and bangok_four_xipsum2_store.sharing == 3 and bangok_four_xipsum2_store.sharing_unsanitary == True'))
    )


def xemera2(ml):
    ( ml.find_label('emeramenu')
        .search_say("Alright.")
        .hook_to('bangok_anoney_xemera2_set_condition')
    )

    cond = make_dev('bangok_anoney_xemera2_set_condition == True')

    ml.add_answ_machine_message(
        'bangok_anoney_xemera2_answ_machine',
        condition=cond,
        chapters=[3],
    )

    ( ml.CharacterRoute('bangok_anoney_xemera2_emera',"Emera")
        .add_date(condition=cond, jump='bangok_anoney_xemera2_emera', chapters=[3])
        .build()
    )


def xkatsu(ml):
    ( ml.find_label('katsuskip')
        .search_if('persistent.playedkatsu == False')
        .hook_to('bangok_four_xkatsu', condition='persistent.nsfwtoggle == True', return_link = False)
    )


def xsebastian(ml):
    ( ml.find_label('sebastianskip')
        .search_menu("It's pretty cold.")
        .branch()
        .search_menu("I'll take it.")
        .branch()
        .search_say("Sure.")
        .hook_to('bangok_four_xsebastian_todaywasgreat', condition='persistent.nsfwtoggle == True')
    )


def modsettings_firstboot(ml):
    ( ml.find_label('splashscreen')
        .search_python("renpy.pause(1.6, hard=True)")
        .hook_to('bangok_four_mod_firstboot', condition='persistent.bangok_four_menu_firstboot_complete != True')
    )


def link_scenes(ml):
    adine1(ml)
    adine4(ml)
    anna12(ml)
    anna3(ml)
    anna4(ml)
    anna_x_damion(ml)
    anna_x_damion2(ml)
    bryce1_afterparty(ml)
    bryce2_feet(ml)
    bryce3_afterparty(ml)
    bryce4(ml)
    bryce_x_sebastian(ml)
    kalinth_c3arc(ml)
    lorem4(ml)
    remy4(ml)
    xdamion(ml)
    xipsum(ml)
    xipsum2(ml)
    xemera2(ml)
    xkatsu(ml)
    xsebastian(ml)
    modsettings_firstboot(ml)

bangok="BangOk"

def add_voyeurism_scene_select(ml, fss):
    # annaxdamion
    fss.register_scene_select(
        bangok,
        "Voyeur: Anna x Damion Lab Pressure",
        "bangok_four_annaxdamion_sceneselect",
        locked=lambda: (not renpy.exports.seen_label('bangok_four_annaxdamion')) or (not renpy.store.persistent.bangok_voyeurism),
    )
    fss.end_replay_at_ml_node(ml
        .find_label('bangok_four_annaxdamion_abort_merge')
        .search_say("I returned, eventually, to a properly-shut lab door.")
    )
    fss.end_replay_at_ml_node(ml
        .find_label('bangok_four_annaxdamion')
        .search_say("After looking for anyone who might see her, Anna rushed down the hall, toward the restroom.")
    )

    # annaxdamion2
    fss.register_scene_select(
        bangok,
        "Voyeur: Anna x Damion 2",
        "bangok_four_annaxdamion2_sceneselect",
        locked=lambda: (not renpy.exports.seen_label('bangok_four_annaxdamion2')) or (not renpy.store.persistent.bangok_voyeurism),
    )
    fss.end_replay_at_ml_node(ml
        .find_label('bangok_four_annaxdamion2_abort_fade')
    )
    fss.end_replay_at_ml_node(ml
        .find_label('bangok_four_annaxdamion2_nosign_return')
    )
    fss.end_replay_at_ml_node(ml
        .find_label('bangok_four_annaxdamion2')
        .search_say( "I stared, dumbfounded that Anna kept me waiting so she could suck this dragon's dick instead of honoring our agreement.")
        .search_menu("Go home.")
        .branch()
        .search_python()
    )

    # brycexsebastian
    fss.register_scene_select(
        bangok,
        "Voyeur: Bryce x Sebastian Office Bonding",
        "bangok_four_brycexsebastian_sceneselect",
        locked=lambda: (not renpy.exports.seen_label('bangok_four_brycexsebastian')) or (not renpy.store.persistent.bangok_voyeurism),
    )
    fss.end_replay_at_ml_node(ml
        .find_label('bangok_four_brycexsebastian_abort_merge')
        .search_say("I must have dozed off in a chair, as what felt like a few minutes later, Sebastian was nudging me awake and guiding me to Bryce's office.")
    )

def add_scene_select(ml):
    import four_scene_select as fss

    # Fixed a typo in scene select interface, but some people might be on the old version.
    register_category = getattr(fss, "register_scene_select_category", getattr(fss, "register_scene_select_cateogry"))
    register_category(bangok, nsfw=True)

    # Adine4
    fss.register_scene_select(bangok, "Adine in the Shower", 'bangok_four_adine4_shower_sceneselect',
        locked=lambda: not renpy.exports.seen_label('a4shower'))

    # Anna2
    fss.register_scene_select(bangok, "Anna at Night", 'bangok_four_anna2_apartment',
        replay_scope=fss.extend_scope_by_dict({
            'blood': True,
            'annamood': 1,
            'anna2mood': 4,
            'bangok_four_anna2.boughtcondoms': True,
        }))

    # Anna2 + Schlong
    # fss.register_scene_select(bangok, "Anna + Schlong", 'bangok_four_anna2_apartment',
    #     replay_scope=fss.extend_scope_by_dict({
    #         'blood': True,
    #         'annamood': 1,
    #         'anna2mood': 4,
    #         'bangok_four_anna2.boughtcondoms': True,
    #         'bangok_four_anna2.havestrapon': True,
    #     }))

    # Anna4
    fss.register_scene_select(bangok, "Anna4: A Very Anna Afternoon", 'bangok_four_anna4_replay_start',
        locked=lambda: not renpy.exports.seen_label('a4romance'))

    # Bryce1
    fss.register_scene_select(bangok, "Drunk with Bryce", 'bangok_four_bryce1_apartment_decided', replay_scope=fss.extend_scope(
                        brycemood = 4,))

    # Bryce3
    fss.register_scene_select(bangok, "Bryce and Maverick at the BBQ", 'bangok_four_bryce3_replaylabel',
                                locked=lambda: (not renpy.store.persistent.bryce3skip) or (not renpy.store.persistent.bangok_dev),
                                replay_scope=fss.extend_scope_by_dict({
                                    'bangok_four_malepartners': 1,
                                }))

    fss.register_scene_select(bangok, "Bryce, Maverick, and Sebastian at the BBQ", 'bangok_four_bryce3_replaylabel',
                                locked=lambda: (not renpy.store.persistent.bryce3skip) or (not renpy.store.persistent.bangok_dev),
                                replay_scope=fss.extend_scope_by_dict({
                                    'bangok_four_malepartners': 1,
                                    'bangok_four_bryce1_unplayed': False,
                                    'bangok_four_xsebastian_unplayed': False,
                                    'bangok_four_bryce3_store.sebastian_in': True,
                                }))

    # Bryce4
    fss.register_scene_select(
        bangok,
        "Bryce4: Romantic Evening",
        'bangok_four_bryce4_replaylabel',
        locked=lambda: (not renpy.store.persistent.bryce4skip) or (not renpy.store.persistent.bangok_dev),
    )

    # Lorem2
    fss.register_scene_select(bangok, "Arrangement with Ipsum", 'bangok_four_xipsum_replay_start',
        locked=lambda: not renpy.store.persistent.lorem2skip)
    fss.register_scene_select(bangok, "Arrangement with Lorem and Ipsum", 'bangok_four_xipsum_replay_start',
        locked=lambda: not renpy.store.persistent.lorem2skip,
        replay_scope=fss.extend_scope_by_dict({
            'lorem2mood': 8,
            'bangok_four_xipsum.loremin': True,
        }))

    # Remy4
    fss.register_scene_select(
        bangok,
        "Remy4: Doing More",
        'bangok_remy4_more_sceneselect',
        locked=lambda: not renpy.store.persistent.remy4skip,
    )

    # xDamion
    fss.register_scene_select(bangok, "Improving Damion's Mood", 'bangok_four_xdamion_replay_start',
        locked=lambda: (not renpy.store.persistent.metdamion),
        replay_scope=fss.extend_scope(chap2clues=False, blood=False, chap2damionquestions=0, chap2facreza=False))

    # xIpsum2
    fss.register_scene_select(bangok, "Something Stimulating with Ipsum", 'bangok_four_xipsum2_replay_start',
        locked=lambda: (not renpy.store.persistent.bangok_four_xipsum2_skip) or (not renpy.store.persistent.bangok_dev))

    # xKatsu
    fss.register_scene_select(bangok, "Katsuharu's Special", 'bangok_four_xkatsu_replay_start',
        locked=lambda: not renpy.store.persistent.playedkatsu)

    # xSebastian
    fss.register_scene_select(bangok, "Sebastian Cave Night", 'bangok_four_xsebastian_replay_start',
        locked=lambda: not renpy.store.persistent.sebastianplayed,
        replay_scope=fss.extend_scope(mcwon=False))
    fss.end_replay_at_ml_node(ml.find_label('bangok_four_xsebastian_todaywasgreat_return'))

    add_voyeurism_scene_select(ml, fss)


def load_translations(mod_name):
    import io
    import os
    import os.path
    translations_path = os.path.join(modinfo.get_mod_path(mod_name), "resource/tl")
    # For each folder in the translations path, look for a `strings.py` file
    # If there are any non-folder files in the translations path, print a warn.
    if not os.path.exists(translations_path):
        print("{}: No translations folder found at {}".format(mod_name, translations_path))
        return
    for folder in os.listdir(translations_path):
        this_translation_path = os.path.join(translations_path, folder)
        if not os.path.isdir(this_translation_path):
            print("{} WARNING: {} is not a folder in {}".format(mod_name, folder, translations_path))
            continue
        strings_path = os.path.join(translations_path, folder, "strings.py")
        if os.path.exists(strings_path):
            try:
                in_file = io.open(strings_path, "rb")
                compiled = compile(in_file.read(), strings_path, 'exec')
                in_file.close()
                exec(compiled)
                print("{}: Loaded translations for {}".format(mod_name, folder))
            except Exception as e:
                print("{} ERROR: Exception in {}:".format(mod_name, strings_path))
                print(e)
    else:
        print("{}: No translations found in {}".format(mod_name, translations_path))


@loadable_mod
class BangOkMod(Mod):
    name = "BangOk"
    version = "2026-12-23-child_of_5e582d9"
    author = "4onenm"
    nsfw = True
    dependencies = ["MagmaLink", "CRAP", "?Side Images",  "?Scene Select"]

    @classmethod
    def mod_load(cls):
        from bangok_four.expressions import load_all_expressions, load_all_side_images

        load_all_expressions()
        if modinfo.has_mod("Side Images"):
            load_all_side_images()

        import jz_magmalink as ml
        ml.register_mod_settings(cls, screen='bangok_modsettings')

        link_scenes(ml)

        if modinfo.has_mod("Scene Select"):
            add_scene_select(ml)

    @classmethod
    def mod_complete(cls):
        load_translations(cls.name)
