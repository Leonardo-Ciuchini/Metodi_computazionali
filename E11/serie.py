import ctypes
import numpy as np

_libserie = np.ctypeslib.load_library('libserie', '.')

_libserie.armonica.argtypes = [ctypes.c_int]
_libserie.armonica.restype = ctypes.c_double

def armonica(n):
    return _libserie.armonica(int(n))

