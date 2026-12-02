"""Task 8.9: Folder, a recursive composite of files and folders."""
from task_8_9_file import File, check_name


class Folder:
    """A folder that contains files and other folders.

    Relationship: recursive composition. The folder creates every child
    itself (add_file / add_folder), so a child belongs to exactly one
    parent and the tree can never contain a cycle.
    """

    def __init__(self, name):
        check_name(name)
        self.name = name
        self._children = {}  # name -> File or Folder, in insertion order

    @property
    def children(self):
        """The direct children as a read-only tuple."""
        return tuple(self._children.values())

    def _register(self, child):
        """Store a new child; names must be unique inside a folder."""
        if child.name in self._children:
            raise ValueError(f"{child.name!r} already exists here")
        self._children[child.name] = child
        return child

    def add_file(self, name, size):
        """Create a file inside this folder and return it."""
        return self._register(File(name, size))

    def add_folder(self, name):
        """Create a subfolder inside this folder and return it."""
        return self._register(Folder(name))

    def total_size(self):
        """Total size of everything below this folder."""
        return sum(child.total_size() for child in self._children.values())

    def count_files(self):
        """Number of files below this folder."""
        return sum(child.count_files() for child in self._children.values())

    def find_path(self, name, parent_path=""):
        """Path like 'root/dir/file' of the first match, or None."""
        path = f"{parent_path}/{self.name}" if parent_path else self.name
        if self.name == name:
            return path
        for child in self._children.values():
            found = child.find_path(name, path)
            if found:
                return found
        return None

    def find(self, name):
        """Find a file or folder by name anywhere below (or at) this one."""
        if not isinstance(name, str) or not name:
            raise ValueError("name must be a non-empty string")
        return self.find_path(name)


def main():
    """Build a small tree and query it."""
    root = Folder("root")
    docs = root.add_folder("docs")
    docs.add_file("a.txt", 10)
    root.add_file("c.txt", 5)
    print(root.total_size(), root.count_files(), root.find("a.txt"))


if __name__ == "__main__":
    main()
