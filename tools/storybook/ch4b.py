from ch4a import *
from ch4a import _c
from ch2b import WP
PCS=lambda v,l,c,k: [[v,l,c]]*k
def rg(a,k): return list(range(a,a+k))
# ───────────── 3.04.06
L['3.04.06']=dict(id='3.04.06',title='Odd and Even Numbers',place='Paris, France · 1630',art=FRU,detail=dAPR,std=A31,
 eq='How can you tell if a number is even or odd?',eqpic=ways([('Even','Everybody has a partner.'),('Odd','One is left over.')]),eqline='Make <b>pairs</b>, or look at the <b>ones digit</b>.',
 objs=['Make pairs to see if a number is even or odd.','Use the ones digit to decide about big numbers.','Tell if a sum will be even or odd before you add.'],
 film='Find a Partner',arth='Two and one more',today='an odd number always has one left over when you make pairs.',
 notes='Students pair counters, and then look for the pattern in the ones digits. Stress <b>odd means one is left over after you make pairs</b>. When you add two odd numbers, the two leftovers make a pair. Watch for students who look at the first digit (calling 50 odd because 5 is odd).',
 ft='Times 8',facts=X(8,[3,6,4,5,7,9,2,8,10,1]),
 rk='Remember from the last lesson',rh='Dividing by 2',rok='Yes! Look at the remainder when you divide by 2.',rb=f'<div class="sb-q">8 ÷ 2 = {n(4,"2 times what is 8?")}. Nothing is left over. &nbsp; 7 ÷ 2 = {n(3,"3 pairs is 6.")} R {n(1,"7 take away 6.")}.</div>',
 vid='Pairs and Leftovers',
 scr=["Look at the top of this basket. Can you find three small apricots close together? Two of them can be partners. Then one is left over. Some numbers are like that. When you make pairs, there is always one with no partner. Other numbers never leave anyone out.",
  'Here are ten socks. Put them in pairs. Does every sock have a partner?',
  'You made five pairs, and nothing was left over. Ten is an even number.',
  'Welcome to the Lesson. When every counter has a partner, the number is even. When one is left over, the number is odd.',
  'Two jobs. First, use the ones digit to sort some big numbers. Then add two odd numbers and see what happens to the leftovers.',
  'Now you try. Predict some sums without adding. Then see if a number can make two equal teams.',
  'Last stop. Find out which classes can line up with partners. Then help Gus, who looked at the wrong digit.',
  'Even numbers make pairs, and odd numbers have one left over. Next time, you will solve word problems with bar models.'],
 learn=card('Learn','Make pairs',ways([('12','6 pairs, 0 left over. 12 is <b>even</b>.'),('13','6 pairs, 1 left over. 13 is <b>odd</b>.')])+pgroups(6,2,1,'pairs')+P('You can also try to make 2 equal groups. If one is left over, the number is odd.'))
  +card('Learn','Look at the ones digit',ways([('Even','ends in 0, 2, 4, 6 or 8'),('Odd','ends in 1, 3, 5, 7 or 9')])+P('Every ten makes 5 pairs, and every hundred makes 50 pairs. So only the <b>ones</b> can leave one over.'))
  +card('Learn','Add them together',ways([('Even + even','Everyone has a partner already. <b>Even</b>'),('Odd + odd','The two leftovers become partners. <b>Even</b>'),('Even + odd','One is still left over. <b>Odd</b>')]))
  +crew('Is 13 even or odd?','I make pairs. One counter has no partner.','I draw two rows. One row is longer.','I look at the ones digit. It\u2019s a 3, so 13 is odd.','I divide by 2. 13 ÷ 2 = 6 R 1.'),
 jobs=[
 ('Think: Pairs of Socks','There are <b>10 socks</b> in a drawer. Put them in <b>pairs</b>. Does every sock have a partner?','Ten counters and some empty pairs.',[
   step('Make pairs','Put <b>2</b> counters in each pair. You might not need every pair. '+GRP,need='g',cue=s0),
   step('Tell what you see',q=f'10 socks make {n(5,"Count the full pairs.")} pairs. There are {n(0,"Look at the table.")} left over. 10 is an {wd("even","Every sock has a partner.")} number.')],
  groups('g','g461','measure',6,2,n=10,word='pair',ok='Every pair is full.'),['A pair is 2.','If nothing is left over, the number is even.'],'ctr-array','atlas','No socks left out? Then it\u2019s even.','<b>10 is even.</b> Every sock has a partner.'),
 ('Your Turn: Thirteen','Is <b>13</b> even or odd?','Thirteen counters and some empty pairs.',[
   step('Make pairs','Put <b>2</b> counters in each pair. '+GRP,need='g',cue=s0),
   step('Tell what you see',q=f'13 makes {n(6,"Count the full pairs.")} pairs with {n(1,"Look at the table.")} left over. 13 is an {wd("odd","One counter has no partner.")} number.'),
   step('Think about the next number',q=f'If one more counter comes, how many will be left over? {n(0,"The new one can be a partner.")}. So 14 is an {wd("even","Now everyone has a partner.")} number.')],
  groups('g','g462','measure',7,2,n=13,word='pair',ok='You can\u2019t make another pair.'),['Leave a counter on the table if it has no partner.','Odd means one is left over.'],'ctr-array','hazel','Even and odd take turns: 12 even, 13 odd, 14 even.','<b>13 is odd.</b>'),
 ('Check the Ones Digit','You don\u2019t have to pair up 700 counters. Just look at the <b>ones digit</b>.','Eight number cards and two trays.',[
   step('Sort the numbers','Look at the ones digit on each card. '+SOR,need='sort',cue=cw),
   step('Tell why it works',**wr('w-ones','Check the Ones Digit','The tens and hundreds always …','Why don\u2019t you have to look at the tens or the hundreds?',['a ten makes 5 pairs','the ones digit']))],
  trays('sort','t463',['Even','Odd'],['36','47','158','90','71','203','642','985'],[0,1,0,0,1,1,0,1],['The ones digit is 6.','The ones digit is 7.','The ones digit is 8.','The ones digit is 0. Do 0 ones leave one over?','The ones digit is 1.','The ones digit is 3.','The ones digit is 2.','The ones digit is 5.']),['0, 2, 4, 6 and 8 are even.','It doesn\u2019t matter how big the number is.'],'ctr-array','felix','I cover everything but the last digit with my thumb.',''),
 ('Two Odd Numbers','<b>3</b> is odd, and <b>5</b> is odd. What about <b>3 + 5</b>?','3 red counters and 5 yellow counters.',[
   step('Pair the red ones first','Make pairs with the red counters. Then make pairs with the yellow ones. If a red one and a yellow one are left over, put them together. '+GRP,need='g',cue=s0),
   step('Tell what happened',q=f'3 + 5 = {n(8,"Count all of the counters.")}. It makes {n(4,"Count the full pairs.")} pairs. The sum is {wd("even","Is anyone left over?")}.'),
   step('Explain it',**wr('w-odd','Two Odd Numbers','The red one that was left over …','Red had one left over, and so did yellow. What happened to them?',['the two leftovers']))],
  groups('g','g464','measure',5,2,mix='3,5',word='pair',ok='Every counter has a partner.'),['3 red ones make 1 pair with 1 left over.','5 yellow ones make 2 pairs with 1 left over.','The two leftovers can be partners.'],'ctr-array','cora','Odd + odd = even, because the two leftovers find each other.','<b>Odd + odd = even</b>'),
 ('On Your Own: Predict the Sum','Don\u2019t add! Look at the two numbers. Will the sum be even or odd?','Six cards and two trays.',[
   step('Sort the sums','Decide if each number is even or odd. Then think about the leftovers. '+SOR,need='sort',cue=cw),
   step('Check two of them',q=f'8 + 5 = {n(13,"8 and 2 is 10. Then 3 more.")} &nbsp; 11 + 15 = {n(26,"10 and 10 is 20. 1 and 5 is 6.")}')],
  trays('sort','t465',['The sum is even','The sum is odd'],['4 + 10','8 + 5','3 + 9','21 + 30','11 + 15','40 + 7'],[0,1,0,1,0,1],['Both numbers are even.','8 is even and 5 is odd. Is one left over?','Both numbers are odd. The leftovers make a pair.','21 is odd and 30 is even.','Both numbers are odd.','40 is even and 7 is odd.']),['How many leftovers are there? 0, 1 or 2?','2 leftovers make a pair.'],'ctr-array','atlas','I count the odd numbers. Two odds make a pair. One odd is stuck.',''),
 ('On Your Own: Two Teams','<b>16 kids</b> want to make <b>2 equal teams</b>. Can they do it?','Sixteen counters and two teams.',[
   step('Make the teams','Share the counters fairly. '+GRP,need='g',cue=s0),
   step('Answer the question',q=f'16 ÷ 2 = {n(8,"Count one team.")} with {n(0,"Look at the table.")} left over. 16 is {wd("even","It makes 2 equal teams.")}.'),
   step('What if one more kid comes?',**wr('w-team','Two Teams','With 17 kids, …','Now there are 17 kids. Can they still make 2 equal teams? Tell how you know.',['how many are left over','even or odd']))],
  groups('g','g466','share',2,8,n=16,word='team'),['Give one to each team. Then go around again.','An even number makes 2 equal groups.'],'ctr-share','hazel','Pairs or two equal groups. Either way tells you if it\u2019s even.','<b>16 is even.</b> It makes 2 equal teams of 8.'),
 ('Partners in Line','Every kid needs a partner for a field trip. Which classes will have <b>one kid with no partner</b>?','Four class cards and two trays.',[
   step('Sort the classes','Is the number even or odd? '+SOR,need='sort',cue=cw),
   step('Fix it',q=f'The class with 31 kids asks a teacher to be a partner. Now {n(32,"31 and 1 more.")} people are in line. That is an {wd("even","Look at the ones digit.")} number.')],
  trays('sort','t467',['Everyone has a partner','One has no partner'],['28 kids','31 kids','24 kids','19 kids'],[0,1,0,1],['The ones digit is 8.','The ones digit is 1.','The ones digit is 4.','The ones digit is 9.']),['Look at the ones digit.','Odd means one is left over.'],'ctr-array','cora','A teacher can be a partner, too!',''),
 ('Gus and the Number 50','Gus says, "<b>50 is odd</b>, because 5 is odd." Is he right?','A blank sheet of paper to draw on.',[
   step('Draw one ten','50 is 5 tens. Draw <b>10</b> dots in pairs. Then draw a loop around them. Press <b>Check my drawing</b>.',need='p',cue='canvas'),
   step('Count the pairs',q=f'1 ten makes {n(5,"Count the pairs in your drawing.")} pairs with {n(0,"Does every dot have a partner?")} left over. 5 tens leave {n(0,"Every ten makes pairs with nothing left over.")} left over, too.'),
   step('Help Gus',**wr('w-gus','Gus and the Number 50','Gus, look at the … digit. 50 is …','Which digit did Gus look at? Which one should he look at?',['the ones digit','why tens always make pairs']))],
  paper('p','p468',3,why='Draw 10 dots. Put them in twos.',ok='Now see if every dot has a partner.'),['Gus looked at the 5. What place is it in?','The ones digit in 50 is 0.'],'ctr-array','felix','The 5 means 5 tens. Tens always make pairs.','<b>50 is even.</b> The ones digit is 0. Gus looked at the tens digit.')],
 check=['I can make pairs to tell if a number is even or odd.','I look at the ones digit of a big number.','I can predict if a sum is even or odd.'],nexth='Word Problems, Part 1',nextp='Next time you will read a story, build a bar model, and decide if you need to multiply or divide.',
 lv=['Does everyone have a partner? Look for the one left over.',"Is seventeen even or odd? Let's make pairs.\nTwo, four, six, eight, ten, twelve, fourteen, sixteen. That is eight pairs. And here is one more, all by itself. Seventeen is odd.\nNow try eighteen. The new counter goes with the one that was left over. That makes nine pairs, and nothing is left over. Eighteen is even.\nWhat about a big number, like three hundred seventy-four? We don't need to make pairs. Every hundred makes pairs with nothing left over. Every ten does, too. So we only look at the ones. Four makes two pairs. Three hundred seventy-four is even.\nNow add two odd numbers. Seven plus eleven. Seven has one left over, and eleven has one left over. Those two can be partners! So the sum is even. It's eighteen.\nWatch out! Don't look at the first digit. In three hundred seventy-four, the three and the seven are odd, but the number is even. Always check the ones.",'Make pairs, or check the ones digit. Now go find some leftovers!'],
 kw=['even','odd','pair'],
 gl=[('even','A number that makes pairs with nothing left over.',1,[]),('odd','A number that has one left over when you make pairs.',1,[]),('pair','Two things that go together.',1,['pairs']),('ones digit','The last digit in a number.',0,[])])
