class ByteTokenizer:
    def encode(self, text):
        """Convert text into a list of numbers."""
        return list(text.encode("utf-8"))

    def decode(self, tokens):
        """Convert numbers back into text."""
        return bytes(tokens).decode("utf-8", errors="replace")
