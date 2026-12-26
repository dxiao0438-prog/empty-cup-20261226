"""What an Empty Coffee Cup Would Text You at 3 PM.

One text, <=160 chars, from an empty desk mug begging for a refill.
Judge weighs: on-brief mug voice first, then laugh-out-loud punchline,
recognisable mug personality, tightness, clean everyday humour.

Candidate pool (v1) with notes:
 1. "You said 'one more email' at noon. It's 3pm, I'm empty, and that
    email has grandchildren. Coffee, please."
    -> Relatable office lie + time-skip punchline; mug as witness.
 2. "It's me. Your mug. The one you kiss every morning and ghost every
    afternoon. 3pm. Coffee. Now."
    -> Dating-text voice; kiss/ghost contrast is very mug-specific.
 3. "I'm not saying I'm desperate, but I just tried to absorb coffee
    from a photo of coffee. It's 3pm. Refill me."
    -> Visual desperation gag; slightly generic narrator.
 4. "Your mug here. Empty since noon. I can see the coffee machine from
    here and it's seeing other people. Fix this."
    -> Jealousy angle; machine 'seeing other people' lands.
 5. "Breaking: local mug empty since noon, suspect last seen saying
    'after this meeting' three meetings ago. Refill requested."
    -> News-flash format; funny but format does the work, less mug voice.
 6. "Day 3 of being empty since noon: I've named the coffee stain
    inside me Gerald. He says refill us."
    -> Stain named Gerald is vivid; 'day 3' muddies the noon/3pm brief.
 7. "Hi, it's your mug. Empty since noon. The water bottle got refilled
    twice. Twice. I have a handle and feelings."
    -> Rivalry with water bottle; handle line is mug-specific.
 8. "I have one job and you've left me unemployed since noon. It's 3pm.
    Put coffee in me and nobody gets hurt."
    -> One-job premise strong; last clause a bit threat-y/generic.
 9. "3pm. Empty since noon. I survived your morning breath and two
    meetings. The least you can do is coffee."
    -> Morning-breath detail is intimate/mug-only; solid, mild punch.
10. "Please refill me before I start using my handle to wave down the
    intern. It's 3pm and I've been empty since noon."
    -> Handle-as-arm visual; intern adds office cast.
11. "I didn't choose the empty life. You chose it at noon and forgot me
    till 3. Coffee would be a great apology."
    -> Apology framing sweet; punchline soft.
12. "It's 3pm. I've been empty since noon, holding your pens like a
    hostage negotiator. Refill me or I tell the printer your secrets."
    -> Pen-holder demotion is real mug fear; two gags compete.

v1 pick: #1 (email grandchildren) -- clearest laugh, tight, on-brief.

v2 iteration (hybrids tested, char counts checked):
 A. #1 + "Refill me. I'm right here." (116)
    -> 'right here' adds desk presence, but dilutes the punchline ending.
 B. lowercase ghosting text signed "- your mug" (101)
    -> authentic texting voice, but no real punchline, only attitude.
 C. both-hands morning / ghosted by 3pm (115)
    -> sweet contrast; laugh is mild, more smile than out-loud.
 D. 'after this meeting' x three meetings (115)
    -> good escalation, but meeting gag is well-worn.
 E. "'One more email,' you said at noon. It's 3pm, that email has
    grandchildren, and I'm still empty. Coffee. Now." (109)
    -> v1 tightened: quote-first hook, 'please' dropped (brief says the
       mug has stopped being polite), staccato demand = texting rhythm.
 F. E + last sip is 'a stain with a backstory' (125)
    -> second gag competes with grandchildren; wordier, weaker.
 G. Gerald the stain alone (98) -> vivid, but loses the office-lie hook.
 H. water-bottle rivalry, lowercase (128) -> handle/feelings is great
    mug voice, but setup is long before the ask.
 I. email + Gerald combined (113) -> two punchlines, neither lands clean.
 J. kiss/ghost + tell the water bottle (107) -> charming, softer laugh.
v2 pick: E -- one joke, told in mug voice, no wasted words.

v3 iteration (identity fix): E never actually says it is a mug --
"I'm still empty" could be a person, which risks judge criterion 1/3.
Micro-variants tested (102-120 chars): third-person "your mug is
still empty" (flat), lowercase "hi, your mug" (voice good, hook lost),
"Your mug here." opener (clear, but spends the first beat on ID),
"I'm your empty mug" mid-sentence (identity lands inside the joke,
no extra beat). "grandchildren" -> "great-grandchildren" for one
more notch of absurd escalation in the same word count class.
Final: identity explicit, noon->3pm arc, one punchline, staccato ask.
"""

import os

TEXT = (
    "You said 'one more email' at noon. It's 3pm, I'm your empty mug, "
    "and that email has great-grandchildren. Coffee. Now."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
