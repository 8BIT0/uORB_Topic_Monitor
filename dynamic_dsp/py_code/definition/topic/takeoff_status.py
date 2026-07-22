from ctypes import *
import ctypes


class takeoff_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("tilt_limit", c_float),
		("takeoff_state", c_uint8),
		("_padding0", c_uint8 * 3)
	]
TopicStruct = takeoff_status