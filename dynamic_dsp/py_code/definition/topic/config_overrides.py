from ctypes import *
import ctypes


class config_overrides(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("defer_failsafes_timeout_s", c_int16),
		("disable_auto_disarm", c_bool),
		("defer_failsafes", c_bool),
		("disable_auto_set_home", c_bool),
		("source_type", c_int8),
		("source_id", c_uint8),
		("_padding0", c_uint8)
	]
TopicStruct = config_overrides