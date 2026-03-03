define mc = DynamicCharacter("player_name", color="#c8ffc8")
define narrator = Character(None, kind=nvl)

define maya = Character("Maya", color="#ffb6c1")
define leo = Character("Leo", color="#add8e6")
define zara = Character("Zara", color="#98fb98")
define oscar = Character("Oscar", color="#ffd700")

define chef = Character("Chef", color="#ffaa44")
define owner = Character("Mr. Kim", color="#dda0dd")

default player_name = "Alex"
default loop_day = 1
default time_of_day = "morning"
default location = "cafe"

default satisfaction_maya = 0
default satisfaction_leo = 0
default satisfaction_zara = 0
default satisfaction_oscar = 0

default clue_maya = False
default clue_leo = False
default clue_zara = False
default clue_oscar = False
default clue_owner = False

default maya_told_story = False
default leo_told_dream = False
default zara_told_experiment = False
default oscar_told_song = False
default owner_hint_given = False
default loop_break_attempted = False

default loop_count = 0
default ending_triggered = False

init python:
    import random

    def satisfaction_level(val):
        if val >= 80:
            return "Best Friend"
        elif val >= 50:
            return "Friend"
        elif val >= 20:
            return "Acquaintance"
        else:
            return "Stranger"

    def clues_found():
        count = 0
        if clue_maya: count += 1
        if clue_leo: count += 1
        if clue_zara: count += 1
        if clue_oscar: count += 1
        if clue_owner: count += 1
        return count

screen stats():
    frame:
        xalign 1.0 yalign 0.0
        background "#000000aa"
        padding (10, 10)
        vbox:
            text "Time Loop Café" size 20 color "#ffffff"
            text "Loop: [loop_day]" size 18 color "#ffff88"
            text "Time: [time_of_day]" size 18 color "#88ff88"
            null height 5
            text "Clues: [clues_found()]/5" size 16 color "#aaaaff"
            text "Customers:" size 18 color "#ffffff"
            text "Maya: [satisfaction_level(satisfaction_maya)]" size 14 color "#ffb6c1"
            text "Leo: [satisfaction_level(satisfaction_leo)]" size 14 color "#add8e6"
            text "Zara: [satisfaction_level(satisfaction_zara)]" size 14 color "#98fb98"
            text "Oscar: [satisfaction_level(satisfaction_oscar)]" size 14 color "#ffd700"

screen locations():
    frame:
        xalign 0.0 yalign 0.0
        background "#000000aa"
        padding (10, 10)
        vbox:
            text "Locations:" size 20 color "#ffffff"
            textbutton "Café Counter" action [SetVariable("location", "counter"), Return("counter")]
            textbutton "Kitchen" action [SetVariable("location", "kitchen"), Return("kitchen")]
            textbutton "Back Room" action [SetVariable("location", "backroom"), Return("backroom")]

label start:
    python:
        player_name = renpy.input("What's your name?", default="Alex").strip()
        if not player_name:
            player_name = "Alex"
    show screen stats
    show screen locations
    jump intro

label intro:
    scene bg cafe
    "You work at a small, cozy café. Every day is the same."
    "The same customers order the same drinks. The same conversations."
    "But today, you notice something strange: the clock hasn't moved in hours."
    "You realize you're trapped in a time loop. The day keeps repeating."
    "You must figure out why—and how to break free."
    jump main_loop

label main_loop:
    while not ending_triggered:
        if time_of_day == "morning":
            $ time_of_day = "afternoon"
        elif time_of_day == "afternoon":
            $ time_of_day = "evening"
        else:
            $ time_of_day = "morning"
            $ loop_day += 1
            $ loop_count += 1
            "The world fades, and you wake up... it's morning again."
            if clues_found() >= 5 and not loop_break_attempted:
                jump break_loop_attempt

        if location == "counter":
            call counter_actions
        elif location == "kitchen":
            call kitchen_actions
        elif location == "backroom":
            call backroom_actions

    jump endings

label counter_actions:
    scene bg cafe
    "You're behind the counter. Customers sit at their usual tables."
    menu:
        "Serve Maya (artist)":
            call serve_maya
        "Serve Leo (writer)":
            call serve_leo
        "Serve Zara (scientist)":
            call serve_zara
        "Serve Oscar (musician)":
            call serve_oscar
        "Talk to Mr. Kim (owner)" if time_of_day == "evening":
            call talk_owner
        "Go elsewhere":
            pass
    return

label serve_maya:
    maya "The usual, please. A latte with oat milk."
    menu:
        "Make it perfectly":
            $ satisfaction_maya += 5
            maya "Perfect, as always."
            if not maya_told_story and satisfaction_maya >= 30:
                $ maya_told_story = True
                maya "You know, I've been dreaming of a painting I can't finish. A clock melting into a cup of coffee."
                $ clue_maya = True
        "Rush it":
            $ satisfaction_maya -= 3
            maya "This isn't right..."
    return

