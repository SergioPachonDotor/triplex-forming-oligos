from torch import cuda, manual_seed, tensor, Tensor, long, save, load, zeros
from torch.optim import AdamW
from datatools import easy_encode, easy_decode, train_model
from tfodesigner import TFODesigner
from tools.sequencesprocessor import SequencesProcessor
from tools.sequencecoding import unique_characters

manual_seed(1337)

# Load Data
processor:SequencesProcessor = SequencesProcessor()

# Characters
chars:list[str]=sorted(list(unique_characters.values())) # Unique characters in the text
vocab_size:int=len(chars) # Number of unique characters
processor:SequencesProcessor = SequencesProcessor()
encoded_kmers:list[int] = processor.obtain_data_from_path("./GuiaDB.xlsx", sheet_name="Dataframe1", kmer_len=10)

# Transform Data
data:Tensor = tensor(encoded_kmers, dtype=long)
print(data)
# Data Split
split_by:int = int(0.9*len(data))
training_data:Tensor = data[:split_by]
verification_data:Tensor = data[split_by:]

# hyperparameters
batch_size = 128 # how many independent sequences will we process in parallel?
block_size = 128 # what is the maximum context length for predictions?
max_iters = 1000
eval_interval = 100
learning_rate = 1e-3
eval_iters = 200
n_embd = 128
n_head = 8
n_layer = 8
dropout = 0.0

# ------------
device = 'cuda'
# ------------

# ------------
train:bool = True
# ------------

output_name:str = "Trained_Model_TFO_1_6M_v2.pth"

new_model:TFODesigner = TFODesigner(n_embd=n_embd, vocab_size=vocab_size, block_size=block_size, n_head=n_head, n_layer=n_layer, device=device, dropout=dropout)
cuda_model = new_model.to(device)
optimizer:AdamW = AdamW(cuda_model.parameters(), lr=learning_rate)

if train==True:
    print(sum(p.numel() for p in cuda_model.parameters())/1e6, 'M parameters')

    train_model(cuda_model, eval_interval, optimizer, training_data, verification_data, eval_interval, batch_size, block_size, max_iters)

    # Save
    save({'model_state_dict': cuda_model.state_dict(),'optimizer_state_dict': optimizer.state_dict()}, output_name)
    
elif train == False:
    # Load
    loaded_model = TFODesigner(n_embd=n_embd, vocab_size=vocab_size, block_size=block_size, n_head=n_head, n_layer=n_layer, device=device, dropout=dropout)
    optimizer:AdamW = AdamW(loaded_model.parameters(), lr=learning_rate)
    checkpoint = load(output_name)
    loaded_model.load_state_dict(checkpoint['model_state_dict'])
    optimizer.load_state_dict(checkpoint['optimizer_state_dict'])
    loaded_model = loaded_model.to(device)
    loaded_model.eval()
    Query_Text:list[int] = easy_encode(chars, "CCCTTTTTCT") # GGAAGGGGTGGGAGGGGTGGGAGGGGTAAAG-GTTGAGTC.TG
    context:Tensor = Tensor(Query_Text).unsqueeze(0).to(dtype=long).to(device)
    # context = zeros((6, 1), dtype=long, device=device)

    print(easy_decode(chars, loaded_model.generate(context, max_new_tokens=30)[0].tolist()))

