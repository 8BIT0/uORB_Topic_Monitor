from ctypes import *
import ctypes


class vehicle_odometry(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("position", c_float * 3),
		("q", c_float * 4),
		("velocity", c_float * 3),
		("angular_velocity", c_float * 3),
		("position_variance", c_float * 3),
		("orientation_variance", c_float * 3),
		("velocity_variance", c_float * 3),
		("pose_frame", c_uint8),
		("velocity_frame", c_uint8),
		("reset_counter", c_uint8),
		("quality", c_int8),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = vehicle_odometry