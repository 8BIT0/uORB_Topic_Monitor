from ctypes import *
import ctypes


class action_request(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("action", c_uint8),
		("source", c_uint8),
		("mode", c_uint8),
		("_padding0", c_uint8 * 5)
	]
TopicStruct = action_request