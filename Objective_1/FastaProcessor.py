from GeneModel import GeneModel
from OligoSimulator import OligoSimulator

class FastaProcessor:
    """
        FastaProcessor helps to the process of obtaining data from a fasta file.
        The way of use is by initiating the FastaProcessor object: 
        
        >>> my_fasta_processor_object:FastaProcessor = FastaProcessor()
        
        The FastaProcessor object has three atributes:
        
        >>> self.__data_path:str
        >>> self.__loaded_data:GeneModel
        >>> self.__simulated_oligos:list[list[str]]
        
        The FastaProcessor object has the method process_gene() which performs
        the fasta processing:
        
        >>> my_fasta_processor_object.process_gene(path:str, kmer_length:int, simulate_oligos:str ,steps:int)
        
        To access or modify the attributes of the FastaProcessor object you can use the setter and
        getter methods:
        
        To set or access path:
        >>> my_fasta_processor_object.set_data_path(path:str)
        >>> get_data_path:str = my_fasta_processor_object.get_data_path()
        
        To set or access loaded_data:
        >>> my_fasta_processor_object.set_loaded_data(loaded_data:GeneModel)
        >>> loaded_data:GeneModel = my_fasta_processor_object.get_loaded_data()
        
        To set or access simulated_oligos attribute:
        >>> my_fasta_processor_object.set_simulated_oligos(simulated_oligos:list[list[str]])
        >>> simulated_oligos:list[list[str]] = my_fasta_processor_object.get_simulated_oligos()
        
        Note: get_loaded_data() returns GeneModel object which contains the loaded data. On the other hand, 
        it is strongly recommended to avoid the direct modification of the attributes. please use
        the setter and getter methods.
        
    """
    def __init__(self) -> None:
        self.__data_path:str
        self.__loaded_data:GeneModel
        self.__simulated_oligos:list[list[str]]
        
    def set_data_path(self, path:str) -> None:
        """
        Sets the data path. Modifies self.__data_path attribute.
        
        Args:
            path:str
            
        Returns:
            None
        """
        self.__data_path = path
        
    def get_data_path(self) -> str:
        """Gets the data path.

        Returns:
            str: Returns the setted data path.
        """
        
        return self.__data_path
    
    def set_loaded_data(self, loaded_data:GeneModel) -> None:
        """
        Sets the loaded data. Modifies self.__loaded_data attribute.
        
        Args:
            loaded_data:GeneModel
            
        Returns:
            None
        """
        self.__loaded_data = loaded_data
        
    def get_loaded_data(self) -> GeneModel:
        """Gets the loaded data processed in a GeneModel object.

        Returns:
            GeneModel: Returns the setted loaded data data.
        """
        return self.__loaded_data

    def set_simulated_oligos(self, simulated_oligos:list[list[str]]) -> None:
        """
            Sets the simulated oligos. Modifies self.__simulated_oligos attribute.
            
            Args:
                simulated_oligos:list[list[str]]
                
            Returns:
                None
        """   
        self.__simulated_oligos = simulated_oligos
        
    def get_simulated_oligos(self) -> list[list[str]]:
        """Gets the simulated oligos.

            Returns:
                list[list[str]]: Returns the setted simulated_oligos.
        """
        return self.__simulated_oligos
    
    def load_data(self) -> None:
        """Loads fasta file from setted path. Automatically skips the
        FASTA header.
            Returns: 
                None
        """
        data_path:str = self.get_data_path()
        loaded_gene:str = ''
        with open(data_path, 'r') as f:
            for line in f.readlines()[1::]:
                loaded_gene += line.strip()
        gene:GeneModel = GeneModel()
        gene.set_gene_sequence(loaded_gene)
        self.set_loaded_data(gene)

    def process_gene(self, path:str, kmer_length:int, simulate_oligos:str ,steps:int) -> list[str]:
        """
        process_gene() method is used to get the sequences as string from .fasta file and uses the
        GeneModel() object to process the data to obtain kmers and/or simulate designed oligo sequences.
        
        Args:
            >>> path (str): path to the .fasta file.
            >>> kmer_length (int): kmer length to process and design the oligo sequences.
            >>> simulate_oligos (str): Accepted values are 'True' or 'False'. Indicates the if the simulation 
            is performed.
            >>> steps (int): Iteration steps to simulate the oligo sequences.
            
        Returns: 
            None
        """
        
        self.set_data_path(path)
        self.load_data()
        
        gene:GeneModel = self.get_loaded_data()
        gene.set_kmer_length(kmer_length)
        gene.calculate_gene_kmers()

        complementary_sequence:str = gene.find_complementary(original_sequence=gene.get_gene_sequence())
        
        gene.set_complementary_sequence(complementary_sequence)
        
        target_sequences:list[str] = gene.get_gene_kmers()
        
        if simulate_oligos == "TRUE":
            oligo_sim:OligoSimulator = OligoSimulator()
            simulated_oligos:list[list[str]] = []
            
            for sequence in target_sequences:
                oligo_sim.simulate_oligos(sequence, steps)
                simulated_oligos.append(oligo_sim.get_designed_oligos())
            
            self.set_simulated_oligos(simulated_oligos)
        else:
            pass
        
        return target_sequences            

if __name__ == '__main__':
    data_processor:FastaProcessor = FastaProcessor()
    print(help(data_processor))
    data_processor.process_gene('./data/MYC_proto-oncogene.fasta', 25)
    print(data_processor.get_loaded_data().get_complementary_sequence())