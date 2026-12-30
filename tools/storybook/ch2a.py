import ch1kit
from ch1kit import *
from ch1a import CHK,TBL,tr,cw
RIC='Francesco da Milano (1497 to 1543), "Ricercar 41." Played by David Hernández Romero. CC BY 3.0, via Wikimedia Commons.'
U2=dict(n=2,unit=2,title="The Merchant's Book",icon='📒',music='francesco-ricercar-41.mp3',cap="A quiet piece for the lute, written in the 1500s. Press play if you'd like to rest and listen.",mus=RIC,
 css='<style>body.sb .sb-prog,body.sb .sb-tab[aria-selected="true"],body.sb .sb-pstep[aria-current="step"] .num{background:#1F5040}body.sb .sb-pstep[aria-current="step"]{border-color:#1F5040}body.sb .sb-chap{color:#1F5040}</style>\n')
FCR='Page from the clothing book of Matthäus Schwarz, painted by Narziss Renner (1517). Herzog Anton Ulrich Museum, Braunschweig. Public domain, via Wikimedia Commons.'
GCR='Hans Holbein the Younger, The Merchant Georg Gisze (1532). Gemäldegalerie, Berlin. Public domain, via Wikimedia Commons.'
VCR="Jacopo de' Barbari, View of Venice (1500). Cleveland Museum of Art. Public domain (CC0), via Wikimedia Commons."
FUG=('sb-fugger-1517.jpg','A painting from 1517. A bookkeeper writes in a big open book while a merchant stands beside his table. Behind them are drawers with city names.','A bookkeeper at work in Augsburg, painted in 1517.',FCR)
VEN=('sb-venice-1500.jpg','A huge print of the city of Venice seen from above, with many ships in the water in front of it.','Venice and its ships, printed in 1500.',VCR)
GIS=('sb-gisze-1532.jpg','A painting from 1532. A young merchant opens a letter at a table with a watch, coins, scissors and flowers. Letters hang on the wall.','A merchant in his office in London, painted in 1532.',GCR)
fBOOK=('sb-fugger-book.jpg','A close-up of a big open book on a green table. A hand holds a pen over the page.','The bookkeeper wrote down what was bought and what was sold. He had to add and subtract all day.',FCR)
fDRAW=('sb-fugger-drawers.jpg','A close-up of wooden drawers. Each drawer has a city name on it.','Each drawer held papers from one city. Look for Rom (Rome), Venedig (Venice) and Lisbona (Lisbon). He kept a big job tidy by breaking it into parts.',FCR)
vSHIP=('sb-venice-ships.jpg','A close-up of the print of Venice. Big sailing ships and small boats float in the harbor.','Big ships and small boats in the harbor. How many can you count?',VCR)
gTAB=('sb-gisze-table.jpg','A close-up of the merchant\u2019s table. There is a small round gold watch, a seal, a feather pen, and a metal box of coins.','The little round gold box on the left is a watch. In 1532 a watch was new and very hard to make.',GCR)
gCOIN=('sb-gisze-coins.jpg','A close-up of a round metal box with its lid pushed open. Gold coins are inside.','A box for coins, pens and red sealing wax.',GCR)
gSHELF=('sb-gisze-shelves.jpg','A close-up of the wall behind the merchant, with letters, books, scales and a hanging ball of string.','Look at all these things! Letters, books, scales, a ball of string. Which ones would help you find out what he does for work?',GCR)
SA='<b>MA.3.NSO.2.1</b> Add and subtract multi-digit whole numbers including using a standard algorithm with procedural fluency.'
SW='<b>MA.3.AR.1.2</b> Solve one- and two-step real-world problems involving any of four operations with whole numbers.'
JMP='Press <b>Check my jumps</b>.'; BARC='Press <b>Check my bar model</b>.'; s0='[data-p="s-0"]'; s1='[data-p="s-1"]'; s2='[data-p="s-2"]'
SOR='Press <b>Check my trays</b>.'
MIS=[('8 + ___ = 13',5),('___ + 5 = 12',7),('6 + ___ = 14',8),('___ + 9 = 17',8),('7 + ___ = 15',8),('___ + 4 = 11',7),('9 + ___ = 16',7),('___ + 8 = 13',5),('5 + ___ = 12',7),('___ + 6 = 15',9)]
L={}
# ───────────── 3.02.01
L['3.02.01']=dict(id='3.02.01',title='Mental Addition, Part 1',place='Augsburg, Germany · 1517',art=FUG,detail=fBOOK,std=SA,
 eq='How can you add two numbers in your head?',eqpic=ways([('Start','45 + 38'),('Add the tens','45 + 30 = 75'),('Add the ones','75 + 8 = 83')]),eqline='Break one number into <b>tens and ones</b>. Add one part at a time.',
 objs=['Break a two-digit number into tens and ones.','Add the tens first, then the ones.','Add two numbers in your head and tell how you did it.'],
 film='The Bookkeeper',arth='Adding all day long',today='you can add in your head when you break a number into tens and ones.',
 notes='Students add with discs first, then with jumps on a number line. Stress <b>keep one number whole and break the other one apart</b>. When the ones make 10 or more, they trade for a ten. Watch for students who forget the new ten (54 + 37 = 81).',
 ft='Find the Missing Number',facts=MIS,
 rk='Remember from 2nd grade',rh='Tens and ones',rok='Yes! Every two-digit number is some tens and some ones.',rb=f'<div class="sb-q">64 = {n(60,"6 tens.")} + {n(4,"4 ones.")}</div><div class="sb-q">50 + 30 = {n(80,"5 tens and 3 tens.")}</div>',
 vid='Break It Apart',
 scr=['This painting is about five hundred years old. A bookkeeper is writing in a big book. When something was bought or sold, he wrote the number down. He had a lot of adding to do! It helps to be able to add in your head. Today you will learn a way to do it. You will break a number into tens and ones.',
  'Opti has thirty-six books on one shelf and twenty-seven on another. Add the second shelf to the mat. Use tens discs and ones discs.',
  'You added two tens, and then seven ones. Thirteen ones made one more ten and three ones. That is sixty-three books.',
  'Welcome to the Lesson. Keep the first number whole. Break the second number into tens and ones. Add the tens, and then add the ones.',
  'Two jobs. First, watch what happens when the ones make more than ten. Then try jumping to the next ten.',
  'Now you try. Find a missing number with jumps. Then match some sums in your head.',
  'Last stop. Find out how many tulips a gardener planted. Then help Mia find her mistake.',
  'You added in your head! Break one number into tens and ones, and add one part at a time. Next time, the numbers get bigger.'],
 learn=card('Learn','Break the second number apart','<p style="margin:0">Find 45 + 38. Keep 45 whole. Break 38 into 30 and 8.</p>'+tr(['Add the tens: 45 + 30 = <b>75</b>','Add the ones: 75 + 8 = <b>83</b>'])+P('45 + 38 = <b>83</b>. You can say each step in your head.'))
  +card('Learn','When the ones make 10 or more',P('In 45 + 38, the ones are 5 and 8. That is 13 ones, or <b>1 ten and 3 ones</b>. The new ten joins the other tens: 4 tens + 3 tens + 1 ten = 8 tens.'))
  +crew('Four ways to find 45 + 38','I put out 4 tens and 5 ones. I add 3 tens and 8 ones. Then I trade 10 ones for 1 ten.','I draw a line and jump 30, then 8.','40 + 30 is 70. 5 + 8 is 13. 70 + 13 is 83.','I check with an easy number: 45 + 40 is 85. 38 is 2 less than 40, so 83 is right.'),
 jobs=[
 ('Think: Two Shelves of Books','Opti has <b>36 books</b> on one shelf and <b>27 books</b> on another shelf. How many books is that?','A place-value mat that already shows 36, for the first shelf.',[
   step('Add the second shelf','Add <b>27</b> to the mat: 2 tens discs and 7 ones discs. If a column has 10 or more, trade ten discs for one bigger disc. '+CHK,need='mat',cue=s1),
   step('Write what you did',q=f'30 + 20 = {n(50,"3 tens and 2 tens.")}. 6 + 7 = {n(13,"Count the ones before you traded.")}. 50 + 13 = {n(63,"Read your mat.")}.')],
  mat('mat','m211',63,start='0,0,3,6',why='Add 27 to 36. Then trade ten 1 discs for one 10 disc.'),['27 is 2 tens and 7 ones.','6 ones and 7 ones is 13 ones. That is enough to trade.','Put ten 1 discs in the box and take one 10 disc.'],'discs','atlas','I add the tens discs first. Then I add the ones and see if I need to trade.','<b>36 + 27 = 63.</b> Opti has 63 books.'),
 ('Your Turn: Break It Apart and Jump','Find <b>45 + 38</b>. Keep 45 whole and break 38 apart.','A number bond has a whole at the top and two parts under it. After that, you will use a number line that starts at 45.',[
   step('Break 38 apart','Drag two cards into the empty circles to break <b>38</b> into tens and ones. '+TBL,need='bond',cue=cw),
   step('Jump the tens, then the ones','Start at <b>45</b>. Lay a jump for the tens. Then lay a jump for the ones. '+JMP,need='jump',cue=s1),
   step('Write the numbers',q=f'45 + 30 = {n(75,"Where did the +30 jump land?")}. Then 75 + 8 = {n(83,"Where did the +8 jump land?")}.')],
  bond('bond','b212','38','{_}','{_}',['3','30','80','8'],['30','8'],['Put the tens in the first circle. 3 tens is 30.','Put the ones in the second circle.'])+jump('jump','j212',40,90,1,[40,50,60,70,80,90],45,[8,30,3],total=38,max=2,must=[75],mustwhy='You added 38. Now try it with the tens jump first, and then the ones.',why='You are adding 38.'),['The 3 in 38 is worth 30.','45, 55, 65, 75. That is 3 tens.','75 and 5 more is 80. Then 3 more.'],'bond','hazel','I land on 75 first. It is easy to add 8 from there.','<b>45 + 38 = 83</b>'),
 ('More Than 10 Ones','Find <b>58 + 34</b>.','A mat that shows 58.',[
   step('Add 34','Add <b>34</b> to the mat. Trade if you can. '+CHK,need='mat',cue=s1),
   step('Tell about the ones',q=f'8 ones and 4 ones is {n(12,"8, 9, 10 …")} ones. That is {n(1,"10 ones make 1 ten.")} ten and {n(2,"12 take away 10.")} ones.'),
   step('Write the sum',q=f'58 + 34 = {n(92,"Read your mat.")}')],
  mat('mat','m213',92,start='0,0,5,8',why='Add 34 to 58. Then trade ten 1 discs for one 10 disc.'),['34 is 3 tens and 4 ones.','You have 12 ones. Trade ten of them.','5 tens, 3 tens and 1 new ten is 9 tens.'],'discs','felix','50 + 30 is 80. 8 + 4 is 12. 80 + 12 is 92.','<b>58 + 34 = 92</b>'),
 ('Jump to the Next Ten','Find <b>68 + 25</b> a different way. Go to 70 first.','A number line that starts at 68. The next ten after 68 is 70.',[
   step('Lay the jumps','Lay jumps that add <b>25</b> in all. Stop at <b>70</b> first. '+JMP,need='jump',cue=s2),
   step('Write how you broke 25 apart',q=f'I used {n(2,"How far is it from 68 to 70?")} to get to 70. Then I had {n(23,"25 take away 2.")} left to add. 70 + 23 = {n(93,"70 + 20 is 90. Then add 3.")}')],
  jump('jump','j214',60,100,1,[60,70,80,90,100],68,[20,3,2,5],total=25,must=[70],why='You are adding 25.'),['68 needs 2 more to get to 70.','You used 2 of the 25. How many are left?','From 70, jump 20 and then 3.'],'nlw','cora','Adding to 70 is easy. That is why I go there first.','<b>68 + 25 = 93</b>'),
 ('On Your Own: The Missing Number','What number goes in the space? <b>46 + ? = 72</b>','A number line that starts at 46. The green flag marks 72.',[
   step('Jump to the flag','Lay jumps from 46 until you land on <b>72</b>. '+JMP,need='jump',cue=s0),
   step('Add your jumps',q=f'All of my jumps make {n(26,"Add up the jumps you used.")}, so 46 + {n(26,"It is the same number.")} = 72.')],
  jump('jump','j215',40,80,1,[40,50,60,70,80],46,[4,10,20,2],goal=72),['Which ten comes after 46?','From 50, how do you get to 70?','4, then 20, then 2. Add them.'],'nlw','atlas','The missing number is how far I have to jump.','<b>46 + 26 = 72</b>'),
 ('On Your Own: Match the Sums','Find each sum in your head. Break one number into tens and ones.','Four addition problems and some number cards. There are extra cards.',[
   step('Lay the cards','Drag each sum to its problem. '+TBL,need='slots',cue=cw),
   step('Tell how you did one',write=w('w-sums','Match the Sums','For 63 + 29, first I … Then I …','Pick one problem. Write the steps you did in your head.'),chips=['how you broke a number apart','what you added first'])],
  slots('slots','s216',[['34 + 52 =','_'],['17 + 45 =','_'],['63 + 29 =','_'],['55 + 35 =','_']],['62','82','90','86','52','92','80'],['86','62','92','90'],['30 + 50 is 80. 4 + 2 is 6.','10 + 40 is 50. 7 + 5 is 12.','60 + 20 is 80. 3 + 9 is 12.','50 + 30 is 80. 5 + 5 is 10.']),['Add the tens in your head first.','Then add the ones. Did you make a new ten?','For 17 + 45, 50 + 12 is 62.'],'discs','felix','I say it out loud: "Sixty, eighty, eighty-three, ninety-two."',''),
 ('Tulips in the Garden','A gardener planted <b>37 red tulips</b> and <b>48 yellow tulips</b>. How many tulips did she plant in all?','A number line that starts at 37, for the red tulips.',[
   step('Add the yellow tulips','Lay jumps that add <b>48</b>. '+JMP,need='jump',cue=s2),
   step('Answer the question',q=f'She planted {n(85,"37 + 40 is 77. Then add 8.")} tulips in all.')],
  jump('jump','j217',30,90,1,[30,40,50,60,70,80,90],37,[10,8,40,4],total=48,why='You are adding 48 yellow tulips.'),['48 is 40 and 8.','37 and 40 more is 77.','77 and 8 more is 85.'],'nlw','hazel','I write 40 + 8 under the 48. Then I know which jumps I need.',''),
 ('Mia\u2019s Mistake','Mia found <b>54 + 37</b>. She said, "50 + 30 is 80. 4 + 7 is 11. The answer is <b>81</b>." Is she right?','A mat that shows 54.',[
   step('Find the sum','Add <b>37</b> to the mat. Trade if you can. '+CHK,need='mat',cue=s1),
   step('Write the right answer',q=f'54 + 37 = {n(91,"Read your mat.")}'),
   step('Help Mia',write=w('w-mia','Mia\u2019s Mistake','Mia, 80 + 11 is … You forgot …','Tell Mia what she did wrong.'),chips=['what 4 + 7 makes','what happens to the new ten'])],
  mat('mat','m218',91,start='0,0,5,4',why='Add 37 to 54. Then trade ten 1 discs for one 10 disc.'),['37 is 3 tens and 7 ones.','11 ones is 1 ten and 1 one.','Mia added the 1 one. What about the ten?'],'discs','cora','I check with an easy number. 54 + 40 is 94, and 37 is 3 less than 40.','<b>54 + 37 = 91.</b> Mia forgot the new ten.')],
 check=['I can break a number into tens and ones.','I can add the tens, then the ones.','I remember the new ten when the ones make 10 or more.'],nexth='Mental Addition, Part 2',nextp='Next time you will add hundreds and tens in your head.',
 lv=['Which number will Claire keep whole? Watch and see.',"Let's find thirty-nine plus twenty-four... in our heads.\nFirst, keep thirty-nine whole. Break the second number apart. Twenty-four is twenty and four.\nNow add the tens. Start at thirty-nine and jump twenty. We land on fifty-nine.\nNext, add the ones. Fifty-nine and four more. One more is sixty, and three more is sixty-three.\nSo thirty-nine plus twenty-four is sixty-three.\nLet's check with discs. Nine ones and four ones is thirteen ones. Thirteen ones is one ten and three ones. Three tens, two tens, and one new ten make six tens. Six tens and three ones is sixty-three. It matches!\nWatch out! It is easy to forget that new ten. If you say fifty-three, count your tens again.\nSo keep one number whole. Break the other one into tens and ones. Then add one part at a time.",'Tens first, and then ones. Now try it in your head!'],
 kw=['mental math','break apart','sum'],
 gl=[('break apart','To split a number into parts, like 38 = 30 + 8.',1,[]),('sum','The answer when you add.',1,['sums']),('trade','To give one thing and get another thing that is worth the same.',0,['trades'])])
