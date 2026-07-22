from ctypes import *
import ctypes


class geofence_result(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("geofence_max_dist_triggered", c_bool),
		("geofence_max_alt_triggered", c_bool),
		("geofence_custom_fence_triggered", c_bool),
		("geofence_action", c_uint8),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = geofence_result