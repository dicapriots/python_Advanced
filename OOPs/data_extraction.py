import pandas as pd
class ExtractData:

    def __init__(self,path:str):
        self.path = path


    def extract_txt(self,separator:str):
        df = pd.read_csv(self.path,sep=separator)
        print(df.head())

    def extract_json(self):
            df = pd.read_json(self.path)
            print(df.head())


    def extract_parquet(self):
            df = pd.read_parquet(self.path)
            print(df.head())



df = ExtractData(r"C:\Users\user\python_Advanced\OOPs\files\orders.parquet")
df.extract_parquet()