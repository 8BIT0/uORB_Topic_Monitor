from ctypes import *
import ctypes


class trajectory_setpoint(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("position", c_float * 3),
		("velocity", c_float * 3),
		("acceleration", c_float * 3),
		("jerk", c_float * 3),
		("yaw", c_float),
		("yawspeed", c_float)
	]
TopicStruct = trajectory_setpoint