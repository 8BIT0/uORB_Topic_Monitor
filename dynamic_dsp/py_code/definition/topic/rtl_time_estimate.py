from ctypes import *
import ctypes


class rtl_time_estimate(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("time_estimate", c_float),
		("safe_time_estimate", c_float),
		("valid", c_bool),
		("_padding0", c_uint8 * 7)
	]
TopicStruct = rtl_time_estimate