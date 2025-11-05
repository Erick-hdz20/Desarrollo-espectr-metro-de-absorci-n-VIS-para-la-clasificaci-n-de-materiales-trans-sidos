import numpy as np
import pandas as pd

# Cargar los datos desde un archivo CSV
file_path = "LectorEspectrometro3/CSG1.CSV"  # Cambia esta ruta a tu archivo CSV
df = pd.read_excel(file_path)

# Extraer los datos de la columna 'valor3'
data = np.array(df['Valor'])

# 1. Calcula la potencia de la señal (promedio cuadrático)
signal_power = np.mean(data**2)

# 2. Calcula el ruido (desviación estándar)
noise_power = np.std(data)

# 3. Calcula el SNR (relación señal-ruido)
snr = signal_power / noise_power

# 4. SNR en dB
snr_db = 10 * np.log10(snr)

print(f"SNR = {snr_db:.4f} dB")


