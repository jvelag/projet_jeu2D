import pygame

# Pour chaque joueur (indice 0 = joueur 1, 1 = joueur 2), associe une touche
# du clavier à une action : accelerate, brake, steer_left, steer_right.
MAPPINGS = [
    {   # joueur 1
        pygame.K_z: "accelerate", pygame.K_w: "accelerate",
        pygame.K_s: "brake",
        pygame.K_q: "steer_left", pygame.K_a: "steer_left",
        pygame.K_d: "steer_right",
    },
    {   # joueur 2
        pygame.K_UP: "accelerate",
        pygame.K_DOWN: "brake",
        pygame.K_LEFT: "steer_left",
        pygame.K_RIGHT: "steer_right",
    },
]


class InputHandler:
    """Lit le clavier et traduit les touches maintenues en actions pour chaque joueur."""

    def get_inputs(self, player: int) -> dict:
        """Renvoie les actions maintenues par le joueur (0 ou 1)."""
        keys = pygame.key.get_pressed()
        mapping = MAPPINGS[player]
        actions = {action: False for action in set(mapping.values())}
        for key, action in mapping.items():
            if keys[key]:
                actions[action] = True
        return actions