from ctypes import *
import ctypes


class hover_thrust_estimate(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("hover_thrust", c_float),
		("hover_thrust_var", c_float),
		("accel_innov", c_float),
		("accel_innov_var", c_float),
		("accel_innov_test_ratio", c_float),
		("accel_noise_var", c_float),
		("valid", c_bool),
		("_padding0", c_uint8 * 7)
	]
TopicStruct = hover_thrust_estimate