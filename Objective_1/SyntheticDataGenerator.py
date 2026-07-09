import random
from TFODesigner import TFODesigner
from pandas import DataFrame
from GeneModel import GeneModel
from tqdm import tqdm

class SyntheticDataGenerator:
    def __init__(self, data_path:str, output_path:str, kmers_range:list[int], default_random_seed:bool=True, samples:int=1000):
        self.__data_path:str = data_path
        self.__output_path:str = output_path
        self.__kmers_range:list[int] = kmers_range
        self.__samples:int = samples
        self.default_random_seed() if default_random_seed == True else None
        
    def set_data_path(self, path:str) -> None:
        self.__data_path = path
        
    def get_data_path(self) -> str:
        return self.__data_path
    
    def set_output_path(self, path:str) -> None:
        self.__output_path = path
        
    def get_output_path(self) -> str:
        return self.__output_path
    
    def set_kmers_range(self, kmers_range:list[int]) -> None:
        self.__kmers_range = kmers_range
        
    def get_kmers_range(self) -> list[int] :
        return self.__kmers_range
    
    def set_samples(self, samples:int) -> None:
        self.__samples = samples
        
    def get_samples(self) -> int:
        return self.__samples
    
    def default_random_seed(self) -> None:
        random.seed(271161270783270798)
        
    def generate_synthetic_database(self) -> None:
        # | TTS_3_5 | TTS_5_3 | TFO_5_3 |
        data_path:str = self.get_data_path()
        kmers_range:list[int] = self.get_kmers_range()
        samples:int = self.get_samples()
        header:list[str] = ["TTS_3_5", "TTS_5_3", "TFO_5_3"]
        model:GeneModel = GeneModel()
        
        pre_dataframe:dict[str, list[str]] = {"TTS_3_5": [], "TTS_5_3": [], "TFO_5_3": []}
        
        print("\n")
        print("Generating Database ...")
        print("\n")
        
        for kmer_length in tqdm(range(kmers_range[0], kmers_range[1] + 1)):
            simulation:TFODesigner = TFODesigner(data_path, kmer_length, "TRUE", samples)
            simulated_oligos, simulated_oligo_matrixes, target_sequences = simulation.simulate_oligos()
            complementary_sequences:dict[int, str] = {indx: model.find_complementary(target_sequence, reverse_complement=False) for indx, target_sequence in enumerate(target_sequences)}
            
            for indx, tts in enumerate(target_sequences):
                for designed_kmers in simulated_oligos:
                    for oligo in designed_kmers:
                        pre_dataframe["TTS_3_5"].append(complementary_sequences[indx])
                        pre_dataframe["TTS_5_3"].append(tts)
                        pre_dataframe["TFO_5_3"].append(oligo)
        
        dataframe:DataFrame = DataFrame(pre_dataframe)
        print(dataframe.head())
        dataframe.to_excel("../data_2/Synthetic_Database.xlsx", sheet_name="Dataframe1", index=False)
        
if __name__ == '__main__':
    data_path:str = "../data_1/cMYC-proto-oncogene-GRch38.fasta"
    print("\n")
    print("Data path:", data_path)
    print("\n")
    simulation:SyntheticDataGenerator = SyntheticDataGenerator(data_path, data_path, [15, 30], samples=10000)
    simulation.generate_synthetic_database()
        
    