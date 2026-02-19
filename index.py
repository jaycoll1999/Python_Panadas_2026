import pandas as pd

name={
    "student":["Rajesh","Brijesh","Vignesh","Akhilesh"]
}

name=pd.Series(["Rajesh","Brijesh","Vignesh","Akhilesh"])
print(name[3])
print(name[2])
print(name[1])
print(name[0])