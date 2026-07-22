from ctypes import *
import ctypes


class estimator_sensor_bias(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("gyro_device_id", c_uint32),
		("gyro_bias", c_float * 3),
		("gyro_bias_limit", c_float),
		("gyro_bias_variance", c_float * 3),
		("accel_device_id", c_uint32),
		("accel_bias", c_float * 3),
		("accel_bias_limit", c_float),
		("accel_bias_variance", c_float * 3),
		("mag_device_id", c_uint32),
		("mag_bias", c_float * 3),
		("mag_bias_limit", c_float),
		("mag_bias_variance", c_float * 3),
		("gyro_bias_valid", c_bool),
		("gyro_bias_stable", c_bool),
		("accel_bias_valid", c_bool),
		("accel_bias_stable", c_bool),
		("mag_bias_valid", c_bool),
		("mag_bias_stable", c_bool),
		("_padding0", c_uint8 * 2)
	]
TopicStruct = estimator_sensor_bias