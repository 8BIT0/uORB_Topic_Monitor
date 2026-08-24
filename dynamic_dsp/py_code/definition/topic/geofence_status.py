from ctypes import *
import ctypes


class geofence_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("geofence_id", c_uint32),
		("status", c_uint8),
		("_padding0", c_uint8 * 3)
	]
TopicStruct = geofence_status