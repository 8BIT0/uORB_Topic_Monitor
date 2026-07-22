#include "lib_main.h"

bool dc_uncompress_single(const char* folder_path, uint16_t topic_id, const char* topic_name, stream_t compress_stream) {
    stream_t decode_stream;
    uint8_t decode_buf[128];

    if ((folder_path == nullptr) || (topic_name == nullptr))
        return false;

    if ((compress_stream.p_buf == nullptr) || (compress_stream.capacity == 0)) {
        printf("[ Lib ] compress stream error\n");
        return false;
    }

    memset(decode_buf, 0, sizeof(decode_buf));
    decode_stream.capacity = sizeof(decode_buf);
    decode_stream.length = 0;
    decode_stream.p_buf = decode_buf;

    compress_stream.length = 0;

    DataContainer *ins = new DataContainer(std::string(folder_path), compress_stream, decode_stream); 

    if (ins == nullptr) {
        printf("[ Lib ] create obj failed\n");
        return false;
    }

    bool ret = ins->Uncompress_Single(topic_id, topic_name);
    delete ins;

    return ret;
}


