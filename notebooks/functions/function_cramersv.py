# Bibliotecas
from pandas                     import crosstab
from numpy                      import sqrt
from sklearn.metrics            import roc_auc_score, roc_curve, accuracy_score, f1_score, precision_score, recall_score, roc_auc_score
from scipy.stats                import chi2_contingency

# Cramér's V
def cramers_v(x, y):
    confusion_matrix = crosstab(x, y)
    chi2 = chi2_contingency(confusion_matrix)[0]
    n = confusion_matrix.sum().sum()
    phi2 = chi2 / n
    r, k = confusion_matrix.shape
    phi2corr = max(0, phi2 - ((k-1)*(r-1))/(n-1))
    rcorr = r - ((r-1)**2)/(n-1)
    kcorr = k - ((k-1)**2)/(n-1)
    return sqrt(phi2corr / min((kcorr-1), (rcorr-1)))
