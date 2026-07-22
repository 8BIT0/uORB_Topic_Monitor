from ctypes import *
import ctypes


class cpuload(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("load", c_float),
		("ram_usage", c_float)
	]
TopicStruct = cpuload