class OligoStats:
    """
    OligoStats helps to the processing of DNA sequences by implementing filters that comply
    with the canonical rules for TFO design. 
    
    The use of this class is explained as follows: 
        
        >>> my_oligo_stats_object:OligoStats = OligoStats()
        
    The OligoStats object has the following attributes:
        >>> self.__codification_sequence:dict[str, int]
        >>> self.__pyrimidine_encode:dict[str, str]
        >>> self.__guanine_encode:dict[str, str]
        >>> self.__adenine_encode:dict[str, str]
        
    The OligoStats object has the method filter_by_G_content() which choose the oligonucleotides
    whith guanine content from 40 to 90 percent:
        
        >>> my_oligo_stats_object.filter_by_G_content(gene_kmers:list[str], kmer_length:int)
        
    The OligoStats object has the method filter_by_pyrimidine_stops which choose the oligonucleotides 
    with pyrimidine stops presently in the oligonucleotides:
        
        >>> my_oligo_stats_object.filter_by_pyrimidine_stops(gene_kmers:list[str)
        
    The OligoStats object has the method filter_by_guanine_repetitions which choose the 
    oligonucleotides with guanine repetitions:
        
        >>> my_oligo_stats_object.filter_by_guanine_repetitions(gene_kmers:list[str])
        
    The OligoStats object has the method filter_by_adenine_repetitions() which choose the oligonucleotides 
    with adenine repetitions:
        
        >>> my_oligo_stats_object.filter_by_adenine_repetitions(gene_kmers:list[str]) 
        
    The OligoStats object has the method filter_by_pyrimidine_start() which choose the oligonucleotides 
    with a pyrimidine (T, C) in position 0:
        
        >>> my_oligo_stats_object.filter_by_pyrimidine_start(gene_kmers:list[str])
        
    The OligoStats object has the method binary_encode() which binary encodes the oligonucleotide
    to make the comparison for each filter:
        
        >>> my_oligo_stats_object.binary_encode(dna_string:str, code_dictionary:dict[str, str])
        
    The OligoStats object has the method compare_binary() which compares repetitions of 1 and calculates
    scores for each filter type:
        
        >>> my_oligo_stats_object.compare_binary(coded_string:str)
        
    The OligoStats object has the method decide_binary() which based on a threshold score decides if an oligo
    is selected or not. This descition is based on a single score and strictly selects the scores that are 
    equals to 0, wich means that the oligo complies with the canonical rules:
            
        >>> my_oligo_stats_object.decide_binary(scores_array:list[int], score_threshold:int)
        
    The OligoStats object has the method decide_binary_by_length() which based on a threshold and a fixed length 
    of scores matches (It can be understood as the count of unsatisfied or satisfied conditions that each
    oligo complies) to decide if the oligo is selected or not. This method is a variation of the decide_binary() method.
        
        >>> my_oligo_stats_object.decide_binary_by_length(scores_array:list[int], score_threshold:int)
        
    The OligoStats object has the method count_values() which counts the number of times a nucleotide appears
    for each nucleotide position in the whole simulation. The normalize parameter is used to determine if the
    matrix needs to be normalized, for which the matrix of counts if turned into a matrix of frequencies:
        
        >>> my_oligo_stats_object.count_values(matrix:list[list[int]], normalize:bool=True)
        
    The OligoStats object has the method create_matrix_from_sequences() which creates a matrix from the simulated sequences.
    This matrix has dimensions nxm where n is the number of sequences and m the oligo length (which is the same kmer_value):
        
        >>> my_oligo_stats_object.create_matrix_from_sequences(designed_oligos:list[str])
        
    """
    
    def __init__(self) -> None:
        self.__codification_sequence:dict[str, int] = {"A":0, "G":1, "T":2, "C":3}
        self.__pyrimidine_encode:dict[str, str] = {'A': '0', 'G': '0', 'T':'1', 'C':'1'}
        self.__guanine_encode:dict[str, str] = {'A': '0', 'C':'0', 'T': '0', 'G': '1'}
        self.__adenine_encode:dict[str, str] = {'A': '1', 'C':'0', 'T': '0', 'G': '0'}

        
    def set_codification_sequence(self, codification_sequence: dict[str, int]) -> None:
        """
        Sets the codification sequence. Modifies self.__codification_sequence attribute.
        
        Args:
            codification_sequence: dict[str, int]
            
        Returns:
            None
        """
        self.__codification_sequence = codification_sequence

    def get_codification_sequence(self) -> dict[str, int]:
        """
        Gets the codification sequence. Returns self.__codification_sequence attribute.
        
        Args:
            None
            
        Returns:
            dict[str, int]
        """
        return self.__codification_sequence

    def set_pyrimidine_encode(self, pyrimidine_encode: dict[str, str]) -> None:
        """
        Sets the pyrimidine encode. Modifies self.__pyrimidine_encode attribute.
        
        Args:
            pyrimidine_encode: dict[str, str]
            
        Returns:
            None
        """
        self.__pyrimidine_encode = pyrimidine_encode

    def get_pyrimidine_encode(self) -> dict[str, str]:
        """
        Gets the pyrimidine encode. Returns self.__pyrimidine_encode attribute.
        
        Args:
            None
            
        Returns:
            dict[str, str]
        """
        return self.__pyrimidine_encode

    def set_guanine_encode(self, guanine_encode: dict[str, str]) -> None:
        """
        Sets the guanine encode. Modifies self.__guanine_encode attribute.
        
        Args:
            guanine_encode: dict[str, str]
            
        Returns:
            None
        """
        self.__guanine_encode = guanine_encode

    def get_guanine_encode(self) -> dict[str, str]:
        """
        Gets the guanine encode. Returns self.__guanine_encode attribute.
        
        Args:
            None
            
        Returns:
            dict[str, str]
        """
        return self.__guanine_encode

    def set_adenine_encode(self, adenine_encode: dict[str, str]) -> None:
        """
        Sets the adenine encode. Modifies self.__adenine_encode attribute.
        
        Args:
            adenine_encode: dict[str, str]
            
        Returns:
            None
        """
        self.__adenine_encode = adenine_encode

    def get_adenine_encode(self) -> dict[str, str]:
        """
        Gets the adenine encode. Returns self.__adenine_encode attribute.
        
        Args:
            None
            
        Returns:
            dict[str, str]
        """
        return self.__adenine_encode
        
    def filter_by_G_content(self, gene_kmers:list[str]) -> list[str]:
        """
            filter_by_G_content() chooses the oligonucleotides whith guanine content from 40 to 90 percent.
            Returns a list of oligonucleotides that complies the filter criteria.
            
            Aargs:
                >>> gene_kmers (list[str]): array of DNA (oligos, kmers) sequences in string format. 
                >>> kmer_length (int): lenght of designed kmers.
                
            Returns
                >>> list[str]: array of DNA (oligos, kmers) sequences in string format that complies the filter criteria.
        """
        filtered_kmers:list[str] = []
        max_percentage:int = 0
        min_percentage:int = 0
        
        for kmer_sequence in gene_kmers:
            kmer_score:float = (kmer_sequence.count("G")/len(kmer_sequence))*100
            
            if len(kmer_sequence) <= 20:
                max_percentage = 55.0
                min_percentage = 45.0
                
            elif len(kmer_sequence) > 20 and len(kmer_sequence) < 30:
                max_percentage = 50.0
                min_percentage = 40.0        
                
            elif len(kmer_sequence) >= 30:
                max_percentage = 45.0
                min_percentage = 35.0

            if min_percentage < kmer_score and kmer_score < max_percentage:
                filtered_kmers.append(kmer_sequence)

        return filtered_kmers
    
    def filter_by_pyrimidine_stops(self, gene_kmers:list[str]) -> list[str]:
        """
        filter_by_pyrimidine_stops() chooses the oligonucleotides with pyrimidine stops presently in the oligonucleotides.
        Returns a list of filtered oligos.

        Args:
            >>> gene_kmers (list[str]): array of DNA (oligos, kmers) sequences in string format. 

        Returns:
            >>> list[str]: array of DNA (oligos, kmers) sequences in string format that complies the filter criteria.
        """
        pyrimidine_encode:dict[str, str] = self.get_pyrimidine_encode()
        decided_kmers_bool:list[bool] = []
        score_threshold:int = 0
        for kmer_sequence in gene_kmers:
            scores_array:list[int] = self.compare_binary(self.binary_encode(kmer_sequence, pyrimidine_encode))
            decided_kmers_bool.append(self.decide_binary(scores_array, score_threshold))
        decided_kmers:list[str] = [gene_kmers[i] for i in range(len(gene_kmers)) if decided_kmers_bool[i] == True]
        return decided_kmers
    
    def filter_by_guanine_repetitions(self, gene_kmers:list[str]) -> list[str]:
        """
            filter_by_guanine_repetitions() chooses the oligonucleotides with guanine repetitions.
            Returns a list of filtered oligos.

        Args:
            >>> gene_kmers (list[str]): array of DNA (oligos, kmers) sequences in string format.

        Returns:
            >>> list[str]: array of DNA (oligos, kmers) sequences in string format that complies the filter criteria.
        """
        guanine_encode:dict[str, str] = self.get_guanine_encode()
        decided_kmers_bool:list[bool] = []
        score_threshold:int = 3
        for kmer_sequence in gene_kmers:
            scores_array:list[int] = self.compare_binary(self.binary_encode(kmer_sequence, guanine_encode))
            decided_kmers_bool.append(self.decide_binary_by_length(scores_array, score_threshold))
        decided_kmers:list[str] = [gene_kmers[i] for i in range(len(gene_kmers)) if decided_kmers_bool[i] == True]
        return decided_kmers
        
    def filter_by_adenine_repetitions(self, gene_kmers:list[str]) -> list[str]:
        """_summary_

        Args:
            >>> gene_kmers (list[str]): array of DNA (oligos, kmers) sequences in string format.

        Returns:
            >>> list[str]: array of DNA (oligos, kmers) sequences in string format that complies the filter criteria.
        """
        adenine_encode:dict[str, str] = self.get_adenine_encode()
        decided_kmers_bool:list[bool] = []
        score_threshold:int = 6
        for kmer_sequence in gene_kmers:
            scores_array:list[int] = self.compare_binary(self.binary_encode(kmer_sequence, adenine_encode))
            decided_kmers_bool.append(self.decide_binary(scores_array, score_threshold))
        decided_kmers:list[str] = [gene_kmers[i] for i in range(len(gene_kmers)) if decided_kmers_bool[i] == True]
        return decided_kmers
    
    def filter_by_pyrimidine_start(self, gene_kmers:list[str]) -> list[str]:
        # """Filters by T, C in position 0"""
        """_summary_

        Args:
            >>> gene_kmers (list[str]): array of DNA (oligos, kmers) sequences in string format.

        Returns:
            >>> list[str]: array of DNA (oligos, kmers) sequences in string format that complies the filter criteria.
        """
        decided_kmers:list[str] = []
        for kmer_sequence in gene_kmers:
            if kmer_sequence.startswith('T') or kmer_sequence.startswith('C'):
                decided_kmers.append(kmer_sequence)
        return decided_kmers
    
    def binary_encode(self, dna_string:str, code_dictionary:dict[str, str]) -> str:
        """_summary_

        Args:
            >>> dna_string (str): _description_
            >>> code_dictionary (dict[str, str]): _description_

        Returns:
            >>> str: _description_
        """
        output_string:str = ""
        for nucleotide in dna_string:
            output_string += code_dictionary[nucleotide]
        return output_string

    def compare_binary(self,coded_string:str) -> list[int]:
        """_summary_

        Args:
            >>> coded_string (str): _description_

        Returns:
            >>> list[int]: _description_
        """
        scores_array:list[int] = []
        score:int = 0
        for i in range(len(coded_string)):
            if coded_string[i:i + 2] == '11':
                score += 1

            elif coded_string[i:i + 2] != '11':
                scores_array.append(score)
                score = 0

        scores_array = [score for score in scores_array if score != 0]
        return scores_array

    def decide_binary(self,scores_array:list[int], score_threshold:int) -> bool:
        """_summary_

        Args:
            >>> scores_array (list[int]): _description_
            >>> score_threshold (int): _description_

        Returns:
            >>> bool: _description_
        """
        super_score:int = 0
        for score in scores_array:
            if score > score_threshold:
                super_score += 1
            elif score <= score_threshold:
                continue
            
        if super_score != 0:
            return False
        
        elif super_score == 0:
            return True
        
    def decide_binary_by_length(self,scores_array:list[int], score_threshold:int) -> bool:
        """_summary_

        Args:
            >>> scores_array (list[int]): _description_
            >>> score_threshold (int): _description_

        Returns:
            >>> bool: _description_
        """
        super_score:int = 0
        
        if len(scores_array) > 3:
            return False
        
        elif len(scores_array) <= 3:
            for score in scores_array:
                if score > score_threshold:
                    super_score += 1
                elif score <= score_threshold:
                    continue
                
            if super_score != 0:
                return False
            
            elif super_score == 0:
                return True
    
    def count_values(self, matrix:list[list[int]], normalize:bool=True) -> dict[int, list]:
        """_summary_

        Args:
            >>> matrix (list[list[int]]): _description_
            >>> normalize (bool, optional): _description_. Defaults to True.

        Returns:
            >>> dict[int, list]: _description_
        """
        total_counts = {0:[0], 1:[0], 2:[0], 3:[0]}
        
        for col in range(len(matrix[0])):
            for row in range(len(matrix)):
                total_counts[matrix[row][col]][-1] += 1

            if col < len(matrix[0])-1:
                for i in range(4):
                    total_counts[i].append(0)
                    
        if normalize == True:
            for k, counts_array in total_counts.items():
                total_counts[k] = [v/len(matrix) for v in counts_array]
                
        return total_counts
    
    def create_matrix_from_sequences(self, designed_oligos:list[str]) -> dict[str, list[int]]:
        """_summary_

        Args:
            >>> designed_oligos (list[str]): _description_

        Returns:
            >>> dict[str, list[int]]: _description_
        """
        codification_sequence:dict[str, int] = self.get_codification_sequence()
        matrix = [[codification_sequence[nt] for nt in sequence] for  sequence in designed_oligos]
        reversed_cod_seq:dict[int, str] = {v:k for k, v in codification_sequence.items()}
        matrix_values:dict[int, list] = self.count_values(matrix)
        counts_raw:dict[str, list[int]] = {reversed_cod_seq[k] : v for k,v in matrix_values.items()}
        return counts_raw 

        
