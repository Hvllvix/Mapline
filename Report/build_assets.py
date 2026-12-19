# build_assets.py - generates numbers.tex, tables/*.tex, and figures/*.pdf from EvaluationResults.json
# Run: python Report/build_assets.py
import json, math, re
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
from matplotlib.colors import LinearSegmentedColormap

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "Report"
FIG = REPORT / "Figures"
TAB = REPORT / "tables"
FIG.mkdir(parents=True, exist_ok=True)
TAB.mkdir(parents=True, exist_ok=True)

P1 = ["#006d77","#83c5be","#edf6f9","#ffddd2","#e29578"]
P2 = ["#001219","#005f73","#0a9396","#94d2bd","#e9d8a6","#ee9b00","#ca6702","#bb3e03","#ae2012","#9b2226"]
ACCENTS = [P2[1], P2[2], P2[5], P2[6], P2[8], P1[0], P1[4], P2[4], P2[3], P2[9]]
CMAP_SEQ = LinearSegmentedColormap.from_list("mapline_seq", ["#f7fbfb", P2[3], P2[2], P2[1]])
CMAP_HEAT = LinearSegmentedColormap.from_list("mapline_heat", ["#f7fbfb", P1[1], P2[2], P2[1], P2[0]])

plt.rcParams.update({
    'figure.facecolor': 'white','axes.facecolor': '#fcfefe','axes.edgecolor': '#333333',
    'axes.labelcolor': '#222222','text.color': '#222222','xtick.color': '#333333','ytick.color': '#333333',
    'grid.color': '#d9e2e2','grid.linestyle': ':','grid.linewidth': 0.8,
    'font.size': 10,'axes.titlesize': 12,'axes.labelsize': 10,'legend.fontsize': 9,
    'figure.titlesize': 13,'font.family': 'DejaVu Sans','axes.spines.top': False,'axes.spines.right': False,
})

data = json.load(open(REPORT / 'EvaluationResults.json', encoding='utf-8'))

def f3(x):
    if x is None or (isinstance(x,float) and (math.isnan(x) or math.isinf(x))): return 'N/A'
    return f"{float(x):.3f}"
def f2(x):
    if x is None or (isinstance(x,float) and (math.isnan(x) or math.isinf(x))): return 'N/A'
    return f"{float(x):.2f}"
def f1(x):
    if x is None or (isinstance(x,float) and (math.isnan(x) or math.isinf(x))): return 'N/A'
    return f"{float(x):.1f}"
def pct1(x):
    if x is None: return 'N/A'
    return f"{float(x)*100:.1f}"

def tex_escape(s):
    if s is None: return ''
    s = str(s).replace('\u2014',' ').replace('\u2013',' ').replace('\u2212','-').replace('\n',' ')
    repl = {'&':'\\&','%':'\\%','$':'\\$','#':'\\#','_':'\\_','{':'\\{','}':'\\}','~':'\\textasciitilde{}','^':'\\textasciicircum{}'}
    return ''.join(repl.get(ch,ch) for ch in s)

def clean_name(s):
    s = re.sub(r'[^A-Za-z0-9]+','', s)
    dmap = {'0':'Zero','1':'One','2':'Two','3':'Three','4':'Four','5':'Five','6':'Six','7':'Seven','8':'Eight','9':'Nine'}
    return ''.join(dmap.get(ch,ch) for ch in s)

# === numbers.tex ----------
N = []
def add(name, value, raw=None):
    N.append((name, value, raw))

meta = data['Meta']
add('MetaProject', tex_escape(meta['Project']))
add('MetaRandomState', str(meta['RandomState']), meta['RandomState'])
add('MetaAbstracts', str(meta['Abstracts']), meta['Abstracts'])
add('MetaEmptyRemoved', str(meta['Empty abstracts removed']), meta['Empty abstracts removed'])
add('MetaVocabTerms', str(meta['Vocabulary terms']), meta['Vocabulary terms'])
add('MetaClusters', str(meta['Clusters']), meta['Clusters'])
add('MetaSignature', tex_escape(meta['Signature']))

cats = data['Data']['Abstracts per primary category']
for k,v in cats.items():
    add('Cat'+clean_name(k), str(v), v)
years = data['Data']['Abstracts per year']
add('YearMin', min(years.keys()))
add('YearMax', max(years.keys()))
add('YearCount', str(len(years)))
add('AbstractsPerYear', str(list(years.values())[0]))

km = data['KMeans']
add('KMK', str(km['K']), km['K'])
add('KMSilhouette', f3(km['Silhouette (cosine, 10,000 abstracts)']))
add('KMDB', f3(km['Davies-Bouldin']))
add('KMNegSilPct', f1(km['Negative silhouette (%)']))
add('KMWeakTopicCount', str(len(km['Weak topics'])))
add('KMPurityPrimary', f3(km['External agreement']['Scores'][0]['K-means (k = 18)']))
add('KMPurityPrimaryPct', pct1(km['External agreement']['Scores'][0]['K-means (k = 18)']))
add('KMPurityListed', f3(km['External agreement']['Purity (any listed category)']))
add('KMPurityListedPct', pct1(km['External agreement']['Purity (any listed category)']))
add('KMARIEight', f3(km['External agreement']['Scores'][1]['K-means (k = 18)']))
add('KMRandomPurityEight', f3(km['External agreement']['Scores'][0]['Random baseline']))
add('KMRandomPurityEightPct', pct1(km['External agreement']['Scores'][0]['Random baseline']))
add('KMRandomARIEight', '{:.5f}'.format(km['External agreement']['Scores'][1]['Random baseline']))
add('KMPurityGrouped', f3(km['External agreement']['Scores'][2]['K-means (k = 18)']))
add('KMPurityGroupedPct', pct1(km['External agreement']['Scores'][2]['K-means (k = 18)']))
add('KMARIGrouped', f3(km['External agreement']['Scores'][3]['K-means (k = 18)']))
add('KMRandomPurityGrouped', f3(km['External agreement']['Scores'][2]['Random baseline']))
add('KMRandomPurityGroupedPct', pct1(km['External agreement']['Scores'][2]['Random baseline']))
add('KMRandomARIGrouped', '{:.6f}'.format(km['External agreement']['Scores'][3]['Random baseline']))
add('KMLargestCatShare', f1(km['External agreement']['Largest category share (%)']))
sel = {int(r['k']): r for r in km['Selection']}
add('KMSelK18Sil', f3(sel[18]['Silhouette']))
add('KMSelK18DB', f3(sel[18]['Davies-Bouldin']))
add('KMSelK18Inertia', f1(sel[18]['Inertia']))
add('KMSelK18Smallest', str(sel[18]['Smallest cluster']))
add('KMSelK18Largest', str(sel[18]['Largest cluster']))
add('KMSelK16Sil', f3(sel[16]['Silhouette']))
add('KMSelK20Sil', f3(sel[20]['Silhouette']))
add('KMSelK22Sil', f3(sel[22]['Silhouette']))
add('KMSelK24Sil', f3(sel[24]['Silhouette']))
add('KMSelK30Sil', f3(sel[30]['Silhouette']))
add('KMSelK4Sil', f3(sel[4]['Silhouette']))
add('KMSelK4DB', f2(sel[4]['Davies-Bouldin']))
add('KMSelK30DB', f2(sel[30]['Davies-Bouldin']))
sizes = [t['Size'] for t in km['Topics']]
add('KMTopicSizeMin', str(min(sizes)))
add('KMTopicSizeMax', str(max(sizes)))
cp = km['Closest topic pairs'][0]
add('KMClosestPairA', tex_escape(cp['Topic A']))
add('KMClosestPairB', tex_escape(cp['Topic B']))
add('KMClosestPairSim', f3(cp['Similarity']))
cp2 = km['Closest topic pairs'][1]
add('KMClosestPairTwoA', tex_escape(cp2['Topic A']))
add('KMClosestPairTwoB', tex_escape(cp2['Topic B']))
add('KMClosestPairTwoSim', f3(cp2['Similarity']))
changes = km['Change between first and last year']
chg_sorted = sorted(changes, key=lambda r: r['Change (points)'])
add('KMBiggestDeclineTopic', tex_escape(chg_sorted[0]['Topic']))
add('KMBiggestDeclineVal', f1(chg_sorted[0]['Change (points)']))
add('KMBiggestDeclineTopicTwo', tex_escape(chg_sorted[1]['Topic']))
add('KMBiggestDeclineValTwo', f1(chg_sorted[1]['Change (points)']))
add('KMBiggestGrowthTopic', tex_escape(chg_sorted[-1]['Topic']))
add('KMBiggestGrowthVal', f1(chg_sorted[-1]['Change (points)']))
add('KMSecondGrowthTopic', tex_escape(chg_sorted[-2]['Topic']))
add('KMSecondGrowthVal', f1(chg_sorted[-2]['Change (points)']))
generic = [t for t in km['Topic quality'] if t['Topic'].startswith('General AI')][0]
add('KMGenericNegSilPct', f1(generic['Negative (%)']))
add('KMGenericSil', f3(generic['Silhouette']))
ms = km['Mean similarity to the other topics']
iso = min(ms.items(), key=lambda x:x[1])
add('KMMostIsolatedTopic', tex_escape(iso[0]))
add('KMMostIsolatedSim', f3(iso[1]))
most_conn = max(ms.items(), key=lambda x:x[1])
add('KMMostConnectedTopic', tex_escape(most_conn[0]))
add('KMMostConnectedSim', f3(most_conn[1]))

