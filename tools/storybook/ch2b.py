from ch2a import *
AS='Press <b>Check my trays</b>.'
def wr(i,t,ph,pr,ch=None): return dict(write=w(i,t,ph,pr),**({'chips':ch} if ch else {}))
# ───────────── 3.02.06
L['3.02.06']=dict(id='3.02.06',title='Strategies for Numbers Close to Hundreds',place='Venice · 1500',art=VEN,detail=vSHIP,std=SA,
 eq='What can you do when a number is almost a hundred?',eqpic=ways([('Hard','257 + 98'),('Easy','257 + 100 = 357'),('Fix it','357 \u2212 2 = 355')]),eqline='98 is almost 100. Use 100, and then <b>fix the extra</b>.',
 objs=['Find numbers that are close to a hundred.','Add or subtract the hundred first.','Fix your answer by the small extra amount.'],
 film='About One Hundred Ships',arth='Almost a hundred',today='when a number is close to a hundred, use the hundred and then fix your answer.',
 notes='Students add a 100 disc and take back 1 or 2 ones, or take away a 100 disc and give some ones back. Stress <b>ask if you added or took away too much</b>. For adding, take the extra away. For subtracting, give the extra back. Watch for students who fix it the wrong way (384 + 97 = 487).',
 ft='Add 10 and Subtract 10',facts=['24 + 10','35 - 10','48 + 10','62 - 10','17 + 10','90 - 10','53 + 10','71 - 10','29 + 10','100 - 10'],
 rk='Remember from Lesson 5',rh='How far from the hundred?',rok='Yes! These numbers are very close to a hundred.',rb=f'<div class="sb-q">97 + {n(3,"98, 99, 100.")} = 100</div><div class="sb-q">298 + {n(2,"299, 300.")} = 300</div>',
 vid='Use the Hundred, Then Fix It',
 scr=['Here is Venice again. Say you count ninety-eight ships in the harbor. If a friend asks, you might say, about one hundred. Ninety-eight is so close to one hundred! And one hundred is much easier to add. Today you will use the easy number first. Then you will fix your answer so it is exactly right.',
  'Opti has one hundred thirty-six shells and finds ninety-nine more. Adding one hundred is easy. Try that, and then fix it.',
  'You added one hundred. That was one too many, so you took one back. The answer is two hundred thirty-five.',
  'Welcome to the Lesson. Find the number that is close to a hundred. Use the hundred. Then ask, did I add too much? Did I take away too much?',
  'Two jobs. Both of them subtract. Think hard about which way to fix your answer.',
  'Now you try. Decide which way to fix each one. Then match some answers.',
  'Last stop. Find out how many pumpkins are left. Then help Zoe fix her answer the right way.',
  'You can use a hundred to make hard numbers easy. Just remember to fix the extra. Next time, we will draw bar models.'],
 learn=card('Learn','Adding: take the extra back','<p style="margin:0">Find 257 + 98.</p>'+tr(['98 is 2 less than 100.','Add 100: 257 + 100 = <b>357</b>','You added 2 too many. Take 2 away: 357 \u2212 2 = <b>355</b>']))
  +card('Learn','Subtracting: give the extra back','<p style="margin:0">Find 563 \u2212 198.</p>'+tr(['198 is 2 less than 200.','Take away 200: 563 \u2212 200 = <b>363</b>','You took away 2 too many. Give 2 back: 363 + 2 = <b>365</b>']))
  +crew('Four ways to find 257 + 98','I put a 100 disc on the mat and take 2 ones off.','I draw a big jump of 100 and a tiny jump back of 2.','I move 2 from 257 to 98. Now it is 255 + 100.','I check: my answer should be a little less than 357. 355 is right.'),
 jobs=[
 ('Think: Almost 100 Shells','Opti has <b>136 shells</b>. He finds <b>99 more</b>. How many shells does he have now?','A mat that shows 136. You could add 9 tens and 9 ones, but there is an easier way.',[
   step('Add 99 the easy way','Add one <b>100</b> disc. That is 1 too many, so take away one <b>1</b> disc. '+CHK,need='mat',cue=s2),
   step('Write what you did',q=f'136 + 100 = {n(236,"1 more hundred.")}. I added {n(1,"99 is 1 less than 100.")} too many. 236 \u2212 1 = {n(235,"Read your mat.")}.')],
  mat('mat','m261',235,start='0,1,3,6',why='Adding 99 is the same as adding 100 and taking 1 away.'),['99 is 1 less than 100.','136 and 100 more is 236.','Take 1 back: 235.'],'discs','atlas','One disc is much faster than 18 discs!','<b>136 + 99 = 235.</b> Opti has 235 shells.'),
 ('Your Turn: A Big Jump and a Little Jump Back','Find <b>257 + 98</b>.','A number line that starts at 257. Green strips go forward. Orange strips go back.',[
   step('Lay two jumps','Lay a jump for the hundred. Then lay a little jump to fix it. '+JMP,need='jump',cue=s1),
   step('Write the numbers',q=f'257 + 100 = {n(357,"1 more hundred.")}. 98 is {n(2,"99, 100.")} less than 100, so 357 \u2212 2 = {n(355,"357, 356, 355.")}.')],
  jump('jump','j262',250,370,10,[250,300,350],257,[2,100,-2,-10],total=98,max=2,why='You are adding 98. Use +100, and then fix it.'),['98 is almost 100. Jump 100.','You jumped too far. How much too far?','Go back 2.'],'nlw','hazel','The little jump back is always how far the number was from 100.','<b>257 + 98 = 355</b>'),
 ('Take Away 99','Find <b>245 \u2212 99</b>.','A mat that shows 245.',[
   step('Take away 99 the easy way','Take away one <b>100</b> disc. That is 1 too many, so put one <b>1</b> disc back on the mat. '+CHK,need='mat',cue='[data-p^="m-2-"]'),
   step('Write what you did',q=f'245 \u2212 100 = {n(145,"1 less hundred.")}. I took away 1 too many, so I gave 1 back. 145 + 1 = {n(146,"Read your mat.")}.')],
  mat('mat','m263',146,start='0,2,4,5',why='Taking away 99 is the same as taking away 100 and giving 1 back.'),['99 is 1 less than 100.','245 take away 100 is 145.','You only needed to take away 99. Give 1 back.'],'discs','felix','I took too much, so I give some back.','<b>245 \u2212 99 = 146</b>'),
 ('Close to 200','Find <b>563 \u2212 198</b>.','A number line that starts at 563. Each small space is worth 10.',[
   step('Lay two jumps','Jump back for the hundreds. Then lay a little jump to fix it. '+JMP,need='jump',cue=s1),
   step('Write the numbers',q=f'563 \u2212 200 = {n(363,"2 less hundreds.")}. 198 is {n(2,"199, 200.")} less than 200, so 363 + 2 = {n(365,"364, 365.")}.')],
  jump('jump','j264',350,570,10,[350,400,450,500,550],563,[-2,-200,2,-100],total=-198,max=2,why='You are taking away 198. Use \u2212200, and then fix it.'),['198 is almost 200.','563 take away 200 is 363.','You took away 2 too many. Go forward 2.'],'nlw','cora','I check by adding. 365 + 200 is 565, and 2 less is 563.','<b>563 \u2212 198 = 365</b>'),
 ('On Your Own: Which Way Do You Fix It?','You used the easy hundred. Now you need to fix the extra. Which way?','Six cards and two trays.',[
   step('Sort the cards','Drag each card into a tray. '+AS,need='sort',cue=cw),
   step('Tell why',**wr('w-fix','Which Way Do You Fix It?','When I add 100 for 98, I … When I subtract 100 for 98, I …','Why do you fix adding and subtracting in different ways?'))],
  trays('sort','t265',['Take the extra away','Give the extra back'],['+ 98','\u2212 99','+ 299','\u2212 298','\u2212 397','+ 197'],[0,1,0,1,1,0],['You added 100. That is 2 too many.','You took away 100. That is 1 too many.','You added 300. That is 1 too many.','You took away 300. That is 2 too many.','You took away 400. That is 3 too many.','You added 200. That is 3 too many.']),['Did you add too much? Take some away.','Did you take away too much? Give some back.','For \u2212 397, you took away 400. The number only asked for 397.'],'discs','hazel','I think about shells. If I got too many, I put some back.',''),
 ('On Your Own: Match the Answers','Use the hundred, and then fix it.','Four problems and some number cards. There are extra cards.',[
   step('Lay the cards','Drag each answer to its problem. '+TBL,need='slots',cue=cw),
   step('Tell how you did one',**wr('w-match','Match the Answers','For 750 \u2212 298, I used 300. Then I …','Pick one problem. Write the steps you did in your head.'))],
  slots('slots','s266',[['425 + 99 =','_'],['318 + 197 =','_'],['750 \u2212 298 =','_'],['641 \u2212 99 =','_']],['448','524','540','515','452','526','542'],['524','515','452','542'],['425 + 100 is 525. You added 1 too many.','318 + 200 is 518. You added 3 too many.','750 \u2212 300 is 450. You took away 2 too many.','641 \u2212 100 is 541. You took away 1 too many.']),['Which number in the problem is close to a hundred?','Use the hundred first.','For 750 \u2212 298, 450 is too small. Give 2 back.'],'nlw','atlas','I ask, "Is my answer too big or too small right now?"',''),
 ('Pumpkins at the Farm','A farm had <b>474 pumpkins</b>. It sold <b>295</b>. How many pumpkins are left?','A mat that shows 474.',[
   step('Take away 295 the easy way','295 is close to 300. Take away 300. Then fix it with 1 discs. '+CHK,need='mat',cue='[data-p^="m-2-"]'),
   step('Answer the question',q=f'There are {n(179,"Read your mat.")} pumpkins left.')],
  mat('mat','m267',179,start='0,4,7,4',why='Taking away 295 is the same as taking away 300 and giving 5 back.'),['295 is 5 less than 300.','474 take away 300 is 174.','You took away 5 too many. Give 5 back.'],'discs','felix','I put my 5 ones back at the end so I don\u2019t forget.',''),
 ('Zoe\u2019s Mistake','Zoe found <b>384 + 97</b>. She said, "384 + 100 is 484. 484 + 3 is <b>487</b>." Is she right?','A number line that starts at 384. Green strips go forward. Orange strips go back.',[
   step('Find the sum','Lay two jumps to add <b>97</b> the easy way. '+JMP,need='jump',cue=s1),
   step('Write the right answer',q=f'384 + 97 = {n(481,"484 take away 3.")}'),
   step('Help Zoe',**wr('w-zoe','Zoe\u2019s Mistake','Zoe, you added 100, and that was …, so …','Tell Zoe what she did wrong.',['how much too many she added','which way to fix it']))],
  jump('jump','j268',380,500,10,[380,400,450,500],384,[3,100,-3],total=97,max=2,why='You are adding 97. Use +100, and then fix it.'),['97 is 3 less than 100.','Did Zoe add too much or too little?','She added 3 too many. She needs to take 3 away.'],'nlw','cora','384 + 97 has to be less than 384 + 100. 487 is too big.','<b>384 + 97 = 481.</b> Zoe fixed it the wrong way.')],
 check=['I can spot a number that is close to a hundred.','I can use the hundred to add or subtract.','I can fix my answer the right way.'],nexth='Sum and Difference',nextp='Next time you will build bar models to show a whole and its parts.',
 lv=['Ninety-nine is almost one hundred. That can save you a lot of work.',"Let's find four hundred sixty-eight plus one hundred ninety-nine.\nLook at one hundred ninety-nine. It is so close to two hundred! It is only one less.\nTwo hundred is easy to add. Four hundred sixty-eight plus two hundred is six hundred sixty-eight.\nBut we added one too many. So take one away. Six hundred sixty-seven.\nNow let's try subtracting. Six hundred twenty minus ninety-eight.\nNinety-eight is two less than one hundred. Take away one hundred. That is five hundred twenty.\nThis time, we took away two too many. So we give two back. Five hundred twenty-two.\nWatch out! The two problems get fixed in different ways. When you add too much, take the extra away. When you take away too much, give the extra back.\nSo use the hundred, and then ask yourself, what did I do too much of?",'Use the hundred. Then fix it. You can do this!'],
 kw=['close to','extra'],
 gl=[('extra','More than you need.',1,[]),('close to','Almost the same as.',0,[])])
