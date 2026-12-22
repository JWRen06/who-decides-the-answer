"""Regenerate vector figures in this directory. No model calls."""
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
from pathlib import Path
mpl.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans','font.size':8,'axes.unicode_minus':True})
out=Path(__file__).resolve().parent
ink='#162D46'; slate='#43586B'; line='#CFD9E0'; blue='#2854A2'; sea='#006E65'; red='#AA461A'; pale='#F9E4D4'; mint='#D2F0E8'
def canvas(w,h):
    global fig,ax
    fig=plt.figure(figsize=(w,h));ax=fig.add_axes([0,0,1,1]);ax.set(xlim=(0,w*72),ylim=(h*72,0));ax.axis('off')
def txt(x,y,s,c=ink,z=8,b=False,a='left',**k):
    ax.text(x,y,s,va='center',ha=a,color=c,fontsize=z,fontweight='bold' if b else 'normal',**k)
def rect(x,y,w,h,c,e='none',lw=.85):
    ax.add_patch(Rectangle((x,y),w,h,facecolor=c,edgecolor=e,lw=lw))
def seg(x,y,X,Y,c=line,w=.7):
    ax.plot([x,X],[y,Y],c=c,lw=w)
def arrow(x,y,X,Y,c=slate):
    ax.add_patch(FancyArrowPatch((x,y),(X,Y),arrowstyle='-|>',color=c,linewidth=1,mutation_scale=9))
def save(name):
    fig.savefig(out/(name+'.pdf'),metadata={'CreationDate':None});plt.close(fig)
canvas(6.75,3.28)
ax.set_ylim(165,-71)
rect(0,-70,486,60,'#F2F6F8')
txt(8,-59,'Two independent runs',ink,8,True)
txt(8,-41,'Monday / train 7',slate,7.8)
txt(8,-24,'Friday / train 7',slate,7.8)
for y,t in [(-41,'Current state'),(-24,'Prior cache')]:
    arrow(88,y,113,y)
    rect(114,y-7,78,14,'white','#CBD7DF',.65)
    txt(153,y,t,blue if y==-41 else red,7.8,True,'center')
    arrow(193,y,207,y)
rect(208,-48,95,14,'#DBE6FD')
txt(255,-41,'Original or edited',blue,7.55,True,'center')
txt(255,-24,'Held fixed',red,7.65,True,'center')
for y in [-41,-24]:
    arrow(304,y,319,-32)
rect(320,-50,77,35,'white','#CBD7DF')
txt(358,-39,'Remaining',ink,7.5,True,'center')
txt(358,-27,'blocks',ink,7.5,True,'center')
arrow(398,-32,415,-32)
txt(448,-59,'Choice',ink,8,True,'center')
rect(416,-48,62,14,mint);rect(416,-31,62,14,pale)
txt(447,-41,'Before  A',sea,7.7,True,'center');txt(447,-24,'After    B',red,7.7,True,'center')
txt(208,-59,'At a fixed block',ink,8,True)
for x,s in [(1,'a   Before editing'),(158,'b   After editing'),(318,'c   Reverse the target')]:txt(x,7,s,ink,9,True)
for x,s in [(1,'Choice follows the row'),(158,'Choice follows the column')]:
    txt(x,22,s,slate,7.8)
    txt(x+82,38,'Prior cache',slate,7.6,False,'center')
    txt(x+6,100,'Current state',slate,7.6,False,'center',rotation=90)
    for i,q in enumerate(['M7','M1','F7','F1']):
        txt(x+49+22*i,51,q,slate,7.6,False,'center');txt(x+25,68+22*i,q,slate,7.6,False,'center')
        for j in range(4):
            A=(i if x==1 else j)<2
            X=x+38+j*22;Y=57+i*22
            rect(X,Y,21,21,mint if A else pale,ink if i==j else 'none',1.1)
            txt(X+10.5,Y+10.5,'A' if A else 'B',sea if A else red,9,True,'center')
arrow(131,102,154,102)
seg(303,0,303,146)
txt(318,22,'Keep the edited state fixed.',slate,7.8)
for x,s in [(405,'Hit'),(460,'Swap-back')]:txt(x,41,s,slate,7.3,True,'center')
for y,s,vals in [(59,'Cache target','BA'),(92,'Tracks target','BA'),(125,'Fixed choice','BB')]:
    txt(318,y,s,ink,7.6,y==92)
    for x,v in zip([405,460],vals):
        rect(x-14,y-10,28,20,mint if v=='A' else pale)
        txt(x,y,v,sea if v=='A' else red,9,True,'center')
    arrow(422,y,443,y)
