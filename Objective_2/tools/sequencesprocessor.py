import tools.sequencecoding as sequencecoding
from tools.filemanager import FileManager
from tqdm import tqdm

class SequencesProcessor:
    def __init__(self) -> None:
        pass

    def obtain_data_from_path(self, path:str, sheet_name:str, kmer_len:int=3, data_transformation_mode:str="kmers") -> list[list[int]]:
        if data_transformation_mode == "kmers":
            return self.kmers_method(path, sheet_name, kmer_len, data_transformation_mode)
        
        elif data_transformation_mode == "kmers-bin" or data_transformation_mode == "kmers-bin-simplified":
            return self.kmers_bin_method(path, sheet_name, kmer_len, data_transformation_mode)
        
    def kmers_method(self, path:str, sheet_name:str, kmer_len:int=3, mode:str="kmers") -> list[int]:
        parallel:FileManager = FileManager()
        parallel.define_path(path)
        parallel.get_database(sheet_name)
        extracted_data:list[list[str]] = parallel.extract_from_transposed()
        calculated_kmers:list[list[str]] = sequencecoding.matrix_iterator(extracted_data, kmer_lenght=kmer_len, mode=mode)
        encode_calculated_kmers:list[dict[str, list[int]]] = [sequencecoding.encode_sequences(seqs) for seqs in calculated_kmers]
        pretty_sequences:list[int]=sequencecoding.make_pretty_sequences(encode_calculated_kmers)
        return pretty_sequences

    def kmers_bin_method(self, path:str, sheet_name:str, kmer_len:int=3, mode:str="kmers-bin"):
        parallel:FileManager = FileManager()
        parallel.define_path(path)
        parallel.get_database(sheet_name)
        extracted_data:list[list[str]] = parallel.extract_from_transposed()
        calculated_kmers:list[list[str]] = sequencecoding.matrix_iterator(extracted_data, kmer_lenght=kmer_len, mode=mode)
        encode_calculated_kmers:list[list[int]] = [sequencecoding.encode_dna_sequence(seq, sequencecoding.simplified_converter_map) for seqs in tqdm(calculated_kmers) for seq in seqs]
        return encode_calculated_kmers

if __name__ == '__main__':
    
    processor:SequencesProcessor = SequencesProcessor()
    encoded_kmers:list[int] = processor.obtain_data_from_path("./data/GuiaDB.xlsx", sheet_name="Dataframe1", kmer_len=10)