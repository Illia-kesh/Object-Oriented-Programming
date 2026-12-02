"""Task 8.2: a Computer built from CPU, RAM and Disk (composition)."""
from task_8_2_parts import CPU, RAM, Disk

SPEC_SIZE = 3  # (name, characteristic, price)


def _build(part_class, spec):
    """Create a part from a plain (name, characteristic, price) spec."""
    if not isinstance(spec, (tuple, list)) or len(spec) != SPEC_SIZE:
        raise ValueError("a part spec must be (name, characteristic, price)")
    return part_class(*spec)


class Computer:
    """A computer made of a CPU, RAM and a Disk.

    Relationship: composition. The computer builds its own parts from
    plain specs, so nobody else holds a reference to a part it owns, and
    the parts are immutable, so outside code cannot change them.
    """

    def __init__(self, cpu, ram, disk):
        self._parts = (
            _build(CPU, cpu),
            _build(RAM, ram),
            _build(Disk, disk),
        )

    @property
    def parts(self):
        """The parts as a tuple of frozen objects (safe to expose)."""
        return self._parts

    def total_price(self):
        """Sum of the prices of all parts."""
        return sum(part.price for part in self._parts)

    def spec(self):
        """Multi-line description with a total at the end."""
        lines = [
            f"{part.kind}: {part.name} ({part.characteristic})"
            f" - {part.price:.2f}"
            for part in self._parts
        ]
        lines.append(f"Total: {self.total_price():.2f}")
        return "\n".join(lines)


def main():
    """Build a computer and print its specification."""
    computer = Computer(
        ("Ryzen 5 5600", "6 cores", 150),
        ("Kingston Fury", "16 GB DDR4", 40),
        ("Samsung 980", "1 TB NVMe", 80),
    )
    print(computer.spec())


if __name__ == "__main__":
    main()
