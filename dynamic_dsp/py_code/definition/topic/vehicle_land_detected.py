from ctypes import *
import ctypes


class vehicle_land_detected(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("freefall", c_bool),
		("ground_contact", c_bool),
		("maybe_landed", c_bool),
		("landed", c_bool),
		("in_ground_effect", c_bool),
		("in_descend", c_bool),
		("has_low_throttle", c_bool),
		("vertical_movement", c_bool),
		("horizontal_movement", c_bool),
		("rotational_movement", c_bool),
		("close_to_ground_or_skipped_check", c_bool),
		("at_rest", c_bool),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = vehicle_land_detected