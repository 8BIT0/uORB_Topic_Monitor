from ctypes import *
import ctypes


class vehicle_gps_position(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("latitude_deg", c_double),
		("longitude_deg", c_double),
		("altitude_msl_m", c_double),
		("altitude_ellipsoid_m", c_double),
		("time_utc_usec", c_uint64),
		("device_id", c_uint32),
		("s_variance_m_s", c_float),
		("c_variance_rad", c_float),
		("eph", c_float),
		("epv", c_float),
		("hdop", c_float),
		("vdop", c_float),
		("noise_per_ms", c_int32),
		("jamming_indicator", c_int32),
		("vel_m_s", c_float),
		("vel_n_m_s", c_float),
		("vel_e_m_s", c_float),
		("vel_d_m_s", c_float),
		("cog_rad", c_float),
		("timestamp_time_relative", c_int32),
		("system_error", c_uint32),
		("heading", c_float),
		("heading_offset", c_float),
		("heading_accuracy", c_float),
		("rtcm_injection_rate", c_float),
		("antenna_offset_x", c_float),
		("antenna_offset_y", c_float),
		("antenna_offset_z", c_float),
		("automatic_gain_control", c_uint16),
		("fix_type", c_uint8),
		("jamming_state", c_uint8),
		("spoofing_state", c_uint8),
		("authentication_state", c_uint8),
		("vel_ned_valid", c_bool),
		("satellites_used", c_uint8),
		("selected_rtcm_instance", c_uint8),
		("rtcm_crc_failed", c_bool),
		("rtcm_msg_used", c_uint8),
		("_padding0", c_uint8)
	]
TopicStruct = vehicle_gps_position