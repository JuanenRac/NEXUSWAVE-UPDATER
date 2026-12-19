<p align="center">
  <img src="images/NEXUSWAVE_BANNER.svg" alt="NEXUSWAVE-UPDATER banner" width="100%">
</p>

# NEXUSWAVE-UPDATER

<p align="center">
  <a href="README.md">English</a> |
  <a href="README_spa.md">Español</a> |
  <a href="README_deu.md">Deutsch</a> |
  <b>Français</b> |
  <a href="README_ita.md">Italiano</a> |
  <a href="README_jpn.md">日本語</a> |
  <a href="README_zho.md">简体中文</a> |
  <a href="README_por.md">Português</a>
</p>

### Installe et met à jour NEXUSWAVE sur un ordinateur

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL--3.0--or--later-0284c7.svg" alt="License">
  <img src="https://img.shields.io/badge/Version-0.0.1-1d4ed8.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-scaffolding-94a3b8.svg" alt="Maturity">
</p>

---

**Où en est le projet :** version 0.0.1. Le moteur de mise à jour, la ligne de commande et les fenêtres n'ont été essayés qu'avec des tests automatiques. Aucun dépôt de la famille n'a de release et aucune clé de release n'est configurée. Rien n'a été essayé sur du matériel réel.

## Vue d'ensemble

NEXUSWAVE est une plateforme modulaire de nœuds, de sous-systèmes et d'outils pour générer, traiter, distribuer, surveiller et contrôler la radiodiffusion FM analogique. Elle travaille en MPX bande de base ; elle ne génère ni n'amplifie de RF.

Trouve, installe et met à jour les dépôts NEXUSWAVE un projet à la fois, en ligne de commande ou dans une fenêtre en huit langues. Chaque version candidate est compilée dans un dossier séparé avant d'être mise en place. Aucun dépôt n'a encore de release et aucune clé de release n'est configurée : le canal par défaut n'installe donc rien.

## État du projet

🟢 Fait et vérifié · 🟡 Fonctionne avec des limites connues · 🟠 Partiel ou non vérifié · 🔴 Pas fait

| Domaine | État | Signification |
|---|---|---|
| Logiciel | 🟠 | Écrit ; essayé seulement avec des tests automatiques. |
| Tests | 🟠 | Dépôts temporaires et réponses simulées ; aucune release de la famille n'a été installée. |
| Matériel | 🔴 | Rien n'a tourné sur du matériel réel. |
| Documentation | 🟠 | Huit README et premières notes ; elle grandira avec le code. |

## Ce qu'il fait

- Découverte par le manifeste de chaque dépôt et comparaison des versions
- Vérification des signatures et du SHA-256, installation par étapes, copies et retour arrière
- Releases de la famille, quand une clé de release existera

## Architecture

<p align="center">
  <img src="images/architecture.svg" alt="NEXUSWAVE-UPDATER - Architecture" width="100%">
</p>

Parties principales: Discovery, Verification, Staged install, Command line and window.

## Structure du dépôt

<p align="center">
  <img src="images/repository-structure.svg" alt="NEXUSWAVE-UPDATER - Structure du dépôt" width="100%">
</p>

## Démarrage

Clonez le dépôt puis lancez le contrôle et les tests (Python 3.11 ou plus récent ; les autres outils dépendent du langage du dépôt) :

```bash
git clone https://github.com/JuanenRac/NEXUSWAVE-UPDATER.git
cd NEXUSWAVE-UPDATER
python tools/nexuswave_ci_validate.py
python -m pip install -e ".[dev]"
python -m pytest tests -q
python -m nexuswave_updater --cli status
```

## Règles de base

- Rien ici n'est validé sur du matériel réel ; les résultats viennent de documents, de tests ou de simulateurs.
- Les protections critiques sont physiques ou dans un contrôleur indépendant ; aucun rôle ni commande ne les annule, et chaque nœud reste autonome.
- Au banc, utilisez une charge fictive ou aucun étage RF et respectez la loi de votre pays.

## Dépôts liés

[NEXUSWAVE-TOOLS](https://github.com/JuanenRac/NEXUSWAVE-TOOLS) · [NEXUSWAVE-DOCS](https://github.com/JuanenRac/NEXUSWAVE-DOCS) · [NEXUSWAVE-CORE](https://github.com/JuanenRac/NEXUSWAVE-CORE) · [NEXUSWAVE-API](https://github.com/JuanenRac/NEXUSWAVE-API)

## Licence

GPL-3.0-or-later. Voir [LICENSE](LICENSE). Vérifiez les licences du code tiers avant de le réutiliser.
