from ctypes import *
import ctypes


class spoilers_setpoint(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("normalized_setpoint", c_float),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = spoilers_setpoint