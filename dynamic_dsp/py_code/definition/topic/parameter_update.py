from ctypes import *
import ctypes


class parameter_update(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("instance", c_uint32),
		("get_count", c_uint32),
		("set_count", c_uint32),
		("find_count", c_uint32),
		("export_count", c_uint32),
		("active", c_uint16),
		("changed", c_uint16),
		("custom_default", c_uint16),
		("_padding0", c_uint8 * 6)
	]
TopicStruct = parameter_update