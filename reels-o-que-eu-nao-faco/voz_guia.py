"""Voz-guia provisória (espeak-ng via ctypes). Serve só para dar o ritmo/duração
dos cortes. Substitua pela narração real da Faby (veja montar.py --audio)."""
import ctypes, wave, array
import espeakng_loader as E

_lib = ctypes.CDLL(E.get_library_path())
_buf = array.array("h")
CB = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.POINTER(ctypes.c_short), ctypes.c_int, ctypes.c_void_p)

def _cb(wav, n, ev):
    if wav:
        _buf.extend(wav[:n])
    return 0
_cbref = CB(_cb)
_lib.espeak_Initialize.restype = ctypes.c_int
SR = _lib.espeak_Initialize(2, 0, E.get_data_path().encode(), 0)
_lib.espeak_SetSynthCallback(_cbref)
_lib.espeak_SetVoiceByName(b"pt-br")
_lib.espeak_SetParameter(1, 135, 0)   # rate
_lib.espeak_SetParameter(3, 45, 0)    # pitch

def falar(texto, caminho):
    del _buf[:]
    b = texto.encode("utf-8")
    _lib.espeak_Synth(b, len(b) + 1, 0, 0, 0, 1, None, None)
    _lib.espeak_Synchronize()
    with wave.open(caminho, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(_buf.tobytes())
    return len(_buf) / SR
