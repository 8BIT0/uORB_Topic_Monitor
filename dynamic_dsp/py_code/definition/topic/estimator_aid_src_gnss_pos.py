from ctypes import *
import ctypes


class estimator_aid_src_gnss_pos(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("time_last_fuse", c_uint64),
		("observation", c_double * 2),
		("device_id", c_uint32),
		("observation_variance", c_float * 2),
		("innovation", c_float * 2),
		("innovation_filtered", c_float * 2),
		("innovation_variance", c_float * 2),
		("test_ratio", c_float * 2),
		("test_ratio_filtered", c_float * 2),
		("estimator_instance", c_uint8),
		("innovation_rejected", c_bool),
		("fused", c_bool),
		("_padding0", c_uint8)
	]
TopicStruct = estimator_aid_src_gnss_pos