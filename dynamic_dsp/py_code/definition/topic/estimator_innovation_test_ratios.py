from ctypes import *
import ctypes


class estimator_innovation_test_ratios(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("gps_hvel", c_float * 2),
		("gps_vvel", c_float),
		("gps_hpos", c_float * 2),
		("gps_vpos", c_float),
		("ev_hvel", c_float * 2),
		("ev_vvel", c_float),
		("ev_hpos", c_float * 2),
		("ev_vpos", c_float),
		("rng_vpos", c_float),
		("baro_vpos", c_float),
		("aux_hvel", c_float * 2),
		("flow", c_float * 2),
		("heading", c_float),
		("mag_field", c_float * 3),
		("gravity", c_float * 3),
		("drag", c_float * 2),
		("airspeed", c_float),
		("beta", c_float),
		("hagl", c_float),
		("hagl_rate", c_float),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = estimator_innovation_test_ratios