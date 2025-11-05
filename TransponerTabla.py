import pandas as pd

# 1. Cargar el archivo original (ajusta el nombre si es distinto)
archivo_original = "Base de datos Espectros/BaseDeDatosEspectros_Vis.xlsx"
df = pd.read_excel(archivo_original, header=None)

# 2. Transponer la tabla
df_transpuesta = df.T

# 3. Guardar en un nuevo archivo Excel
archivo_salida = "BaseDeDatosEspectros_Vis.xlsx"
df_transpuesta.to_excel(archivo_salida, index=False, header=False)

print(f"Tabla transpuesta guardada como '{archivo_salida}'")
