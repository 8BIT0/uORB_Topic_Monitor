from ctypes import *
import ctypes


class landing_gear_wheel(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("normalized_wheel_setpoint", c_float),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = landing_gear_wheel