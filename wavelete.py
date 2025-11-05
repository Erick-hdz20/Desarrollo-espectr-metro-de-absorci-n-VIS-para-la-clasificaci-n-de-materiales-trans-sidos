import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import pywt

WAVELET= 'db1'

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

file = "Clorofila/Espectro_Clorofila2.csv"

df = pd.read_csv(file)
columns = "valor3"

data = df[columns].values
data_denoised = denoise(time_serie=data)

#plt.plot(data)
plt.plot(data_denoised)
plt.show()

try:
    df = pd.DataFrame(data_denoised, columns=['Valor'])
    df.to_excel('Espectro_Clorofila3.xlsx', index=False)
    print("Datos guardados en archivo de excel")
except Exception as e:
    print("Error al guardar los datos:", e)

