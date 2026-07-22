from ctypes import *
import ctypes


class vehicle_torque_setpoint_virtual_mc(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("xyz", c_float * 3),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = vehicle_torque_setpoint_virtual_mc