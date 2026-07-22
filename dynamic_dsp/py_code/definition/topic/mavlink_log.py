from ctypes import *
import ctypes


class mavlink_log(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("text", c_char * 127),
		("severity", c_uint8)
	]
TopicStruct = mavlink_log