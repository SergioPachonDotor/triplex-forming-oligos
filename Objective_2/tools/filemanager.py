import pandas as pd
from pandas import DataFrame
from pandas.core.indexes.base import Index

class FileManager:
    def __init__(self) -> None:
        self.path:str
        self.extracted_data:DataFrame
        self.columns:Index
    
    def define_path(self, path:str) -> None:
        self.path = path
        
    def define_extracted_data(self, data:DataFrame) -> None:
        self.extracted_data = data
        self.columns = data.columns

    def get_database(self, sheet_name:str="Dataframe1") -> DataFrame:
        file_path:str = self.path
        df:DataFrame = pd.read_excel(file_path, engine="openpyxl", sheet_name=sheet_name)
        self.define_extracted_data(df)
        return df

    def extract_from_database_to_list(self, column:str) -> list[str]:
        if column in self.columns:
            return self.extracted_data[column].to_list()
        
        else:
            print(f"\n{column} is not in the database column list")
            print(f"Available columns are: \n{''.join([f'{i}: {v}, ' for i, v in enumerate(list(self.columns))])}\n")
            return None
            
    def extract_from_transposed(self) -> list[list[str]]:
        transposed_data:DataFrame = self.extracted_data.T
        data_range:int = transposed_data.shape[1]
        return [transposed_data[i].to_list() for i in range(data_range)]
    
if __name__ == "__main__":
    
    parallel:FileManager = FileManager()
    parallel.define_path("./tools/data_test/GuiaDB.xlsx")
    parallel.get_database()
    print(parallel.extract_from_transposed())
    # df:DataFrame = parallel.get_database()
    
    # print([df.T[i].to_list() for i in range(0, 143, 1)])

    antiparallel:FileManager = FileManager()
    antiparallel.define_path("./tools/data_test/GuiaDB.xlsx")
    antiparallel.get_database(sheet_name="Dataframe2")
    print(antiparallel.extract_from_transposed())
    # df:DataFrame = antiparallel.get_database(sheet_name="Dataframe2")
    # print([df.T[i].to_list() for i in range(0, 35, 1)])