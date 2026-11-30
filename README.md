# Jeu de course 2D

Jeu de course de voitures en 2D à deux joueurs, inspiré de Mario Kart et de Trackmania.
Projet de POO (Python, pygame), organisé selon le patron Modèle / Vue / Contrôleur.

## Installation et lancement

Python 3.10 ou plus récent est nécessaire.

```bash
git clone https://github.com/jvelag/projet_jeu2D.git
cd projet_jeu2D
python -m venv .venv
source .venv/bin/activate        # Windows (PowerShell) : .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

## Commandes

**Menus**

| Touche | Effet |
|---|---|
| Entrée | Valider (menu principal puis choix du circuit) |
| Haut / Bas | Changer de circuit |
| Échap | Retour au menu, ou quitter depuis le menu principal |

**En course**

| Action | Joueur 1 | Joueur 2 |
|---|---|---|
| Avancer / accélérer | Z ou W | Flèche haut |
| Reculer / freiner | S | Flèche bas |
| Tourner à gauche | Q ou A | Flèche gauche |
| Tourner à droite | D | Flèche droite |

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

## État d'avancement

- [x] Menu principal et choix du circuit
- [x] Deux joueurs sur un seul clavier
- [x] Dynamique des voitures : accélération, freinage, marche arrière, braquage, dérapage, frottements
- [x] Terrains : route, herbe, terre, glace, vide (retour au dernier point de passage)
- [x] Classes des blocs et du suivi de course, affichage des blocs, des tours et du vainqueur
- [ ] Blocs placés dans les circuits et branchés au modèle (à terminer)
- [ ] Départ des voitures sur les blocs de départ
- [ ] Effet du bloc de boost sur la voiture
- [ ] Relecture finale, docstrings et test complet à deux joueurs

## Répartition du travail

| Membre | Fichiers et fonctionnalités |
|---|---|
| Membre A | `game_model.py`, `car.py`, `input_handler.py` : physique des voitures et deux joueurs |
| Membre B | `terrain.py`, `circuit.py`, `road_tile.py` : terrains et circuits |
| Membre C (Jan) | `block.py`, `race_coordinator.py`, `game_view.py` : blocs, suivi de la course et affichage |

Accord d'interface entre les parties : la course est créée par le modèle (`self.race`) et mise à jour une fois par image avec `race.update(circuit)` ; chaque case du circuit possède un attribut `block` (`None` s'il n'y a pas de bloc).

## Planning

- 28/11 : première version de chaque partie
- 1/12 : intégration des trois parties et test à deux joueurs
- 2/12 et 3/12 : corrections, docstrings et nettoyage du code
- 4/12 : rendu du projet (dépôt GitHub)
- 11/12 : examen oral

## Déclaration d'utilisation des outils d'IA

> Brouillon : chaque membre doit relire et corriger cette déclaration pour qu'elle reflète ce qu'il a réellement fait.

Outil utilisé : Claude (Anthropic).

- Traduire ou expliquer le sujet : oui
- Phase de conception : oui (organisation des classes, automate des écrans)
- Écrire du code : oui (freinage, sélection du circuit, blocs, suivi de la course, affichage de course)
- Débogage : oui (erreurs rencontrées pendant l'intégration)
- Commentaires et docstrings : oui
- Diagramme de classes UML : non

Tout le code généré a été relu, testé, et chaque membre doit pouvoir l'expliquer à l'oral.
