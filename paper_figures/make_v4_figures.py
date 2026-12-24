import json
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

# Values copied from SOURCE_V4_TEST_METRICS_UNMODIFIED.csv (Drive). Fields: n,neg,pos, then metric: value,lo,hi
M=["MobileNetV3-Small","EfficientNet-B0","DenseNet121","CNN-Transformer"]
D=["TBX11K","DA","DB"]
R={}
def put(m,d,n,neg,pos,auroc,auprc,acc,prec,sens,spec,f1,brier,cm):
    R[(m,d)]=dict(n=n,neg=neg,pos=pos,auroc=auroc,auprc=auprc,acc=acc,prec=prec,sens=sens,spec=spec,f1=f1,brier=brier,cm=cm)
# each metric: (value, lo, hi); precision has no CI
put("MobileNetV3-Small","TBX11K",1280,1160,120,(.992852,.982568,.998815),(.975325,.953378,.990977),(.9828125,.975,.989082),.8828125,(.941667,.891667,.983333),(.987069,.980172,.993103),(.911290,.873016,.944911),(.014239,.008794,.020756),(1145,15,7,113))
put("MobileNetV3-Small","DA",52,26,26,(.818047,.678994,.931953),(.876212,.783380,.950335),(.769231,.653846,.884615),.75,(.807692,.653846,.961538),(.730769,.538462,.884615),(.777778,.655724,.884615),(.205741,.107336,.323455),(19,7,5,21))
put("MobileNetV3-Small","DB",50,25,25,(.8176,.6816,.936),(.874365,.791100,.951507),(.72,.60,.82),.677419,(.84,.68,.96),(.60,.40,.76),(.75,.645104,.842105),(.245426,.147589,.347692),(15,10,4,21))
put("EfficientNet-B0","TBX11K",1280,1160,120,(.986904,.969705,.997005),(.955864,.926525,.980710),(.946875,.934375,.958594),.646067,(.958333,.916667,.991667),(.945690,.932737,.957759),(.771812,.727834,.815075),(.040290,.032047,.048522),(1097,63,5,115))
put("EfficientNet-B0","DA",52,26,26,(.717456,.569490,.852071),(.794110,.685371,.891018),(.538462,.461538,.615385),.521739,(.923077,.807692,1.0),(.153846,.038462,.307692),(.666667,.60,.722222),(.415127,.337749,.485389),(4,22,2,24))
put("EfficientNet-B0","DB",50,25,25,(.8864,.78396,.968),(.914260,.843533,.972210),(.64,.54,.74),.585366,(.96,.88,1.0),(.32,.12,.52),(.727273,.666429,.793651),(.262807,.187118,.336654),(8,17,1,24))
put("DenseNet121","TBX11K",1280,1160,120,(.995898,.992463,.998671),(.973430,.953823,.989891),(.975781,.967188,.984375),.820144,(.95,.916667,.983333),(.978448,.969828,.987069),(.880309,.842892,.919371),(.016945,.011482,.022838),(1135,25,6,114))
put("DenseNet121","DA",52,26,26,(.801775,.667160,.908321),(.852554,.754684,.932168),(.75,.634615,.846154),.933333,(.538462,.346154,.730769),(.961538,.884615,1.0),(.682927,.50,.826087),(.224545,.138762,.322120),(25,1,12,14))
put("DenseNet121","DB",50,25,25,(.8704,.76,.9552),(.886067,.793052,.961351),(.78,.66,.88),.769231,(.80,.64,.96),(.76,.60,.92),(.784314,.666346,.888889),(.186680,.098233,.285548),(19,6,5,20))
put("CNN-Transformer","TBX11K",1280,1160,120,(.996078,.990552,.999339),(.981130,.962495,.994071),(.989844,.983594,.995313),.942149,(.95,.90,.983333),(.993966,.989655,.998276),(.946058,.913562,.974582),(.008701,.004373,.013807),(1153,7,6,114))
put("CNN-Transformer","DA",52,26,26,(.818047,.684911,.926072),(.871544,.779993,.948676),(.769231,.653846,.884615),.818182,(.692308,.50,.846154),(.846154,.692308,.961538),(.75,.590909,.875),(.202647,.108103,.310523),(22,4,8,18))
put("CNN-Transformer","DB",50,25,25,(.8736,.76316,.9664),(.910967,.839900,.972161),(.82,.72,.92),.944444,(.68,.48,.84),(.96,.88,1.0),(.790698,.631579,.913043),(.158932,.079953,.248795),(24,1,8,17))
# consistency checks
for (m,d),r in R.items():
    tn,fp,fn,tp=r["cm"]; assert tn+fp==r["neg"] and fn+tp==r["pos"] and r["n"]==r["neg"]+r["pos"],(m,d)
    assert abs(r["sens"][0]-tp/(tp+fn))<1e-3 and abs(r["spec"][0]-tn/(tn+fp))<1e-3,(m,d)
    assert abs(r["prec"]-tp/(tp+fp))<1e-3,(m,d)
