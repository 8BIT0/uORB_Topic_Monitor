from ctypes import *
import ctypes


class rate_ctrl_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("rollspeed_integ", c_float),
		("pitchspeed_integ", c_float),
		("yawspeed_integ", c_float),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = rate_ctrl_status