# Bibliotecas
import pandas as pd
from sklearn.preprocessing      import OneHotEncoder

# One Hot Encoding
# Variáveis categóricas para codificação
one_hot_cols = ['gender', 'marital_status', 'education_level', 'department', 'job_role',
       'work_mode', 'uses_ai_tools_at_work', 'attrition']

def aplicar_ohe(df):
    codificado = pd.DataFrame(OneHotEncoder(sparse_output=False, handle_unknown='ignore', drop='if_binary').transform(df[one_hot_cols]),
                              columns = OneHotEncoder(sparse_output=False, handle_unknown='ignore', drop='if_binary').get_feature_names_out(one_hot_cols),
                              index=df.index)
    return pd.concat([df.drop(columns = one_hot_cols), codificado], axis=1)
