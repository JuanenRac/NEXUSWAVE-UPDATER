<!-- =============================================================================
NEXUSWAVE-UPDATER
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
============================================================================= -->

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
  <img src="https://img.shields.io/badge/Version-0.0.5-1d4ed8.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-functional-94a3b8.svg" alt="Maturity">
</p>

---

**Où en est le projet :** version 0.0.5. Le moteur de mise à jour, la ligne de commande et les fenêtres n'ont été essayés qu'avec des tests automatiques. La clé publique de release est épinglée : le canal des releases n'installe que celles signées avec elle, et aucune installation n'a été essayée. Rien n'a été essayé sur du matériel réel.

| | |
|---|---|
| Tests | 1217 (`pytest`) |

## Vue d'ensemble

NEXUSWAVE est une plateforme modulaire de nœuds, de sous-systèmes et d'outils pour générer, traiter, distribuer, surveiller et contrôler la radiodiffusion FM analogique. Elle travaille en MPX bande de base ; elle ne génère ni n'amplifie de RF.

Trouve, installe et met à jour les dépôts NEXUSWAVE un projet à la fois, en ligne de commande ou dans une fenêtre en huit langues. Chaque version candidate est compilée dans un dossier séparé avant d'être mise en place. La clé publique de release est épinglée et le canal par défaut n'installe que les releases signées avec elle. Il contient aussi un modèle de la vérification d'un paquet de mise à jour signé pour un nœud et du retour arrière d'un paquet défectueux ; rien ne l'utilise encore et il ne lit ni appareil ni réseau.

## Captures d'écran

<p align="center">
  <img src="docs/screenshots/updater-window.png" alt="La fenêtre du programme de mise à jour avec la famille clonée côte à côte sur une machine d'essai." width="100%">
</p>

<p align="center"><em>La fenêtre du programme de mise à jour avec la famille clonée côte à côte sur une machine d'essai.</em></p>

<p align="center">
  <img src="docs/screenshots/updater-about.png" alt="La fenêtre À propos du programme de mise à jour." width="100%">
</p>

<p align="center"><em>La fenêtre À propos du programme de mise à jour.</em></p>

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
- Releases de la famille, vérifiées avec la clé épinglée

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

**NEXUSWAVE** est composé de dépôts indépendants. Chacun a sa version, ses tests et son README ; voici toute la famille :

* **[NEXUSWAVE-DOCS](https://github.com/JuanenRac/NEXUSWAVE-DOCS)** - Documentation, marque et générateur de README de NEXUSWAVE
* **[NEXUSWAVE-CORE](https://github.com/JuanenRac/NEXUSWAVE-CORE)** - Contrats, modèles et schémas partagés de NEXUSWAVE
* **[NEXUSWAVE-API](https://github.com/JuanenRac/NEXUSWAVE-API)** - Contrat HTTP, WebSocket et MQTT versionné de NEXUSWAVE
* **[NEXUSWAVE-SDK](https://github.com/JuanenRac/NEXUSWAVE-SDK)** - Bibliothèques clientes de l'API NEXUSWAVE
* **[NEXUSWAVE-TEST](https://github.com/JuanenRac/NEXUSWAVE-TEST)** - Simulateurs, vecteurs de conformité et bancs de NEXUSWAVE
* **[NEXUSWAVE-AUDIO-DSP](https://github.com/JuanenRac/NEXUSWAVE-AUDIO-DSP)** - Algorithmes DSP réutilisables et moteurs MPX et RDS
* **[NEXUSWAVE-FIRMWARE](https://github.com/JuanenRac/NEXUSWAVE-FIRMWARE)** - Logiciel embarqué commun des nœuds NEXUSWAVE
* **[NEXUSWAVE-NODE-IP-MPX](https://github.com/JuanenRac/NEXUSWAVE-NODE-IP-MPX)** - Audio IP vers MPX stéréo et RDS
* **[NEXUSWAVE-NODE-RDS](https://github.com/JuanenRac/NEXUSWAVE-NODE-RDS)** - Nœud de génération RDS
* **[NEXUSWAVE-NODE-AUDIO-PROCESSOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-AUDIO-PROCESSOR)** - Nœud de traitement audio et de redondance des sources
* **[NEXUSWAVE-NODE-MONITOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-MONITOR)** - Moniteur et analyseur audio, MPX et RDS
* **[NEXUSWAVE-NODE-TRANSMITTER-CONTROL](https://github.com/JuanenRac/NEXUSWAVE-NODE-TRANSMITTER-CONTROL)** - Télémétrie, alarmes et contrôle autorisé d'émetteurs
* **[NEXUSWAVE-SERVER](https://github.com/JuanenRac/NEXUSWAVE-SERVER)** - Serveur d'API de NEXUSWAVE
* **[NEXUSWAVE-NETWORK](https://github.com/JuanenRac/NEXUSWAVE-NETWORK)** - Transport, découverte et communication sécurisée
* **[NEXUSWAVE-MONITORING](https://github.com/JuanenRac/NEXUSWAVE-MONITORING)** - Service de télémétrie et d'alarmes du serveur
* **[NEXUSWAVE-UI](https://github.com/JuanenRac/NEXUSWAVE-UI)** - Composants web partagés et règles de design
* **[NEXUSWAVE-STUDIO](https://github.com/JuanenRac/NEXUSWAVE-STUDIO)** - Console web de NEXUSWAVE
* **[NEXUSWAVE-HMI-LOCAL](https://github.com/JuanenRac/NEXUSWAVE-HMI-LOCAL)** - Écran tactile local d'exploitation
* **[NEXUSWAVE-HMI-NETWORK](https://github.com/JuanenRac/NEXUSWAVE-HMI-NETWORK)** - Un panneau autonome pour l'établi ou le mur : un écran tactile ESP32-P4 de 10,1 pouces qui fonctionne seul et joint le serveur par Ethernet ou Wi-Fi
* **[NEXUSWAVE-HARDWARE](https://github.com/JuanenRac/NEXUSWAVE-HARDWARE)** - Électronique, mécanique et chaîne MPX analogique
* **[NEXUSWAVE-TOOLS](https://github.com/JuanenRac/NEXUSWAVE-TOOLS)** - Utilitaires de test, de diagnostic et de maintenance
* **NEXUSWAVE-UPDATER** (ce dépôt) - Installe et met à jour NEXUSWAVE sur un ordinateur
* **[NEXUSWAVE-ANDROID](https://github.com/JuanenRac/NEXUSWAVE-ANDROID)** - Exploitation et supervision à distance sur Android
* **[NEXUSWAVE-IOS](https://github.com/JuanenRac/NEXUSWAVE-IOS)** - Exploitation et supervision à distance sur iPhone
* **[NEXUSWAVE-WATCH-ANDROID](https://github.com/JuanenRac/NEXUSWAVE-WATCH-ANDROID)** - État et alarmes sur une montre Wear OS

## 👤 Auteur

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## Licence

GPL-3.0-or-later. Voir [LICENSE](LICENSE). Vérifiez les licences du code tiers avant de le réutiliser.
