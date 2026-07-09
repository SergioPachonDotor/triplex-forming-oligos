from torch.nn import Module, Linear, Dropout
from torch.nn.functional import softmax
from torch import tril, ones
from torch import Tensor


class Head(Module):
    """ one head of self-attention """

    def __init__(self, head_size:int, n_embd:int, block_size:int, dropout:float, device:str='cuda') -> None:
        super().__init__()
        self.key:Linear = Linear(n_embd, head_size, bias=False)
        self.query:Linear = Linear(n_embd, head_size, bias=False)
        self.value:Linear = Linear(n_embd, head_size, bias=False)
        self.dropout:Dropout = Dropout(dropout)
        self.tril:Tensor
        self.register_buffer('tril', tril(ones(block_size, block_size)))
        self.device:str = device
        
        
    def forward(self, input_tensor:Tensor) -> Tensor:
        
        B:int
        T:int
        C:int
        B,T,C = input_tensor.shape
        
        
        k:Tensor = self.key.forward(input_tensor).to(self.device)   # (B,T,C)
        q:Tensor = self.query.forward(input_tensor).to(self.device) # (B,T,C)
        v:Tensor = self.value.forward(input_tensor).to(self.device) # (B,T,C)
        
        # compute attention scores ("affinities")
        attention_tensor:Tensor
        attention_tensor = q.matmul(k.transpose(-2,-1)) * (C**-0.5) # (B, T, C) @ (B, C, T) -> (B, T, T)
        attention_tensor = attention_tensor.masked_fill(self.tril[:T, :T] == 0, float('-inf')) # (B, T, T)
        attention_tensor = softmax(attention_tensor, dim=-1) # (B, T, T)
        attention_tensor = self.dropout(attention_tensor)
        
        # perform the weighted aggregation of the values
        return attention_tensor.matmul(v) # (B, T, T) @ (B, T, C) -> (B, T, C)