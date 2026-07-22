from ctypes import *
import ctypes


class rtl_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("safe_points_id", c_uint32),
		("is_evaluation_pending", c_bool),
		("has_vtol_approach", c_bool),
		("rtl_type", c_uint8),
		("safe_point_index", c_uint8)
	]
TopicStruct = rtl_status