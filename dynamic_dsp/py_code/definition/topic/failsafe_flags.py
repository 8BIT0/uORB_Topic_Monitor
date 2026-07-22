from ctypes import *
import ctypes


class failsafe_flags(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("mode_req_angular_velocity", c_uint32),
		("mode_req_attitude", c_uint32),
		("mode_req_local_alt", c_uint32),
		("mode_req_local_position", c_uint32),
		("mode_req_local_position_relaxed", c_uint32),
		("mode_req_global_position", c_uint32),
		("mode_req_global_position_relaxed", c_uint32),
		("mode_req_mission", c_uint32),
		("mode_req_offboard_signal", c_uint32),
		("mode_req_home_position", c_uint32),
		("mode_req_wind_and_flight_time_compliance", c_uint32),
		("mode_req_prevent_arming", c_uint32),
		("mode_req_manual_control", c_uint32),
		("mode_req_other", c_uint32),
		("angular_velocity_invalid", c_bool),
		("attitude_invalid", c_bool),
		("local_altitude_invalid", c_bool),
		("local_position_invalid", c_bool),
		("local_position_invalid_relaxed", c_bool),
		("local_velocity_invalid", c_bool),
		("global_position_invalid", c_bool),
		("global_position_invalid_relaxed", c_bool),
		("auto_mission_missing", c_bool),
		("offboard_control_signal_lost", c_bool),
		("home_position_invalid", c_bool),
		("manual_control_signal_lost", c_bool),
		("gcs_connection_lost", c_bool),
		("battery_warning", c_uint8),
		("battery_low_remaining_time", c_bool),
		("battery_unhealthy", c_bool),
		("fd_critical_failure", c_bool),
		("fd_esc_arming_failure", c_bool),
		("fd_imbalanced_prop", c_bool),
		("fd_motor_failure", c_bool),
		("fd_alt_loss", c_bool),
		("geofence_breached", c_bool),
		("mission_failure", c_bool),
		("vtol_fixed_wing_system_failure", c_bool),
		("wind_limit_exceeded", c_bool),
		("flight_time_limit_exceeded", c_bool),
		("position_accuracy_low", c_bool),
		("navigator_failure", c_bool),
		("parachute_unhealthy", c_bool),
		("remote_id_unhealthy", c_bool),
		("_padding0", c_uint8 * 2)
	]
TopicStruct = failsafe_flags