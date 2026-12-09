"""Task 12.8: ChatRoom, the mediator."""
from task_12_8_user import ChatUser


class ChatRoom:
    """GRASP Indirection.

    The room sits between users, so no user holds a reference to any
    other user. Adding or removing participants changes only the room.
    """

    def __init__(self):
        self._members = []

    def join(self, user):
        """Add a user to the room."""
        if not isinstance(user, ChatUser):
            raise ValueError("expected a ChatUser")
        if user in self._members:
            raise ValueError(f"{user.name} is already in the room")
        self._members.append(user)
        user.attach(self)

    def leave(self, user):
        """Remove a user; they stop receiving messages."""
        if user not in self._members:
            raise ValueError("this user is not in the room")
        self._members.remove(user)
        user.detach()

    def broadcast(self, sender, text):
        """Deliver a message to everybody except the sender."""
        if sender not in self._members:
            raise RuntimeError(f"{sender.name} is not in this room")
        for member in self._members:
            if member is not sender:
                member.receive(sender.name, text)
