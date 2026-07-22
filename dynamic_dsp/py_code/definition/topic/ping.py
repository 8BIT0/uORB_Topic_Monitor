from ctypes import *
import ctypes


class ping(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("ping_time", c_uint64),
		("ping_sequence", c_uint32),
		("dropped_packets", c_uint32),
		("rtt_ms", c_float),
		("system_id", c_uint8),
		("component_id", c_uint8),
		("_padding0", c_uint8 * 2)
	]
TopicStruct = ping