# ───────────── 3.04.07
L['3.04.07']=dict(id='3.04.07',title='Word Problems, Part 1',place='Versailles, France · about 1683',art=PLAN,detail=dROW,std=SW+'<br>'+A23,
 eq='Do you multiply or divide?',eqpic=ways([('Find how many in all','Multiply.'),('Find how many in each group','Divide.'),('Find how many groups','Divide.')]),eqline='Ask: <b>Do I know how many in all?</b>',
 objs=['Build a bar model with equal parts.','Decide if you need to multiply or divide.','Write an equation with a ? and solve it.'],
 film='Rows and Rows',arth='How many plants?',today='a bar model shows what you know and what you need to find.',
 notes='Students build a bar with equal parts for each story. Then they choose × or ÷. Stress <b>do I know how many in all?</b> If not, multiply. If so, divide. Watch for students who multiply any two numbers they see (21 × 7).',
 ft='Times 3',facts=X(3,[4,6,8,5,7,9,3,2,10,1]),
 rk='Remember from Lesson 3',rh='Two ways to divide',rok='Yes! Today you will show these with bars.',rb=f'<div class="sb-q">15 plums in 5 bowls is {n(3,"5 times what is 15?")} in each bowl. &nbsp; 4 bowls with 10 plums each is {n(40,"4 tens.")} plums.</div>',
 vid='Bars for Multiplying and Dividing',
 scr=["Here are two small gardens on the King's map. Every dot is a plant! A gardener might ask, how many plants are there? Or he might say, I have this many plants. How many rows can I make? One question needs multiplication, and the other needs division. How do you know which is which?",
  'A gardener plants six rows of beans, with three beans in each row. Build a bar model. What do you need to find?',
  'You had six equal parts, and you needed the whole. So you multiplied. Six times three is eighteen.',
  'Welcome to the Lesson. Build the bar first. If you do not know the whole, multiply. If you know the whole, divide.',
  'Two jobs. In the first one, you share some money. In the second one, you fill a photo book.',
  'Now you try. Sort some stories without solving them. Then write a story to match a bar.',
  'Last stop. Count a lot of spider legs. Then help Tia, who picked the wrong operation.',
  'You can use a bar model to choose. Next time, the stories will say how many times as many.'],
 learn=card('Learn','You know the whole','<p style="margin:0">32 roses go in vases. There are 8 roses in each vase. How many vases?</p>'+pbar([('Whole',[(32,'32',1)]),('Parts',[(8,'8',2)]*4)],'A bar for 32 over four parts of 8')+tr(['32 ÷ 8 = ?','Think: 8 × ? = 32','4 vases']))
  +card('Learn','You don\u2019t know the whole','<p style="margin:0">There are 6 rows with 3 beans in each row. How many beans?</p>'+pbar([('Whole',[(18,'?',0)]),('Parts',[(3,'3',2)]*6)],'A dashed bar with a question mark over six parts of 3')+tr(['6 × 3 = ?','18 beans']))
  +crew('How do you choose × or ÷?','I look for the whole. If it\u2019s missing, I multiply.','I build the bar and put a ? on the part I don\u2019t know.','I ask if my answer should be bigger or smaller than the numbers in the story.','I check with the other operation.'),
 jobs=[
 ('Think: Rows of Beans','A gardener plants <b>6 rows</b> of beans. There are <b>3 beans</b> in each row. How many beans does he plant?','Paper strips. The strip with the ? is the number you don\u2019t know.',[
   step('Build the bar model','Lay one strip for each row of beans. Then show the whole. '+BARC,need='bar',cue=s0),
   step('Choose × or ÷',q=f'I know the parts. I need the {wd("whole","Look at the strip with the ?.")}. So I {wd("multiply","Do you put equal groups together or take them apart?")}.'),
   step('Solve it',q=f'6 × 3 = {n(18,"Count by 3s, six times.")} beans')],
  bar('bar','b471',WP,[[18,'?',0]]+PCS(3,'3',2,7)+[[6,'6',3]],[[0],rg(1,6)],['You don\u2019t know how many beans there are in all.','There are 6 rows, with 3 beans in each row.']),['How many equal parts do you need?','The whole is all of the beans.'],'barpw','atlas','The ? is on the whole, so I multiply.','<b>6 × 3 = 18.</b> He plants 18 beans.'),
 ('Your Turn: Roses in Vases','There are <b>32 roses</b>. <b>8 roses</b> go in each vase. How many vases do you need?','Paper strips. You might not need all of them.',[
   step('Build the bar model','Lay the whole. Then lay strips of 8 until they are as long as the whole. '+BARC,need='bar',cue=s0),
   step('Choose × or ÷',q=f'I know the whole, so I {wd("divide","Do you put equal groups together or take them apart?")}.'),
   step('Write it two ways',q=f'32 ÷ 8 = {n(4,"How many 8s did you lay?")} &nbsp; 8 × {n(4,"8, 16, 24, …")} = 32'),
   step('Answer the question',q=f'You need {n(4,"How many parts are in your bar?")} vases.')],
  bar('bar','b472',WP,[[32,'32',1]]+PCS(8,'8',2,6),[[0],rg(1,4)],['The whole is all of the roses.','Lay strips of 8 until they are as long as the 32 strip.']),['The whole is 32.','Count by 8s until you get to 32.'],'barpw','hazel','I don\u2019t know how many 8s I need until the bars match.','<b>32 ÷ 8 = 4.</b> You need 4 vases.'),
 ('Money for a Gift','<b>5 friends</b> buy a gift that costs <b>$45</b>. They each pay the same amount. How much does each friend pay?','Paper strips. Some strips have a ? because you don\u2019t know that number yet.',[
   step('Build the bar model','Lay the whole. Then lay one part for each friend. '+BARC,need='bar',cue=s0),
   step('Write the equation',q=f'45 ÷ {n(5,"How many friends are there?")} = ?  Think: 5 × ? = {n(45,"What is the whole?")}'),
   step('Answer the question',q=f'Each friend pays ${n(9,"5 times what is 45?")}.')],
  bar('bar','b473',WP,[[45,'$45',1]]+PCS(9,'?',0,5)+PCS(5,'$5',2,2),[[0],rg(1,5)],['The gift costs $45.','There are 5 friends. You don\u2019t know how much each one pays.']),['The 5 is a number of friends. It isn\u2019t $5.','How many equal parts does the bar need?'],'barpw','felix','I ask, "5 what?" It\u2019s 5 friends, so I need 5 parts.','<b>45 ÷ 5 = 9.</b> Each friend pays $9.'),
 ('A Photo Book','A photo book has <b>7 pages</b>. Each page holds <b>10 photos</b>. How many photos can the book hold?','Paper strips for a bar model.',[
   step('Build the bar model','Show every page. Then show the whole. '+BARC,need='bar',cue=s0),
   step('Write the equation',q=f'{n(7,"How many pages?")} × {n(10,"How many photos on each page?")} = ?'),
   step('Answer the question',q=f'The book can hold {n(70,"7 tens.")} photos.')],
  bar('bar','b474',WP,[[70,'?',0]]+PCS(10,'10',2,8)+[[7,'7',3]],[[0],rg(1,7)],['You don\u2019t know how many photos there are in all.','There are 7 pages, with 10 photos on each page.']),['Each part is one page.','Count by 10s.'],'barpw','cora','I read my answer back into the story: "7 pages of 10 photos is 70 photos."','<b>7 × 10 = 70</b>'),
 ('On Your Own: Which One?','Don\u2019t solve these stories. Just decide if you would multiply or divide.','Four stories and two trays.',[
   step('Sort the stories','Ask, "Do I know how many in all?" '+SOR,need='sort',cue=cw),
   step('Tell how you know',**wr('w-which','Which One?','I multiply when … I divide when …','How can you tell if a story needs × or ÷?',['how many in all','equal groups']))],
  trays('sort','t475',['Multiply','Divide'],['9 bags have 6 rolls each. How many rolls?','50 seats are in rows of 10. How many rows?','4 dogs eat 2 cups each. How many cups?','14 socks are in 7 drawers equally. How many in each?'],[0,1,0,1],['You don\u2019t know how many rolls there are in all.','You know there are 50 seats in all.','You don\u2019t know how many cups there are in all.','You know there are 14 socks in all.']),['Find the question at the end of the story.','Is it asking for the whole?'],'barpw','atlas','I underline the question. Then I look for the whole.',''),
 ('On Your Own: Your Story','Here is an equation: <b>36 ÷ 9 = ?</b>','Paper strips for a bar model.',[
   step('Build the bar model','Lay the whole. Then lay strips of 9 until they are as long as the whole. '+BARC,need='bar',cue=s0),
   step('Solve it',q=f'36 ÷ 9 = {n(4,"9, 18, 27, 36.")}'),
   step('Write a story',**wr('w-bar','Your Story','There are 36 … 9 go in each …','Write a story for this bar model. End with a question.',['36 in all','groups of 9','a question']))],
  bar('bar','b476',WP,[[36,'36',1]]+PCS(9,'9',2,6),[[0],rg(1,4)],['The whole is 36.','Lay strips of 9 until they are as long as the 36 strip.']),['36 is how many in all.','What could come in groups of 9?'],'barpw','hazel','Baseball teams have 9 players on the field!','<b>36 ÷ 9 = 4</b>'),
 ('Spider Legs','A spider has <b>8 legs</b>. How many legs do <b>8 spiders</b> have?','Paper strips for a bar model.',[
   step('Build the bar model','Lay one part for each spider. Then show the whole. '+BARC,need='bar',cue=s0),
   step('Answer the question',q=f'8 × 8 = {n(64,"4 × 8 is 32. Double it.")} legs')],
  bar('bar','b477',WP,[[64,'?',0]]+PCS(8,'8',2,9),[[0],rg(1,8)],['You don\u2019t know how many legs there are in all.','There are 8 spiders. Each one has 8 legs.']),['Each part is one spider.','8 × 5 is 40, and 8 × 3 is 24.'],'barpw','felix','I split it: 40 and 24.',''),
 ('Tia Picked ×','<b>21 markers</b> go in boxes. Each box holds <b>7</b>. How many boxes? Tia wrote, "21 × 7 = <b>147</b> boxes." Is she right?','Paper strips for a bar model.',[
   step('Build the bar model','Lay the whole. Then lay strips of 7 until they are as long as the whole. '+BARC,need='bar',cue=s0),
   step('Write the right equation',q=f'21 ÷ 7 = {n(3,"7, 14, 21.")} boxes'),
   step('Help Tia',**wr('w-tia','Tia Picked ×','Tia, 21 is … so you need to …','Tell Tia how she could know that 147 boxes is too many.',['what the 21 means','why you divide']))],
  bar('bar','b478',WP,[[21,'21',1]]+PCS(7,'7',2,5),[[0],rg(1,3)],['The whole is 21 markers.','Lay strips of 7 until they are as long as the 21 strip.']),['There are only 21 markers. Could they fill 147 boxes?','21 is how many in all.'],'barpw','cora','I ask if my answer makes sense before I turn it in.','<b>21 ÷ 7 = 3.</b> Tia knew the whole, so she needed to divide.')],
 check=['I can build a bar model with equal parts.','I can tell if I need to multiply or divide.','My answer makes sense in the story.'],nexth='Word Problems, Part 2',nextp='Next time you will compare two amounts. One will be 3 or 4 times as many as the other.',
 lv=['Multiply or divide? Let the bar tell you.',"A farmer has fifty-four eggs. He puts nine eggs in each basket. How many baskets does he need?\nFirst, what do we know? We know how many eggs there are in all. That is the whole. Draw a long bar, and write fifty-four.\nWe also know that nine eggs go in each basket. So each part is nine.\nWhat don't we know? We don't know how many parts there are. We know the whole, so we divide. Fifty-four divided by nine.\nThink about multiplication. Nine times what is fifty-four? Nine times six is fifty-four. He needs six baskets.\nNow here is a different story. A farmer has six baskets, with nine eggs in each one. How many eggs? This time we know the parts, but we don't know the whole. So we multiply.\nWatch out! Don't just grab two numbers and multiply them. Find the whole first. If you know it, divide. If you don't, multiply.",'Find the whole, build the bar, and then choose. Your turn!'],
 kw=['bar model','whole'],
 gl=[('bar model','A picture that uses bars to show a whole and its parts.',0,['bar models']),('whole','How many there are in all.',1,[]),('multiply','To put equal groups together.',0,[]),('divide','To break an amount into equal groups.',0,[])])
