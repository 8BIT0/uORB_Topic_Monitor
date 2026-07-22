from ctypes import *
import ctypes


class log_message(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("severity", c_uint8),
		("text", c_char * 127)
	]
TopicStruct = log_message