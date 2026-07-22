from ctypes import *
import ctypes


class manual_control_setpoint(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("roll", c_float),
		("pitch", c_float),
		("yaw", c_float),
		("throttle", c_float),
		("flaps", c_float),
		("aux1", c_float),
		("aux2", c_float),
		("aux3", c_float),
		("aux4", c_float),
		("aux5", c_float),
		("aux6", c_float),
		("buttons", c_uint16),
		("valid", c_bool),
		("data_source", c_uint8),
		("sticks_moving", c_bool),
		("_padding0", c_uint8 * 7)
	]
TopicStruct = manual_control_setpoint