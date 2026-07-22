from ctypes import *
import ctypes


class actuator_armed(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("armed", c_bool),
		("prearmed", c_bool),
		("ready_to_arm", c_bool),
		("lockdown", c_bool),
		("kill", c_bool),
		("termination", c_bool),
		("in_esc_calibration_mode", c_bool),
		("_padding0", c_uint8)
	]
TopicStruct = actuator_armed