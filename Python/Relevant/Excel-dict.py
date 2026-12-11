import pandas as pd

path_usernames = "C:\\Users\\Luka\\Desktop\\Programi\\VSCode_projects\\UE_configuration\\Usernames.xlsx"

xls = pd.read_excel(path_usernames)
data = xls.to_dict(orient='list') 
print(data)