knn = data['KNN']
ss = knn['Saved scores']
add('KNNK', str(ss['k']))
add('KNNVote', tex_escape(ss['Vote']))
add('KNNDist', tex_escape(ss['Distance']))
add('KNNRefSize', str(ss['Reference set size']))
add('KNNTestSize', str(ss['Test set size']))
add('KNNAccStrict', f3(float(ss['Accuracy (strict)'])))
add('KNNAccStrictPct', pct1(float(ss['Accuracy (strict)'])))
add('KNNMacroFOne', f3(float(ss['Macro-F1'])))
add('KNNMacroFOnePct', pct1(float(ss['Macro-F1'])))
add('KNNAccLenient', f3(float(ss['Accuracy (lenient)'])))
add('KNNAccLenientPct', pct1(float(ss['Accuracy (lenient)'])))
add('KNNAccCoarse', f3(float(ss['Accuracy (coarse)'])))
add('KNNAccCoarsePct', pct1(float(ss['Accuracy (coarse)'])))
add('KNNBaselineLargest', f3(knn['Baselines']['Always the largest category']))
add('KNNBaselineLargestPct', pct1(knn['Baselines']['Always the largest category']))
add('KNNBaselineRandom', f3(knn['Baselines']['Random, by category share']))
add('KNNBaselineRandomPct', pct1(knn['Baselines']['Random, by category share']))
add('KNNLiftVsMajority', f2(float(ss['Accuracy (strict)'])/knn['Baselines']['Always the largest category']))
rep = [r for r in knn['Report'] if r['index'] not in ('accuracy','macro avg','weighted avg')]
rep_sorted = sorted(rep, key=lambda r: r['f1-score'])
add('KNNWorstCat', tex_escape(rep_sorted[0]['index']))
add('KNNWorstCatFOne', f3(rep_sorted[0]['f1-score']))
add('KNNBestCat', tex_escape(rep_sorted[-1]['index']))
add('KNNBestCatFOne', f3(rep_sorted[-1]['f1-score']))
add('KNNBestCatRecall', f3(rep_sorted[-1]['recall']))
add('KNNBestCatPrecision', f3(rep_sorted[-1]['precision']))
tc = knn['Ten largest confusions'][0]
add('KNNTopConfA', tex_escape(tc['primary']))
add('KNNTopConfB', tex_escape(tc['Prediction']))
add('KNNTopConfN', str(tc['Abstracts']))
q = knn['Accuracy by confidence quartile']
add('KNNConfQOneAcc', pct1(q[0]['Strict']))
add('KNNConfQFourAcc', pct1(q[3]['Strict']))
add('KNNConfQOneConf', f3(q[0]['Confidence']))
add('KNNConfQFourConf', f3(q[3]['Confidence']))
add('KNNConfQTwoAcc', pct1(q[1]['Strict']))
add('KNNConfQThreeAcc', pct1(q[2]['Strict']))

ap = data['Apriori']
add('APGlobalRules', str(ap['Global rules']))
add('APTopicRules', str(ap['Topic-specific rules']))
add('APTopicsWithRule', str(ap['Topics with a rule']))
add('APTopicsWithoutRuleCount', str(len(ap['Topics without a rule'])))
add('APTopicsWithoutRule', tex_escape(', '.join(ap['Topics without a rule'])))
add('APRulesLiftOne', str(ap['Global rules by minimum lift']['> 1']))
add('APRulesLiftTwo', str(ap['Global rules by minimum lift']['> 2']))
add('APRulesLiftThree', str(ap['Global rules by minimum lift']['> 3']))
add('APRulesLiftFive', str(ap['Global rules by minimum lift']['> 5']))
tg = ap['Top global rules by lift'][0]
add('APTopRule', tex_escape(tg['Rule']))
add('APTopRuleLift', f2(tg['lift']))
add('APTopRuleConf', f3(tg['confidence']))
add('APTopRuleSupp', f3(tg['support']))
best = max(ap['Best rule per topic'], key=lambda r: r['Enrichment'])
add('APBestTopicRuleTopic', tex_escape(best['Topic']))
add('APBestTopicRule', tex_escape(best['Rule']))
add('APBestTopicRuleEnrich', f2(best['Enrichment']))
add('APBestTopicRuleLift', f2(best['Lift in topic']))
add('APBestTopicRuleConf', f2(best['Confidence']))

sc = data['Success criteria']
add('SCTotal', str(len(sc)))
verdicts = [r['Verdict'] for r in sc]
add('SCMet', str(sum(1 for v in verdicts if v.lower().startswith('met'))))
add('SCPartial', str(sum(1 for v in verdicts if v.lower().startswith('partial'))))
add('SCModest', str(sum(1 for v in verdicts if v.lower().startswith('modest'))))
add('SCMostlyMet', str(sum(1 for v in verdicts if 'mostly' in v.lower())))

with open(REPORT / 'numbers.tex', 'w', encoding='utf-8') as out:
    out.write('% Generated from EvaluationResults.json by build_assets.py\n')
    out.write('% Rounding policy: scores to 3 decimals, percentages to 1 decimal, counts as integers.\n')
    for name, value, raw in N:
        out.write(f'\\newcommand{{\\n{clean_name(name)}}}{{{value}}}\n')
print(f'numbers.tex: {len(N)} macros')

# === Tables ----------
def write_table(name, content):
    (TAB / name).write_text(content, encoding='utf-8')
    print('table:', name)

# k selection
rows = []
for r in km['Selection']:
    rows.append(f"{int(r['k'])} & {f1(r['Inertia'])} & {f3(r['Silhouette'])} & {f3(r['Davies-Bouldin'])} & {int(r['Smallest cluster'])} & {int(r['Largest cluster'])} \\\\")
write_table('k_selection.tex', """\\begin{tabularx}{\\textwidth}{@{}rYYYYY@{}}
\\toprule
$k$ & Inertia & Silhouette & Davies-Bouldin & Smallest cluster & Largest cluster \\\\
\\midrule
""" + "\n".join(rows) + """
\\bottomrule
\\end{tabularx}
""")

# topic table full
rows=[]
for t in km['Topics']:
    rows.append(f"{t['Cluster']} & {tex_escape(t['Topic'])} & {t['Size']} & {f2(t['Share (%)'])} & {tex_escape(t['Top terms'])} \\\\")
write_table('topic_table.tex', """\\small
\\begin{tabularx}{\\textwidth}{@{}r>{\\raggedright\\arraybackslash}p{4.2cm}rr>{\\raggedright\\arraybackslash}X@{}}
\\toprule
ID & Topic & Size & Share (\\%) & Top terms \\\\
\\midrule
""" + "\n".join(rows) + """
\\bottomrule
\\end{tabularx}
""")

