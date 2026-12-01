import pandas as pd

def groupby_basics(data: dict, group_col: str, value_col: str) -> dict:
    df=pd.DataFrame(data)
    x=df.groupby(group_col)[value_col].agg(['sum','mean','count'])
    return {str(i):{str(j):x[str(i)].loc[j] for j in x.index} for i in x.columns}
    
    