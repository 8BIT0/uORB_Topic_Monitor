from ctypes import *
import ctypes


class estimator_gps_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("position_drift_rate_horizontal_m_s", c_float),
		("position_drift_rate_vertical_m_s", c_float),
		("filtered_horizontal_speed_m_s", c_float),
		("checks_passed", c_bool),
		("check_fail_gps_fix", c_bool),
		("check_fail_min_sat_count", c_bool),
		("check_fail_max_pdop", c_bool),
		("check_fail_max_horz_err", c_bool),
		("check_fail_max_vert_err", c_bool),
		("check_fail_max_spd_err", c_bool),
		("check_fail_max_horz_drift", c_bool),
		("check_fail_max_vert_drift", c_bool),
		("check_fail_max_horz_spd_err", c_bool),
		("check_fail_max_vert_spd_err", c_bool),
		("check_fail_spoofed_gps", c_bool)
	]
TopicStruct = estimator_gps_status