# topic quality
rows=[]
for t in sorted(km['Topic quality'], key=lambda r: -float(r['Silhouette'])):
    rows.append(f"{t['index']} & {tex_escape(t['Topic'])} & {t['Size']} & {f3(t['Silhouette'])} & {f1(t['Negative (%)'])} \\\\")
write_table('topic_quality.tex', """\\begin{tabularx}{\\textwidth}{@{}r>{\\raggedright\\arraybackslash}Xrrr@{}}
\\toprule
ID & Topic & Size & Silhouette & Negative (\\%) \\\\
\\midrule
""" + "\n".join(rows) + """
\\bottomrule
\\end{tabularx}
""")

# external agreement scores
rows=[]
for r in km['External agreement']['Scores']:
    kmv = f3(r['K-means (k = 18)']) if r['K-means (k = 18)'] is not None else 'N/A'
    rb = f3(r['Random baseline']) if r['Random baseline'] is not None else 'N/A'
    rows.append(f"{tex_escape(r['index'])} & {kmv} & {rb} \\\\")
write_table('external_scores.tex', """\\begin{tabularx}{\\textwidth}{@{}>{\\raggedright\\arraybackslash}Xrr@{}}
\\toprule
Metric & K-means ($k = 18$) & Random baseline \\\\
\\midrule
""" + "\n".join(rows) + """
\\bottomrule
\\end{tabularx}
""")

# per topic purity
rows=[]
for r in km['External agreement']['Per topic']:
    rows.append(f"{r['index']} & {tex_escape(r['Topic'])} & {r['Size']} & {tex_escape(r['Dominant primary'])} & {f1(r['Purity (primary, %)'])} & {tex_escape(r['Dominant listed'])} & {f1(r['Purity (listed, %)'])} \\\\")
write_table('topic_purity.tex', """\\footnotesize
\\begin{tabularx}{\\textwidth}{@{}r>{\\raggedright\\arraybackslash}Xrlrlr@{}}
\\toprule
ID & Topic & Size & Dominant primary & Purity primary (\\%) & Dominant listed & Purity listed (\\%) \\\\
\\midrule
""" + "\n".join(rows) + """
\\bottomrule
\\end{tabularx}
""")

# confusion matrix %
cm = knn['Confusion matrix (% of the official category)']
cols = ['cs.AI','cs.CL','cs.CV','cs.IR','cs.LG','cs.NE','cs.RO','stat.ML']
hdr = ' & '.join(['Official'] + [tex_escape(c) for c in cols])
rows=[]
for r in cm:
    vals = ' & '.join(f"{f1(r[c])}" for c in cols)
    rows.append(f"{tex_escape(r['primary'])} & {vals} \\\\")
write_table('confusion_matrix_pct.tex', """\\small
\\begin{tabularx}{\\textwidth}{@{}lYYYYYYYY@{}}
\\toprule
""" + hdr + r""" \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabularx}
""")

# knn report
rows=[]
for r in knn['Report']:
    name = r['index']
    if name in ('accuracy',):
        rows.append(f"\\midrule\n{tex_escape(name)} & \\multicolumn{{3}}{{c}}{{{f3(r['precision'])}}} & {f3(r['support']) if isinstance(r['support'], float) and r['support']>1 else f3(r['support'])} \\\\")
    else:
        sup = int(r['support']) if float(r['support']).is_integer() and r['support']>1 else f3(r['support'])
        rows.append(f"{tex_escape(name)} & {f3(r['precision'])} & {f3(r['recall'])} & {f3(r['f1-score'])} & {sup} \\\\")
write_table('knn_report.tex', """\\begin{tabularx}{\\textwidth}{@{}lYYYY@{}}
\\toprule
Category & Precision & Recall & F1-score & Support \\\\
\\midrule
""" + "\n".join(rows) + """
\\bottomrule
\\end{tabularx}
""")

# success criteria
rows=[]
for r in sc:
    rows.append(f"{tex_escape(r['Criterion'])} & {tex_escape(r['Metric'])} & {tex_escape(r['Result'])} & {tex_escape(r['Reference'])} & {tex_escape(r['Verdict'])} \\\\")
write_table('success_criteria.tex', """\\footnotesize
\\setlength{\\tabcolsep}{4pt}
\\renewcommand{\\arraystretch}{1.15}
\\begin{tabularx}{\\textwidth}{@{}>{\\raggedright\\arraybackslash}p{2.3cm}>{\\raggedright\\arraybackslash}p{2.2cm}>{\\raggedright\\arraybackslash}p{2.5cm}>{\\raggedright\\arraybackslash}p{2.8cm}>{\\raggedright\\arraybackslash}X@{}}
\\toprule
Criterion & Metric & Result & Reference & Verdict \\\\
\\midrule
""" + "\n".join(rows) + """
\\bottomrule
\\end{tabularx}
\\normalsize
""")

# top global rules
rows=[]
for r in ap['Top global rules by lift'][:15]:
    rows.append(f"{tex_escape(r['Rule'])} & {f3(r['support'])} & {f3(r['confidence'])} & {f2(r['lift'])} \\\\")
write_table('global_rules_top.tex', """\\begin{tabularx}{\\textwidth}{@{}>{\\raggedright\\arraybackslash}Xrrr@{}}
\\toprule
Rule & Support & Confidence & Lift \\\\
\\midrule
""" + "\n".join(rows) + """
\\bottomrule
\\end{tabularx}
""")

# best rule per topic
rows=[]
for r in sorted(ap['Best rule per topic'], key=lambda x:-x['Enrichment']):
    rows.append(f"{tex_escape(r['Topic'])} & {tex_escape(r['Rule'])} & {f2(r['Confidence'])} & {f2(r['Lift in topic'])} & {f2(r['Enrichment'])} \\\\")
write_table('topic_rules_best.tex', """\\small
\\begin{tabularx}{\\textwidth}{@{}>{\\raggedright\\arraybackslash}p{4.0cm}>{\\raggedright\\arraybackslash}Xrrrr@{}}
\\toprule
Topic & Best rule & Confidence & Lift & Enrichment \\\\
\\midrule
""" + "\n".join(rows) + """
\\bottomrule
\\end{tabularx}
""")

# all topic rules longtable
rows=[]
for r in ap['All topic-specific rules']:
    rows.append(f"{r['Cluster']} & {tex_escape(r['Topic'])} & {tex_escape(r['Rule'])} & {f3(r['Support in topic'])} & {f2(r['Confidence'])} & {f2(r['Lift in topic'])} & {f2(r['Enrichment'])} \\\\")
write_table('topic_rules_all.tex', """\\footnotesize
\\begin{longtable}{@{}r>{\\raggedright\\arraybackslash}p{3.2cm}>{\\raggedright\\arraybackslash}p{4.2cm}rrrr@{}}
\\toprule
ID & Topic & Rule & Support & Confidence & Lift & Enrichment \\\\
\\midrule
\\endfirsthead
\\toprule
ID & Topic & Rule & Support & Confidence & Lift & Enrichment \\\\
\\midrule
\\endhead
\\midrule
\\multicolumn{7}{r}{\\emph{Continued on next page}} \\\\
\\endfoot
\\bottomrule
\\endlastfoot
""" + "\n".join(rows) + """
\\end{longtable}
""")

# baselines table
bl = knn['Baselines']
rows = [
    f"Always the largest category & {f3(bl['Always the largest category'])} & {pct1(bl['Always the largest category'])} \\\\",
    f"Random by category share & {f3(bl['Random, by category share'])} & {pct1(bl['Random, by category share'])} \\\\",
    f"k-NN strict accuracy & {f3(float(ss['Accuracy (strict)']))} & {pct1(float(ss['Accuracy (strict)']))} \\\\",
    f"k-NN lenient accuracy & {f3(float(ss['Accuracy (lenient)']))} & {pct1(float(ss['Accuracy (lenient)']))} \\\\",
    f"k-NN coarse accuracy & {f3(float(ss['Accuracy (coarse)']))} & {pct1(float(ss['Accuracy (coarse)']))} \\\\",
]
write_table('knn_baselines.tex', """\\begin{tabularx}{\\textwidth}{@{}>{\\raggedright\\arraybackslash}Xrr@{}}
\\toprule
Method & Accuracy & Accuracy (\\%) \\\\
\\midrule
""" + "\n".join(rows) + """
\\bottomrule
\\end{tabularx}
""")

