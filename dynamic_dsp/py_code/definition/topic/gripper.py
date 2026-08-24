from ctypes import *
import ctypes


class gripper(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("command", c_int8),
		("_padding0", c_uint8 * 7)
	]
TopicStruct = gripper