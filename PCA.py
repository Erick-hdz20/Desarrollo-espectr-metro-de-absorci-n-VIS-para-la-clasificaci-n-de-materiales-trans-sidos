import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Cargar archivo
df = pd.read_excel("espectros_transpuestos.xlsx", header=None)

# 2. Extraer ID y datos numéricos
ids = df.iloc[:, 0]
X = df.iloc[:, 1:].values

# 3. Funciones para extraer clase y metodo desde ID
def obtener_muestra(id_str):
    if id_str.startswith("C"):
        return "Clorofila"
    elif id_str.startswith("S"):
        return "Café"
    elif id_str.startswith("V"):
        return "Vidrios"
    else:
        return "Desconocido"

def obtener_metodo(id_str):
    if id_str.endswith("N" + id_str[-1]):  # e.g., CN1, SN2, VN3
        return "Sin filtrar"
'''
    elif "W" in id_str:
        return "Wavelets"
    elif "SG" in id_str in id_str:  # para SSG, CSG, VSH
        return "Savitzky-Golay"
    else:
        return "Desconocido"
'''

# 4. Obtener etiquetas
muestras = ids.apply(obtener_muestra)
metodos = ids.apply(obtener_metodo)

# 5. Normalizar datos
X_norm = StandardScaler().fit_transform(X)

# 6. PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_norm)

# 7. DataFrame de resultados
df_pca = pd.DataFrame({
    'ID': ids,
    'Muestra': muestras,
    'Metodo': metodos,
    'PC1': X_pca[:, 0],
    'PC2': X_pca[:, 1]
})

# 8. Gráfica
plt.figure(figsize=(10, 7))
sns.scatterplot(data=df_pca, x='PC1', y='PC2', hue='Muestra', style='Metodo', s=100)
plt.title("PCA de espectros")
plt.xlabel(f"PC1 ({pca.explained_variance_ratio_[0]*100:.1f}% var. explicada)")
plt.ylabel(f"PC2 ({pca.explained_variance_ratio_[1]*100:.1f}% var. explicada)")
plt.grid(True)
plt.tight_layout()
plt.show()

# 9. Guardar resultados
df_pca.to_excel("resultados_PCA_muestras.xlsx", index=False)
