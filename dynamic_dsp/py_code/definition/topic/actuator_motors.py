from ctypes import *
import ctypes


class actuator_motors(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("control", c_float * 12),
		("reversible_flags", c_uint16),
		("_padding0", c_uint8 * 6)
	]
TopicStruct = actuator_motors