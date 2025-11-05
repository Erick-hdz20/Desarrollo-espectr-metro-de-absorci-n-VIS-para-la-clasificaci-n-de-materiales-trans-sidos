import serial
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import pywt
from scipy.signal import savgol_filter

#variable para seleccionar tipo de filtro 1:Wavelet, 2:Savitzky-Goaly
Filtro = 1

#Tipo de wavelet a usar
WAVELET = 'db1'

#Archivo para la calibracion dependiendo del filtro se usa uno u otro
file ="Calibracion_Oscuridad.xlsx"


# Configura el puerto USB CDC
ser = serial.Serial('COM5', timeout=1)  # Cambia 'COM5' al puerto correcto

plt.ion()  # Modo interactivo para la gráfica

# Inicializa el arreglo con ceros para mantener siempre 3770 datos
NUM_SAMPLES = 3770
data_array = np.zeros(NUM_SAMPLES, dtype=np.float64)
data_array_Temporal = np.zeros(NUM_SAMPLES, dtype=np.float64)
# Variables de control de captura de espectros
NUM_ESPEC = 100
INTEG_TIME = 0.001

#Leer archivo de calibracion
df = pd.read_excel(file)
column1 = "Valor"
column2 = "LongitudDeOnda"

#Vector para eliminacion del ruido en la oscuridad
Calibracion_Oscuridad = df[column1].values

#Vector de longitudes de onda
Longitudes_Onda = df[column2].values

def read_and_plot():
    global data_array_Temporal #Se usa global para modificar la lista fuera de la función
    global data_array  # Se usa global para modificar la lista fuera de la función
    CONT_ESPEC = 0
    while True:
        if ser.in_waiting >= NUM_SAMPLES * 2:  # Asegura que haya suficientes datos antes de leer
            # Lee exactamente 3770 muestras (cada muestra son 2 bytes)
            raw_data = ser.read(NUM_SAMPLES * 2)

            # Convierte los datos crudos a enteros (asumiendo 16 bits por dato)
            int_data = 4095 - np.frombuffer(raw_data, dtype=np.uint16)

            # Suma los nuevos datos con los datos anteriores
            if Filtro == 1:
                data_array_Temporal += denoise(time_serie=int_data)
                data_array_Temporal += int_data
                data_array = data_array_Temporal[32:3680]

            if Filtro == 2:
                data_array_Temporal += savgol_filter(int_data, window_length=91, polyorder=3)
                data_array = data_array_Temporal[32:3680]


            # Ajusta el límite del eje Y al máximo valor actual de la gráfica
            y_max = np.max(data_array) * 1.1  # Agrega un 10% de margen visual
            y_max = max(y_max, 100)  # Evita que el límite sea demasiado pequeño

            # Limpia la gráfica y vuelve a graficar
            plt.clf()
            plt.plot(Longitudes_Onda,data_array)
            plt.ylim(0, y_max)  # Límite dinámico del eje Y
            plt.xlim(Longitudes_Onda[0], Longitudes_Onda[-1])
            plt.xlabel('Longitud de onda (nm)')
            plt.ylabel('Valor Acumulado')
            plt.title('Datos Acumulados por USB')
            plt.pause(INTEG_TIME)  # Breve pausa para actualizar la gráfica

            CONT_ESPEC += 1
            if CONT_ESPEC == NUM_ESPEC:
                data_array = data_array / NUM_ESPEC
                # Guardar datos en un archivo Excel
                data_to_save = data_array - Calibracion_Oscuridad
                try:
                    df = pd.DataFrame({
                        'LongitudDeOnda': Longitudes_Onda,
                        'Valor': data_to_save
                    })
                    df.to_excel('VN5.xlsx', index=False)
                    print("Datos guardados")
                except Exception as e:
                    print("Error al guardar los datos:", e)

                break


def denoise(time_serie, absolute=True):
    coeffs = pywt.wavedec(time_serie,WAVELET , level=8, mode="symmetric")
    sigma = np.median(np.abs(coeffs[8]))/0.6745
    for i in range(6,9):
        D = coeffs[i]
        n = len(D)
        tVisu = np.sqrt(2*np.log(n))*sigma
        coeffs[i] = pywt.threshold(D, tVisu, mode='hard')
        time_serie_rec = pywt.waverec(coeffs,WAVELET , mode="symmetric")
        if absolute:
            time_serie_rec = np.abs(time_serie_rec)
    return time_serie_rec


try:
    read_and_plot()
except KeyboardInterrupt:
    print("Proceso interrumpido por el usuario.")
finally:
    ser.close()
    plt.ioff()
    plt.show()