#pragma once

#ifndef __DATA_CONTAINER_H
#define __DATA_CONTAINER_H

#include <string.h>
#include <typeinfo>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cstdlib>
#include "heatshrink_decoder.h"
#include "formater.h"

typedef struct {
    uint32_t capacity;
    uint32_t length;
    uint8_t *p_buf;
} stream_t;

/* decompress structure definition from raw compress binary data */
class DataContainer : public formater {
public:

    DataContainer(std::string folder_path, stream_t compress_stream, stream_t decode_stream);
    ~DataContainer();

    enum class State {
        ReadOrbIDs,
        ReadingFormat,
        FormatComplete,
        Failure,
        Complete
    };

    bool Uncompress_Single(uint16_t topic_id, const char* topic_name);

private:

    State readMore();

    bool readUntilFormat(uint16_t topic_id);

    bool readNextField(int &field_length);

    void clearFormatFromBuffer();

    const char *get_c_type(uint8_t short_type) {
        // this matches with the uorb type_map_short python data
        switch (short_type) {
            case 0x82: return "int8_t";
            case 0x83: return "int16_t";
            case 0x84: return "int32_t";
            case 0x85: return "int64_t";
            case 0x86: return "uint8_t";
            case 0x87: return "uint16_t";
            case 0x88: return "uint32_t";
            case 0x89: return "uint64_t";
            case 0x8a: return "float";
            case 0x8b: return "double";
            case 0x8c: return "bool";
            case 0x8d: return "char";
            default:   return nullptr;
        }

        return nullptr;
    }

    State _state{State::ReadOrbIDs};

    uint16_t _format_length{0};
    
    stream_t _compress_stream;
    stream_t _decode_stream;
    
    std::vector<uint16_t> _orb_ids;
    std::vector<uint16_t> _orb_ids_dependencies;

    heatshrink_decoder _hsd;
};

#endif
