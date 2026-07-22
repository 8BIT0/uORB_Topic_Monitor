from ctypes import *
import ctypes


class telemetry_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("data_rate", c_float),
		("rate_multiplier", c_float),
		("tx_rate_avg", c_float),
		("tx_error_rate_avg", c_float),
		("tx_message_count", c_uint32),
		("tx_buffer_overruns", c_uint32),
		("rx_rate_avg", c_float),
		("rx_message_count", c_uint32),
		("rx_message_lost_count", c_uint32),
		("rx_buffer_overruns", c_uint32),
		("rx_parse_errors", c_uint32),
		("rx_packet_drop_count", c_uint32),
		("rx_message_lost_rate", c_float),
		("type", c_uint8),
		("mode", c_uint8),
		("flow_control", c_bool),
		("forwarding", c_bool),
		("mavlink_v2", c_bool),
		("ftp", c_bool),
		("streams", c_uint8),
		("heartbeat_type_antenna_tracker", c_bool),
		("heartbeat_type_gcs", c_bool),
		("heartbeat_type_onboard_controller", c_bool),
		("heartbeat_type_gimbal", c_bool),
		("heartbeat_type_adsb", c_bool),
		("heartbeat_type_flarm", c_bool),
		("heartbeat_type_camera", c_bool),
		("heartbeat_type_parachute", c_bool),
		("heartbeat_type_open_drone_id", c_bool),
		("heartbeat_component_telemetry_radio", c_bool),
		("heartbeat_component_log", c_bool),
		("heartbeat_component_osd", c_bool),
		("heartbeat_component_vio", c_bool),
		("heartbeat_component_pairing_manager", c_bool),
		("heartbeat_component_udp_bridge", c_bool),
		("heartbeat_component_uart_bridge", c_bool),
		("open_drone_id_system_healthy", c_bool),
		("parachute_system_healthy", c_bool),
		("_padding0", c_uint8 * 3)
	]
TopicStruct = telemetry_status