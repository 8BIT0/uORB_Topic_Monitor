from ctypes import *
import ctypes


class health_report(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("can_arm_mode_flags", c_uint64),
		("can_run_mode_flags", c_uint64),
		("health_is_present_flags", c_uint64),
		("health_warning_flags", c_uint64),
		("health_error_flags", c_uint64),
		("arming_check_warning_flags", c_uint64),
		("arming_check_error_flags", c_uint64)
	]
TopicStruct = health_report