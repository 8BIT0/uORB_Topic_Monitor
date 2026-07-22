from ctypes import *
import ctypes


class vehicle_command(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("param5", c_double),
		("param6", c_double),
		("param1", c_float),
		("param2", c_float),
		("param3", c_float),
		("param4", c_float),
		("param7", c_float),
		("command", c_uint32),
		("source_component", c_uint16),
		("target_system", c_uint8),
		("target_component", c_uint8),
		("source_system", c_uint8),
		("confirmation", c_uint8),
		("from_external", c_bool),
		("_padding0", c_uint8)
	]
TopicStruct = vehicle_command