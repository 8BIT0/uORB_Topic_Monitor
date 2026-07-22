from ctypes import *
import ctypes


class sensor_mag(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("device_id", c_uint32),
		("x", c_float),
		("y", c_float),
		("z", c_float),
		("temperature", c_float),
		("error_count", c_uint32)
	]
TopicStruct = sensor_mag