label serve_leo:
    leo "Black coffee, no sugar."
    menu:
        "Add a napkin with a doodle":
            $ satisfaction_leo += 5
            leo "Thanks. You know, I keep writing the same scene. A barista who remembers everything."
            if satisfaction_leo >= 30 and not leo_told_dream:
                $ leo_told_dream = True
                $ clue_leo = True
        "Just give the coffee":
            $ satisfaction_leo += 1
    return

label serve_zara:
    zara "Espresso, double shot."
    menu:
        "Ask about her work":
            $ satisfaction_zara += 3
            zara "I'm a physicist. I study time anomalies."
            if satisfaction_zara >= 30 and not zara_told_experiment:
                $ zara_told_experiment = True
                $ clue_zara = True
        "Just serve":
            $ satisfaction_zara += 1
    return

label serve_oscar:
    oscar "Tea, Earl Grey, hot."
    menu:
        "Hum a tune he likes":
            $ satisfaction_oscar += 5
            oscar "Ah, that melody. I've been humming it in my dreams."
            if satisfaction_oscar >= 30 and not oscar_told_song:
                $ oscar_told_song = True
                $ clue_oscar = True
        "Serve silently":
            $ satisfaction_oscar += 1
    return

label talk_owner:
    owner "Closing time. You've noticed it too, haven't you? The loop."
    menu:
        "Ask how to break it":
            if clues_found() >= 4:
                owner "You've gathered enough. Tonight, after closing, meet me in the back room."
                $ clue_owner = True
                $ owner_hint_given = True
            else:
                owner "You're not ready. Observe more."
        "I'm trying to understand":
            owner "The café is at the center. Look deeper."
    return

label kitchen_actions:
    scene bg kitchen
    "The kitchen is warm. Chef is busy preparing."
    menu:
        "Help Chef":
            chef "Thanks. You're the only one who notices I make the same dishes every day."
            $ satisfaction_maya += 1
            $ satisfaction_leo += 1
            $ satisfaction_zara += 1
            $ satisfaction_oscar += 1
        "Ask about the loop":
            chef "Loop? I just cook. But sometimes the clock... never mind."
        "Leave":
            pass
    return

label backroom_actions:
    scene bg backroom
    "The back room is cluttered with old furniture and boxes."
    menu:
        "Search for clues":
            if not clue_owner and owner_hint_given:
                "You find an old journal. It mentions a 'time anchor' in the café's foundation."
                $ clue_owner = True
            else:
                "Nothing new."
        "Wait for Mr. Kim" (if owner_hint_given and time_of_day == "evening"):
            call break_loop_attempt
        "Leave":
            pass
    return

label break_loop_attempt:
    $ loop_break_attempted = True
    owner "You've gathered the clues. The café was built on a temporal anomaly."
    owner "To break the loop, you must serve a special drink to all four customers at once, with intent."
    menu:
        "Prepare the drink":
            "You carefully craft a drink with ingredients symbolizing time, memory, and hope."
            "You serve Maya, Leo, Zara, and Oscar simultaneously."
            if satisfaction_maya >= 50 and satisfaction_leo >= 50 and satisfaction_zara >= 50 and satisfaction_oscar >= 50:
                jump ending_break_free
            else:
                "They drink, but nothing happens. You need stronger bonds."
                $ loop_break_attempted = False
        "Not yet":
            $ loop_break_attempted = False
    return

label endings:
    if loop_break_attempted and satisfaction_maya >= 50 and satisfaction_leo >= 50 and satisfaction_zara >= 50 and satisfaction_oscar >= 50:
        jump ending_break_free
    elif loop_day >= 30:
        jump ending_accept
    else:
        jump ending_ongoing

label ending_break_free:
    scene bg sunrise
    "The café shimmers. For the first time, the clock ticks forward."
    "The customers smile. They remember, too."
    "You've broken the loop. The café is free—and so are you."
    "THE END - Time Broken"
    $ ending_triggered = True
    return

label ending_accept:
    scene bg cafe_night
    "Thirty loops have passed. You've come to accept this life."
    "The customers are like family. The loop is your home now."
    "You choose to stay, serving coffee for eternity."
    "THE END - Peaceful Loop"
    $ ending_triggered = True
    return

label ending_ongoing:
    scene bg cafe
    "The loop continues. Maybe tomorrow you'll find the answer."
    "For now, you make another coffee."
    "THE END - (Keep playing)"
    $ ending_triggered = True
    return