# warm15: add the Chapter 15 Warm-Up film scenes (3.15.01-04) and cue words to tools/storybook/warm/warm.html,
# and load ../money-draw.js (the Coins & Bills pictures).   python3 warm15.py tools/storybook/warm/warm.html
import sys
p = sys.argv[1]; s = open(p, encoding='utf8').read()
if "SC['3.15.01']=function" in s:
    print('already'); sys.exit()
SCENE = r"""
// ───────── Chapter 15 · The First Mint (Philadelphia, 1792–1795) ─────────
var HD15='CHAPTER 15 · THE FIRST MINT';
function coinPhoto(src,x,y,w,h,op,cap){pic(src,x,y,w,h,1,.5,.5,op);if(cap)label(x+w/2,y+h+62,cap,op,null,24);}
SC['3.15.01']=function(t,K){
  if(t<K.law-0.3){head('','');owl(1000,380,150,t);book(t,0.1,'sb-highstreet-plate.jpg','CHAPTER 15 · LESSON 1','Dollars and Cents','Philadelphia, 1792');return;}
  if(t<K.mint-0.3){head(HD15,'A brand new law');owl(null);var o=fade(t,K.law-0.3,K.mint-0.3);
    S('text',{x:640,y:200,'text-anchor':'middle','font-family':'Georgia,serif','font-size':40,'font-weight':700,fill:BROWN,opacity:o,text:'The Coinage Act, 1792'});
    mBill(400,380,1,o,1.6);S('text',{x:640,y:400,'text-anchor':'middle','font-size':80,'font-weight':900,fill:GOLD,opacity:o,text:'='});
    S('text',{x:880,y:408,'text-anchor':'middle','font-size':84,'font-weight':900,fill:NAVY,opacity:o*ramp(t,K.hund-0.2,0.5),text:'100¢'});
    label(640,560,'1 dollar is 100 cents',ramp(t,K.hund,0.5)*o,GREEN,30);return;}
  if(t<K.box-0.3){head(HD15,'The first United States Mint');owl(null);var o2=fade(t,K.mint-0.3,K.box-0.3);
    if(t<K.copper-0.3)pic('sb-highstreet-plate.jpg',300,110,680,440,1+0.03*(t-K.mint),.5,.4,o2);
    else{coinPhoto('sb-mint-cent-1793.jpg',90,170,320,200,ramp(t,K.copper-0.3,0.5)*o2,'copper cent');
      coinPhoto('sb-mint-disme-1792.jpg',480,170,320,200,ramp(t,K.dimes-0.3,0.5)*o2,'silver dime');
      coinPhoto('sb-mint-dollar-1795.jpg',870,170,320,200,ramp(t,K.dollars-0.3,0.5)*o2,'silver dollar');}
    return;}
  head(HD15,'A money box to count');owl(null);var o3=ramp(t,K.box-0.3,0.5);
  var Z=mMat(140,130,1000,360,o3);
  var b=ramp(t,K.bills-0.3,0.6),c=ramp(t,K.coins-0.3,0.6);
  mBill(mLerp(640,280,b),mLerp(560,240,b),5,o3,0.8);mBill(mLerp(640,440,b),mLerp(560,240,b),1,o3,0.8);
  [25,10,5,1].forEach(function(v,i){mCoin(mLerp(700,Z.C.x+70+i*80,c),mLerp(560,240,c),v,o3,1);});
  if(t>=K.bills)label(Z.D.x+Z.D.w/2,420,'bills are dollars',ramp(t,K.bills,0.4),GREEN,26);
  if(t>=K.coins)label(Z.C.x+Z.C.w/2,420,'coins are cents',ramp(t,K.coins,0.4),'#5B6478',26);
  if(t>=K.dot-0.3){var d=ramp(t,K.dot-0.3,0.5);S('circle',{cx:Z.D.x+Z.D.w+6,cy:470,r:16,fill:'#C9A227',opacity:d});
    label(640,580,'the dot keeps dollars and cents apart',d,BROWN,28);}
};
SC['3.15.02']=function(t,K){
  if(t<K.eagle-0.3){head('','');owl(1000,380,150,t);book(t,0.1,'sb-highstreet-plate.jpg','CHAPTER 15 · LESSON 2','Making $10','Philadelphia, 1795');return;}
  if(t<K.saved-0.3){head(HD15,'A gold eagle');owl(null);var o=fade(t,K.eagle-0.3,K.saved-0.3);
    if(t<K.silver-0.3){pic('sb-mint-eagle-1795.jpg',230,120,820,420,1+0.02*(t-K.eagle),.5,.5,o);
      if(t>=K.worth-0.2)label(640,600,'1 eagle = $10',ramp(t,K.worth-0.2,0.4)*o,GREEN,32);}
    else{var so=ramp(t,K.silver-0.3,0.5)*o;for(var i=0;i<10;i++){pic('sb-mint-dollar-1795.jpg',110+(i%5)*220,140+Math.floor(i/5)*190,180,120,1,.25,.5,so*ramp(t,K.silver-0.3+i*0.08,0.3));}
      label(640,600,'as much as 10 silver dollars',so,GREEN,30);}
    return;}
  head(HD15,'Count up to $10');owl(null);var o2=ramp(t,K.saved-0.3,0.5);
  var X=function(v){return 150+(v-2.9)*137;};  // a picture, not a price
  var marks=[{x:X(2.9),lab:'my money',col:'#7C3A16'},{x:X(4),lab:'next dollar',col:'#B8860B',op:ramp(t,K.next,0.4)},{x:X(10),lab:'$10',col:GREEN,op:ramp(t,K.ten-0.3,0.4)}];
  var hops=[{a:X(2.9),b:X(4),lab:'coins',k:ramp(t,K.next,0.8)}];
  for(var j=0;j<6;j++)hops.push({a:X(4+j),b:X(5+j),lab:j===2?'+$1 each':'',k:ramp(t,K.then+0.2+j*0.45,0.45)});
  mLine(110,1170,420,marks,hops,o2);
  if(t>=K.count)label(640,180,'next whole dollar first, then the dollars',ramp(t,K.count,0.4),BROWN,28);
};
SC['3.15.03']=function(t,K){
  if(t<K.market-0.3){head('','');owl(1000,380,150,t);book(t,0.1,'sb-highstreet-plate.jpg','CHAPTER 15 · LESSON 3','Adding Money','Philadelphia, 1795');return;}
  if(t<K.add-0.3){head(HD15,'The High Street Market');owl(null);var o=fade(t,K.market-0.3,K.add-0.3);
    pic('sb-highstreet-full.jpg',180,100,920,440,1+0.04*(t-K.market),.5,.45,o);
    if(t>=K.sheds-0.2&&t<K.bread-0.3)label(640,170,'market sheds down the middle of the street',fade(t,K.sheds-0.2,K.bread-0.3)*o,BROWN,26);
    [['bread',K.bread],['cheese',K.cheese],['eggs',K.eggs],['jam',K.jam]].forEach(function(f,i){if(t>=f[1]-0.2)label(260+i*250,160,f[0],ramp(t,f[1]-0.2,0.3)*o,GREEN,30);});
    return;}
  head(HD15,'Add the prices');owl(null);var o2=ramp(t,K.add-0.3,0.5);
  var Z=mMat(140,130,1000,360,o2);
  var d=ramp(t,K.dwd-0.3,0.6);
  mBill(mLerp(400,260,d),mLerp(560,230,d),1,o2,0.8);mBill(mLerp(500,420,d),mLerp(560,230,d),1,o2,0.8);
  var rOn=ramp(t,K.reach-0.4,0.4),tr=ramp(t,K.trade-0.2,0.8);
  mRing(Z.C.x+18,Z.C.y+44,500,130,'$1 RING',t>=K.reach&&tr<1,rOn*(1-tr)*o2);
  for(var i=0;i<4;i++){var c=ramp(t,K.cwc-0.3+i*0.15,0.5),r=ramp(t,K.reach+i*0.2,0.5);
    var x=mLerp(Z.C.x+90+i*90,Z.C.x+110+i*90,r),y=mLerp(330,Z.C.y+110,r);
    if(tr<1)mCoin(mLerp(x,340,tr),mLerp(y,330,tr),25,o2*c*(1-tr),1);}
  if(tr>0)mBill(340,330,1,tr*o2,0.8);
  if(t>=K.dwd)label(640,560,'dollars with dollars, cents with cents',ramp(t,K.dwd,0.4),BROWN,28);
  if(t>=K.trade)label(Z.C.x+Z.C.w/2,Z.C.y+250,'100¢ = 1 dollar',ramp(t,K.trade,0.4),GREEN,28);
};
SC['3.15.04']=function(t,K){
  if(t<K.market-0.3){head('','');owl(1000,380,150,t);book(t,0.1,'sb-highstreet-plate.jpg','CHAPTER 15 · LESSON 4','Subtracting Money','Philadelphia, 1795');return;}
  if(t<K.subtract-0.3){head(HD15,'Back at the market');owl(null);var o=fade(t,K.market-0.3,K.subtract-0.3);
    pic('sb-highstreet-full.jpg',180,100,920,440,1.05+0.04*(t-K.market),.7,.45,o);
    if(t>=K.honey-0.2)label(640,160,'a jar of honey',ramp(t,K.honey-0.2,0.3)*o,GREEN,32);
    if(t>=K.left-0.3)label(640,240,'how much is left?',ramp(t,K.left-0.3,0.4)*o,BROWN,30);
    return;}
  head(HD15,'Subtract, and break a dollar');owl(null);var o2=ramp(t,K.subtract-0.3,0.5);
  var Z=mMat(140,130,1000,360,o2);
  mRing(Z.C.x+18,Z.C.y+44,500,130,'BREAK RING',false,ramp(t,K.enough-0.3,0.4)*o2);
  mBill(260,230,1,o2,0.8);
  [25,5,1].forEach(function(v,i){mCoin(Z.C.x+80+i*80,Z.C.y+300,v,o2*ramp(t,K.dfd+0.6,0.5),1);});
  var b=ramp(t,K.brk-0.4,0.7),gone=t>=K.brk+0.5;
  if(!gone)mBill(mLerp(440,Z.C.x+268,b),mLerp(230,Z.C.y+110,b),1,o2,0.8);
  else{var bo=ramp(t,K.brk+0.5,0.4);[25,25,10,10,10,10,5,1,1,1,1,1].forEach(function(v,i){mCoin(Z.C.x+50+i*40,Z.C.y+110,v,bo*o2,0.62);});
    label(Z.C.x+Z.C.w/2,Z.C.y+250,'$1 = 100¢',bo,GREEN,30);}
  if(t>=K.dfd)label(640,560,'dollars from dollars, cents from cents',ramp(t,K.dfd,0.4),BROWN,28);
};
"""
CUE = (" '3.15.01':function(){return{law:wt(/^law$/),hund:wt(/^hundred$/),mint:wt(/^Mint$/),copper:wt(/^copper$/),dimes:wt(/^dimes$/),dollars:wt(/^dollars$/,0),box:wt(/^box$/),bills:wt(/^Bills$/),coins:wt(/^Coins$/),dot:wt(/^dot$/)};},\n"
       " '3.15.02':function(){return{eagle:wt(/^eagle$/,0),worth:wt(/^worth$/),silver:wt(/^silver$/),saved:wt(/^saved$/),count:wt(/^count$/,0),next:wt(/^next$/),then:wt(/^Then$/),ten:wt(/^ten$/,3)};},\n"
       " '3.15.03':function(){return{market:wt(/^Market$/),sheds:wt(/^sheds$/),bread:wt(/^bread$/),cheese:wt(/^cheese$/),eggs:wt(/^eggs$/),jam:wt(/^jam$/),add:wt(/^add$/),dwd:wt(/^Dollars$/),cwc:wt(/^cents$/,0),reach:wt(/^reach$/),trade:wt(/^trade$/)};},\n"
       " '3.15.04':function(){return{market:wt(/^Market$/),honey:wt(/^honey$/),left:wt(/^left$/),subtract:wt(/^subtract$/),dfd:wt(/^Dollars$/),enough:wt(/^enough$/),brk:wt(/^break$/)};},\n")
assert s.count("var SC={};") == 1 and s.count("var CUES={\n") == 1
s = s.replace("var SC={};", "var SC={};" + SCENE, 1).replace("var CUES={\n", "var CUES={\n" + CUE, 1)
s = s.replace("<script>\nvar NS=", '<script src="../money-draw.js"></script>\n<script>\nvar NS=', 1)
open(p, 'w', encoding='utf8').write(s); print('ok')
