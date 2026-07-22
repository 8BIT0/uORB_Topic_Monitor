from ctypes import *
import ctypes


class sensor_preflight_mag(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("mag_inconsistency_angle", c_float),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = sensor_preflight_mag