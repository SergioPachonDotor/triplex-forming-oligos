# Context window = 11 bp. It is because the number of nucleotides
# in the DNA turn is 10.5 bp (https://en.wikipedia.org/wiki/Nucleic_acid_double_helix)
# and can be rounded up to the nearest number that is 11 bp.

class PredictorTFO:
    def __init__(self) -> None:
        self.sequence:str
        self.complementary_sequence:str
        self.oligo:str
        self.oligo_length:int
        self.oligo_position:int
        self.nucleotide_type:dict[str, str] = {'C':'Y', 'T':'Y', 'A':'R', 'G':'R'}
        self.basepair_type:dict[str, str] = {'T-A*T': 'Hoogsteen', 'C-G*C+': 'Hoogsteen', 'C-G*A+': 'Hoogsteen', 'A-A*T ': 'Reverse HG', 'G-G*C ': 'Reverse HG', 'T-A*T ': 'Reverse HG', 'C-A*T': 'Reverse HG', 'A-G*C': 'Reverse HG', 'T-C*G': 'Reverse HG', 'G*T-A': '', 'T*A-T': 'Hoogsteen', 'C+*G-C': 'Hoogsteen', 'A*G-C': '', 'C*T-A': '', 'C-G*G': 'Reverse HG', 'T-A*A': 'Reverse HG', 'C-G*G ': 'Reverse HG', 'T-A*A ': 'Reverse HG', 'C*G.C': 'Hoogsteen', 'T*C.G': '', 'A-T*T': '', 'G-C*C': '', 'C-G*T': '', 'T-A*G': '', 'T*C-G': '', 'C*C-G': ''}
    
    def get_sequence(self) -> str:
        return self.sequence

    def set_sequence(self, sequence: str) -> None:
        self.sequence = sequence

    def get_complementary_sequence(self) -> str:
        return self.complementary_sequence

    def set_complementary_sequence(self, complementary_sequence: str) -> None:
        self.complementary_sequence = complementary_sequence

    def set_oligo(self, oligo:str, oligo_position:int) -> None:
        self.oligo = oligo
        self.oligo_length = len(oligo)
        self.oligo_position = oligo_position
        
    def get_oligo(self) -> str:
        return self.oligo

    def get_oligo_length(self) -> int:
        return self.oligo_length

    def set_oligo_length(self, oligo_length:int) -> None:
        self.oligo_length = oligo_length

    def get_oligo_position(self) -> int:
        return self.oligo_position
    
    def get_nucleotide_type(self) -> dict[str, str]:
        return self.nucleotide_type
    
    def classify_nucleotide(self, nucleotide:str) -> str:
        """
        Y is a Pyrimidine nucleotide [Cytosine, Timine]
        R is a Purine nucleotide [Adenine, Guanine]
        
        Purines have two rings while pyrimidines have one ring.
        """
        nucleotide_type:dict[str, str] = self.get_nucleotide_type()
        return nucleotide_type[nucleotide]
    
    def type_of_bond(self, nucleotide_5_3, nucleotide_3_5, oligo_nucleotide):
        nucleotide_5_3_type, nucleotide_3_5_type, oligo_nucleotide_type = self.classify_nucleotide(nucleotide_5_3), self.classify_nucleotide(nucleotide_3_5), self.classify_nucleotide(oligo_nucleotide)
        possible_combinations = [nucleotide_5_3_type, nucleotide_3_5_type, oligo_nucleotide_type]
        bond_types:dict[str, str] = {}
        return '|'
    
    def calculate_kind_of_bond(self) -> None:
        sequence:str = self.get_sequence()
        complementary_sequence:str = self.get_complementary_sequence()
        oligo:str = self.get_oligo()
        oligo_length:str = self.get_oligo_length()
        oligo_position:str = self.get_oligo_position()
        
        sequence = sequence[oligo_position : oligo_position + oligo_length]
        complementary_sequence = complementary_sequence[oligo_position : oligo_position + oligo_length]
        
        # a = '5 - 3  ' + ' '.join([self.classify_nucleotide(sequence[i]) for i, nucleotide in enumerate(sequence)])
        # c = '3 - 5  ' + ' '.join([self.classify_nucleotide(complementary_sequence[i]) for i, nucleotide in enumerate(complementary_sequence)])
        # b = '       ' + ' '.join(['|' for i, nucleotide in enumerate(sequence)])
        # d = 'Oligo  ' + ' '.join([self.classify_nucleotide(oligo[i]) for i, nucleotide in enumerate(complementary_sequence)])
        # e = '       ' + ' '.join(['*' for i, nucleotide in enumerate(sequence)])

        a = '5 - 3  ' + ' '.join([sequence[i] for i, nucleotide in enumerate(sequence)])
        c = '3 - 5  ' + ' '.join([complementary_sequence[i] for i, nucleotide in enumerate(complementary_sequence)])
        b = '       ' + ' '.join(['|' for i, nucleotide in enumerate(sequence)])
        d = 'Oligo  ' + ' '.join([oligo[i] for i, nucleotide in enumerate(complementary_sequence)])
        e = '       ' + ' '.join(['*' for i, nucleotide in enumerate(sequence)])
        print('\n')
        print(d)
        print(e)
        print(a)
        print(b) 
        print(c)
        print('\n')
        
    def calculate_G_content(self, sequence:str) -> float:
        return (sequence.count("G")/len(sequence))*100

if __name__ == '__main__':
    from FastaProcessor import FastaProcessor
    from GeneModel import GeneModel
    
    data_processor:FastaProcessor = FastaProcessor()
    data_processor.process_gene('./data/MYC_proto-oncogene.fasta', 18)
    processed_gene:GeneModel = data_processor.get_loaded_data()
    predictor:PredictorTFO = PredictorTFO()
    predictor.set_sequence(processed_gene.get_gene_sequence())
    predictor.set_complementary_sequence(processed_gene.get_complementary_sequence())
    predictor.set_oligo(processed_gene.get_gene_kmers()[0], 0)
    predictor.calculate_kind_of_bond()
    