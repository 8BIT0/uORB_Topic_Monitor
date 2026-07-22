from ctypes import *
import ctypes


class vehicle_control_mode(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("flag_armed", c_bool),
		("flag_multicopter_position_control_enabled", c_bool),
		("flag_control_manual_enabled", c_bool),
		("flag_control_auto_enabled", c_bool),
		("flag_control_offboard_enabled", c_bool),
		("flag_control_position_enabled", c_bool),
		("flag_control_velocity_enabled", c_bool),
		("flag_control_altitude_enabled", c_bool),
		("flag_control_climb_rate_enabled", c_bool),
		("flag_control_acceleration_enabled", c_bool),
		("flag_control_attitude_enabled", c_bool),
		("flag_control_rates_enabled", c_bool),
		("flag_control_allocation_enabled", c_bool),
		("flag_control_termination_enabled", c_bool),
		("source_id", c_uint8),
		("_padding0", c_uint8)
	]
TopicStruct = vehicle_control_mode