# ───────────── 3.04.08
UN='1 unit'
def cmpb(a,ka,b,kb,lab='?',alt='Two bars to compare'): return pbar([(a,[(1,lab,2)]*ka),(b,[(1,lab,3)]*kb)],alt)
L['3.04.08']=dict(id='3.04.08',title='Word Problems, Part 2',place='Versailles, France · about 1695',art=ORA,detail=dCON,std=SW+'<br>'+A23,
 eq='What does "3 times as many" look like?',eqpic=cmpb('Kim',1,'Leo',3,'1 unit','Kim has 1 unit and Leo has 3 units'),eqline='Leo has <b>3 times as many</b> as Kim. Find <b>1 unit</b> first.',
 objs=['Show "times as many" with equal units.','Find the value of 1 unit.','Use 1 unit to find everything else.'],
 film='How Many Times as Tall?',arth='A big tree and a little bush',today='you can compare two amounts by counting equal units.',
 notes='Students build two bars out of equal units and find 1 unit. Stress <b>count the units that match the number you know</b>. "In all" means count the units in both bars. "More than" means count only the extra units. Watch for students who divide by the "times" number every time (30 ÷ 4 when there are 5 units).',
 ft='Times 6',facts=X(6,[4,3,8,5,7,9,2,6,10,1]),
 rk='Remember from the last lesson',rh='Equal parts',rok='Yes! Each part is worth the same amount.',rb=f'<div class="sb-q">4 equal parts make 28. Each part is {n(7,"4 times what is 28?")}. &nbsp; 3 of those parts make {n(21,"7 and 7 and 7.")}.</div>',
 vid='Find One Unit',
 scr=["Look at the big orange tree by the pool. Now look at the little pointed bushes near it. If you stacked up the little bushes, how many would it take to be as tall as the tree? That is a new way to compare. You don't say how much taller. You say how many times as tall.",
  'A little bush is two feet tall. A tree is four times as tall. Build a bar for each one.',
  'The tree is four units, and each unit is two feet. Four times two is eight feet.',
  'Welcome to the Lesson. Build both bars with equal units. Then find out what one unit is worth. After that, you can find anything.',
  'Two jobs. First, you know how many more there are. Then you know the bigger amount.',
  'Now you try. Count the units in some stories. Then find out how old a turtle is.',
  'Last stop. Find out how many cards two friends have. Then help Ned, who counted the wrong units.',
  'You can compare with units now. Next time, you will solve problems with two steps, and finish the whole chapter!'],
 learn=card('Learn','When you know how many in all','<p style="margin:0">Bo has 3 times as many shells as Ana. They have 20 shells in all. How many does each one have?</p>'+cmpb('Ana',1,'Bo',3,'1 unit','Ana has 1 unit and Bo has 3 units')+tr(['There are 4 units in all.','4 units = 20, so 1 unit = 20 ÷ 4 = <b>5</b>.','Ana has 5. Bo has 3 × 5 = 15.','Check: 5 + 15 = 20']))
  +card('Learn','Which units do I count?',ways([('"In all"','Count the units in both bars.'),('"How many more"','Count only the extra units.'),('"Bo has 15"','Count only Bo\u2019s units.')]))
  +crew('How do you start?','I draw the smaller one first. It is always 1 unit.','I write the number I know next to the units it matches.','I find 1 unit before I do anything else.','I put my answers back in the story to check.'),
 jobs=[
 ('Think: The Bush and the Tree','A bush is <b>2 feet</b> tall. A tree is <b>4 times as tall</b> as the bush. How tall is the tree?','Two rows, one for the bush and one for the tree. Each strip is 2 feet.',[
   step('Build both bars','Lay <b>1</b> strip for the bush. How many strips does the tree need? '+BARC,need='bar',cue=s0),
   step('Find the tree',q=f'The tree is {n(4,"4 times as tall means 4 strips.")} units. 4 × 2 = {n(8,"2, 4, 6, 8.")} feet')],
  bar('bar','b481',['Bush','Tree'],PCS(2,'2 feet',2,7),[[0],rg(1,4)],['The bush is 2 feet tall. That is 1 strip.','The tree is 4 times as tall as the bush.'],ok='The tree is 4 times as tall.'),['"4 times as tall" means 4 of the bush.','Count the strips in the tree row by 2s.'],'barcmp','atlas','I picture 4 bushes stacked on top of each other.','<b>4 × 2 = 8.</b> The tree is 8 feet tall.'),
 ('Your Turn: Shells','Bo has <b>3 times as many</b> shells as Ana. They have <b>20 shells in all</b>. How many shells does each one have?','Strips that are all the same size. Each strip is 1 unit.',[
   step('Build both bars','Lay the units for Ana and for Bo. '+BARC,need='bar',cue=s0),
   step('Count the units',q=f'There are {n(4,"Count the strips in both rows.")} units in all. 4 units = {n(20,"How many shells do they have in all?")}'),
   step('Find 1 unit',q=f'20 ÷ 4 = {n(5,"4 times what is 20?")}'),
   step('Answer the question',q=f'Ana has {n(5,"Ana has 1 unit.")} shells. Bo has {n(15,"Bo has 3 units. 3 × 5.")} shells.')],
  bar('bar','b482',['Ana','Bo'],PCS(5,UN,2,6),[[0],rg(1,3)],['Ana has fewer. She gets 1 unit.','Bo has 3 times as many as Ana.'],ok='Bo has 3 units for Ana\u2019s 1 unit.'),['Ana is 1 unit. Bo is 3 units.','"In all" means both rows.','5 + 15 should make 20.'],'barcmp','hazel','I write "20" across both bars so I remember it goes with all 4 units.','<b>Ana has 5 shells, and Bo has 15.</b>'),
 ('How Many More?','A farm has <b>4 times as many</b> hens as ducks. It has <b>21 more</b> hens than ducks. How many ducks are there? How many hens?','Strips that are all the same size.',[
   step('Build both bars','Lay the units for the ducks and for the hens. '+BARC,need='bar',cue=s0),
   step('Count the extra units',q=f'The hens have {n(3,"Look at the part of the hen bar that sticks out past the ducks.")} more units than the ducks. 3 units = {n(21,"How many more hens are there?")}'),
   step('Find 1 unit',q=f'21 ÷ 3 = {n(7,"3 times what is 21?")}'),
   step('Answer the question',q=f'There are {n(7,"The ducks are 1 unit.")} ducks and {n(28,"The hens are 4 units. 4 × 7.")} hens.')],
  bar('bar','b483',['Ducks','Hens'],PCS(7,UN,2,7),[[0],rg(1,4)],['There are fewer ducks. They get 1 unit.','There are 4 times as many hens as ducks.'],ok='The hens have 4 units for the ducks\u2019 1 unit.'),['The first hen unit matches the ducks.','21 is only the extra part.','Check: 28 \u2212 7 should be 21.'],'barcmp','cora','"More" is the part that sticks out. That\u2019s 3 units, not 4.','<b>There are 7 ducks and 28 hens.</b>'),
 ('You Know the Big One','Lee read <b>45 pages</b>. That is <b>5 times as many</b> pages as Mo read. How many pages did Mo read?','Strips that are all the same size.',[
   step('Build both bars','Who read fewer pages? Lay the units. '+BARC,need='bar',cue=s0),
   step('Find 1 unit',q=f'Lee\u2019s {n(5,"Count the units in the Lee row.")} units = 45. So 1 unit = 45 ÷ 5 = {n(9,"5 times what is 45?")}'),
   step('Answer the question',q=f'Mo read {n(9,"Mo is 1 unit.")} pages.')],
  bar('bar','b484',['Mo','Lee'],PCS(9,UN,2,8),[[0],rg(1,5)],['Mo read fewer pages. That is 1 unit.','Lee read 5 times as many as Mo.'],ok='Lee has 5 units for Mo\u2019s 1 unit.'),['Lee read more, so Lee has more units.','45 goes with only Lee\u2019s units.'],'barcmp','felix','I see "times," but I need to divide. The bars tell me why.','<b>45 ÷ 5 = 9.</b> Mo read 9 pages.'),
 ('On Your Own: Count the Units','Which units go with the number in the story?','Four stories and two trays. Picture the bars, or draw them.',[
   step('Sort the stories','How many units equal the number at the end? '+SOR,need='sort',cue=cw),
   step('Solve one',q=f'Look at the last card. 32 is 4 units, so 1 unit is {n(8,"32 ÷ 4.")}. Gia has {n(40,"Gia has 5 units.")}.')],
  trays('sort','t485',['3 units','4 units'],['Ali has 3 times as many as Eve. They have 40 in all.','Ty has 4 times as many as Jen. Ty has 30 more.','Max has 2 times as many as Ivy. They have 27 in all.','Gia has 5 times as many as Sam. Gia has 32 more.'],[1,0,0,1],['1 unit and 3 units. "In all" means both bars.','Ty has 4 units, and Jen has 1. How many extra units does Ty have?','1 unit and 2 units. "In all" means both bars.','Gia has 5 units, and Sam has 1. How many extra units does Gia have?']),['Draw 1 unit for the person who has less.','"In all" means add the units. "More" means only the extra ones.'],'barcmp','atlas','I draw a quick sketch for every one. It only takes a second.',''),
 ('On Your Own: An Old Turtle','A dog is <b>3 years old</b>. A turtle is <b>9 times as old</b> as the dog. How old is the turtle?','Strips that are 3 years long.',[
   step('Build both bars','Lay the strips for the dog and for the turtle. '+BARC,need='bar',cue=s0),
   step('Answer the question',q=f'9 × 3 = {n(27,"10 × 3 is 30. Take away one 3.")} years old'),
   step('Make one up',**wr('w-times','An Old Turtle','… has … times as many … as …','Write your own story with "times as many" or "times as old."',['two people or animals','the word "times"']))],
  bar('bar','b486',['Dog','Turtle'],PCS(3,'3',2,12),[[0],rg(1,9)],['The dog is 3 years old. That is 1 strip.','The turtle is 9 times as old as the dog.'],ok='The turtle has 9 units.'),['How many 3s does the turtle need?','Count by 3s.'],'barcmp','hazel','I don\u2019t add 9. "9 times as old" means nine 3s.','<b>The turtle is 27 years old.</b>'),
 ('Game Cards','Raj has <b>2 times as many</b> game cards as Uma. They have <b>24 cards in all</b>. How many cards does each one have?','Strips that are all the same size.',[
   step('Build both bars','Lay the units for Uma and for Raj. '+BARC,need='bar',cue=s0),
   step('Find 1 unit',q=f'{n(3,"Count the units in both rows.")} units = 24. So 1 unit = {n(8,"3 times what is 24?")}'),
   step('Answer the question',q=f'Uma has {n(8,"Uma has 1 unit.")} cards. Raj has {n(16,"Raj has 2 units.")} cards.')],
  bar('bar','b487',['Uma','Raj'],PCS(8,UN,2,5),[[0],rg(1,2)],['Uma has fewer cards. She gets 1 unit.','Raj has 2 times as many as Uma.'],ok='Raj has 2 units for Uma\u2019s 1 unit.'),['How many units are there in both rows?','8 + 16 should make 24.'],'barcmp','cora','I check both clues. Is 16 two times 8? Is 8 + 16 = 24?',''),
 ('Ned Counted the Wrong Units','A coat costs <b>4 times as much</b> as a hat. They cost <b>$30 in all</b>. Ned wrote, "30 ÷ <b>4</b>. It doesn\u2019t come out even!" What did he do wrong?','Strips that are all the same size.',[
   step('Build both bars','Lay the units for the hat and for the coat. '+BARC,need='bar',cue=s0),
   step('Find 1 unit',q=f'There are {n(5,"Count the units in both rows.")} units in all. 30 ÷ 5 = {n(6,"5 times what is 30?")}'),
   step('Find both prices',q=f'The hat costs ${n(6,"The hat is 1 unit.")}. The coat costs ${n(24,"The coat is 4 units. 4 × 6.")}.'),
   step('Help Ned',**wr('w-ned','Ned Counted the Wrong Units','Ned, you forgot to count …','Why should Ned divide by 5 and not by 4?',['the units in both bars','the words "in all"']))],
  bar('bar','b488',['Hat','Coat'],PCS(6,UN,2,7),[[0],rg(1,4)],['The hat costs less. That is 1 unit.','The coat costs 4 times as much as the hat.'],ok='The coat has 4 units for the hat\u2019s 1 unit.'),['$30 is the hat and the coat together.','Did Ned count the unit for the hat?'],'barcmp','felix','"In all" means I count every unit I can see.','<b>The hat costs $6, and the coat costs $24.</b> Ned forgot the unit for the hat.')],
 check=['I can show "times as many" with units.','I count the units that match the number I know.','I find 1 unit first.'],nexth='2-Step Word Problems',nextp='Next time is the last lesson in this chapter. You will use everything you know to solve problems with two steps.',
 lv=['Find one unit, and you can find them all.',"Here is a story. A blue ribbon is five times as long as a red ribbon. Together they are forty-two inches long. How long is each ribbon?\nStart with the shorter one. The red ribbon is one unit. The blue ribbon is five times as long, so it is five units.\nThe story says together. So count the units in both bars. One and five. That is six units.\nSix units is forty-two inches. So one unit is forty-two divided by six. That is seven.\nThe red ribbon is one unit. It is seven inches long. The blue ribbon is five units. Five times seven is thirty-five inches.\nLet's check. Seven plus thirty-five is forty-two. And thirty-five is five times seven. Both clues work!\nWatch out! Don't divide by five just because the story says five times. Look at your bars. Forty-two goes with all six units.\nWhat if the story said the blue one is twenty-eight inches longer? Then you would count only the extra units.",'Draw the units. Find what one is worth. Then you can find the rest!'],
 kw=['unit','times as many'],
 gl=[('unit','One equal part in a bar model.',1,['units']),('times as many','A way to compare. 3 times as many means 3 equal groups of the other amount.',1,[]),('in all','Everything put together.',0,[])])
