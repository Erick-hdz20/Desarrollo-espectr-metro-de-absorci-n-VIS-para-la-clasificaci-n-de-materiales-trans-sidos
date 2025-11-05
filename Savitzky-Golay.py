import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter

# Cargar datos del CSV
df = pd.read_excel('Base de datos Espectros/Espectro_Clorofila.xlsx')  # Cambia 'datos.csv' por el nombre real
# Suponiendo que tienes columnas 'tiempo' y 'valor'
Longitud_onda = df['Longitud de Onda (nm)']
valor = df['valor']

# Aplicar filtro Savitzky-Golay
valor_suavizado = savgol_filter(valor, window_length=21, polyorder=3)


# Graficar
#plt.plot(Longitud_onda, valor, label='Original')
plt.plot(Longitud_onda, valor_suavizado, label='Suavizado', linewidth=2)
plt.legend()
plt.title('Filtrado Savitzky-Golay')
plt.xlabel('Longitud de onda (nm)')
plt.ylabel('Valor')
plt.grid()
plt.show()

try:
    df = pd.DataFrame({
        'LongitudDeOnda': Longitud_onda,
        'Valor': valor_suavizado
    })
    df.to_excel('Prueba_Clorofila_SavitzkyGolay.xlsx', index=False)
    print("Datos guardados")
except Exception as e:
    print("Error al guardar los datos:", e)

