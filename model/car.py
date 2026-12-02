import pygame
import math
from constants import (
    CAR_ACCELERATION, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE,
    CAR_BRAKING, CAR_MAX_REVERSE_SPEED,
    CAR_MAX_STEERING_ANGLE, CAR_STEERING_SPEED,
    CAR_STEERING_RETURN_SPEED, CAR_AIR_FRICTION,
    CAR_GRIP, CAR_DRIFT_THRESHOLD, CAR_DRIFT_FRICTION, CAR_TRACTION
)


class Car:
    """Voiture d'un joueur : position, vitesse, braquage et état de dérapage."""


    def __init__(self, start_col: int, start_row: int,color: tuple = (255, 0, 0)):
        """Crée la voiture au centre de sa case de départ, à l'arrêt."""
        self.traction: float = CAR_TRACTION
        self.grip: float = CAR_GRIP
        self.drift_threshold: float = CAR_DRIFT_THRESHOLD
        self.drift_friction: float = CAR_DRIFT_FRICTION
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        self.speed: float = 0.0
        self.angle: float = 0.0
        self.steering_angle: float = 0.0 #où sont tournées les roues.
        self.vx: float = 0.0
        self.vy: float = 0.0
        self.is_drifting: bool = False
        self.color = color
        self.sprite = self.build_sprite()
        self.respawn_x: float = self.x
        self.respawn_y: float = self.y
        self.respawn_angle: float = 0.0 
        
    def apply_terrain(self, terrain) -> None:
        """Adopte la traction, le grip, le seuil et le frottement du terrain sous la voiture."""
        self.traction = terrain.traction
        self.grip = terrain.grip
        self.drift_threshold = terrain.drift_threshold
        self.drift_friction = terrain.drift_friction

    def accelerate(self) -> None:
        """Augmente la vitesse selon l'accélération et la traction du terrain."""
        self.speed += CAR_ACCELERATION * self.traction

    def brake(self) -> None:
        """Réduit la vitesse, jusqu'à la vitesse maximale en marche arrière."""

        self.speed = max(self.speed - CAR_BRAKING * self.traction,
                         -CAR_MAX_REVERSE_SPEED)
    
    def steer_left(self) -> None:
        """Tourne les roues vers la gauche, jusqu'à la butée."""
        self.steering_angle = min(self.steering_angle + CAR_STEERING_SPEED,
                                  CAR_MAX_STEERING_ANGLE)

    def steer_right(self) -> None:
        """Tourne les roues vers la droite, jusqu'à la butée."""
        self.steering_angle = max(self.steering_angle - CAR_STEERING_SPEED,
                                  -CAR_MAX_STEERING_ANGLE)
        
    def center_steering(self) -> None:
        """Ramène doucement les roues vers le centre (angle 0)."""
        if self.steering_angle > 0:
            self.steering_angle = max(self.steering_angle - CAR_STEERING_RETURN_SPEED, 0.0)
        elif self.steering_angle < 0:
            self.steering_angle = min(self.steering_angle + CAR_STEERING_RETURN_SPEED, 0.0)

    def update_position(self) -> None:
        """Met à jour l'orientation, l'état de dérapage, la vitesse et la position."""
        # Frottements de l'air
        self.speed *= (1 - CAR_AIR_FRICTION)

        # L'orientation pivote selon le braquage et la vitesse
        self.angle += self.speed * math.tan(math.radians(self.steering_angle)) / CAR_HEIGHT * 57.3

        # Direction du nez, et vitesse voulue dans cette direction
        nose_x = -math.sin(math.radians(self.angle))
        nose_y = -math.cos(math.radians(self.angle))
        target_vx = nose_x * self.speed
        target_vy = nose_y * self.speed

        # Écart entre la direction du nez et la direction réelle de la vitesse
        sign = 1 if self.speed >= 0 else -1
        real_speed = math.hypot(self.vx, self.vy)
        misalignment = 0.0
        if real_speed > 0.1:
            cos_angle = (self.vx * nose_x + self.vy * nose_y) * sign / real_speed
            cos_angle = max(-1.0, min(1.0, cos_angle))
            misalignment = math.degrees(math.acos(cos_angle))

        # Au-delà du seuil, la voiture dérape
        self.is_drifting = misalignment > self.drift_threshold

        if not self.is_drifting:
            # Adhérence : la vitesse suit directement le nez
            self.vx = target_vx
            self.vy = target_vy
        else:
            # Dérapage : la vitesse rattrape lentement le nez, et le terrain freine
            self.vx += (target_vx - self.vx) * self.grip
            self.vy += (target_vy - self.vy) * self.grip
            self.vx *= (1 - self.drift_friction)
            self.vy *= (1 - self.drift_friction)
            # La vitesse « le long du nez » est mise à jour pour rester cohérente
            self.speed = self.vx * nose_x + self.vy * nose_y
        
        self.x += self.vx
        self.y += self.vy

    def build_sprite(self) -> pygame.Surface:
        """Dessine la voiture (nez vers le haut) avec un pare-brise pour repérer l'avant."""
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        # Carrosserie
        pygame.draw.rect(surf, self.color, (0, 0, CAR_WIDTH, CAR_HEIGHT),
                         border_radius=5)
        # Pare-brise, près de l'avant (en haut)
        pygame.draw.rect(surf, (200, 230, 255),
                         (4, 8, CAR_WIDTH - 8, 12), border_radius=3)
        pygame.draw.rect(surf, (255, 255, 100), (4, 0, CAR_WIDTH - 8, 4))
        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Renvoie l'image tournée selon l'orientation, et sa position à l'écran."""
        rotated = pygame.transform.rotate(self.sprite, self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect
    
    def respawn(self) -> None:
        """Replace la voiture à son dernier point de passage, à l'arrêt, orientée comme au départ."""
        self.x = self.respawn_x
        self.y = self.respawn_y
        self.angle = self.respawn_angle
        self.speed = 0.0
        self.vx = 0.0
        self.vy = 0.0
        self.steering_angle = 0.0
        self.is_drifting = False
        
    def boost(self, bonus: float) -> None:
        """Donne un coup d'accélération à la voiture (bloc de boost)."""
        self.speed += bonus
