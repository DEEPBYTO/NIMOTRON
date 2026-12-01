"""
NIMOTRON Tokenizer
Converts text into numerical tokens.
Developed by DEEPBYTO.
"""

class ByteTokenizer:

    def encode(self, text):
        """Convert text into a list of byte values."""
        return list(text.encode("utf-8"))

    def decode(self, tokens):
        """Convert byte values back into text."""
        return bytes(tokens).decode("utf-8", errors="replace")
