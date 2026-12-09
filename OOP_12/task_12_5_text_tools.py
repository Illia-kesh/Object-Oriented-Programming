"""Task 12.5: TextTools."""
import re

from validators import require_text


class TextTools:
    """High Cohesion: processes plain text strings."""

    @staticmethod
    def slugify(text):
        """URL-friendly form: lower case, words joined with '-'."""
        words = re.findall(r"[a-z0-9]+", require_text(text, "text").lower())
        return "-".join(words)

    @staticmethod
    def word_count(text):
        """Number of whitespace-separated words."""
        if not isinstance(text, str):
            raise ValueError("text must be a string")
        return len(text.split())