# ───────────── 3.02.02
L['3.02.02']=dict(id='3.02.02',title='Mental Addition, Part 2',place='Venice · 1500',art=VEN,detail=vSHIP,std=SA,
 eq='How is adding hundreds and tens like adding tens and ones?',eqpic=ways([('Small numbers','48 + 35 = 83'),('Big numbers','480 + 350 = 830')]),eqline='The steps are the same. The parts are <b>10 times as big</b>.',
 objs=['Break a number into hundreds and tens.','Add the hundreds first, then the tens.','Trade 10 tens for 1 hundred when you can.'],
 film='Ships in the Harbor',arth='Counting a harbor',today='you can add big numbers in your head, one part at a time.',
 notes='Students use the same steps as the last lesson with hundreds and tens. Stress <b>14 tens is 1 hundred and 4 tens</b>. Connect each problem to a smaller one (48 + 35 and 480 + 350). Watch for students who write 590 + 230 = 7,120.',
 ft='Add and Subtract 0, 1, 2',facts=['5 + 0','5 + 1','5 + 2','9 - 0','9 - 1','9 - 2','7 + 1','7 - 2','4 + 2','10 - 1'],
 rk='Remember from Lesson 1',rh='Break it apart',rok='Yes! The same steps will work today.',rb=f'<div class="sb-q">48 + 35: first 48 + 30 = {n(78,"4 tens and 3 tens is 7 tens.")}, then 78 + 5 = {n(83,"78 and 2 more is 80. Then 3 more.")}.</div>',
 vid='Same Steps, Bigger Parts',
 scr=['This is the city of Venice in the year fifteen hundred. The artist drew it as if he could fly above it like an owl. Look at all the ships! They carried things like cloth and pepper. People there had to add big numbers. You can do that in your head, too. Use the same steps as last time, with bigger parts.',
  'A museum had two hundred sixty visitors in the morning. It had three hundred seventy more in the afternoon. Add them on the mat.',
  'Six tens and seven tens is thirteen tens. Ten of those tens made one more hundred. That is six hundred thirty visitors.',
  'Welcome to the Lesson. Break the second number into hundreds and tens. Add the hundreds, and then add the tens.',
  'Two jobs. First, trade ten tens for one hundred. Then try jumping to the next hundred.',
  'Now you try. Find a missing number with jumps. Then match some big sums in your head.',
  'Last stop. Find out how many people rode a train. Then use a small problem to help with a big one.',
  'You added big numbers in your head. Hundreds first, then tens. Next time, we will subtract by counting up.'],
 learn=card('Learn','Hundreds first, then tens','<p style="margin:0">Find 480 + 350. Keep 480 whole. Break 350 into 300 and 50.</p>'+tr(['Add the hundreds: 480 + 300 = <b>780</b>','Add the tens: 780 + 50 = <b>830</b>'])+P('480 + 350 = <b>830</b>'))
  +card('Learn','When the tens make 10 or more',P('In 480 + 350, the tens are 8 tens and 5 tens. That is 13 tens, or <b>1 hundred and 3 tens</b>. The new hundred joins the other hundreds.')+ways([('10 tens','1 hundred'),('13 tens','1 hundred + 3 tens'),('17 tens','1 hundred + 7 tens')]))
  +crew('Four ways to find 480 + 350','I add the discs: 7 hundreds and 13 tens. Then I trade 10 tens for 1 hundred.','I draw a line and jump 300, then 50.','I know 48 + 35 is 83. So 48 tens + 35 tens is 83 tens. That is 830.','I check with an easy number: 500 + 350 is 850. 480 is 20 less, so 830.'),
 jobs=[
 ('Think: A Busy Museum','A museum had <b>260 visitors</b> in the morning and <b>370 visitors</b> in the afternoon. How many visitors came that day?','A mat that already shows 260, for the morning.',[
   step('Add the afternoon','Add <b>370</b> to the mat: 3 hundreds discs and 7 tens discs. Trade if a column has 10 or more. '+CHK,need='mat',cue=s2),
   step('Write what you did',q=f'200 + 300 = {n(500,"2 hundreds and 3 hundreds.")}. 60 + 70 = {n(130,"13 tens.")}. 500 + 130 = {n(630,"Read your mat.")}.')],
  mat('mat','m221',630,start='0,2,6,0',why='Add 370 to 260. Then trade ten 10 discs for one 100 disc.'),['370 is 3 hundreds and 7 tens.','6 tens and 7 tens is 13 tens. That is enough to trade.','Put ten 10 discs in the box and take one 100 disc.'],'discs','atlas','It is just like last time. I trade 10 of one kind for 1 of the next kind.','<b>260 + 370 = 630.</b> The museum had 630 visitors.'),
 ('Your Turn: Break It Apart and Jump','Find <b>480 + 350</b>. Keep 480 whole and break 350 apart.','A number bond for 350, and then a number line that starts at 480. Each small space is worth 10.',[
   step('Break 350 apart','Drag two cards into the empty circles to break <b>350</b> into hundreds and tens. '+TBL,need='bond',cue=cw),
   step('Jump the hundreds, then the tens','Start at <b>480</b>. Lay a jump for the hundreds. Then lay a jump for the tens. '+JMP,need='jump',cue=s1),
   step('Write the numbers',q=f'480 + 300 = {n(780,"Where did the +300 jump land?")}. Then 780 + 50 = {n(830,"Where did the +50 jump land?")}.')],
  bond('bond','b222','350','{_}','{_}',['30','300','5','50'],['300','50'],['Put the hundreds in the first circle. 3 hundreds is 300.','Put the tens in the second circle. 5 tens is 50.'])+jump('jump','j222',400,900,10,[400,500,600,700,800,900],480,[50,300,30],total=350,max=2,must=[780],mustwhy='You added 350. Now try it with the hundreds jump first, and then the tens.',why='You are adding 350.'),['The 3 in 350 is worth 300.','480, 580, 680, 780. That is 3 hundreds.','780 and 20 more is 800. Then 30 more.'],'bond','hazel','I land on 780 first. Then I only have 50 left to add.','<b>480 + 350 = 830</b>'),
 ('More Than 10 Tens','Find <b>590 + 230</b>.','A mat that shows 590.',[
   step('Add 230','Add <b>230</b> to the mat. Trade if you can. '+CHK,need='mat',cue=s2),
   step('Tell about the tens',q=f'9 tens and 3 tens is {n(12,"9, 10, 11 …")} tens. That is {n(1,"10 tens make 1 hundred.")} hundred and {n(2,"12 take away 10.")} tens.'),
   step('Write the sum',q=f'590 + 230 = {n(820,"Read your mat.")}')],
  mat('mat','m223',820,start='0,5,9,0',why='Add 230 to 590. Then trade ten 10 discs for one 100 disc.'),['230 is 2 hundreds and 3 tens.','You have 12 tens. Trade ten of them.','5 hundreds, 2 hundreds and 1 new hundred is 8 hundreds.'],'discs','felix','500 + 200 is 700. 90 + 30 is 120. 700 + 120 is 820.','<b>590 + 230 = 820</b>'),
 ('Jump to the Next Hundred','Find <b>670 + 250</b> a different way. Go to 700 first.','A number line that starts at 670. Each small space is worth 10.',[
   step('Lay the jumps','Lay jumps that add <b>250</b> in all. Stop at <b>700</b> first. '+JMP,need='jump',cue=s2),
   step('Write how you broke 250 apart',q=f'I used {n(30,"How far is it from 670 to 700?")} to get to 700. Then I had {n(220,"250 take away 30.")} left to add. 700 + 220 = {n(920,"Read it: seven hundred and two hundred twenty more.")}')],
  jump('jump','j224',600,1000,10,[600,700,800,900,1000],670,[200,20,30,50],total=250,must=[700],why='You are adding 250.'),['670 needs 3 more tens to get to 700.','You used 30 of the 250. How much is left?','From 700, jump 200 and then 20.'],'nlw','cora','I look for the next hundred. It is a nice place to stop.','<b>670 + 250 = 920</b>'),
 ('On Your Own: The Missing Number','What number goes in the space? <b>360 + ? = 610</b>','A number line that starts at 360. The green flag marks 610.',[
   step('Jump to the flag','Lay jumps from 360 until you land on <b>610</b>. '+JMP,need='jump',cue=s1),
   step('Add your jumps',q=f'All of my jumps make {n(250,"Add up the jumps you used.")}, so 360 + {n(250,"It is the same number.")} = 610.')],
  jump('jump','j225',300,700,10,[300,400,500,600,700],360,[10,40,100,200],goal=610),['Which hundred comes after 360?','From 400, how do you get to 600?','40, then 200, then 10. Add them.'],'nlw','atlas','I go to the next hundred, then to 600, and then I finish.','<b>360 + 250 = 610</b>'),
 ('On Your Own: Match the Sums','Find each sum in your head. Break one number into hundreds and tens.','Four addition problems and some number cards. There are extra cards.',[
   step('Lay the cards','Drag each sum to its problem. '+TBL,need='slots',cue=cw),
   step('Tell how you did one',write=w('w-sums','Match the Sums','For 280 + 640, first I … Then I …','Pick one problem. Write the steps you did in your head.'),chips=['how you broke a number apart','what you added first'])],
  slots('slots','s226',[['320 + 450 =','_'],['280 + 640 =','_'],['730 + 180 =','_'],['460 + 350 =','_']],['920','710','810','770','820','910','760'],['770','920','910','810'],['300 + 400 is 700. 20 + 50 is 70.','200 + 600 is 800. 80 + 40 is 120.','700 + 100 is 800. 30 + 80 is 110.','400 + 300 is 700. 60 + 50 is 110.']),['Add the hundreds in your head first.','Then add the tens. Did you make a new hundred?','For 280 + 640, 800 + 120 is 920.'],'discs','felix','28 + 64 is 92, so 280 + 640 is 920. A small fact helps me with a big one.',''),
 ('Riding the Train','<b>490 people</b> rode a train on Monday. <b>360 people</b> rode it on Tuesday. How many people rode the train on both days?','A number line that starts at 490, for Monday.',[
   step('Add Tuesday','Lay jumps that add <b>360</b>. '+JMP,need='jump',cue=s2),
   step('Answer the question',q=f'On both days, {n(850,"490 + 300 is 790. Then add 60.")} people rode the train.')],
  jump('jump','j227',400,900,10,[400,500,600,700,800,900],490,[10,100,300,50],total=360,why='You are adding 360 people.'),['360 is 300 and 60. Or it is 10 and 350.','490 and 10 more is 500.','500 and 350 more is 850.'],'nlw','hazel','490 is almost 500. I jump 10 first.',''),
 ('A Small Problem Helps a Big One','Ben knows that <b>38 + 45 = 83</b>. How can that help him find <b>380 + 450</b>?','A mat that shows 380.',[
   step('Find the big sum','Add <b>450</b> to the mat. Trade if you can. '+CHK,need='mat',cue=s2),
   step('Write both sums',q=f'38 + 45 = 83 and 380 + 450 = {n(830,"Read your mat.")}'),
   step('Tell Ben',write=w('w-ben','A Small Problem Helps a Big One','The two problems are the same because … They are different because …','How are the two problems alike? How are they different?'),chips=['the digits','what each digit is worth'])],
  mat('mat','m228',830,start='0,3,8,0',why='Add 450 to 380. Then trade ten 10 discs for one 100 disc.'),['450 is 4 hundreds and 5 tens.','8 tens and 5 tens is 13 tens.','38 tens and 45 tens is 83 tens.'],'discs','cora','I say "tens" after each number: 38 tens and 45 tens is 83 tens.','<b>380 + 450 = 830</b>')],
 check=['I can break a number into hundreds and tens.','I can add the hundreds, then the tens.','I can use a small problem to help with a big one.'],nexth='Mental Subtraction, Part 1',nextp='Next time you will subtract by counting up.',
 lv=['Did you know thirteen tens is one hundred thirty? You will use that today.',"Let's find two hundred ninety plus four hundred sixty.\nKeep two hundred ninety whole. Break four hundred sixty into four hundred and sixty.\nAdd the hundreds first. Two hundred ninety and four hundred is six hundred ninety.\nNow add the tens. Six hundred ninety and sixty more. Ten more is seven hundred. We still have fifty to add. Seven hundred fifty!\nSo two hundred ninety plus four hundred sixty is seven hundred fifty.\nLet's look at the discs. We have six hundreds and fifteen tens. Ten of those tens trade for one hundred. Now we have seven hundreds and five tens. That is seven hundred fifty.\nWatch out! Fifteen tens is not fifteen. It is one hundred fifty.\nHere is a tip. Twenty-nine plus forty-six is seventy-five. So twenty-nine tens plus forty-six tens is seventy-five tens. A small problem can help you with a big one.",'Hundreds first, and then tens. Now you try!'],
 kw=['hundreds','tens','regroup'],
 gl=[('break apart','To split a number into parts, like 350 = 300 + 50.',1,[]),('sum','The answer when you add.',0,['sums']),('trade','To give one thing and get another thing that is worth the same.',0,['trades'])])
