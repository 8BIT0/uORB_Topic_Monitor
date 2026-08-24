from ctypes import *
import ctypes


class _sim(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("valid_registrations_mask", c_uint32),
		("request_id", c_uint8),
		("_padding0", c_uint8 * 3)
	]
TopicStruct = _sim