# ───────────── 3.02.07
WP=['Whole','Parts']
L['3.02.07']=dict(id='3.02.07',title='Sum and Difference',place='Augsburg, Germany · 1517',art=FUG,detail=fBOOK,std=SA+'<br>'+SW,
 eq='How does a bar model show you when to add and when to subtract?',eqpic=ways([('The whole is missing','Add the parts.'),('A part is missing','Subtract the part you know.')]),eqline='A <b>bar model</b> shows a whole and its parts.',
 objs=['Build a bar model with a whole and its parts.','Add to find the sum. Subtract to find a part.','Find the difference between two numbers.'],
 film='A Picture in the Book',arth='Draw it to see it',today='a bar model is a picture of a problem. It shows you what to do.',
 notes='Students build bar models from paper strips that are cut to size, so the parts really do fit the whole. Stress <b>put the ? where the missing number goes, then decide</b>. Watch for students who add just because they see two numbers.',
 ft='Facts to 20',facts=['9 + 6','8 + 5','7 + 5','6 + 8','13 - 7','15 - 8','14 - 6','11 - 4','9 + 7','12 - 5'],
 rk='Remember from Lesson 5',rh='Whole and parts',rok='Yes! You can add parts, or take one part away.',rb=f'<div class="sb-q">30 + 70 = {n(100,"3 tens and 7 tens.")}</div><div class="sb-q">100 \u2212 30 = {n(70,"Take one part away from the whole.")}</div>',
 vid='Read the Bar Model',
 scr=['Back to the bookkeeper and his big book. Every page helped him see where the money came from and where it went. A picture can help you see a problem, too. In math, we can use a picture called a bar model. It shows a whole and its parts. When you can see the problem, you know what to do.',
  'A box has two hundred forty blue beads and three hundred fifty red beads. The whole is missing. Build the bar model.',
  'The two parts together are just as long as the whole. So you add the parts. There are five hundred ninety beads.',
  'Welcome to the Lesson. Look for the question mark. Is the whole missing, or is a part missing? That tells you what to do.',
  'Two jobs. First, find a missing part. Then line up two bars to find the difference.',
  'Now you try. Use a sum to find two things. Then draw a bar model of your own.',
  'Last stop. Find out how many books are on a shelf. Then decide when to add and when to subtract.',
  'You built bar models and used them to choose. Whole missing? Add. Part missing? Subtract. Next time, we will use bars to compare.'],
 learn=card('Learn','Is the whole or a part missing?',ways([('Parts 240 and 350. Whole ?','Add: 240 + 350 = 590'),('Whole 150. Part 80. Part ?','Subtract: 150 \u2212 80 = 70')])+P('The <b>sum</b> is the whole. You get it when you add the parts.'))
  +card('Learn','The difference',P('The <b>difference</b> tells how much more one number is than another. Line up two bars. The space at the end of the shorter bar is the difference.')+ways([('Greater number','420'),('Smaller number','260'),('Difference','420 \u2212 260 = 160')]))
  +crew('Whole 150, one part 80. What is the other part?','I cut a strip for 150 and lay the 80 strip under it. Then I look at what is left.','I draw a long bar. I mark 80 and put a ? in the other part.','80 + ? = 150. I count up: 20 to get to 100, then 50. That is 70.','I check by adding the parts: 80 + 70 is 150.'),
 jobs=[
 ('Think: A Box of Beads','A box has <b>240 blue beads</b> and <b>350 red beads</b>. How many beads are in the box?','Paper strips cut to size. The strip with the ? stands for the number you do not know yet.',[
   step('Build the bar model','Lay the <b>?</b> strip in the Whole row. Lay the two bead strips in the Parts row. '+BARC,need='bar',cue=s1),
   step('Choose what to do',q=f'The {wd("whole","Which row has the ? strip?")} is missing, so I add the parts.'),
   step('Find the sum',q=f'240 + 350 = {n(590,"200 + 300 is 500. 40 + 50 is 90.")}')],
  bar('bar','r271',WP,[[240,'240',2],[590,'?',1],[350,'350',3]],[[1],[0,2]],['The whole is all of the beads. You do not know that number yet.','The parts are the blue beads and the red beads.']),['The whole is all of the beads together.','240 and 350 are the parts.','Add the hundreds, then the tens.'],'barpw','atlas','I push the two parts together. They are just as long as the whole.','<b>240 + 350 = 590.</b> There are 590 beads in the box.'),
 ('Your Turn: A Missing Part','The whole is <b>150</b>. One part is <b>80</b>. What is the other part?','Three paper strips. The ? strip stands for the missing part.',[
   step('Build the bar model','Lay each strip in the row where it belongs. '+BARC,need='bar',cue=s0),
   step('Choose what to do',q=f'A {wd("part","Which row has the ? strip?")} is missing, so I subtract the part I know.'),
   step('Find the missing part',q=f'150 \u2212 80 = {n(70,"Count up: 80 to 100 is 20. 100 to 150 is 50.")}')],
  bar('bar','r272',WP,[[80,'80',2],[70,'?',3],[150,'150',1]],[[2],[0,1]],['The whole is 150.','80 is one part. The ? is the other part.']),['Which number is the whole?','80 and ? go together to make 150.','From 80, count up to 150.'],'barpw','hazel','I put the ? in my drawing first. Then I know what I\u2019m looking for.','<b>150 \u2212 80 = 70</b>'),
 ('Another Missing Part','The whole is <b>92</b>. One part is <b>57</b>. What is the other part?','Three paper strips.',[
   step('Build the bar model','Lay each strip in the row where it belongs. '+BARC,need='bar',cue=s0),
   step('Find the missing part',q=f'92 \u2212 57 = {n(35,"Count up: 57 to 60 is 3. 60 to 92 is 32.")}'),
   step('Check by adding',q=f'57 + 35 = {n(92,"57 + 30 is 87. Then add 5.")}')],
  bar('bar','r273',WP,[[35,'?',3],[92,'92',1],[57,'57',2]],[[1],[0,2]],['The whole is 92.','57 is one part. The ? is the other part.']),['The longest strip is the whole.','A part is missing, so subtract.','3 and 32 more is 35.'],'barpw','cora','The two parts have to add up to the whole. That is how I check.','<b>92 \u2212 57 = 35</b>'),
 ('Find the Difference','How much more is <b>420</b> than <b>260</b>?','Two rows, one for each number. The strip with dashes is the difference.',[
   step('Build the bar model','Lay each number in its row. Then use the <b>?</b> strip to fill the space at the end of the shorter bar. '+BARC,need='bar',cue=s0),
   step('Find the difference',q=f'420 \u2212 260 = {n(160,"420 take away 200 is 220. Then take away 60.")}')],
  bar('bar','r274',['Greater','Smaller'],[[260,'260',2],[420,'420',1],[160,'?',0]],[[1],[0,2]],['420 is the greater number.','260 is the smaller number. The ? shows how much more you need to match 420.'],ok='Now both rows are the same length.'),['Which number is greater?','The ? strip goes after 260.','220 take away 20 is 200. Then take away 40.'],'barcmp','felix','I line up the left ends. The leftover part on the right is the difference.','<b>The difference is 160.</b>'),
 ('On Your Own: Sum and Difference','Two numbers have a sum of <b>570</b>. The greater number is <b>298</b>. Find the other number and the difference.','Three paper strips. The sum is the whole.',[
   step('Build the bar model','Lay each strip in the row where it belongs. '+BARC,need='bar',cue=s0),
   step('Find the other number',q=f'570 \u2212 298 = {n(272,"570 take away 300 is 270. You took away 2 too many.")}'),
   step('Find the difference',q=f'298 \u2212 272 = {n(26,"272 to 298. Count up: 8 to 280, then 18.")}')],
  bar('bar','r275',WP,[[298,'298',2],[570,'570',1],[272,'?',3]],[[1],[0,2]],['The sum is the whole.','298 is one part. The other number is the other part.']),['The word "sum" tells you the whole.','298 is close to 300.','For the difference, subtract the smaller number from the greater number.'],'barpw','atlas','I read the question twice. It asks for two different things.','The other number is <b>272</b>. The difference is <b>26</b>.'),
 ('On Your Own: Draw a Bar Model','The whole is <b>630</b>. One part is <b>410</b>. Draw a bar model. Then find the other part.','A blank piece of paper to draw on. You can draw in your math journal if you like that better.',[
   step('Draw the bar model','Draw a long bar for the whole. Draw a bar under it with two parts. Write <b>630</b>, <b>410</b> and <b>?</b> where they belong. Press <b>My drawing is done</b>.',need='draw',cue='.hd-pad canvas'),
   step('Find the other part',q=f'630 \u2212 410 = {n(220,"6 hundreds take away 4 hundreds. 3 tens take away 1 ten.")}'),
   step('Tell how you knew',**wr('w-draw','Draw a Bar Model','I knew to subtract because …','How did your drawing show you what to do?'))],
  paper('draw','d276',5,why='Your bar model needs a whole bar, two parts, and three labels.',ok='Now use your drawing to find the other part.'),['Start with one long bar. Write 630 above it.','Cut the bar into two parts. Which part should be longer?','A part is missing, so subtract.'],'barpw','hazel','My bars don\u2019t have to be perfect. The bigger number just needs to look bigger.','<b>630 \u2212 410 = 220</b>'),
 ('Books on Two Shelves','Two shelves hold <b>164 books</b> together. The tall shelf holds <b>97 books</b>. How many books are on the short shelf?','Three paper strips.',[
   step('Build the bar model','Lay each strip in the row where it belongs. '+BARC,need='bar',cue=s0),
   step('Answer the question',q=f'There are {n(67,"164 take away 100 is 64. You took away 3 too many.")} books on the short shelf.')],
  bar('bar','r277',WP,[[97,'97',2],[67,'?',3],[164,'164',1]],[[2],[0,1]],['"Together" tells you the whole.','The tall shelf is one part. The short shelf is the other part.']),['Which number is all of the books?','97 is close to 100.','64 and 3 more is 67.'],'barpw','felix','97 is almost 100, so I use the trick from last time.',''),
 ('Add or Subtract?','Look at what is missing in each problem. Would you add or subtract?','Six cards and two trays.',[
   step('Sort the problems','Drag each card into a tray. '+AS,need='sort',cue=cw),
   step('Tell how you decided',**wr('w-op','Add or Subtract?','I add when … is missing. I subtract when … is missing.','How does a bar model help you decide?',['the whole','a part']))],
  trays('sort','t278',['Add','Subtract'],['Parts 35 and 60. Whole ?','Whole 90. Part 25. Part ?','How much more is 80 than 50?','Parts 120 and 340. Whole ?','Whole 500. Part 150. Part ?','What is the sum of 45 and 30?'],[0,1,1,0,1,0],['The whole is missing.','A part is missing.','This asks for the difference.','The whole is missing.','A part is missing.','The sum is the whole.']),['Where would the ? go in a bar model?','If the whole is missing, put the parts together.','"How much more" asks for a difference.'],'barpw','cora','I picture the bar in my head and look for the ?.','')],
 check=['I can build a bar model.','I can tell if the whole or a part is missing.','I can find a sum and a difference.'],nexth='Word Problems, Part 1',nextp='Next time you will use two bars to compare numbers in a story.',
 lv=['Look for the question mark. It tells you what to do.',"Two numbers have a sum of four hundred thirty. One number is one hundred eighty. What is the other number?\nLet's build a bar model. The sum is the whole. So the long bar is four hundred thirty.\nNow the parts go under it. One part is one hundred eighty. We don't know the other part, so we write a question mark.\nLook at the bars. A part is missing. So we subtract the part we know.\nFour hundred thirty minus one hundred is three hundred thirty. Now take away eighty. Three hundred thirty minus thirty is three hundred. Minus fifty more is two hundred fifty.\nThe other number is two hundred fifty.\nCheck it. One hundred eighty plus two hundred fifty is four hundred thirty. Yes!\nWatch out! Don't add just because you see two numbers. Ask, is the whole missing, or is a part missing?",'Find the question mark, and you will know what to do. Your turn!'],
 kw=['bar model','whole','part'],
 gl=[('bar model','A picture that uses bars to show a whole and its parts.',1,['bar models']),('sum','The answer when you add. It is the whole.',0,[]),('difference','The answer when you subtract. It tells how much more one number is than another.',0,[])])
