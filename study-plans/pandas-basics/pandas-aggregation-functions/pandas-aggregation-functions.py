import pandas as pd

def multi_agg(data: dict, group_col: str, value_col: str, funcs: list) -> dict:
    df=pd.DataFrame(data)
    x=df.groupby(group_col)[value_col].agg(funcs)
    return x.to_dict()