# 🏰 Dungeon Manager

**Dungeon Manager** est un jeu de simulation et de gestion à "contre-emploi" : vous n'êtes pas le héros qui explore le donjon, mais le seigneur qui le conçoit et le défend !

Construisez votre donjon, placez des pièges et des murs stratégiquement, puis regardez les héros tenter d'atteindre votre trésor. Optimisez vos défenses avec un budget limité et maximisez votre score !

---

## 📋 Table des matières

- [Fonctionnalités](#-fonctionnalités)
- [Architecture Technique](#-architecture-technique)
- [Installation](#-installation)
- [Utilisation](#-utilisation)
- [Tests](#-tests)
- [Équipe](#-équipe)

---

## ✨ Fonctionnalités

### 🎮 Fonctionnalités principales (MVP)

1. **Édition de Donjon** : Grille 2D personnalisable avec placement d'éléments
   
2. **Gestion de Budget** : Chaque élément (murs, pièges, générateurs) a un coût.

3. **Simulation de Vagues** : Les héros (ennemis) apparaissent et tentent d'atteindre votre trésor
   - Gestion des points de vie (PV)
   - Déplacements tour par tour
   - Effets de pièges et états (poison, brûlure)

4. **IA des Héros** : Deux stratégies de déplacement implémentées
   - **Neutral Strategy** : Chemin le plus court vers le trésor (algorithme de pathfinding)
   - **Fear Strategy** : Évite les zones dangereuses, privilégie la sécurité

5. **Système de Score** : Calcul basé sur le numéro de la vague et l'IA choisi

6. **Persistance** : Sauvegarde et chargement des donjons via base de données SQLite

7. **Double Interface** :
   - 🖥️ **Mode Terminal** : Interface en ligne de commande avec émojis
   - 🌐 **Mode Web** : Interface graphique interactive avec Flask

### 🛠️ Éléments disponibles

- **Murs** : `BasicWall`, `ReinforcedWall`
- **Pièges** : `PoisonTrap`, `FireTrap` (🔥)
- **Spéciaux** : `ArrowGenerator`, `Treasure`

### 🐱 Types d'ennemis

- **Cat Enemy** : Ennemi de base
- **Zombie Cat** : Résistant au poison
- **Fire Cat** : Résistant au feu

---

## 🏗️ Architecture Technique

Le projet repose sur une **séparation stricte des responsabilités** pour garantir la modularité et le partage du moteur de jeu entre les interfaces.

### 🎨 Design Patterns utilisés

- **MVC (Modèle-Vue-Contrôleur)** : Séparation de la logique métier et des interfaces
  - `model/` : Logique du jeu, gestion des entités et de l'état
  - `views/` : Interfaces utilisateur (Terminal et Web)
  - `controllers/` : Coordination entre modèle et vues

- **Strategy Pattern** : Gestion des différentes IA de déplacement des héros
  - `ia_strategy/neutral_strategy.py`
  - `ia_strategy/fear_strategy.py`

- **Observer Pattern** : Notifications des changements d'état du jeu
  - `observer.py` : Interface générale
  - `game_enemy_observer.py` : Observation des ennemis
  - `state_observer.py` : Observation des changements d'états
  - `structure_destruction_observer.py` : Observation de la destruction

- **Factory Pattern** : Création des différents types d'entités
  - `enemy_creator/` : Création des différents types d'ennemis

- **State Pattern** : Gestion des états des ennemis
  - `state/neutral_state.py`
  - `state/poisoned_state.py`
  - `state/burnt_state.py`

### 📁 Structure du projet

```
grp15/
├── src/
│   ├── model/              # Logique métier
│   │   ├── dungeon.py      # Gestion du donjon
│   │   ├── game_manager.py # Gestionnaire principal du jeu
│   │   ├── score.py        # Calcul des scores
│   │   ├── wave/           # Gestion des vagues
│   │   ├── enemy_creator/  # Factory d'ennemis
│   │   ├── game_enemy/     # Types d'ennemis
│   │   ├── ia_strategy/    # Stratégies d'IA
│   │   ├── state/          # États des ennemis
│   │   └── structures/     # Murs, pièges, etc.
│   ├── views/              # Interfaces utilisateur
│   │   ├── terminal/       # Interface CLI
│   │   └── web/            # Interface Web Flask
│   └── controllers/        # Contrôleurs MVC
├── tests/                  # Tests unitaires et d'intégration
├── docs/                   # Documentation du projet
└── data/                   # Base de données SQLite

```

---

## 🚀 Installation

### Prérequis

- **Python 3.9+** (testé avec Python 3.9, 3.10, 3.11)
- **pip** (gestionnaire de paquets Python)

### Étapes d'installation

1. **Cloner le dépôt**
   ```bash
   git clone https://gibson.telecomnancy.univ-lorraine.fr/projets/2526/codingweek/grp15.git
   cd grp15
   ```

2. **Créer un environnement virtuel (recommandé)**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Sur macOS/Linux
   # ou
   venv\Scripts\activate     # Sur Windows
   ```

3. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialiser la base de données** (première utilisation uniquement)
   ```bash
   python -m src.model.init_db
   ```

---

## 🎮 Utilisation

### 🖥️ Mode Terminal

Lancez l'interface en ligne de commande :

```bash
python -m src.views.terminal.terminal_ui
```

**Fonctionnalités du mode terminal :**
- Inscription et connexion utilisateur
- Édition du donjon avec visualisation ASCII + émojis
- Placement d'éléments avec gestion du budget
- Simulation des vagues avec choix de stratégie IA
- Sauvegarde/chargement de parties
- Consultation de l'historique et des scores

**Navigation :**
- Suivez les menus interactifs
- Entrez les coordonnées (x, y) pour placer des éléments
- Choisissez les stratégies d'IA pour les vagues

---

### 🌐 Mode Web

Lancez le serveur Flask :

```bash
python -m src.views.web.app
```

Le serveur démarre sur **http://127.0.0.1:5000** par défaut.

**Fonctionnalités du mode web :**
- Interface graphique intuitive
- Gestion visuelle du donjon
- Toutes les fonctionnalités du mode terminal dans une UI moderne
- API REST pour interactions avec le jeu

**Routes disponibles :**
- `/` : Page d'accueil
- `/register` : Inscription
- `/login` : Connexion
- `/game` : Interface de jeu
- `/replay` : Historique de partie

---

## 🧪 Tests

Le projet dispose d'une suite de tests complète pour assurer la qualité du code.

### Lancer tous les tests

```bash
python -m pytest
```

### Lancer les tests avec couverture

```bash
python -m pytest --cov=src --cov-report=html
```

Le rapport de couverture sera généré dans `htmlcov/index.html`.

### Tests unitaires spécifiques

```bash
# Tests du système d'ennemis
python -m pytest tests/unit/test_enemies.py

# Tests des stratégies d'IA
python -m pytest tests/unit/test_ia_strategies.py

# Tests des structures (murs, pièges)
python -m pytest tests/unit/test_structures.py

# Tests du gestionnaire de jeu
python -m pytest tests/unit/test_game_manager.py
```

---

## 👥 Équipe

**Groupe 15 - TELECOM Nancy - CodingWeek 2026**

- 👩‍💻 **Elise FERARD**
- 👨‍💻 **Simon MICHAUD**
- 👨‍💻 **Luca MIEL**
- 👨‍💻 **Quentin CORNIER**

---

## 📚 Documentation supplémentaire

- [ROADMAP.md](docs/ROADMAP.md) : Feuille de route du projet
- [DiagrammeDeClasse.puml](docs/DiagrammeDeClasse.puml) : Diagramme de classes UML
- [SPRINT_PLANNING_*.md](docs/) : Planification des sprints
- [SPRINT_RETROSPECTIVE_*.md](docs/) : Rétrospectives quotidiennes

---

## 📝 Licence

Projet académique - TELECOM Nancy 2026