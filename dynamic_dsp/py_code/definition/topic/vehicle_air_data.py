from ctypes import *
import ctypes


class vehicle_air_data(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("baro_device_id", c_uint32),
		("baro_alt_meter", c_float),
		("baro_pressure_pa", c_float),
		("ambient_temperature", c_float),
		("rho", c_float),
		("temperature_source", c_uint8),
		("calibration_count", c_uint8),
		("_padding0", c_uint8 * 2)
	]
TopicStruct = vehicle_air_data