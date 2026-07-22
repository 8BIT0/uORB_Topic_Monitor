import os
from ctypes import *
from pathlib import Path
from definition.stream import stream_t

class file_generator:
    def __init__(self, compress_data:bytes):
        so_path = os.path.abspath("./lib/lib_heatshrink_uncompress.so")
        self.__lib = CDLL(so_path)

        # bind dc_uncompress_single
        self.__lib.dc_uncompress_single.argtypes = (c_void_p, c_uint16, c_char_p, stream_t)
        self.__lib.dc_uncompress_single.restype = c_bool

        self.__compress_stream = stream_t()
        self.__compress_stream.capacity = len(compress_data)
        self.__compress_stream.length = 0
        self.__compress_stream.p_buf = cast(compress_data, POINTER(c_uint8))

        self.__file_folder = b"./definition/topic"

    def get_gen_path(self):
        file_path = self.__file_folder.decode("utf-8").strip()
        return Path(file_path)

    def gen_structure_def_file(self, id:int, name:str):
        if (self.__compress_stream.capacity == 0) or (id < 0) or (len(name) == 0):
            return False

        print(f"generate file {name}.py")
        return self.__lib.dc_uncompress_single(self.__file_folder, id, name.encode(), self.__compress_stream)
