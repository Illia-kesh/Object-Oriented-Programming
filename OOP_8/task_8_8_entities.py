"""Task 8.8: Entity built from components, plus Orc, Tower and Rock."""
from task_8_8_components import Attacker, Component, Health, Mover

ORC_HP, ORC_SPEED, ORC_DAMAGE = 100, 3, 15
TOWER_HP, TOWER_DAMAGE = 300, 25
ROCK_HP = 50


class CannotAttackError(Exception):
    """attack() was called with entities lacking the needed components."""


class Entity:
    """A game object made of components.

    Relationship: composition. Behaviour comes from the set of components
    the entity owns (at most one per component class), not from
    inheritance.
    """

    def __init__(self, name, components):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("name must be a non-empty string")
        self.name = name
        self._components = {}
        for component in components:
            self._add(component)

    def _add(self, component):
        """Store a component, rejecting wrong types and duplicates."""
        if not isinstance(component, Component):
            raise TypeError("expected a Component")
        kind = type(component)
        if kind in self._components:
            raise ValueError(f"duplicate component: {kind.__name__}")
        self._components[kind] = component

    def _find(self, component_class):
        """First component that is an instance of the class, or None."""
        for component in self._components.values():
            if isinstance(component, component_class):
                return component
        return None

    def has(self, component_class):
        """True if the entity has a component of this class."""
        return self._find(component_class) is not None

    def get(self, component_class):
        """Return the component of this class or raise LookupError."""
        component = self._find(component_class)
        if component is None:
            raise LookupError(f"{self.name} has no {component_class.__name__}")
        return component


class Orc(Entity):
    """An orc: Health + Mover + Attacker."""

    def __init__(self, name="Orc"):
        super().__init__(
            name, [Health(ORC_HP), Mover(ORC_SPEED), Attacker(ORC_DAMAGE)])


class Tower(Entity):
    """A tower: Health + Attacker (it cannot move)."""

    def __init__(self, name="Tower"):
        super().__init__(name, [Health(TOWER_HP), Attacker(TOWER_DAMAGE)])


class Rock(Entity):
    """A rock: Health only (it can neither move nor attack)."""

    def __init__(self, name="Rock"):
        super().__init__(name, [Health(ROCK_HP)])


def attack(attacker, target):
    """`attacker` hits `target`; returns the target's remaining hp."""
    if not isinstance(attacker, Entity) or not isinstance(target, Entity):
        raise TypeError("both arguments must be entities")
    if not attacker.has(Attacker):
        raise CannotAttackError(f"{attacker.name} has no Attacker")
    if not target.has(Health):
        raise CannotAttackError(f"{target.name} has no Health")
    health = target.get(Health)
    health.take_damage(attacker.get(Attacker).damage)
    return health.hp


def main():
    """Let an orc hit a tower, and the tower shoot a rock."""
    orc, tower, rock = Orc(), Tower(), Rock()
    print(attack(orc, tower), attack(tower, rock))


if __name__ == "__main__":
    main()
