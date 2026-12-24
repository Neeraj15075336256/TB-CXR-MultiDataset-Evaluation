import json,glob,numpy as np,pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from sklearn.metrics import roc_curve,precision_recall_curve,roc_auc_score,average_precision_score
plt.rcParams.update({"font.family":"DejaVu Serif","font.size":8.5})
P="../results/v3/experiment_artifacts/outputs/predictions"
v3=json.load(open("v3_runs_summary.json"))["runs"]
ARCH=[("mobilenetv3","MobileNetV3-Small"),("efficientnet_b0","EfficientNet-B0"),("densenet121","DenseNet121"),("cnn_transformer","CNN-Transformer")]
SETS=[("Shenzhen_internal_test","Shenzhen internal test (n=51)"),("Montgomery_repeated_external","Montgomery, repeated exploratory (n=119)")]
cols=["#1F3864","#C55A11","#548235","#7030A0"]
SEED=42
def load(a,s): return pd.read_csv(f"{P}/{a}_seed{SEED}_{s}.csv")
# check against JSON
for a,_ in ARCH:
    for s,_ in SETS:
        d=load(a,s); j=v3[f"{a}_seed{SEED}"]["sets"][s]["auroc"]; assert abs(roc_auc_score(d.label,d.probability)-j)<1e-6,(a,s)
fig,axs=plt.subplots(2,2,figsize=(7.2,6.4))
for c,(s,t) in enumerate(SETS):
    for i,(a,n) in enumerate(ARCH):
        d=load(a,s); fpr,tpr,_=roc_curve(d.label,d.probability); axs[0,c].plot(fpr,tpr,color=cols[i],label=f"{n} ({roc_auc_score(d.label,d.probability):.3f})")
        pr,rc,_=precision_recall_curve(d.label,d.probability); axs[1,c].plot(rc,pr,color=cols[i],label=f"{n} ({average_precision_score(d.label,d.probability):.3f})")
    axs[0,c].plot([0,1],[0,1],"--",color="grey",lw=.8); axs[0,c].set_title("ROC: "+t,fontsize=8); axs[0,c].set_xlabel("False-positive rate"); axs[0,c].set_ylabel("True-positive rate")
    axs[1,c].set_title("Precision-recall: "+t,fontsize=8); axs[1,c].set_xlabel("Recall"); axs[1,c].set_ylabel("Precision"); axs[1,c].set_ylim(0.3,1.02)
    axs[0,c].legend(fontsize=6.5,title="AUROC",title_fontsize=6.5,loc="lower right"); axs[1,c].legend(fontsize=6.5,title="AUPRC",title_fontsize=6.5,loc="lower left")
    for r in (0,1): axs[r,c].grid(alpha=.25)
fig.tight_layout(); fig.savefig("fig_v3_curves.png",dpi=300); plt.close(fig)
# calibration (5 equal-width bins, raw probabilities)
fig,axs=plt.subplots(1,2,figsize=(7.2,3.2))
for c,(s,t) in enumerate(SETS):
    for i,(a,n) in enumerate(ARCH):
        d=load(a,s); bins=np.linspace(0,1,6); idx=np.clip(np.digitize(d.probability,bins)-1,0,4); x=[];y=[]
        for b in range(5):
            m=idx==b
            if m.sum()>=3: x.append(d.probability[m].mean()); y.append(d.label[m].mean())
        axs[c].plot(x,y,"o-",color=cols[i],ms=3,label=n)
    axs[c].plot([0,1],[0,1],"--",color="grey",lw=.8); axs[c].set_title(t,fontsize=8); axs[c].set_xlabel("Mean predicted probability"); axs[c].set_ylabel("Observed TB-labelled fraction"); axs[c].grid(alpha=.25)
axs[0].legend(fontsize=6.5); fig.tight_layout(); fig.savefig("fig_v3_calib.png",dpi=300); plt.close(fig)

