from ctypes import *
import ctypes


class mission(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("current_seq", c_int32),
		("land_start_index", c_int32),
		("land_index", c_int32),
		("mission_id", c_uint32),
		("geofence_id", c_uint32),
		("safe_points_id", c_uint32),
		("count", c_uint16),
		("mission_dataman_id", c_uint8),
		("fence_dataman_id", c_uint8),
		("safepoint_dataman_id", c_uint8),
		("_padding0", c_uint8 * 3)
	]
TopicStruct = mission