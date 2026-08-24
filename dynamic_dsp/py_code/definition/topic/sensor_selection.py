from ctypes import *
import ctypes


class sensor_selection(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("accel_device_id", c_uint32),
		("gyro_device_id", c_uint32)
	]
TopicStruct = sensor_selection