from nimo.tokenizer import ByteTokenizer

# Initialize tokenizer
tokenizer = ByteTokenizer()

# Original text
text = "Hello NIMOTRON"

# Convert text into numbers
tokens = tokenizer.encode(text)

# Convert numbers back into text
decoded_text = tokenizer.decode(tokens)

print("Original text:", text)
print("Tokens:", tokens)
print("Decoded text:", decoded_text)

# Verify the result
assert decoded_text == text

print("NIMOTRON tokenizer test: PASSED")
