from ctypes import *
import ctypes


class actuator_servos_trim(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("trim", c_float * 8)
	]
TopicStruct = actuator_servos_trim