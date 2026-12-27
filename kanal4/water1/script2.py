# spoken-style rewrite (same facts, same 29 lines, same key words for the graphics) -> lines.json (old one kept as lines_v1.json)
import json, os, shutil
L = [
"Okay, so this is a glass of water. Nothing special about it. But we're going to squeeze it, harder and harder, and we're never going to stop.",
"First, it'll cut through steel. Then it'll freeze, while it's still hot. Then it'll turn black. And somewhere near the end, it's going to stop being water at all.",
"Now, in school they probably told you that you can't compress water. And honestly, that's almost true. So let's start in the place where nature squeezes it the hardest.",
"This is the way down into the Mariana Trench. By the time you hit the bottom, there are nearly eleven kilometers of water sitting on your head, and the pressure is more than a thousand times what you're feeling right now.",
"In nineteen sixty, two men actually went down there, packed inside a steel ball. And at around nine thousand meters, one of the outer windows cracked, and the whole thing shook. They kept going anyway.",
"So what happens to the water at the bottom? Well, it shrinks. By about five percent. Which sounds like nothing.",
"Except, if water didn't shrink at all, the sea would be roughly thirty meters higher. So, goodbye New York.",
"Now push four times harder, and give that water one tiny hole to escape through. It comes out at almost three times the speed of sound.",
"Throw in a little sand, and, well, this is what water does to solid metal.",
"At around ten thousand atmospheres, it gets weird. The water freezes. At room temperature. And nobody cooled it down.",
"The molecules just get shoved so close together that they lock into a crystal.",
"And it's not the ice you've got in your drink, either. That ice floats. This one's heavier than water, so it'd sink like a stone.",
"Go past twenty-four thousand, and now you can have ice that's hotter than boiling water. If you touched it, it would burn you.",
"And for years, nobody had ever found this stuff in nature. Until some scientists took a closer look inside diamonds.",
"And there it was. Tiny bits of water, trapped hundreds of kilometers under our feet, and still being squeezed today.",
"To go any further, you need two diamonds, and some of the most powerful lasers on Earth. They fired them at a tiny layer of water, and for a few billionths of a second, it went past one million atmospheres.",
"And it turned into black ice. More than two thousand degrees, and somehow, still solid.",
"What's happening is, the oxygen stays put, while the hydrogen flows right through it, like a liquid. So it's solid and liquid, at the same time.",
"On Earth, it lasted an instant. But Uranus and Neptune could be full of it. Which means this black ice might actually be the most common kind of water in the universe.",
"Okay. Fifty million atmospheres. That's about what you'd expect in the heart of Jupiter. And no lab can hold water here, so all we've got is the theory. And the theory says, this is where water ends.",
"The molecules themselves break apart. What you're left with is hydrogen, and hydrogen peroxide. Yeah, the stuff people bleach their hair with.",
"But we said we're not stopping. So, inside a dead star, a white dwarf, even the atoms get crushed. And our whole glass is now about as small as a grain of sand.",
"Harder still, and you're inside a neutron star. There's no oxygen anymore. No hydrogen. Pretty much everything has turned into neutrons.",
"Our glass of water is now smaller than a bacterium. And it still weighs exactly as much as a glass of water.",
"Squeeze every ocean on Earth that hard, and the whole lot would fit inside one apartment building.",
"And then, there's the last step. You squeeze that glass until it's a trillion times smaller than a proton, and now, nothing in the universe can push back. It becomes a black hole.",
"And if Stephen Hawking was right, a black hole that small can't survive. It would be gone instantly, with the energy of a five megaton bomb.",
"All of that, out of one glass of water. So, can you compress water? Yeah. You can. You just have to never stop.",
"So, what should we crush next? Air, gold, or a diamond?"]
P = os.path.dirname(os.path.abspath(__file__)); f = f'{P}/lines.json'; old = json.load(open(f)); assert len(L) == len(old) == 29
if not os.path.exists(f'{P}/lines_v1.json'): shutil.copy(f, f'{P}/lines_v1.json')
json.dump([[o[0], n, *o[2:]] for o, n in zip(old, L)], open(f, 'w'), ensure_ascii=False, indent=1); print(sum(len(x.split()) for x in L), 'words')