# === Figures ----------
def savefig(name):
    plt.tight_layout()
    plt.savefig(FIG / name, dpi=220, bbox_inches='tight', facecolor='white')
    plt.close()
    print('fig:', name)

# 1. Topic composition heatmap
comp = km['Composition (% of cluster)']
topic_names = {t['Cluster']: t['Topic'] for t in km['Topics']}
# order topics by cluster id in topic table order (by size desc)
topic_order = [t['Cluster'] for t in km['Topics']]
cat_cols = ['cs.AI','cs.CL','cs.CV','cs.IR','cs.LG','cs.NE','cs.RO','stat.ML']
mat = []
yticks = []
for cid in topic_order:
    row = next(r for r in comp if int(r['Cluster']) == cid)
    mat.append([row[c] for c in cat_cols])
    yticks.append(topic_names[cid])
mat = np.array(mat)
fig, ax = plt.subplots(figsize=(12, 7))
im = ax.imshow(mat, aspect='auto', cmap=CMAP_HEAT, vmin=0, vmax=100)
ax.set_xticks(range(len(cat_cols)))
ax.set_xticklabels(cat_cols, rotation=30, ha='right')
ax.set_yticks(range(len(yticks)))
ax.set_yticklabels(yticks)
ax.set_xlabel('Official primary category')
ax.set_title('Official category composition inside each discovered topic (percent of cluster)')
for i in range(mat.shape[0]):
    for j in range(mat.shape[1]):
        v = mat[i,j]
        if v >= 8:
            ax.text(j, i, f'{v:.0f}', ha='center', va='center', fontsize=7, color='#1a1a1a' if v < 60 else 'white')
cbar = fig.colorbar(im, ax=ax, shrink=0.9)
cbar.set_label('Share of cluster (%)')
savefig('topic_composition_heatmap.png')

# 2. Topic share per year stacked area
sy = km['Share per year (%)']
year_cols = [str(y) for y in range(2016, 2027)]
# sort topics by total share desc (same as topic_order)
labels = [topic_names[cid] for cid in topic_order]
vals = []
for cid in topic_order:
    row = next(r for r in sy if int(r['Cluster']) == cid)
    vals.append([row[y] for y in year_cols])
vals = np.array(vals)
fig, ax = plt.subplots(figsize=(13, 6.5))
colors = [P2[1],P2[2],P2[3],P2[4],P2[5],P2[6],P2[7],P2[8],P2[9],P1[0],P1[1],P1[4],P2[0],'#6c757d','#adb5bd','#457b9d','#b08968','#7f5539']
ax.stackplot(year_cols, vals, labels=labels, colors=colors[:len(labels)], alpha=0.9, linewidth=0.3, edgecolor='white')
ax.set_xlim(year_cols[0], year_cols[-1])
ax.set_ylim(0, 100)
ax.set_ylabel('Share of abstracts in year (%)')
ax.set_xlabel('Year')
ax.set_title('Topic share per year (each year sums to 100%)')
ax.legend(loc='upper left', bbox_to_anchor=(1.01, 1.0), fontsize=7.5, frameon=False, ncol=1)
ax.margins(x=0)
savefig('topic_share_by_year.png')

# 3. Confusion matrix heatmap
cm = knn['Confusion matrix (% of the official category)']
cols = ['cs.AI','cs.CL','cs.CV','cs.IR','cs.LG','cs.NE','cs.RO','stat.ML']
mat = np.array([[r[c] for c in cols] for r in cm])
fig, ax = plt.subplots(figsize=(10.5, 7.5))
im = ax.imshow(mat, cmap=CMAP_HEAT, vmin=0, vmax=100, aspect='auto')
ax.set_xticks(range(len(cols)))
ax.set_xticklabels(cols, rotation=30, ha='right')
ax.set_yticks(range(len(cols)))
ax.set_yticklabels([r['primary'] for r in cm])
ax.set_xlabel('Predicted primary category')
ax.set_ylabel('Official primary category')
ax.set_title('k-NN confusion matrix (percent of official category row)')
for i in range(mat.shape[0]):
    for j in range(mat.shape[1]):
        v = mat[i,j]
        ax.text(j, i, f'{v:.1f}', ha='center', va='center', fontsize=8,
                color='white' if v > 50 else '#1a1a1a')
fig.colorbar(im, ax=ax, shrink=0.85, label='Percent of row')
savefig('confusion_matrix_heatmap.png')

# 4. Per-category precision recall F1
rep = [r for r in knn['Report'] if r['index'] not in ('accuracy','macro avg','weighted avg')]
cats_r = [r['index'] for r in rep]
x = np.arange(len(cats_r))
w = 0.26
fig, ax = plt.subplots(figsize=(12, 5.5))
ax.bar(x-w, [r['precision'] for r in rep], width=w, label='Precision', color=P2[2])
ax.bar(x,   [r['recall'] for r in rep], width=w, label='Recall', color=P2[5])
ax.bar(x+w, [r['f1-score'] for r in rep], width=w, label='F1-score', color=P1[0])
ax.set_xticks(x)
ax.set_xticklabels(cats_r)
ax.set_ylim(0, 1.0)
ax.set_ylabel('Score')
ax.set_xlabel('Official primary category')
ax.set_title('k-NN precision, recall and F1-score by category (test set)')
ax.legend(ncol=3, frameon=False)
ax.yaxis.grid(True)
savefig('knn_precision_recall_f1.png')

# 5. k-NN accuracy vs baselines
bl = knn['Baselines']
methods = ['Random by\ncategory share', 'Always largest\ncategory (cs.CV)', 'k-NN strict', 'k-NN lenient', 'k-NN coarse']
vals_m = [bl['Random, by category share'], bl['Always the largest category'], float(ss['Accuracy (strict)']), float(ss['Accuracy (lenient)']), float(ss['Accuracy (coarse)'])]
colors_m = [P2[4], P2[6], P2[2], P2[1], P1[0]]
fig, ax = plt.subplots(figsize=(11, 5))
bars = ax.bar(methods, vals_m, color=colors_m, edgecolor='#444444', linewidth=0.4)
ax.set_ylim(0, 1.0)
ax.set_ylabel('Accuracy')
ax.set_title('k-NN accuracy compared with baselines')
for b,v in zip(bars, vals_m):
    ax.text(b.get_x()+b.get_width()/2, v+0.015, f'{v*100:.1f}%', ha='center', va='bottom', fontsize=9)
ax.yaxis.grid(True)
savefig('knn_baselines.png')

# 6. Success criteria dashboard
sc = data['Success criteria']
labels_sc = [r['Criterion'] + '\n' + r['Metric'] for r in sc]
verdicts = [r['Verdict'] for r in sc]
vcolor = []
for v in verdicts:
    vl = v.lower()
    if vl.startswith('met'): vcolor.append(P2[2])
    elif 'mostly' in vl: vcolor.append(P1[1])
    elif vl.startswith('partial'): vcolor.append(P2[5])
    elif vl.startswith('modest'): vcolor.append(P2[7])
    else: vcolor.append('#999999')
# numeric for plotting
vnum = []
for v in verdicts:
    vl=v.lower()
    if vl.startswith('met'): vnum.append(3)
    elif 'mostly' in vl: vnum.append(2.5)
    elif vl.startswith('partial'): vnum.append(2)
    elif vl.startswith('modest'): vnum.append(1)
    else: vnum.append(0)
