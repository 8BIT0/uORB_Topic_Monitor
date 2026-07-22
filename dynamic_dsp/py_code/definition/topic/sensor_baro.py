from ctypes import *
import ctypes


class sensor_baro(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("device_id", c_uint32),
		("pressure", c_float),
		("temperature", c_float),
		("error_count", c_uint32)
	]
TopicStruct = sensor_baro