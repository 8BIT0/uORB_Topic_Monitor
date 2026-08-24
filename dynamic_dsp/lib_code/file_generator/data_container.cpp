#include "data_container.h"
#include <sys/stat.h>
#include <sstream>
#include <fstream>

DataContainer::DataContainer(std::string folder_path, stream_t compress_stream, stream_t decode_stream) :
                formater(folder_path),
                _compress_stream(compress_stream),
                _decode_stream(decode_stream) {
    heatshrink_decoder_reset(&_hsd);
    _decode_stream.p_buf[0] = 0;
}

DataContainer::~DataContainer() {
    _orb_ids.clear();
    _orb_ids_dependencies.clear();
    heatshrink_decoder_reset(&_hsd);
}

bool DataContainer::Uncompress_Single(uint16_t topic_id, const char* topic_name) {
    int data_offset = 0;
    int field_length = 0;
    std::vector<field_t> field_list;

    /* clear decode stream */
    if ((_decode_stream.p_buf == nullptr) || (_decode_stream.capacity == 0)) {
        printf("[ Data Container ] decode stream error\n");
        return false;
    }

    if (!readUntilFormat(topic_id)) {
        printf("[ Data Container ] failed to get ourb format\n");
        return false;
    }

    field_list.clear();

// #ifdef SHOW_TOPIC_DETIAL
    if (topic_name) {
        printf(" ---- %s ----\n", topic_name);
    }
// #endif

    while (readNextField(field_length)) {
        const char *c_type = get_c_type(_decode_stream.p_buf[0]);
        
        int array_idx = -1;
        int field_name_idx = -1;
    
        for (int field_idx = 0; field_idx < field_length; ++field_idx) {
            if (_decode_stream.p_buf[field_idx] == '[') {
                array_idx = field_idx + 1;
            } else if (_decode_stream.p_buf[field_idx] == ' ') {
                field_name_idx = field_idx + 1;
                break;
            }
        }

        int array_size = 1;

        if (array_idx >= 0) {
            array_size = strtol(reinterpret_cast<const char *>(_decode_stream.p_buf + array_idx), nullptr, 10);
        }

        const char *field_name = reinterpret_cast<const char *>(_decode_stream.p_buf + field_name_idx);

        if (c_type) { // built-in type
            field_t field;

            field.name = std::string(field_name);
            field.type = std::string(c_type);
            field.array_size = array_size;

            field_list.push_back(field);

#ifdef SHOW_TOPIC_DETIAL
            printf("\tf:%s{t:%s a:%d}: \n", field_name, c_type, array_size);
#endif

            for (int i = 0; i < array_size; ++i) {
                if (strcmp(c_type, "int8_t") == 0) {
                    data_offset += sizeof(int8_t);
                } else if (strcmp(c_type, "int16_t")  == 0) {
                    data_offset += sizeof(int16_t);
                } else if (strcmp(c_type, "int32_t")  == 0) {
                    data_offset += sizeof(int32_t);
                } else if (strcmp(c_type, "int64_t")  == 0) {
                    data_offset += sizeof(int64_t);
                } else if (strcmp(c_type, "uint8_t")  == 0) {
                    data_offset += sizeof(uint8_t);
                } else if (strcmp(c_type, "uint16_t") == 0) {
                    data_offset += sizeof(uint16_t);
                } else if (strcmp(c_type, "uint32_t") == 0) {
                    data_offset += sizeof(uint32_t);
                } else if (strcmp(c_type, "uint64_t") == 0) {
                    data_offset += sizeof(uint64_t);
                } else if (strcmp(c_type, "float")    == 0) {
                    data_offset += sizeof(float);
                } else if (strcmp(c_type, "double")   == 0) {
                    data_offset += sizeof(double);
                } else if (strcmp(c_type, "bool")     == 0) {
                    data_offset += sizeof(bool);
                } else if (strcmp(c_type, "char")     == 0) {
                    data_offset += sizeof(char);
                } else {
                    printf(" unknown type: %s", c_type);
                    return false;
                }
            }
        
        } else {
            // printf("[ Data Container ] can not uncompress field by topic id %d\n", topic_id);
        }
    }

    /* create python topic message definition script */
    if (!format(topic_name, field_list))
        return false;

#ifdef SHOW_TOPIC_DETIAL
    printf("\n");
#endif

    return true;
}

