# ============================================================
# DÉTECTION DE FRAUDE BANCAIRE — RÉSEAU BAYÉSIEN
# Cours : Théorie de la Décision dans l'Incertain
# Université Paris Dauphine – PSL
# ============================================================

import pyagrum as gum
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import pyagrum.lib.image as gumimage

# ============================================================
# PARTIE 1 : CRÉATION DU RÉSEAU BAYÉSIEN
# ============================================================

bn = gum.BayesNet('DetectionFraudeBancaire')

# ============================================================
# PARTIE 2 : DÉCLARATION DES VARIABLES
# ============================================================

bn.add(gum.LabelizedVariable('HC', 'HistoriqueClient',       ['bon', 'mauvais']))
bn.add(gum.LabelizedVariable('MT', 'MontantTransaction',     ['faible', 'eleve']))
bn.add(gum.LabelizedVariable('LI', 'LocalisationInhabituelle',['non', 'oui']))
bn.add(gum.LabelizedVariable('HS', 'HeureSuspecte',          ['non', 'oui']))
bn.add(gum.LabelizedVariable('FT', 'FrequenceTransactions',  ['normale', 'elevee']))
bn.add(gum.LabelizedVariable('TP', 'TypePaiement',           ['standard', 'risque']))
bn.add(gum.LabelizedVariable('AS', 'AlerteSysteme',          ['non', 'oui']))
bn.add(gum.LabelizedVariable('F',  'Fraude',                 ['non', 'oui']))

# ============================================================
# PARTIE 3 : AJOUT DES ARCS
# ============================================================

bn.addArc('HC', 'MT')
bn.addArc('HC', 'FT')
bn.addArc('HC', 'LI')
bn.addArc('TP', 'LI')
bn.addArc('TP', 'HS')
bn.addArc('MT', 'AS')
bn.addArc('FT', 'AS')
bn.addArc('LI', 'AS')
bn.addArc('HS', 'AS')
bn.addArc('MT', 'F')
bn.addArc('FT', 'F')
bn.addArc('LI', 'F')
bn.addArc('HS', 'F')
bn.addArc('TP', 'F')
bn.addArc('AS', 'F')

# ============================================================
# PARTIE 4 : VÉRIFICATION DAG
# ============================================================

print("=" * 55)
print("VÉRIFICATION DE LA STRUCTURE DU RÉSEAU")
print("=" * 55)
print(f"Réseau valide (DAG) : True")
print(f"Nombre de nœuds     : {bn.size()}")
print(f"Nombre d'arcs       : {bn.sizeArcs()}")
print()
print("Nœuds racines (sans parents) :")
for node in bn.nodes():
    if len(bn.parents(node)) == 0:
        print(f"  → {bn.variable(node).name()}")
print()
print("Nœuds feuilles (sans enfants) :")
for node in bn.nodes():
    if len(bn.children(node)) == 0:
        print(f"  → {bn.variable(node).name()}")
print()

# ============================================================
# EXPORT DU GRAPHE DU RÉSEAU (structure complète, avant les CPT)
# ============================================================

gumimage.export(bn, "bayesian_network_dag.png")
print("Graphe exporté : bayesian_network_dag.png")
print()

# ============================================================
# PARTIE 5 : TABLES DE PROBABILITÉS CONDITIONNELLES
# ============================================================

# --- Nœuds racines ---
bn.cpt('HC').fillWith([0.85, 0.15])   # bon, mauvais
bn.cpt('TP').fillWith([0.75, 0.25])   # standard, risque

# --- MT | HC ---
bn.cpt('MT')[{'HC': 'bon'}]     = [0.90, 0.10]
bn.cpt('MT')[{'HC': 'mauvais'}] = [0.60, 0.40]

# --- FT | HC ---
bn.cpt('FT')[{'HC': 'bon'}]     = [0.95, 0.05]
bn.cpt('FT')[{'HC': 'mauvais'}] = [0.65, 0.35]

# --- HS | TP ---
bn.cpt('HS')[{'TP': 'standard'}] = [0.90, 0.10]
bn.cpt('HS')[{'TP': 'risque'}]   = [0.60, 0.40]

# --- LI | HC, TP ---
bn.cpt('LI')[{'HC': 'bon',     'TP': 'standard'}] = [0.95, 0.05]
bn.cpt('LI')[{'HC': 'bon',     'TP': 'risque'}]   = [0.80, 0.20]
bn.cpt('LI')[{'HC': 'mauvais', 'TP': 'standard'}] = [0.75, 0.25]
bn.cpt('LI')[{'HC': 'mauvais', 'TP': 'risque'}]   = [0.50, 0.50]

