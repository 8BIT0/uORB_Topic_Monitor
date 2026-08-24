from ctypes import *
import ctypes


class rate_ladrc_pitch(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("dt", c_float),
		("set_point", c_float),
		("cur_mea", c_float),
		("w0", c_float),
		("wc", c_float),
		("b0", c_float),
		("r", c_float),
		("v1", c_float),
		("v2", c_float),
		("z1", c_float),
		("z2", c_float),
		("u", c_float)
	]
TopicStruct = rate_ladrc_pitch