# ───────────── 3.02.08
L['3.02.08']=dict(id='3.02.08',title='Word Problems, Part 1',place='Venice · 1500',art=VEN,detail=vSHIP,std=SW+'<br>'+SA,
 eq='Does \u201cfewer\u201d always mean subtract?',eqpic=ways([('Ivy read 14 fewer than Max','Max has the longer bar.'),('Max read 14 fewer than Ivy','Ivy has the longer bar.')]),eqline='Do not trust one word. <b>Find out who has more.</b>',
 objs=['Build two bars to compare two amounts.','Decide who has more before you add or subtract.','Solve stories that say \u201cmore\u201d and \u201cfewer\u201d.'],
 film='Big Ships, Small Boats',arth='Who has more?',today='when you compare, line up two bars and see which one is longer.',
 notes='Students build comparison bars from paper strips. Before they compute, they decide whose bar is longer. Stress <b>who has more?</b> The words "more" and "fewer" do not tell you what to do. The bars do. Watch for students who subtract every time they see "fewer".',
 ft='Mixed Facts',facts=['8 + 6','14 - 5','7 + 9','15 - 9','6 + 6','13 - 4','9 + 4','16 - 7','5 + 8','12 - 8'],
 rk='Remember from Lesson 7',rh='The difference',rok='Yes! The difference tells how much more.',rb=f'<div class="sb-q">How much more is 90 than 60? {n(30,"90 take away 60.")}</div><div class="sb-q">12 more than 40 is {n(52,"40 and 12 more.")}.</div>',
 vid='Who Has More?',
 scr=['Look at the harbor in Venice. Some of the ships are big, with tall masts. Some of the boats are small, with a few people in them. You are comparing when you say one is bigger. Today you will compare numbers in stories. Watch out for the words more and fewer. They can be tricky!',
  'Ivy read thirty-two pages. She read fourteen fewer pages than Max. Who read more? Build the bars and find out.',
  'Max read more, so his bar is longer. You had to add to find his number, even though the story said fewer.',
  'Welcome to the Lesson. In every story, stop and ask, who has more? That person gets the longer bar. Then you can add or subtract.',
  'Two jobs. First, find how many more. Then answer two questions about one story.',
  'Now you try. Decide if you would add or subtract. Then write a story of your own.',
  'Last stop. Find out how many steps a tower has. Then help Dev with the word fewer.',
  'You compared numbers in stories. You did not let one word trick you. Next time, be a detective and look for extra facts.'],
 learn=card('Learn','Who has more?','<p style="margin:0">Ivy read 32 pages. She read 14 <b>fewer</b> pages than Max.</p>'+tr(['Who read more? <b>Max</b> did. His bar is longer.','Max read 32 and 14 more: 32 + 14 = <b>46</b> pages.']))
  +card('Learn','Same words, different story','<p style="margin:0">Ivy read 32 pages. <b>Max</b> read 14 fewer pages than Ivy.</p>'+tr(['Who read more? <b>Ivy</b> did. Her bar is longer.','Max read 14 less than 32: 32 \u2212 14 = <b>18</b> pages.'])+P('Both stories say "fewer." One adds and one subtracts.'))
  +crew('Four ways to check who has more','I act it out with strips and put the longer one on top.','I draw two bars and write the names first.','I say it the other way: if Ivy read 14 fewer, Max read 14 more.','I look at my answer. Does the right person have more?'),
 jobs=[
 ('Think: Pages Ivy and Max Read','Ivy read <b>32 pages</b>. She read <b>14 fewer</b> pages than Max. How many pages did Max read?','Two rows, one for each person. The strip with dashes shows how many fewer.',[
   step('Build the bars','Lay the strips in the rows. Fill the space at the end of the shorter bar with the <b>14 fewer</b> strip. '+BARC,need='bar',cue=s0),
   step('Say who read more',q=f'{wd("Max","Look for the longer bar with no dashes.")} read more pages.'),
   step('Find the answer',q=f'32 + 14 = {n(46,"30 + 10 is 40. 2 + 4 is 6.")}, so Max read {n(46,"It is the same number.")} pages.')],
  bar('bar','r281',['Max','Ivy'],[[32,'32',2],[46,'?',1],[14,'14 fewer',0]],[[1],[0,2]],['You do not know how many pages Max read.','Ivy read 32 pages. She needs 14 more to match Max.']),['Ivy read fewer, so Max read more.','The ? strip is for Max.','Max read 32 pages and 14 more.'],'barcmp','atlas','I ask, "Who has more?" before I do any math.','<b>Max read 46 pages.</b>'),
 ('Your Turn: Same Numbers, New Story','Ivy read <b>32 pages</b>. <b>Max</b> read <b>14 fewer</b> pages than Ivy. How many pages did Max read?','The same two rows. Read the story again. Who has fewer this time?',[
   step('Build the bars','Lay the strips in the rows. Fill the space at the end of the shorter bar. '+BARC,need='bar',cue=s0),
   step('Say who read more',q=f'{wd("Ivy","Look for the longer bar with no dashes.")} read more pages.'),
   step('Find the answer',q=f'32 \u2212 14 = {n(18,"32 take away 10 is 22. Then take away 4.")}, so Max read {n(18,"It is the same number.")} pages.')],
  bar('bar','r282',['Max','Ivy'],[[18,'?',1],[14,'14 fewer',0],[32,'32',2]],[[0,1],[2]],['Max read 14 fewer. His bar needs the strip with dashes at the end.','Ivy read 32 pages.']),['Max read fewer this time.','The dashes go in Max\u2019s row.','22 take away 4 is 18.'],'barcmp','hazel','Both stories say "fewer," but my bars look different.','<b>Max read 18 pages.</b>'),
 ('How Many More?','A store has <b>270 oranges</b> and <b>190 lemons</b>. How many <b>more</b> oranges than lemons does it have?','Two rows, one for each fruit.',[
   step('Build the bars','Lay the strips in the rows. Use the <b>? more</b> strip to fill the space. '+BARC,need='bar',cue=s0),
   step('Find the difference',q=f'270 \u2212 190 = {n(80,"Count up: 190 to 200 is 10. 200 to 270 is 70.")}, so there are {n(80,"It is the same number.")} more oranges.')],
  bar('bar','r283',['Oranges','Lemons'],[[190,'190',3],[80,'? more',0],[270,'270',2]],[[2],[0,1]],['The store has 270 oranges.','The store has 190 lemons. The ? shows how many more oranges there are.']),['Which fruit is there more of?','"How many more" asks for the difference.','10 and 70 more is 80.'],'barcmp','felix','190 is close to 270, so I count up.','<b>There are 80 more oranges.</b>'),
 ('Two Questions','A shop sold <b>96 red kites</b>. It sold <b>27 more</b> red kites than blue kites. How many blue kites did it sell? How many kites did it sell in all?','Two rows, one for each color.',[
   step('Build the bars','Lay the strips in the rows. '+BARC,need='bar',cue=s0),
   step('Find the blue kites',q=f'96 \u2212 27 = {n(69,"96 take away 20 is 76. Then take away 7.")} blue kites'),
   step('Find how many in all',q=f'96 + 69 = {n(165,"100 + 69 is 169. You added 4 too many.")} kites in all')],
  bar('bar','r284',['Red','Blue'],[[27,'27 more',0],[96,'96',2],[69,'?',3]],[[1],[0,2]],['The shop sold 96 red kites.','You do not know how many blue kites. Red has 27 more, so blue has a space at the end.']),['Did the shop sell more red kites or more blue kites?','Blue is the shorter bar, so subtract.','For "in all," add red and blue.'],'barcmp','cora','The story says "more," but I subtract to find blue. I check: 69 + 27 is 96.','<b>69 blue kites. 165 kites in all.</b>'),
 ('On Your Own: Add or Subtract?','Read each story. What would you do to find Jo\u2019s number?','Four story cards and two trays. In every story, Sam has 40 stickers.',[
   step('Sort the stories','Drag each card into a tray. '+AS,need='sort',cue=cw),
   step('Tell about one',**wr('w-four','Add or Subtract?','In the story … Jo has more, so …','Pick a story that surprised you. How did you decide?'))],
  trays('sort','t285',['Add','Subtract'],['Sam has 12 fewer than Jo.','Jo has 12 fewer than Sam.','Jo has 12 more than Sam.','Sam has 12 more than Jo.'],[0,1,0,1],['Sam has fewer, so Jo has more than 40.','Jo has fewer than 40.','Jo has more than 40.','Sam has more, so Jo has fewer than 40.']),['Who has more in each story, Sam or Jo?','If Jo has more, add.','If Jo has fewer, subtract.'],'barcmp','hazel','I turn it around. "Sam has 12 fewer than Jo" means "Jo has 12 more than Sam."',''),
 ('On Your Own: Write a Story','These bars show Ruby\u2019s shells and Theo\u2019s shells. Build them. Then write a story to match.','Ruby has 58 shells. That is 26 more than Theo.',[
   step('Build the bars','Lay the strips in the rows. '+BARC,need='bar',cue=s0),
   step('Find Theo\u2019s shells',q=f'58 \u2212 26 = {n(32,"58 take away 20 is 38. Then take away 6.")}'),
   step('Write your story',**wr('w-story','Write a Story','Ruby has … Theo has … How many …?','Write a story to match the bars. Use the word "fewer."',['Ruby and Theo','the number 26','a question']))],
  bar('bar','r286',['Ruby','Theo'],[[32,'?',3],[58,'58',2],[26,'26 more',0]],[[1],[0,2]],['Ruby has 58 shells.','Theo has fewer. The dashes show the 26 more that Ruby has.']),['Who has more shells?','Theo\u2019s bar is shorter.','You can say it like this: "Theo has 26 fewer shells than Ruby."'],'barcmp','atlas','I start my story with the number I know.','<b>Theo has 32 shells.</b>'),
 ('Steps to the Top','A hill path has <b>345 steps</b>. A tower has <b>128 more</b> steps than the hill path. How many steps does the tower have?','Two rows, one for the hill and one for the tower.',[
   step('Build the bars','Lay the strips in the rows. '+BARC,need='bar',cue=s0),
   step('Answer the question',q=f'The tower has {n(473,"345 + 100 is 445. Then add 28.")} steps.')],
  bar('bar','r287',['Tower','Hill'],[[345,'345',2],[128,'128 more',0],[473,'?',1]],[[2],[0,1]],['You do not know how many steps the tower has.','The hill path has 345 steps. The tower has 128 more.']),['Which one has more steps?','The tower has 345 steps and 128 more.','445 + 28 is 473.'],'barcmp','felix','345 + 128: I add 100, then 20, then 8.',''),
 ('Help Dev With \u201cFewer\u201d','Lily has <b>75 cards</b>. She has <b>18 fewer</b> cards than Kai. Dev says, "Fewer means subtract, so Kai has 75 \u2212 18. That is <b>57</b>." Is he right?','Two rows, one for each person.',[
   step('Build the bars','Lay the strips in the rows. '+BARC,need='bar',cue=s0),
   step('Find the right answer',q=f'75 + 18 = {n(93,"75 + 10 is 85. Then add 8.")}, so Kai has {n(93,"It is the same number.")} cards.'),
   step('Help Dev',**wr('w-dev','Help Dev With \u201cFewer\u201d','Dev, Kai has … than Lily, so …','Tell Dev why he should add.',['who has more','the word fewer']))],
  bar('bar','r288',['Kai','Lily'],[[18,'18 fewer',0],[75,'75',2],[93,'?',1]],[[2],[0,1]],['You do not know how many cards Kai has.','Lily has 75 cards. She has 18 fewer than Kai.']),['Who has more cards, Lily or Kai?','Lily has fewer, so Kai has more than 75.','85 + 8 is 93.'],'barcmp','cora','Dev\u2019s answer gives Kai fewer cards than Lily. That can\u2019t be right!','<b>Kai has 93 cards.</b>')],
 check=['I ask who has more before I add or subtract.','I can build two bars to compare.','I know that \u201cfewer\u201d does not always mean subtract.'],nexth='Word Problems, Part 2',nextp='Next time you will find facts you don\u2019t need and check if an answer makes sense.',
 lv=['The word fewer can play a trick on you. Do not let it!',"Listen to this story. Nina ran forty-three laps. She ran twenty-five fewer laps than Owen. How many laps did Owen run?\nStop and ask, who ran more? Nina ran fewer, so Owen ran more. Owen gets the longer bar.\nNina's bar is forty-three. The space at the end of her bar is twenty-five.\nOwen's bar is as long as both of those together. So we add. Forty-three plus twenty-five is sixty-eight. Owen ran sixty-eight laps.\nNow change the story. Nina ran forty-three laps. Owen ran twenty-five fewer laps than Nina. Who ran more this time? Nina did. So Owen's bar is shorter, and we subtract. Forty-three minus twenty-five is eighteen.\nWatch out! Both stories said fewer. One time we added, and one time we subtracted. The word did not tell us what to do. The bars did.",'Who has more? Ask that first, every time. Now you try!'],
 kw=['compare','more than','fewer than'],
 gl=[('fewer','Not as many.',1,[]),('compare','To see how two amounts are the same or different.',0,['comparing']),('difference','How much more one number is than another.',0,[])])
