from enum import IntEnum
from ctypes import *
import ctypes

class frame_t(Structure):
    _pack_ = 1

    __FIXED_HEADER_ = 0xAA

    _fields_ = [
        ("h_magic",     c_uint8),
        ("func_id",     c_uint8),
        ("param",       c_uint8 * 64),
        ("check_sum",   c_uint16)
    ]

    class FuncID(IntEnum):
        Parse_None                  = 0
        Request_HeatShrink_Info     = 1
        Ack_Heatshrink_Info         = 2
        Request_Upload_HeatShrink   = 3
        Request_HeatShrink_Ack      = 4
        Request_HeatShrink_Wait_Ack = 5

    def fill(self, func_id:FuncID, param:bytes):
        self.h_magic = self.__FIXED_HEADER_
        self.func_id = func_id

        # currently don`t need fill param`
        # developing next

        self.check_sum = self.__calcu_check_sum__()

        return self.__to_bytes__()

    def __calcu_check_sum__(self):
        chk = self.func_id

        for data in self.param:
            chk = chk + data

        return (chk & 0xFFFF)
    
    def __to_bytes__(self):
        return bytes(self)