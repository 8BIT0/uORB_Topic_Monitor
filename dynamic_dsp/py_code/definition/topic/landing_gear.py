from ctypes import *
import ctypes


class landing_gear(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("landing_gear", c_int8),
		("_padding0", c_uint8 * 7)
	]
TopicStruct = landing_gear