from ctypes import *
import ctypes


class estimator_fusion_control(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("gps_intended", c_bool * 2),
		("of_intended", c_bool),
		("ev_intended", c_bool),
		("agp_intended", c_bool * 4),
		("baro_intended", c_bool),
		("rng_intended", c_bool),
		("mag_intended", c_bool),
		("aspd_intended", c_bool),
		("rngbcn_intended", c_bool),
		("gps_active", c_bool * 2),
		("of_active", c_bool),
		("ev_active", c_bool),
		("agp_active", c_bool * 4),
		("baro_active", c_bool),
		("rng_active", c_bool),
		("mag_active", c_bool),
		("aspd_active", c_bool),
		("rngbcn_active", c_bool),
		("_padding0", c_uint8 * 6)
	]
TopicStruct = estimator_fusion_control