import pandas as pd

def multi_groupby(data: dict, group_cols: list, value_col: str, aggfunc: str) -> dict:
    df=pd.DataFrame(data)
    m=df.groupby(group_cols)[value_col].agg(aggfunc).reset_index()
    return {str(i):m[i].to_list() for i in m.columns}
 