# ───────────── 3.02.03
L['3.02.03']=dict(id='3.02.03',title='Mental Subtraction, Part 1',place='London · 1532',art=GIS,detail=gTAB,std=SA,
 eq='How can counting up help you subtract?',eqpic=ways([('Subtract','73 \u2212 68'),('Count up','68 to 70 is 2. 70 to 73 is 3.'),('Add the jumps','2 + 3 = 5')]),eqline='The <b>difference</b> tells how far apart two numbers are.',
 objs=['Find a difference by counting up.','Stop at a friendly number, like 70 or 80.','Decide when counting up is a good way to subtract.'],
 film='A Watch on the Table',arth='How much time is left?',today='subtraction can mean, how far is it from the small number to the big number?',
 notes='Students start at the smaller number and lay jumps until they reach the greater number. The jumps added together make the difference. Stress <b>go to the next ten first</b>. Watch for students who give the last number they landed on, not the total of the jumps.',
 ft='Doubles',facts=['2 + 2','3 + 3','4 + 4','5 + 5','6 + 6','7 + 7','8 + 8','9 + 9','12 - 6','16 - 8'],
 rk='Remember from 2nd grade',rh='Two ways to ask',rok='Yes! Subtraction can ask how many more you need.',rb=f'<div class="sb-q">11 - 8 = {n(3,"Count up: 9, 10, 11.")}</div><div class="sb-q">8 + {n(3,"How far is it from 8 to 11?")} = 11</div>'.replace(' - ',' \u2212 '),
 vid='Count Up to Subtract',
 scr=['This merchant is in his office in London, in fifteen thirty-two. Look at the little round gold box on his table. It is a watch! In those days, a watch was new and very special. When you want to know how much time is left, you can count up. Counting up is a good way to subtract, too.',
  'A book has forty pages. Opti has read thirty-six of them. How many pages are left? Start at thirty-six and jump to forty.',
  'It is four jumps of one from thirty-six to forty. So forty minus thirty-six is four.',
  'Welcome to the Lesson. Start at the smaller number. Jump to the next ten. Keep jumping until you reach the greater number.',
  'Two jobs. The numbers are farther apart now, so use bigger jumps. Stop at a friendly number on the way.',
  'Now you try. Fill in some missing numbers. Then decide when counting up is a good idea.',
  'Last stop. Find out how much of a movie is left. Then compare two ways to subtract.',
  'You subtracted by counting up. The jumps tell you how far apart the numbers are. Next time, we will subtract bigger numbers.'],
 learn=card('Learn','Start small and count up','<p style="margin:0">Find 73 \u2212 68. Start at 68 and count up to 73.</p>'+line(65,75,10,[65,70,75],[(68,'68'),(73,'73')],alt='A number line from 65 to 75 with points at 68 and 73')+tr(['From 68 to 70 is <b>2</b>.','From 70 to 73 is <b>3</b>.','2 + 3 = 5, so 73 \u2212 68 = <b>5</b>.']))
  +card('Learn','Friendly numbers',P('A <b>friendly number</b> is easy to work with. The next ten is a friendly number. For 92 \u2212 75, the friendly numbers are 80 and 90.')+ways([('75 to 80','5'),('80 to 90','10'),('90 to 92','2')])+P('5 + 10 + 2 = 17, so 92 \u2212 75 = <b>17</b>.'))
  +crew('Four ways to find 73 \u2212 68','I count on my fingers: 69, 70, 71, 72, 73. That is 5.','I draw a line and jump 2, then 3.','I think 68 + ? = 73.','I check by adding: 68 + 5 is 73.'),
 jobs=[
 ('Think: Pages Left to Read','A book has <b>40 pages</b>. Opti has read <b>36 pages</b>. How many pages are left?','A number line that starts at 36. The green flag marks 40.',[
   step('Jump to the flag','Start at <b>36</b>. Lay jumps until you land on <b>40</b>. '+JMP,need='jump',cue=s0),
   step('Write the difference',q=f'It is {n(4,"Add up your jumps.")} from 36 to 40, so 40 \u2212 36 = {n(4,"It is the same number.")}.')],
  jump('jump','j231',30,50,1,[30,40,50],36,[1,2,5],goal=40),['Count: 37, 38, 39, 40.','Two jumps of 2 work, too.','The difference is all of your jumps together.'],'nlw','atlas','I count the jumps, not the numbers I land on.','<b>40 \u2212 36 = 4.</b> There are 4 pages left.'),
 ('Your Turn: Stop at the Next Ten','Find <b>73 \u2212 68</b> by counting up.','A number line that starts at 68. The green flag marks 73.',[
   step('Lay two jumps','Jump to <b>70</b> first. Then jump to <b>73</b>. '+JMP,need='jump',cue=s1),
   step('Write the jumps',q=f'68 to 70 is {n(2,"69, 70.")}. 70 to 73 is {n(3,"71, 72, 73.")}. So 73 \u2212 68 = {n(5,"Add 2 and 3.")}.')],
  jump('jump','j232',60,80,1,[60,70,80],68,[1,2,3],goal=73,must=[70],max=2),['The next ten after 68 is 70.','From 70, how far is it to 73?','2 and 3 more is 5.'],'nlw','hazel','I always look for the next ten.','<b>73 \u2212 68 = 5</b>'),
 ('Three Jumps','Find <b>92 \u2212 75</b>. These numbers are farther apart.','A number line that starts at 75. The green flag marks 92.',[
   step('Lay the jumps','Jump from 75 to <b>80</b>. Then keep jumping until you land on <b>92</b>. '+JMP,need='jump',cue=s1),
   step('Add the jumps',q=f'5 + 10 + 2 = {n(17,"5 and 10 is 15. Then 2 more.")}, so 92 \u2212 75 = {n(17,"It is the same number.")}.')],
  jump('jump','j233',70,100,1,[70,80,90,100],75,[2,5,10],goal=92,must=[80],max=3),['The next ten after 75 is 80.','From 80 to 90 is one jump of 10.','From 90, you need 2 more.'],'nlw','felix','A jump of 10 saves a lot of counting.','<b>92 \u2212 75 = 17</b>'),
 ('Bigger Jumps','Find <b>84 \u2212 57</b> by counting up.','A number line that starts at 57. The green flag marks 84.',[
   step('Lay the jumps','Jump from 57 to <b>60</b>. Then jump by tens. Finish at <b>84</b>. '+JMP,need='jump',cue=s1),
   step('Write the difference',q=f'All of my jumps make {n(27,"3 and 20 and 4.")}, so 84 \u2212 57 = {n(27,"It is the same number.")}.'),
   step('Check by adding',q=f'57 + 27 = {n(84,"57 + 20 is 77. Then add 7.")}')],
  jump('jump','j234',50,90,1,[50,60,70,80,90],57,[10,3,4,20],goal=84,must=[60]),['From 57 to 60 is 3.','From 60 to 80 is 20.','From 80 to 84 is 4.'],'nlw','cora','I check with addition. 57 + 27 should get me back to 84.','<b>84 \u2212 57 = 27</b>'),
 ('On Your Own: What Is Missing?','Each problem is missing a different number. Count up to find it.','Three subtraction problems with empty spaces, and some number cards. There are extra cards.',[
   step('Lay the cards','Drag the missing number into each space. '+TBL,need='slots',cue=cw),
   step('Tell how you found one',write=w('w-miss','What Is Missing?','For 64 \u2212 ? = 59, I counted …','Pick one problem. How did you find the missing number?'))],
  slots('slots','s235',[['50 \u2212','_','= 47'],['64 \u2212','_','= 59'],['80 \u2212 74 =','_']],['13','6','4','3','16','5'],['3','5','6'],['How far is it from 47 to 50?','How far is it from 59 to 64?','How far is it from 74 to 80?']),['For the first one, start at 47 and count up to 50.','From 59 to 60 is 1. From 60 to 64 is 4.','From 74 to 80 is 6.'],'nlw','atlas','I put my finger on the small number and count up to the big one.',''),
 ('On Your Own: Close or Far Apart?','Counting up is quick when two numbers are close together. Which problems would you count up for?','Six subtraction cards and two trays.',[
   step('Sort the problems','Drag each card into a tray. '+SOR,need='sort',cue=cw),
   step('Tell how you decided',write=w('w-close','Close or Far Apart?','I would count up when … because …','How can you tell if counting up will be quick?'))],
  trays('sort','t236',['Close: count up','Far apart'],['71 \u2212 69','83 \u2212 12','52 \u2212 48','76 \u2212 21','90 \u2212 85','95 \u2212 30'],[0,1,0,1,0,1],['69 to 71 is only 2.','12 is a long way from 83.','48 to 52 is only 4.','21 is a long way from 76.','85 to 90 is only 5.','30 is a long way from 95.']),['Look at the tens. Are they the same or next to each other?','69 and 71 are almost neighbors.','For 83 and 12, you would need a lot of jumps.'],'nlw','hazel','I picture both numbers on a number line. Are they neighbors?',''),
 ('How Much of the Movie Is Left?','A movie is <b>45 minutes</b> long. You have watched <b>29 minutes</b>. How many minutes are left?','A number line that starts at 29. The green flag marks 45.',[
   step('Count up','Lay jumps from 29 to <b>45</b>. '+JMP,need='jump',cue=s0),
   step('Answer the question',q=f'There are {n(16,"Add up your jumps: 1 and 10 and 5.")} minutes left.')],
  jump('jump','j237',20,50,1,[20,30,40,50],29,[1,5,10],goal=45),['The next ten after 29 is 30.','From 30 to 40 is 10.','From 40 to 45 is 5.'],'nlw','felix','30 is only 1 away, so I go there first.',''),
 ('Count Up or Count Back?','Nia has two problems: <b>61 \u2212 58</b> and <b>61 \u2212 4</b>. Should she do them the same way?','Two number lines. On the first one you count up from 58. On the second one you count back from 61.',[
   step('Count up for 61 \u2212 58','Start at 58. Lay jumps to <b>61</b>. '+JMP,need='up',cue=s0),
   step('Count back for 61 \u2212 4','Start at 61. Lay jumps that take away <b>4</b>. '+JMP,need='back',cue=s0),
   step('Write both answers',q=f'61 \u2212 58 = {n(3,"Add up the jumps on the first line.")} and 61 \u2212 4 = {n(57,"Where did you land on the second line?")}'),
   step('Tell Nia',write=w('w-nia','Count Up or Count Back?','Count up when … Count back when …','When is counting up quicker? When is counting back quicker?'),chips=['numbers that are close together','taking away a small number'])],
  jump('up','j238a',50,70,1,[50,60,70],58,[1,2],goal=61)+jump('back','j238b',50,70,1,[50,60,70],61,[-1,-3],total=-4,why='You are taking away 4.'),['58 and 61 are very close.','4 is a small number to take away.','61, 60, 59, 58, 57.'],'nlw','cora','I look at both numbers before I pick a way.','<b>61 \u2212 58 = 3</b> and <b>61 \u2212 4 = 57</b>')],
 check=['I can find a difference by counting up.','I can stop at a friendly number.','I can tell when counting up is a good way.'],nexth='Mental Subtraction, Part 2',nextp='Next time you will subtract hundreds and tens by breaking a number apart.',
 lv=['How far apart are two numbers? Let us jump and find out.',"Let's find sixty-three minus forty-eight. We will count up.\nStart at the smaller number, forty-eight. Where do we want to go? Sixty-three.\nFirst, jump to the next ten. From forty-eight to fifty is two.\nNow jump by tens. From fifty to sixty is ten.\nWe are almost there. From sixty to sixty-three is three.\nNow add the jumps. Two and ten is twelve. Twelve and three is fifteen. So sixty-three minus forty-eight is fifteen.\nLet's check by adding. Forty-eight plus fifteen is sixty-three. It works!\nWatch out! The answer is not the number you land on. We landed on sixty-three, but that is where we wanted to go. The answer is how far we jumped.\nCounting up works best when the numbers are close together. If you had sixty-three minus five, it would be quicker to count back.",'Start small, stop at a ten, and add your jumps. Your turn!'],
 kw=['difference','count up','friendly number'],
 gl=[('difference','The answer when you subtract. It tells how far apart two numbers are.',1,[]),('friendly number','A number that is easy to work with, like 70 or 100.',1,['friendly numbers']),('count up','To start at the smaller number and go to the greater number.',1,['counting up'])])
