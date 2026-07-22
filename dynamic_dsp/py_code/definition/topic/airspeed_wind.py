from ctypes import *
import ctypes


class airspeed_wind(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("windspeed_north", c_float),
		("windspeed_east", c_float),
		("variance_north", c_float),
		("variance_east", c_float),
		("tas_innov", c_float),
		("tas_innov_var", c_float),
		("tas_scale_raw", c_float),
		("tas_scale_raw_var", c_float),
		("tas_scale_validated", c_float),
		("beta_innov", c_float),
		("beta_innov_var", c_float),
		("source", c_uint8),
		("_padding0", c_uint8 * 3)
	]
TopicStruct = airspeed_wind