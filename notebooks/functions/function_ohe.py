# Bibliotecas
import pandas as pd


# One Hot Encoding
def aplicar_ohe(df):
    codificado = pd.DataFrame(ohe.transform(df[one_hot_cols]),
                              columns = ohe.get_feature_names_out(one_hot_cols),
                              index=df.index)
    return pd.concat([df.drop(columns = one_hot_cols), codificado], axis=1)