# ───────────── 3.04.09
RW=lambda a,b:[a,b]
L['3.04.09']=dict(id='3.04.09',title='2-Step Word Problems',place='Versailles, France · about 1695',art=ORA,detail=dSTA,std=SW,
 eq='How do you solve a problem with two steps?',eqpic=ways([('Step 1','Find what you need first.'),('Step 2','Use it to answer the question.')]),eqline='Ask: <b>What do I need to find first?</b>',
 objs=['Find the hidden question.','Decide if each step needs +, −, × or ÷.','Solve step 1, and then use it in step 2.'],
 film='Two Sets of Stairs',arth='First these stairs, then those',today='the answer to step 1 helps you with step 2.',
 notes='Students build bars for both steps, solve step 1, and use that answer in step 2. Stress <b>plan both steps before you start</b>. Watch for students who stop after step 1, or who use a number from the story when they need the answer from step 1.',
 ft='Unit 4 Fact Check',facts=[('4 × 6 =',24),('5 × 7 =',35),('8 × 3 =',24),('2 × 9 =',18),('10 × 4 =',40),('6 × 5 =',30),('3 × 8 =',24),('4 × 9 =',36),('5 × 6 =',30),('8 × 5 =',40),('2 × 7 =',14),('6 × 6 =',36),('10 × 8 =',80),('3 × 6 =',18),('4 × 4 =',16),('8 × 6 =',48),('5 × 9 =',45),('6 × 3 =',18),('2 × 8 =',16),('4 × 7 =',28)],
 rk='Remember from Unit 3',rh='The hidden question',rok='Yes! Today you will multiply and divide, too.',rb=f'<div class="sb-q">Ann has 12 pens. Joe has 3 fewer. Joe has {n(9,"12 take away 3.")} pens. Together they have {n(21,"12 and 9.")} pens.</div>',
 vid='Plan Two Steps',
 scr=["Look at the wide stone stairs in this painting. Some people are walking down. They go down one set of stairs and cross a flat part. Then they go down the next set. You can't get to the bottom without the first set! Two-step problems are the same. You have to do the first part first.",
  'There are five trays, with six plants in each tray. Then eight plants are sold. How many are left?',
  'First you found how many plants there were. Thirty. Then you took away eight. Twenty-two plants are left.',
  'Welcome to the Lesson. Plan both steps before you start. What do you need to find first? What will you do with it?',
  'Two jobs. In the first one, you multiply and then add. In the second one, you divide and then multiply.',
  'Now you try. Put some questions in order. Then spend some money at a book sale.',
  'Last stop. Count the pens that are left. Then help Owen, who skipped a step.',
  'You finished Chapter Four! You can multiply, divide, share leftovers, and solve long problems. The Summative is next. I know you can do it!'],
 learn=card('Learn','Plan it, then solve it','<p style="margin:0">14 red roses and 22 white roses go into 4 vases equally. How many roses go in each vase?</p>'+pbar([('Roses',[(14,'14 red',2),(22,'22 white',1)]),('Vases',[(9,'?',0)]*4)],'A bar with 14 red and 22 white, over four equal parts')+tr(['Step 1: How many roses are there? 14 + 22 = <b>36</b>','Step 2: How many in each vase? 36 ÷ 4 = <b>9</b>']))
  +card('Learn','Which operation?',ways([('Put together','Add.'),('Take away, or compare','Subtract.'),('Put equal groups together','Multiply.'),('Make equal groups','Divide.')]))
  +crew('What do you do with a long problem?','I read it two times. The second time, I build a bar.','I write "Step 1" and "Step 2" on my paper before I solve anything.','I ask what I can\u2019t answer yet. That tells me what to find first.','I write what each answer means, so I don\u2019t stop too soon.'),
 jobs=[
 ('Think: Plants for Sale','A garden shop has <b>5 trays</b> of plants. Each tray has <b>6 plants</b>. The shop sells <b>8 plants</b>. How many plants are left?','Two rows of paper strips. The top row shows the trays. The bottom row shows what happened to the plants.',[
   step('Build the bars','Show the 5 trays. Then show the plants that were sold and the plants that are left. '+BARC,need='bar',cue=s0),
   step('Step 1: How many plants were there?',q=f'5 × 6 = {n(30,"Count by 5s, six times.")} plants'),
   step('Step 2: How many are left?',q=f'30 \u2212 8 = {n(22,"30 take away 10 is 20. You took away 2 too many.")} plants')],
  bar('bar','b491',['Trays','Plants'],PCS(6,'6',2,6)+[[8,'8 sold',3],[22,'?',0]],[rg(0,5),[6,7]],['There are 5 trays with 6 plants in each one.','8 plants were sold. You don\u2019t know how many are left.'],ok='Both rows show the same plants.'),['Can you find how many are left before you know how many there were?','Step 1 puts equal groups together.'],'barpw','atlas','I can\u2019t take away 8 until I know what to take it from.','<b>22 plants are left.</b>'),
 ('Your Turn: Roses in Vases','<b>14 red roses</b> and <b>22 white roses</b> go into <b>4 vases</b> equally. How many roses go in each vase?','Two rows of paper strips. The top row shows the roses. The bottom row shows the vases.',[
   step('Build the bars','Show the red and white roses. Then show the 4 equal vases. '+BARC,need='bar',cue=s0),
   step('Step 1: How many roses are there?',q=f'14 + 22 = {n(36,"10 and 20 is 30. 4 and 2 is 6.")} roses'),
   step('Step 2: How many go in each vase?',q=f'{n(36,"Use your answer from step 1.")} ÷ 4 = {n(9,"4 times what is 36?")} roses')],
  bar('bar','b492',['Roses','Vases'],[[14,'14 red',2],[22,'22 white',1]]+PCS(9,'?',0,4)+[[4,'4',3]],[[0,1],rg(2,4)],['There are red roses and white roses.','There are 4 vases. You don\u2019t know how many roses go in each one.'],ok='Both rows show the same roses.'),['The vases hold all of the roses, so find that first.','4 × 9 = ?'],'barpw','hazel','Red and white don\u2019t matter once I know there are 36.','<b>9 roses go in each vase.</b>'),
 ('Bags of Oranges','Kai has <b>3 bags</b> with <b>9 oranges</b> in each bag. He also has <b>5 oranges</b> in a bowl. How many oranges does he have in all?','Two rows of paper strips.',[
   step('Build the bars','Show the bags and the bowl in the top row. Show how many in all in the bottom row. '+BARC,need='bar',cue=s0),
   step('Step 1: How many are in the bags?',q=f'3 × 9 = {n(27,"9 and 9 is 18. Then 9 more.")} oranges'),
   step('Step 2: How many in all?',q=f'27 + {n(5,"How many are in the bowl?")} = {n(32,"27 and 3 is 30. Then 2 more.")} oranges')],
  bar('bar','b493',['Parts','In all'],PCS(9,'9',2,4)+[[5,'5',3],[32,'?',0]],[[0,1,2,4],[5]],['There are 3 bags of 9, and then 5 more in a bowl.','You don\u2019t know how many there are in all.'],ok='The parts and the whole match.'),['The 5 oranges aren\u2019t in a bag.','Don\u2019t multiply the 5.'],'barpw','cora','Only the bags are equal groups. The bowl is extra, so I add it.','<b>Kai has 32 oranges.</b>'),
 ('Muffin Money','A baker has <b>32 muffins</b>. She packs <b>4</b> in each box. She sells each box for <b>$3</b>. How much money does she get if she sells every box?','Paper strips for step 1.',[
   step('Build the bar model','Lay the whole. Then lay strips of 4 until they are as long as the whole. '+BARC,need='bar',cue=s0),
   step('Step 1: How many boxes are there?',q=f'32 ÷ 4 = {n(8,"How many 4s did you lay?")} boxes'),
   step('Step 2: How much money does she get?',q=f'8 × $3 = ${n(24,"3, 6, 9, … Count by 3s, eight times.")}')],
  bar('bar','b494',WP,[[32,'32',1]]+PCS(4,'4',2,10),[[0],rg(1,8)],['The whole is 32 muffins.','Lay strips of 4 until they are as long as the 32 strip.']),['She sells boxes, not muffins. What do you need to know first?','$3 for each box. How many boxes?'],'barpw','felix','The $3 goes with a box. So I had better count boxes.','<b>She gets $24.</b>'),
 ('On Your Own: First or Last?','<b>Story 1:</b> 6 kids each pick 7 apples. They use 12 apples for a pie. How many are left?<br><b>Story 2:</b> A rope is 50 feet long. 10 feet are cut off. The rest is cut into 5 equal pieces. How long is each piece?','Four questions and three trays. You don\u2019t have to solve the stories.',[
   step('Sort the questions','What do you need to find <b>first</b> in each story? '+SOR,need='sort',cue=cw),
   step('Make one up',**wr('w-two','First or Last?','First … Then … How many …?','Write a story with two steps. What is the hidden question?',['two steps','a question','what you find first']))],
  trays('sort','t495',['Story 1: find this first','Story 2: find this first','Find this last'],['How many apples are left?','How much rope is left after the first cut?','How many apples did they pick?','How long is each piece?'],[2,1,0,2],['This is the question the story asks.','You need this before you can make 5 equal pieces.','You need this before you can take 12 away.','This is the question the story asks.']),['The question at the end of the story is always the last one.','What can\u2019t you do yet? What do you need for it?'],'barpw','atlas','The hidden question never has a question mark in the story. I have to find it.',''),
 ('On Your Own: The Book Sale','Nia has <b>$50</b>. She buys <b>6 books</b>. Each book costs <b>$4</b>. How much money does she have left?','Two rows of paper strips.',[
   step('Build the bars','Show Nia\u2019s money. Then show the 6 books and the money she has left. '+BARC,need='bar',cue=s0),
   step('Step 1: How much did the books cost?',q=f'6 × $4 = ${n(24,"4, 8, 12, 16, 20, …")}'),
   step('Step 2: How much is left?',q=f'$50 \u2212 ${n(24,"Use your answer from step 1.")} = ${n(26,"50 take away 20 is 30. Then take away 4.")}')],
  bar('bar','b496',['Money','Books'],[[50,'$50',1]]+PCS(4,'$4',2,7)+[[26,'?',0]],[[0],rg(1,6)+[8]],['Nia starts with $50.','She buys 6 books for $4 each. You don\u2019t know what is left.'],ok='The books and the money left match her $50.'),['She didn\u2019t spend just $4.','Find what all 6 books cost first.'],'barpw','cora','I check by adding: $24 + $26 = $50.','<b>Nia has $26 left.</b>'),
 ('Boxes of Pens','A school has <b>7 boxes</b> of pens. Each box has <b>10 pens</b>. The teachers take <b>24 pens</b>. How many pens are left?','Two rows of paper strips.',[
   step('Build the bars','Show the boxes. Then show the pens they took and the pens that are left. '+BARC,need='bar',cue=s0),
   step('Step 1',q=f'{n(7,"How many boxes?")} × 10 = {n(70,"7 tens.")} pens'),
   step('Step 2',q=f'70 \u2212 24 = {n(46,"70 take away 20 is 50. Then take away 4.")} pens are left')],
  bar('bar','b497',['Boxes','Pens'],PCS(10,'10',2,8)+[[24,'24',3],[46,'?',0]],[rg(0,7),[8,9]],['There are 7 boxes with 10 pens in each one.','They took 24 pens. You don\u2019t know how many are left.'],ok='Both rows show the same pens.'),['How many pens were there to start?','Step 2 takes some away.'],'barpw','hazel','46 is less than 70, so it makes sense.',''),
 ('Owen Skipped a Step','A cook has <b>40 eggs</b>. She uses <b>19</b> of them. She puts the rest in <b>3 bowls</b> equally. How many eggs are in each bowl? Owen wrote, "<b>40 ÷ 3</b>." What did he forget?','Two rows of paper strips.',[
   step('Build the bars','Show all of the eggs. Then show the eggs she used and the 3 equal bowls. '+BARC,need='bar',cue=s0),
   step('Do the step Owen skipped',q=f'40 \u2212 19 = {n(21,"40 take away 20 is 20. You took away 1 too many.")} eggs are left'),
   step('Finish the problem',q=f'21 ÷ 3 = {n(7,"3 times what is 21?")} eggs in each bowl'),
   step('Help Owen',**wr('w-owen','Owen Skipped a Step','Owen, before you divide, you need to …','Tell Owen what he skipped. Why does it matter?',['the 19 eggs','what goes in the bowls']))],
  bar('bar','b498',['Eggs','Used, bowls'],[[40,'40',1],[19,'19 used',3]]+PCS(7,'?',0,3)+[[3,'3',2]],[[0],[1,2,3,4]],['There are 40 eggs in all.','She used 19 eggs. The rest go in 3 bowls. You don\u2019t know how many are in each one.'],ok='Both rows show the same eggs.'),['Do all 40 eggs go in the bowls?','Find how many are left first.'],'barpw','felix','"The rest" is a clue. It means something was taken away first.','<b>There are 7 eggs in each bowl.</b> Owen forgot to take away the 19 eggs she used.')],
 check=['I plan both steps before I start.','I use my step 1 answer in step 2.','I read the question again at the end.'],nexth='Chapter 4 Summative, then Chapter 5',nextp='You will show everything you learned about multiplying and dividing. Then you will multiply bigger numbers.',
 lv=['There are two steps here. Which one comes first?',"Here is a story. A class makes eight necklaces. Each necklace needs five beads. They started with sixty beads. How many beads are left?\nWe want to know how many are left. Can we find that yet? No. We don't know how many beads they used. That is the hidden question.\nLet's plan. Step one, find how many beads they used. Step two, take that away from sixty.\nStep one. There are eight necklaces, with five beads on each one. Those are equal groups, so multiply. Eight times five is forty. They used forty beads.\nStep two. Sixty minus forty is twenty. There are twenty beads left.\nDoes that make sense? Forty beads that they used, and twenty that are left. That makes sixty. Yes!\nWatch out! Forty is not the answer. It was only step one. And don't take away eight or five. Those are not the number of beads they used.\nAlways read the question one more time before you stop.",'Plan two steps, solve them in order, and check. You are ready!'],
 kw=['step','plan'],
 gl=[('hidden question','A question you need to answer first, even though the problem does not ask it.',0,['hidden questions']),('plan','To decide what you will do before you start.',1,[]),('equal groups','Groups that all have the same number.',0,[])])
