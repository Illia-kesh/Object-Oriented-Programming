"""Task 8.8: the components of the entity-component model."""
import math


def _require_number(value, name):
    """Raise ValueError unless `value` is a finite number."""
    valid = (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    )
    if not valid:
        raise ValueError(f"{name} must be a finite number")


def _require_positive(value, name):
    """Raise ValueError unless `value` is a positive finite number."""
    _require_number(value, name)
    if value <= 0:
        raise ValueError(f"{name} must be positive")


class Component:
    """Base class for all components."""


class Health(Component):
    """Hit points; they never drop below zero."""

    def __init__(self, max_hp):
        _require_positive(max_hp, "max_hp")
        self._hp = max_hp

    @property
    def hp(self):
        """Current hit points."""
        return self._hp

    def take_damage(self, amount):
        """Reduce hit points, stopping at zero."""
        _require_number(amount, "damage")
        if amount < 0:
            raise ValueError("damage must not be negative")
        self._hp = max(0, self._hp - amount)


class Mover(Component):
    """Ability to move, limited by speed (maximum distance per move)."""

    def __init__(self, speed):
        _require_positive(speed, "speed")
        self._speed = speed
        self._x = 0.0
        self._y = 0.0

    @property
    def position(self):
        """Current (x, y) position."""
        return (self._x, self._y)

    def move(self, dx, dy):
        """Move by (dx, dy) if the distance does not exceed the speed."""
        _require_number(dx, "dx")
        _require_number(dy, "dy")
        if math.hypot(dx, dy) > self._speed:
            raise ValueError("distance exceeds speed")
        self._x += dx
        self._y += dy


class Attacker(Component):
    """Ability to deal damage."""

    def __init__(self, damage):
        _require_positive(damage, "damage")
        self._damage = damage

    @property
    def damage(self):
        """Damage dealt by one attack (read-only)."""
        return self._damage
