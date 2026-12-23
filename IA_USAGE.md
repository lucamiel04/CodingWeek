# Journal d'usage de l'IA - Dungeon Manager

## Interaction #1

**Contexte :** Ajout de détection de collision pour détruire les flèches qui touchent des murs.

**Prompt :**
"Comment faire en sorte que la flèche soit détruite si elle arrive sur la case d'un mur"

**Réponse IA :**
L'IA a proposé d'ajouter une référence au Dungeon dans ArrowMovingTrap et de vérifier dans `update()` si la nouvelle position contient un mur avant de se déplacer. Si oui, appeler une méthode de destruction.

**Décision :**
- **Gardé :** Concept de vérification avant déplacement
- **Modifié :** Implémentation complètement refaite avec pattern Observer (interaction suivante)
- **Rejeté :** Dépendance directe ArrowMovingTrap → Dungeon (couplage fort)

**Remarques :**
La solution proposée fonctionnait mais créait un couplage problématique. A conduit à la discussion sur l'amélioration architecturale.

---

## Interaction #2

**Contexte :** Refactoring architectural pour découpler le système de mouvement des flèches.

**Prompt :**
"Au lieu de faire comme ça est-ce que ça serait pas mieux de faire un observer pour que le dungeon gère le déplacement de la flèche ?"

**Réponse IA :**
L'IA a proposé de refactoriser le système avec un `ArrowMovementObserver` où la flèche notifie le Dungeon via `arrow_wants_to_move(arrow, new_pos)`. Le Dungeon vérifie alors les collisions (murs, limites) et décide d'accepter le mouvement ou de détruire la flèche. L'IA a créé le fichier observer, modifié `ArrowMovingTrap` pour notifier, et implémenté la logique dans `Dungeon`.

**Décision :**
- **Gardé :** Toute l'architecture proposée (séparation des responsabilités)
- **Modifié :** Ajout de la vérification des pièges lors du déplacement pour appliquer leurs états (PoisonState, BurntState)
- **Rejeté :** Rien

**Remarques :**
Excellent exemple d'amélioration architecturale suggérée par l'IA après ma question. Le contrôle centralisé dans Dungeon rend le système plus testable et cohérent. Cette modification a nécessité 6+ tests pour valider tous les cas.

---

## Interaction #3

**Contexte :** Bug critique - ArrowGenerator ne tirait jamais de flèches.

**Prompt :**
"Pourquoi arrowGenerator ne tire jamais de flèche"

**Réponse IA :**
L'IA a analysé le code et identifié que dans `update()`, on décrémentait `cooldownCounter` puis on vérifiait `is_ready()`, ce qui créait un décalage. Elle a proposé de vérifier d'abord `is_ready()` avant de décrémenter, évitant ainsi que le cooldown soit décrémenté deux fois (une fois dans update, une fois après spawn).

**Décision :**
- **Gardé :** La correction complète de la logique de cooldown
- **Modifié :** Rien
- **Rejeté :** Rien

**Remarques :**
L'IA a rapidement identifié un bug logique subtil en analysant le flow du code. La solution était simple mais critique pour le gameplay. Cela montre l'efficacité de l'IA pour le debugging de logique conditionnelle.

---

## Interaction #4

**Contexte :** Analyse de la couverture de tests pour identifier les fonctionnalités non testées.

**Prompt :**
"Est-ce que toutes les fonctionnalités testables sont testés ?"

**Réponse IA :**
L'IA a lancé pytest avec coverage, analysé le rapport (81.2% de couverture), puis listé 24 méthodes non testées en les catégorisant par priorité (Haute/Moyenne/Basse). Elle a identifié les méthodes critiques comme `notifyObservers()`, `newWave()`, `getCost()`, `getRepairCost()`, etc.

**Décision :**
- **Gardé :** Liste d'analyse et priorisation des tests manquants
- **Modifié :** Décision de se concentrer sur 8 tests prioritaires plutôt que tout couvrir
- **Rejeté :** Tests de fonctions triviales (getters simples)

**Remarques :**
L'IA a fait une analyse exhaustive et structurée. Elle a su prioriser intelligemment en distinguant les méthodes critiques des accesseurs triviaux. Approche pragmatique pour améliorer la couverture.

---

## Interaction #5

**Contexte :** Identification du code mort dans le projet.

**Prompt :**
"Est-ce tu serais en mesure de me dire s'il y a des fonctions inutiles"

**Réponse IA :**
L'IA a analysé le codebase et identifié 11 fonctions inutilisées en les catégorisant :
- Callbacks UI inutiles (onClicked, onSaveClicked, onStartWaveClicked)
- Getters redondants (getDamage, get_direction, get_range, getWave)
Elle a vérifié les usages via grep_search et confirmé qu'aucune référence n'existait.

