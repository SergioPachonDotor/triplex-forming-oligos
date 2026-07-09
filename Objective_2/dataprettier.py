from tools.filemanager import FileManager
from pandas import DataFrame
import pandas as pd

class DataPrettier(FileManager):
    def __init__(self) -> None:
        super().__init__()
        self.database:DataFrame
        self.formatted_sequences:list[str]
        
    def update_sequences(self, sequences:list[str]) -> None:
        self.formatted_sequences = sequences
    
    def get_sequences(self) -> list[str]:
        return self.formatted_sequences
    
    def sequence_format(self, upper_sequence:str, middle_sequence:str, buttom_sequence:str) -> str:
        watson_crick_bond:str = "|"
        hoogsteen_bond:str = "."
        
        upper_sequence_fixed:str  = upper_sequence.replace("Τ", "T").replace("Α", "A")
        middle_sequence_fixed:str = middle_sequence.replace("Τ", "T").replace("Α", "A")
        buttom_sequence_fixed:str = buttom_sequence.replace("Τ", "T").replace("Α", "A")
        
        upper_sequence_length:int = len(upper_sequence_fixed)
        buttom_sequence_length:int = len(buttom_sequence_fixed)
        return f"\n{upper_sequence_fixed}\n{watson_crick_bond*upper_sequence_length}\n{middle_sequence_fixed}\n{hoogsteen_bond*buttom_sequence_length}\n{buttom_sequence_fixed}\n"
    
    def sequences_formatter(self, path:str, sheet_name:str="Dataframe1") -> None:
        self.define_path(path)
        database:DataFrame = self.get_database(sheet_name)
        formatted_sequences:list[str] = [self.sequence_format(database['TTS_3_5'][i], database['TTS_5_3'][i], database['TFO_5_3'][i]) for i in range(len(database['TTS_5_3']))]
        self.update_sequences(formatted_sequences)
        
    def save_sequences(self, output_file) -> None:
        sequences:list[str] = self.get_sequences()
        with open(output_file, 'w') as f:
            f.writelines(sequences)
            f.close()
        
if __name__ == "__main__":
    dataprettier:DataPrettier = DataPrettier()
    dataprettier.sequences_formatter("./data/GuiaDB.xlsx", "Dataframe1")
    dataprettier.save_sequences("./data/pretty_sequences.txt")