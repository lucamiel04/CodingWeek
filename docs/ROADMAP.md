# ROADMAP – Projet Dungeon Manager

## 1. Vision du projet

- Objectif général :
    Concevoir un jeu de gestion de donjon jouable en TUI/Web, mettant en œuvre POO, patterns et
simulation.
- Public cible / utilisateur :
    Joueur qui veut concevoir, tester et optimiser un donjon contre des vagues de héros.
- Résultat attendu en fin de semaine :
    Application jouable + vidéo de démo scénarisée + tests unitaires de base.


## 2. Conventions

- *#Statuts des tâches*# :
- `TODO` : à faire
- `DOING` : en cours
- `DONE` : terminé
- *#Sprints*# :
- `DAY_1` à `DAY_5` (1 sprint par jour)
- Les détails de chaque sprint sont dans :
`SPRINT_PLANNING_DAY_X.md` et `SPRINT_RETROSPECTIVE_DAY_X.md`.


## 3. Backlog global

| ID | User story / tâche | Sprint cible | Priorité | Etat |
|-----|-----|-----|-----|-----|
|                                                                  |
| US1| Concevoir un prototype diagramme UML basée sur le MCV | DAY_1 | Haute | TODO |
| US2| Concevoir l'architecture d'interface | DAY_1 | Haute | TODO |
|                                                                  |
|                                                                  |
| US3| Concevoir le modèle entités associations du SQL | DAY_2 | Haute | TODO ||
| US4 | En tant que joueur, je peux me connecter avec mes identifiants et mon mdp | DAY_2 | Haute | TODO |
| US5 | En tant que joueur, je peux me créer un compte | DAY_2 | Haute | TODO |
| US5 | En tant que joueur, je peux voir une grille de donjon | DAY_2 | MOYENNE | TODO |
| US7 | En tant que joueur, je peux placer différents types de murs/pièges et le coffre | DAY_2 | Haute | TODO |
| US8| Finir un prototype diagramme UML | DAY_2 | Haute | TODO |
| US9 | En tant que joueur, je peux supprimer différents types de murs/pièges et le coffre | DAY_2 | Haute | TODO |
| US10 | En tant que joueur, je peux voir le menu du jeu | DAY_2 | MOYEN | TODO |
| US11 | Faire se déplacer des héros dans le donjon | DAY_2 | Haute | TODO |
| US12 | En tant que joueur, je peux retourner dans le menu depuis la grille de jeu | DAY_2 | Haute | TODO |
| US13 | Implémenter le code SQL | DAY_2 | Haute | TODO |
|                                                                  |
|                                                                  |
| US14| Choix de l'IA pour les déplacements | DAY_3 | Haute | TODO |
| US15| Implémenter les dégâts des pièges infligés aux ennemis | DAY_3 | Haute | TODO |
| US16| Implémenter la logique des états | DAY_3 | HAUTE | TODO |
| US17| Implémenter une logique d'update sur les ennemis | DAY_3 | Haute | TODO |
| US18| Implémenter la logique de GameOver | DAY_3 | Haute | TODO |
| US19 | Implémenter la stratégie IA “plus court chemin” | DAY_3 | Haute | TODO |
| US20 | Implémenter la stratégie IA "less dangerous way" | DAY_3 | Moyenne | TODO |
|                                                                  |
|                                                                  |
| US21 | Calculer et afficher le score de la vague | DAY_4 | Moyenne | TODO |
| US22 | Sauvegarder/charger un donjon | DAY_4 | Moyenne | TODO |
| US23| Implémenter les dégâts des ennemis infligés aux murs | DAY_4 | Haute | TODO |
| US24 | Implémenter la version terminal | DAY_4 | Haute | TODO |
| US25 | Implémenter tous les tests unitaires | DAY_4 | Haute | TODO |
| US26 | Lier la version web à la logique de jeu | DAY_4 | Haute | TODO |
|                                                                  |
|                                                                  |
| US27 | Préparer la vidéo de démonstration | DAY_5 | Haute | TODO |
| US28 | Finaliser la documentation et nettoyage du code | DAY_5 | Haute | TODO |
|                                                                  |
|                                                                  |


## 4. Vue par sprint (résumé)

### Sprint DAY_1 – [5 Janvier]

- *#Objectif du jour#* :
    Prise de connaissance du sujet et choix des technologies
- *#User stories ciblées#* : `US1`, `US2`
- *#Critères de succès#* : Structure définie et vision claire du projet

### Sprint DAY_2 – [6 Janvier]
- - *#Objectif du jour#* :
    Concevoir le diagramme de classe et les designs du jeu. 
    Implémenter la partie serveur (flask) et commencer la logique
- *#User stories ciblées#* : `US3` à `US13`
- *#Critères de succès#* : Diagramme UML fini. page login et menu accessible avec designs. Début implémentation SQL et logique du jeu.

### Sprint DAY_3 – [7 Janvier]
- *#Objectif du jour#* :
    Finir l'implémentation de la logique de jeu du MODEL et CONTROLER
    Implémenter les IA
    Concevoir les designs du jeu
    Débuter communication interface-jeu
- *#User stories ciblées#* : `US14` à `US20`
- *#Critères de succès#* : Logique de jeu du MODEL et CONTROLER terminée avec tests. IA faites. Designs du jeu terminés. Début de la liaison flask-jeu et affichages

### Sprint DAY_4 – [8 Janvier]
- *#Objectif du jour#* :
    Finir la simulation complète (gestion des intercations entrer les objets)
    Intégrer la vue web et la gestion entre la logique et le site
    Implémenter tous les tests unitaires
- *#User stories ciblées#* : `US21` à `US26`
- *#Critères de succès#* : Tous les tests sont là, on peut jouer à la version web et les vagues sont bien simulées avec les dégâts appliqués aux murs, la mort des chats etc.

### Sprint DAY_5 – [9 Janvier]
- *#Objectif du jour#* :
    Corriger le mode web intégralement
    Corriger le plus de bug
    Tourner la vidéo
- *#User stories ciblées#* : `US27` à `US28`
- *#Critères de succès#* : Tout marche, le plsu de bugs ont été corrigé

## 5. Dette technique et améliorations futures

- [ ] Ajouter une troisième stratégie IA.
- [ ] Améliorer l’ergonomie de l’IHM (raccourcis, couleurs, etc.).
- [ ] Ajouter du contenu