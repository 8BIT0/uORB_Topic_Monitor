from ctypes import *
import ctypes


class navigator_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("nav_state", c_uint8),
		("failure", c_uint8),
		("_padding0", c_uint8 * 6)
	]
TopicStruct = navigator_status