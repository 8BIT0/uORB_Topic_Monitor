from ctypes import *
import ctypes


class sensor_gyro_fft(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("device_id", c_uint32),
		("sensor_sample_rate_hz", c_float),
		("resolution_hz", c_float),
		("peak_frequencies_x", c_float * 3),
		("peak_frequencies_y", c_float * 3),
		("peak_frequencies_z", c_float * 3),
		("peak_snr_x", c_float * 3),
		("peak_snr_y", c_float * 3),
		("peak_snr_z", c_float * 3),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = sensor_gyro_fft