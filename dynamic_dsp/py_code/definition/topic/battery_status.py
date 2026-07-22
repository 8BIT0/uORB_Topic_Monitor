from ctypes import *
import ctypes


class battery_status(Structure):

	_pack_ = 1

	_fields_ = [
		("timestamp", c_uint64),
		("voltage_v", c_float),
		("current_a", c_float),
		("current_average_a", c_float),
		("discharged_mah", c_float),
		("remaining", c_float),
		("scale", c_float),
		("time_remaining_s", c_float),
		("temperature", c_float),
		("voltage_cell_v", c_float * 14),
		("max_cell_voltage_delta", c_float),
		("full_charge_capacity_wh", c_float),
		("remaining_capacity_wh", c_float),
		("nominal_voltage", c_float),
		("internal_resistance_estimate", c_float),
		("ocv_estimate", c_float),
		("ocv_estimate_filtered", c_float),
		("volt_based_soc_estimate", c_float),
		("voltage_prediction", c_float),
		("prediction_error", c_float),
		("estimation_covariance_norm", c_float),
		("capacity", c_uint16),
		("cycle_count", c_uint16),
		("average_time_to_empty", c_uint16),
		("manufacture_date", c_uint16),
		("state_of_health", c_uint16),
		("max_error", c_uint16),
		("interface_error", c_uint16),
		("faults", c_uint16),
		("over_discharge_count", c_uint16),
		("connected", c_bool),
		("cell_count", c_uint8),
		("source", c_uint8),
		("priority", c_uint8),
		("id", c_uint8),
		("is_powering_off", c_bool),
		("is_required", c_bool),
		("warning", c_uint8),
		("_padding0", c_uint8 * 2)
	]
TopicStruct = battery_status