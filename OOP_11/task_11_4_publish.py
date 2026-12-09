"""Task 11.4 (S): glue that wires data, formatter and saver."""


def publish(data, formatter, saver):
    """Format the data and hand the text to the saver."""
    text = formatter.format(data)
    saver.save(text)
    return text
