from ctypes import *
import ctypes


class estimator_aid_src_gnss_vel(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("time_last_fuse", c_uint64),
		("device_id", c_uint32),
		("observation", c_float * 3),
		("observation_variance", c_float * 3),
		("innovation", c_float * 3),
		("innovation_filtered", c_float * 3),
		("innovation_variance", c_float * 3),
		("test_ratio", c_float * 3),
		("test_ratio_filtered", c_float * 3),
		("estimator_instance", c_uint8),
		("innovation_rejected", c_bool),
		("fused", c_bool),
		("_padding0", c_uint8 * 5)
	]
TopicStruct = estimator_aid_src_gnss_vel