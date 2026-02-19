import pandas as pd

file=pd.Series(['Reema','Seema','Jay','Jaycall'],index=['frist','second','Thrid','Fourth'])
print(file)
print(file['Thrid'])
print(file.dtype)
print(file.size)
print(file.ndim)