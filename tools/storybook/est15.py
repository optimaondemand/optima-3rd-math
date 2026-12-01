# Estimated timelines for the Chapter 15 review cuts (Q4: no audio yet). Same pace as est1207.py.
# When the lesson is voiced, replace these with the Scribe timelines and re-render with sound.
#   python3 est15.py   ->  timeline-3-15-0L-est.json (Learn video) + warm/w-3-15-0L-est.json (Warm-Up film)
import json
WD, SENT, COMMA, SECT = 0.33, 0.28, 0.1, 0.6
def words(text, t):
    out = []
    for w in text.split():
        out.append({"w": w, "t": round(t, 3), "e": round(t + WD * .85, 3)}); t += WD
        if w[-1] in '.!?': t += SENT
        elif w[-1] in ',:': t += COMMA
    return out, t
L = {
 '01': dict(
  warm="Hoo! It is 1792, and I am in Philadelphia. A brand new law says one dollar is one hundred cents. Mr. Rittenhouse is building the first United States Mint to make the new coins: copper cents, silver dimes, and silver dollars. He gave me a money box to count. Bills are dollars. Coins are cents. A little dot keeps them apart.",
  open="Hoo! In 1792, a new law made one dollar equal one hundred cents. Here is how to write money with dollars, a dot, and cents.",
  math=["Here are some bills and coins. Let's find how much money there is. Bills are dollars, so put them on the Dollars side. A five dollar bill and a one dollar bill make six dollars.",
        "Coins are cents. Group coins to make one dollar: two quarters and five dimes make one hundred cents, and one hundred cents make one dollar. Now there are seven dollars. The coins left are a dime, a nickel and two pennies: ten, fifteen, sixteen, seventeen cents.",
        "We write seven dollars and seventeen cents with a dollar sign, a seven, a dot, then one, seven. In cents, seven dollars is seven hundred cents, so the money is seven hundred seventeen cents.",
        "Watch out: after the dot there are always two digits. Four cents is zero, four. And three dollars and four cents is three, dot, zero, four."],
  close="Dollars on the left of the dot, two cent digits on the right. You can count it both ways. Hoo!"),
 '02': dict(
  warm="Hoo! It is 1795, and the Mint has made something new: a gold coin called an eagle. One eagle is worth ten dollars, as much as ten silver dollars! I have saved some money, but not ten dollars yet. So I count up. First I make the next whole dollar with coins. Then I count up by dollars, all the way to ten.",
  open="Hoo! An eagle coin is worth ten dollars. Here is how to find how much more money makes ten dollars: next dollar first, then the dollars.",
  math=["A muffin costs four dollars and twenty-seven cents. How much more makes ten dollars? Start at the price and count up. First make the next dollar. Twenty-seven cents and seventy-three cents make one hundred cents, so four dollars twenty-seven plus seventy-three cents is five dollars.",
        "Now count up by dollars: six, seven, eight, nine, ten. That is five more dollars. Put the hops together: seventy-three cents and five dollars make five dollars and seventy-three cents.",
        "You can also take away. Ten dollars is nine dollars and one hundred cents. One hundred cents take away twenty-seven cents is seventy-three cents. Nine dollars take away four dollars is five dollars. Same answer.",
        "Watch out: do not just take away the dollars and copy the cents. Check by adding back to ten."],
  close="Next dollar first, then the dollars. Coins up to the next dollar, bills up to ten. And always check by adding back to ten. Hoo!"),
 '03': dict(
  warm="Hoo! Today I am shopping at the High Street Market, under the long wooden sheds in the middle of the street. Farmers sell bread, cheese, eggs and jam. I want two things, so I add the prices. Dollars with dollars, cents with cents. And when my cents reach one hundred, I trade them for a dollar.",
  open="Hoo! At the High Street Market, I buy two things and add the prices. Here is how to add money, and what to do when the cents reach one hundred.",
  math=["A jar of pickles costs four dollars and eighty-six cents, and a pound of cheese costs two dollars and seventy-three cents. How much for both? Add the dollars first: four and two make six dollars.",
        "Now add the cents: eighty-six and seventy-three make one hundred fifty-nine cents. That is more than one hundred, so trade one hundred cents for one more dollar. Now there are seven dollars, and fifty-nine cents are left. The sum is seven dollars and fifty-nine cents.",
        "You can also make the next dollar: fourteen cents takes four eighty-six up to five dollars, and two dollars fifty-nine more makes seven fifty-nine.",
        "Watch out: never write three digits after the dot. If the cents make one hundred or more, trade."],
  close="Dollars with dollars, cents with cents, and trade one hundred cents for a dollar. Two digits after the dot, every time. Hoo!"),
 '04': dict(
  warm="Hoo! I am back at the High Street Market with my purse. I buy a jar of honey, and then I want to know how much money I have left. So I subtract. Dollars from dollars, cents from cents. And if I do not have enough cents, I break a dollar into one hundred cents.",
  open="Hoo! At the High Street Market, I buy something and want to know what is left. Here is how to subtract money, and what to do when the cents run short.",
  math=["Opti has eight dollars and thirty-four cents. He buys a basket for two dollars and fifty-eight cents. How much is left? Take away the dollars first: eight take away two is six dollars.",
        "Now the cents: thirty-four take away fifty-eight? There are not enough cents. So break one of the dollars into one hundred cents. Now there are five dollars and one hundred thirty-four cents. One hundred thirty-four take away fifty-eight is seventy-six cents. So five dollars and seventy-six cents are left.",
        "You can also take away to a whole dollar: thirty-four cents takes eight thirty-four down to eight dollars, and eight dollars take away two dollars twenty-four is five seventy-six.",
        "Watch out: never just copy the cents. If there are not enough cents, break a dollar."],
  close="Dollars from dollars, cents from cents, and when the cents run short, break a dollar into one hundred cents. Check by adding back. Hoo!"),
}
for k, d in L.items():
    tl = {"secs": {}, "estimated": True}; t = 0.8
    w, t = words(d['open'], t); tl['secs']['vid-open'] = {"start": 0.8, "words": w}; t += 1.2
    st = t; ms = []
    for s in d['math']:
        w, t = words(s, t); ms += w; t += SECT
    tl['secs']['vid-math'] = {"start": round(st, 3), "words": ms}; t += 0.6
    cs = t; w, t = words(d['close'], t); tl['secs']['vid-close'] = {"start": round(cs, 3), "words": w}
    tl['total'] = round(t + 1.5, 3)
    json.dump(tl, open('timeline-3-15-%s-est.json' % k, 'w'))
    w, t2 = words(d['warm'], 0.0)
    json.dump({"dur": round(t2, 3), "words": w, "estimated": True}, open('warm/w-3-15-%s-est.json' % k, 'w'))
    print('3.15.%s learn %.1fs (math %.1f, close %.1f) · warm %.1fs' % (k, tl['total'], st, cs, t2))
