label bangok_four_xdamion_equals_fuck:
    Dm arrogant bangok "I don't want to make assumptions about your species."
    Dm "But I assume you need to remove some layers for us to do this?"
    if bangok_four_playerhasdick == False:
        play sound "fx/undress.ogg"
        m "I stripped down fully, exposing my bare flesh to Damion."

label todo_out_of_content_bangok_four_xdamion_equals:
    play sound "fx/system3.wav"
    menu:
        s "Out of content. Rollback and save, or prepare to be dumped back at character select."
        "Character select":
            pass
    jump bangok_four_bryce3_somno_end
