from ctypes import *
import ctypes


class vehicle_command_ack(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("command", c_uint32),
		("result_param2", c_int32),
		("target_component", c_uint16),
		("result", c_uint8),
		("result_param1", c_uint8),
		("target_system", c_uint8),
		("from_external", c_bool),
		("_padding0", c_uint8 * 2)
	]
TopicStruct = vehicle_command_ack