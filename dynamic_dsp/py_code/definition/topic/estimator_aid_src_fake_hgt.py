from ctypes import *
import ctypes


class estimator_aid_src_fake_hgt(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("time_last_fuse", c_uint64),
		("device_id", c_uint32),
		("observation", c_float),
		("observation_variance", c_float),
		("innovation", c_float),
		("innovation_filtered", c_float),
		("innovation_variance", c_float),
		("test_ratio", c_float),
		("test_ratio_filtered", c_float),
		("estimator_instance", c_uint8),
		("innovation_rejected", c_bool),
		("fused", c_bool),
		("_padding0", c_uint8 * 5)
	]
TopicStruct = estimator_aid_src_fake_hgt