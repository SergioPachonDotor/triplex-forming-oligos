from FastaProcessor import FastaProcessor
from OligoStats import OligoStats
import sys

class TFODesigner:
    def __init__(self, data_path:str, kmer_length:int, simulate_oligos:str="TRUE", steps:int=10000) -> None:
        
        self.__data_path:str = data_path
        self.__kmer_length:int = kmer_length
        self.__simulate_oligos:str = simulate_oligos
        self.__steps:int = steps
        
    # ______ Setter Methods _______
    
    def set_data_path(self, data_path: str) -> None:
        """
        Setter method for data_path attribute.

        Parameters:
            data_path (str): The new data_path value to set.
        """
        self.__data_path = data_path

    def set_kmer_length(self, kmer_length: int) -> None:
        """
        Setter method for kmer_length attribute.

        Parameters:
            kmer_length (int): The new kmer_length value to set.
        """
        self.__kmer_length = kmer_length

    def set_simulate_oligos(self, simulate_oligos: str) -> None:
        """
        Setter method for simulate_oligos attribute.

        Parameters:
            simulate_oligos (str): The new simulate_oligos value to set.
        """
        self.__simulate_oligos = simulate_oligos

    def set_steps(self, steps: int) -> None:
        """
        Setter method for steps attribute.

        Parameters:
            steps (int): The new steps value to set.
        """
        self.__steps = steps
        
        
    # _____ Getter Methods _____
    def get_data_path(self) -> str:
        """
        Getter method for data_path attribute.

        Returns:
            str: The value of data_path attribute.
        """
        return self.__data_path

    def get_kmer_length(self) -> int:
        """
        Getter method for kmer_length attribute.

        Returns:
            int: The value of kmer_length attribute.
        """
        return self.__kmer_length

    def get_simulate_oligos(self) -> str:
        """
        Getter method for simulate_oligos attribute.

        Returns:
            str: The value of simulate_oligos attribute.
        """
        return self.__simulate_oligos

    def get_steps(self) -> int:
        """
        Getter method for steps attribute.

        Returns:
            int: The value of steps attribute.
        """
        return self.__steps
    
    # _____ Methods _____ 

    def simulate_oligos(self) -> tuple[list[list[str]], list[dict[str, list[int]]], list[str]]:
        
        data_path:str = self.get_data_path()
        kmer_length:int = self.get_kmer_length()
        simulate_oligos:str = self.get_simulate_oligos()
        steps:int = self.get_steps()
        
        data_processor:FastaProcessor = FastaProcessor()
        target_sequences:list[str] =data_processor.process_gene(data_path, kmer_length, simulate_oligos, steps)
        stats_processor:OligoStats = OligoStats()
        
        if simulate_oligos == "TRUE":
            
            simulated_oligos:list[list[str]] = data_processor.get_simulated_oligos()
            final_simulated_oligos_matrix:list[dict[str, list[int]]] = []
            final_simulated_oligos:list[list[str]] = []
            
            for oligo_array in simulated_oligos:
                oligo_array:list[str] = stats_processor.filter_by_G_content(oligo_array)
                oligo_array:list[str] = stats_processor.filter_by_pyrimidine_stops(oligo_array)
                oligo_array:list[str] = stats_processor.filter_by_guanine_repetitions(oligo_array)
                oligo_array:list[str] = stats_processor.filter_by_adenine_repetitions(oligo_array)
                oligo_array:list[str] = stats_processor.filter_by_pyrimidine_start(oligo_array)
                final_simulated_oligos.append(oligo_array)
                final_simulated_oligos_matrix.append(stats_processor.create_matrix_from_sequences(oligo_array))
                
            return final_simulated_oligos, final_simulated_oligos_matrix, target_sequences
        
        else:
            pass        
        
                    
if __name__ == '__main__':
    
    if len(sys.argv) > 1:
        data_path:str = str(sys.argv[1])
        kmer_length:int = int(sys.argv[2])
        simulate_oligos:str = sys.argv[3].upper()
        
        print("\n")
        print("Data path:", data_path)
        print(f"Kmer length: {kmer_length} nt")
        print(f"Simulate oligos: {simulate_oligos}")
        print("\n")
    
    # data_path:str = './data/MYC_proto-oncogene.fasta'
    # kmer_length:int = 25
    TFODesigner(data_path, kmer_length, simulate_oligos, 1000)