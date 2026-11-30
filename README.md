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



## Commandes

**Menus**

| Touche     | Effet                                               |
| ---------- | --------------------------------------------------- |
| Entrée     | Valider (menu principal puis choix du circuit)      |
| Haut / Bas | Changer de circuit                                  |
| Échap      | Retour au menu, ou quitter depuis le menu principal |

**En course**

| Action              | Joueur 1 | Joueur 2      |
| ------------------- | -------- | ------------- |
| Avancer / accélérer | Z ou W   | Flèche haut   |
| Reculer / freiner   | S        | Flèche bas    |
| Tourner à gauche    | Q ou A   | Flèche gauche |
| Tourner à droite    | D        | Flèche droite |

## Organisation du code

- `main.py` : point d'entrée.
- `constants.py` : constantes du jeu (fenêtre, grille, paramètres de la voiture).
- `model/` : données et règles du jeu.
  - `car.py` : voiture (accélération, freinage, braquage, dérapage, frottements).
  - `terrain.py` : types de terrain (route, herbe, terre, glace, vide).
  - `circuit.py`, `road_tile.py` : circuits et cases de la grille.
  - `block.py` : blocs posés sur les cases (départ, point de passage, ligne d'arrivée, boost).
  - `race_coordinator.py` : suivi de la course (tours, points de passage, vainqueur).
  - `game_model.py` : état global du jeu.
- `view/game_view.py` : affichage pygame (menus, circuit, voitures, blocs, tours, vainqueur).
- `controller/` : boucle de jeu, événements clavier (`game_controller.py`, `input_handler.py`).
