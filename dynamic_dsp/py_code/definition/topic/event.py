from ctypes import *
import ctypes


class event(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("id", c_uint32),
		("event_sequence", c_uint16),
		("arguments", c_uint8 * 25),
		("log_levels", c_uint8)
	]
TopicStruct = event