import ch1kit
from ch1kit import *
from ch1a import CHK,TBL,LN,tr,cw
from ch2a import SA,SW,JMP,BARC,s0,s1,s2,SOR
from ch2b import wr,WP
MUSQ='Tielman Susato, Pavane "Mille Regretz," from his book of dances (Antwerp, 1551). Played by David Hernández Romero. CC BY 3.0, via Wikimedia Commons.'
U3=dict(n=3,unit=3,title='The Great Tower',icon='🏗️',music='susato-mille-regretz.mp3',cap="A quiet piece printed in Antwerp in 1551. Bruegel lived in the same city. Press play if you'd like to rest and listen.",mus=MUSQ,
 css='<style>body.sb .sb-prog,body.sb .sb-tab[aria-selected="true"],body.sb .sb-pstep[aria-current="step"] .num{background:#7A3420}body.sb .sb-pstep[aria-current="step"]{border-color:#7A3420}body.sb .sb-chap{color:#7A3420}</style>\n')
BCR='Pieter Bruegel the Elder, The Tower of Babel (1563). Kunsthistorisches Museum, Vienna. Public domain, via Wikimedia Commons.'
LCR='Pieter Bruegel the Elder, The Tower of Babel (after 1563). Museum Boijmans Van Beuningen, Rotterdam. Public domain, via Wikimedia Commons.'
BIG=('sb-tower-1563.jpg','A painting of a giant round tower that is not finished yet. It is so tall that a cloud passes in front of it. Tiny workers, a city and ships are all around it.','A giant tower, painted by Pieter Bruegel in 1563.',BCR)
LIT=('sb-tower-little.jpg','A painting of a huge round tower with row after row of arches and windows. Clouds float beside the top.','Bruegel painted the tower again. This one is almost finished.',LCR)
dMAS=('sb-tower-masons.jpg','A close-up of big blocks of stone. A hammer and chisels sit on one block. A worker carries another block on his back.','Can you find the hammer and chisels on the big stone? Look for a worker with a block on his back, too. The blocks will be stacked in neat rows.',BCR)
dCRA=('sb-tower-crane.jpg','A close-up of a big wooden crane on the side of the tower. People walk inside its wheel.','Look inside the big wheel. People are walking in it! That is how they made the crane lift heavy stones.',BCR)
dRAM=('sb-tower-ramps.jpg','A close-up of the bottom of the tower. A road goes around and around it, one level above another.','The road goes up level by level. You have to pass one level to get to the next.',LCR)
dWIN=('sb-tower-windows.jpg','A close-up of the side of the tower, with rows and rows of arched windows.','About how many windows do you see? You don\u2019t have to count every one to have a good idea.',LCR)
dCIT=('sb-tower-city.jpg','A close-up of a city beside the tower, with hundreds of tiny houses.','A whole city of tiny houses! Are there about 100? About 1,000?',BCR)
dHAR=('sb-tower-harbor.jpg','A close-up of the harbor beside the tower. Ships bring red bricks, and people unload them.','Ships bring bricks to the tower. First they are unloaded. Then they are carried up. That is two steps.',BCR)
R1='<b>MA.3.NSO.1.4</b> Round whole numbers from 0 to 1,000 to the nearest 10 or 100.'
WK='Press <b>Check my work</b>.'; c0='[data-c="s0"]'
def col(flag,name,a,op,b,**x): return T('column',flag,name=name,a=a,b=b,op=op,**x)
def stk(a,op,b,m,cut=()):
    r=a+b if op=='+' else a-b; f=lambda v:[('' if v<10**e and e else str(v//10**e%10)) for e in (3,2,1,0)]
    h='<div class="hc" role="img" aria-label="%s %s %s = %s, written in columns">'%(f'{a:,}','plus' if op=='+' else 'minus',f'{b:,}',f'{r:,}')+'<span></span>'+''.join(f'<b style="background:{c};color:{k}">{n_}</b>' for n_,c,k in COL)
    h+='<span></span>'+''.join(f'<span class="hc-mk">{x}</span>' for x in m)
    h+='<span class="hc-o"></span>'+''.join(f'<span class="hc-d{" cut" if i in cut else ""}">{x}</span>' for i,x in enumerate(f(a)))
    h+='<span class="hc-o">%s</span>'%('+' if op=='+' else '−')+''.join(f'<span class="hc-d">{x}</span>' for x in f(b))
    return h+'<span class="hc-o r"></span>'+''.join(f'<span class="hc-d r" style="border-top:3px solid #0E1C42">{x}</span>' for x in f(r))+'</div>'
L={}
# ───────────── 3.03.01
L['3.03.01']=dict(id='3.03.01',title='Addition with Regrouping',place='Antwerp · 1563',art=BIG,detail=dMAS,std=SA,
 eq='What do you do when a column has 10 or more?',eqpic=ways([('10 ones','make 1 ten'),('10 tens','make 1 hundred'),('10 hundreds','make 1 thousand')]),eqline='<b>Regroup.</b> Trade 10 of one kind for 1 of the next kind.',
 objs=['Stack two numbers so the places line up.','Add one column at a time. Start with the ones.','Regroup when a column makes 10 or more.'],
 film='Blocks in Neat Rows',arth='Stack them up',today='when you stack numbers, line up the ones under the ones.',
 notes='Students add with discs first, and then write the same work in columns. Stress <b>start with the ones</b> and <b>the small 1 is a new ten, a new hundred or a new thousand</b>. Watch for students who line up numbers on the left (5,283 + 64) or forget the small 1.',
 ft='Add and Subtract 0, 1, 2',facts=['5 + 0','5 + 1','5 + 2','9 - 0','9 - 1','9 - 2','7 + 1','7 - 2','4 + 2','10 - 1'],
 rk='Remember from Unit 2',rh='Ten makes a new one',rok='Yes! You will do this in every column today.',rb=f'<div class="sb-q">8 + 5 = {n(13,"8 and 2 more is 10. Then 3 more.")}. That is {n(1,"10 ones make 1 ten.")} ten and {n(3,"13 take away 10.")} ones.</div>',
 vid='Stack, Add, Regroup',
 scr=["A painter named Pieter Bruegel imagined this giant tower. It is so tall that a cloud floats in front of it! Look at the workers at the bottom. They cut stones into blocks so the rows line up. Today you will stack numbers. When the places line up, you can add big numbers one column at a time.",
  'Workers cut two hundred sixty-eight blocks on Monday and one hundred seventy-five on Tuesday. Add them on the mat. Trade when a column has ten or more.',
  'You traded two times. Ten ones made a ten, and ten tens made a hundred. That is four hundred forty-three blocks.',
  'Welcome to the Lesson. Stack the numbers. Add the ones first, and then move left. When a column makes ten or more, regroup.',
  'Two jobs. First, line up two numbers that have different lengths. Then regroup in three columns.',
  'Now you try. Find the missing digits. Then write a whole problem by yourself.',
  'Last stop. Find out how many steps Kira walked. Then help Theo find what he forgot.',
  'You can add big numbers now. Line up the ones, start on the right, and regroup when you need to. Next time, we subtract.'],
 learn=card('Learn','Stack and add','<p style="margin:0">Find 2,647 + 1,285. Start with the ones and move left.</p>'+stk(2647,'+',1285,['','1','1',''])+tr(['Ones: 7 + 5 = 12. Write 2 and regroup 1 ten.','Tens: 4 + 8 + 1 = 13. Write 3 and regroup 1 hundred.','Hundreds: 6 + 2 + 1 = 9.','Thousands: 2 + 1 = 3.'])+P('2,647 + 1,285 = <b>3,932</b>'))
  +card('Learn','What is the small 1 worth?',P('The small 1 is not just a 1. Look at the column it sits in.')+ways([('Above the tens','1 ten, or 10'),('Above the hundreds','1 hundred, or 100'),('Above the thousands','1 thousand, or 1,000')]))
  +crew('Four ways to check 2,647 + 1,285','I build both numbers with discs and trade every time I get 10.','I write the numbers on lined paper turned sideways. The lines keep my columns straight.','I use easy numbers: 2,600 + 1,300 is 3,900. My answer is close.','I count my small 1s. I made 10 or more two times, so I need two of them.'),
 jobs=[
 ('Think: Blocks for the Tower','Workers cut <b>268 blocks</b> on Monday and <b>175 blocks</b> on Tuesday. How many blocks did they cut?','A mat that already shows 268, for Monday.',[
   step('Add Tuesday\u2019s blocks','Add <b>175</b> to the mat. Start with the ones. If a column has 10 or more, trade ten discs for one bigger disc. '+CHK,need='mat',cue=s0),
   step('Tell about the trades',q=f'8 ones and 5 ones is {n(13,"Count the ones before you traded.")} ones. 6 tens, 7 tens and 1 new ten is {n(14,"6 and 7 is 13. Then 1 more.")} tens.'),
   step('Write the sum',q=f'268 + 175 = {n(443,"Read your mat.")}')],
  mat('mat','m311',443,start='0,2,6,8',why='Add 175 to 268. Then trade every time a column has 10 or more.'),['175 is 1 hundred, 7 tens and 5 ones.','13 ones is enough to trade for 1 ten.','After you trade the ones, count the tens. Can you trade again?'],'discs','atlas','I start with the ones. If I trade, I can count the new ten with the other tens.','<b>268 + 175 = 443.</b> They cut 443 blocks.'),
 ('Your Turn: Discs, Then Digits','Find <b>2,647 + 1,285</b>. Use discs first. Then write what you did.','A mat that shows 2,647. After that, you will see the same problem written in columns.',[
   step('Add 1,285 on the mat','Start with the ones. Trade when a column has 10 or more. '+CHK,need='mat',cue=s0),
   step('Write it in columns','Start in the ones column. Write one digit in each answer box. When you regroup, write a small <b>1</b> in the box above the next column. '+WK,need='col',cue=c0),
   step('Tell what the small 1 means',q=f'The small 1 above the tens is worth {n(10,"It is 1 ten.")}. The small 1 above the hundreds is worth {n(100,"It is 1 hundred.")}.')],
  mat('mat','m312',3932,start='2,6,4,7',why='Add 1,285 to 2,647. Then trade every time a column has 10 or more.')+col('col','c312',2647,'+',1285,marks=1),['7 ones and 5 ones is 12 ones.','4 tens, 8 tens and 1 new ten is 13 tens.','Write only one digit in each answer box.'],'discs','hazel','I do one column with discs and then look at how I would write it.','<b>2,647 + 1,285 = 3,932</b>'),
 ('Line Up the Ones','Find <b>5,283 + 64</b>. The numbers are not the same length!','A stacked problem with the top number already written. The colors show each place.',[
   step('Write 64 and add','Write <b>64</b> under 5,283. Put the 4 in the ones column. Then add. '+WK,need='col',cue='[data-c="b0"]'),
   step('Tell where the 6 goes',q=f'The 6 in 64 goes in the {wd("tens","64 is 6 tens and 4 ones.")} column, because it is worth {n(60,"6 tens.")}.')],
  col('col','c313',5283,'+',64,line='b'),['64 has no thousands and no hundreds.','4 goes under the 3. 6 goes under the 8.','8 tens and 6 tens is 14 tens.'],'discs','felix','I write the ones digit first. Then the other digits fall into place.','<b>5,283 + 64 = 5,347</b>'),
 ('Regroup Again and Again','Find <b>4,568 + 2,754</b>.','A stacked problem. More than one column will make 10 or more.',[
   step('Add each column','Start with the ones. Write a small <b>1</b> above the next column every time you regroup. '+WK,need='col',cue=c0),
   step('Count the trades',q=f'I regrouped {n(3,"Count your small 1s.")} times. The small 1 above the thousands is worth {n(1000,"10 hundreds make 1 thousand.")}.')],
  col('col','c314',4568,'+',2754,marks=1),['Ones: 8 + 4.','Tens: 6 + 5, and 1 new ten.','Hundreds: 5 + 7, and 1 new hundred.'],'discs','cora','I say it with the places: "13 hundreds is 1 thousand and 3 hundreds."','<b>4,568 + 2,754 = 7,322</b>'),
 ('On Your Own: Missing Digits','Some digits are missing. What are they?','The answer is already there. Three digits are gone from the two numbers on top.',[
   step('Find the missing digits','Start in the ones column. What goes with 5 to make a number that ends in 3? '+WK,need='col',cue='[data-c="b0"]'),
   step('Tell how you found one',**wr('w-miss','Missing Digits','In the tens column, I knew …','Pick one missing digit. How did you find it?',['the digit in the answer','the small 1']))],
  col('col','c315',2365,'+',3478,blank='b0,a1,b3',given=1),['5 and what makes 13?','The ones made a new ten. In the tens column, ? + 7 + 1 makes 14.','In the thousands column, 2 and what makes 5?'],'discs','atlas','I work backward. The answer tells me what the column had to make.','<b>2,365 + 3,478 = 5,843</b>'),
 ('On Your Own: Write It All','Find <b>5,487 + 736</b>. You write both numbers this time.','Empty columns. You fill in everything.',[
   step('Stack and add','Write <b>5,487</b> on top. Write <b>736</b> under it. Line up the ones. Then add. '+WK,need='col',cue='[data-c="a0"]'),
   step('Explain the small 1',**wr('w-one','Write It All','The small 1 above the hundreds is really …','When you regrouped the tens, you wrote a small 1. What is that 1 really worth? How do you know?',['which column it sits in','what 10 tens make']))],
  col('col','c316',5487,'+',736,line='a,b'),['736 has 3 digits. Which column stays empty?','7 ones and 6 ones is 13 ones.','8 tens, 3 tens and 1 new ten is 12 tens.'],'discs','felix','I check that my ones are lined up before I add anything.','<b>5,487 + 736 = 6,223</b>'),
 ('A Long Walk','Kira walked <b>1,675 steps</b> before lunch. She walked <b>1,948 steps</b> after lunch. How many steps did she walk in all?','A stacked problem with both numbers written for you.',[
   step('Add','Start with the ones. '+WK,need='col',cue=c0),
   step('Answer the question',q=f'Kira walked {n(3623,"Read the answer in your columns.")} steps in all.')],
  col('col','c317',1675,'+',1948),['Ones: 5 + 8.','Tens: 7 + 4, and 1 new ten.','Hundreds: 6 + 9, and 1 new hundred.'],'discs','hazel','I check with easy numbers. 1,700 + 1,900 is 3,600. My answer should be close to that.',''),
 ('What Did Theo Forget?','Theo found <b>3,586 + 2,747</b>. He wrote <b>5,223</b>. Is he right?','The same problem, stacked for you.',[
   step('Find the sum','Add. Write every small <b>1</b>. '+WK,need='col',cue=c0),
   step('Write the right answer',q=f'3,586 + 2,747 = {n(6333,"Read the answer in your columns.")}'),
   step('Help Theo',**wr('w-theo','What Did Theo Forget?','Theo, when the ones made 13, you …','Tell Theo what he forgot to do.',['what happens when a column makes 10 or more','the small 1']))],
  col('col','c318',3586,'+',2747,marks=1),['Ones: 6 + 7 is 13. What happens to the new ten?','Look at Theo\u2019s tens digit. Did he add the new ten?','He forgot something in three columns.'],'discs','cora','3,600 + 2,700 is 6,300. Theo\u2019s answer is too small.','<b>3,586 + 2,747 = 6,333.</b> Theo forgot to add the new ten, the new hundred and the new thousand.')],
 check=['I can line up the ones when I stack two numbers.','I start with the ones and move left.','I regroup when a column makes 10 or more.'],nexth='Subtraction with Regrouping, Part 1',nextp='Next time you will trade the other way. You will take 1 ten and make 10 ones.',
 lv=['Watch the little one. It is worth more than you think!',"Let's find one thousand, five hundred thirty-nine plus two thousand, two hundred eighty-four.\nStack the numbers. Ones under ones, tens under tens, and so on.\nStart with the ones. Nine and four is thirteen. That is one ten and three ones. Write the three in the ones place. The new ten goes above the tens. That is why we write a small one there.\nNow the tens. Three tens and eight tens is eleven tens. One more ten makes twelve. Twelve tens is one hundred and two tens. Write the two. The new hundred goes above the hundreds.\nHundreds. Five and two is seven, and one more is eight.\nThousands. One and two is three.\nThe sum is three thousand, eight hundred twenty-three.\nWatch out! If you forget the small one, your answer will be too small. That one is worth a whole ten, or a whole hundred.",'Start with the ones, and do not forget the small one. Your turn!'],
 kw=['column','regroup'],
 gl=[('column','A line of digits that goes up and down. Each column is one place.',1,['columns']),('regroup','To trade 10 of one kind for 1 of the next kind, or 1 for 10.',1,['regrouped']),('sum','The answer when you add.',0,[])])
# ───────────── 3.03.02
L['3.03.02']=dict(id='3.03.02',title='Subtraction with Regrouping, Part 1',place='Antwerp · 1563',art=BIG,detail=dCRA,std=SA,
 eq='What do you do when there are not enough ones to take away?',eqpic=ways([('1 ten','trade for 10 ones'),('1 hundred','trade for 10 tens'),('1 thousand','trade for 10 hundreds')]),eqline='<b>Unbundle.</b> Trade 1 of the next kind for 10.',
 objs=['Stack two numbers and subtract one column at a time.','Unbundle when there is not enough to take away.','Check a difference by adding.'],
 film='The Crane on the Wall',arth='Moving a heavy load',today='when you don\u2019t have enough ones, you can get more from the tens.',
 notes='Students trade with discs first, and then write the new amounts above each column. Stress <b>the number on top is still worth the same after a trade</b>. The page uses the word "unbundle" because the practice pages do. Watch for students who turn the digits around and take the smaller one from the bigger one (5,342 \u2212 2,167 = 3,225).',
 ft='Doubles',facts=['2 + 2','3 + 3','4 + 4','5 + 5','6 + 6','7 + 7','8 + 8','9 + 9','12 - 6','16 - 8'],
 rk='Remember from Unit 2',rh='Trade 1 ten',rok='Yes! It looks different, but it is still 43.',rb=f'<div class="sb-q">43 is 4 tens and 3 ones. It is also 3 tens and {n(13,"Trade 1 ten for 10 ones. Now add the 3 ones.")} ones.</div>',
 vid='Not Enough? Unbundle!',
 scr=["Can you find the crane on the side of the tower? Look inside the big wheel. People are walking in it! That is how they moved stones that were too heavy to lift. Sometimes you need help from the next place in math, too. When you don't have enough ones, you can get some from the tens.",
  'A builder has three hundred fifty-two bricks and uses one hundred sixty-eight. Take them off the mat. If you need more ones, trade a ten.',
  'You traded a ten for ten ones, and a hundred for ten tens. One hundred eighty-four bricks are left.',
  'Welcome to the Lesson. Start with the ones. If there are not enough to take away, unbundle one from the next column. Then subtract.',
  'Two jobs. First, find out which column needs a trade. Then try one that needs three trades.',
  'Now you try. Finish a number pattern. Then line up numbers that have different lengths.',
  'Last stop. Find out how many bricks a bridge still needs. Then help Remy fix a mistake that many people make.',
  'You know how to trade when there is not enough. The number on top is still worth the same. Next time, we will meet some zeros.'],
 learn=card('Learn','Unbundle, then subtract','<p style="margin:0">Find 3,624 \u2212 1,358. Start with the ones.</p>'+stk(3624,'-',1358,['','5','11','14'],(1,2,3))+tr(['Ones: 4 is not enough to take away 8. Trade 1 ten. Now there are 14 ones. 14 \u2212 8 = 6.','Tens: There is 1 ten left. Trade 1 hundred. Now there are 11 tens. 11 \u2212 5 = 6.','Hundreds: 5 \u2212 3 = 2.','Thousands: 3 \u2212 1 = 2.'])+P('3,624 \u2212 1,358 = <b>2,266</b>'))
  +card('Learn','It is still the same number',P('When you unbundle, the digits look different. The number is still worth the same.')+ways([('52','5 tens + 2 ones'),('Still 52','4 tens + 12 ones')])+P('It is like trading a $10 bill for ten $1 bills. You have the same amount of money.'))
  +crew('Four ways to check 3,624 \u2212 1,358','I put the discs I took away back on the mat. I should have 3,624 again.','I add: 2,266 + 1,358 is 3,624.','I use easy numbers: 3,600 \u2212 1,400 is 2,200. My answer is close.','I look at each column and ask, "Did I take the bottom from the top?"'),
 jobs=[
 ('Think: Bricks for a Wall','A builder has <b>352 bricks</b>. She uses <b>168 bricks</b>. How many bricks are left?','A mat that shows 352.',[
   step('Take away 168','Start with the ones. Trade one 10 disc for ten 1 discs if you need more ones. Then take away tens and hundreds. '+CHK,need='mat',cue='[data-p^="m-1-"]'),
   step('Tell about the first trade',q=f'I traded 1 ten for {n(10,"A fair trade is 1 for 10.")} ones. Then I had {n(12,"10 ones and the 2 ones you already had.")} ones, and {n(4,"5 tens take away the 1 you traded.")} tens.'),
   step('Write the difference',q=f'352 \u2212 168 = {n(184,"Read your mat.")}')],
  mat('mat','m321',184,start='0,3,5,2',why='Take away 168 from 352. Trade when you need more ones or more tens.'),['168 is 1 hundred, 6 tens and 8 ones.','There are only 2 ones. Trade 1 ten for 10 ones.','Now there are 4 tens, and you need to take away 6. Trade 1 hundred.'],'discs','atlas','I say, "Do I have enough?" before I take anything away.','<b>352 \u2212 168 = 184.</b> There are 184 bricks left.'),
 ('Your Turn: Discs, Then Digits','Find <b>3,624 \u2212 1,358</b>. Use discs first. Then write what you did.','A mat that shows 3,624. After that, you will see the same problem written in columns.',[
   step('Take away 1,358 on the mat','Start with the ones. Trade when you need more. '+CHK,need='mat',cue='[data-p^="m-1-"]'),
   step('Write it in columns','Write the new amounts in the small boxes above each column you changed. Then write each answer digit. '+WK,need='col',cue='[data-c="m0"]'),
   step('Tell what happened to the tens',q=f'There were 2 tens. One was traded for ones, so there was {n(1,"2 take away 1.")}. Then a hundred was traded, so there were {n(11,"10 new tens and the 1 that was left.")} tens.')],
  mat('mat','m322',2266,start='3,6,2,4',why='Take away 1,358 from 3,624. Trade when you need more.')+col('col','c322',3624,'-',1358,marks=1),['4 ones is not enough to take away 8. Trade 1 ten.','After that trade, there is 1 ten. Is that enough to take away 5?','The small boxes show 5, 11 and 14.'],'discs','hazel','I cross out a digit when it changes. Then I write the new amount above it.','<b>3,624 \u2212 1,358 = 2,266</b>'),
 ('Which Column Needs a Trade?','Find <b>6,485 \u2212 2,167</b>. You don\u2019t have to unbundle every column.','A stacked problem. Look at each column before you start.',[
   step('Subtract','Unbundle only when there is not enough on top. '+WK,need='col',cue=c0),
   step('Tell which column',q=f'I needed more {wd("ones","5 is not enough to take away 7.")}, so I traded 1 {wd("ten","It is the next column to the left.")}.')],
  col('col','c323',6485,'-',2167,marks=1),['Ones: is 5 enough to take away 7?','After the trade, there are 7 tens and 15 ones.','Tens: 7 \u2212 6. Hundreds: 4 \u2212 1. No more trades.'],'discs','felix','I look at the top digit and the bottom digit in each column. Only the ones need help here.','<b>6,485 \u2212 2,167 = 4,318</b>'),
 ('Three Trades','Find <b>5,232 \u2212 1,876</b>.','A stacked problem. The ones, tens and hundreds all need more.',[
   step('Subtract','Go one column at a time. Write the new amounts above. '+WK,need='col',cue='[data-c="m0"]'),
   step('Check by adding',q=f'3,356 + 1,876 = {n(5232,"If your subtraction is right, you get the top number back.")}')],
  col('col','c324',5232,'-',1876,marks=1),['Ones: trade 1 ten. Now there are 12 ones.','Tens: 2 are left. Trade 1 hundred. Now there are 12 tens.','Hundreds: 1 is left. Trade 1 thousand. Now there are 11 hundreds.'],'discs','cora','I add my answer to the bottom number. I should get the top number back.','<b>5,232 \u2212 1,876 = 3,356</b>'),
 ('On Your Own: Count Down','Each number in this pattern is <b>264 less</b> than the one before it. Find the missing numbers.<br><b>4,985, 4,721, 4,457, ?, 3,929, ?</b>','Two stacked problems, one for each missing number.',[
   step('Find the first missing number','Subtract 264 from <b>4,457</b>. '+WK,need='one',cue=c0),
   step('Find the last number','Subtract 264 from <b>3,929</b>. '+WK,need='two',cue=c0),
   step('Finish the pattern',q=f'4,985, 4,721, 4,457, {n(4193,"Read the first answer.")}, 3,929, {n(3665,"Read the second answer.")}')],
  col('one','c325a',4457,'-',264)+col('two','c325b',3929,'-',264),['The rule is subtract 264.','For 4,457, there are 5 tens. Is that enough to take away 6?','Trade 1 hundred. Now there are 15 tens.'],'discs','atlas','I check the first missing number. If I take away 264 again, I should get 3,929.','<b>4,193</b> and <b>3,665</b>'),
 ('On Your Own: Line Them Up','Find <b>7,345 \u2212 58</b>. The numbers are not the same length.','A stacked problem with the top number already written.',[
   step('Write 58 and subtract','Write <b>58</b> under 7,345. Line up the ones. Then subtract. '+WK,need='col',cue='[data-c="b0"]'),
   step('Explain a trade',**wr('w-same','Line Them Up','45 is the same as … because …','When you unbundled 1 ten, 45 became 3 tens and 15 ones. Why is it still 45?',['how much 3 tens is worth','how much 15 ones is worth']))],
  col('col','c326',7345,'-',58,line='b'),['8 goes under the 5. 5 goes under the 4.','5 ones is not enough to take away 8.','After the first trade there are 3 tens. Trade 1 hundred.'],'discs','felix','30 and 15 make 45. I just wrote it another way.','<b>7,345 \u2212 58 = 7,287</b>'),
 ('Bricks for the Bridge','A bridge needs <b>4,350 bricks</b>. The workers have used <b>1,675 bricks</b>. How many more bricks do they need?','A stacked problem with both numbers written for you.',[
   step('Subtract','Start with the ones. '+WK,need='col',cue=c0),
   step('Answer the question',q=f'They need {n(2675,"Read the answer in your columns.")} more bricks.')],
  col('col','c327',4350,'-',1675),['There are 0 ones on top. Trade 1 of the 5 tens.','4 tens are left. Is that enough to take away 7?','2 hundreds are left. Is that enough to take away 6?'],'discs','hazel','4,400 \u2212 1,700 is 2,700. So I know about what to expect.',''),
 ('Remy\u2019s Mistake','Remy found <b>5,342 \u2212 2,167</b>. He wrote <b>3,225</b>. He said, "In the ones, 7 \u2212 2 is 5." Is he right?','The same problem, stacked for you.',[
   step('Find the difference','Subtract. Write the new amounts above. '+WK,need='col',cue='[data-c="m0"]'),
   step('Write the right answer',q=f'5,342 \u2212 2,167 = {n(3175,"Read the answer in your columns.")}'),
   step('Help Remy',**wr('w-remy','Remy\u2019s Mistake','Remy, you turned around …','Tell Remy what he did wrong in the ones column.',['which number you take away','what to do when there is not enough']))],
  col('col','c328',5342,'-',2167,marks=1),['The top number is 5,342. It has 2 ones.','You need to take 7 ones away from 2 ones. What can you do?','Trade 1 ten. Now there are 12 ones.'],'discs','cora','I check by adding. 3,225 + 2,167 is 5,392. That isn\u2019t the top number.','<b>5,342 \u2212 2,167 = 3,175.</b> Remy turned the digits around. He needed to unbundle.')],
 check=['I ask if there is enough before I take away.','I can unbundle 1 to get 10 of the next kind.','I can check my answer by adding.'],nexth='Subtraction with Regrouping, Part 2',nextp='Next time you will find out what to do when the next column has a zero.',
 lv=['Do you have enough? Ask that in every column.',"Let's find seven thousand, four hundred thirty-one minus two thousand, six hundred fifteen.\nStack the numbers and start with the ones. We have one, and we need to take away five. That is not enough.\nSo unbundle one ten. Three tens becomes two tens, and one becomes eleven ones. Eleven minus five is six.\nTens. Two minus one is one. No trade this time.\nHundreds. We have four, and we need to take away six. Not enough! Unbundle one thousand. Seven becomes six, and four becomes fourteen. Fourteen minus six is eight.\nThousands. Six minus two is four.\nThe difference is four thousand, eight hundred sixteen.\nWatch out! Don't turn the digits around to make it easier. In the ones, we could not say five minus one. We are taking five away.\nTo check, add. Four thousand, eight hundred sixteen plus two thousand, six hundred fifteen. You get the top number back.",'Not enough? Unbundle. Then subtract. Give it a try!'],
 kw=['unbundle','difference'],
 gl=[('unbundle','To trade 1 ten for 10 ones, 1 hundred for 10 tens, or 1 thousand for 10 hundreds.',1,['unbundled']),('column','A line of digits that goes up and down. Each column is one place.',0,['columns']),('difference','The answer when you subtract.',0,[])])
# ───────────── 3.03.03
L['3.03.03']=dict(id='3.03.03',title='Subtraction with Regrouping, Part 2',place='Antwerp · about 1563',art=LIT,detail=dRAM,std=SA,
 eq='How can you unbundle when the next column is zero?',eqpic=ways([('300','3 hundreds'),('Still 300','2 hundreds + 10 tens'),('Still 300','2 hundreds + 9 tens + 10 ones')]),eqline='Keep going left until you find something to trade. Then <b>come back one column at a time</b>.',
 objs=['Find the first column that has something to trade.','Unbundle through the zeros, one column at a time.','Tell why a zero turns into a 9.'],
 film='Level by Level',arth='One level at a time',today='when you meet a zero, go to the next column and trade back down.',
 notes='Students trade with discs so they can see each step: 1 hundred makes 10 tens, and then 1 of those tens makes 10 ones, so 9 tens are left. The practice pages call this a <b>cascade</b>. Stress <b>the zero gets 10 and then gives 1 away</b>. Watch for students who turn every zero into a 10.',
 ft='Make 10',facts=['8 + 2','7 + 3','6 + 4','9 + 1','4 + 6','10 - 3','10 - 6','10 - 8','3 + 7','10 - 4'],
 rk='Remember from Lesson 2',rh='Trade and rename',rok='Yes! Today you will make trades like these, one after another.',rb=f'<div class="sb-q">1 hundred = {n(10,"A fair trade is 1 for 10.")} tens</div><div class="sb-q">If you have 10 tens and trade 1 of them, {n(9,"10 take away 1.")} tens are left.</div>',
 vid='Why a Zero Turns into a 9',
 scr=["Here is the same tower. Bruegel painted it again! This time it is almost done. Look at the road that goes around and around. To get from the top to the bottom, you can't skip a level. Today you will subtract from numbers with zeros. You have to go one column at a time. You can't skip there, either.",
  'Start with three hundred. Take away one hundred forty-seven. There are no ones and no tens on the mat, so what can you trade?',
  'You traded a hundred for ten tens. Then you traded one of those tens for ten ones. That left nine tens. The answer is one hundred fifty-three.',
  'Welcome to the Lesson. When the next column is a zero, keep going left. Find something to trade. Then come back, one column at a time.',
  'Two jobs. First, see what happens to every zero. Then try a number where only one place is zero.',
  'Now you try. Find a missing number. Then decide which problems need more than one trade in a row.',
  'Last stop. Find out how many books were moved. Then help Ava, who made too many tens.',
  'Zeros can\'t stop you now. Each zero gets ten, gives one away, and has nine left. The Concept Check is next. You are ready!'],
 learn=card('Learn','Trade through the zeros','<p style="margin:0">Find 4,003 \u2212 1,258. There are only 3 ones, and there are no tens and no hundreds to trade.</p>'+stk(4003,'-',1258,['3','9','9','13'],(0,1,2,3))+tr(['Trade 1 thousand for 10 hundreds.','Trade 1 of those hundreds for 10 tens. Now 9 hundreds are left.','Trade 1 of those tens for 10 ones. Now 9 tens are left, and there are 13 ones.'])+P('Now every column has enough. 4,003 \u2212 1,258 = <b>2,745</b>'))
  +card('Learn','This is called a cascade',P('A <b>cascade</b> is a row of small waterfalls. The water falls from one step to the next. Your trades go from one column to the next, too.')+ways([('4,003','4 thousands + 3 ones'),('Still 4,003','3 thousands + 9 hundreds + 9 tens + 13 ones')]))
  +crew('Why does the zero turn into a 9?','I watch my discs. I get 10 tens, and then I trade 1 of them. 9 are left.','I draw arrows from column to column so I don\u2019t skip one.','I think of 4,003 as 400 tens and 3 ones. If I trade 1 ten, 399 tens are left.','I add it up: 3,000 + 900 + 90 + 13 is 4,003.','Whose way makes the most sense to you? Why?'),
 jobs=[
 ('Think: Start with 300','Find <b>300 \u2212 147</b>.','A mat that shows 300. There are 3 hundreds discs and nothing else.',[
   step('Take away 147','You need 7 ones, but there are no ones and no tens. Trade one 100 disc for ten 10 discs first. Then trade one 10 disc. '+CHK,need='mat',cue='[data-p^="m-2-"]'),
   step('Tell about the tens',q=f'First I had 0 tens. Then I got {n(10,"1 hundred is 10 tens.")} tens. I traded 1 ten for ones, so {n(9,"10 take away 1.")} tens were left.'),
   step('Write the difference',q=f'300 \u2212 147 = {n(153,"Read your mat.")}')],
  mat('mat','m331',153,start='0,3,0,0',why='Take away 147 from 300. Trade a hundred for tens, and then trade a ten for ones.'),['There are no tens to trade yet. Get some from the hundreds.','Now you have 2 hundreds and 10 tens. Trade 1 ten for 10 ones.','Now you have 2 hundreds, 9 tens and 10 ones. Take away 147.'],'discs','atlas','I can\u2019t jump from hundreds to ones. I have to stop at the tens.','<b>300 \u2212 147 = 153</b>'),
 ('Your Turn: Two Zeros','Find <b>4,003 \u2212 1,258</b>. Use discs first. Then write what you did.','A mat that shows 4,003. After that, you will see the same problem written in columns.',[
   step('Take away 1,258 on the mat','Trade 1 thousand. Then trade 1 hundred. Then trade 1 ten. Now take away 1,258. '+CHK,need='mat',cue='[data-p^="m-3-"]'),
   step('Write it in columns','Write the new amounts in the small boxes. Then write each answer digit. '+WK,need='col',cue='[data-c="m3"]'),
   step('Check that it is still 4,003',q=f'3,000 + 900 + 90 + 13 = {n(4003,"3,900, 3,990, and 13 more.")}')],
  mat('mat','m332',2745,start='4,0,0,3',why='Take away 1,258 from 4,003. Trade one column at a time.')+col('col','c332',4003,'-',1258,marks=1),['The first column with something to trade is the thousands.','Each zero gets 10. Then it gives 1 away.','The small boxes show 3, 9, 9 and 13.'],'discs','hazel','I write all of my small numbers first. After that, it is easy to subtract.','<b>4,003 \u2212 1,258 = 2,745</b>'),
 ('What Does Each Zero Become?','Find <b>5,000 \u2212 2,364</b>.','A stacked problem. Three of the digits on top are zeros.',[
   step('Subtract','Unbundle through the zeros first. Write the new amounts. Then subtract. '+WK,need='col',cue='[data-c="m3"]'),
   step('Write what 5,000 became',q=f'5,000 = 4 thousands + {n(9,"It got 10 and gave 1 away.")} hundreds + {n(9,"It got 10 and gave 1 away.")} tens + {n(10,"The ones got 10. They did not give any away.")} ones')],
  col('col','c333',5000,'-',2364,marks=1),['Start at the 5. Trade 1 thousand.','The hundreds and the tens each get 10 and give 1 away.','The ones get 10 and keep them all.'],'discs','felix','Only the last zero turns into a 10. It doesn\u2019t have to give any away.','<b>5,000 \u2212 2,364 = 2,636</b>'),
 ('Just One Zero','Find <b>6,015 \u2212 2,748</b>. Go slowly!','A stacked problem. The hundreds digit is a zero.',[
   step('Subtract','Start with the ones. Trade when you need to. When you get to the zero, keep going left. '+WK,need='col',cue='[data-c="m0"]'),
   step('Tell about the tens',q=f'The tens had 1. It gave 1 to the ones, so it had {n(0,"1 take away 1.")}. Then it got {n(10,"1 hundred is 10 tens.")} from the hundreds.')],
  col('col','c334',6015,'-',2748,marks=1),['Ones: trade 1 ten. Now there are 15 ones and 0 tens.','The tens need more, but there are 0 hundreds. Go to the thousands.','Now there are 5 thousands, 9 hundreds, 10 tens and 15 ones.'],'discs','cora','I trade for the ones first. Then I look at the tens again.','<b>6,015 \u2212 2,748 = 3,267</b>'),
 ('On Your Own: The Missing Number','What number goes in the space? <b>7,004 \u2212 ? = 2,536</b>','Paper strips for a bar model. After that, a stacked problem.',[
   step('Build the bar model','Lay each strip in the row where it belongs. '+BARC,need='bar',cue=s0),
   step('Subtract to find the missing part','Find 7,004 \u2212 2,536. '+WK,need='col',cue='[data-c="m3"]'),
   step('Write the missing number',q=f'7,004 \u2212 {n(4468,"Read the answer in your columns.")} = 2,536')],
  bar('bar','r335',WP,[[2536,'2,536',2],[7004,'7,004',1],[4468,'?',3]],[[1],[0,2]],['The whole is the number you start with.','What you take away and what is left are the two parts.'])+col('col','c335',7004,'-',2536),['7,004 is the whole. 2,536 is what is left.','To find a missing part, subtract the part you know.','The top becomes 6, 9, 9 and 14.'],'barpw','atlas','I draw a bar. Then I can see that I need to subtract.','<b>7,004 \u2212 4,468 = 2,536</b>'),
 ('On Your Own: Is It a Cascade?','Look at the first column that needs more. Can it trade with the column right next to it? Or is there a zero in the way?','Six subtraction cards and two trays.',[
   step('Sort the problems','Drag each card into a tray. '+SOR,need='sort',cue=cw),
   step('Tell how you know',**wr('w-casc','Is It a Cascade?','It is a cascade when …','How can you tell that a problem needs a cascade?',['which column needs more','what is in the next column']))],
  trays('sort','t336',['Next column can trade','Zero in the way'],['452 \u2212 138','400 \u2212 138','3,006 \u2212 1,249','3,264 \u2212 1,249','7,000 \u2212 2,580','7,650 \u2212 2,580'],[0,1,1,0,1,0],['The ones need more. There are 5 tens to trade.','The ones need more. There are 0 tens.','The ones need more. There are 0 tens and 0 hundreds.','The ones need more. There are 6 tens to trade.','The tens need more. There are 0 hundreds.','The tens need more. There are 6 hundreds to trade.']),['Find the first column that does not have enough on top.','Look at the column to the left of it.','Is that digit a zero?'],'discs','hazel','I put my finger on the column that needs help. Then I look one step left.',''),
 ('Books on the Move','A library had <b>6,040 books</b>. Some were moved to a new building. Now <b>585 books</b> are left. How many books were moved?','A stacked problem. You write the bottom number.',[
   step('Subtract','Write <b>585</b> under 6,040. Line up the ones. Then subtract. '+WK,need='col',cue='[data-c="b0"]'),
   step('Answer the question',q=f'{n(5455,"Read the answer in your columns.")} books were moved.')],
  col('col','c337',6040,'-',585,line='b'),['The ones need more. There are 4 tens, so trade 1 of them.','Now the tens need more, but there are 0 hundreds. Go to the thousands.','The top becomes 5, 9, 13 and 10.'],'discs','felix','I ask what is left, what was moved, and which number is the whole.',''),
 ('Ava\u2019s Mistake','Ava found <b>4,002 \u2212 1,536</b>. She turned both zeros into <b>10</b>. She got <b>2,576</b>. Is she right?','The same problem, stacked for you.',[
   step('Find the difference','Unbundle through the zeros. Then subtract. '+WK,need='col',cue='[data-c="m3"]'),
   step('Write the right answer',q=f'4,002 \u2212 1,536 = {n(2466,"Read the answer in your columns.")}'),
   step('Help Ava',**wr('w-ava','Ava\u2019s Mistake','Ava, the zero gets 10, but then …','Tell Ava why each zero turns into a 9 and not a 10.',['where the 10 comes from','where 1 of them goes']))],
  col('col','c338',4002,'-',1536,marks=1),['The hundreds get 10 from the thousands.','Then the hundreds give 1 to the tens. How many are left?','The tens give 1 to the ones. How many are left?'],'discs','cora','3,000 + 1,000 + 100 + 12 is 4,112. That\u2019s more than 4,002, so Ava has too many.','<b>4,002 \u2212 1,536 = 2,466.</b> Each zero gets 10 and gives 1 away. 9 are left.')],
 check=['I can find the first column with something to trade.','I can unbundle through zeros, one column at a time.','I can tell why a zero turns into a 9.'],nexth='Concept Check, then Estimating',nextp='You will show what you know so far. Then you will learn how to find an answer that is close enough.',
 lv=['What happens to a zero when you trade? Keep your eye on it.',"Let's find five thousand three minus two thousand, four hundred sixty-seven.\nStart with the ones. Three is not enough to take away seven. We need a ten. But there are zero tens. And there are zero hundreds! So keep going left. There are five thousands.\nTrade one thousand for ten hundreds. Now there are four thousands and ten hundreds.\nTrade one of those hundreds for ten tens. Nine hundreds are left.\nTrade one of those tens for ten ones. Nine tens are left, and now we have thirteen ones.\nNow every column has enough. Thirteen minus seven is six. Nine minus six is three. Nine minus four is five. Four minus two is two.\nThe difference is two thousand, five hundred thirty-six.\nWatch out! The zeros don't turn into tens. Each zero gets ten, and gives one away. Nine are left. Only the ones get to keep all ten.",'Go left, find something to trade, and come back. Now you do it!'],
 kw=['cascade'],
 gl=[('cascade','Trades that go from one column to the next, past the zeros.',1,[]),('unbundle','To trade 1 ten for 10 ones, 1 hundred for 10 tens, or 1 thousand for 10 hundreds.',0,['unbundled']),('column','A line of digits that goes up and down. Each column is one place.',0,['columns'])])
