# Bibliotecas
import pandas as pd
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# One Hot Encoding
one_hot_cols = ['work_mode']

def aplicar_ohe(df, ohe):
    codificado = pd.DataFrame(
        ohe.transform(df[one_hot_cols]),
        columns=ohe.get_feature_names_out(one_hot_cols),
        index=df.index
    )

    return pd.concat(
        [df.drop(columns=one_hot_cols), codificado],
        axis=1
    )

