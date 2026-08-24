from ctypes import *
import ctypes


class distance_sensor_mode_change_request(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("request_on_off", c_uint8),
		("_padding0", c_uint8 * 7)
	]
TopicStruct = distance_sensor_mode_change_request