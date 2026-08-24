from ctypes import *
import ctypes


class power_button_state(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("event", c_uint8),
		("_padding0", c_uint8 * 7)
	]
TopicStruct = power_button_state