# ───────────── 3.02.09
L['3.02.09']=dict(id='3.02.09',title='Word Problems, Part 2',place='London · 1532',art=GIS,detail=gSHELF,std=SW+'<br>'+SA,
 eq='Which facts do you need to solve a problem?',eqpic=ways([('You need','the facts that help answer the question'),('You don\u2019t need','the facts about something else')]),eqline='Read the <b>question</b> first. Then look for the facts that help.',
 objs=['Find the facts you need and leave out the extra ones.','Use a bar model to solve the problem.','Check if an answer makes sense in the story.'],
 film='Look for Clues',arth='Be a detective',today='some facts help you answer the question. Some facts are extra.',
 notes='Students sort the facts from a story into "I need it" and "Extra," and then build a bar model. They also check answers against the story. Stress <b>read the question first</b>, and <b>does my answer make sense?</b> Watch for students who use every number they see.',
 ft='Find the Missing Number',facts=MIS,
 rk='Remember from Lesson 8',rh='Who has more?',rok='Yes! Always ask who has more.',rb=f'<div class="sb-q">Amy has 20 pens. She has 5 fewer than Raj. {wd("Raj","Amy has fewer.")} has more pens.</div><div class="sb-q">Raj has {n(25,"20 and 5 more.")} pens.</div>',
 vid='Find the Facts You Need',
 scr=['Look at all the things in this merchant\'s office! There are letters, books, scales, and even a ball of string. If you were a detective, which things would help you find out what he does for work? The flowers might not help much. Word problems can be like that. Some facts help, and some are extra.',
  'Read the bakery story. The question asks how many rolls are left. Which facts do you need? Which fact is extra?',
  'The time the bakery opens does not help you count rolls. It is extra. Sixty-four minus thirty-eight is twenty-six.',
  'Welcome to the Lesson. Read the question first. Then go back and find the facts that help. Leave out the extra ones.',
  'Two jobs. First, check if an answer makes sense. Then find the extra fact in a story about a fair.',
  'Now you try. Decide which answers make sense. Then solve a story about trees.',
  'Last stop. Find out how many people swam. Then help Bea fix her mistake.',
  'You were a good detective. You found the facts you needed, and you checked if answers made sense. Next time, one problem will have two steps.'],
 learn=card('Learn','Read the question first','<p style="margin:0">A train has 8 cars. It carries 340 people. 165 people get off. <b>How many people are still on the train?</b></p>'+tr(['The question is about people on the train.','You need <b>340 people</b> and <b>165 get off</b>.','<b>8 cars</b> is extra.']))
  +card('Learn','Does it make sense?',P('After you solve, read the story again with your answer in it. Ask, <b>"Can that be true?"</b>')+ways([('Ella has 52 beads. Rosa has 19 more.','Rosa must have more than 52.'),('340 people. 165 get off.','There must be fewer than 340 left.')]))
  +crew('Four ways to check an answer','I act out the story to see if the number should get bigger or smaller.','I look at my bar model again.','I use easy numbers. 340 is about 350, and 165 is about 150. So about 200 are left.','I do the opposite. If I subtracted, I add to check.'),
 jobs=[
 ('Think: Rolls at the Bakery','A baker made <b>64 rolls</b>. The bakery opens at <b>7 o\u2019clock</b>. She sold <b>38 rolls</b>. How many rolls are left?','Three fact cards from the story and two trays.',[
   step('Sort the facts','Drag each fact into a tray. Think about the question: How many rolls are left? '+AS,need='sort',cue=cw),
   step('Solve the problem',q=f'64 \u2212 38 = {n(26,"Count up: 38 to 40 is 2. 40 to 64 is 24.")}, so {n(26,"It is the same number.")} rolls are left.')],
  trays('sort','t291',['I need it','Extra'],['She made 64 rolls.','The bakery opens at 7.','She sold 38 rolls.'],[0,1,0],['You need to know how many rolls there were.','Does the time tell you how many rolls are left?','You need to know how many rolls were sold.']),['Read the question again. What is it asking about?','The question is about rolls.','2 and 24 more is 26.'],'barpw','atlas','I cross out the fact that doesn\u2019t help.','<b>26 rolls are left.</b> The time was extra.'),
 ('Your Turn: People on the Train','A train has <b>8 cars</b>. It carries <b>340 people</b>. <b>165 people</b> get off. How many people are still on the train?','Fact cards and two trays. After that, you will build a bar model.',[
   step('Sort the facts','Drag each fact into a tray. '+AS,need='sort',cue=cw),
   step('Build the bar model','Use only the facts you need. Lay each strip in the row where it belongs. One strip is extra. '+BARC,need='bar',cue=s1),
   step('Answer the question',q=f'340 \u2212 165 = {n(175,"340 take away 100 is 240. Then take away 65.")}, so {n(175,"It is the same number.")} people are still on the train.')],
  trays('sort','t292',['I need it','Extra'],['165 people get off.','The train has 8 cars.','The train carries 340 people.'],[0,1,0],['This tells how many people left.','Does the number of cars tell you how many people are still there?','This tells how many people there were.'])+bar('bar','r292',WP,[[8,'8',1],[165,'165',2],[340,'340',1],[175,'?',3]],[[2],[1,3]],['The whole is all of the people.','165 people got off. The ? is the people still on the train.']),['The question asks about people.','340 is the whole.','240 take away 40 is 200. Then take away 25.'],'barpw','hazel','I don\u2019t put the 8 in my bar model. It isn\u2019t people.','<b>175 people are still on the train.</b>'),
 ('Does It Make Sense?','<b>Ella has 52 beads. Rosa has 19 more beads than Ella.</b> A student wrote, "52 \u2212 19 = 33. Rosa has 33 beads." Can that be true?','Two rows, one for each person.',[
   step('Build the bars','Lay the strips in the rows. '+BARC,need='bar',cue=s0),
   step('Find the right answer',q=f'52 + 19 = {n(71,"52 + 20 is 72. You added 1 too many.")}, so Rosa has {n(71,"It is the same number.")} beads.'),
   step('Tell how you knew',**wr('w-ella','Does It Make Sense?','33 can\u2019t be right because …','How can you tell that 33 is wrong, even before you do the math?',['who has more','the number 52']))],
  bar('bar','r293',['Rosa','Ella'],[[19,'19 more',0],[71,'?',1],[52,'52',2]],[[1],[0,2]],['You do not know how many beads Rosa has.','Ella has 52 beads. Rosa has 19 more.']),['Who has more beads?','Rosa must have more than 52.','33 is less than 52.'],'barcmp','cora','I put the answer back in the story: "Ella has 52, and Rosa has 33." That isn\u2019t 19 more!','<b>Rosa has 71 beads.</b>'),
 ('Two Days at the Fair','A ticket to the fair costs <b>$4</b>. <b>236 people</b> came on Saturday. <b>97 people</b> came on Sunday. How many people came on both days?','Fact cards and two trays. After that, you will build a bar model.',[
   step('Sort the facts','Drag each fact into a tray. '+AS,need='sort',cue=cw),
   step('Build the bar model','Lay each strip in the row where it belongs. '+BARC,need='bar',cue=s0),
   step('Answer the question',q=f'236 + 97 = {n(333,"236 + 100 is 336. You added 3 too many.")}, so {n(333,"It is the same number.")} people came.')],
  trays('sort','t294',['I need it','Extra'],['97 people on Sunday','$4 for a ticket','236 people on Saturday'],[0,1,0],['The question asks about both days.','The question asks about people, not money.','The question asks about both days.'])+bar('bar','r294',WP,[[97,'97',3],[333,'?',1],[236,'236',2]],[[1],[0,2]],['You do not know how many people came in all.','The parts are Saturday and Sunday.']),['The question asks how many people.','The whole is missing, so add.','97 is close to 100.'],'barpw','felix','97 is almost 100. I add 100 and take 3 away.','<b>333 people came to the fair.</b>'),
 ('On Your Own: Can That Be True?','Read each story and answer. You don\u2019t have to do all the math. Just ask if the answer makes sense.','Five cards and two trays.',[
   step('Sort the answers','Drag each card into a tray. '+AS,need='sort',cue=cw),
   step('Tell about one',**wr('w-sense','Can That Be True?','… doesn\u2019t make sense because …','Pick one answer that doesn\u2019t make sense. How do you know?'))],
  trays('sort','t295',['Makes sense','Can\u2019t be true'],['Had 80 grapes. Ate 25. Now has 105.','Had 30 stamps. Got 12 more. Now has 42.','Lee is 50 inches tall. Pam is 4 inches taller. Pam is 46 inches.','Had 90 cents. Spent 40. Now has 50 cents.','60 birds. 15 flew away. 75 birds are left.'],[1,0,1,0,1],['If you eat some, do you have more or fewer?','30 and 12 more is 42.','Pam is taller. Can her number be smaller?','90 take away 40 is 50.','If some fly away, are there more birds or fewer birds?']),['Should the number get bigger or smaller?','If something is taken away, there should be less.','If Pam is taller, her number is greater.'],'nlw','hazel','I tell the story to myself and picture it.',''),
 ('On Your Own: Trees in the Park','A park has <b>510 trees</b>. <b>285</b> of them are pines. The rest are oaks. <b>14 workers</b> take care of the park. How many oak trees are there?','Paper strips. One strip is extra.',[
   step('Build the bar model','Use only the facts you need. '+BARC,need='bar',cue=s1),
   step('Answer the question',q=f'510 \u2212 285 = {n(225,"Count up: 285 to 300 is 15. 300 to 510 is 210.")}, so there are {n(225,"It is the same number.")} oak trees.'),
   step('Name the extra fact',q=f'The extra fact is about the {wd("workers|worker","It is not about trees.")}.')],
  bar('bar','r296',WP,[[14,'14',1],[285,'285',2],[225,'?',3],[510,'510',1]],[[3],[1,2]],['The whole is all of the trees.','The parts are the pines and the oaks.']),['What is the question about?','510 is all of the trees.','15 and 210 more is 225.'],'barpw','atlas','I underline the question first. Then I look for facts about trees.','<b>There are 225 oak trees.</b>'),
 ('At the Pool','A pool is open for <b>9 weeks</b>. One day, <b>268 kids</b> and <b>145 adults</b> swam there. How many people swam that day?','Paper strips. One strip is extra.',[
   step('Build the bar model','Use only the facts you need. '+BARC,need='bar',cue=s1),
   step('Answer the question',q=f'{n(413,"268 + 100 is 368. Then add 45.")} people swam that day.')],
  bar('bar','r297',WP,[[9,'9',1],[145,'145',3],[268,'268',2],[413,'?',1]],[[3],[1,2]],['You do not know how many people swam in all.','The parts are the kids and the adults.']),['Which fact is not about people?','The whole is missing, so add.','368 + 45: 368 and 40 is 408. Then add 5.'],'barpw','felix','9 weeks has nothing to do with one day.',''),
 ('Bea\u2019s Mistake','Noah has <b>72 marbles</b>. Eli has <b>34 fewer</b> marbles than Noah. Bea wrote, "72 + 34 = 106. Eli has <b>106</b> marbles." Is she right?','Two rows, one for each person.',[
   step('Build the bars','Lay the strips in the rows. '+BARC,need='bar',cue=s0),
   step('Find the right answer',q=f'72 \u2212 34 = {n(38,"72 take away 30 is 42. Then take away 4.")}, so Eli has {n(38,"It is the same number.")} marbles.'),
   step('Help Bea',**wr('w-bea','Bea\u2019s Mistake','Bea, 106 can\u2019t be right because …','Tell Bea how she could have caught her mistake.',['who has fewer','does it make sense?']))],
  bar('bar','r298',['Noah','Eli'],[[34,'34 fewer',0],[72,'72',2],[38,'?',3]],[[1],[0,2]],['Noah has 72 marbles.','You do not know how many Eli has. He has 34 fewer than Noah.']),['Who has fewer marbles?','Eli must have less than 72.','42 take away 4 is 38.'],'barcmp','cora','Eli has fewer than Noah. So his number has to be less than 72.','<b>Eli has 38 marbles.</b>')],
 check=['I read the question first.','I can find the extra fact.','I check if my answer makes sense.'],nexth='2-Step Word Problems',nextp='Next time you will solve problems that have a hidden question inside.',
 lv=['Some facts are extra. Can you spot the one we do not need?',"Here is a story. A school has six hundred fifty pencils. It gives out three hundred eighty pencils. The school has eighteen classrooms. How many pencils are left?\nRead the question first. How many pencils are left? So we need facts about pencils.\nSix hundred fifty pencils. We need that. Three hundred eighty given out. We need that, too. Eighteen classrooms? That does not tell us about pencils. It is extra.\nNow build the bar model. The whole is six hundred fifty. One part is three hundred eighty. The other part is missing, so subtract.\nSix hundred fifty minus three hundred is three hundred fifty. Take away eighty more. That is two hundred seventy.\nNow check. Does it make sense? The school gave some pencils away, so it should have less than six hundred fifty. Two hundred seventy is less. Yes!\nWatch out! You do not have to use every number you see.",'Read the question first, and check your answer last. Go, detective!'],
 kw=['extra','makes sense'],
 gl=[('extra','More than you need.',0,[]),('fact','Something that is true in the story.',1,['facts']),('makes sense','Could be true in the story.',1,['make sense'])])
