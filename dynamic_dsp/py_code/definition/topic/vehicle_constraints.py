from ctypes import *
import ctypes


class vehicle_constraints(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("speed_up", c_float),
		("speed_down", c_float),
		("want_takeoff", c_bool),
		("_padding0", c_uint8 * 7)
	]
TopicStruct = vehicle_constraints