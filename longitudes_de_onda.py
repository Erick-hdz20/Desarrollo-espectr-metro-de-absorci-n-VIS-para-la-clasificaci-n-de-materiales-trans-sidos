import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Datos conocidos
pixels = np.array([4, 163, 848, 1057, 2666 , 3555, 3648])
wavelengths = np.array([455,467.5, 518.5, 532, 622.5 ,650,652])

# Array de pixeles del sensor CCD
total_pixels = 3648
pixel_array = np.arange(total_pixels)

# Interpolación lineal
wavelength_array = np.interp(pixel_array, pixels, wavelengths)

# Guardar en un archivo Excel
df = pd.DataFrame({'Pixel': pixel_array, 'Longitud de Onda (nm)': wavelength_array})
df.to_csv('Longitudes_de_Onda_CCD.csv', index=False)
print("Datos guardados en Longitudes_de_Onda_CCD")

# Graficar
plt.figure(figsize=(10, 6))
plt.plot(pixel_array, wavelength_array, label='Interpolación Lineal', color='blue')
plt.scatter(pixels, wavelengths, color='red', label='Datos Conocidos', zorder=5)
plt.xlabel('Pixel')
plt.ylabel('Longitud de Onda (nm)')
plt.title('Interpolación de Longitud de Onda para Sensor CCD')
plt.legend()
plt.grid(True)
plt.show()

# Opcional: Mostrar las longitudes de onda interpoladas
print("Longitudes de onda interpoladas para cada pixel:")
print(wavelength_array[:10])  # Muestra los primeros 10 valores como ejemplo
