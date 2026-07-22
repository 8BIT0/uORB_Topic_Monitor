from ctypes import *
import ctypes


class yaw_estimator_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("yaw_composite", c_float),
		("yaw_variance", c_float),
		("yaw", c_float * 5),
		("innov_vn", c_float * 5),
		("innov_ve", c_float * 5),
		("weight", c_float * 5),
		("yaw_composite_valid", c_bool),
		("_padding0", c_uint8 * 7)
	]
TopicStruct = yaw_estimator_status