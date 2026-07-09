from random import choices

class OligoSimulator:
    def __init__(self) -> None:
        self.__designed_oligos:list[str]
    
    def set_designed_oligos(self, designed_oligos:list[str]) -> None:
        self.__designed_oligos = designed_oligos
    
    def get_designed_oligos(self) -> list[str]:
        return self.__designed_oligos
    
    def design_parallel_oligo(self, oligo:str) -> str:
        designed_oligo:str = ''
        transition_matix:list[list[float]] = self.calculate_frequencies_per_position_in_parallel_oligo(oligo)
        for row, nucleotide in enumerate(oligo):
            designed_oligo += self.transition(transition_matix[row])
        return designed_oligo
    
    def transition(self, weights:list[float]) -> str:
        next_nucleotide:list[str] = choices(['A', 'C', 'T', 'G'], weights=weights)
        return next_nucleotide[0]
    
    def calculate_frequencies_per_position_in_parallel_oligo(self, oligo:str) -> list[list[float]]:
        
        """
        'A' = indx0
        'C' = indx1
        'T' = indx2
        'G' = indx3
        """
        
        final_array_of_counts:list[list[float]] = []
        
        for i, nucleotide in enumerate(oligo):
            counts_array:list[float] = []
            possible_nucleotides_count:dict[str, int] = {'A': 1, 'C': 1, 'T': 1, 'G': 1}
            
            if i == 0 and nucleotide == 'C':
                possible_nucleotides_count['A'] = 0
                possible_nucleotides_count['C'] = 1
                possible_nucleotides_count['T'] = 0
                possible_nucleotides_count['G'] = 0 
                
            elif i == 0 and nucleotide == 'T':
                possible_nucleotides_count['A'] = 0
                possible_nucleotides_count['C'] = 0
                possible_nucleotides_count['T'] = 1
                possible_nucleotides_count['G'] = 0
                
            if 'G' == nucleotide:
                possible_nucleotides_count['C'] += 1
                possible_nucleotides_count['G'] += 1

            elif 'A' == nucleotide:
                possible_nucleotides_count['T'] += 1
                
            if i >= len(oligo)//2:
                possible_nucleotides_count['G'] += 1

            if i == len(oligo) - 2:
                possible_nucleotides_count['G'] += 4
                
            if i == len(oligo) - 3:
                possible_nucleotides_count['A'] = 0
                possible_nucleotides_count['C'] = 1
                possible_nucleotides_count['T'] = 1
                possible_nucleotides_count['G'] = 0
                
                if nucleotide == 'G' or nucleotide == 'C':
                    possible_nucleotides_count['C'] = 1
                    possible_nucleotides_count['T'] = 0
                
                elif nucleotide == 'A' or nucleotide == 'T':
                    possible_nucleotides_count['C'] = 0
                    possible_nucleotides_count['T'] = 1
                    
            if i + 1 >= len(oligo):
                possible_nucleotides_count['A'] = 0
                possible_nucleotides_count['C'] = 0
                possible_nucleotides_count['T'] = 0
                possible_nucleotides_count['G'] = 1

            if i == 2:
                possible_nucleotides_count['A'] = 1
                possible_nucleotides_count['C'] = 0
                possible_nucleotides_count['T'] = 0
                possible_nucleotides_count['G'] = 0
            
            if (i < len(oligo)//2 and i > 4) or (i > len(oligo)//2 and i < len(oligo) - 4):
                possible_nucleotides_count['G'] += 2
                
            total_value:int = sum(list(possible_nucleotides_count.values()))
            
            for count in possible_nucleotides_count.values():
                counts_array.append(count / total_value)
                
            final_array_of_counts.append(counts_array)
        
        return final_array_of_counts
    
    def simulate_oligos(self, oligo:str, steps:int = 1000) -> None:
        designed_oligos:list[str] = []
        for step in range(steps):
            designed_oligos.append(self.design_parallel_oligo(oligo))
        self.set_designed_oligos(designed_oligos)

