from ctypes import *
import ctypes


class dataman_request(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("index", c_uint32),
		("data_length", c_uint32),
		("client_id", c_uint8),
		("request_type", c_uint8),
		("item", c_uint8),
		("data", c_uint8 * 56),
		("_padding0", c_uint8 * 5)
	]
TopicStruct = dataman_request