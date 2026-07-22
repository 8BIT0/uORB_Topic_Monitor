from ctypes import *
import ctypes


class estimator_event_flags(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("information_event_changes", c_uint32),
		("gps_checks_passed", c_bool),
		("reset_vel_to_gps", c_bool),
		("reset_vel_to_flow", c_bool),
		("reset_vel_to_vision", c_bool),
		("reset_vel_to_zero", c_bool),
		("reset_pos_to_last_known", c_bool),
		("reset_pos_to_gps", c_bool),
		("reset_pos_to_vision", c_bool),
		("starting_gps_fusion", c_bool),
		("starting_vision_pos_fusion", c_bool),
		("starting_vision_vel_fusion", c_bool),
		("starting_vision_yaw_fusion", c_bool),
		("yaw_aligned_to_imu_gps", c_bool),
		("reset_hgt_to_baro", c_bool),
		("reset_hgt_to_gps", c_bool),
		("reset_hgt_to_rng", c_bool),
		("reset_hgt_to_ev", c_bool),
		("_padding0", c_uint8 * 3)
	]
TopicStruct = estimator_event_flags