# ───────────── 3.02.04
L['3.02.04']=dict(id='3.02.04',title='Mental Subtraction, Part 2',place='Augsburg, Germany · 1517',art=FUG,detail=fDRAW,std=SA,
 eq='How can you subtract big numbers in your head?',eqpic=ways([('Start','730 \u2212 250'),('Take away the hundreds','730 \u2212 200 = 530'),('Take away the tens','530 \u2212 50 = 480')]),eqline='Break the second number apart. Take away <b>one part at a time</b>.',
 objs=['Break the second number into hundreds and tens.','Subtract the hundreds, then the tens.','Choose a good way to subtract: count up or break apart.'],
 film='A Drawer for Every City',arth='One part at a time',today='a big subtraction is easier when you take away one part at a time.',
 notes='Students take discs off the mat and jump backward on a number line. Stress <b>break apart the number you are taking away</b>, and take away all of it. When there are not enough tens, trade 1 hundred for 10 tens. Watch for students who subtract the smaller digit from the bigger one (630 \u2212 280 = 450).',
 ft='Make 10',facts=['8 + 2','7 + 3','6 + 4','9 + 1','4 + 6','10 - 3','10 - 6','10 - 8','3 + 7','10 - 4'],
 rk='Remember from Lesson 2',rh='Hundreds and tens',rok='Yes! Today you will take those parts away.',rb=f'<div class="sb-q">250 = {n(200,"2 hundreds.")} + {n(50,"5 tens.")}</div><div class="sb-q">700 \u2212 300 = {n(400,"7 hundreds take away 3 hundreds.")}</div>',
 vid='Take Away One Part at a Time',
 scr=['Look behind the bookkeeper. See the drawers? Each one has the name of a city on it. Rome, Venice, Lisbon. He had a lot of papers, so he sorted them into parts. That made a big job easier. You can do the same thing with a big number. Break it into parts, and take away one part at a time.',
  'A farm stand has six hundred forty apples. It sells two hundred seventy. Take away the hundreds first. Then take away the tens.',
  'There were only four tens, and you needed seven. So you traded one hundred for ten tens. Three hundred seventy apples are left.',
  'Welcome to the Lesson. Keep the first number whole. Break the second number into hundreds and tens. Then take away each part.',
  'Two jobs. First, make a stop at a hundred on the way back. Then trade a hundred on the mat.',
  'Now you try. Match some differences. Then choose the best way to subtract.',
  'Last stop. Count the empty seats in a theater. Then help Omar find his mistake.',
  'You subtracted big numbers in your head. Break the second number apart, and take away one part at a time. Next time, we make one hundred and one thousand.'],
 learn=card('Learn','Hundreds first, then tens','<p style="margin:0">Find 730 \u2212 250. Keep 730 whole. Break 250 into 200 and 50.</p>'+tr(['Take away the hundreds: 730 \u2212 200 = <b>530</b>','Take away the tens: 530 \u2212 50 = <b>480</b>'])+P('730 \u2212 250 = <b>480</b>'))
  +card('Learn','Going past a hundred',P('For 530 \u2212 50, stop at 500 first. Take away 30 to get to <b>500</b>. You still have 20 to take away. 500 \u2212 20 = <b>480</b>.'))
  +crew('Four ways to find 730 \u2212 250','I take 2 hundreds discs off the mat. Then I trade a hundred so I can take away 5 tens.','I draw a line and jump back 200, then 50.','I think 73 \u2212 25 is 48. So 73 tens \u2212 25 tens is 48 tens. That is 480.','I check by adding: 480 + 250 is 730.'),
 jobs=[
 ('Think: The Apple Stand','A farm stand has <b>640 apples</b>. It sells <b>270 apples</b>. How many apples are left?','A mat that shows 640.',[
   step('Take away 270','Put 2 hundreds discs back in the box. Then take away 7 tens. If you need more tens, trade one 100 disc for ten 10 discs. '+CHK,need='mat',cue='[data-p^="m-2-"]'),
   step('Write what you did',q=f'640 \u2212 200 = {n(440,"6 hundreds take away 2 hundreds.")}. Then 440 \u2212 70 = {n(370,"Read your mat.")}.')],
  mat('mat','m241',370,start='0,6,4,0',why='Take away 270 from 640. Trade a hundred if you need more tens.'),['270 is 2 hundreds and 7 tens.','There are 4 tens, and you need to take away 7. Trade 1 hundred for 10 tens.','14 tens take away 7 tens is 7 tens.'],'discs','atlas','I can\u2019t take 7 tens from 4 tens, so I trade a hundred first.','<b>640 \u2212 270 = 370.</b> There are 370 apples left.'),
 ('Your Turn: Break It Apart and Jump Back','Find <b>730 \u2212 250</b>.','A number bond for 250, and then a number line. You start at 730 and jump back. Each small space is worth 10.',[
   step('Break 250 apart','Drag two cards into the empty circles to break <b>250</b> into hundreds and tens. '+TBL,need='bond',cue=cw),
   step('Jump back','Start at <b>730</b>. Jump back the hundreds. Then jump back the tens. '+JMP,need='jump',cue=s1),
   step('Write the numbers',q=f'730 \u2212 200 = {n(530,"Where did the first jump land?")}. Then 530 \u2212 50 = {n(480,"Where did the second jump land?")}.')],
  bond('bond','b242','250','{_}','{_}',['20','5','200','50'],['200','50'],['Put the hundreds in the first circle. 2 hundreds is 200.','Put the tens in the second circle. 5 tens is 50.'])+jump('jump','j242',400,800,10,[400,500,600,700,800],730,[-50,-200,-20],total=-250,max=2,must=[530],mustwhy='You took away 250. Now try it with the hundreds jump first, and then the tens.',why='You are taking away 250.'),['The 2 in 250 is worth 200.','730, 630, 530. That is 2 hundreds.','530 take away 30 is 500. Then take away 20 more.'],'bond','hazel','I jump back the big part first. Then there is not much left to do.','<b>730 \u2212 250 = 480</b>'),
 ('Stop at a Hundred','Find <b>420 \u2212 160</b>. Make a stop at 300.','A number line that starts at 420. Each small space is worth 10.',[
   step('Jump back','Lay jumps that take away <b>160</b> in all. Stop at <b>300</b> on the way. '+JMP,need='jump',cue=s2),
   step('Write the steps',q=f'420 \u2212 100 = {n(320,"4 hundreds take away 1 hundred.")}. 320 \u2212 20 = {n(300,"Take away 2 tens.")}. 300 \u2212 40 = {n(260,"30 tens take away 4 tens.")}.')],
  jump('jump','j243',200,500,10,[200,300,400,500],420,[-20,-40,-100],total=-160,must=[300],why='You are taking away 160.'),['Jump back 100 first.','From 320, how far back is 300?','You took away 100 and 20. There are 40 left to take away.'],'nlw','felix','I break the 60 into 20 and 40, because 20 gets me to 300.','<b>420 \u2212 160 = 260</b>'),
 ('Trade a Hundred','Find <b>510 \u2212 340</b>.','A mat that shows 510.',[
   step('Take away 340','Take <b>340</b> off the mat. Trade if you need more tens. '+CHK,need='mat',cue='[data-p^="m-2-"]'),
   step('Tell about the trade',q=f'510 has only 1 ten. I traded 1 hundred for {n(10,"A fair trade is 1 for 10.")} tens. Then I had {n(11,"10 tens and 1 more ten.")} tens.'),
   step('Write the difference',q=f'510 \u2212 340 = {n(170,"Read your mat.")}')],
  mat('mat','m244',170,start='0,5,1,0',why='Take away 340 from 510. Trade a hundred if you need more tens.'),['340 is 3 hundreds and 4 tens.','Put one 100 disc in the box and take ten 10 discs.','11 tens take away 4 tens is 7 tens.'],'discs','cora','I check by adding. 170 + 340 is 510.','<b>510 \u2212 340 = 170</b>'),
 ('On Your Own: Match the Differences','Find each difference in your head.','Four subtraction problems and some number cards. There are extra cards.',[
   step('Lay the cards','Drag each difference to its problem. '+TBL,need='slots',cue=cw),
   step('Tell how you did one',write=w('w-diff','Match the Differences','For 940 \u2212 460, first I … Then I …','Pick one problem. Write the steps you did in your head.'))],
  slots('slots','s245',[['870 \u2212 320 =','_'],['940 \u2212 460 =','_'],['650 \u2212 380 =','_'],['780 \u2212 590 =','_']],['290','480','190','550','370','270','580'],['550','480','270','190'],['870 \u2212 300 is 570. Then take away 20.','940 \u2212 400 is 540. Then take away 60.','650 \u2212 300 is 350. Then take away 80.','780 \u2212 500 is 280. Then take away 90.']),['Take away the hundreds first.','Stop at a hundred if you need to.','540 \u2212 40 is 500. Then take away 20 more.'],'nlw','atlas','After I match one, I check it by adding.',''),
 ('On Your Own: Which Way Is Better?','You know two ways to subtract. Which one would you use for each problem?','Six subtraction cards and two trays.',[
   step('Sort the problems','Drag each card into a tray. '+SOR,need='sort',cue=cw),
   step('Tell how you decided',write=w('w-way','Which Way Is Better?','I count up when … I break apart when …','How do you decide which way to use?'))],
  trays('sort','t246',['Count up','Break apart'],['52 \u2212 49','750 \u2212 240','83 \u2212 78','930 \u2212 470','610 \u2212 605','660 \u2212 350'],[0,1,0,1,0,1],['49 and 52 are close together.','750 and 240 are far apart.','78 and 83 are close together.','930 and 470 are far apart.','605 and 610 are close together.','660 and 350 are far apart.']),['Are the two numbers close together?','605 to 610 is only 5, even though the numbers are big.','For far apart numbers, break the second number into hundreds and tens.'],'nlw','felix','Close together? I count up. Far apart? I break it apart.',''),
 ('Seats in the Theater','A theater has <b>810 seats</b>. <b>560 seats</b> are full. How many seats are empty?','A number line that starts at 810. Each small space is worth 10.',[
   step('Jump back','Lay jumps that take away <b>560</b>. '+JMP,need='jump',cue=s2),
   step('Answer the question',q=f'There are {n(250,"810 take away 500 is 310. Then take away 60.")} empty seats.')],
  jump('jump','j247',200,900,10,[200,300,400,500,600,700,800,900],810,[-10,-50,-500,-100],total=-560,why='You are taking away 560 full seats.'),['560 is 500 and 60.','810 take away 500 is 310.','310 take away 10 is 300. Then take away 50.'],'nlw','hazel','I break 60 into 10 and 50 so I can stop at 300.',''),
 ('Omar\u2019s Mistake','Omar found <b>630 \u2212 280</b>. He said, "600 \u2212 200 is 400. 80 \u2212 30 is 50. The answer is <b>450</b>." Is he right?','A number line that starts at 630. Each small space is worth 10.',[
   step('Find the difference','Lay jumps that take away <b>280</b>. '+JMP,need='jump',cue=s2),
   step('Write the right answer',q=f'630 \u2212 280 = {n(350,"Where did you land?")}'),
   step('Help Omar',write=w('w-omar','Omar\u2019s Mistake','Omar, you have to take away …, but you …','Tell Omar what he did wrong.'),chips=['the 80 he had to take away','what he did with 80 and 30'])],
  jump('jump','j248',300,700,10,[300,400,500,600,700],630,[-30,-50,-200],total=-280,why='You are taking away 280.'),['280 is 200 and 80.','630 take away 200 is 430. Now take away 80.','Omar did 80 \u2212 30. Which number has the 80 that gets taken away?'],'nlw','cora','I check by adding. 450 + 280 is 730, so 450 is too big.','<b>630 \u2212 280 = 350.</b> Omar took 30 away from 80. He needed to take 80 away.')],
 check=['I can break the second number into hundreds and tens.','I can take away one part at a time.','I can choose a good way to subtract.'],nexth='Making 100 and 1,000',nextp='Next time you will find pairs of numbers that make 100 and 1,000.',
 lv=['Big numbers? No problem. Watch how we break one apart.',"Let's find six hundred ten minus three hundred fifty.\nKeep six hundred ten whole. Break apart the number we are taking away. Three hundred fifty is three hundred and fifty.\nFirst, take away the hundreds. Six hundred ten minus three hundred is three hundred ten.\nNow take away fifty. We are at three hundred ten. Take away ten to get to three hundred. We still need to take away forty more. Three hundred minus forty is two hundred sixty.\nSo six hundred ten minus three hundred fifty is two hundred sixty.\nLet's check by adding. Two hundred sixty plus three hundred fifty is six hundred ten. It works!\nWatch out! Look at the tens in this problem. One ten and five tens. You can't turn them around and do five minus one. We have to take away five tens, so we go past a hundred.",'Hundreds first, then tens. Take away every part. Now you try!'],
 kw=['subtract','take away'],
 gl=[('break apart','To split a number into parts, like 250 = 200 + 50.',1,[]),('difference','The answer when you subtract. It tells how far apart two numbers are.',0,['differences']),('trade','To give one thing and get another thing that is worth the same.',0,['traded'])])
