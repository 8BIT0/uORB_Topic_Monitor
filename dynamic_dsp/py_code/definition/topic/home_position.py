from ctypes import *
import ctypes


class home_position(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("lat", c_double),
		("lon", c_double),
		("alt", c_float),
		("x", c_float),
		("y", c_float),
		("z", c_float),
		("roll", c_float),
		("pitch", c_float),
		("yaw", c_float),
		("update_count", c_uint32),
		("valid_alt", c_bool),
		("valid_hpos", c_bool),
		("valid_lpos", c_bool),
		("manual_home", c_bool),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = home_position