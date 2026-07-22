from ctypes import *
import ctypes


class sensors_status_baro(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("device_id_primary", c_uint32),
		("device_ids", c_uint32 * 4),
		("inconsistency", c_float * 4),
		("healthy", c_bool * 4),
		("priority", c_uint8 * 4),
		("enabled", c_bool * 4),
		("external", c_bool * 4),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = sensors_status_baro