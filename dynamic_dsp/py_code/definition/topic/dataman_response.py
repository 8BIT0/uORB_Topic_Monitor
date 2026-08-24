from ctypes import *
import ctypes


class dataman_response(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("index", c_uint32),
		("client_id", c_uint8),
		("request_type", c_uint8),
		("item", c_uint8),
		("data", c_uint8 * 56),
		("status", c_uint8)
	]
TopicStruct = dataman_response