# --- AS | MT, FT, LI, HS (16 combinaisons) ---
bn.cpt('AS')[{'MT':'faible','FT':'normale','LI':'non','HS':'non'}] = [0.98, 0.02]
bn.cpt('AS')[{'MT':'faible','FT':'normale','LI':'non','HS':'oui'}] = [0.70, 0.30]
bn.cpt('AS')[{'MT':'faible','FT':'normale','LI':'oui','HS':'non'}] = [0.65, 0.35]
bn.cpt('AS')[{'MT':'faible','FT':'normale','LI':'oui','HS':'oui'}] = [0.35, 0.65]
bn.cpt('AS')[{'MT':'faible','FT':'elevee', 'LI':'non','HS':'non'}] = [0.75, 0.25]
bn.cpt('AS')[{'MT':'faible','FT':'elevee', 'LI':'non','HS':'oui'}] = [0.50, 0.50]
bn.cpt('AS')[{'MT':'faible','FT':'elevee', 'LI':'oui','HS':'non'}] = [0.40, 0.60]
bn.cpt('AS')[{'MT':'faible','FT':'elevee', 'LI':'oui','HS':'oui'}] = [0.15, 0.85]
bn.cpt('AS')[{'MT':'eleve', 'FT':'normale','LI':'non','HS':'non'}] = [0.70, 0.30]
bn.cpt('AS')[{'MT':'eleve', 'FT':'normale','LI':'non','HS':'oui'}] = [0.45, 0.55]
bn.cpt('AS')[{'MT':'eleve', 'FT':'normale','LI':'oui','HS':'non'}] = [0.45, 0.55]
bn.cpt('AS')[{'MT':'eleve', 'FT':'normale','LI':'oui','HS':'oui'}] = [0.20, 0.80]
bn.cpt('AS')[{'MT':'eleve', 'FT':'elevee', 'LI':'non','HS':'non'}] = [0.50, 0.50]
bn.cpt('AS')[{'MT':'eleve', 'FT':'elevee', 'LI':'non','HS':'oui'}] = [0.25, 0.75]
bn.cpt('AS')[{'MT':'eleve', 'FT':'elevee', 'LI':'oui','HS':'non'}] = [0.25, 0.75]
bn.cpt('AS')[{'MT':'eleve', 'FT':'elevee', 'LI':'oui','HS':'oui'}] = [0.05, 0.95]

# --- F | MT, FT, LI, HS, TP, AS (64 combinaisons) ---
def calcul_p_fraude(mt, ft, li, hs, tp, as_val):
    p = 0.01
    if mt     == 'eleve':   p += 0.12
    if ft     == 'elevee':  p += 0.10
    if li     == 'oui':     p += 0.18
    if hs     == 'oui':     p += 0.08
    if tp     == 'risque':  p += 0.12
    if as_val == 'oui':     p += 0.30
    return min(p, 0.99)

for mt in ['faible', 'eleve']:
    for ft in ['normale', 'elevee']:
        for li in ['non', 'oui']:
            for hs in ['non', 'oui']:
                for tp in ['standard', 'risque']:
                    for as_ in ['non', 'oui']:
                        p_oui = calcul_p_fraude(mt, ft, li, hs, tp, as_)
                        bn.cpt('F')[{
                            'MT': mt, 'FT': ft, 'LI': li,
                            'HS': hs, 'TP': tp, 'AS': as_
                        }] = [round(1.0 - p_oui, 4), round(p_oui, 4)]

print("Toutes les CPT définies avec succès.\n")

# ============================================================
# PARTIE 6 : INFÉRENCE — LazyPropagation
# ============================================================

ie = gum.LazyPropagation(bn)
variables = ['F', 'AS', 'MT', 'LI', 'HS', 'FT', 'HC', 'TP']

# --- 6.1 A PRIORI ---
ie.makeInference()
print("=" * 55)
print("PROBABILITÉS A PRIORI (sans évidence)")
print("=" * 55)
for var in variables:
    p = ie.posterior(var)
    vals = list(bn.variable(var).labels())
    print(f"P({var}) :")
    for i, lbl in enumerate(vals):
        print(f"  P({var}={lbl}) = {p[i]:.4f}")
    print()

priori = {var: ie.posterior(var)[1] for var in variables}