# combined data flow (V3 and V4)
fig,ax=plt.subplots(figsize=(7.4,6.0)); ax.axis("off"); ax.set_xlim(0,100); ax.set_ylim(0,84)
def box(x,y,w,h,t,fc="#E8EEF7",fs=7.2):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.35",fc=fc,ec="#1F3864",lw=.9)); ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=fs)
def arr(x1,y1,x2,y2): ax.annotate("",xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle="->",color="#1F3864",lw=1))
ax.text(1,81,"Experiment V3 (training source: Shenzhen only)",fontsize=8.5,weight="bold")
box(1,66,30,11,"Shenzhen subset in V3 run\n259 images (of 662 in full set)")
box(35,66,28,11,"Montgomery subset in V3 run\n119 images (of 138 in full set)")
arr(16,66,16,60); arr(49,66,49,60)
box(1,50,10,9.5,"Train\n158\n(81 TB)",fc="#E2EFDA"); box(13,50,10,9.5,"Valid.\n50\n(27 TB)",fc="#E2EFDA"); box(25,50,10,9.5,"Shenzhen\ntest 51\n(27 TB)",fc="#FCE4D6")
box(38,50,24,9.5,"Montgomery: repeated\nexploratory test, 119\n(46 TB)",fc="#FCE4D6")
box(68,58,31,19,"Audited in V3 but not used to train:\nTBX11K (2,396 train / 642 val),\nDA (66 / 31), DB (43 / 30)\n(V3 status: single-source only)",fc="#F2F2F2",fs=6.8)
ax.plot([0,100],[45,45],color="#808080",lw=.7,ls="--")
ax.text(1,41,"Experiment V4 (pooled training: TBX11K + DA + DB)",fontsize=8.5,weight="bold")
box(1,28,30,9.5,"TBX11K official\ntrain + val lists\n8,400 images"); box(34,29,22,8,"DA\n156 images"); box(59,29,24,8,"DB (incomplete)\n122 images")
arr(16,29,16,24); arr(45,29,45,24); arr(71,29,71,24)
box(1,16,98,7.5,"8,678 candidate records \u2192 126 exact-duplicate groups (252 records) quarantined \u2192 8,426 retained",fc="#FFF2CC")
arr(10,16,10,11); arr(30,16,30,11); arr(54,16,54,11); arr(72,16,72,11); arr(90,16,90,11)
box(1,1,16,9.5,"Train 5,258\n(539 TB)",fc="#E2EFDA"); box(20,1,20,9.5,"Validation 1,786\n(215 TB)",fc="#E2EFDA")
box(44,1,18,9.5,"TBX11K test\n1,280 (120 TB)",fc="#FCE4D6"); box(65,1,15,9.5,"DA test\n52 (26 TB)",fc="#FCE4D6"); box(83,1,16,9.5,"DB test\n50 (25 TB)",fc="#FCE4D6")
fig.savefig("fig_flow2.png",dpi=300,bbox_inches="tight"); plt.close(fig)

# CNN-Transformer architecture
fig,ax=plt.subplots(figsize=(7.4,2.6)); ax.axis("off"); ax.set_xlim(0,100); ax.set_ylim(0,28)
items=["Input\n224\u00D7224\u00D73","MobileNetV3-S\nconv. features\n7\u00D77\u00D7576","Adaptive pool\n7\u00D77 \u2192 49 tokens","Linear\n576\u2192256","+ [CLS] token\n+ position\nembeddings (50)","Transformer\nencoder \u00D72\n(4 heads, FF 512)","[CLS] output\nLayerNorm,\nDropout 0.3","Linear\n256\u21921\n(logit)"]
w=10.6; gap=1.9
for i,t in enumerate(items):
    x=1+i*(w+gap); fc="#E8EEF7" if i<4 else "#FFF2CC"; ax.add_patch(FancyBboxPatch((x,6),w,15,boxstyle="round,pad=0.3",fc=fc,ec="#1F3864",lw=.9)); ax.text(x+w/2,13.5,t,ha="center",va="center",fontsize=6.3)
    if i<len(items)-1: ax.annotate("",xy=(x+w+gap-.2,13.5),xytext=(x+w+.2,13.5),arrowprops=dict(arrowstyle="->",color="#1F3864"))
ax.text(1,2.2,"Blue: convolutional part (ImageNet-pretrained).  Yellow: transformer encoder and head (random initialisation).",fontsize=6.8,style="italic")
fig.savefig("fig_arch.png",dpi=300,bbox_inches="tight"); plt.close(fig)
print("ok")
