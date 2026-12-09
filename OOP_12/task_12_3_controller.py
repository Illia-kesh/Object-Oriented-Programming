"""Task 12.3: TodoController and a thin UI loop."""
ERROR_PREFIX = "error: "


class TodoController:
    """GRASP Controller.

    It receives system commands as text, calls the model and builds the
    reply. The model knows nothing about commands or text output.
    """

    def __init__(self, todo):
        self._todo = todo
        self._actions = {
            "add": self._add, "done": self._done, "list": self._list,
        }

    def handle(self, command):
        """Run one command line and return the reply text."""
        verb, _, argument = command.strip().partition(" ")
        action = self._actions.get(verb)
        if action is None:
            return f"{ERROR_PREFIX}unknown command {verb!r}"
        try:
            return action(argument.strip())
        except ValueError as error:
            return f"{ERROR_PREFIX}{error}"

    def _add(self, argument):
        return f"added: {self._todo.add(argument)}"

    def _done(self, argument):
        if not argument.isdigit():
            raise ValueError("done needs a task number")
        return f"done: {self._todo.mark_done(int(argument))}"

    def _list(self, _argument):
        items = self._todo.items()
        if not items:
            return "(empty)"
        marks = {True: "x", False: " "}
        return "\n".join(
            f"{number}. [{marks[done]}] {text}"
            for number, (text, done) in enumerate(items, start=1))


def run_ui(controller, lines, write=print):
    """Thin UI: forward each line to the controller, print the reply."""
    for line in lines:
        write(controller.handle(line))
