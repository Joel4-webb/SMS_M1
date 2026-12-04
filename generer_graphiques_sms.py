import matplotlib.pyplot as plt
import numpy as np

# Données consolidées de vos 10 études (après vérification sur texte intégral)
etudes = [
    {"id": "P1",  "annee": 2026, "support": "Conférence", "axes": ["QR1", "QR4"],               "type": "Solution Proposal",   "methode": "Design Science"},
    {"id": "P2",  "annee": 2026, "support": "Revue",      "axes": ["QR4"],                      "type": "Validation Research", "methode": "Lab. Experiment"},
    {"id": "P3",  "annee": 2025, "support": "Revue",      "axes": ["QR4"],                      "type": "Validation Research", "methode": "Lab. Experiment"},
    {"id": "P4",  "annee": 2026, "support": "Conférence", "axes": ["QR1", "QR2"],               "type": "Validation Research", "methode": "Lab. Experiment"},
    {"id": "P5",  "annee": 2026, "support": "Conférence", "axes": ["QR1"],                      "type": "Validation Research", "methode": "Lab. Experiment"},
    {"id": "P6",  "annee": 2025, "support": "Conférence", "axes": ["QR1"],                      "type": "Validation Research", "methode": "Lab. Exp. + Prototyping"},
    {"id": "P7",  "annee": 2025, "support": "Conférence", "axes": ["QR1", "QR4"],               "type": "Validation Research", "methode": "Lab. Exp. + Prototyping"},
    {"id": "P8",  "annee": 2025, "support": "Conférence", "axes": ["QR2", "QR4"],               "type": "Validation Research", "methode": "Lab. Experiment"},
    {"id": "P9",  "annee": 2026, "support": "Conférence", "axes": ["QR1", "QR2", "QR3", "QR4"], "type": "Validation Research", "methode": "Lab. Exp. + Prototyping"},
    {"id": "P10", "annee": 2026, "support": "Conférence", "axes": ["QR2", "QR3", "QR4"],        "type": "Validation Research", "methode": "Lab. Exp. + Prototyping"},
]

bleu_principal = "#183E6C"
bleu_clair = "#4A7BB7"
vert_sarcelle = "#2A8C82"
gris_texte = "#1F2937"

# 1. Répartition par année
annees = [2025, 2026]
nb_annees = [sum(1 for e in etudes if e["annee"] == a) for a in annees]

fig, ax = plt.subplots(figsize=(5, 3.6), dpi=300)
bars = ax.bar([str(a) for a in annees], nb_annees, color=[bleu_clair, bleu_principal], width=0.45)
ax.set_ylim(0, 7.5)
ax.set_ylabel("Nombre d'études", fontsize=9.5)
ax.set_title("Répartition par année de publication (n = 10)", fontsize=10, fontweight="bold", color=bleu_principal)
ax.spines[["top", "right"]].set_visible(False)
for b in bars:
    h = int(b.get_height())
    ax.text(b.get_x() + b.get_width()/2, h + 0.2, f"{h} ({h*10} %)", ha="center", fontsize=9, fontweight="bold")
