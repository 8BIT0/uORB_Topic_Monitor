from ctypes import *
import ctypes


class estimator_gnss_hgt_bias(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("device_id", c_uint32),
		("bias", c_float),
		("bias_var", c_float),
		("innov", c_float),
		("innov_var", c_float),
		("innov_test_ratio", c_float)
	]
TopicStruct = estimator_gnss_hgt_bias