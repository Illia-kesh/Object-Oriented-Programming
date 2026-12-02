"""Tests for task 8.8."""
import pytest

from task_8_8_components import Attacker, Health, Mover
from task_8_8_entities import (
    CannotAttackError, Entity, Orc, Rock, Tower, attack,
)


def test_entities_are_made_of_different_components():
    orc, tower, rock = Orc(), Tower(), Rock()
    assert all(orc.has(c) for c in (Health, Mover, Attacker))
    assert tower.has(Health) and tower.has(Attacker)
    assert not tower.has(Mover)
    assert rock.has(Health)
    assert not rock.has(Attacker) and not rock.has(Mover)


def test_attack_reduces_health():
    orc, tower = Orc(), Tower()
    assert attack(orc, tower) == 285
    assert attack(tower, orc) == 75


def test_health_never_drops_below_zero():
    rock = Rock()
    for _ in range(10):
        attack(Tower(), rock)
    assert rock.get(Health).hp == 0


def test_attacker_component_is_required():
    with pytest.raises(CannotAttackError):
        attack(Rock(), Orc())


def test_health_component_is_required():
    ghost = Entity("Ghost", [Attacker(5)])
    with pytest.raises(CannotAttackError):
        attack(Orc(), ghost)


def test_attack_with_non_entities():
    with pytest.raises(TypeError):
        attack("orc", Orc())
    with pytest.raises(TypeError):
        attack(Orc(), None)


def test_get_missing_component():
    with pytest.raises(LookupError):
        Rock().get(Mover)


def test_mover_respects_its_speed_limit():
    mover = Orc().get(Mover)
    mover.move(3, 0)
    assert mover.position == (3.0, 0.0)
    with pytest.raises(ValueError):
        mover.move(3, 1)
    assert mover.position == (3.0, 0.0)


def test_duplicate_or_invalid_components():
    with pytest.raises(ValueError):
        Entity("X", [Health(10), Health(20)])
    with pytest.raises(TypeError):
        Entity("X", ["not a component"])
    with pytest.raises(ValueError):
        Entity("", [])


@pytest.mark.parametrize("make", [
    lambda: Health(0), lambda: Health("10"), lambda: Mover(0),
    lambda: Attacker(-1), lambda: Health(10).take_damage(-5),
])
def test_invalid_component_values(make):
    with pytest.raises(ValueError):
        make()