SLUG={'3.04.01':'looking-back-at-multiplication','3.04.02':'strategies-for-finding-the-product','3.04.03':'looking-back-at-division','3.04.04':'multiplying-and-dividing-with-0-and-1','3.04.05':'division-with-remainders','3.04.06':'odd-and-even-numbers','3.04.07':'word-problems-part-1','3.04.08':'word-problems-part-2','3.04.09':'two-step-word-problems'}
if __name__=='__main__':
    import re
    ch1kit.CH.update(U4)
    for u,d in L.items():
        open('src/lesson-%s.html'%u.replace('.','-'),'w').write(page(d))
        o=sum(map(len,d['scr'])); lv=sum(len(x.replace('\n',' ')) for x in d['lv']); kw=len('. '.join(k.capitalize() for k in d['kw'])+'.')
        print(u,'opti',o,'learn',lv,'kw',kw,'total',o+lv+kw)
    b=open('build.py').read(); b=re.sub(r"(?m)^ '3\.04\.\d\d':.*\n","",b); rows=''
    for u,d in L.items():
        g=[dict(t=a,d=x,**({'key':True} if k else {}),**({'alt':al} if al else {})) for a,x,k,al in d['gl']]
        rows+=" '%s': dict(page='math-lesson-%s-%s.html', title=%r, video='g3math-04-%s-learn', music='pachelbel-canon-macleod.mp3', hands=True, audioReady=False, glossary=%r),\n"%(u,u.replace('.','-'),SLUG[u],d['title'],u[-2:],g)
    b=b.replace("\nL = {\n","\nL = {\n"+rows,1); open('build.py','w').write(b)
