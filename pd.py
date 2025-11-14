import pandas as pd
di={"name":["Alok","BILLU","sinju"],
    "Roll_no":[1,2,3],
    "Branch":["IT","management","Hr"]}
s1=pd.DataFrame(di,[1,2,3])
s1.to_csv("mydata.csv")
print(s1)
