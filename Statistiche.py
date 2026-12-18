import numpy as np

voti=np.array([24,28,30,18])

def statistiche(array):
    media=np.mean(array)     #Function "mean" of NumPy to find the mean of an Array
    massimo=np.max(array)     #Function "max" of NumPy to find the max of an Array
    return (f"La tua media è {media} e il tuo voto massimo è {massimo}")


def voto_maggiore_di(array):
    mask=array>28        #inizialize variabile contains only True/False
    return array[mask]      #Return only grades in mask

print(voto_maggiore_di(voti))