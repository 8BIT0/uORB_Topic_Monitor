from ctypes import *
import ctypes


class vehicle_global_position_groundtruth(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("lat", c_double),
		("lon", c_double),
		("alt", c_float),
		("alt_ellipsoid", c_float),
		("delta_alt", c_float),
		("delta_terrain", c_float),
		("eph", c_float),
		("epv", c_float),
		("terrain_alt", c_float),
		("lat_lon_valid", c_bool),
		("alt_valid", c_bool),
		("lat_lon_reset_counter", c_uint8),
		("alt_reset_counter", c_uint8),
		("terrain_reset_counter", c_uint8),
		("terrain_alt_valid", c_bool),
		("dead_reckoning", c_bool),
		("_padding0", c_uint8 * 5)
	]
TopicStruct = vehicle_global_position_groundtruth