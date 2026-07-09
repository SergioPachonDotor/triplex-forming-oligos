from torch.nn import Module, Linear, Dropout, ReLU, Sequential, GELU
from torch import Tensor

class NeuralNetwork(Module):
    """ a simple linear layer followed by a non-linearity (Feedforward)"""

    def __init__(self, n_embd:int, dropout:float) -> None:
        super().__init__()
        self.neural_network:Sequential = Sequential(Linear(n_embd, 4 * n_embd), ReLU(), Linear(4 * n_embd, n_embd), Dropout(dropout))

    def forward(self, input_tensor:Tensor) -> Tensor:
        return self.neural_network.forward(input_tensor)