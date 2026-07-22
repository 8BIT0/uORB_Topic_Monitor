from ctypes import *
import ctypes


class vehicle_angular_velocity_groundtruth(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("xyz", c_float * 3),
		("xyz_derivative", c_float * 3)
	]
TopicStruct = vehicle_angular_velocity_groundtruth