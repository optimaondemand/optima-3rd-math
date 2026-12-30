import ch1kit
from ch1kit import *
from ch1a import tr,cw
from ch2a import SW,BARC,s0,s1,SOR
from ch2b import wr,WP
MUSQ='Johann Pachelbel, Canon in D major. "Canon in D Major" by Kevin MacLeod (incompetech.com), CC BY 3.0, via Wikimedia Commons.'
U4=dict(n=4,unit=4,title="The King's Garden",icon='🍐',music='pachelbel-canon-macleod.mp3',era='Music from the late 1600s',cap="Johann Pachelbel wrote this in the late 1600s, about the time the King's garden was new. Press play if you'd like to rest and listen.",mus=MUSQ,
 css='<style>body.sb .sb-prog,body.sb .sb-tab[aria-selected="true"],body.sb .sb-pstep[aria-current="step"] .num{background:#5B2A57}body.sb .sb-pstep[aria-current="step"]{border-color:#5B2A57}body.sb .sb-chap{color:#5B2A57}.pic{display:block;width:100%;max-width:560px;margin:10px auto 4px}.pic text{font-family:Nunito,Arial,sans-serif;font-weight:900}</style>\n')
PCR="Jean-Baptiste de La Quintinie, plan of the King's Kitchen Garden at Versailles, from his book Instruction pour les jardins fruitiers et potagers (Paris, 1716 edition). Public domain, via Wikimedia Commons."
OCR='Étienne Allegrain and Jean-Baptiste Martin, The Orangerie of the Château de Versailles (about 1695). Château de Versailles. Public domain, via Wikimedia Commons.'
FCR='Louise Moillon, Still Life with a Basket of Fruit and a Bunch of Asparagus (1630). Art Institute of Chicago. Public domain, via Wikimedia Commons.'
CCR='Louise Moillon, Still Life with a Bowl of Strawberries, Basket of Cherries, and Branch of Gooseberries (1631). Public domain, via Wikimedia Commons.'
PLAN=('sb-king-plan.jpg','An old printed map of a garden, seen from above. In the middle, a round fountain is surrounded by square garden beds in rows.',"A map of the King's kitchen garden at Versailles, in France.",PCR)
ORA=('sb-king-orangerie.jpg','A painting of a huge palace and garden. Orange trees grow in boxes beside a round pool, and people walk down wide stone stairs.','The orange tree garden at Versailles, painted about 1695.',OCR)
FRU=('sb-king-fruit.jpg','A painting of a basket full of peaches, plums, cherries and grapes. A bundle of asparagus lies beside it.','Fruit and asparagus, painted by Louise Moillon in 1630.',FCR)
BER=('sb-king-berries.jpg','A painting of a bowl of strawberries and a basket of cherries. One cherry sits on the table by itself.','Strawberries and cherries, painted by Louise Moillon in 1631.',CCR)
dSQ=('sb-king-squares.jpg','A close-up of the map. Sixteen garden beds stand in 4 rows of 4 around a round fountain.','Count the garden beds around the fountain. There are 4 rows, with 4 beds in each row.',PCR)
dBED=('sb-king-bed.jpg','A close-up of one garden bed on the map. A path runs down the middle and splits it into two parts.','This is one garden bed. A path down the middle splits it into two smaller parts.',PCR)
dBUN=('sb-king-bundle.jpg','A close-up of a bundle of asparagus tied with a thin twig.','The asparagus is tied in a bundle. If every bundle has the same number, you can count bundles.',FCR)
dTRE=('sb-king-trees.jpg','A close-up of orange trees. Each tree grows in its own wooden box.','Look under the big trees. Each tree has its own wooden box. That is 1 tree in each box.',OCR)
dCHE=('sb-king-cherry.jpg','A close-up of a basket full of cherries. One cherry is on the table outside the basket.','The basket is full. One cherry is left over on the table!',CCR)
dAPR=('sb-king-apricots.jpg','A close-up of three small apricots together on top of the fruit.','Find the three small apricots at the top. Two of them make a pair. One is left over.',FCR)
dROW=('sb-king-rows.jpg','A close-up of two small gardens on the map. Each one has rows and rows of plants.','Each dot is a plant. If you know how many rows there are and how many plants are in each row, you can find them all.',PCR)
dCON=('sb-king-cones.jpg','A close-up of a tall orange tree beside some small pointed bushes. Two people stand near the tree.','Look at the big tree and the little pointed bushes. About how many times as tall is the tree?',OCR)
dSTA=('sb-king-stairs.jpg','A close-up of wide stone stairs. There is one set of stairs, then a flat part, then another set of stairs.','You go down one set of stairs. You walk across the flat part. Then you go down the next set.',OCR)
S22='<b>MA.3.NSO.2.2</b> Explore multiplication of two whole numbers with products from 0 to 144, and related division facts.'
S24='<b>MA.3.NSO.2.4</b> Multiply two whole numbers from 0 to 12 and divide using related facts with procedural reliability.'
A11='<b>MA.3.AR.1.1</b> Apply the distributive property to multiply a one-digit number and two-digit number. Apply properties of multiplication to find a product of one-digit whole numbers.'
A21='<b>MA.3.AR.2.1</b> Restate a division problem as a missing factor problem using the relationship between multiplication and division.'
A22='<b>MA.3.AR.2.2</b> Determine and explain whether an equation involving multiplication or division is true or false.'
A23='<b>MA.3.AR.2.3</b> Determine the unknown whole number in a multiplication or division equation, relating three whole numbers, with the unknown in any position.'
A31='<b>MA.3.AR.3.1</b> Determine and explain whether a whole number from 1 to 1,000 is even or odd.'
GRP='Press <b>Check my groups</b>.'; ARR='Press <b>Check my array</b>.'; SPL='Press <b>Check my split</b>.'; SLT='Press <b>Check my cards</b>.'; bx_='[data-z="box"]'
def X(a,l): return [(f'{a} × {b} =',a*b) for b in l]
RED,YL,NV='#E0483E','#F2B705','#0E1C42'
def _c(x,y,c=RED,r=9): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{NV}" stroke-opacity=".35"/>'
def pgroups(g,k,left=0,word='',c=RED):
    pr=2 if k==4 else min(k,3) if k<=9 else 5; rows=-(-k//pr); bw=pr*22+18; bh=rows*22+16; per=min(g,5); W=per*(bw+10); R=-(-g//per); lh=44 if left else 0
    s=f'<svg class="pic" style="max-width:{min(W,560)}px" viewBox="0 0 {W} {R*(bh+10)+lh}" role="img" aria-label="{g} {word or "groups"} with {k} counters in each{f", and {left} left over" if left else ""}">'
    for i in range(g):
        x=5+(i%per)*(bw+10); y=2+(i//per)*(bh+10); s+=f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="14" fill="#FFFDF7" stroke="#8A6D3B" stroke-width="2.5"/>'+''.join(_c(x+20+(j%pr)*22,y+19+(j//pr)*22,c) for j in range(k))
    s+=''.join(_c(W/2-(left-1)*12+j*24,R*(bh+10)+16,YL) for j in range(left))+(f'<text x="{W/2}" y="{R*(bh+10)+41}" font-size="13" text-anchor="middle" fill="#5B4210">left over</text>' if left else '')
    return s+'</svg>'
def parr(r,c,at=None,rat=None,labs=()):
    D=24; g=20 if at else 0; h=20 if rat else 0; W=c*D+g+16; H_=r*D+h+(28 if labs and at else 12); s=f'<svg class="pic" style="max-width:{W+(80 if rat and labs else 0)}px" viewBox="0 0 {W+(80 if rat and labs else 0)} {H_}" role="img" aria-label="An array with {r} rows and {c} in each row{", split into two parts" if at or rat else ""}">'
    for i in range(r):
        for j in range(c): s+=_c(20+j*D+(g if at and j>=at else 0),16+i*D+(h if rat and i>=rat else 0))
    if at:
        x=8+at*D+g/2; s+=f'<rect x="{x-4}" y="2" width="8" height="{r*D+6}" rx="4" fill="#E3BC7A" stroke="#8A6D3B"/>'
        if labs: s+=f'<text x="{8+at*D/2}" y="{r*D+24}" font-size="14" text-anchor="middle" fill="{NV}">{labs[0]}</text><text x="{8+at*D+g+(c-at)*D/2}" y="{r*D+24}" font-size="14" text-anchor="middle" fill="{NV}">{labs[1]}</text>'
    if rat:
        y=4+rat*D+h/2; s+=f'<rect x="4" y="{y-4}" width="{c*D+8}" height="8" rx="4" fill="#E3BC7A" stroke="#8A6D3B"/>'
        if labs: s+=f'<text x="{W+36}" y="{8+rat*D/2}" font-size="14" text-anchor="middle" fill="{NV}">{labs[0]}</text><text x="{W+36}" y="{8+rat*D+h+(r-rat)*D/2}" font-size="14" text-anchor="middle" fill="{NV}">{labs[1]}</text>'
    return s+'</svg>'
FI=['#FFFFFF','#DCCFF7','#CDEBDB','#FFE9A8']
def pbar(rows,alt):
    big=max(sum(v for v,_,_ in r) for _,r in rows); K=430/big; s=f'<svg class="pic" viewBox="0 0 560 {len(rows)*56+4}" role="img" aria-label="{alt}">'
    for i,(t,r) in enumerate(rows):
        x=112; s+=f'<text x="102" y="{i*56+33}" font-size="15" text-anchor="end" fill="{NV}">{t}</text>'
        for v,l,c in r: s+=f'<rect x="{x:.1f}" y="{i*56+6}" width="{v*K:.1f}" height="44" fill="{FI[c]}" stroke="{NV if c else "#6B46C1"}" stroke-width="2.5"{"" if c else " stroke-dasharray=&quot;6 4&quot;"}/><text x="{x+v*K/2:.1f}" y="{i*56+34}" font-size="16" text-anchor="middle" fill="{NV}">{l}</text>'; x+=v*K
    return (s+'</svg>').replace('&quot;','"')
L={}
# ───────────── 3.04.01
L['3.04.01']=dict(id='3.04.01',title='Looking Back at Multiplication',place='Versailles, France · about 1683',art=PLAN,detail=dSQ,std=S22+'<br>'+A11,
 eq='What does it mean to multiply?',eqpic=ways([('Equal groups','3 groups of 5'),('Add again and again','5 + 5 + 5'),('Multiply','3 × 5 = 15')]),eqline='<b>Multiply</b> to put equal groups together.',
 objs=['Make equal groups and rows.','Write a multiplication equation for what you made.','Turn an array and see that the product is the same.'],
 film='Rows in the Garden',arth='4 rows of 4',today='when groups are equal, you can multiply.',
 notes='Students fill equal groups and lay strips in rows, and then write the multiplication. Stress <b>the first number tells how many groups, and the second number tells how many in each group</b>. Watch for students who add the two factors (7 + 2 for 7 groups of 2).',
 ft='Times 0 and Times 1',facts=[('4 × 0 =',0),('7 × 0 =',0),('9 × 1 =',9),('6 × 1 =',6),('0 × 8 =',0),('1 × 5 =',5),('3 × 0 =',0),('1 × 9 =',9),('0 × 6 =',0),('1 × 7 =',7)],
 rk='Remember from 2nd grade',rh='Skip count',rok='Yes! You were already counting equal groups.',rb=f'<div class="sb-q">Count by 2s: 2, 4, 6, {n(8,"2 more than 6.")}, 10. &nbsp; Count by 5s: 5, 10, {n(15,"5 more than 10.")}, 20.</div>',
 vid='Groups, Rows and Products',
 scr=["Long ago, the King of France had a huge kitchen garden. This is a real map of it! Find the round fountain in the middle. The garden beds stand in neat rows around it. When things are in equal rows, you don't have to count them one by one. Today you will find a faster way.",
  'A gardener puts six plums in each of three baskets. Fill the baskets. Then find out how many plums there are.',
  'You made three equal groups of six. Six and six and six is eighteen. You can write that as three times six.',
  'Welcome to the Lesson. Lay strips in rows to make an array. The number of rows comes first. Then say how many are in each row.',
  'Two jobs. First, build an array two ways and compare them. Then find out which groups are equal.',
  'Now you try. Plant a window box with rows of flowers. Then draw a story of your own.',
  'Last stop. Find out how many lettuces are in a garden bed. Then help Sam, who added when he should have multiplied.',
  'You can see multiplication in groups and in rows. Next time, you will break a hard one into two easy ones.'],
 learn=card('Learn','Rows make an array','<p style="margin:0">This array has 3 rows, with 7 in each row.</p>'+parr(3,7)+tr(['Add: 7 + 7 + 7 = 21','Multiply: 3 × 7 = <b>21</b>'])+P('3 and 7 are the <b>factors</b>. 21 is the <b>product</b>.'))
  +card('Learn','What each number tells you',ways([('3 × 7','3 rows of 7'),('First factor','How many groups or rows'),('Second factor','How many in each one'),('Product','How many in all')]))
  +crew('Four ways to see 3 × 7','I see 3 groups. I put 7 in each group.','I draw 3 rows of dots, with 7 dots in each row.','I count by 7s: 7, 14, 21.','I say it in words: "3 rows of 7 is 21."'),
 jobs=[
 ('Think: Plums in Baskets','A gardener puts <b>6 plums</b> in each of <b>3 baskets</b>. How many plums are there in all?','Three baskets and a box of counters. Each counter is a plum.',[
   step('Fill the baskets','Drag <b>6</b> counters into every basket. '+GRP,need='g',cue=s0),
   step('Add the plums',q=f'6 + 6 + 6 = {n(18,"6 and 6 is 12. Then 6 more.")} plums'),
   step('Write it a shorter way',q=f'{n(3,"How many baskets are there?")} groups of {n(6,"How many plums are in one basket?")} is 18. So 3 × 6 = {n(18,"How many plums did you count?")}')],
  groups('g','g411','make',3,6,word='basket'),['Every basket needs the same number.','Add one basket at a time.','3 × 6 means 3 groups of 6.'],'ctr-share','atlas','I don\u2019t count from 1. I count the baskets by 6s.','<b>3 × 6 = 18.</b> There are 18 plums in all.'),
 ('Your Turn: Build an Array','Build an array with <b>3 rows</b> and <b>7 in each row</b>.','A mat and some strips of counters. The strips have different lengths.',[
   step('Lay the rows','Find the strips that have <b>7</b> counters. Lay <b>3</b> of them on the mat. '+ARR,need='a',cue=bx_),
   step('Add the rows',q=f'7 + 7 + 7 = {n(21,"7 and 7 is 14. Then 7 more.")}'),
   step('Multiply',q=f'{n(3,"How many rows did you lay?")} × {n(7,"How many counters are in one row?")} = {n(21,"It is the same as 7 + 7 + 7.")}')],
  arr('a','a412',3,7,[6,8,7]),['Count the counters on a strip before you use it.','Each strip is 1 row.','The number of rows comes first when you write it.'],'ctr-array','hazel','I touch each row and say, "7, 14, 21."','<b>3 × 7 = 21</b>'),
 ('Turn It Around','Is <b>2 × 8</b> the same amount as <b>8 × 2</b>?','Two mats. You will build one array on each.',[
   step('Build 2 rows of 8','Lay <b>2</b> rows with <b>8</b> in each row. '+ARR,need='a',cue=bx_),
   step('Build 8 rows of 2','Lay <b>8</b> rows with <b>2</b> in each row. '+ARR,need='b',cue='[data-for="b"] '+bx_),
   step('Write both products',q=f'2 × 8 = {n(16,"8 and 8.")} &nbsp; 8 × 2 = {n(16,"Count your rows by 2s.")}'),
   step('Tell what you see',**wr('w-turn','Turn It Around','Both arrays have … If I turn one, …','Tip your head to the side and look at one array. What happens to the rows? Why is the product the same?',['the rows','the product']))],
  arr('a','a413a',2,8,[8,7,2])+arr('b','a413b',8,2,[2,8,3]),['2 × 8 means 2 rows of 8.','8 × 2 means 8 rows of 2.','Did you add or take away any counters when you turned it?'],'ctr-array','cora','The factors can trade places. The product stays the same.','<b>2 × 8 = 16 and 8 × 2 = 16.</b> You can multiply in any order.'),
 ('Are the Groups Equal?','You can only multiply when every group is <b>equal</b>. Which of these can you write with ×?','Six cards and two trays.',[
   step('Sort the cards','Drag each card into a tray. '+SOR,need='sort',cue=cw),
   step('Write two with ×',q=f'4 + 4 + 4 + 4 = {n(4,"How many 4s are there?")} × 4 = {n(16,"4 and 4 is 8. 8 and 8 is 16.")}<br>9 + 9 = {n(2,"How many 9s are there?")} × 9 = {n(18,"9 and 9.")}')],
  trays('sort','t414',['Equal groups: I can use ×','Not equal'],['4 + 4 + 4 + 4','6 + 6 + 5','9 + 9','3 + 2 + 3','2 + 2 + 2 + 2 + 2','8 + 7'],[0,1,0,1,0,1],['Every group has 4.','One group has only 5.','Both groups have 9.','Look at the middle group.','Every group has 2.','8 and 7 are close, but they are not the same.']),['Look at every number on the card. Are they all the same?','Count how many groups there are. That is the first factor.','5 groups of 2 is 5 × 2.'],'ctr-share','felix','If even one group is different, I can\u2019t multiply.',''),
 ('On Your Own: A Window Box','Plant <b>5 rows</b> of flowers with <b>5 flowers</b> in each row. How many flowers did you plant?','A mat and strips of counters. Each counter is a flower.',[
   step('Plant the rows','Build the array. '+ARR,need='a',cue=bx_),
   step('Write the equation',q=f'{n(5,"How many rows?")} × {n(5,"How many in each row?")} = {n(25,"Count by 5s, five times.")} flowers')],
  arr('a','a415',5,5,[5,4,6]),['Read the story again. How many rows? How many in each row?','Count by 5s as you touch each row.'],'ctr-array','atlas','5 rows of 5 makes a square!','<b>5 × 5 = 25</b>'),
 ('On Your Own: Draw a Story','Make up a story for <b>3 × 9</b>.','A blank sheet of paper to draw on.',[
   step('Draw equal groups','Draw <b>3</b> groups with <b>9</b> dots in each group. Press <b>Check my drawing</b>.',need='p',cue='canvas'),
   step('Write your story',**wr('w-story','A Story for 3 × 9','There are 3 … Each one has 9 …','Write a story for 3 × 9. End with a question.',['what the 3 groups are','9 in each group','a question'])),
   step('Solve your story',q=f'3 × 9 = {n(27,"9 and 9 is 18. Then 9 more.")}')],
  paper('p','p416',3,why='Draw 3 groups. Put 9 dots in each one.',ok='Now count the dots in each group to be sure.'),['3 is how many groups. 9 is how many in each group.','Groups can be bags, boxes, cars or tables.','Count by 9s: 9, 18, …'],'ctr-share','hazel','I pick something that comes in groups, like flowers in vases.',''),
 ('Rows of Lettuce','A garden bed has <b>6 rows</b> of lettuce. There are <b>6 lettuces</b> in each row. How many lettuces are in the bed?','A mat and strips of counters.',[
   step('Build the garden bed','Lay the rows. '+ARR,need='a',cue=bx_),
   step('Answer the question',q=f'{n(6,"How many rows?")} × {n(6,"How many in each row?")} = {n(36,"5 rows of 6 is 30. Then 1 more row.")} lettuces')],
  arr('a','a417',6,6,[6,5,7]),['Each strip is one row of lettuce.','Count by 6s: 6, 12, 18, …'],'ctr-array','cora','I say what my answer means: "36 lettuces," not just "36."',''),
 ('Sam Added','There are <b>7 vases</b> with <b>2 flowers</b> in each vase. Sam wrote, "7 + 2 = <b>9</b> flowers." Is he right?','Seven vases and a box of counters.',[
   step('Show the flowers','Put <b>2</b> counters in every vase. '+GRP,need='g',cue=s0),
   step('Write the right equation',q=f'7 × 2 = {n(14,"Count the flowers by 2s.")} flowers'),
   step('Help Sam',**wr('w-sam','Sam Added','Sam, the 7 tells how many … and the 2 tells …','Tell Sam why he can\u2019t add 7 and 2.',['what the 7 means','what the 2 means']))],
  groups('g','g418','make',7,2,word='vase'),['Look at your vases. Are there really only 9 flowers?','7 is a number of vases. 2 is a number of flowers.','Add a 2 for every vase.'],'ctr-share','felix','I ask, "9 what?" Seven vases and two flowers don\u2019t go together.','<b>7 × 2 = 14.</b> Sam added the vases to the flowers.')],
 check=['I can make equal groups and rows.','I can write a multiplication equation.','I know the factors can trade places.'],nexth='Strategies for Finding the Product',nextp='Next time you will split a hard multiplication into two easy ones.',
 lv=['How many are there in all? Look for equal rows.',"Here is a garden with four rows. There are ten carrots in each row.\nYou could count every carrot. That would take a while! But the rows are equal, so you can add. Ten and ten and ten and ten is forty.\nThere is a shorter way to write it. Four rows of ten. Four times ten equals forty.\nFour tells how many rows. Ten tells how many are in each row. Those two numbers are the factors. Forty is the product. It tells how many in all.\nNow turn the garden sideways. Do you see ten rows, with four in each row? Ten times four is forty, too. We didn't add any carrots, and we didn't take any away. We only turned them.\nWatch out! Don't add the factors. Four plus ten is fourteen, and there are a lot more than fourteen carrots here. Each row has ten of them.\nSo ask yourself two questions. How many groups are there? How many are in each group?",'Find the groups. Count how many are in each one. Then multiply. Your turn!'],
 kw=['factor','product','array','equal groups'],
 gl=[('factor','A number you multiply.',1,['factors']),('product','The answer when you multiply.',1,['products']),('array','Things set out in equal rows.',1,['arrays']),('equal groups','Groups that all have the same number.',1,[]),('multiply','To put equal groups together.',0,['multiplication'])])
# ───────────── 3.04.02
L['3.04.02']=dict(id='3.04.02',title='Strategies for Finding the Product',place='Versailles, France · about 1683',art=PLAN,detail=dBED,std=A11+'<br>'+S24,
 eq='What can you do when a multiplication is hard?',eqpic=parr(7,7,at=5,labs=('7 × 5','7 × 2')),eqline='<b>Split it</b> into two easy ones. Then add.',
 objs=['Split an array into two smaller arrays.','Multiply each part and add the products.','Use doubles and tens to find a product.'],
 film='A Path Through the Garden',arth='Split it in two',today='you can split an array into two parts and add the parts.',
 notes='Students lay a stick across an array, find each part, and add. Stress <b>only one factor gets split; the other one stays the same in both parts</b>. Watch for students who forget to multiply the second part (6 × 12 = 60 + 2).',
 ft='Times 2',facts=X(2,[3,6,8,9,4,7,5,2,10,1]),
 rk='Remember from the last lesson',rh='Rows and products',rok='Yes! Today you will put easy ones like these to work.',rb=f'<div class="sb-q">2 rows of 7 is {n(14,"7 and 7.")}. &nbsp; 5 rows of 7 is {n(35,"Count by 5s, seven times.")}.</div>',
 vid='Split, Multiply, Add',
 scr=["Look closely at one bed in the King's garden. Do you see the path down the middle? It splits one big bed into two smaller ones. The gardener could count each side and then put them together. You can do that with a hard multiplication, too. Split it, and it gets easy.",
  'Seven rows of seven is a hard one. Lay the stick so there are five in each row on one side. Then find both parts.',
  'Seven fives is thirty-five, and seven twos is fourteen. Put them together, and you get forty-nine.',
  'Welcome to the Lesson. Pick one factor to split. Multiply each part. Then add the two products.',
  'Two jobs. First, split the rows in half and use a double. Then start with ten rows and take one away.',
  'Now you try. Split an array any way you like. Then find the missing numbers in some splits.',
  'Last stop. Find out how many chairs are set up for a show. Then help Lena, who forgot part of the second array.',
  'When a multiplication is hard, split it. You can use fives, tens, or doubles. Next time, we look back at division.'],
 learn=card('Learn','Split one factor','<p style="margin:0">Find 8 × 8. Split each row of 8 into 5 and 3.</p>'+parr(8,8,at=5,labs=('8 × 5','8 × 3'))+tr(['8 × 5 = 40','8 × 3 = 24','40 + 24 = 64'])+P('So 8 × 8 = <b>64</b>. The 8 rows stay the same. Only the other 8 gets split.'))
  +card('Learn','Three good helpers',ways([('Fives','7 × 3 is 5 × 3 and 2 × 3'),('Doubles','6 × 3 is 3 × 3, two times'),('Tens','9 × 3 is 10 × 3, take away one 3')]))
  +crew('Four ways to find 8 × 8','I split it with 5s: 40 and 24.','I draw the array and cut it down the middle: 32 and 32.','I start at 10 rows of 8. Then I take away 2 rows: 80 \u2212 16.','I check by splitting it a different way. I should get 64 both times.'),
 jobs=[
 ('Think: Seven Rows of Seven','How can you find <b>7 × 7</b> if you don\u2019t know it yet?','An array with 7 rows and 7 in each row. There is one stick on the table.',[
   step('Split the array','Lay the stick so there are <b>5</b> in each row on the left side. '+SPL,need='s',cue=s0),
   step('Find each part',q=f'Left: 7 × 5 = {n(35,"Count by 5s, seven times.")} &nbsp; Right: 7 × 2 = {n(14,"Double 7.")}'),
   step('Put them together',q=f'35 + 14 = {n(49,"30 and 10 is 40. 5 and 4 is 9.")}. So 7 × 7 = {n(49,"Add the two parts.")}')],
  split('s','p421',7,7,at='5',why='Count from the left. Leave 5 columns on the left side of the stick.'),['5s are easy to count.','If 5 are on the left, how many are left in each row on the right?','Add the two parts to get the whole array.'],'ctr-array','atlas','I always look for a 5 first.','<b>7 × 7 = 35 + 14 = 49</b>'),
 ('Your Turn: Split 8 × 8','Find <b>8 × 8</b>. Split each row into <b>5 and 3</b>.','An array with 8 rows and 8 in each row, and a stick.',[
   step('Lay the stick','Split each row into 5 and 3. '+SPL,need='s',cue=s0),
   step('Find each part',q=f'8 × 5 = {n(40,"Count by 5s, eight times.")} &nbsp; 8 × 3 = {n(24,"8 and 8 is 16. Then 8 more.")}'),
   step('Add the parts',q=f'8 × 8 = 40 + 24 = {n(64,"40 and 20 is 60. Then 4 more.")}')],
  split('s','p422',8,8,at='5,3',why='One side needs 5 in each row. The other side needs 3 in each row.'),['The stick stands up between two columns.','Both parts still have 8 rows.','40 and 24 more.'],'ctr-array','hazel','I write the two parts right on my picture so I don\u2019t forget one.','<b>8 × 8 = 64</b>'),
 ('Use a Double','You know <b>3 × 6</b>. Use it to find <b>6 × 6</b>.','An array with 6 rows and 6 in each row. This time the stick lies flat.',[
   step('Split the rows in half','Lay the stick so there are <b>3 rows</b> above it and <b>3 rows</b> below it. '+SPL,need='s',cue=s0),
   step('Find one half',q=f'3 × 6 = {n(18,"6 and 6 is 12. Then 6 more.")}'),
   step('Double it',q=f'18 + 18 = {n(36,"10 and 10 is 20. 8 and 8 is 16.")}. So 6 × 6 = {n(36,"It is two groups of 18.")}')],
  split('s','p423',6,6,dir='row',at='3',why='Count the rows above the stick. Half of 6 rows is 3 rows.'),['Half of 6 is 3.','Both halves are 3 rows of 6.','Double means two of the same thing.'],'ctr-array','felix','If the rows double, the product doubles, too.','<b>6 × 6 is double 3 × 6. 18 + 18 = 36</b>'),
 ('Start With Ten','Use <b>10 × 8</b> to find <b>9 × 8</b>.','A mat with 10 rows on it. There are 8 in each row.',[
   step('Find 10 rows',q=f'10 × 8 = {n(80,"10 groups of 8 is 8 tens.")}'),
   step('Make it 9 rows','You only need <b>9</b> rows. Take <b>1</b> row off the mat and put it in the box. '+ARR,need='a',cue='[data-p="m-tray-9"]'),
   step('Find 9 rows',q=f'80 \u2212 {n(8,"How many were in the row you took away?")} = {n(72,"80 take away 8.")}. So 9 × 8 = {n(72,"Read the line above.")}')],
  arr('a','a424',9,8,[8],start=10,ok='Now there are 9 rows.'),['10 × 8 is 8 tens.','You took away one whole row. How many counters are in a row?','80 \u2212 8.'],'ctr-array','cora','Take away a whole row of 8, not just 1 counter.','<b>9 × 8 = 80 \u2212 8 = 72</b>'),
 ('On Your Own: Split It Your Way','Find <b>9 × 9</b>. You choose where to split it.','An array with 9 rows and 9 in each row, and a stick.',[
   step('Lay the stick','Put it anywhere that makes two parts you know. '+SPL,need='s',cue=s0),
   step('Tell what you did',**wr('w-way','Split It Your Way','I split 9 into … and … The parts are …','What are your two parts? Write both multiplications and both products.',['where you split it','both products'])),
   step('Find the product',q=f'9 × 9 = {n(81,"Try 9 × 5 = 45 and 9 × 4 = 36. Add them.")}')],
  split('s','p425',9,9),['5 and 4 is a good way to split 9.','Each part has 9 rows.','Add your two products.'],'ctr-array','atlas','My friend split it a different way, and we both got the same product.','<b>9 × 9 = 81.</b> Any split works!'),
 ('On Your Own: Missing Parts','These splits are missing a number.','Three equations and some number cards.',[
   step('Find the missing numbers','Lay a card in each empty space. '+SLT,need='slots',cue=cw),
   step('Finish one',q=f'7 × 3 = 15 + 6 = {n(21,"15 and 5 is 20. Then 1 more.")}')],
  slots('slots','s426',[['7 × 3 = 5 × 3 +','_','× 3'],['6 × 3 = 5 × 3 +','_','× 3'],['8 × 9 = 4 × 9 +','_','× 9']],['4','3','2','1','5'],['2','1','4'],['5 rows and how many more rows makes 7 rows?','5 rows and how many more rows makes 6 rows?','4 rows and how many more rows makes 8 rows?']),['Look only at the number that was split.','7 is 5 and what?','8 is 4 and what?'],'ctr-array','hazel','I think about rows. 7 rows is 5 rows and some more rows.',''),
 ('Chairs for a Show','There are <b>4 rows</b> of chairs. Each row has <b>12 chairs</b>. How many chairs are there?','An array with 4 rows and 12 in each row, and a stick.',[
   step('Make a ten','Split each row into <b>10 and 2</b>. '+SPL,need='s',cue=s0),
   step('Find each part',q=f'4 × 10 = {n(40,"4 tens.")} &nbsp; 4 × 2 = {n(8,"4 and 4.")}'),
   step('Answer the question',q=f'There are {n(48,"Add the two parts.")} chairs.')],
  split('s','p427',4,12,at='10,2',why='One side needs 10 in each row. The other side needs 2.'),['12 is 10 and 2.','Both parts have 4 rows.'],'ctr-array','felix','10s are so easy that I always split a 12 that way.',''),
 ('What Did Lena Forget?','Lena found <b>6 × 12</b>. She wrote, "6 × 10 = 60, and 60 + 2 = <b>62</b>." Is she right?','An array with 6 rows and 12 in each row, and a stick.',[
   step('Split it the way Lena did','Split each row into 10 and 2. '+SPL,need='s',cue=s0),
   step('Find each part',q=f'6 × 10 = {n(60,"6 tens.")} &nbsp; 6 × 2 = {n(12,"Count the small part. There are 6 rows of 2.")} &nbsp; 60 + 12 = {n(72,"60 and 10 is 70. Then 2 more.")}'),
   step('Help Lena',**wr('w-lena','What Did Lena Forget?','Lena, the small part has … rows of 2, so …','Tell Lena what she forgot. How does the array help you see it?',['how many rows of 2 there are']))],
  split('s','p428',6,12,at='10,2',why='One side needs 10 in each row. The other side needs 2.'),['Look at the small part of the array. Is it only 2 counters?','There is a 2 in every row.','6 rows of 2.'],'ctr-array','cora','Both parts have 6 rows, so I multiply both parts by 6.','<b>6 × 12 = 60 + 12 = 72.</b> Lena added 2, but there were 6 rows of 2.')],
 check=['I can split an array into two parts.','I multiply both parts and add the products.','I can use doubles and tens.'],nexth='Looking Back at Division',nextp='Next time you will share things fairly and make equal groups.',
 lv=['Stuck on a hard one? There is a path right through it.',"Let's find seven times twelve.\nPicture seven rows, with twelve in each row. That is a lot to count.\nTwelve is ten and two. So lay a stick down the array. Now there are ten in each row on the left, and two in each row on the right.\nThe left side is seven times ten. That is seventy. The right side is seven times two. That is fourteen.\nPut the two sides together. Seventy plus fourteen is eighty-four. So seven times twelve is eighty-four.\nWe split the twelve, but the seven stayed the same. There are still seven rows on both sides of the stick.\nWatch out! Don't write seventy plus two. The small side doesn't have only two. It has a two in every row, and there are seven rows.\nYou can split any factor you like. Look for a five, a ten, or a double.",'Split it, multiply both parts, and add. You can do this!'],
 kw=['split','double'],
 gl=[('split','To break into two parts.',1,['splits']),('double','Two of the same thing.',1,['doubles']),('product','The answer when you multiply.',0,['products']),('factor','A number you multiply.',0,[])])
# ───────────── 3.04.03
L['3.04.03']=dict(id='3.04.03',title='Looking Back at Division',place='Paris, France · 1630',art=FRU,detail=dBUN,std=S22+'<br>'+A21,
 eq='What are the two ways to divide?',eqpic=ways([('Share','15 into 3 groups. How many in each?'),('Make groups','15 in groups of 3. How many groups?'),('Both','15 ÷ 3 = 5')]),eqline='To divide, think: <b>3 times what is 15?</b>',
 objs=['Divide by sharing into equal groups.','Divide by making groups of the same size.','Use multiplication to find a quotient.'],
 film='Baskets and Bundles',arth='Tied in a bundle',today='you can divide by sharing, or by making groups of the same size.',
 notes='Students deal counters out one at a time, and then pull out groups of one size. Both are division. Stress <b>ask what you know: how many groups, or how many in each group?</b> and <b>use a multiplication fact to check</b>. Watch for students who multiply when they see two numbers.',
 ft='Times 5',facts=X(5,[3,6,8,4,7,9,2,5,10,1]),
 rk='Remember from Lesson 1',rh='Groups and products',rok='Yes! Division goes the other way.',rb=f'<div class="sb-q">3 groups of 5 is {n(15,"5, 10, …")}. &nbsp; 4 groups of 5 is {n(20,"5, 10, 15, …")}.</div>',
 vid='Two Ways to Divide',
 scr=["Louise Moillon painted this fruit in France in 1630. Look at the basket, and then look at the asparagus. The asparagus is tied in a bundle. Farmers still sell it that way! You can share things into baskets, or you can tie them into bundles. Both of those are division.",
  'You have fifteen plums and three baskets. Share the plums fairly. How many go in each basket?',
  'You shared fifteen plums into three equal groups, and each basket got five. Fifteen divided by three is five.',
  'Welcome to the Lesson. Sometimes you know how many groups there are. Sometimes you know how many go in each group. You can divide both ways.',
  'Two jobs. First, tie asparagus into bundles. Then use one array to find two division facts.',
  'Now you try. Decide what each story is asking. Then use multiplication to help you divide.',
  'Last stop. Share some pencils. Then help Ben, who multiplied when he should have divided.',
  'You can divide by sharing, and you can divide by making groups. Next time, we find out what zero and one can do.'],
 learn=card('Learn','Share it, or make groups','<p style="margin:0">Here are two stories for 20 ÷ 5.</p>'+ways([('Share','20 cookies for 5 friends. Each friend gets 4.'),('Make groups','20 cookies, 5 in a bag. You fill 4 bags.')])+P('Both stories are <b>20 ÷ 5 = 4</b>. The answer is the <b>quotient</b>.'))
  +card('Learn','Think of multiplication',pgroups(5,4,word='friends')+P('To find 20 ÷ 5, ask, "5 times what is 20?"')+P('5 × <b>4</b> = 20, so 20 ÷ 5 = <b>4</b>.'))
  +crew('Four ways to find 20 ÷ 5','I give out 1 at a time until they are all gone.','I circle groups of 5 and count the circles.','I count by 5s until I get to 20. That\u2019s 4 fives.','I ask, "5 times what is 20?" I know 5 × 4.'),
 jobs=[
 ('Think: Share the Plums','Share <b>15 plums</b> fairly into <b>3 baskets</b>. How many go in each basket?','Fifteen counters on the table and three baskets.',[
   step('Share the plums','Deal the counters out until the table is empty. Every basket has to get the same number. '+GRP,need='g',cue=s0),
   step('Write the division',q=f'15 ÷ 3 = {n(5,"Count one basket.")}. Each basket has {n(5,"Count one basket.")} plums.')],
  groups('g','g431','share',3,5,n=15,word='basket'),['Put 1 in each basket. Then go around again.','Count each basket. Are they all the same?'],'ctr-share','atlas','I deal them out like cards. One for you, one for you, one for you.','<b>15 ÷ 3 = 5</b>'),
 ('Your Turn: Two Ways','Show <b>20 ÷ 5</b> two ways.','Twenty counters. You will use them for two different stories.',[
   step('Share with 5 friends','Share 20 cookies with <b>5 friends</b>. '+GRP,need='g',cue=s0),
   step('Put 5 in each bag','Now put <b>5</b> cookies in each bag. Fill as many bags as you can. You might not need every bag. '+GRP,need='h',cue='[data-for="h"] '+s0),
   step('Say what each 4 means',q=f'When I share, each friend gets {n(4,"Count one friend.")} {wd("cookies|cookie","What did each friend get?")}. When I make groups, I fill {n(4,"Count the full bags.")} {wd("bags|bag","What did you fill?")}.')],
  groups('g','g432a','share',5,4,n=20,word='friend')+groups('h','g432b','measure',6,5,n=20,word='bag'),['In the first one, you know how many groups there are.','In the second one, you know how many go in each group.','Both are 20 ÷ 5.'],'ctr-share','hazel','I ask myself, "Do I know the number of groups, or the size of a group?"','<b>20 ÷ 5 = 4</b> both ways. The 4 means something different each time.'),
 ('Bundles of Asparagus','A farmer has <b>21 spears</b> of asparagus. She ties <b>3</b> in each bundle. How many bundles can she make?','Twenty-one counters and some empty bundles.',[
   step('Make the bundles','Put <b>3</b> in each bundle until the table is empty. '+GRP,need='g',cue=s0),
   step('Write the division',q=f'21 ÷ 3 = {n(7,"Count the full bundles.")} bundles'),
   step('Check with multiplication',q=f'{n(7,"How many bundles?")} × 3 = 21')],
  groups('g','g433','measure',8,3,n=21,word='bundle'),['Fill one bundle before you start the next one.','Count the bundles, not the spears.','You might have a bundle you don\u2019t need.'],'ctr-share','felix','I count by 3s to check: 3, 6, 9, 12, 15, 18, 21.','<b>21 ÷ 3 = 7</b>'),
 ('One Array, Four Facts','An array with <b>3 rows of 6</b> can show multiplication <b>and</b> division.','A mat and strips of counters. After that, you will see four equations and some cards.',[
   step('Build the array','Lay <b>3</b> rows with <b>6</b> in each row. '+ARR,need='a',cue=bx_),
   step('Finish the fact family','Lay a card in each empty space. '+SLT,need='slots',cue='[data-for="slots"] .hd-table'),
   step('Tell how they go together',**wr('w-fam','One Array, Four Facts','18 is the … The 3 and the 6 are …','All four facts use the same three numbers. How does the array show that?',['the rows','how many in each row','how many in all']))],
  arr('a','a434',3,6,[6,5,3])+slots('slots','s434',[['3 × 6 =','_'],['6 × 3 =','_'],['18 ÷ 3 =','_'],['18 ÷ 6 =','_']],['3','6','18','9','18','2'],['18','18','6','3'],['3 rows of 6. Count them all.','Turn the array. It still has the same number.','Put 18 into 3 rows. How many are in each row?','Put 18 in rows of 6. How many rows are there?']),['Multiplication puts the rows together.','Division starts with how many in all.','18 ÷ 3 asks, "3 times what is 18?"'],'ctr-array','cora','If I know one fact, I get three more for free.','<b>3 × 6 = 18, 6 × 3 = 18, 18 ÷ 3 = 6, 18 ÷ 6 = 3</b>'),
 ('On Your Own: What Is It Asking?','Read each story. You don\u2019t have to solve it. What do you need to find?','Four stories and two trays.',[
   step('Sort the stories','Drag each story into a tray. '+SOR,need='sort',cue=cw),
   step('Make one up',**wr('w-ask','What Is It Asking?','There are … They are put in …','Write your own division story. Which tray would it go in?',['how many in all','a question','which tray']))],
  trays('sort','t435',['How many in each group?','How many groups?'],['36 books go on 9 shelves equally.','36 books go on shelves, 9 on a shelf.','4 kids share 32 grapes fairly.','32 kids ride in vans, 8 in a van.'],[0,1,0,1],['You know there are 9 shelves.','You know there are 9 books on each shelf.','You know there are 4 kids.','You know there are 8 kids in each van.']),['Ask, "Do I already know how many groups?"','If you know how many groups, find how many in each one.'],'ctr-share','atlas','I look for the word "each" or "in a." That tells me the size of a group.',''),
 ('On Your Own: Think Multiplication','Use a multiplication fact to help you divide.','Four equations and some number cards.',[
   step('Find the missing factors','Lay a card in each empty space. '+SLT,need='slots',cue=cw),
   step('Now divide',q=f'16 ÷ 4 = {n(4,"4 times what is 16?")} &nbsp; 30 ÷ 5 = {n(6,"5 times what is 30?")}<br>45 ÷ 9 = {n(5,"9 times what is 45?")} &nbsp; 60 ÷ 10 = {n(6,"10 times what is 60?")}')],
  slots('slots','s436',[['4 ×','_','= 16'],['5 ×','_','= 30'],['9 ×','_','= 45'],['10 ×','_','= 60']],['6','4','5','6','8','3'],['4','6','5','6'],['Count by 4s until you get to 16.','Count by 5s until you get to 30.','9 × 10 is 90. Half of that is 45.','60 is how many tens?']),['The missing factor is the quotient.','Skip count until you get to the big number.'],'ctr-share','cora','Every division question is a multiplication question with a hole in it.',''),
 ('Pencils in Cups','A teacher puts <b>16 pencils</b> into <b>2 cups</b>. Each cup gets the same number. How many pencils are in each cup?','Sixteen counters and two cups.',[
   step('Share the pencils','Deal out the counters fairly. '+GRP,need='g',cue=s0),
   step('Answer the question',q=f'16 ÷ {n(2,"How many cups are there?")} = {n(8,"Count one cup.")} pencils in each cup')],
  groups('g','g437','share',2,8,n=16,word='cup'),['You know there are 2 cups.','2 times what is 16?'],'ctr-share','hazel','Two equal groups is the same as cutting it in half.',''),
 ('Ben Multiplied','<b>14 kids</b> line up in groups of <b>2</b>. Ben wrote, "14 × 2 = <b>28</b> groups." Is he right?','Fourteen counters and some groups.',[
   step('Make the groups','Put <b>2</b> in each group. '+GRP,need='g',cue=s0),
   step('Write the right equation',q=f'14 ÷ 2 = {n(7,"Count the groups you filled.")} groups'),
   step('Help Ben',**wr('w-ben','Ben Multiplied','Ben, 14 is how many … so you need to …','Tell Ben how he could know that 28 is too many.',['what the 14 means','why you divide']))],
  groups('g','g438','measure',8,2,n=14,word='group'),['There are only 14 kids. Can they make 28 groups?','14 is how many in all.','2 times what is 14?'],'ctr-share','felix','When I already know how many in all, I divide.','<b>14 ÷ 2 = 7.</b> Ben knew how many in all, so he needed to divide.')],
 check=['I can share a number into equal groups.','I can make groups of the same size.','I use multiplication to help me divide.'],nexth='Multiplying and Dividing with 0 and 1',nextp='Next time you will find out why 0 and 1 are so easy, and what tricks to watch for.',
 lv=['Do you know how many groups, or how many in each group?',"Let's find thirty-two divided by eight. We can tell two stories.\nHere is the first one. Thirty-two oranges are shared into eight boxes. We know how many groups there are. We need to find how many are in each box.\nDeal them out, one for each box. Keep going until they are gone. Every box gets four.\nHere is the second one. There are thirty-two oranges, and eight go in each box. This time we know how many are in each group. We need to find how many boxes.\nFill one box with eight. Then fill another. We can fill four boxes.\nBoth times, thirty-two divided by eight is four.\nYou don't always need counters. Ask, eight times what is thirty-two? Eight times four is thirty-two. So the quotient is four.\nWatch out! Thirty-two is how many in all. We are not putting groups together. We are taking them apart. So don't multiply thirty-two and eight.",'Share it, or make groups. Then check with multiplication. Go ahead and try!'],
 kw=['divide','quotient'],
 gl=[('divide','To break an amount into equal groups.',1,['division','divided']),('quotient','The answer when you divide.',1,['quotients']),('factor','A number you multiply.',0,['factors']),('array','Things set out in equal rows.',0,[])])
# ───────────── 3.04.04
L['3.04.04']=dict(id='3.04.04',title='Multiplying and Dividing with 0 and 1',place='Versailles, France · about 1695',art=ORA,detail=dTRE,std=S24+'<br>'+A22,
 eq='What happens when you multiply or divide with 0 or 1?',eqpic=ways([('4 × 0','4 empty boxes. That is 0.'),('4 × 1','1 in each box. That is 4.'),('4 ÷ 1','All 4 in 1 box. That is 4.'),('4 ÷ 4','4 shared by 4. Each gets 1.')]),eqline='Think about the <b>groups</b>, and you won\u2019t mix them up.',
 objs=['Multiply with 0 and with 1.','Divide by 1, and divide a number by itself.','Decide if an equation is true or not true.'],
 film='One Tree in Each Box',arth='One tree, one box',today='think about groups to see what 0 and 1 do.',
 notes='Students fill groups with 1 and empty them to 0, and then decide if equations are true. Stress <b>think about the groups</b> instead of a rule. Watch for students who write 3 × 0 = 3 or 0 ÷ 3 = 3. Nobody can divide by 0.',
 ft='Times 10',facts=X(10,[3,6,8,4,7,9,2,5,10,1]),
 rk='Remember from the last lesson',rh='Two ways to divide',rok='Yes! Keep thinking about groups today.',rb=f'<div class="sb-q">8 grapes for 2 kids is {n(4,"2 times what is 8?")} grapes each. &nbsp; 10 grapes, 5 in a bag, is {n(2,"5 times what is 10?")} bags.</div>',
 vid='The Zero and One Rules',
 scr=["This is the orange tree garden at the King's palace. Each tree grew in its own wooden box. In the winter, the gardeners moved the boxes inside to keep the trees warm. One box, one tree. Today is all about one, and about zero. They look easy, but they can fool you.",
  'Put one orange tree in each of four boxes. How many trees is that? Then take them all out and look again.',
  'Four boxes with one tree each is four trees. Four empty boxes is zero trees. It does not matter how many boxes there are.',
  'Welcome to the Lesson. Picture the groups every time. How many groups are there? What is inside each one?',
  'Two jobs. First, decide which equations are true. Then find out what happens when you share nothing.',
  'Now you try. Find the missing numbers. Then check if both sides of an equation are equal.',
  'Last stop. Match two stories to their equations. Then help Mia with a zero.',
  'Now zero and one can not trick you. Next time, we find out what to do when there are some left over.'],
 learn=card('Learn','Think about the groups',ways([('12 × 1','12 groups with 1 in each. That is 12.'),('12 × 0','12 empty groups. That is 0.'),('12 ÷ 1','12 in 1 group. That group has 12.'),('12 ÷ 12','12 shared by 12. Each gets 1.'),('0 ÷ 12','Nothing to share. Each gets 0.')]))
  +card('Learn','You can\u2019t divide by 0',P('Can you put 12 plums into 0 baskets? There is nowhere to put them!')+P('Think of multiplication: 0 × what is 12? Nothing works, because 0 times any number is 0. So we <b>never divide by 0</b>.'))
  +crew('How do you keep 0 and 1 straight?','I picture boxes. Are they empty, or is there 1 in each?','I draw it. 4 empty circles is still 0.','I turn division into multiplication. 0 ÷ 3 means 3 times what is 0?','I ask, "Is this × or ÷? Is it + ?" 4 + 0 and 4 × 0 are not the same.'),
 jobs=[
 ('Think: Trees in Boxes','There are <b>4 boxes</b>. What happens when each box has <b>1 tree</b>? What about <b>0 trees</b>?','Four boxes. Each counter is a tree.',[
   step('Put in 1 tree each','Put <b>1</b> counter in every box. '+GRP,need='g',cue=s0),
   step('Write it',q=f'4 × 1 = {n(4,"4 boxes with 1 tree in each. Count the trees.")}'),
   step('Take the trees out','Now empty every box. '+GRP,need='h',cue='[data-for="h"] [data-p="m-0-0"]'),
   step('Write it',q=f'4 × 0 = {n(0,"Count the trees in the boxes now.")}')],
  groups('g','g441a','make',4,1,word='box')+groups('h','g441b','make',4,0,start='1,1,1,1',word='box',ok='Every box is empty.'),['4 × 1 means 4 groups of 1.','4 × 0 means 4 groups of 0.'],'ctr-share','atlas','I count what is in the boxes. I don\u2019t count the boxes.','<b>4 × 1 = 4 and 4 × 0 = 0</b>'),
 ('Your Turn: Share 10','Share <b>10 oranges</b> with <b>1 friend</b>. Then share 10 oranges with <b>10 friends</b>.','Ten counters. You will share them two times.',[
   step('Give them all to 1 friend','Put all of the counters in the one group. '+GRP,need='g',cue=s0),
   step('Share with 10 friends','Now share them fairly with 10 friends. '+GRP,need='h',cue='[data-for="h"] '+s0),
   step('Write both',q=f'10 ÷ 1 = {n(10,"One friend got all of them.")} &nbsp; 10 ÷ 10 = {n(1,"How many did each of the 10 friends get?")}')],
  groups('g','g442a','share',1,10,n=10,word='friend')+groups('h','g442b','share',10,1,n=10,word='friend'),['If there is only 1 friend, that friend gets all of them.','If there are 10 oranges and 10 friends, is there enough for 1 each?'],'ctr-share','hazel','Dividing by 1 changes nothing. Dividing a number by itself always makes 1.','<b>10 ÷ 1 = 10 and 10 ÷ 10 = 1</b>'),
 ('True or Not True?','Some of these equations are true. Some of them are not.','Six cards and two trays.',[
   step('Sort the equations','Picture the groups. Then drag each card into a tray. '+SOR,need='sort',cue=cw),
   step('Fix one',**wr('w-fix','True or Not True?','… is not true, because …','Pick a card from the Not true tray. What should the answer be? How do you know?',['the right answer','what the groups look like']))],
  trays('sort','t443',['True','Not true'],['12 × 1 = 12','4 × 0 = 4','10 ÷ 10 = 1','3 ÷ 1 = 1','0 × 11 = 0','12 ÷ 12 = 0'],[0,1,0,1,0,1],['12 groups with 1 in each.','4 empty groups. How many is that?','10 shared by 10 friends.','3 in 1 group. How many are in that group?','0 groups of 11 is nothing.','12 shared by 12 friends. Does each one get nothing?']),['Say it with groups: "4 groups of 0."','Check a division with multiplication.'],'ctr-share','cora','I don\u2019t trust it until I picture it.',''),
 ('Share Nothing','There are <b>0 cookies</b> on the plate and <b>3 friends</b>. How many cookies does each friend get?','Two equations that go together, and some number cards.',[
   step('Fill in the equations','Lay a card in each empty space. '+SLT,need='slots',cue=cw),
   step('Turn it around',**wr('w-zero','Share Nothing','There are 0 … so there is nowhere …','Now try 3 ÷ 0. That is 3 cookies and 0 friends. Why can\u2019t you do it?',['how many groups there are']))],
  slots('slots','s444',[['0 ÷ 3 =','_'],['because 3 ×','_','= 0']],['3','0','1','0'],['0','0'],['There are no cookies to share. How many does each friend get?','3 times what is 0?']),['The plate is empty.','Check it with multiplication: 3 × what is 0?'],'ctr-share','felix','0 ÷ 3 is easy. It\u2019s nothing for everybody. 3 ÷ 0 doesn\u2019t make sense at all.','<b>0 ÷ 3 = 0.</b> But nobody can divide by 0.'),
 ('On Your Own: Missing Numbers','Each equation is missing a number.','Four equations and some number cards.',[
   step('Find the missing numbers','Lay a card in each empty space. '+SLT,need='slots',cue=cw),
   step('Tell about one',**wr('w-miss','Missing Numbers','I knew it was … because …','Pick one equation. How did you know which card to use?',['the groups']))],
  slots('slots','s445',[['_','× 1 = 12'],['11 ×','_','= 0'],['_','÷ 1 = 4'],['10 ÷','_','= 1']],['4','0','10','12','1','11'],['12','0','4','10'],['How many groups of 1 make 12?','11 groups of what makes nothing?','What number stays 4 when you put it in 1 group?','10 shared by how many friends gives 1 each?']),['Read the equation with the word "groups."','A number divided by itself is 1.'],'ctr-share','atlas','I try a card and then read the whole equation out loud.',''),
 ('On Your Own: Both Sides','An equation is true when <b>both sides are equal</b>. Work out each side first.','Six cards and two trays.',[
   step('Sort the equations','Find the answer on each side of the equals sign. Are they the same? '+SOR,need='sort',cue=cw),
   step('Finish this one',q=f'3 × 1 = 3 ÷ {n(1,"3 × 1 is 3. What can you divide 3 by and still have 3?")}')],
  trays('sort','t446',['Both sides are equal','Not equal'],['4 × 1 = 4 ÷ 1','2 × 0 = 2 × 1','3 ÷ 3 = 10 ÷ 10','4 + 0 = 4 × 0','0 × 12 = 12 × 0','11 ÷ 1 = 11 ÷ 11'],[0,1,0,1,0,1],['4 × 1 is 4. What is 4 ÷ 1?','2 × 0 is 0. What is 2 × 1?','3 ÷ 3 is 1. What is 10 ÷ 10?','4 + 0 is 4. What is 4 × 0?','Both sides have a 0 in them.','11 ÷ 1 is 11. What is 11 ÷ 11?']),['Do the left side. Then do the right side.','Adding 0 and multiplying by 0 are different.'],'ctr-share','hazel','I write the answer to each side on scrap paper. Then I compare.',''),
 ('Two Pear Stories','<b>Story 1:</b> Each of 12 boxes has 1 pear.<br><b>Story 2:</b> 12 pears are all in 1 box.','An equation for each story, and some cards.',[
   step('Match the equations','Story 1 asks how many <b>pears</b> there are. Story 2 asks how many are in <b>each box</b>. Lay a card in each empty space. '+SLT,need='slots',cue=cw),
   step('Answer both',q=f'Story 1: {n(12,"12 groups of 1.")} pears. &nbsp; Story 2: {n(12,"All of them are in the one box.")} pears in each box.')],
  slots('slots','s447',[['Story 1:','_','= 12'],['Story 2:','_','= 12']],['12 ÷ 1','12 × 0','12 × 1','12 ÷ 12'],['12 × 1','12 ÷ 1'],['There are 12 boxes with 1 in each. Do you put groups together or take them apart?','You start with 12 pears and put them into 1 group.']),['Story 1 puts groups together.','Story 2 starts with how many in all.'],'ctr-share','cora','The answers match, but the stories don\u2019t.',''),
 ('Mia and the Zero','Mia says <b>3 × 0 = 3</b>. "You start with 3, and 0 does nothing," she says. Is she right?','Three bowls with 2 counters in each one. That is 3 × 2.',[
   step('Change it to 3 × 0','Every bowl needs <b>0</b> counters. '+GRP,need='g',cue='[data-p="m-0-0"]'),
   step('Write the right answer',q=f'3 × 0 = {n(0,"Count the counters in the bowls.")}'),
   step('Help Mia',**wr('w-mia','Mia and the Zero','Mia, 3 + 0 is … but 3 × 0 means …','Tell Mia why the answer isn\u2019t 3.',['what 3 × 0 means','what 3 + 0 means']))],
  groups('g','g448','make',3,0,start='2,2,2',word='bowl',ok='Every bowl is empty.'),['Count what is in the bowls. Don\u2019t count the bowls.','Mia is thinking of 3 + 0.'],'ctr-share','felix','"0 does nothing" works for adding. It doesn\u2019t work for multiplying.','<b>3 × 0 = 0.</b> Mia was thinking of 3 + 0.')],
 check=['I can multiply with 0 and 1.','I can divide by 1, and divide a number by itself.','I can tell if an equation is true.'],nexth='Division with Remainders',nextp='Next time there won\u2019t always be enough for everybody. What do you do with the extras?',
 lv=['Zero and one look easy. Can they fool you?',"Picture eleven plates. Put one cookie on every plate. Eleven groups of one is eleven cookies. So eleven times one is eleven.\nNow somebody eats all of the cookies. There are still eleven plates, but there is nothing on them. Eleven groups of zero is zero. So eleven times zero is zero.\nNow let's divide. Put eleven cookies on one plate. That one plate has all eleven. Eleven divided by one is eleven.\nShare eleven cookies with eleven friends. Each friend gets one. Eleven divided by eleven is one.\nWhat if there are zero cookies and eleven friends? Then everybody gets zero. Zero divided by eleven is zero.\nBut what about eleven divided by zero? That is eleven cookies on zero plates. There is nowhere to put them! We can't divide by zero.\nWatch out! Eleven plus zero is eleven, but eleven times zero is zero. Look at the sign, and picture the plates.",'Picture the groups, and zero and one will behave. Now you try!'],
 kw=['equation','equal'],
 gl=[('equation','A number sentence with an equals sign.',1,['equations']),('equal','The same amount.',1,[]),('quotient','The answer when you divide.',0,[]),('product','The answer when you multiply.',0,[])])
# ───────────── 3.04.05
L['3.04.05']=dict(id='3.04.05',title='Division with Remainders',place='Paris, France · 1631',art=BER,detail=dCHE,std=S22+'<br>'+SW,
 eq='What do you do when some are left over?',eqpic=pgroups(3,4,1,'baskets'),eqline='13 ÷ 4 = <b>3 R 1</b>. The 1 left over is the <b>remainder</b>.',
 objs=['Divide when it does not come out even.','Write a quotient and a remainder.','Decide what the leftovers mean in a story.'],
 film='One Cherry Left Over',arth='One is left over',today='the amount left over is called the remainder.',
 notes='Students share and make groups with counters until they can\u2019t make another one. Stress <b>the remainder is always less than the number you divide by</b>, and <b>read the question again to decide what to do with the leftovers</b>. Watch for students who stop too soon (21 ÷ 4 = 4 R 5).',
 ft='Times 4',facts=X(4,[3,6,8,5,7,9,4,2,10,1]),
 rk='Remember from Lesson 3',rh='Make equal groups',rok='Yes! These came out even. Today some won\u2019t.',rb=f'<div class="sb-q">12 in groups of 6 makes {n(2,"6 times what is 12?")} groups. &nbsp; 15 in groups of 5 makes {n(3,"5 times what is 15?")} groups.</div>',
 vid='Quotient and Remainder',
 scr=["Louise Moillon painted these cherries in 1631. The basket is full. Now look at the table. Do you see one cherry all by itself? It is left over! That happens when you divide, too. Sometimes the groups are equal, but there are a few extra. Today you will find out what to do with them.",
  'Share thirteen cherries with four friends. Give everyone the same number. What happens at the end?',
  'Everyone got three cherries, and one was left over. We write it like this. Three, R, one. The R stands for remainder.',
  'Welcome to the Lesson. Make as many equal groups as you can. Count the groups. Then count what is left over.',
  'Two jobs. First, find out if you can make one more group. Then decide how many boats some campers need.',
  'Now you try. Find the remainders that can not be right. Then write a story with some left over.',
  'Last stop. Share some stickers. Then help Jo, who stopped too soon.',
  'You know what to do with leftovers now. The Concept Check is next. Think about the groups, and you will do well!'],
 learn=card('Learn','Count the groups and the leftovers','<p style="margin:0">Find 18 ÷ 5. Make groups of 5.</p>'+pgroups(3,5,3)+tr(['3 groups of 5 is 15.','18 \u2212 15 = 3 left over.','18 ÷ 5 = <b>3 R 3</b>']))
  +card('Learn','How big can a remainder be?',P('When you divide by 5, you can have 1, 2, 3 or 4 left over. If you have 5 left over, you can make <b>one more group</b>!')+P('The <b>remainder</b> is always less than the number you divide by.'))
  +card('Learn','Read the question again','<p style="margin:0">18 muffins go in boxes. 5 muffins fit in each box. 18 ÷ 5 = 3 R 3.</p>'+ways([('How many boxes are full?','3 boxes'),('How many muffins are left over?','3 muffins'),('How many boxes will hold them all?','4 boxes, so every muffin has a place')]))
  +crew('Four ways to find 18 ÷ 5','I make groups until I can\u2019t make another one.','I draw circles with 5 dots and then count the extras.','I count by 5s and stop before I go past 18: 5, 10, 15.','I check it: 3 × 5 is 15, and 3 more is 18.'),
 jobs=[
 ('Think: Share the Cherries','Share <b>13 cherries</b> with <b>4 friends</b>. Everyone gets the same number.','Thirteen counters on the table and four friends.',[
   step('Share the cherries','Deal them out until you can\u2019t give everyone one more. Leave the extras on the table. '+GRP,need='g',cue=s0),
   step('Count',q=f'Each friend gets {n(3,"Count one friend.")} cherries. There is {n(1,"Look at the table.")} left over.'),
   step('Write it with an R',q=f'13 ÷ 4 = {n(3,"How many did each friend get?")} R {n(1,"How many are left over?")}')],
  groups('g','g451','share',4,3,n=13,word='friend',ok='Everyone has the same number, and you can\u2019t go around again.'),['Go around one time. Then go around again.','If you don\u2019t have 4, you can\u2019t give everyone one more.'],'ctr-share','atlas','I don\u2019t cut the last cherry. I just leave it on the table.','<b>13 ÷ 4 = 3 R 1.</b> The R stands for <b>remainder</b>.'),
 ('Your Turn: Groups of 5','Find <b>18 ÷ 5</b>.','Eighteen counters and some empty groups.',[
   step('Make groups of 5','Fill as many groups as you can. Leave the extras on the table. '+GRP,need='g',cue=s0),
   step('Write the answer',q=f'18 ÷ 5 = {n(3,"Count the full groups.")} R {n(3,"Count what is still on the table.")}'),
   step('Check it',q=f'3 × 5 = {n(15,"5, 10, …")}, and 15 + 3 = {n(18,"Did you get back to how many you started with?")}')],
  groups('g','g452','measure',4,5,n=18,word='group',ok='You can\u2019t fill another group.'),['A group needs 5. Don\u2019t leave one half full.','The quotient is the number of full groups.','Add the groups and the leftovers to check.'],'ctr-share','hazel','If I put the groups and the leftovers together, I should get 18 again.','<b>18 ÷ 5 = 3 R 3</b>'),
 ('Can You Make One More?','Zoe started <b>15 ÷ 4</b>. She made 2 groups of 4 and stopped. Is she finished?','Two groups are full already. The rest of the counters are on the table.',[
   step('Finish the job','Can you make another group of <b>4</b>? '+GRP,need='g',cue=s0),
   step('Write the answer',q=f'15 ÷ 4 = {n(3,"Count the full groups now.")} R {n(3,"Count what is left on the table.")}'),
   step('Finish the rule',q=f'When you divide by 4, the biggest remainder you can have is {n(3,"If you had 4 left over, you could make one more group.")}.')],
  groups('g','g453','measure',4,4,n=15,start='4,4',word='group',ok='Now you can\u2019t make another group.'),['Count what is on the table. Is it 4 or more?','Stop when there are fewer than 4 on the table.'],'ctr-share','cora','Before I write the R, I ask, "Can I make one more group?"','<b>15 ÷ 4 = 3 R 3.</b> The remainder is less than 4.'),
 ('How Many Boats?','<b>22 campers</b> want to cross a lake. Each boat holds <b>4 campers</b>. How many boats do they need?','Twenty-two counters and some boats.',[
   step('Fill the boats','Put <b>4</b> campers in each boat. Leave the extras on the table. '+GRP,need='g',cue=s0),
   step('Write the division',q=f'22 ÷ 4 = {n(5,"Count the full boats.")} R {n(2,"Count the campers on the table.")}'),
   step('Read the question again',q=f'Everyone has to cross! They need {n(6,"5 boats are full. How do the last 2 campers get across?")} boats.'),
   step('Tell why',**wr('w-boat','How Many Boats?','They need … because …','Why isn\u2019t the answer 5 boats?',['the campers who are left over']))],
  groups('g','g454','measure',6,4,n=22,word='boat',ok='5 boats are full. 2 campers are still waiting.'),['5 boats are full. Who is still waiting?','Can you leave 2 campers behind?'],'ctr-share','felix','The math says 5 R 2. The story says 6 boats.','<b>They need 6 boats.</b> The last boat has only 2 campers.'),
 ('On Your Own: That Can\u2019t Be Right','Some kids are dividing by <b>5</b>. Which remainders can\u2019t be right?','Six cards and two trays.',[
   step('Sort the remainders','Could you have this many left over when you divide by 5? '+SOR,need='sort',cue=cw),
   step('Explain it',**wr('w-rem','That Can\u2019t Be Right','If you have 7 left over, you could …','Why can\u2019t the remainder be 7 when you divide by 5?',['make one more group']))],
  trays('sort','t455',['Could be right','Can\u2019t be right'],['R 1','R 5','R 4','R 7','R 2','R 6'],[0,1,0,1,0,1],['1 is not enough to make a group of 5.','5 is enough to make one more group.','4 is not enough to make a group of 5.','7 is more than a whole group.','2 is not enough to make a group of 5.','6 is more than a whole group.']),['How many do you need to make one more group?','The remainder has to be less than 5.'],'ctr-share','atlas','If I see R 5, I know somebody stopped too soon.',''),
 ('On Your Own: Write a Story','Find <b>25 ÷ 6</b>. Then write a story for it.','Twenty-five counters and some bags.',[
   step('Make groups of 6','Fill as many bags as you can. '+GRP,need='g',cue=s0),
   step('Write the answer',q=f'25 ÷ 6 = {n(4,"Count the full bags.")} R {n(1,"Count what is on the table.")}'),
   step('Write a story',**wr('w-left','A Story for 25 ÷ 6','There are 25 … 6 go in each …','Write a story for 25 ÷ 6. What happens to the one that is left over?',['25 of something','groups of 6','the one left over']))],
  groups('g','g456','measure',5,6,n=25,word='bag',ok='You can\u2019t fill another bag.'),['Count by 6s: 6, 12, 18, 24.','24 is close to 25. How many are left?'],'ctr-share','hazel','I think about what I would really do with the extra one.','<b>25 ÷ 6 = 4 R 1</b>'),
 ('Stickers for Three','<b>3 friends</b> share <b>20 stickers</b> equally. How many does each friend get? How many are left over?','Twenty counters and three friends.',[
   step('Share the stickers','Leave the extras on the table. '+GRP,need='g',cue=s0),
   step('Answer both questions',q=f'Each friend gets {n(6,"3 times what is close to 20?")} stickers. There are {n(2,"3 × 6 is 18. How many more to 20?")} left over.')],
  groups('g','g457','share',3,6,n=20,word='friend',ok='Everyone has the same number.'),['Deal them out 1 at a time.','3 × 6 = 18.'],'ctr-share','felix','I think of a fact that\u2019s close. 3 × 6 is 18, and 3 × 7 is too big.',''),
 ('Jo Stopped Too Soon','Jo put <b>21 eggs</b> in cartons that hold <b>4</b>. She wrote, "21 ÷ 4 = <b>4 R 5</b>." Is she right?','Twenty-one counters. Jo has filled 4 cartons.',[
   step('Look at what is left','Can you fill another carton? '+GRP,need='g',cue=s0),
   step('Write the right answer',q=f'21 ÷ 4 = {n(5,"Count the full cartons.")} R {n(1,"Count what is left on the table.")}'),
   step('Help Jo',**wr('w-jo','Jo Stopped Too Soon','Jo, 5 eggs left over is …','Tell Jo how she could know that R 5 can\u2019t be right.',['how many a carton holds','one more group']))],
  groups('g','g458','measure',6,4,n=21,start='4,4,4,4',word='carton',ok='You can\u2019t fill another carton.'),['How many eggs did Jo leave out? How many does a carton hold?','The remainder has to be less than 4.'],'ctr-share','cora','R 5 when I divide by 4? Then there\u2019s another 4 hiding in there.','<b>21 ÷ 4 = 5 R 1.</b> Jo had enough eggs to fill one more carton.')],
 check=['I can find a quotient and a remainder.','My remainder is less than the number I divide by.','I read the question again before I answer.'],nexth='Unit 4 Concept Check, then Odd and Even Numbers',nextp='First you will show what you know so far. Then you will put things in pairs.',
 lv=['What if it does not come out even? Watch what is left.',"Let's find twenty-nine divided by six.\nWe have twenty-nine marbles. Six go in each bag. Fill one bag. Six. Fill another. Twelve. Keep going. Eighteen. Twenty-four.\nThat is four bags. Now there are five marbles on the table. Five is not enough to fill a bag, so we stop.\nFour bags, and five left over. We write it like this. Twenty-nine divided by six equals four, R, five. Four is the quotient. Five is the remainder.\nLet's check. Four times six is twenty-four. Add the five that were left over. Twenty-nine! That is what we started with.\nWatch out! The remainder has to be less than six. If you have six or more left over, you can fill another bag.\nOne more thing. Read the question again. How many bags are full? Four. How many bags do we need if every marble goes in a bag? Then we need five.",'Make every group you can. Then count what is left. Your turn!'],
 kw=['remainder','left over'],
 gl=[('remainder','The amount left over when you divide.',1,['remainders']),('left over','Still there after you make all the groups you can.',1,['leftovers']),('quotient','The answer when you divide.',0,[]),('divide','To break an amount into equal groups.',0,[])])
L['3.04.01']['both']=(3,)
