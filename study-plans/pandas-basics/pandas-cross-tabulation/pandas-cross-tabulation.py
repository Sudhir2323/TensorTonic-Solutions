import pandas as pd

def cross_tab(data: dict, row_col: str, col_col: str) -> dict:
    x=pd.DataFrame(data)
    return pd.crosstab(x[row_col],x[col_col]).to_dict()
