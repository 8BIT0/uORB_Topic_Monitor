from ctypes import *
import ctypes


class mc_virtual_attitude_setpoint(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("yaw_sp_move_rate", c_float),
		("q_d", c_float * 4),
		("thrust_body", c_float * 3)
	]
TopicStruct = mc_virtual_attitude_setpoint