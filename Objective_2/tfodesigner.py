from torch.nn import Module, Embedding, Sequential, LayerNorm, Linear
from torch.nn.functional import cross_entropy, softmax
from torch import arange, cat, multinomial, Tensor
from block import Block

class TFODesigner(Module):
    def __init__(self, n_embd:int, vocab_size:int, block_size:int, n_head:int, n_layer:int,dropout:float ,device:str='cuda') -> None:
        super().__init__()
        
        # each token directly reads off the logits for the next token from a lookup table
        self.token_embedding_table = Embedding(vocab_size, n_embd, device=device)
        self.position_embedding_table = Embedding(block_size, n_embd, device=device)
        self.__pre_blocks:list[Block] = [Block(n_embd=n_embd, n_head=n_head, dropout=dropout, block_size=block_size, device=device) for i in range(n_layer)]
        self.blocks:Sequential = Sequential(*self.__pre_blocks)
        self.ln_f:LayerNorm = LayerNorm(n_embd) # final layer norm
        self.lm_head:Linear = Linear(n_embd, vocab_size)
        
        # hyperparameters
        self.device:str = device
        self.block_size:int = block_size
        self.n_embd:int = n_embd
        self.vocab_size:int = vocab_size
        self.n_head:int = n_head
        self.n_layer:int = n_layer

    def forward(self, idx:Tensor, targets:Tensor| None) -> tuple[Tensor, Tensor]:
        B, T = idx.shape

        hidden_states:Tensor
        logits:Tensor
        
        # idx and targets are both (B,T) tensor of integers
        embeddings_token:Tensor = self.token_embedding_table.forward(idx).to(self.device) # (B,T,C)
        pos_embbeding:Tensor = self.position_embedding_table.forward(arange(T, device=self.device)).to(self.device) # (T,C)
        
        hidden_states = embeddings_token + pos_embbeding # (B,T,C)
        hidden_states = self.blocks.forward(hidden_states) # (B,T,C)
        hidden_states = self.ln_f.forward(hidden_states) # (B,T,C)
        logits = self.lm_head.forward(hidden_states) # (B,T,vocab_size)

        if targets is None:
            loss = None
        else:
            B, T, C = logits.shape
            logits = logits.view(B*T, C)
            targets = targets.view(B*T)
            loss = cross_entropy(logits, targets)

        return logits, loss

    def generate(self, idx, max_new_tokens):
        # idx is (B, T) array of indices in the current context
        for _ in range(max_new_tokens):
            idx_cond = idx[:, -self.block_size:] # crop idx to the last block_size tokens
            logits, loss = self.forward(idx_cond, None) # get the predictions
            logits = logits[:, -1, :] # focus only on the last time step, becomes (B, C) 
            probs = softmax(logits, dim=-1) # apply softmax to get probabilities, (B, C)
            idx_next = multinomial(probs, num_samples=1) # sample from the distribution, (B, 1)
            idx = cat((idx, idx_next), dim=1) # append sampled index to the running sequence, (B, T+1)
        return idx