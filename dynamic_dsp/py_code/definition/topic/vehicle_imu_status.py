from ctypes import *
import ctypes


class vehicle_imu_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("accel_device_id", c_uint32),
		("gyro_device_id", c_uint32),
		("accel_clipping", c_uint32 * 3),
		("gyro_clipping", c_uint32 * 3),
		("accel_error_count", c_uint32),
		("gyro_error_count", c_uint32),
		("accel_rate_hz", c_float),
		("gyro_rate_hz", c_float),
		("accel_raw_rate_hz", c_float),
		("gyro_raw_rate_hz", c_float),
		("accel_vibration_metric", c_float),
		("gyro_vibration_metric", c_float),
		("delta_angle_coning_metric", c_float),
		("mean_accel", c_float * 3),
		("mean_gyro", c_float * 3),
		("var_accel", c_float * 3),
		("var_gyro", c_float * 3),
		("temperature_accel", c_float),
		("temperature_gyro", c_float),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = vehicle_imu_status