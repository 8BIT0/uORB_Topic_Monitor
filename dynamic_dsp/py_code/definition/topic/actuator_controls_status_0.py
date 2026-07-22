from ctypes import *
import ctypes


class actuator_controls_status_0(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("control_power", c_float * 3),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = actuator_controls_status_0