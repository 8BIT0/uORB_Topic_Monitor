from ctypes import *
import ctypes


class vehicle_magnetometer(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("device_id", c_uint32),
		("magnetometer_ga", c_float * 3),
		("calibration_count", c_uint8),
		("_padding0", c_uint8 * 7)
	]
TopicStruct = vehicle_magnetometer