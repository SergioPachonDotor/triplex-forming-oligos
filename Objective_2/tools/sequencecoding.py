import random

unique_characters:dict[int, str] = dict(enumerate({"-", ".", "A", "T", "G", "C"}))
# converter_map:dict[str, list] = {"A":[0, 0, 0, 0], "T":[1, 1, 0, 0], "G":[1, 0, 0, 0], "C":[0, 1, 0, 0], "3":[0, 0, 1, 0], "5":[0, 0, 0, 1], "-":[1, 1, 1, 0], ".": [1, 1, 1, 1]}
simplified_converter_map:dict[str, list] = {"A":[0, 0, 0], "T":[1, 1, 0], "G":[1, 0, 0], "C":[0, 1, 0], ".": [1, 1, 1], " ": [0, 1, 1]}

def repeat_choice(nts, nt_len=3) -> str:
    return ''.join([random.choice(nts) for n in range(nt_len)])

def strands_random_simulator(nts:list[str], nt_len:int=3, num_seqs:int=10) -> list[str]:
    return [f"{repeat_choice(nts, nt_len)}-{repeat_choice(nts, nt_len)}.{repeat_choice(nts, nt_len)}" for i in range(num_seqs)]

def triplex_coder(seq:str) -> int:
    unique_characters_mod:dict[str, int] = {v:k for k, v in unique_characters.items()}
    return [unique_characters_mod[s] for s in seq]

def triplex_decoder(coded_seq:list[int]) -> str:
    decoded :str = ''.join([unique_characters[i] for i in coded_seq])
    return decoded

def encode_sequences(seqs:list[str]) -> dict[str, list[int]]:
    coded  : dict[str, int] = {seq: triplex_coder(seq) for seq in seqs}
    return coded

def decode_sequences(seqs:list[int]) -> list[str]:
    return [triplex_decoder(seq) for seq in seqs]

def kmer_calculator(sequence:str, kmer_length:int) -> list[str]:
    return [sequence[i:i+kmer_length] for i in range(len(sequence) - kmer_length + 1)]

def kmers_from_triplex(TTS_5_3:str, TTS_3_5:str, TFO_5_3:str, kmer_lenght:int) -> list[list[str]]:
    return [kmer_calculator(TTS_5_3, kmer_lenght), kmer_calculator(TTS_3_5, kmer_lenght), kmer_calculator(TFO_5_3, kmer_lenght)]

def create_string(TTS_5_3_kmer:str, TTS_3_5_kmer:str, TFO_5_3_kmer:str) -> str:
    return f"{TTS_5_3_kmer}-{TTS_3_5_kmer}.{TFO_5_3_kmer}"

def create_complex_string(TTS_5_3_kmer:str, TTS_3_5_kmer:str, TFO_5_3_kmer:str) -> str:
    return f"{TTS_3_5_kmer}-{TTS_5_3_kmer}.{TFO_5_3_kmer}"

def create_simple_string(TTS_5_3_kmer:str, TFO_5_3_kmer:str) -> str:
    return f"{TTS_5_3_kmer}.{TFO_5_3_kmer}"

def create_strings_from_triplex(triplex_kmers) -> tuple[list[str]]:
    return [create_string(triplex_kmers[0][i], triplex_kmers[1][i], triplex_kmers[2][i]) for i in range(len(triplex_kmers[0]))]

def iter_kmers_per_sequence(sequences:list[str], mode:str="kmers"):
    if mode == "kmers":
        return [create_string(sequences[1][j], sequences[0][j], sequences[2][j]) for j in range(len(sequences[0]))]
    
    elif mode == "kmers-bin":
        return [create_complex_string(sequences[1][j], sequences[0][j], sequences[2][j]) for j in range(len(sequences[0]))]
    
    elif mode == "kmers-bin-simplified":
        return [create_simple_string(sequences[1][j], sequences[2][j]) for j in range(len(sequences[0]))]

def matrix_iterator(matrix:list[list[str]], kmer_lenght:int=3, mode:str="kmers") -> list[list[str]]: # input matrix dim(36x3)
    triplex_calculated_kmers:list[list[str]] = []
    for i in range(len(matrix)):
        TTS_3_5:str = matrix[i][0].strip().replace("Τ", "T").replace("Α", "A")
        TTS_5_3:str = matrix[i][1].strip().replace("Τ", "T").replace("Α", "A")
        TFO_5_3:str = matrix[i][2].strip().replace("Τ", "T").replace("Α", "A")
        
        if len(TTS_5_3) < len(TFO_5_3):
            TFO_5_3 = TFO_5_3[0: len(TTS_5_3)]
            
        elif len(TTS_5_3) > len(TFO_5_3):
            TTS_5_3 = TTS_5_3[0: len(TFO_5_3)]
            TTS_3_5 = TTS_3_5[0: len(TFO_5_3)]
            
        if len(TTS_5_3) == len(TFO_5_3):
            kmers_per_triplex:list[list[str]] = kmers_from_triplex(TTS_3_5, TTS_5_3, TFO_5_3, kmer_lenght)
            triplex_calculated_kmers.append(iter_kmers_per_sequence(kmers_per_triplex, mode))

        else:
            print("\n")
            print("Error!")
            print(f"Check dimentions for kmers: TTS 3' -> 5' {len(TTS_3_5)}, TTS 5' -> 3' {len(TTS_5_3)}, TFO 5' -> 3' {len(TFO_5_3)}")
            print(f"Sequence index: {i}")
            print("\n")
            break
            
    return triplex_calculated_kmers

def make_pretty_sequences(sequences:list[dict[str, list[int]]]) -> list[int]:
    coded_sequences_array:list[list[int]] = []
    for index1, item1 in enumerate(sequences):
        for index2, item2 in enumerate(item1.values()):
            for index3, item3 in enumerate(item2):
                coded_sequences_array.append(item3)
    return coded_sequences_array


def encode_dna_sequence(DNA_sequence:str, converter_map:dict[str, list]) -> list[int]:
    bit_depht:int = len(converter_map['A'])
    converted_seq:list[int] = []
    for nt in DNA_sequence:
        for i in range(bit_depht):
            # nt = nt.replace("Τ", "T").replace("Α", "A")
            converted_seq.append(converter_map[nt][i])
    return converted_seq
            
def decode_dna_sequence(coded_DNA_sequence:list[int], converter_map:dict[str, list]) -> str:
    
    bit_depht:int = len(converter_map['A'])
    decoded_seq:list[list[int]] = []
    decoded_sequence:str = ""
    tmp_array:list[int] = []
    
    for indx, bit in enumerate(coded_DNA_sequence):
        tmp_array.append(bit)
        if ((indx + 1) % bit_depht == 0) and indx != 0:
            decoded_seq.append(tmp_array)
            tmp_array:list[int] = []
            
    for indx, value_item in enumerate(decoded_seq):
        for nt, byte in converter_map.items():
            if value_item == byte:           
                decoded_sequence +=  nt
                
    return decoded_sequence

def reconstruct_TFO_sequence(generated_sequences:list[str]) -> str:
    return ''.join([sequence.split('.')[1] for sequence in generated_sequences])

if __name__ == '__main__':
    nts:list[str] = ["A", "T", "C", "G"]
    strands:list[str] = strands_random_simulator(nts, 3, 10)
    print(strands)
    encoded_seqs:dict[str, int] = encode_sequences(strands)
    decoded_seqs:list[str]=decode_sequences(encoded_seqs.values())