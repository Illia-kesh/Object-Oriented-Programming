"""Задача 6.8 — параметричний поліморфізм: largest() і TypedList."""
import pytest


def largest(items, key=None):
    """Найбільший елемент будь-яких порівнюваних значень (опційно за key)."""
    items = list(items)
    if not items:
        raise ValueError("послідовність порожня")
    return max(items, key=key) if key else max(items)


class TypedList:
    """Список, що приймає лише елементи заданого типу (інакше TypeError)."""

    def __init__(self, item_type, items=()):
        if not isinstance(item_type, type):
            raise ValueError("item_type має бути типом")
        self._type = item_type
        self._items = []
        for item in items:
            self.append(item)

    @property
    def item_type(self):
        return self._type

    def _check(self, item):
        ok = isinstance(item, self._type)
        if ok and isinstance(item, bool) and self._type is int:
            ok = False  # bool формально є int, але в TypedList(int) його не приймаємо
        if not ok:
            raise TypeError(f"очікується {self._type.__name__}, отримано {type(item).__name__}")

    def append(self, item):
        self._check(item)
        self._items.append(item)

    def __getitem__(self, i):
        return self._items[i]

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)

    def __contains__(self, item):
        return item in self._items

    def __repr__(self):
        return f"TypedList({self._type.__name__}, {self._items!r})"


class Version:
    """Власний клас із __lt__ — для демонстрації largest()."""

    def __init__(self, *parts):
        self.parts = tuple(parts)

    def __lt__(self, other):
        return self.parts < other.parts

    def __repr__(self):
        return "Version" + repr(self.parts)


if __name__ == "__main__":
    print(largest([3, 9, 2]), largest(["pear", "apple"]), largest([Version(1, 2), Version(1, 10)]))
    print(largest(["aa", "b", "cccc"], key=len))
    tl = TypedList(int, [1, 2, 3])
    print(tl)
    try:
        tl.append("4")
    except TypeError as e:
        print("TypeError:", e)


# ---------------------------- тести ----------------------------

def test_largest_different_types():
    assert largest([3, 9, 2]) == 9
    assert largest([1.5, -2.0]) == 1.5
    assert largest(["pear", "apple", "zebra"]) == "zebra"
    v = largest([Version(1, 2), Version(1, 10), Version(1, 9)])
    assert v.parts == (1, 10)


def test_largest_with_key():
    assert largest(["aa", "b", "cccc", "dd"], key=len) == "cccc"
    assert largest([-10, 3, 7], key=abs) == -10
    assert largest(iter([1, 5, 2])) == 5  # будь-яка ітерована послідовність


def test_largest_edge_cases():
    assert largest([42]) == 42
    with pytest.raises(ValueError):
        largest([])
    with pytest.raises(ValueError):
        largest([], key=len)


def test_typed_list_accepts_and_rejects():
    tl = TypedList(int, [1, 2])
    tl.append(3)
    assert list(tl) == [1, 2, 3] and len(tl) == 3 and tl[0] == 1 and 2 in tl
    with pytest.raises(TypeError):
        tl.append("4")
    with pytest.raises(TypeError):
        tl.append(1.5)
    assert len(tl) == 3  # невдала спроба нічого не змінила


def test_typed_list_init_validates_items():
    with pytest.raises(TypeError):
        TypedList(str, ["a", 5])


def test_typed_list_subclass_and_custom_type():
    class Animal: ...
    class Dog(Animal): ...

    tl = TypedList(Animal)
    tl.append(Dog())          # нащадок приймається
    tl.append(Animal())
    with pytest.raises(TypeError):
        tl.append("кіт")
    assert len(tl) == 2


def test_typed_list_bool_is_not_int():
    with pytest.raises(TypeError):
        TypedList(int).append(True)
    tb = TypedList(bool)
    tb.append(True)
    assert list(tb) == [True]


def test_typed_list_empty_and_repr():
    tl = TypedList(str)
    assert len(tl) == 0 and list(tl) == []
    tl.append("x")
    assert repr(tl) == "TypedList(str, ['x'])"
    assert tl.item_type is str


@pytest.mark.parametrize("bad", ["int", 5, None, [int]])
def test_invalid_type_argument(bad):
    with pytest.raises(ValueError):
        TypedList(bad)
