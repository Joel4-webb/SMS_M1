# Cartographie systématique (SMS) - Approches Data-Centric AI pour les systèmes RAG

**Titre de l'étude :** *Préparation et qualité des données en amont des systèmes de génération augmentée par récupération (RAG) : une cartographie systématique*  
**Auteur :** Joël Kpinso-folly  
**Cadre :** M1 MIAGE / Université Paris Nanterre - Année universitaire 2026-2027  
**Protocole méthodologique :** Kitchenham & Charters (2007), Petersen et al. (2008, 2015) et Wohlin et al. (2022)

---

## Présentation du dépôt

Ce dépôt rassemble le package de reproductibilité associé au rapport final. Il permet de tracer l'ensemble du processus de recherche, de sélection, d'extraction de données et de génération des figures.

### Périmètre et traçabilité des requêtes
* **Base de données interrogée :** ACM Digital Library (ACM DL)
* **Date d'exécution des requêtes :** 23/11/2026
* **Entonnoir de sélection :** `64` résultats bruts $\rightarrow$ `46` études distinctes après dédoublonnage $\rightarrow$ **`10` études primaires retenues (`P1` à `P10`)**
* **Axes d'analyse :**
  * `QR1` : Nettoyage, déduplication et protection des données personnelles (PII) *(6/10)*
  * `QR2` : Stratégies de découpage (*chunking*) *(4/10)*
  * `QR3` : Métadonnées structurelles et graphes de connaissances (*GraphRAG*) *(2/10)*
  * `QR4` : Maturité et préparation des données (*Data Readiness*) *(7/10)*

---

## Contenu du dépôt

| Fichier | Description |
| :--- | :--- |
| `filtrage_zotero_46_articles.csv` | Liste des 46 articles distincts après dédoublonnage dans Zotero, accompagnée des décisions de sélection et des critères d'inclusion/exclusion (`CI1`-`CI5`, `CE1`-`CE5`). |
| `extraction_r3_10_etudes.csv` | Matrice d'extraction complète des 10 études primaires (`P1` à `P10`, colonnes `A` à `M`) consolidée après vérification sur texte intégral (métadonnées, axes `QR1`-`QR4`, type de recherche, méthode empirique, domaine/format et résultats clés). |
| `generer_graphiques_sms.py` | Script Python (`matplotlib`, `numpy`) permettant de régénérer à l'identique les 4 figures haute résolution (`300 DPI`) intégrées dans le rapport R3 et les transparents R4. |
| `figures/`  | Dossier contenant les 4 graphiques générés : `repartition_annee.png`, `repartition_support.png`, `repartition_axes.png` et `bubble_chart_sms.png`. |

---

## Reproduire les graphiques

Prérequis : Python 3.9+ avec `matplotlib` et `numpy` installés.

```bash
pip install matplotlib numpy
python generer_graphiques_sms.py