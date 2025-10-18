import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT


# Base class for polygon-shaped game objects
class PolygonShape(pygame.sprite.Sprite):
    def __init__(self, x, y):
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass

    def get_world_points(self):
        """Get the polygon points in world coordinates - must override"""
        return []

    def collides_with_circle(self, circle):
        """Check collision with a CircleShape object"""
        # Use separating axis theorem
        points = self.get_world_points()
        if len(points) < 3:
            return False

        # Check if circle center is inside polygon
        if self._point_in_polygon(circle.position, points):
            return True

        # Check distance from circle to each edge
        for i in range(len(points)):
            p1 = points[i]
            p2 = points[(i + 1) % len(points)]

            # Find closest point on edge to circle center
            closest = self._closest_point_on_segment(circle.position, p1, p2)
            dist = circle.position.distance_to(closest)

            if dist <= circle.radius:
                return True

        return False

    def _point_in_polygon(self, point, polygon):
        """Check if point is inside polygon using ray casting"""
        x, y = point.x, point.y
        n = len(polygon)
        inside = False

        j = n - 1
        for i in range(n):
            xi, yi = polygon[i].x, polygon[i].y
            xj, yj = polygon[j].x, polygon[j].y

            if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi) + xi):
                inside = not inside
            j = i

        return inside

    def _closest_point_on_segment(self, point, a, b):
        """Find closest point on line segment to given point"""
        ap = point - a
        ab = b - a

        if ab.length_squared() == 0:
            return a

        t = max(0, min(1, ap.dot(ab) / ab.length_squared()))
        return a + ab * t

    def wrap_around_screen(self):
        """Wrap the object around the screen edges"""
        if self.position.x < 0:
            self.position.x = SCREEN_WIDTH
        elif self.position.x > SCREEN_WIDTH:
            self.position.x = 0

        if self.position.y < 0:
            self.position.y = SCREEN_HEIGHT
        elif self.position.y > SCREEN_HEIGHT:
            self.position.y = 0
