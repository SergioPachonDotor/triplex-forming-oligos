# Modify filters to evaluate the behavior of the trained model

class Metrics:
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
        
    def G_content(self, gene_kmers:list[str]) -> int:
        """
            filter_by_G_content() chooses the oligonucleotides whith guanine content from 40 to 90 percent.
            Returns a list of oligonucleotides that complies the filter criteria.
            
            Args:
                >>> gene_kmers (list[str]): array of DNA (oligos, kmers) sequences in string format. 
                >>> kmer_length (int): lenght of designed kmers.
                
            Returns
                >>> list[str]: array of DNA (oligos, kmers) sequences in string format that complies the filter criteria.
        """
        satisfy_condition:int = 0
        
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
                satisfy_condition += 1

        return satisfy_condition
    
    def pyrimidine_stops(self, gene_kmers:list[str]) -> int:
        """
        filter_by_pyrimidine_stops() chooses the oligonucleotides with pyrimidine stops presently in the oligonucleotides.
        Returns a list of filtered oligos.

        Args:
            >>> gene_kmers (list[str]): array of DNA (oligos, kmers) sequences in string format. 

        Returns:
            >>> list[str]: array of DNA (oligos, kmers) sequences in string format that complies the filter criteria.
        """
        
        satisfy_condition:int = 0
        
        pyrimidine_encode:dict[str, str] = self.get_pyrimidine_encode()
        decided_kmers_bool:list[bool] = []
        score_threshold:int = 0
        
        for kmer_sequence in gene_kmers:
            scores_array:list[int] = self.compare_binary(self.binary_encode(kmer_sequence, pyrimidine_encode))
            decided_kmers_bool.append(self.decide_binary(scores_array, score_threshold))
        
        for indx, kmer in enumerate(gene_kmers):
            if decided_kmers_bool[indx] == True:
                satisfy_condition += 1
                
        return satisfy_condition
    
    def guanine_repetitions(self, gene_kmers:list[str]) -> int:
        """
            filter_by_guanine_repetitions() chooses the oligonucleotides with guanine repetitions.
            Returns a list of filtered oligos.

        Args:
            >>> gene_kmers (list[str]): array of DNA (oligos, kmers) sequences in string format.

        Returns:
            >>> list[str]: array of DNA (oligos, kmers) sequences in string format that complies the filter criteria.
        """
        
        satisfy_condition:int = 0
        
        guanine_encode:dict[str, str] = self.get_guanine_encode()
        decided_kmers_bool:list[bool] = []
        score_threshold:int = 3
        for kmer_sequence in gene_kmers:
            scores_array:list[int] = self.compare_binary(self.binary_encode(kmer_sequence, guanine_encode))
            decided_kmers_bool.append(self.decide_binary_by_length(scores_array, score_threshold))    
        
        for indx, kmer in enumerate(gene_kmers):
            if decided_kmers_bool[indx] == True:
                satisfy_condition += 1
                
        return satisfy_condition
        
    def adenine_repetitions(self, gene_kmers:list[str]) -> int:
        """_summary_

        Args:
            >>> gene_kmers (list[str]): array of DNA (oligos, kmers) sequences in string format.

        Returns:
            >>> list[str]: array of DNA (oligos, kmers) sequences in string format that complies the filter criteria.
        """
        
        satisfy_condition:int = 0
        
        adenine_encode:dict[str, str] = self.get_adenine_encode()
        decided_kmers_bool:list[bool] = []
        score_threshold:int = 6
        
        for kmer_sequence in gene_kmers:
            scores_array:list[int] = self.compare_binary(self.binary_encode(kmer_sequence, adenine_encode))
            decided_kmers_bool.append(self.decide_binary(scores_array, score_threshold))
            
        for indx, kmer in enumerate(gene_kmers):
            if decided_kmers_bool[indx] == True:
                satisfy_condition += 1
                
        return satisfy_condition
    
    def pyrimidine_start(self, gene_kmers:list[str]) -> int:
        # """Filters by T, C in position 0"""
        """_summary_

        Args:
            >>> gene_kmers (list[str]): array of DNA (oligos, kmers) sequences in string format.

        Returns:
            >>> list[str]: array of DNA (oligos, kmers) sequences in string format that complies the filter criteria.
        """
        satisfy_condition:int = 0
        
        for kmer_sequence in gene_kmers:
            if kmer_sequence.startswith('T') or kmer_sequence.startswith('C'):
                satisfy_condition += 1
                
        return satisfy_condition
    
    def satisfy_all_conditions(self, tfos:list[str]) -> int:
        return int((self.G_content(tfos) + self.pyrimidine_stops(tfos) + self.guanine_repetitions(tfos) + self.adenine_repetitions(tfos) + self.pyrimidine_start(tfos)) / 5)
    
    def binary_encode(self, dna_string:str, code_dictionary:dict[str, str]) -> int:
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

    def calculate_and_save_metrics(self, designed_TFOs:list[str], TTS_sequences_array:list[str], data_path_output:list[str]) -> None:
        # satisfy condition, does not satisfy condition
        s_g_content:int = self.G_content(designed_TFOs)
        s_pyr_stops:int = self.pyrimidine_stops(designed_TFOs)
        s_guan_reps:int = self.guanine_repetitions(designed_TFOs)
        s_aden_reps:int = self.adenine_repetitions(designed_TFOs)
        s_pyr_start:int = self.pyrimidine_start(designed_TFOs)
        
        ns_g_content:int = int(len(designed_TFOs) - s_g_content)
        ns_pyr_stops:int = int(len(designed_TFOs) - s_pyr_stops)
        ns_guan_reps:int = int(len(designed_TFOs) - s_guan_reps)
        ns_aden_reps:int = int(len(designed_TFOs) - s_aden_reps)
        ns_pyr_start:int = int(len(designed_TFOs) - s_pyr_start)
        
        satisfy_all:int = int((s_g_content+s_pyr_stops+s_guan_reps+s_aden_reps+s_pyr_start) / 5)
        
        # corrected_TTS_sequences_array:list[str] = [TTS_sequences_array[indx].replace("Τ", "T").replace("Α", "A") for indx, seq in enumerate(TTS_sequences_array)]
        corrected_TTS_sequences_array:list[str] = [TTS_sequences_array[indx] for indx, seq in enumerate(TTS_sequences_array)]
        
        with open(f"{data_path_output}.csv", "w") as f:
            f.write("TTS_5_3, TFO_5_3, G_Content, Pyr_Stops, Guan_Reps, Aden_Reps, Pyr_Start, Satisfy_all\n")
            for tfo_indx, tfo in enumerate(designed_TFOs):
                f.write(f"{corrected_TTS_sequences_array[tfo_indx]}, {tfo}, {self.G_content([tfo])}, {self.pyrimidine_stops([tfo])}, {self.guanine_repetitions([tfo])}, {self.adenine_repetitions([tfo])}, {self.pyrimidine_start([tfo])}, {self.satisfy_all_conditions([tfo])}\n")
            f.close()
            
        with open(f"{data_path_output}_stats.csv", "w") as f:
            f.write("Criteria, Satisfy, Does Not Satisfy, total\n")
            f.write(f"G_Content,{s_g_content}, {ns_g_content}, {s_g_content + ns_g_content}\n")
            f.write(f"Pyr_Stops,{s_pyr_stops}, {ns_pyr_stops}, {s_pyr_stops + ns_pyr_stops}\n")
            f.write(f"Guan_Reps,{s_guan_reps}, {ns_guan_reps}, {s_guan_reps + ns_guan_reps}\n")
            f.write(f"Aden_Reps,{s_aden_reps}, {ns_aden_reps}, {s_aden_reps + ns_aden_reps}\n")
            f.write(f"Pyr_Start,{s_pyr_start}, {ns_pyr_start}, {s_pyr_start + ns_pyr_start}\n")
            f.close()
