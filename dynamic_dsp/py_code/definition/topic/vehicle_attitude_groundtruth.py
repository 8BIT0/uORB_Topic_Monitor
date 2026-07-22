from ctypes import *
import ctypes


class vehicle_attitude_groundtruth(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("q", c_float * 4),
		("delta_q_reset", c_float * 4),
		("quat_reset_counter", c_uint8),
		("_padding0", c_uint8 * 7)
	]
TopicStruct = vehicle_attitude_groundtruth