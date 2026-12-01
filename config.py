# NIMO-1 Configuration

MODEL_NAME = "NIMOTRON-1"
MODEL_VERSION = "0.1.0"

# Neural network settings
VOCAB_SIZE = 256
CONTEXT_LENGTH = 256
EMBEDDING_DIM = 128

# Transformer settings
NUM_LAYERS = 4
NUM_HEADS = 4

# Training settings
LEARNING_RATE = 0.0003
BATCH_SIZE = 16
DROPOUT = 0.1


'''
VOCAB_SIZE: Number of possible byte tokens.

CONTEXT_LENGTH: Maximum tokens the model processes at once.

EMBEDDING_DIM: Size of each token's numerical representation.

NUM_LAYERS: Number of Transformer blocks.

NUM_HEADS: Number of attention heads.
'''