json.dump({f"{m}|{d}":v for (m,d),v in R.items()},open("v4_metrics_summary.json","w"))

plt.rcParams.update({"font.family":"DejaVu Serif","font.size":9})
# Fig 1: data flow
fig,ax=plt.subplots(figsize=(7.2,4.4)); ax.axis("off"); ax.set_xlim(0,100); ax.set_ylim(-6,62)
def box(x,y,w,h,t,fc="#E8EEF7"):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.4",fc=fc,ec="#1F3864",lw=0.9)); ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=7.6)
def arr(x1,y1,x2,y2): ax.annotate("",xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle="->",color="#1F3864",lw=1))
box(2,46,28,13,"TBX11K official\ntrain + validation lists\n8,400 images")
box(36,46,26,13,"DA\n156 images\n(104 train / 52 test)")
box(68,46,28,13,"DB (local copy)\n122 images\n(72 train / 50 test)")
box(2,24,94,12,"Candidate records: 8,678\nExact SHA-256 duplicates quarantined: 126 groups (252 records)\nRetained: 8,426",fc="#FFF2CC")
arr(16,46,16,36.8); arr(49,46,49,36.8); arr(82,46,82,36.8)
box(2,0.5,22,15,"Training\n5,258\n(539 positive)",fc="#E2EFDA"); box(27,0.5,22,15,"Validation\n1,786\n(215 positive)",fc="#E2EFDA")
box(52,0.5,14,15,"TBX11K\ntest\n1,280",fc="#FCE4D6"); box(69,0.5,12,15,"DA test\n52",fc="#FCE4D6"); box(84,0.5,12,15,"DB test\n50",fc="#FCE4D6")
for x,x0 in ((13,13),(38,38),(59,55),(75,70),(90,85)): arr(x0,24,x,16.3)
ax.text(2,-3.5,"Excluded before analysis: TBX11K official test folder (3,302 files, no public labels) and TBX11K extra folder (576 listed images).",fontsize=7,style="italic")
fig.savefig("fig1_flow.png",dpi=300,bbox_inches="tight"); plt.close(fig)

# Fig 2: AUROC with 95% CI
fig,axs=plt.subplots(1,3,figsize=(7.2,2.9),sharey=True)
cols=["#1F3864","#C55A11","#548235","#7030A0"]
for a,d in zip(axs,D):
    for i,m in enumerate(M):
        v,lo,hi=R[(m,d)]["auroc"]; a.errorbar(i,v,yerr=[[v-lo],[hi-v]],fmt="o",color=cols[i],capsize=3)
    a.set_title(f"{d} (n={R[(M[0],d)]['n']})",fontsize=9); a.set_xticks(range(4)); a.set_xticklabels(["MobNet\nV3-S","EffNet\nB0","Dense\nNet121","CNN-\nTransf."],fontsize=7); a.grid(axis="y",alpha=.3); a.set_xlim(-.5,3.5)
axs[0].set_ylabel("AUROC (95% bootstrap CI)"); axs[0].set_ylim(.5,1.0)
fig.tight_layout(); fig.savefig("fig2_auroc.png",dpi=300); plt.close(fig)

# Fig 3: confusion matrices
fig,axs=plt.subplots(4,3,figsize=(6.4,7.6))
for i,m in enumerate(M):
    for j,d in enumerate(D):
        a=axs[i,j]; tn,fp,fn,tp=R[(m,d)]["cm"]; mat=np.array([[tn,fp],[fn,tp]]); row=mat/mat.sum(1,keepdims=True)
        a.imshow(row,cmap="Blues",vmin=0,vmax=1)
        for (r,c),val in np.ndenumerate(mat): a.text(c,r,str(val),ha="center",va="center",color="white" if row[r,c]>.55 else "black",fontsize=9)
        a.set_xticks([0,1]); a.set_yticks([0,1]); a.set_xticklabels(["Non-TB","TB"],fontsize=7); a.set_yticklabels(["Non-TB","TB"],fontsize=7)
        if i==0: a.set_title(d,fontsize=9)
        if j==0: a.set_ylabel(m.replace("-"," ",1) if False else m,fontsize=7)
        if i==3: a.set_xlabel("Predicted (threshold 0.5)",fontsize=7)
fig.tight_layout(); fig.savefig("fig3_confusion.png",dpi=300); plt.close(fig)
print("ok")
