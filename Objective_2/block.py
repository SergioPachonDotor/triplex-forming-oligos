
from torch.nn import LayerNorm, Module
from torch import Tensor
from neuralnetwork import NeuralNetwork
from multiheadattention import MultiHeadAttention

# B is the batch size,
# T is the sequence length (for sequences like in NLP models),
# n_embd is the embedding or feature dimension,

class Block(Module):
    """ Transformer block: communication followed by computation """

    def __init__(self, n_embd:int, n_head:int, dropout:str, block_size:float, device:str='cuda') -> None:
        # n_embd: embedding dimension, n_head: the number of heads we'd like
        super().__init__()
        head_size :int= n_embd // n_head
        self.multiple_heads:MultiHeadAttention = MultiHeadAttention(n_head, head_size, n_embd, dropout, block_size, device)
        self.neural_network:NeuralNetwork = NeuralNetwork(n_embd, dropout)
        self.layer_normalization_1:LayerNorm = LayerNorm(n_embd)
        self.layer_normalization_2:LayerNorm = LayerNorm(n_embd)
        self.device:str = device

    def forward(self, input_tensor:Tensor) -> Tensor:
        input_tensor = input_tensor + self.multiple_heads.forward(self.layer_normalization_1(input_tensor))
        input_tensor = input_tensor + self.neural_network.forward(self.layer_normalization_2(input_tensor))
        return input_tensor