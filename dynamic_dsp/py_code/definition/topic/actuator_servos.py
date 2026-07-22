from ctypes import *
import ctypes


class actuator_servos(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("control", c_float * 8)
	]
TopicStruct = actuator_servos