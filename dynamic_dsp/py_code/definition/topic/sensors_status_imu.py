from ctypes import *
import ctypes


class sensors_status_imu(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("accel_device_id_primary", c_uint32),
		("accel_device_ids", c_uint32 * 4),
		("accel_inconsistency_m_s_s", c_float * 4),
		("gyro_device_id_primary", c_uint32),
		("gyro_device_ids", c_uint32 * 4),
		("gyro_inconsistency_rad_s", c_float * 4),
		("accel_healthy", c_bool * 4),
		("accel_priority", c_uint8 * 4),
		("gyro_healthy", c_bool * 4),
		("gyro_priority", c_uint8 * 4)
	]
TopicStruct = sensors_status_imu