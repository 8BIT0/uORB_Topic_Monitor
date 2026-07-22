from ctypes import *
import ctypes


class estimator_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("control_mode_flags", c_uint64),
		("output_tracking_error", c_float * 3),
		("filter_fault_flags", c_uint32),
		("pos_horiz_accuracy", c_float),
		("pos_vert_accuracy", c_float),
		("hdg_test_ratio", c_float),
		("vel_test_ratio", c_float),
		("pos_test_ratio", c_float),
		("hgt_test_ratio", c_float),
		("tas_test_ratio", c_float),
		("hagl_test_ratio", c_float),
		("beta_test_ratio", c_float),
		("time_slip", c_float),
		("accel_device_id", c_uint32),
		("gyro_device_id", c_uint32),
		("baro_device_id", c_uint32),
		("mag_device_id", c_uint32),
		("mag_inclination_deg", c_float),
		("mag_inclination_ref_deg", c_float),
		("mag_strength_gs", c_float),
		("mag_strength_ref_gs", c_float),
		("gps_check_fail_flags", c_uint16),
		("solution_status_flags", c_uint16),
		("reset_count_vel_ne", c_uint8),
		("reset_count_vel_d", c_uint8),
		("reset_count_pos_ne", c_uint8),
		("reset_count_pod_d", c_uint8),
		("reset_count_quat", c_uint8),
		("pre_flt_fail_innov_heading", c_bool),
		("pre_flt_fail_innov_height", c_bool),
		("pre_flt_fail_innov_pos_horiz", c_bool),
		("pre_flt_fail_innov_vel_horiz", c_bool),
		("pre_flt_fail_innov_vel_vert", c_bool),
		("pre_flt_fail_mag_field_disturbed", c_bool),
		("health_flags", c_uint8),
		("timeout_flags", c_uint8),
		("_padding0", c_uint8 * 7)
	]
TopicStruct = estimator_status