DataContainer::State DataContainer::readMore() {
    if (_state == State::Complete || _state == State::Failure) {
        return _state;
    }

    /* check decode stream available space */
    if (_decode_stream.length == _decode_stream.capacity) {
        /* decode buffer too small */
        printf("[ Data Container ] decode buffer too small\n");
        _state = State::Failure;
        return _state;
    }

    /* check compress data and compress size */
    if ((_compress_stream.p_buf == nullptr) || (_compress_stream.capacity == 0)) {
        printf("[ Data Container ] compress buffer or size error\n");
        _state = State::Failure;
        return _state;
    }

  	if ((_decode_stream.length == 0) && (_compress_stream.length == _compress_stream.capacity)) {
        _state = State::Complete;
		return _state;
	}

    const unsigned max_num_iterations = 5; // Safeguard, we're not expected to do more than a few iterations

    for (unsigned iteration = 0; iteration < max_num_iterations; ++iteration) {
        switch (_state) {
            case State::ReadOrbIDs: {
                int num_orb_ids = _decode_stream.p_buf[0];
                const unsigned orb_ids_size = 1 + num_orb_ids * sizeof(uint16_t);

                if (_decode_stream.length > orb_ids_size) {
                    int num_dependent_orb_ids = _decode_stream.p_buf[orb_ids_size];
                    const unsigned orb_ids_dependent_size = 1 + num_dependent_orb_ids * sizeof(uint16_t);

                    if (_decode_stream.length >= orb_ids_size + orb_ids_dependent_size) {

                        uint16_t orb_id;
                        _state = State::ReadingFormat;
                        _format_length = 0;

                        _orb_ids.clear();

                        for (int i = 0; i < num_orb_ids; ++i) {
                            memcpy(&orb_id, &_decode_stream.p_buf[1 + sizeof(uint16_t) * i], sizeof(uint16_t));
                            _orb_ids.push_back(orb_id);
                        }
                        
                        _orb_ids_dependencies.clear();

                        for (int i = 0; i < num_dependent_orb_ids; ++i) {
                            memcpy(&orb_id, &_decode_stream.p_buf[orb_ids_size + 1 + sizeof(uint16_t) * i], sizeof(uint16_t));
                            _orb_ids_dependencies.push_back(orb_id);
                        }
                        
                        memmove(_decode_stream.p_buf, _decode_stream.p_buf + orb_ids_size + orb_ids_dependent_size,
                                _decode_stream.length - orb_ids_size - orb_ids_dependent_size);
                        _decode_stream.length -= orb_ids_size + orb_ids_dependent_size;

                        return State::ReadOrbIDs;
                    }
                }

                if (_decode_stream.length == _decode_stream.capacity) {
                    _state = State::Failure;
                    printf("[ Data Container ] decode buffer too small\n");
                    return _state;
                }

                break;
            }

            case State::ReadingFormat: {
                const bool got_new_data = _format_length < _decode_stream.length;

                for (; _format_length < _decode_stream.length; ++_format_length) {
                    if (_decode_stream.p_buf[_format_length] == '\0') {
                        _state = State::FormatComplete;
                        return _state;
                    }
                }

                if (got_new_data) {
                    return _state;
                }
                break;
            }

            case State::FormatComplete: {
                if (_format_length != 0) {
                    printf("[ Data Container ] Invalid API calls\n"); // Missing call to clearFormatFromBuffer or clearFormatAndRestoreLeftover
                    _state = State::Failure;
                    return _state;
                }

                _state = State::ReadOrbIDs;
                break;
            }

            case State::Failure:
            case State::Complete:
            default: return _state;
        }

        /* Decompress more data */
        size_t count = 0;

        if (heatshrink_decoder_sink(&_hsd, &_compress_stream.p_buf[_compress_stream.length], \
                                    (_compress_stream.capacity - _compress_stream.length), &count) < 0) {
            _state = State::Failure;
            return _state;
        }

        _compress_stream.length += count;

        if (_compress_stream.length == _compress_stream.capacity) {
            const HSD_finish_res fres = heatshrink_decoder_finish(&_hsd);

            if (fres != HSDR_FINISH_MORE && fres != HSDR_FINISH_DONE) {
                _state = State::Failure;
                return _state;
            }
        }

        const HSD_poll_res pres = heatshrink_decoder_poll(&_hsd, &_decode_stream.p_buf[_decode_stream.length], \
                                                          (_decode_stream.capacity - _decode_stream.length), &count);

        _decode_stream.length += count;

        if (HSDR_POLL_EMPTY != pres && HSDR_POLL_MORE != pres) {
            _state = State::Failure;
            return _state;
        }

		if (_compress_stream.length == _compress_stream.capacity) {
			const HSD_finish_res fres = heatshrink_decoder_finish(&_hsd);

			if (HSDR_FINISH_DONE != fres && HSDR_FINISH_MORE != fres) {
				_state = State::Failure;
				return _state;
			}
		}

    }

	// Not expected to get here
	printf("[ Data Container ] logic error\n");
	_state = State::Failure;
	return _state;
}

