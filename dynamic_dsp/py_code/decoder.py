from definition.share_data_header import *
from definition.topic import *
from file_generator import *
import importlib.util
import queue
import sys
import re

class Decoder(file_generator):
    def __init__(self, heatshrink_data:bytes):
        super().__init__(heatshrink_data) # init father class construcrure
        self.__topic_map = {}
        self.__module_cache = {}
        self.__struct_cache = {}

    def decode_all_headers(self, data:bytes):
        header_size = ctypes.sizeof(share_data_header_t)
        offset = 0
        data_list = []

        while offset + header_size <= len(data):
            header = share_data_header_t.from_buffer_copy(data[offset : offset + header_size])

            raw_name = bytes(header.o_name)
            valid_bytes = raw_name.split(b'\x00')[0]
            topic_name = valid_bytes.decode("utf-8", errors="ignore")
            raw_data = data[offset + header_size: offset + header_size + header.size]

            # check name validation
            if self.__check_topic_name_validation__(topic_name) is False:
                print(f'Invalid topic name {topic_name}')
                continue

            self.__check_exsit__(header.id, topic_name)            

            # convert raw data
            struct_obj = self.__convert_raw_data__(header.id, raw_data)

            if struct_obj is not None:
                parse_data = (topic_name, struct_obj)
                data_list.append(parse_data)

            offset += header_size + header.size

        return data_list

    def __check_exsit__(self, id, name):
        if id not in self.__topic_map:
            self.__topic_map[id] = name

            # decode definition from heatshrink
            # call lib decode definition from the compress data and generate python c_style topic structure file
            if self.gen_structure_def_file(id, name):
                self.__dynamic_import__(name)

    def __dynamic_import__(self, file_name):
        file_path = self.get_gen_path()

        mod_full_name = ''
        for part in file_path.parts:
            mod_full_name = mod_full_name + part + '.'

        mod_full_name = mod_full_name + file_name
        # print(f'import module {mod_full_name:<64} from path {file_path}')

        spec = importlib.util.spec_from_file_location(mod_full_name, f'{file_path}/{file_name}.py')
        if spec is not None:
            mod = importlib.util.module_from_spec(spec)
            
            if mod is not None:
                spec.loader.exec_module(mod)

                # global import
                sys.modules[mod_full_name] = mod
                self.__module_cache[file_name] = mod

                if hasattr(mod, "TopicStruct"):
                    self.__struct_cache[file_name] = mod.TopicStruct

    def __convert_raw_data__(self, id:int, raw_data:bytes):
        if id not in self.__topic_map:
            return None

        topic_name = self.__topic_map.get(id)
        if not topic_name:
            return None

        struct_cls = self.__struct_cache.get(topic_name)

        # invalid data
        if not struct_cls or len(raw_data) < ctypes.sizeof(struct_cls):
            return None
        
        data_obj = struct_cls.from_buffer_copy(raw_data)
        return data_obj

    def __check_topic_name_validation__(self, name: str) -> bool:
        PATTERN_STRICT = re.compile(r'^[a-z0-9](?:[a-z0-9_]*[a-z0-9])?$')
        if not isinstance(name, str):
            return False
        return bool(PATTERN_STRICT.fullmatch(name))

    def get_struct_def(self, topic_name):
        if topic_name not in self.__struct_cache:
            return None

        return self.__struct_cache[topic_name]

