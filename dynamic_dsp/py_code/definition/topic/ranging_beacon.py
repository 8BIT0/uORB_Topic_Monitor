from ctypes import *
import ctypes


class ranging_beacon(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("timestamp_sample", c_uint64),
		("lat", c_double),
		("lon", c_double),
		("range", c_float),
		("alt", c_float),
		("hacc", c_float),
		("vacc", c_float),
		("range_accuracy", c_float),
		("carrier_freq", c_uint16),
		("beacon_id", c_uint8),
		("alt_type", c_uint8),
		("sequence_nr", c_uint8),
		("status", c_uint8),
		("_padding0", c_uint8 * 6)
	]
TopicStruct = ranging_beacon