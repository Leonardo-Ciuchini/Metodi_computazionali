import serie
import time
from numba import jit
# Puoi chiedere n all'utente oppure fissarlo a mano per il test
n = int(input("Inserisci il numero intero n: "))

@jit(nopython=True)
def armonica_jit(n):
    somma = 0.0
    for i in range(1, n + 1):
        somma += 1.0 / i
    return somma

risultato = serie.armonica(n)



t0 = time.perf_counter()
res_c = serie.armonica(n)
t1 = time.perf_counter()
res_jit = armonica_jit(n)
t2 = time.perf_counter()

print(f"C (ctypes): {res_c}  in {t1 - t0:.6f} s")
print(f"Numba JIT:  {res_jit}  in {t2 - t1:.6f} s")

