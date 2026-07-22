from ctypes import *
import ctypes

class share_data_header_t(Structure):
    _pack_ = 8
    
    _fields_ = [
        ("o_name", c_char * 48),
        ("size",   c_uint16),
        ("crc32",  c_uint32),
        ("ts",     c_uint64),
        ("id",     c_uint16)
    ]