fig, ax = plt.subplots(figsize=(12, 5.5))
y = np.arange(len(labels_sc))
bars = ax.barh(y, vnum, color=vcolor, edgecolor='#444444', linewidth=0.3)
ax.set_yticks(y)
ax.set_yticklabels(labels_sc, fontsize=8.5)
ax.set_xlim(0, 3.6)
ax.set_xticks([1,2,2.5,3])
ax.set_xticklabels(['Modest','Partial','Mostly met','Met'])
ax.set_xlabel('Verdict level')
ax.set_title('Success criteria verdicts by criterion')
for i,(b,v) in enumerate(zip(bars, verdicts)):
    ax.text(b.get_width()+0.05, b.get_y()+b.get_height()/2, v, va='center', fontsize=7.5)
ax.invert_yaxis()
ax.xaxis.grid(True)
savefig('success_criteria_dashboard.png')

# 7. Top global rules by lift
top = ap['Top global rules by lift'][:15][::-1]
fig, ax = plt.subplots(figsize=(11, 6.5))
y = np.arange(len(top))
ax.barh(y, [r['lift'] for r in top], color=P2[2], edgecolor='#444444', linewidth=0.3)
ax.set_yticks(y)
ax.set_yticklabels([r['Rule'] for r in top], fontsize=8.5)
ax.set_xlabel('Lift')
ax.set_title('Top 15 global association rules by lift')
for i,r in enumerate(top):
    ax.text(r['lift']+0.15, i, f"lift={r['lift']:.2f}, conf={r['confidence']:.2f}", va='center', fontsize=7)
ax.xaxis.grid(True)
savefig('global_rules_top.png')

# 8. Topic rules by lift/enrichment
best_rules = sorted(ap['Best rule per topic'], key=lambda x:x['Enrichment'])
fig, ax = plt.subplots(figsize=(12, 6.5))
y = np.arange(len(best_rules))
ax.barh(y, [r['Enrichment'] for r in best_rules], color=P1[0], edgecolor='#444444', linewidth=0.3, label='Enrichment')
ax.set_yticks(y)
ax.set_yticklabels([r['Topic'] for r in best_rules], fontsize=8.5)
ax.set_xlabel('Enrichment (lift in topic / lift overall)')
ax.set_title('Best topic-specific rule per topic, ranked by enrichment')
for i,r in enumerate(best_rules):
    ax.text(r['Enrichment']+0.2, i, f"{r['Rule']} (lift {r['Lift in topic']:.2f})", va='center', fontsize=6.8)
ax.xaxis.grid(True)
ax.set_xlim(0, max(r['Enrichment'] for r in best_rules)*1.55)
savefig('topic_rules_enrichment.png')

# 9. Topic quality scatter (size vs silhouette)
tq = km['Topic quality']
fig, ax = plt.subplots(figsize=(11, 6))
xs = [t['Size'] for t in tq]
ys = [t['Silhouette'] for t in tq]
names = [t['Topic'] for t in tq]
colors_s = []
for t in tq:
    if t['Silhouette'] < 0: colors_s.append(P2[8])
    elif t['Silhouette'] < 0.005: colors_s.append(P2[6])
    elif t['Silhouette'] < 0.015: colors_s.append(P2[5])
    else: colors_s.append(P2[2])
ax.scatter(xs, ys, s=80, c=colors_s, edgecolor='#333333', linewidth=0.5, zorder=3)
for x0,y0,nm in zip(xs,ys,names):
    ax.annotate(nm, (x0,y0), textcoords='offset points', xytext=(5,4), fontsize=7)
ax.axhline(0, color='#888888', linewidth=0.8, linestyle=(0,(5,2)))
ax.set_xlabel('Topic size (number of abstracts)')
ax.set_ylabel('Silhouette score')
ax.set_title('Topic quality: size versus silhouette score')
ax.xaxis.grid(True)
ax.yaxis.grid(True)
savefig('topic_size_vs_silhouette.png')

# 10. K selection plot
sel_rows = km['Selection']
ks = [int(r['k']) for r in sel_rows]
sil = [r['Silhouette'] for r in sel_rows]
dbi = [r['Davies-Bouldin'] for r in sel_rows]
inert = [r['Inertia'] for r in sel_rows]
fig, ax1 = plt.subplots(figsize=(11,5.5))
ax1.plot(ks, sil, marker='o', color=P2[2], linewidth=2, label='Silhouette')
ax1.axvline(18, color=P1[4], linestyle=(0,(5,2)), linewidth=1.2, label='Chosen k = 18')
ax1.set_xlabel('k (number of clusters)')
ax1.set_ylabel('Silhouette score', color=P2[2])
ax1.tick_params(axis='y', labelcolor=P2[2])
ax2 = ax1.twinx()
ax2.plot(ks, dbi, marker='s', color=P2[6], linewidth=2, label='Davies-Bouldin')
ax2.set_ylabel('Davies-Bouldin index', color=P2[6])
ax2.tick_params(axis='y', labelcolor=P2[6])
ax2.spines['top'].set_visible(False)
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1+lines2, labels1+labels2, loc='upper center', frameon=False, ncol=3)
ax1.set_title('Cluster selection metrics across candidate values of k')
ax1.grid(True, axis='y')
savefig('k_selection_metrics.png')

# 11. Yearly accuracy
ay = knn['Accuracy by year']
fig, ax = plt.subplots(figsize=(11,5))
yrs = [str(r['year']) for r in ay]
ax.plot(yrs, [r['Strict'] for r in ay], marker='o', color=P2[2], linewidth=2, label='Strict accuracy')
ax.plot(yrs, [r['Lenient'] for r in ay], marker='s', color=P1[0], linewidth=2, label='Lenient accuracy')
ax.set_ylim(0,1)
ax.set_xlabel('Year')
ax.set_ylabel('Accuracy')
ax.set_title('k-NN accuracy by publication year')
ax.legend(frameon=False)
ax.yaxis.grid(True)
savefig('knn_accuracy_by_year.png')

# 12. Confidence calibration
cq = knn['Accuracy by confidence quartile']
fig, ax = plt.subplots(figsize=(10,5))
labels_q = [r['Confidence (group)'] for r in cq]
accs = [r['Strict'] for r in cq]
confs = [r['Confidence'] for r in cq]
x = np.arange(len(labels_q))
ax.bar(x-0.18, confs, width=0.35, label='Mean vote confidence', color=P2[4])
ax.bar(x+0.18, accs, width=0.35, label='Strict accuracy', color=P2[2])
ax.set_xticks(x)
ax.set_xticklabels(labels_q)
ax.set_ylim(0,1)
ax.set_ylabel('Score')
ax.set_title('k-NN confidence and accuracy by confidence quartile')
ax.legend(frameon=False)
ax.yaxis.grid(True)
savefig('knn_confidence_quartiles.png')

# 13. Topic evolution top movers (absolute change)
ch = km['Change between first and last year']
ch_sorted2 = sorted(ch, key=lambda r: r['Change (points)'])
fig, ax = plt.subplots(figsize=(12,6.5))
names_c = [r['Topic'] for r in ch_sorted2]
vals_c = [r['Change (points)'] for r in ch_sorted2]
colors_c = [P2[2] if v>0 else P1[4] for v in vals_c]
y = np.arange(len(names_c))
ax.barh(y, vals_c, color=colors_c, edgecolor='#444444', linewidth=0.3)
ax.axvline(0, color='#333333', linewidth=0.8)
ax.set_yticks(y)
ax.set_yticklabels(names_c, fontsize=8)
ax.set_xlabel('Change in share (percentage points), 2016 to 2026')
ax.set_title('Topic share change from first to last year')
for i,v in enumerate(vals_c):
    ax.text(v + (0.2 if v>=0 else -0.2), i, f'{v:+.1f}', va='center', ha='left' if v>=0 else 'right', fontsize=7)
ax.xaxis.grid(True)
savefig('topic_change.png')

