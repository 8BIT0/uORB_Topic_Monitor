from ctypes import *
import ctypes


class gain_compression(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("compression_gains", c_float * 3),
		("spectral_damper_hpf", c_float * 3),
		("spectral_damper_out", c_float * 3),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = gain_compression