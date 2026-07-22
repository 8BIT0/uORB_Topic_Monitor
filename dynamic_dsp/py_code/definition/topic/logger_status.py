from ctypes import *
import ctypes


class logger_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("total_written_kb", c_float),
		("write_rate_kb_s", c_float),
		("dropouts", c_uint32),
		("message_gaps", c_uint32),
		("buffer_used_bytes", c_uint32),
		("buffer_size_bytes", c_uint32),
		("type", c_uint8),
		("backend", c_uint8),
		("is_logging", c_bool),
		("num_messages", c_uint8),
		("_padding0", c_uint8 * 4)
	]
TopicStruct = logger_status