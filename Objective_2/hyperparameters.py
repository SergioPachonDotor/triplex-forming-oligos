# hyperparameters
batch_size:int = 64 # how many independent sequences will we process in parallel?
block_size:int = 64 # what is the maximum context length for predictions?

max_iters:int = 5000
eval_interval:int = 100
learning_rate:float = 1e-3
eval_iters:int = 200

n_embd:int = 128
n_head:int = 32
n_layer:int = 16
dropout:float = 0.0