bool DataContainer::readUntilFormat(uint16_t topic_id) {
    bool done = false;
    bool found_format = false;

    while (!done && !found_format) {
		switch (readMore()) {
            case State::ReadOrbIDs: {
                for (uint16_t i = 0; i < _orb_ids.size(); i ++) {
                    if (_orb_ids[i] == topic_id) {
                        found_format = true;
                        break;
                    }
                }

                break;
            }

            case State::ReadingFormat:
            case State::FormatComplete: clearFormatFromBuffer(); break;

            case State::Complete: printf("[ Data Container ] Complete\n"); done = true; break;
            case State::Failure:  printf("[ Data Container ] Failure\n"); done = true; break;
            
            default: break;
		}
    }

    return found_format;
}

bool DataContainer::readNextField(int &field_length) {
    if (field_length > 0) {
        // Move left-over part to beginning
        ++ field_length; // include null
        memmove(_decode_stream.p_buf, _decode_stream.p_buf + field_length, _decode_stream.length - field_length);
        _decode_stream.length -= field_length;
        _format_length -= field_length;
    }

    auto findFieldEnd = [&]() {
        // Find ';'
        bool found = false;

        for (field_length = 0; field_length < (int)_format_length; ++field_length) {
            if (_decode_stream.p_buf[field_length] == ';') {
                _decode_stream.p_buf[field_length] = '\0';
                found = true;
                break;
            }
        }

        return found;
    };

	// We might still have a field in the buffer
    if (findFieldEnd())
        return true;

    bool done = false;
    bool ret = false;

    while (!done) {
        switch (readMore()) {
        case State::ReadingFormat:
            if (findFieldEnd()) {
                ret = true;
                done = true;
            }

            break;

        case State::FormatComplete: {
                ret = findFieldEnd(); // Expected to return true here
                done = true;
                break;
            }

        case State::ReadOrbIDs: // Arrived at the next format -> we're done
        case State::Complete:
        case State::Failure:
            done = true;
            break;
        }
    }

    return ret;
}

void DataContainer::clearFormatFromBuffer() {
	if (_state == State::FormatComplete) {
		++_format_length; // Include null char
		memmove(_decode_stream.p_buf, _decode_stream.p_buf + _format_length, _decode_stream.length - _format_length);
		_decode_stream.length -= _format_length;
	} else {
		// Full buffer is occupied with format
		_decode_stream.length = 0;
	}

	_format_length = 0;
}