plt.savefig("repartition_annee.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# 2. Répartition par support
supports = ["Conférence", "Revue"]
nb_supports = [sum(1 for e in etudes if e["support"] == s) for s in supports]

fig, ax = plt.subplots(figsize=(5, 3.6), dpi=300)
bars = ax.bar(supports, nb_supports, color=[bleu_principal, vert_sarcelle], width=0.45)
ax.set_ylim(0, 9.5)
ax.set_ylabel("Nombre d'études", fontsize=9.5)
ax.set_title("Répartition par support éditorial (n = 10)", fontsize=10, fontweight="bold", color=bleu_principal)
ax.spines[["top", "right"]].set_visible(False)
for b in bars:
    h = int(b.get_height())
    ax.text(b.get_x() + b.get_width()/2, h + 0.25, f"{h} ({h*10} %)", ha="center", fontsize=9, fontweight="bold")
plt.savefig("repartition_support.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# 3. Couverture par axe (comptage multi-axes)
axes_codes = ["QR1", "QR2", "QR3", "QR4"]
axes_noms = [
    "QR1 : Nettoyage,\nDédup. & PII",
    "QR2 : Découpage\n(Chunking)",
    "QR3 : Métadonnées\n& Graphes (KG)",
    "QR4 : Data Readiness\n& Maturité"
]
nb_axes = [sum(1 for e in etudes if code in e["axes"]) for code in axes_codes]

fig, ax = plt.subplots(figsize=(6.8, 3.8), dpi=300)
bars = ax.barh(axes_noms[::-1], nb_axes[::-1], color=bleu_principal, height=0.52)
ax.set_xlim(0, 8.5)
ax.set_xlabel("Nombre d'études (comptage multi-axes, 19 attributions)", fontsize=9)
ax.set_title("Couverture des quatre axes de recherche (QR1 à QR4)", fontsize=10, fontweight="bold", color=bleu_principal)
ax.spines[["top", "right"]].set_visible(False)
for b in bars:
    w = int(b.get_width())
    ax.text(w + 0.2, b.get_y() + b.get_height()/2, f"{w} / 10", va="center", fontsize=9, fontweight="bold")
plt.savefig("repartition_axes.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# 4. Bubble Chart à double facette (modèle Petersen et al., 2008)
axes_ordre = ["QR4", "QR3", "QR2", "QR1"]
axes_labels = [
    "QR4 : Data Readiness\n& Maturité",
    "QR3 : Métadonnées\n& Graphes (KG)",
    "QR2 : Découpage\n(Chunking)",
    "QR1 : Nettoyage,\nDédup. & PII"
]
types_ordre = ["Evaluation Research", "Validation Research", "Solution Proposal"]
types_labels = ["Evaluation\nResearch", "Validation\nResearch", "Solution\nProposal"]

methodes_ordre = ["Lab. Experiment", "Lab. Exp. + Prototyping", "Design Science"]
methodes_labels = ["Lab.\nExperiment", "Lab. Exp. +\nPrototyping", "Design\nScience"]

mat_types = np.array([
    [sum(1 for e in etudes if a in e["axes"] and e["type"] == t) for t in types_ordre]
    for a in axes_ordre
])
mat_methodes = np.array([
    [sum(1 for e in etudes if a in e["axes"] and e["methode"] == m) for m in methodes_ordre]
    for a in axes_ordre
])

fig, (ax_g, ax_d) = plt.subplots(1, 2, figsize=(10.5, 4.6), dpi=300, sharey=True,
                                 gridspec_kw={"wspace": 0.06})

for ax, mat, xlabels, couleur in [
    (ax_g, mat_types, types_labels, bleu_principal),
    (ax_d, mat_methodes, methodes_labels, vert_sarcelle)
]:
    ax.set_xlim(-0.6, len(xlabels) - 0.4)
    ax.set_ylim(-0.6, len(axes_labels) - 0.4)
    ax.set_xticks(range(len(xlabels)))
    ax.set_xticklabels(xlabels, fontsize=8.5, fontweight="bold", color=gris_texte)
    ax.grid(True, linestyle="--", alpha=0.35, color="#6E7B8B")
    ax.set_axisbelow(True)
    for y in range(mat.shape[0]):
        for x in range(mat.shape[1]):
            val = mat[y, x]
            if val > 0:
                ax.scatter(x, y, s=val * 280, color=couleur, alpha=0.85,
                           edgecolors="white", linewidth=1.5, zorder=3)
                ax.text(x, y, str(val), ha="center", va="center",
                        color="white", fontsize=9.5, fontweight="bold", zorder=4)
            else:
                ax.text(x, y, "0", ha="center", va="center", color="#9CA3AF", fontsize=8.5)

ax_g.set_yticks(range(len(axes_labels)))
ax_g.set_yticklabels(axes_labels, fontsize=9, fontweight="bold", color=gris_texte)
ax_g.set_title("Type de recherche (Wieringa et al.)", fontsize=10, fontweight="bold", color=bleu_principal, pad=10)
ax_d.set_title("Méthode empirique (Petersen et al.)", fontsize=10, fontweight="bold", color=vert_sarcelle, pad=10)
ax_g.spines[["top", "left"]].set_visible(False)
ax_d.spines[["top", "right"]].set_visible(False)

plt.savefig("bubble_chart_sms.png", dpi=300, bbox_inches="tight")
plt.close(fig)
print("Les 4 graphiques sont prêts dans le panneau Fichiers !")