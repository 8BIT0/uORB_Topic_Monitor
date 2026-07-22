from ctypes import *
import ctypes


class mission_result(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("mission_id", c_uint32),
		("geofence_id", c_uint32),
		("home_position_counter", c_uint32),
		("seq_reached", c_int32),
		("seq_current", c_uint16),
		("seq_total", c_uint16),
		("item_changed_index", c_uint16),
		("item_do_jump_remaining", c_uint16),
		("valid", c_bool),
		("warning", c_bool),
		("finished", c_bool),
		("failure", c_bool),
		("item_do_jump_changed", c_bool),
		("execution_mode", c_uint8),
		("_padding0", c_uint8 * 2)
	]
TopicStruct = mission_result