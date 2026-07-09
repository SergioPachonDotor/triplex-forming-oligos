from torch import Tensor, randint, stack, randint, stack, zeros, no_grad, cat
from torch.optim import AdamW
import math
from tqdm import tqdm

def stoi_func(characters:list[str]) -> dict[str, int]:
    return {ch:i for i, ch in enumerate(characters)}

def itos_func(characters:list[str]) -> dict[int, str]:
    return {i:ch for i, ch in enumerate(characters)}

def easy_encode(characters:list[str], text_to_encode:str) -> list[int]:
    stoi:dict[str, int] = stoi_func(characters)
    return [stoi[item] for item in text_to_encode]

def easy_decode(characters:list[str], text_to_decode:list[int]) -> str:
    itos:dict[int, str] = itos_func(characters)
    return ''.join([itos[item] for item in text_to_decode])

def choose_batch(data:Tensor, batch_size:int, block_size:int, device:str='cuda') -> tuple[Tensor, Tensor]:
    random_indexes:Tensor = randint(len(data) - block_size, (batch_size, )).to(device)
    input_tensor:Tensor = stack([data[indx : indx + block_size] for indx in random_indexes]).to(device)
    target_tensor:Tensor = stack([data[indx + 1 : indx + block_size + 1] for indx in random_indexes]).to(device)
    return input_tensor, target_tensor

# def choose_batch(data: Tensor, batch_size: int, block_size: int, device: str = 'cuda') -> Tensor:
#     random_indexes: Tensor = randint(len(data) - block_size, (batch_size,)).to(device)
#     input_tensor: Tensor = cat([data[indx: indx + block_size] for indx in random_indexes], dim=0).to(device)
#     target_tensor: Tensor = cat([data[indx + 1 : indx + block_size + 1] for indx in random_indexes], dim=0).to(device)
#     return input_tensor, target_tensor

@no_grad()
def estimate_loss(
                    model, train_data:Tensor, eval_data:Tensor, eval_each:int=200,
                    batch_size:int=16, block_size:int=32
                    ) -> dict[str, Tensor]:
    loss:Tensor
    out:dict[str, Tensor]
    out = {'train': [], 'eval': []}
    model.eval()
    for indx, data in enumerate([train_data, eval_data]):
        
        losses = zeros(eval_each)
        
        for k in range(eval_each):
            input_tensor, target_tensor = choose_batch(data, batch_size, block_size)
            logits, loss = model.forward(input_tensor, target_tensor)
            losses[k] = loss.item()
            
        if indx == 0:
            out['train'] = losses.mean()
            
        elif indx == 1:
            out['eval'] = losses.mean()
            
    model.train()
    
    return out
    
def train_model(
                model, eval_interval:int, optimizer:AdamW, train_data:Tensor,
                eval_data:Tensor, eval_each:int=200, batch_size:int=16, block_size:int=32,
                max_iters:int=5000, log_prefix:str="unknown",
                ) -> None:
    
    input_tensor:Tensor
    target_tensor:Tensor
    loss:Tensor
    
    log_data:dict[int, dict[str, Tensor]] = {}
    
    with open(f"{log_prefix}_model_train.csv", "w") as f:
        f.write("step, train_loss, val_loss\n")
        for iter in tqdm(range(max_iters)):
            # every once in a while evaluate the loss on train and val sets
            if iter % eval_interval == 0 or iter == (max_iters - 1):
                losses = estimate_loss(model, train_data, eval_data, eval_each, batch_size, block_size)
                log_data[iter] = losses
                f.write(f"{iter}, {log_data[iter]['train']:.6f}, {log_data[iter]['eval']:.6f}\n")

            # sample a batch of data
            input_tensor, target_tensor = choose_batch(train_data, batch_size, block_size)

            # evaluate the loss
            logits, loss = model.forward(input_tensor, target_tensor)
            optimizer.zero_grad(set_to_none=True)
            loss.backward()
            optimizer.step()
        f.close


@no_grad()
def calculate_perplexity(model, data:Tensor, batch_size:int, block_size:int, num_batches:int=100):
    model.eval()
    total_loss:float = 0
    device:str = model.device
    
    for _ in tqdm(range(num_batches)):
        inputs, targets = choose_batch(data, batch_size, block_size, device)
        _, loss = model(inputs, targets)
        total_loss += loss.item()

    avg_loss:float = total_loss / num_batches
    perplexity:float = math.exp(avg_loss)
    return perplexity