# ───────────── 3.02.10
L['3.02.10']=dict(id='3.02.10',title='2-Step Word Problems',place='Augsburg, Germany · 1517',art=FUG,detail=fDRAW,std=SW+'<br>'+SA,
 eq='How do you find the hidden question in a problem?',eqpic=ways([('Step 1','Answer the hidden question.'),('Step 2','Use that answer to finish.')]),eqline='Ask: <b>What do I need to find first?</b>',
 objs=['Find the hidden question in a story.','Solve step 1, then use it in step 2.','Check that you answered the real question.'],
 film='One Drawer, Then the Next',arth='First this, then that',today='some problems have two steps. The first answer helps you find the second.',
 notes='Students build a bar model for the whole story and find the hidden question. Then they solve two steps in order. Stress <b>what do I need to know first?</b> Watch for students who stop after step 1 and turn in the middle number as the answer.',
 ft='Unit 2 Fact Check',facts=['9 + 6','14 - 8','7 + 8','13 - 5','6 + 9','16 - 7','8 + 8','12 - 4','5 + 7','15 - 6','9 + 4','11 - 3','8 + 5','14 - 9','6 + 6','17 - 8','7 + 6','10 - 4','9 + 8','13 - 6'],
 rk='Remember from Lesson 8',rh='One step',rok='Yes! Today you will do one more step after this.',rb=f'<div class="sb-q">Kim has 45 stamps. Joe has 20 more than Kim. Joe has {n(65,"45 and 20 more.")} stamps.</div>',
 vid='What Do I Need First?',
 scr=['Here is our bookkeeper one more time. To answer a big question, he might need to open one drawer first, and then another. Some math problems work the same way. You can\'t answer the question right away. There is a hidden question you need to answer first. Today you will learn how to find it.',
  'A garden has two hundred sixty red tulips. It has one hundred twenty more yellow tulips than red ones. How many tulips is that in all?',
  'You had to find the yellow tulips first. That was the hidden question. Then you could add red and yellow together.',
  'Welcome to the Lesson. When you read a two-step problem, ask, what do I need to find first? Answer that. Then use it to finish.',
  'Two jobs. First, find how many puzzle pieces are left. Then find how many shells two friends have together.',
  'Now you try. Find out which stories have one step and which have two. Then use jumps for a story about coins.',
  'Last stop. Find the empty seats in a theater. Then help Finn, who stopped too soon.',
  'You finished Chapter Two! You can add and subtract in your head, build bar models, and solve problems with two steps. The Summative is next.'],
 learn=card('Learn','Find the hidden question','<p style="margin:0">Pia had 180 stickers. She gave 46 to Ty and 38 to Jan. <b>How many does she have left?</b></p>'+tr(['Hidden question: How many did she give away? 46 + 38 = <b>84</b>','Real question: How many are left? 180 \u2212 84 = <b>96</b>']))
  +card('Learn','Don\u2019t stop too soon',P('After step 1, read the question again. Did you answer it? If not, you have one more step.')+ways([('84','how many she gave away'),('96','how many are left')]))
  +crew('Four ways to find the hidden question','I act out the story and see what happens first.','I draw a bar model. The missing part shows me what to find first.','I ask, "What number do I wish I knew?"','At the end, I read the question again to see if I answered it.'),
 jobs=[
 ('Think: Tulips in Two Colors','A garden has <b>260 red tulips</b>. It has <b>120 more</b> yellow tulips than red tulips. How many tulips are there <b>in all</b>?','Two rows, one for each color. The yellow row needs two strips.',[
   step('Build the bars','Lay one <b>260</b> strip in each row. Then lay the <b>120 more</b> strip where it belongs. '+BARC,need='bar',cue=s0),
   step('Step 1: Find the yellow tulips',q=f'260 + 120 = {n(380,"200 + 100 is 300. 60 + 20 is 80.")} yellow tulips'),
   step('Step 2: Find how many in all',q=f'260 + 380 = {n(640,"200 + 300 is 500. 60 + 80 is 140.")} tulips in all')],
  bar('bar','r2101',['Red','Yellow'],[[260,'260',2],[120,'120 more',3],[260,'260',2]],[[0],[1,2]],['There are 260 red tulips.','There are as many yellow tulips as red ones, and then 120 more.']),['Do you know how many yellow tulips there are?','Yellow is 260 and 120 more.','Now add red and yellow together.'],'barcmp','atlas','I can\u2019t add them all until I know how many are yellow.','<b>There are 640 tulips in all.</b>'),
 ('Your Turn: Pia\u2019s Stickers','Pia had <b>180 stickers</b>. She gave <b>46</b> to Ty and <b>38</b> to Jan. How many stickers does she have left?','Paper strips. The whole is all of the stickers Pia had.',[
   step('Build the bar model','Lay the whole. Then lay three parts under it. '+BARC,need='bar',cue=s0),
   step('Step 1: How many did she give away?',q=f'46 + 38 = {n(84,"40 + 30 is 70. 6 + 8 is 14.")}'),
   step('Step 2: How many are left?',q=f'180 \u2212 84 = {n(96,"180 take away 80 is 100. Then take away 4.")}')],
  bar('bar','r2102',WP,[[46,'46',2],[180,'180',1],[96,'?',1],[38,'38',3]],[[1],[0,2,3]],['The whole is all the stickers Pia had.','The parts are Ty\u2019s stickers, Jan\u2019s stickers and the ones that are left.']),['What do you need to know first?','Put together the stickers she gave away.','100 take away 4 is 96.'],'barpw','hazel','My bar has three parts: Ty, Jan and what is left.','<b>Pia has 96 stickers left.</b>'),
 ('The 500-Piece Puzzle','A puzzle has <b>500 pieces</b>. Cal put in <b>230 pieces</b> on Friday and <b>175 pieces</b> on Saturday. How many pieces are left?','Paper strips. The whole is the puzzle.',[
   step('Build the bar model','Lay each strip in the row where it belongs. '+BARC,need='bar',cue=s0),
   step('Step 1: How many are in place?',q=f'230 + 175 = {n(405,"230 + 100 is 330. Then add 75.")}'),
   step('Step 2: How many are left?',q=f'500 \u2212 405 = {n(95,"Count up from 405 to 500.")}')],
  bar('bar','r2103',WP,[[175,'175',3],[95,'?',1],[500,'500',1],[230,'230',2]],[[2],[0,1,3]],['The whole is the puzzle.','The parts are Friday, Saturday and the pieces that are left.']),['What do you need to know first?','330 + 70 is 400. Then add 5.','405 to 410 is 5. 410 to 500 is 90.'],'barpw','felix','For step 2, I count up. 405 is close to 500.','<b>95 pieces are left.</b>'),
 ('Shells Together','Ana found <b>54 shells</b>. Leo found <b>17 fewer</b> shells than Ana. How many shells do they have <b>together</b>?','Two rows, one for each person.',[
   step('Build the bars','Lay the strips in the rows. '+BARC,need='bar',cue=s0),
   step('Step 1: Find Leo\u2019s shells',q=f'54 \u2212 17 = {n(37,"54 take away 10 is 44. Then take away 7.")}'),
   step('Step 2: Find how many together',q=f'54 + 37 = {n(91,"50 + 30 is 80. 4 + 7 is 11.")}')],
  bar('bar','r2104',['Ana','Leo'],[[17,'17 fewer',0],[37,'?',3],[54,'54',2]],[[2],[0,1]],['Ana found 54 shells.','You do not know how many Leo found. He found 17 fewer than Ana.']),['Who found fewer shells?','Find Leo\u2019s number first.','"Together" means add Ana\u2019s and Leo\u2019s.'],'barcmp','cora','I don\u2019t stop at 37. That is only Leo\u2019s number.','<b>They have 91 shells together.</b>'),
 ('On Your Own: One Step or Two?','In every story, Bo has <b>30 books</b>. How many steps does it take to answer each question?','Four cards and two trays.',[
   step('Sort the questions','Drag each card into a tray. '+AS,need='sort',cue=cw),
   step('Name a hidden question',**wr('w-hide','One Step or Two?','First, I need to find …','Pick a story with two steps. What is the hidden question?'))],
  trays('sort','t2105',['One step','Two steps'],['Gus has 10 more than Bo. How many do they have together?','Gus has 10 more than Bo. How many does Gus have?','Bo gives away 8. How many does Bo have left?','Bo gives 8 to Gus and 5 to Kit. How many does Bo have left?'],[1,0,0,1],['You need Gus\u2019s number before you can add.','30 and 10 more. You are done.','30 take away 8. You are done.','You need to know how many he gave away in all, or take away two times.']),['Can you answer the question right away?','If you need another number first, it has two steps.','"Together" needs both numbers. Do you know both?'],'barcmp','atlas','I count how many times I have to add or subtract.',''),
 ('On Your Own: Coins in a Jar','Mei had <b>150 coins</b> in a jar. She put in <b>45 more</b>. Then she took out <b>60</b>. How many coins are in the jar now?','A number line that starts at 150. Green strips go forward. Orange strips go back.',[
   step('Lay the jumps','Lay a jump for what she put in. Then lay a jump for what she took out. '+JMP,need='jump',cue=s1),
   step('Write both steps',q=f'150 + 45 = {n(195,"150 + 40 is 190. Then add 5.")}. Then 195 \u2212 60 = {n(135,"195 take away 60. The ones stay the same.")}.')],
  jump('jump','j2106',100,200,5,[100,120,140,160,180,200],150,[-60,45,-45,60],total=-15,must=[195],max=2,why='Mei put in 45, and then took out 60.'),['Put in means add. Took out means subtract.','First jump forward 45.','195 take away 60 is 135.'],'nlw','hazel','I do the steps in the same order as the story.','<b>There are 135 coins in the jar.</b>'),
 ('Empty Seats','A theater has <b>430 seats</b>. <b>180 adults</b> and <b>165 kids</b> are sitting down. How many seats are empty?','Paper strips.',[
   step('Build the bar model','Lay each strip in the row where it belongs. '+BARC,need='bar',cue=s0),
   step('Step 1: Answer the hidden question',q=f'{n(345,"180 + 100 is 280. Then add 65.")} seats are full.'),
   step('Step 2: Answer the real question',q=f'{n(85,"Count up from 345 to 430.")} seats are empty.')],
  bar('bar','r2107',WP,[[165,'165',3],[430,'430',1],[180,'180',2],[85,'?',1]],[[1],[0,2,3]],['The whole is all of the seats.','The parts are adults, kids and empty seats.']),['What do you need to know first?','How many seats are full?','345 to 400 is 55. 400 to 430 is 30.'],'barpw','felix','I label each step so I know what the number means.',''),
 ('Finn Stopped Too Soon','A shop has <b>240 roses</b>. It has <b>90 more</b> daisies than roses. How many flowers does it have <b>in all</b>? Finn wrote, "240 + 90 = 330. The answer is <b>330</b>." Is he right?','Two rows, one for each flower.',[
   step('Build the bars','Lay one <b>240</b> strip in each row. Then lay the <b>90 more</b> strip where it belongs. '+BARC,need='bar',cue=s0),
   step('Find what 330 means',q=f'330 is the number of {wd("daisies|daisy","240 and 90 more. Which flower is that?")}.'),
   step('Finish the problem',q=f'240 + 330 = {n(570,"200 + 300 is 500. 40 + 30 is 70.")} flowers in all'),
   step('Help Finn',**wr('w-finn','Finn Stopped Too Soon','Finn, 330 is only … You still need to …','Tell Finn what he forgot to do.',['what 330 means','the second step']))],
  bar('bar','r2108',['Roses','Daisies'],[[240,'240',2],[240,'240',2],[90,'90 more',3]],[[0],[1,2]],['The shop has 240 roses.','There are as many daisies as roses, and then 90 more.']),['What did Finn find? Look at the bars.','330 is only one kind of flower.','Add the roses and the daisies.'],'barcmp','cora','I read the question one more time: "in all." That means both kinds.','<b>There are 570 flowers in all.</b>')],
 check=['I can find the hidden question.','I solve step 1 and use it in step 2.','I read the question again to see if I answered it.'],nexth='Chapter 2 Summative, then Chapter 3',nextp='You will show everything you learned about adding and subtracting. Then you will add and subtract even bigger numbers.',
 lv=['Some problems hide a question inside. Let us find it.',"Here is a story. A library lent out one hundred ninety books in the morning. It lent out seventy fewer books in the afternoon. How many books did it lend out that day?\nCan we answer right away? No. We don't know how many books went out in the afternoon. That is the hidden question.\nStep one. Find the afternoon books. One hundred ninety minus seventy is one hundred twenty.\nAre we done? Read the question again. How many books that day? We need the morning and the afternoon together.\nStep two. Add them. One hundred ninety plus one hundred twenty. One hundred ninety plus one hundred is two hundred ninety. Twenty more is three hundred ten.\nThe library lent out three hundred ten books that day.\nWatch out! One hundred twenty was not the answer. It was just the first step. So always go back and read the question one more time.",'What do you need first? Find that, and keep going. You can do it!'],
 kw=['hidden question','step'],
 gl=[('hidden question','A question you need to answer first, even though the problem does not ask it.',1,['hidden questions']),('in all','Everything added together.',1,[]),('fewer','Not as many.',0,[])])
