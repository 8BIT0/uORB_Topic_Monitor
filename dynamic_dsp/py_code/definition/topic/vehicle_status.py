from ctypes import *
import ctypes


class vehicle_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("armed_time", c_uint64),
		("takeoff_time", c_uint64),
		("nav_state_timestamp", c_uint64),
		("valid_nav_states_mask", c_uint32),
		("can_set_nav_states_mask", c_uint32),
		("arming_state", c_uint8),
		("latest_arming_reason", c_uint8),
		("latest_disarming_reason", c_uint8),
		("nav_state_user_intention", c_uint8),
		("nav_state", c_uint8),
		("executor_in_charge", c_uint8),
		("nav_state_display", c_uint8),
		("accepts_offboard_setpoints", c_bool),
		("hil_state", c_uint8),
		("vehicle_type", c_uint8),
		("failsafe", c_bool),
		("failsafe_and_user_took_over", c_bool),
		("failsafe_defer_state", c_uint8),
		("gcs_connection_lost", c_bool),
		("gcs_connection_lost_counter", c_uint8),
		("high_latency_data_link_lost", c_bool),
		("is_vtol", c_bool),
		("is_vtol_tailsitter", c_bool),
		("in_transition_mode", c_bool),
		("in_transition_to_fw", c_bool),
		("system_type", c_uint8),
		("system_id", c_uint8),
		("component_id", c_uint8),
		("safety_button_available", c_bool),
		("safety_off", c_bool),
		("power_input_valid", c_bool),
		("usb_connected", c_bool),
		("open_drone_id_system_present", c_bool),
		("open_drone_id_system_healthy", c_bool),
		("parachute_system_present", c_bool),
		("parachute_system_healthy", c_bool),
		("traffic_avoidance_system_present", c_bool),
		("rc_calibration_in_progress", c_bool),
		("calibration_enabled", c_bool),
		("pre_flight_checks_pass", c_bool),
		("_padding0", c_uint8 * 5)
	]
TopicStruct = vehicle_status