from ctypes import *
import ctypes


class vehicle_local_position_groundtruth(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("ref_timestamp", c_uint64),
		("ref_lat", c_double),
		("ref_lon", c_double),
		("x", c_float),
		("y", c_float),
		("z", c_float),
		("delta_xy", c_float * 2),
		("delta_z", c_float),
		("vx", c_float),
		("vy", c_float),
		("vz", c_float),
		("z_deriv", c_float),
		("delta_vxy", c_float * 2),
		("delta_vz", c_float),
		("ax", c_float),
		("ay", c_float),
		("az", c_float),
		("heading", c_float),
		("heading_var", c_float),
		("unaided_heading", c_float),
		("delta_heading", c_float),
		("tilt_var", c_float),
		("ref_alt", c_float),
		("dist_bottom", c_float),
		("dist_bottom_var", c_float),
		("delta_dist_bottom", c_float),
		("eph", c_float),
		("epv", c_float),
		("evh", c_float),
		("evv", c_float),
		("vxy_max", c_float),
		("vz_max", c_float),
		("hagl_min", c_float),
		("hagl_max_z", c_float),
		("hagl_max_xy", c_float),
		("xy_valid", c_bool),
		("z_valid", c_bool),
		("v_xy_valid", c_bool),
		("v_z_valid", c_bool),
		("xy_reset_counter", c_uint8),
		("z_reset_counter", c_uint8),
		("vxy_reset_counter", c_uint8),
		("vz_reset_counter", c_uint8),
		("heading_reset_counter", c_uint8),
		("heading_good_for_control", c_bool),
		("xy_global", c_bool),
		("z_global", c_bool),
		("dist_bottom_valid", c_bool),
		("dist_bottom_reset_counter", c_uint8),
		("dist_bottom_sensor_bitfield", c_uint8),
		("dead_reckoning", c_bool)
	]
TopicStruct = vehicle_local_position_groundtruth