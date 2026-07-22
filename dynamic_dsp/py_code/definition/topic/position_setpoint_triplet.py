from ctypes import *
import ctypes


class position_setpoint_triplet(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64)
	]
TopicStruct = position_setpoint_triplet