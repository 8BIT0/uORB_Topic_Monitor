from ctypes import *
import ctypes


class ekf2_timestamps(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("airspeed_timestamp_rel", c_int16),
		("airspeed_validated_timestamp_rel", c_int16),
		("distance_sensor_timestamp_rel", c_int16),
		("optical_flow_timestamp_rel", c_int16),
		("vehicle_air_data_timestamp_rel", c_int16),
		("vehicle_magnetometer_timestamp_rel", c_int16),
		("visual_odometry_timestamp_rel", c_int16),
		("_padding0", c_uint8 * 2)
	]
TopicStruct = ekf2_timestamps