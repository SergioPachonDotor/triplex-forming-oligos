from OligoStats import OligoStats

class GeneModel:
    """GeneModel helps to organize essential information for the 
    processing of a gene in FASTA format. The way of ue is by initiating
    the GeneModel object:
    
    >>> my_gene_model_object:GeneModel = GeneModel()
    >>> my_gene_model_object.set_gene_sequence('AGGAGGGTGGACGGCGTATGGGAGGAGGGTACGGCGT')
    >>> my_gene_model_object.set_kmer_length(15)
    >>> my_gene_model_object.calculate_gene_kmers()
    >>> print(my_gene_model_object.get_gene_kmers())
    
    The above example shows how to calculate multiple kmers from a sequence of length 30.
    
    The GeneModel object has 6 attributes: 
    >>> self.__gene_sequence: str
    >>> self.__complementary_sequence:str
    >>> self.__gene_length: int
    >>> self.__kmer_length: int
    >>> self.__gene_kmers: list[str]
    >>> self.__complementary_rule:dict[str, str] = {'A':'T', 'G':'C', 'C':'G', 'T':'A'}
    
    To access or modify the attributes of the GeneModel object you can use the setter and
    getter methods:
    
    >>> gene_sequence:str = 'AGGAGGGTGGACGGCGTATGGGAGGAGGGTACGGCGT'
    >>> reverse_complement_sequence:str = 'ACGCCGTACCCTCCTCCCATACGCCGTCCACCCTCCT'

    To set or access the gene sequence:
    >>> my_gene_model_object.set_gene_sequence(gene_sequence)
    >>> my_gene_model_object.get_gene_sequence()
    
    To set or access the complementary sequence:    
    >>> my_gene_model_object.set_complementary_sequence(reverse_complement_sequence)
    >>> my_gene_model_object.get_complementary_sequence()
    
    To set or access the gene length:
    >>> my_gene_model_object.set_gene_length(len(gene_sequence))
    >>> my_gene_model_object.get_gene_length()
    
    To set or access the kmer length:
    >>> my_gene_model_object.set_kmer_length(15)
    >>> my_gene_model_object.get_kmer_length()
    
    To set or access the gene kmers:
    >>> my_gene_model_object.set_gene_kmers(<list[str]>)
    >>> my_gene_model_object.get_gene_kmers()
    
    To access the complementary rule:
    >>> my_gene_model_object.get_complementary_rule()
    
    Note: It is strongly recommended to avoid the direct modification of the attributes, please use
    the setter and getter methods.
    """
    def __init__(self) -> None:
        self.__gene_sequence: str
        self.__complementary_sequence:str
        self.__gene_length: int
        self.__kmer_length: int
        self.__gene_kmers: list[str]
        self.__complementary_rule:dict[str, str] = {'A':'T', 'G':'C', 'C':'G', 'T':'A'}

    def set_gene_sequence(self, gene_sequence: str) -> None:
        """
        Sets the gene_sequence. Modifies self.__gene_sequence attribute.
        
        Args:
            gene_sequence:str
            
        Returns:
            None
        """
        self.__gene_sequence = gene_sequence
        self.__gene_length = len(gene_sequence)

    def get_gene_sequence(self) -> str:
        """Gets the gene sequence.

        Returns:
            str: Returns the setted gene_sequence.
        """
        return self.__gene_sequence

    def set_complementary_sequence(self, complementary_sequence:str) -> None:
        """
        Sets the complementary sequence. Modifies self.__complementary_sequence attribute.
        
        Args:
            complementary_sequence:str
            
        Returns:
            None
        """
        self.__complementary_sequence = complementary_sequence
        
    def get_complementary_sequence(self) -> str:
        """Gets the complementary sequence.

        Returns:
            str: Returns the setted complementary_sequence.
        """
        return self.__complementary_sequence

    def get_gene_length(self) -> int:
        """Gets the gene length.

        Returns:
            int: Returns the setted gene_length.
        """
        return self.__gene_length

    def set_kmer_length(self, kmer_length: int) -> None:
        """
        Sets the kmer_length. Modifies self.__kmer_length attribute.
        
        Args:
            kmer_length: int
            
        Returns:
            None
        """
        self.__kmer_length = kmer_length

    def get_kmer_length(self) -> int:
        """Gets the kmer length.

        Returns:
            int: Returns the setted kmer_length.
        """
        return self.__kmer_length

    def set_gene_kmers(self, gene_kmers: list[str]) -> None:
        """
        Sets the gene kmers. Modifies self.__gene_kmers attribute.
        
        Args:
            gene_kmers: list[str]
            
        Returns:
            None
        """
        self.__gene_kmers = gene_kmers

    def get_gene_kmers(self) -> list[str]:
        """Gets the gene kmer.

        Returns:
            list[str]: Returns the setted gene_kmer.
        """
        return self.__gene_kmers
    
    def get_complementary_rule(self) -> dict[str, str]:
        """Gets the complementary rule.

        Returns:
            dict[str, str]: Returns the setted complementary_rule.
        """
        return self.__complementary_rule
    
    def calculate_gene_kmers(self) -> None:
        """
        This method calculates all the possible gene kmers (gene length - (kmer length + 1)) and filters the possible kmers 
        by employing the canonical rules for the Triple Forming Oligos (TFOs).
        
        Filters are methods implemented in the OligoStats() object.
        
        >>> stats_processor:OligoStats = OligoStats()
        
        To filter by the content of Guanines use:
        >>> stats_processor.filter_by_G_content(gene_kmers:list[str])
        
        To filter by the content of pyrimidine stops use:
        >>> stats_processor.filter_by_pyrimidine_stops(gene_kmers:list[str])
        
        To filter by the guanine repetitions use:
        >>> stats_processor.filter_by_guanine_repetitions(gene_kmers:list[str])
        
        To filter by the adeninde repetitions use:
        >>> stats_processor.filter_by_adenine_repetitions(gene_kmers:list[str])
        
        To filter by the pyrimidine start use:
        >>> stats_processor.filter_by_pyrimidine_start(gene_kmers:list[str])
        
        """
        gene_sequence:str = self.get_gene_sequence()
        gene_length:int = self.get_gene_length()
        kmer_length:int = self.get_kmer_length()
        stats_processor:OligoStats = OligoStats()
        
        gene_kmers:list[str] = [self.find_complementary(gene_sequence[i:i + kmer_length]) for i in range(gene_length - (kmer_length + 1))]
        
        filtered_gene_kmers_by_G_Content:list[str]              = stats_processor.filter_by_G_content(gene_kmers)
        filtered_gene_kmers_by_pyrimidine_stops:list[str]       = stats_processor.filter_by_pyrimidine_stops(filtered_gene_kmers_by_G_Content)
        filtered_gene_kmers_by_guanine_repetitions:list[str]    = stats_processor.filter_by_guanine_repetitions(filtered_gene_kmers_by_pyrimidine_stops)
        filtered_gene_kmers_by_adenine_repetitions:list[str]    = stats_processor.filter_by_adenine_repetitions(filtered_gene_kmers_by_guanine_repetitions)
        filtered_gene_kmers_by_pyrimidine_start:list[str]       = stats_processor.filter_by_pyrimidine_start(filtered_gene_kmers_by_adenine_repetitions)
        
        self.set_gene_kmers(filtered_gene_kmers_by_pyrimidine_start)
        
        if kmer_length <= 20:
            max_percentage = 55.0
            min_percentage = 45.0
            
        elif kmer_length > 20 and kmer_length < 30:
            max_percentage = 50.0
            min_percentage = 40.0     
            
        elif kmer_length >= 30:
            max_percentage = 45.0
            min_percentage = 35.0
            
        print("\n")
        print("="*100)
        print(filtered_gene_kmers_by_pyrimidine_start)
        print("\n")
        print(f'Obtained {len(filtered_gene_kmers_by_pyrimidine_start)} kmers of length {kmer_length} from {len(gene_kmers)} kmers')
        print(f'Calculated {len(filtered_gene_kmers_by_pyrimidine_start)} kmers of length {kmer_length} each with G content of {min_percentage} - {max_percentage}%.' )
        print("="*100)
        print("\n")
        
    def find_complementary(self, original_sequence:str, reverse_complement:bool=True) -> str:
        """This method finds the reverse complement of the original sequence.

        Args:
            original_sequence (str): Any DNA sequence in 5' to 3' sense.

        Returns:
            str: Reverse complement of original sequence in 5' to 3' sense.
        """
        complementary_rule:dict[str, str] = self.get_complementary_rule()
        complementary_sequence:str = ''
        
        for nucleotide in original_sequence:
            complementary_sequence += complementary_rule.get(nucleotide, 'X')
        
        if reverse_complement == True:
            complementary_sequence = complementary_sequence[::-1]
            
        return complementary_sequence
        
if __name__ == '__main__':
    gene_model:GeneModel = GeneModel()
    gene_model.set_gene_sequence('AGGAGGGTGGACGGCGTATGGGAGGAGGGTACGGCGTATGGTGGACGGCGTATGGGAGGAGGGTGGACGGCGTATGGACGGCGTATG')
    gene_model.set_kmer_length(30)
    gene_model.calculate_gene_kmers()
    print(gene_model.get_gene_kmers())