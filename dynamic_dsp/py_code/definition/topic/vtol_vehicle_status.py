from ctypes import *
import ctypes


class vtol_vehicle_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("vehicle_vtol_state", c_uint8),
		("fixed_wing_system_failure", c_bool),
		("_padding0", c_uint8 * 6)
	]
TopicStruct = vtol_vehicle_status