from ctypes import *
import ctypes


class led_control(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("led_mask", c_uint8),
		("color", c_uint8),
		("mode", c_uint8),
		("num_blinks", c_uint8),
		("priority", c_uint8),
		("_padding0", c_uint8 * 3)
	]
TopicStruct = led_control