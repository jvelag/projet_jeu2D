# Jeu de course 2D

Jeu de course de voitures en 2D à deux joueurs, inspiré de Mario Kart et de Trackmania.
Projet de POO (Python, pygame), organisé selon le patron Modèle / Vue / Contrôleur.

## Installation et lancement

Python 3.10 ou plus récent est nécessaire.

```bash
git clone https://github.com/jvelag/projet_jeu2D.git
cd projet_jeu2D
pip install -r requirements.txt
python main.py
```

Selon votre installation, les commandes peuvent s'appeler `pip3` et `python3` (c'est le cas sur macOS).

## Commandes

**Menus**

| Touche     | Effet                                                            |
| ---------- | ---------------------------------------------------------------- |
| Entrée     | Valider (menu principal, puis choix du circuit)                  |
| Haut / Bas | Changer de circuit                                               |
| Échap      | Revenir à l'écran précédent, ou quitter depuis le menu principal |

En course, Échap ramène au choix du circuit.

**En course**

| Action              | Joueur 1 | Joueur 2      |
| ------------------- | -------- | ------------- |
| Avancer / accélérer | Z ou W   | Flèche haut   |
| Reculer / freiner   | S        | Flèche bas    |
| Tourner à gauche    | Q ou A   | Flèche gauche |
| Tourner à droite    | D        | Flèche droite |

## Règles du jeu

- Deux joueurs s'affrontent sur le même clavier. Chaque voiture part de son bloc de départ (marqué `1` ou `2`) à la fin du compte à rebours. Un chronomètre mesure le temps de course.
- Quatre circuits sont proposés, classés par difficulté : **Facile**, **Moyen**, **Difficile** et **Expert**. Chacun se joue en 3 tours.
- Pour gagner un tour, il faut passer par **tous les points de passage** (bandes bleues avec un symbole de validation), puis franchir la **ligne d'arrivée** (damier). Passer la ligne d'arrivée sans avoir franchi tous les points de passage ne compte pas.
- Le premier joueur qui termine tous les tours du circuit gagne la course.
- Un bloc de **boost** (flèches jaunes) donne un coup d'accélération à la voiture qui passe dessus.
- Si une voiture tombe dans le **vide**, elle est replacée à son dernier point de passage, avec une vitesse nulle. L'extérieur de la carte est aussi du vide.
- Chaque **terrain** change la conduite :

| Terrain | Effet                                                          |
| ------- | -------------------------------------------------------------- |
| Route   | Bonne traction, la voiture dérape difficilement.               |
| Herbe   | Traction moyenne, dérapage plus facile.                        |
| Terre   | Traction moyenne, dérapage très facile.                        |
| Glace   | Très faible traction, la voiture dérape presque tout le temps. |
| Vide    | La voiture est téléportée à son dernier point de passage.      |

- Le **dérapage** se déclenche quand la direction de la voiture s'écarte trop de sa vitesse réelle. Pendant le dérapage, la voiture perd de la vitesse, et le tableau de bord du joueur affiche « DÉRAPAGE ».

## Créer un circuit

Les circuits sont décrits dans `CIRCUIT_SPECS` (`model/circuit.py`). Chaque circuit a un nom, une couleur de menu, un nombre de tours (`laps`, 3 par défaut) et un plan (`layout`) de 12 lignes de 16 lettres. Les lettres ne servent qu'à décrire le plan, elles ne sont pas affichées en jeu :

| Lettre   | Signification                                                         |
| -------- | --------------------------------------------------------------------- |
| `R`      | Route                                                                 |
| `G`      | Herbe                                                                 |
| `D`      | Terre                                                                 |
| `I`      | Glace                                                                 |
| `V`      | Vide                                                                  |
| `1`, `2` | Départ du joueur 1, du joueur 2                                       |
| `C`      | Nouveau point de passage                                              |
| `c`      | Case supplémentaire du dernier point de passage (largeur de la route) |
| `L`      | Ligne d'arrivée                                                       |
| `B`      | Boost                                                                 |

## Organisation du code

- `main.py` : point d'entrée.
- `constants.py` : constantes du jeu (fenêtre, grille, paramètres de la voiture, états du jeu).
- `model/` : données et règles du jeu.
- `car.py` : voiture (accélération, freinage, braquage, dérapage, frottements).
- `terrain.py` : types de terrain (route, herbe, terre, glace, vide).
- `circuit.py`, `road_tile.py` : circuits et cases de la grille.
- `block.py` : blocs posés sur les cases (départ, point de passage, ligne d'arrivée, boost).
- `race_coordinator.py` : suivi de la course (tours, points de passage, vainqueur).
- `game_model.py` : état global du jeu.
- `view/game_view.py` : affichage pygame (menus, circuit, voitures, blocs, tableau de bord, chronomètre, vainqueur).
- `controller/` : boucle de jeu et événements clavier (`game_controller.py`, `input_handler.py`).

## Déclaration d'utilisation des outils d'IA

Nous avons utilisé des outils d'IA (principalement Claude) dans le cadre de ce projet pour les tâches suivantes :

- **Pour traduire ou expliquer le sujet** : oui.
- **Pour nous aider dans la phase de conception** : oui (structure du modèle, physique de la voiture, hiérarchie des terrains).
- **Pour écrire du code** : oui.
- **Pour le débogage** : oui.
- **Pour écrire des commentaires et des docstrings** : non.
- **Pour dessiner le diagramme de classes UML** : non (non demandé pour notre groupe).

Nous avons aussi utilisé Claude pour apprendre à utiliser Git. Le code écrit avec l'aide de l'IA a été relu, testé et adapté par le groupe.