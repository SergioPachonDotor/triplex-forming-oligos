from torch.nn import Module, ModuleList, Dropout, Linear
from head import Head
from torch import cat
from torch import Tensor

class MultiHeadAttention(Module):
    """ multiple heads of self-attention in parallel """

    def __init__(self, num_heads:int, head_size:int, n_embd:int, dropout:float, block_size:int, device:str='cuda') -> None:
        super().__init__()
        self.heads:ModuleList = ModuleList([Head(head_size, n_embd, block_size, dropout) for _ in range(num_heads)]) # Calcualtes multiple heads
        self.linear_layer:list = Linear(n_embd, n_embd) # Returns to original dimentions the multihead attention.
        self.dropout:Dropout = Dropout(dropout)
        self.device:str = device

    def forward(self, input_tensor:Tensor) -> Tensor:
        multiheadattention:Tensor = cat([head(input_tensor) for head in self.heads], dim=-1).to(self.device)
        return self.dropout.forward(self.linear_layer(multiheadattention))