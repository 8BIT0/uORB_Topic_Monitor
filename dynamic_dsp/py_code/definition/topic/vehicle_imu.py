from ctypes import *
import ctypes


class vehicle_imu(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("accel_device_id", c_uint32),
		("gyro_device_id", c_uint32),
		("delta_angle", c_float * 3),
		("delta_velocity", c_float * 3),
		("delta_angle_dt", c_uint32),
		("delta_velocity_dt", c_uint32),
		("delta_angle_clipping", c_uint8),
		("delta_velocity_clipping", c_uint8),
		("accel_calibration_count", c_uint8),
		("gyro_calibration_count", c_uint8),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = vehicle_imu