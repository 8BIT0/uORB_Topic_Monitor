from ctypes import *

class stream_t(Structure):
    _fields_ = [
        ("capacity",    c_uint32),
        ("length",      c_uint32),
        ("p_buf",       POINTER(c_uint8))
    ]