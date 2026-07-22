from ctypes import *
import ctypes


class sensor_accel(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("device_id", c_uint32),
		("x", c_float),
		("y", c_float),
		("z", c_float),
		("temperature", c_float),
		("error_count", c_uint32),
		("clip_counter", c_uint8 * 3),
		("samples", c_uint8),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = sensor_accel