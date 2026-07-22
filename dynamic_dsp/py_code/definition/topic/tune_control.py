from ctypes import *
import ctypes


class tune_control(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("duration", c_uint32),
		("silence", c_uint32),
		("frequency", c_uint16),
		("tune_id", c_uint8),
		("tune_override", c_bool),
		("volume", c_uint8),
		("_padding0", c_uint8 * 3)
	]
TopicStruct = tune_control