**Décision :**
- **Gardé :** Suppression de 9 fonctions (callbacks + getters de structures)
- **Modifié :** Restauration de `getDamage()` et `getWave()` après découverte qu'ils étaient utilisés par le terminal UI
- **Rejeté :** Proposition de supprimer des méthodes de l'interface Observer

**Remarques :**
L'IA a fait une analyse statique pertinente mais a manqué l'utilisation dans terminal_ui.py (probablement car analysé différemment). Cela montre l'importance de la vérification humaine après suggestions de l'IA.

---

## Interaction #6

**Contexte :** Standardisation de la nomenclature dans le diagramme UML.

**Prompt :**
"Mettre tous les noms de fonction en camelCase dans le diagramme"

**Réponse IA :**
L'IA a converti 8 noms de méthodes de snake_case vers camelCase dans le diagramme UML : computeScore, shootArrow, arrowWantsToMove, structureDestroyed, addDestructionObserver, notifyStructureDestroyed, addMovementObserver, notifyWantsToMove, spawnArrows, addObserver, notifyShootArrow, nextPos, getDifficultyCoefficient.

**Décision :**
- **Gardé :** Toutes les conversions
- **Modifié :** Rien
- **Rejeté :** Rien

**Remarques :**
Attention au détail pour la cohérence de la documentation. L'IA a bien compris que c'était une convention de notation pour le diagramme, pas une modification du code Python.

---

## Interaction #7

**Contexte :**  
Annuler/revenir à un commit Git, en particulier un **commit de merge**, et comprendre à quelle branche correspondent les parents d’un merge.

**Prompt :**  
« pour revenir définitivement à un commit on fait comment ? »  
Puis :  
« error: commit … is a merge but no -m option was given »  
Puis :  
« quand je fais le git show j'ai le hash de la branch comment je vois à quelle branche ça correspond ? »

**Réponse IA :**  
- Présentation des méthodes pour revenir à un commit (`reset --hard`, `revert`, création de branches).
- Explication de l’erreur lors d’un `git revert` sur un commit de merge.
- Utilisation de `git revert -m 1 <hash>` pour annuler proprement un merge.
- Clarification du rôle des **parents d’un commit de merge** (`-m 1` = branche courante).
- Commandes pour identifier les branches liées à un commit :
  - `git branch --contains <hash>`
  - `git show <hash>`
  - `git name-rev <hash>`
  - `git log --graph --oneline --decorate --all`

**Décision :**
  - **Gardé :**
    - `git revert -m 1 <merge_hash>` (solution propre pour branches partagées)
    - `git branch --contains <hash>` (identifier les branches concernées)
    - `git log --graph --oneline --decorate --all` (visualisation claire)
  - **Modifié :**
    - L’idée que « le hash correspond à une branche » → corrigée : une branche est un pointeur vers un commit.
  - **Rejeté :**
    - `git reset --hard` + `push --force` comme solution par défaut (trop risqué en contexte collaboratif).

**Remarques :**  
Utilisation de l'IA pour faire de la recherche de documentation

---

## Interaction #8

**Contexte :**  
Gestion des conflits Git lors d’une Merge Request GitLab, avec résolution imposée en local (conflits classiques et conflits liés à la suppression de fichiers).

**Prompt :**  
"Comment gérer les conflits dans une merge request GitLab lorsque la résolution doit se faire localement, notamment quand les conflits concernent des fichiers supprimés ?"

**Réponse IA :**  
- Explication du fonctionnement des conflits dans une Merge Request GitLab.
- Procédure complète de résolution locale :
  - récupération de la branche source,
  - merge de la branche cible (`origin/main`),
  - identification des conflits avec `git status`,
  - résolution manuelle des conflits.
- Détail des conflits liés aux fichiers supprimés :
  - cas `deleted by us`,
  - cas `deleted by them`,
  - cas `both deleted`.
- Commandes clés expliquées :
  - `git rm`,
  - `git checkout --ours`,
  - `git checkout --theirs`,
  - `git add`,
  - `git commit`,
  - `git push`.
- Clarification des notions **ours / theirs** et bonnes pratiques (vérifications, VS Code).

**Décision :**
- **Gardé :**
  - Procédure générale de résolution locale (claire et reproductible).
  - Explication des conflits de type `deleted by us / deleted by them`.
  - Tableau mental “garder / supprimer” basé sur `ours` et `theirs`.
- **Modifié :**
  - Étape de merge explicitée (`git merge origin/main`), initialement implicite dans le message GitLab.
- **Rejeté :**
  - Résolution via l’interface web GitLab (non disponible dans ce cas).

**Remarques :**
Utilisation de l'IA pour faire de la recherche de documentation