# 14. Purity per topic (primary vs listed)
pt = km['External agreement']['Per topic']
pt_sorted = sorted(pt, key=lambda r: r['Purity (primary, %)'])
fig, ax = plt.subplots(figsize=(12,6.5))
y = np.arange(len(pt_sorted))
ax.barh(y-0.18, [r['Purity (primary, %)'] for r in pt_sorted], height=0.35, label='Purity (primary category)', color=P2[6])
ax.barh(y+0.18, [r['Purity (listed, %)'] for r in pt_sorted], height=0.35, label='Purity (any listed category)', color=P2[2])
ax.set_yticks(y)
ax.set_yticklabels([r['Topic'] for r in pt_sorted], fontsize=8)
ax.set_xlabel('Purity (%)')
ax.set_title('Cluster purity per topic under two label definitions')
ax.legend(frameon=False, loc='lower right')
ax.xaxis.grid(True)
ax.set_xlim(0,105)
savefig('topic_purity_comparison.png')


# 12) extra figures from saved project artifacts (best-effort)
try:
    import joblib
    from scipy import sparse
    from sklearn.model_selection import train_test_split
    from collections import Counter
    BASE = ROOT.parent

    tt_path = BASE/'Data/Maps/TopTerms.json'
    if tt_path.exists():
        tt = json.load(open(tt_path, encoding='utf-8'))
        terms = list(tt['all']['terms'].keys())[:20]
        vals = [tt['all']['terms'][t] for t in terms]
        fig,ax = plt.subplots(figsize=(12,5.0))
        ax.barh(list(reversed(terms)), list(reversed(vals)), color=P2[2], edgecolor='#444', linewidth=0.3)
        ax.set_xlabel('Mean TF-IDF weight'); ax.set_title('Top TF-IDF terms across the whole working corpus')
        ax.grid(True, axis='x'); savefig('TopTermsOverall.png')

        cats=[c for c in ['cs.CV','cs.AI','cs.LG','cs.CL','cs.RO','cs.IR','stat.ML','cs.NE'] if c in tt]
        cat_colors={'cs.CV':P2[2],'cs.AI':P2[5],'cs.LG':P1[0],'cs.CL':P2[1],'cs.RO':P2[6],'cs.IR':P2[3],'stat.ML':P2[7],'cs.NE':P2[8]}
        n=len(cats); cols=3; rows_n=(n+cols-1)//cols
        fig, axes = plt.subplots(rows_n, cols, figsize=(15,3.8*rows_n), squeeze=False)
        for i,cat in enumerate(cats):
            ax=axes[i//cols][i%cols]
            tdict=tt[cat]['terms']; tnames=list(tdict.keys())[:10]; tvals=[tdict[t] for t in tnames]
            ax.barh(list(reversed(tnames)), list(reversed(tvals)), color=cat_colors.get(cat,P2[2]), edgecolor='#444', linewidth=0.2)
            ax.set_title(cat); ax.grid(True, axis='x'); ax.tick_params(labelsize=8)
        for j in range(i+1, rows_n*cols): axes[j//cols][j%cols].axis('off')
        fig.suptitle('Top TF-IDF terms by primary category (available categories)', y=1.01, fontsize=13)
        savefig('TopTermsByCategory.png')

    dist_p = BASE/'Models/KMeans/Distances2000-822eb6140512424c.joblib'
    corr_p = BASE/'Models/KMeans/DistanceCorrelation2000-822eb6140512424c.joblib'
    if dist_p.exists() and corr_p.exists():
        idx_d, y_d, Dc, De, Dj = joblib.load(dist_p)
        corr = joblib.load(corr_p)
        fig,ax = plt.subplots(figsize=(6.5,4.8))
        im=ax.imshow(corr.values, cmap=cmap, vmin=0.8, vmax=1.0)
        ax.set_xticks(range(len(corr.columns))); ax.set_xticklabels(corr.columns)
        ax.set_yticks(range(len(corr.index))); ax.set_yticklabels(corr.index)
        for i in range(len(corr.index)):
            for j in range(len(corr.columns)):
                ax.text(j,i,f"{corr.values[i,j]:.3f}", ha='center', va='center', color='#111', fontsize=11)
        ax.set_title('Pairwise agreement between distance rankings (sample of 2000)')
        plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04); savefig('DistanceAgreement.png')

        fig, axes = plt.subplots(1,3, figsize=(14,4.2))
        for ax, mat, name, color in [(axes[0],Dc,'Cosine distance',P2[2]),(axes[1],De,'Euclidean distance',P2[5]),(axes[2],Dj,'Jaccard distance',P1[0])]:
            tri = mat[np.triu_indices_from(mat, k=1)]
            if len(tri) > 200000:
                rng=np.random.default_rng(205); tri=rng.choice(tri, 200000, replace=False)
            ax.hist(tri, bins=50, color=color, edgecolor='white', linewidth=0.3, alpha=0.9)
            ax.set_title(name); ax.set_xlabel('Distance'); ax.set_ylabel('Pair count'); ax.grid(True, axis='y')
        savefig('DistanceHistograms.png')

        rng=np.random.default_rng(205); rows = rng.choice(len(Dc), size=300, replace=False)
        def neighbor_at_rank(Dm, row, rank):
            order = np.argsort(Dm[row]); order = order[order!=row]; return order[rank-1]
        ranks = [1,2,3,5,10,20,50]; agree_cj=[]; agree_ce=[]; agree_je=[]
        for rnk in ranks:
            cj=ce=je=0
            for row in rows:
                nc=neighbor_at_rank(Dc,row,rnk); ne=neighbor_at_rank(De,row,rnk); nj=neighbor_at_rank(Dj,row,rnk)
                cj += int(nc==nj); ce += int(nc==ne); je += int(nj==ne)
            n=len(rows); agree_cj.append(cj/n); agree_ce.append(ce/n); agree_je.append(je/n)
        fig,ax=plt.subplots(figsize=(9,4.6))
        ax.plot(ranks, agree_ce, marker='o', color=P2[2], label='Cosine vs Euclidean')
        ax.plot(ranks, agree_cj, marker='s', color=P2[5], label='Cosine vs Jaccard')
        ax.plot(ranks, agree_je, marker='^', color=P1[0], label='Euclidean vs Jaccard')
        ax.set_xlabel('Neighbour rank'); ax.set_ylabel('Agreement rate (same neighbour)')
        ax.set_title('Neighbour agreement across distance metrics (300 sampled anchors)')
        ax.set_ylim(0,1.05); ax.grid(True); ax.legend(frameon=False); savefig('DistanceNeighbours.png')

    stab_p = BASE/'Models/KMeans/Stability-822eb6140512424c.joblib'
    if stab_p.exists():
        stab = joblib.load(stab_p)
        ks = list(stab[1].keys()); aris = [float(stab[1][k]) for k in ks]
        fig,ax=plt.subplots(figsize=(8,4.2))
        bars=ax.bar([str(k) for k in ks], aris, color=[P2[2],P2[5],P1[0]], edgecolor='#444', linewidth=0.3)
        ax.set_xlabel('k (number of clusters)'); ax.set_ylabel('Adjusted Rand index (stability)')
        ax.set_title('K-means stability across random seeds (pairwise ARI)'); ax.set_ylim(0,1)
        for b,v in zip(bars,aris): ax.text(b.get_x()+b.get_width()/2, v+0.01, f"{v:.3f}", ha='center', fontsize=9)
        ax.grid(True, axis='y'); savefig('KStability.png')

        Xp=BASE/'Data/Processed/WorkingMatrix.npz'; Vp=BASE/'Data/Processed/Vectorizer.joblib'
        if Xp.exists() and Vp.exists():
            X=sparse.load_npz(Xp); vec=joblib.load(Vp); fn=np.array(vec.get_feature_names_out())
            fig, axes = plt.subplots(1,3, figsize=(16,5.2))
            for ax,k in zip(axes, [10,18,24]):
                model=stab[0][k]; centers=model.cluster_centers_
                rng=np.random.default_rng(205); samp=rng.choice(X.shape[0], size=10000, replace=False)
                pred=model.predict(X[samp]); sizes=pd.Series(pred).value_counts().head(3).index.tolist()
                lines=[]
                for cidx in sizes:
                    top = fn[np.argsort(centers[cidx])[-7:]][::-1]
                    lines.append(f"cluster {cidx}: "+", ".join(top[:7]))
                ax.axis('off'); ax.set_title(f'k = {k} (3 largest clusters)')
                ax.text(0.0,0.98, "\n\n".join(lines), transform=ax.transAxes, va='top', ha='left', fontsize=9, family='monospace', wrap=True)
            fig.suptitle('Top terms for candidate values of k (largest clusters)', y=1.01, fontsize=13)
            savefig('KCandidateTerms.png')

    map_p = BASE/'Models/KMeans/Map10000P40-822eb6140512424c.joblib'
    labels_p = BASE/'Models/KMeans/Artifacts/KMeansLabels.csv'
    clean_p = BASE/'Data/Processed/CleanWorking.csv'
    if map_p.exists() and labels_p.exists() and clean_p.exists():
        idx_m, X50, X2, y_primary, y_cat = joblib.load(map_p)
        labels_df=pd.read_csv(labels_p); df=pd.read_csv(clean_p)
        topic_map = labels_df.drop_duplicates('Cluster').set_index('Cluster')['Topic'].to_dict()
        colors18 = (P2 + [P1[0],P1[1],P1[4],P2[2],P2[5],P2[6],P2[8],P2[1]])[:18]
        fig,ax=plt.subplots(figsize=(12,7.2))
        for cidx in sorted(np.unique(y_primary)):
            mask = y_primary==cidx
            ax.scatter(X2[mask,0], X2[mask,1], s=4, alpha=0.45, color=colors18[int(cidx)%len(colors18)], label=topic_map.get(int(cidx),str(cidx)), rasterized=True)
        ax.set_title('t-SNE map of topic assignments (10,000 abstracts)')
        ax.set_xlabel('t-SNE dimension 1'); ax.set_ylabel('t-SNE dimension 2')
        ax.legend(markerscale=3, fontsize=6, ncol=2, frameon=False, bbox_to_anchor=(1.02,1), loc='upper left')
        savefig('TopicMap.png')

        years = df.loc[idx_m, 'year'].to_numpy() if 'year' in df.columns else None
        fig, axes = plt.subplots(1,3, figsize=(18,5.0))
        cat_list = sorted(pd.unique(y_cat))
        cat_palette = {c:col for c,col in zip(cat_list, [P2[2],P2[5],P1[0],P2[1],P2[6],P2[3],P2[7],P2[8]])}
        for ccat in cat_list:
            m=y_cat==ccat
            axes[0].scatter(X2[m,0],X2[m,1], s=3, alpha=0.35, color=cat_palette.get(ccat,P2[2]), label=ccat, rasterized=True)
        axes[0].set_title('Coloured by primary category'); axes[0].legend(markerscale=3, fontsize=7, frameon=False)
        if years is not None:
            sc = axes[1].scatter(X2[:,0],X2[:,1], s=3, alpha=0.35, c=years, cmap=LinearSegmentedColormap.from_list('yr',[P2[1],P2[3],P2[5],P2[8]]), rasterized=True)
            plt.colorbar(sc, ax=axes[1], fraction=0.046, pad=0.04)
        axes[1].set_title('Coloured by year')
        generic_id = labels_df.loc[labels_df['Topic'].str.contains('General AI and ML systems', na=False), 'Cluster']
        generic_id = int(generic_id.iloc[0]) if len(generic_id) else -1
        is_generic = y_primary==generic_id
        axes[2].scatter(X2[~is_generic,0],X2[~is_generic,1], s=3, alpha=0.25, color=P2[3], label='Other topics', rasterized=True)
        axes[2].scatter(X2[is_generic,0],X2[is_generic,1], s=3, alpha=0.35, color=P2[8], label='General AI/ML systems (generic)', rasterized=True)
        axes[2].set_title('Generic cluster highlighted'); axes[2].legend(markerscale=3, fontsize=7, frameon=False)
        for ax in axes: ax.set_xlabel('t-SNE 1'); ax.set_ylabel('t-SNE 2')
        savefig('TopicMapContext.png')

    # KNN validation figures
    vcos = BASE/'Models/KNN/ValidationCosine50-17a9b3d39a9d7b60.joblib'
    vjac = BASE/'Models/KNN/ValidationJaccard50-17a9b3d39a9d7b60.joblib'
    if vcos.exists() and vjac.exists() and clean_p.exists():
        inds_c, dist_c = joblib.load(vcos); inds_j, dist_j = joblib.load(vjac)
        df=pd.read_csv(clean_p)
        y_all = df['primary'].to_numpy(); X_idx_all = np.arange(len(df))
        X_trainval, X_test, y_trainval, y_test = train_test_split(X_idx_all, y_all, test_size=19998, random_state=205, stratify=y_all)
        X_train, X_val, y_train, y_val = train_test_split(X_trainval, y_trainval, test_size=9999, random_state=205, stratify=y_trainval)
        ranks = list(range(1,51)); same_c=[]; sim_c=[]; same_j=[]; sim_j=[]
        for rnk in ranks:
            nc = y_train[inds_c[:,rnk-1]]; nj = y_train[inds_j[:,rnk-1]]
            same_c.append((nc==y_val).mean()); same_j.append((nj==y_val).mean())
            sim_c.append(1 - dist_c[:,rnk-1].mean()); sim_j.append(1 - dist_j[:,rnk-1].mean())
        fig, axes = plt.subplots(1,2, figsize=(14,4.4))
        axes[0].plot(ranks, sim_c, color=P2[2], label='Cosine similarity'); axes[0].plot(ranks, sim_j, color=P2[5], label='Jaccard similarity')
        axes[0].set_xlabel('Neighbour rank'); axes[0].set_ylabel('Mean similarity'); axes[0].set_title('Mean neighbour similarity by rank'); axes[0].grid(True); axes[0].legend(frameon=False)
        axes[1].plot(ranks, same_c, color=P2[2], label='Cosine'); axes[1].plot(ranks, same_j, color=P2[5], label='Jaccard')
        axes[1].set_xlabel('Neighbour rank'); axes[1].set_ylabel('Same-category rate'); axes[1].set_title('Category agreement by neighbour rank'); axes[1].grid(True); axes[1].legend(frameon=False)
        savefig('KNNValidation.png')

        ks = list(range(1,51)); acc_c=[]; acc_j=[]; acc_c_un=[]
        for k in ks:
            pred=[]; pred_u=[]
            for i in range(len(X_val)):
                neigh = inds_c[i,:k]; labs = y_train[neigh]; sims = 1 - dist_c[i,:k]
                w={}
                for lab,s in zip(labs,sims): w[lab]=w.get(lab,0.0)+float(s)
                pred.append(max(w.items(), key=lambda x:x[1])[0])
                pred_u.append(Counter(labs).most_common(1)[0][0])
            acc_c.append((np.array(pred)==y_val).mean()); acc_c_un.append((np.array(pred_u)==y_val).mean())
            predj=[]
            for i in range(len(X_val)):
                neigh = inds_j[i,:k]; labs = y_train[neigh]; sims = 1 - dist_j[i,:k]
                w={}
                for lab,s in zip(labs,sims): w[lab]=w.get(lab,0.0)+float(s)
                predj.append(max(w.items(), key=lambda x:x[1])[0])
            acc_j.append((np.array(predj)==y_val).mean())
        acc_c=np.array(acc_c); acc_j=np.array(acc_j); acc_c_un=np.array(acc_c_un)
        fig,ax=plt.subplots(figsize=(10,4.5))
        ax.plot(ks, acc_c, color=P2[2], label='Cosine weighted'); ax.plot(ks, acc_c_un, color=P2[3], linestyle='--', label='Cosine unweighted')
        ax.plot(ks, acc_j, color=P2[5], label='Jaccard weighted'); ax.axvline(10, color=P2[8], linestyle=':', linewidth=1.2, label='Selected k=10')
        ax.set_xlabel('k'); ax.set_ylabel('Validation accuracy'); ax.set_title('Validation accuracy by k and metric'); ax.grid(True); ax.legend(frameon=False)
        savefig('KNNKSweep.png')
        fig,ax=plt.subplots(figsize=(8.5,4.2))
        labels_k=['Cosine weighted','Cosine unweighted','Jaccard weighted']; vals_k=[acc_c[9], acc_c_un[9], acc_j[9]]
        bars=ax.bar(labels_k, vals_k, color=[P2[2],P2[3],P2[5]], edgecolor='#444', linewidth=0.3)
        ax.set_ylim(0,max(vals_k)*1.18)
        for b,v in zip(bars,vals_k): ax.text(b.get_x()+b.get_width()/2, v+0.003, f"{v*100:.2f}%", ha='center', fontsize=9)
        ax.set_ylabel('Validation accuracy'); ax.set_title('Validation comparison at k=10'); ax.grid(True, axis='y'); savefig('KNNMetrics.png')
        gap = acc_c - acc_j
        fig,ax=plt.subplots(figsize=(10,4.2))
        ax.plot(ks, gap*100, color=P2[2], marker='o', markersize=3); ax.axhline(0, color='#666', linewidth=0.8)
        ax.fill_between(ks, 0, gap*100, where=gap>=0, color=P2[3], alpha=0.5)
        ax.set_xlabel('k'); ax.set_ylabel('Accuracy gap (percentage points)'); ax.set_title('Cosine minus Jaccard validation accuracy by k'); ax.grid(True)
        savefig('KNNMetricGap.png')

    # Apriori figures
    tr_p = BASE/'Models/Apriori/Transactions-48826d8a411a-e2763d398f99d860.joblib'
    sw_p = BASE/'Models/Apriori/Sweep-48826d8a411a-Max3-e2763d398f99d860.joblib'
    cp_p = BASE/'Models/Apriori/Comparison-48826d8a411a-Max3-e2763d398f99d860.joblib'
    if tr_p.exists():
        Xbin, dfbin, y_ap = joblib.load(tr_p)
        sizes = np.asarray(Xbin.sum(axis=1)).ravel()
        fig, axes = plt.subplots(1,2, figsize=(14,4.4))
        axes[0].hist(sizes, bins=40, color=P2[2], edgecolor='white', linewidth=0.3)
        axes[0].set_xlabel('Terms per abstract (transaction size)'); axes[0].set_ylabel('Number of abstracts'); axes[0].set_title('Transaction size distribution'); axes[0].grid(True, axis='y')
        item_freq = np.asarray(Xbin.sum(axis=0)).ravel() / Xbin.shape[0]
        item_freq_sorted = np.sort(item_freq)[::-1]
        axes[1].plot(range(1,len(item_freq_sorted)+1), item_freq_sorted*100, color=P2[5], linewidth=1.5)
        axes[1].set_xlabel('Item rank'); axes[1].set_ylabel('Document frequency (%)'); axes[1].set_title('Item frequency distribution'); axes[1].grid(True); axes[1].set_xlim(1, len(item_freq_sorted))
        savefig('AprioriTransactions.png')
    if sw_p.exists():
        sweep = joblib.load(sw_p)
        item_col = next((c for c in sweep.columns if 'itemset' in c.lower()), None)
        time_col = next((c for c in sweep.columns if 'time' in c.lower() or 'second' in c.lower()), None)
        x = sweep.index.astype(float)
        fig, ax1 = plt.subplots(figsize=(9,4.4))
        if item_col:
            ax1.plot(x, sweep[item_col], marker='o', color=P2[2], label='Frequent itemsets'); ax1.set_ylabel('Frequent itemsets')
        ax1.set_xlabel('Minimum support'); ax1.grid(True)
        if time_col:
            ax2=ax1.twinx(); ax2.plot(x, sweep[time_col], marker='s', color=P2[5], label='Runtime (s)'); ax2.set_ylabel('Runtime (s)')
            l1,la1=ax1.get_legend_handles_labels(); l2,la2=ax2.get_legend_handles_labels(); ax1.legend(l1+l2,la1+la2, frameon=False)
        ax1.set_title('Support sweep: frequent itemsets and runtime'); savefig('AprioriSupport.png')
        fig,ax=plt.subplots(figsize=(9,4.4))
        if item_col:
            ax.plot(x, sweep[item_col], marker='o', color=P2[1], label='Frequent itemsets'); ax.set_ylabel('Frequent itemsets')
        ax.set_xlabel('Minimum support')
        if time_col:
            ax2=ax.twinx(); ax2.plot(x, sweep[time_col], marker='s', color=P2[8], label='Runtime (s)'); ax2.set_ylabel('Runtime (s)')
            l1,la1=ax.get_legend_handles_labels(); l2,la2=ax2.get_legend_handles_labels(); ax.legend(l1+l2,la1+la2, frameon=False)
        ax.set_title('FP-Growth exploration at lower support thresholds'); ax.grid(True); savefig('FPGrowthLowSupport.png')
    if cp_p.exists():
        comp = joblib.load(cp_p)
        fig, axes = plt.subplots(1,2, figsize=(12,4.4))
        if 'Apriori seconds' in comp.columns:
            xv = comp.index.astype(str)
            axes[0].plot(xv, comp['Apriori seconds'], marker='o', color=P2[2], label='Apriori')
            axes[0].plot(xv, comp['FP-Growth seconds'], marker='s', color=P2[5], label='FP-Growth')
            axes[0].set_title('Runtime by minimum support'); axes[0].set_xlabel('Minimum support'); axes[0].set_ylabel('Seconds'); axes[0].grid(True); axes[0].legend(frameon=False)
            axes[1].bar(np.arange(len(xv))-0.18, comp['Itemsets'], width=0.36, color=P2[2], label='Itemsets')
            axes[1].set_xticks(range(len(xv))); axes[1].set_xticklabels(xv)
            axes[1].set_title('Frequent itemsets and agreement'); axes[1].set_xlabel('Minimum support'); axes[1].set_ylabel('Itemsets'); axes[1].grid(True, axis='y')
            for i,(a,v) in enumerate(zip(comp['Same itemsets'].astype(int), comp['Itemsets'])):
                axes[1].text(i, v+5, 'same' if a else 'diff', ha='center', fontsize=8, color=P2[1])
        savefig('AprioriVsFPGrowth.png')
    
    # Compact topic terms figure (replaces busy 6x3 panel)
    try:
        tt_path = BASE/'Models/KMeans/Artifacts/TopicTable.csv'
        if tt_path.exists():
            tdf = pd.read_csv(tt_path)
            rows=[]
            for _,r in tdf.iterrows():
                terms = [t.strip() for t in str(r['Top terms']).split(',')[:5]]
                rows.append({'Topic': r['Topic'], 'terms': terms})
            rows = rows[:18]
            fig, ax = plt.subplots(figsize=(12.5, 5.8))
            ax.axis('off')
            col_labels = ['Topic'] + [f'Top {i}' for i in range(1,6)]
            cell_text = [[r['Topic']] + r['terms'] for r in rows]
            tbl = ax.table(cellText=cell_text, colLabels=col_labels, loc='center', cellLoc='left', colLoc='left')
            tbl.auto_set_font_size(False)
            tbl.set_fontsize(7.3)
            tbl.scale(1, 1.12)
            pal = (P2 + [P1[0],P1[1],P1[4],P2[2],P2[5],P2[6],P2[8],P2[1]])[:18]
            import matplotlib.colors as mcolors
            for (row,col), cell in tbl.get_celld().items():
                cell.set_edgecolor('#dddddd')
                if row==0:
                    cell.set_text_props(weight='bold', color='white')
                    cell.set_facecolor(P2[1])
                else:
                    basec = pal[(row-1) % len(pal)]
                    rgb = mcolors.to_rgb(basec)
                    light = tuple(0.85 + 0.15*c for c in rgb)
                    cell.set_facecolor(light if col==0 else (1,1,1))
                    if col==0:
                        cell.set_text_props(weight='bold', fontsize=6.8)
            ax.set_title('Top TF-IDF terms per discovered topic (5 terms per topic)', fontsize=10, pad=8)
            fig.tight_layout()
            savefig('TopicTermsCompact.png')
    except Exception as e:
        print('TopicTermsCompact skipped:', e)

    print('Artifact figures generated.')
except Exception as e:
    print('Artifact figure generation skipped:', e)

print('All figures generated.')