seg(318,75,478,75)
txt(1,157,'M = Monday    F = Friday    7, 1 = train IDs',slate,7.6)
rect(198,152,9,9,'white',ink);txt(213,157,'Original pair',slate,7.6)
txt(318,157,'A single hit fits both responses.',slate,7.6)
save('cross')
canvas(3.25,1.98)
for x,t in [(0,'a   All 384 layouts'),(121,'b   A switch with falling H')]:txt(x,7,t,ink,7.8,True)
for off,vals in [(0,[(15.83,.16),(8.28,9.13)]),(121,[(17.55,.03),(8.45,8.16)])]:
    for y in [0,5,10,15]:
        h=117-y*5
        if y in (0,15): seg(off+21,h,off+89,h,line,.55)
    for j,(u,v) in enumerate(vals):
        c=blue if not j else red
        a,b=117-5*u,117-5*v
        seg(off+26,a,off+84,b,c,1.65)
        for x,h,r in [(off+26,a,u),(off+84,b,v)]:
            ax.plot(x,h,marker='o' if j==0 else 's',markersize=4,color=c)
            txt(x,h-9 if (x==off+26 and j==0) or (x==off+84 and j==1) else h+9,('C ' if not j else 'H ')+f'{r:.2f}',c,7.6,True,'center')
    txt(off+26,137,'Before',slate,7.5,False,'center');txt(off+84,137,'After',slate,7.5,False,'center')
save('margins')
canvas(3.25,2.55)
txt(0,6,'Model / task',ink,7.6,True);txt(146,6,'Gain in balanced accuracy (pp)',ink,7.5,True,'center')
X=lambda r:76+6.25*(r+3)
for x in [0,5,10]:
    seg(X(x),29,X(x),113,slate if x==0 else line,.85)
    seg(X(x),141,X(x),165,slate if x==0 else line,.85)
    txt(X(x),175,str(x),slate,7.6,False,'center')
for i,(label,u,l,h) in enumerate([('4B  Rail',3.29,-.94,7.8),('4B  Storage',4.14,2.38,5.97),('8B  Rail',5.30,1.33,10.03),('8B  Storage',6.69,3.29,10.56),('G   Rail',9.27,6.8,11.79),('G   Storage',6.08,4.10,8.11),('8B  Rail',4.53,2.58,6.60),('8B  Storage',-.71,-6.23,4.72)]):
    y=37+i*15+(22 if i>=6 else 0)
    c=sea if i%2==0 else blue
    if i in (0,6):
        rect(0,y-21,234,13,'#EDF2F5')
        txt(3,y-14,'Return to the original target' if i==0 else 'Two new targets, fresh tables',ink,7.6,True)
    txt(0,y,label,slate,7.5);seg(X(l),y,X(h),y,c,1.05)
    for v in (l,h):seg(X(v),y-2,X(v),y+2,c,1)
    ax.plot(X(u),y,marker='o' if not i%2 else 's',markersize=4.1,color=c)
    txt(233,y,f'{u:+.2f}'.replace('-','−'),c,7.5,True,'right')
save('gain')
canvas(3.25,2.88)
ax.set_ylim(135,-72)
for x,w,t,bg in [(0,84,'Earlier tokens','#F3E8DE'),(89,61,'Newline','#E2EDF6'),(162,72,'Marker  **','#DCF0EA')]:
    rect(x,-68,w,19,bg)
    txt(x+w/2,-58,t,ink,7.6,True,'center')
txt(42,-38,'Cache P',red,7.7,True,'center')
txt(119,-38,'Cache L',blue,7.7,True,'center')
txt(198,-38,'Read letter',sea,7.7,True,'center')
arrow(42,-31,42,-19,red);seg(42,-18,198,-18,slate,1)
seg(119,-31,119,-18,blue,1)
arrow(198,-18,198,-31,sea)
txt(116,-8,'The marker can attend to both cache segments.',slate,7.1,False,'center')
txt(0,7,'Qwen3-8B   /   Rail',ink,8.4,True);txt(234,7,'1,728 pairs',slate,7.7,False,'right')
for y,s,a,b in [(24,'At newline · restrict to letters',297,1529),(82,'At first generated answer letter',1726,1726)]:
    txt(0,y,s,ink,8,True)
    for i,k in enumerate([a,b]):
        Y=y+15+16*i
        txt(0,Y,'Before' if not i else 'After',slate,7.8)
        rect(35,Y-4.6,157,9.2,'#EBF0F4')
        rect(35,Y-4.6,157*k/1728,9.2,slate if not i else sea)
        txt(233,Y,f'{k:,}',ink,8,True,'right')
save('generation')
