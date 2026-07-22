from ctypes import *
import ctypes


class estimator_states(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("states", c_float * 25),
		("covariances", c_float * 24),
		("n_states", c_uint8),
		("_padding0", c_uint8 * 3)
	]
TopicStruct = estimator_states