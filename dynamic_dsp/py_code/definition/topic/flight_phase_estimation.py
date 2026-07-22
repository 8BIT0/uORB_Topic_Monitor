from ctypes import *
import ctypes


class flight_phase_estimation(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("flight_phase", c_uint8),
		("_padding0", c_uint8 * 7)
	]
TopicStruct = flight_phase_estimation