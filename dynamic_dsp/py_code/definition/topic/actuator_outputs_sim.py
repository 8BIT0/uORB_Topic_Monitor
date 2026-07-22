from ctypes import *
import ctypes


class actuator_outputs_sim(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("noutputs", c_uint32),
		("output", c_float * 16),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = actuator_outputs_sim