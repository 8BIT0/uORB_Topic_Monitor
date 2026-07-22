from ctypes import *
import ctypes


class system_power(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("voltage5v_v", c_float),
		("voltage_payload_v", c_float),
		("sensors3v3", c_float * 4),
		("sensors3v3_valid", c_uint8),
		("usb_connected", c_uint8),
		("brick_valid", c_uint8),
		("usb_valid", c_uint8),
		("servo_valid", c_uint8),
		("periph_5v_oc", c_uint8),
		("hipower_5v_oc", c_uint8),
		("comp_5v_valid", c_uint8),
		("can1_gps1_5v_valid", c_uint8),
		("payload_v_valid", c_uint8),
		("_padding0", c_uint8 * 6)
	]
TopicStruct = system_power