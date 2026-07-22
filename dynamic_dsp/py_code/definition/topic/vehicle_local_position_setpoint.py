from ctypes import *
import ctypes


class vehicle_local_position_setpoint(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("x", c_float),
		("y", c_float),
		("z", c_float),
		("vx", c_float),
		("vy", c_float),
		("vz", c_float),
		("acceleration", c_float * 3),
		("thrust", c_float * 3),
		("yaw", c_float),
		("yawspeed", c_float)
	]
TopicStruct = vehicle_local_position_setpoint