# taiga1 kisalari: tek soru + sona saklanan cevap + basa donen son cumle (rehber: _skills/KISA_REHBER.md). BAS = ekrandaki kanca (en cok 7 kelime)
K={
'kurt':dict(bas=('WHO IS','THIS FOR?'),soru='Who is the scarecrow in the red shirt for?',s=[
 "Somebody put a red shirt on this scarecrow. In the middle of winter.",
 "Nothing grows here. So who is it for?",
 "The nearest village is a hundred and fifty miles away. And there's only one person in that house.",
 "She's eighty-one.",
 "A few weeks ago, something walked right up to her door. So she fired a gun to scare it off.",
 "But it could come back. And it mustn't know she's alone.",
 "That's who the shirt is for. A wolf.",
 "But why is she still out there?"]),
'torba':dict(bas=('GUESS WHAT','AMAZED HIM'),soru='What amazed the man who hid from the world for forty years?',s=[
 "This man hid in a Siberian forest for forty years. Guess what amazed him most.",
 "When they found him, he was barefoot, in a shirt made of sacking. His children had never seen bread.",
 "So they showed him the modern world. A television. A sawmill. A helicopter.",
 "He liked it. But that's not what got him.",
 "What got him was something you've probably thrown away this week.",
 "Lord, he said, what have they thought up. It's glass, but it crumples.",
 "A plastic bag.",
 "So what was he hiding from?"]),
'cavdar':dict(bas=('WHY GUARD','ONE PLANT?'),soru='Why would a family put a fence around one single plant?',s=[
 "This family put a fence around one single plant. And then they guarded it, day and night.",
 "It wasn't rare. There are whole fields of it. So why this one?",
 "They were hiding in a Siberian forest. And one morning in June, they opened the door, and it was snowing.",
 "The garden froze. By spring, they were eating bark.",
 "And then, in the middle of the peas, something came up that nobody had planted.",
 "One stalk of rye.",
 "It gave them eighteen grains. And that was all the rye they had in the world.",
 "It was four years before they let themselves cook any.",
 "So they built a fence."])}
if __name__=='__main__': [print(a,sum(len(x.split()) for x in k['s']),'kelime') for a,k in K.items()]
