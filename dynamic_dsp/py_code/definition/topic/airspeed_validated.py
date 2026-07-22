from ctypes import *
import ctypes


class airspeed_validated(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("indicated_airspeed_m_s", c_float),
		("calibrated_airspeed_m_s", c_float),
		("true_airspeed_m_s", c_float),
		("calibrated_ground_minus_wind_m_s", c_float),
		("calibraded_airspeed_synth_m_s", c_float),
		("airspeed_derivative_filtered", c_float),
		("throttle_filtered", c_float),
		("pitch_filtered", c_float),
		("airspeed_source", c_int8),
		("_padding0", c_uint8 * 7)
	]
TopicStruct = airspeed_validated