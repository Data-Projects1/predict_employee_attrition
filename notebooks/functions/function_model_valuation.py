# Bibliotecas
import pandas as pd
from sklearn.metrics            import roc_auc_score, accuracy_score, f1_score, precision_score, recall_score, roc_auc_score

# Função métricas de avaliação de modelos
def ml_metrics(model_name, y_true, y_prob, threshold =0.5):
    y_pred = [ 1 if x > threshold else 0 for x in y_prob ]
    acc = accuracy_score( y_true, y_pred )
    f1 = f1_score( y_true, y_pred, zero_division=0 )
    prec = precision_score( y_true, y_pred, zero_division=0 )
    rec = recall_score(y_true, y_pred, zero_division=0)
    auc = roc_auc_score(y_true, y_pred)
    roc_auc = roc_auc_score(y_true, y_prob),

    return pd.DataFrame({
        'Model': model_name,
        'Accuracy': acc,
        'F1 Score': f1,
        'precision': prec,
        'Recall': rec,
        'AUC': auc,
        'ROC AUC': roc_auc,
    }, index=[0])