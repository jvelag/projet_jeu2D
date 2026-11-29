import pygame
import math
from constants import (
    CAR_ACCELERATION, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE,
    CAR_BRAKING, CAR_MAX_REVERSE_SPEED,
    CAR_MAX_STEERING_ANGLE, CAR_STEERING_SPEED,
    CAR_STEERING_RETURN_SPEED, CAR_AIR_FRICTION
)


class Car:

    def __init__(self, start_col: int, start_row: int,color: tuple = (255, 0, 0)):
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        self.speed: float = 0.0
        self.angle: float = 0.0
        self.steering_angle: float = 0.0 #où sont tournées les roues.
        self.color = color
        self.sprite = self.build_sprite()

    def accelerate(self) -> None:
        self.speed += CAR_ACCELERATION

    def brake(self) -> None:
        self.speed = max(self.speed - CAR_BRAKING, -CAR_MAX_REVERSE_SPEED)
    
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
        # Les frottements de l'air ralentissent la voiture à chaque image
        self.speed *= (1 - CAR_AIR_FRICTION)

        """Fait tourner la voiture selon le braquage, puis l'avance dans sa direction."""
        # La voiture pivote d'autant plus que les roues sont tournées et qu'elle roule vite
        self.angle += self.speed * math.tan(math.radians(self.steering_angle)) / CAR_HEIGHT * 57.3

        # Direction de l'avant de la voiture (angle 0 = vers le haut de l'écran)
        direction_x = -math.sin(math.radians(self.angle))
        direction_y = -math.cos(math.radians(self.angle))

        self.x += direction_x * self.speed
        self.y += direction_y * self.speed

    def build_sprite(self) -> pygame.Surface:
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(surf, self.color, (0, 0, CAR_WIDTH,
                         CAR_HEIGHT), border_radius=5)
        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        rotated = pygame.transform.rotate(self.sprite, self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect
