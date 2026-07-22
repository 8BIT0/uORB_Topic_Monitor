from ctypes import *
import ctypes


class control_allocator_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("unallocated_torque", c_float * 3),
		("unallocated_thrust", c_float * 3),
		("handled_motor_failure_mask", c_uint16),
		("motor_stop_mask", c_uint16),
		("torque_setpoint_achieved", c_bool),
		("thrust_setpoint_achieved", c_bool),
		("actuator_saturation", c_int8 * 16),
		("_padding0", c_uint8 * 2)
	]
TopicStruct = control_allocator_status