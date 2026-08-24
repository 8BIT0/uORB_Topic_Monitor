from ctypes import *
import ctypes


class esc_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("counter", c_uint16),
		("esc_online_flags", c_uint16),
		("esc_armed_flags", c_uint16),
		("esc_count", c_uint8),
		("esc_connectiontype", c_uint8)
	]
TopicStruct = esc_status