L['3.02.09']['both']=(); 
SLUG={'3.02.01':'mental-addition-part-1','3.02.02':'mental-addition-part-2','3.02.03':'mental-subtraction-part-1','3.02.04':'mental-subtraction-part-2','3.02.05':'making-100-and-1000','3.02.06':'numbers-close-to-hundreds','3.02.07':'sum-and-difference','3.02.08':'word-problems-part-1','3.02.09':'word-problems-part-2','3.02.10':'two-step-word-problems'}
if __name__=='__main__':
    import re
    ch1kit.CH.update(U2)
    for u,d in L.items():
        open('src/lesson-%s.html'%u.replace('.','-'),'w').write(page(d))
        o=sum(map(len,d['scr'])); lv=len(d['lv'][0])+len(d['lv'][1].replace('\n',' '))+len(d['lv'][2]); kw=len('. '.join(k.capitalize() for k in d['kw'])+'.')
        print(u,'opti',o,'learn',lv,'kw',kw,'total',o+lv+kw)
    b=open('build.py').read()
    if "'barpw'" not in b: b=b.replace("TOOLS = {","""TOOLS = {
 'bond': ('bond', {"parts": 2, "w": "?", "p": ["", ""]}, 'Number Bond', 'Open the Number Bond. Type a whole at the top and two parts under it.'),
 'barpw': ('bar', {"bars": [{"n": "", "t": "?", "tp": "above", "p": [{"v": "", "l": "?", "c": 1}, {"v": "", "l": "?", "c": 2}]}]}, 'Bar Model', 'Open the Bar Model. Tap a piece to type a number or a ?.'),
 'barcmp': ('bar', {"bars": [{"n": "", "t": "", "tp": "above", "p": [{"v": "", "l": "?", "c": 1}]}, {"n": "", "t": "", "tp": "below", "p": [{"v": "", "l": "", "c": 2}, {"v": "", "l": "?", "c": 0, "k": 0.6}]}], "cmp": {"on": 1, "a": 0, "b": 1, "l": "?"}}, 'Bar Model', 'Open the Bar Model with two bars to compare. Tap a piece to type.'),""",1)
    b=re.sub(r"(?m)^ '3\.02\.\d\d':.*\n","",b); rows=''
    for u,d in L.items():
        g=[dict(t=a,d=x,**({'key':True} if k else {}),**({'alt':al} if al else {})) for a,x,k,al in d['gl']]
        rows+=" '%s': dict(page='math-lesson-%s-%s.html', title=%r, video='g3math-02-%s-learn', music='francesco-ricercar-41.mp3', hands=True, audioReady=False, glossary=%r),\n"%(u,u.replace('.','-'),SLUG[u],d['title'],u[-2:],g)
    b=b.replace("\nL = {\n","\nL = {\n"+rows,1); open('build.py','w').write(b)
