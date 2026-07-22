from ctypes import *
import ctypes


class sensor_combined(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("gyro_rad", c_float * 3),
		("gyro_integral_dt", c_uint32),
		("accelerometer_timestamp_relative", c_int32),
		("accelerometer_m_s2", c_float * 3),
		("accelerometer_integral_dt", c_uint32),
		("accelerometer_clipping", c_uint8),
		("gyro_clipping", c_uint8),
		("accel_calibration_count", c_uint8),
		("gyro_calibration_count", c_uint8)
	]
TopicStruct = sensor_combined