# ───────────── 3.02.05
L['3.02.05']=dict(id='3.02.05',title='Making 100 and 1,000',place='London · 1532',art=GIS,detail=gCOIN,std=SA,
 eq='What number do you need to make 100 or 1,000?',eqpic=ways([('Make 10','4 + 6 = 10'),('Make 100','40 + 60 = 100'),('Make 1,000','400 + 600 = 1,000')]),eqline='Pairs that make 10 help you make 100 and 1,000.',
 objs=['Find the number that makes 100.','Find the number that makes 1,000.','Use a pair to subtract from 100 or 1,000.'],
 film='Filling the Coin Box',arth='How many more to fill it?',today='every number has a partner that makes 100 or 1,000.',
 notes='Students find the partner with two jumps: to the next ten (or hundred), then to 100 (or 1,000). They also fit paper strips to fill a bar. Watch for students who make the tens and the ones both add to 10 (28 + 82 = 100). The ones already make a new ten.',
 ft='Almost Doubles',facts=['6 + 7','7 + 8','8 + 9','5 + 6','4 + 5','9 + 8','6 + 5','7 + 6','8 + 7','5 + 4'],
 rk='Remember from 2nd grade',rh='Pairs that make 10',rok='Yes! You will use these pairs today.',rb=f'<div class="sb-q">7 + {n(3,"7, 8, 9, 10.")} = 10</div><div class="sb-q">70 + {n(30,"7 tens and 3 tens is 10 tens.")} = 100</div>',
 vid='Two Jumps to 100',
 scr=['Look closely at the merchant\'s table. There is a round metal box with gold coins in it. The lid is pushed open. Say you wanted one hundred coins in a box, and some are in there already. How many more would you need? Every number has a partner that makes one hundred. Today you will find the partners.',
  'A puzzle has one hundred pieces. Sixty-four pieces are in place. How many more pieces does it need? Jump to one hundred and find out.',
  'Six more made seventy. Thirty more made one hundred. So the partner of sixty-four is thirty-six.',
  'Welcome to the Lesson. You can find a partner in two jumps. Jump to the next ten first. Then jump to one hundred.',
  'Two jobs. Now you will make one thousand. First use jumps. Then use paper strips.',
  'Now you try. Find pairs that make one thousand. Then use partners to subtract.',
  'Last stop. Find out how many more tickets a class needs to sell. Then see how much one pair can tell you.',
  'You can make one hundred and one thousand. When you know one partner, you can find the other. The Concept Check is next. You are ready!'],
 learn=card('Learn','Two jumps to 100','<p style="margin:0">What number goes with 28 to make 100?</p>'+tr(['28 to 30 is <b>2</b>.','30 to 100 is <b>70</b>.','2 + 70 = <b>72</b>, so 28 + 72 = 100.']))
  +card('Learn','Two jumps to 1,000','<p style="margin:0">What number goes with 360 to make 1,000?</p>'+tr(['360 to 400 is <b>40</b>.','400 to 1,000 is <b>600</b>.','40 + 600 = <b>640</b>, so 360 + 640 = 1,000.'])+P('A pair also helps you subtract. If 360 + 640 = 1,000, then 1,000 \u2212 360 = <b>640</b>.'))
  +crew('Four ways to make 100 with 28','I count up with discs: 2 ones to make 30, then 7 tens.','I draw a number bond with 100 at the top and 28 in one part.','The ones make 10. The tens make 90. 8 + 2 and 20 + 70.','I check by adding: 28 + 72. 28 + 70 is 98, and 2 more is 100.'),
 jobs=[
 ('Think: The 100-Piece Puzzle','A puzzle has <b>100 pieces</b>. <b>64 pieces</b> are in place. How many more pieces does it need?','A number line that starts at 64. The green flag marks 100.',[
   step('Jump to 100','Lay jumps from 64 to <b>100</b>. Stop at <b>70</b> first. '+JMP,need='jump',cue=s1),
   step('Write the partner',q=f'6 + 30 = {n(36,"Add your two jumps.")}, so 64 + {n(36,"It is the same number.")} = 100.')],
  jump('jump','j251',60,100,1,[60,70,80,90,100],64,[30,6,10],goal=100,must=[70]),['The next ten after 64 is 70.','70 and 30 make 100.','6 and 30 more is 36.'],'nlw','atlas','First I finish the ten. Then I finish the hundred.','<b>64 + 36 = 100.</b> The puzzle needs 36 more pieces.'),
 ('Your Turn: Find the Partner of 28','What number goes with 28 to make 100? <b>28 + ? = 100</b>','A number line that starts at 28, and then a number bond with 100 at the top.',[
   step('Lay two jumps','Jump from 28 to <b>30</b>. Then jump to <b>100</b>. '+JMP,need='jump',cue=s0),
   step('Finish the number bond','Drag the partner of 28 into the empty circle. '+TBL,need='bond',cue=cw),
   step('Write the pair',q=f'28 + {n(72,"2 and 70 more.")} = 100')],
  jump('jump','j252',20,100,2,[20,30,40,50,60,70,80,90,100],28,[70,2,12],goal=100,must=[30],max=2)+bond('bond','b252','100','28','{_}',['82','72','78','62'],['72'],['28 + 82 is 110. The ones already make a new ten. Add your two jumps.']),['The next ten after 28 is 30.','From 30 to 100 is 7 tens.','2 and 70 more is 72.'],'bond','hazel','I check that the ones make 10 and the tens make 90.','<b>28 + 72 = 100</b>'),
 ('Two Jumps to 1,000','What number goes with 360 to make 1,000? <b>360 + ? = 1,000</b>','A number line that starts at 360. The green flag marks 1,000. Each small space is worth 20.',[
   step('Lay two jumps','Jump to the next hundred. Then jump to <b>1,000</b>. '+JMP,need='jump',cue=s1),
   step('Write the jumps',q=f'360 to 400 is {n(40,"4 tens.")}. 400 to 1,000 is {n(600,"6 hundreds.")}. So 360 + {n(640,"Add your two jumps.")} = 1,000.')],
  jump('jump','j253',300,1000,20,[300,400,500,600,700,800,900,1000],360,[600,40,100],goal=1000,must=[400],max=2),['The next hundred after 360 is 400.','4 hundreds and 6 hundreds make 10 hundreds.','40 and 600 more is 640.'],'nlw','felix','It is the same as making 100. Everything is just 10 times as big.','<b>360 + 640 = 1,000</b>'),
 ('Fill the Bar','The top bar is <b>1,000</b>. Fill the bottom bar so it is just as long.','Paper strips cut to size. A longer strip stands for a greater number.',[
   step('Build the bars','Lay the <b>1,000</b> strip in the Whole row. Lay the <b>250</b> strip in the Parts row. Then find the strip that fills it to the end. '+BARC,need='bar',cue=s0),
   step('Write the pair',q=f'250 + {n(750,"Which strip filled the bar?")} = 1,000')],
  bar('bar','r254',['Whole','Parts'],[[1000,'1,000',1],[650,'650',3],[250,'250',2],[750,'750',3],[850,'850',3]],[[0],[2,3]],['The whole is 1,000.','250 needs 50 more to make 300. Then 300 needs 700 more.']),['Lay 250 first. Then look at how much space is left.','250 and 50 more is 300. 300 and 700 more is 1,000.','50 and 700 more is 750.'],'barpw','cora','If my bar is too long or too short, I know to try a different strip.','<b>250 + 750 = 1,000</b>'),
 ('On Your Own: Pairs That Make 1,000','Find a partner for each number so the pair makes <b>1,000</b>.','Four numbers and some number cards. There are extra cards.',[
   step('Lay the partners','Drag a card into each space to make 1,000. '+TBL,need='slots',cue=cw),
   step('Tell how you found one',write=w('w-pair','Pairs That Make 1,000','For 320, I jumped to … Then I …','Pick one number. How did you find its partner?'))],
  slots('slots','s255',[['320 +','_','= 1,000'],['590 +','_','= 1,000'],['880 +','_','= 1,000'],['170 +','_','= 1,000']],['410','220','680','830','780','120','510'],['680','410','120','830'],['320 to 400 is 80. 400 to 1,000 is 600.','590 to 600 is 10. 600 to 1,000 is 400.','880 to 900 is 20. 900 to 1,000 is 100.','170 to 200 is 30. 200 to 1,000 is 800.']),['Jump to the next hundred first.','Then jump to 1,000.','590 and 10 is 600. 600 and 400 is 1,000.'],'nlw','atlas','I add each pair to check it.',''),
 ('On Your Own: Use a Partner to Subtract','A partner can help you subtract. For 100 \u2212 57, think: <b>57 + ? = 100</b>.','Four subtraction problems and some number cards. There are extra cards.',[
   step('Lay the cards','Drag each answer to its problem. '+TBL,need='slots',cue=cw),
   step('Check two of them',q=f'57 + 43 = {n(100,"57 + 40 is 97. Then add 3.")} and 460 + 540 = {n(1000,"460 + 500 is 960. Then add 40.")}')],
  slots('slots','s256',[['100 \u2212 57 =','_'],['100 \u2212 95 =','_'],['1,000 \u2212 460 =','_'],['1,000 \u2212 710 =','_']],['390','43','540','5','640','290','53'],['43','5','540','290'],['57 to 60 is 3. 60 to 100 is 40.','95 to 100 is only 5.','460 to 500 is 40. 500 to 1,000 is 500.','710 to 800 is 90. 800 to 1,000 is 200.']),['For 100 \u2212 57, start at 57 and jump to 100.','For 1,000 \u2212 460, start at 460.','710 needs 90 to get to 800.'],'nlw','felix','I turn it into adding. What goes with 57 to make 100?',''),
 ('Selling Tickets','A class wants to sell <b>1,000 tickets</b> for the school play. They have sold <b>580 tickets</b>. How many more do they need to sell?','A number line that starts at 580. The green flag marks 1,000. Each small space is worth 10.',[
   step('Jump to 1,000','Lay jumps from 580 to <b>1,000</b>. '+JMP,need='jump',cue=s0),
   step('Answer the question',q=f'They need to sell {n(420,"20 and 400 more.")} more tickets.')],
  jump('jump','j257',500,1000,10,[500,600,700,800,900,1000],580,[20,100,400],goal=1000),['The next hundred after 580 is 600.','From 600 to 1,000 is 400.','20 and 400 more is 420.'],'nlw','hazel','I draw a bar for 1,000 and mark the part that is done.',''),
 ('One Pair Can Tell You a Lot','Lena knows that <b>37 + 63 = 100</b>. What else does she know without doing more math?','Three problems with empty spaces, and some number cards. There is an extra card.',[
   step('Lay the cards','Use 37 + 63 = 100 to finish each one. '+TBL,need='slots',cue=cw),
   step('Tell why it works',write=w('w-lena','One Pair Can Tell You a Lot','I know 100 \u2212 37 because … I know 370 + 630 because …','How does 37 + 63 = 100 help with the other problems?'),chips=['the whole and the parts','numbers that are 10 times as big'])],
  slots('slots','s258',[['100 \u2212 37 =','_'],['100 \u2212 63 =','_'],['370 + 630 =','_']],['1,000','37','100','63'],['63','37','1,000'],['The whole is 100. One part is 37. What is the other part?','The whole is 100. One part is 63. What is the other part?','37 tens and 63 tens is 100 tens. How much is that?']),['100 is the whole. 37 and 63 are the parts.','Take away one part, and the other part is left.','100 tens is 1,000.'],'bond','cora','I draw one number bond. It gives me all of these.','<b>One pair, many facts.</b>')],
 check=['I can find the partner that makes 100.','I can find the partner that makes 1,000.','I can use a partner to subtract.'],nexth='Concept Check, then Lesson 6',nextp='You will show what you know so far. Then you will learn a trick for numbers that are close to a hundred.',
 lv=['Can you find the missing partner? Two jumps will do it.',"What number goes with forty-seven to make one hundred?\nStart at forty-seven. Jump to the next ten. From forty-seven to fifty is three.\nNow jump to one hundred. From fifty to one hundred is fifty.\nAdd the two jumps. Three and fifty is fifty-three. So forty-seven and fifty-three make one hundred.\nNow let's make one thousand. Start at seven hundred forty. Jump to the next hundred. From seven hundred forty to eight hundred is sixty. From eight hundred to one thousand is two hundred. Sixty and two hundred is two hundred sixty. So seven hundred forty and two hundred sixty make one thousand.\nWatch out! Some people think forty-seven goes with sixty-three. But seven and three already make a ten. Forty-seven plus sixty-three is one hundred ten. That is too much.\nPartners help you subtract, too. One hundred minus forty-seven is fifty-three.",'Two jumps, and add them up. Now find some partners!'],
 kw=['partner','pair','one thousand'],
 gl=[('partner','The number that goes with another number to make 100 or 1,000.',1,['partners']),('pair','Two numbers that go together.',1,['pairs'])])
