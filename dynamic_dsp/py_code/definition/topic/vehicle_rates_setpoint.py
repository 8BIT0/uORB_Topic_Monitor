from ctypes import *
import ctypes


class vehicle_rates_setpoint(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("roll", c_float),
		("pitch", c_float),
		("yaw", c_float),
		("thrust_body", c_float * 3),
		("reset_integral", c_bool),
		("_padding0", c_uint8 * 7)
	]
TopicStruct = vehicle_rates_setpoint