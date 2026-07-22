from ctypes import *
import ctypes


class distance_sensor(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("device_id", c_uint32),
		("min_distance", c_float),
		("max_distance", c_float),
		("current_distance", c_float),
		("variance", c_float),
		("h_fov", c_float),
		("v_fov", c_float),
		("q", c_float * 4),
		("signal_quality", c_int8),
		("type", c_uint8),
		("orientation", c_uint8),
		("mode", c_uint8)
	]
TopicStruct = distance_sensor