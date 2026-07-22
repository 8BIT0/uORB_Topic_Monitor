#pragma once

#include "data_container.h"

extern "C" {

bool dc_uncompress_single(const char* folder_path, uint16_t topic_id, const char* topic_name, stream_t compress_stream);

}

