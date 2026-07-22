from ctypes import *
import ctypes


class failure_detector_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("imbalanced_prop_metric", c_float),
		("motor_failure_mask", c_uint16),
		("motor_stop_mask", c_uint16),
		("fd_roll", c_bool),
		("fd_pitch", c_bool),
		("fd_alt", c_bool),
		("fd_ext", c_bool),
		("fd_arm_escs", c_bool),
		("fd_battery", c_bool),
		("fd_imbalanced_prop", c_bool),
		("fd_motor", c_bool)
	]
TopicStruct = failure_detector_status