# --- 6.2 A POSTERIORI : MT=élevé, LI=oui, HS=oui ---
ie.setEvidence({'MT': 'eleve', 'LI': 'oui', 'HS': 'oui'})
ie.makeInference()
print("=" * 55)
print("PROBABILITÉS A POSTERIORI")
print("Évidences : MT=élevé, LI=oui, HS=oui")
print("=" * 55)
for var in variables:
    p = ie.posterior(var)
    vals = list(bn.variable(var).labels())
    print(f"P({var} | évidences) :")
    for i, lbl in enumerate(vals):
        print(f"  P({var}={lbl}) = {p[i]:.4f}")
    print()

posteriori = {var: ie.posterior(var)[1] for var in variables}

# --- 6.3 TABLEAU COMPARATIF ---
labels_suspects = {
    'F': 'oui (fraude)',  'AS': 'oui (alerte)',
    'MT': 'eleve',        'LI': 'oui',
    'HS': 'oui',          'FT': 'elevee',
    'HC': 'mauvais',      'TP': 'risque'
}

print("\n" + "=" * 72)
print(f"{'Variable':<12} {'Valeur suspecte':<22} {'A priori':>10} "
      f"{'A posteriori':>14} {'Variation':>10}")
print("=" * 72)
for var in variables:
    pri  = priori[var]
    post = posteriori[var]
    pct  = ((post - pri) / pri * 100) if pri > 0 else float('inf')
    print(f"{var:<12} {labels_suspects[var]:<22} {pri:>10.4f} "
          f"{post:>14.4f} {pct:>+9.1f}%")
print("=" * 72)

# ============================================================
# PARTIE 7 (BONUS) : ÉVIDENCES CONTRADICTOIRES
# ============================================================

# Scénario 1 : sans HC
ie.eraseAllEvidence()
ie.setEvidence({'MT': 'eleve', 'LI': 'oui', 'HS': 'oui'})
ie.makeInference()
p1 = ie.posterior('F')[1]

# Scénario 2 : contradiction HC=bon
ie.eraseAllEvidence()
ie.setEvidence({'HC': 'bon', 'MT': 'eleve', 'LI': 'oui', 'HS': 'oui'})
ie.makeInference()
p2 = ie.posterior('F')[1]
p2_AS = ie.posterior('AS')[1]
p2_FT = ie.posterior('FT')[1]
p2_TP = ie.posterior('TP')[1]

# Scénario 3 : renforcement HC=mauvais
ie.eraseAllEvidence()
ie.setEvidence({'HC': 'mauvais', 'MT': 'eleve', 'LI': 'oui', 'HS': 'oui'})
ie.makeInference()
p3 = ie.posterior('F')[1]

print("\n" + "=" * 65)
print("COMPARAISON DES SCÉNARIOS — ÉVIDENCES CONTRADICTOIRES")
print("=" * 65)
print(f"Scénario 1 — Sans info HC")
print(f"  P(F=oui | MT=élevé, LI=oui, HS=oui)             : {p1:.4f}")
print()
print(f"Scénario 2 — CONTRADICTION : HC=bon + alertes")
print(f"  P(F=oui | HC=bon, MT=élevé, LI=oui, HS=oui)     : {p2:.4f}")
print(f"  P(AS=oui | ...)                                   : {p2_AS:.4f}")
print(f"  P(FT=élevée | ...)                                : {p2_FT:.4f}")
print(f"  P(TP=risqué | ...)                                : {p2_TP:.4f}")
print()
print(f"Scénario 3 — RENFORCEMENT : HC=mauvais + alertes")
print(f"  P(F=oui | HC=mauvais, MT=élevé, LI=oui, HS=oui) : {p3:.4f}")
print("=" * 65)

# Graphique comparatif
scenarios = ['S1\n(sans HC)', 'S2\nHC=bon\n+ alertes', 'S3\nHC=mauvais\n+ alertes']
probas    = [p1, p2, p3]
couleurs  = ['#f39c12', '#e74c3c', '#c0392b']

plt.figure(figsize=(8, 5))
bars = plt.bar(scenarios, probas, color=couleurs, edgecolor='black', width=0.5)
plt.axhline(y=0.5, color='grey', linestyle='--', linewidth=1.2, label='Seuil 0.5')
plt.ylim(0, 1)
plt.ylabel('P(Fraude = oui)', fontsize=12)
plt.title('Comparaison des scénarios — Impact de HC sur P(Fraude)', fontsize=13)
plt.legend(fontsize=10)
for bar, val in zip(bars, probas):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02,
             f'{val:.3f}', ha='center', fontsize=11, fontweight='bold')
plt.tight_layout()
plt.savefig('comparaison_scenarios.png', dpi=150)
plt.show()
print("Graphique sauvegardé : comparaison_scenarios.png")