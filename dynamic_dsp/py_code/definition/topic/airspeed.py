from ctypes import *
import ctypes


class airspeed(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("indicated_airspeed_m_s", c_float),
		("true_airspeed_m_s", c_float),
		("confidence", c_float),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = airspeed