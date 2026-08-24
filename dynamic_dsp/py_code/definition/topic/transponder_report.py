from ctypes import *
import ctypes


class transponder_report(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("lat", c_double),
		("lon", c_double),
		("icao_address", c_uint32),
		("altitude", c_float),
		("heading", c_float),
		("hor_velocity", c_float),
		("ver_velocity", c_float),
		("flags", c_uint16),
		("squawk", c_uint16),
		("altitude_type", c_uint8),
		("callsign", c_char * 9),
		("emitter_type", c_uint8),
		("tslc", c_uint8),
		("uas_id", c_uint8 * 18),
		("_padding0", c_uint8 * 2)
	]
TopicStruct = transponder_report