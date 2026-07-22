#pragma once

#ifndef __SHARE_MEM_OPR_H
#define __SHARE_MEM_OPR_H

#include <stdbool.h>
#include <string.h>
#include <cstdint>
#include <cstdio>
#include "gen_def.h"

class share_mem_opr {
public:
    share_mem_opr();
    ~share_mem_opr();

    bool open_dev();
    bool close_dev();

    uint32_t get_total_mem_size() { return _req_size; }
    uint32_t get_single_sec_size() { return _single_sec_size; }
    uint8_t *get_mem_ptr() { return _mem_ptr; }
    uint8_t get_sec_num() { return _sec_num; }
    uint8_t *get_sec_addr(uint8_t index);
    stream_t get_compress_stream();
    uint16_t get_topic_sum() { return _topic_sum; }
    const char *get_topic_name(uint16_t topic_index);

private:

    bool _init{false};
    int8_t _sec_num{-1};
    uint16_t _topic_sum{0};
    uint32_t _req_size{0};
    uint32_t _compress_size{0};
    uint32_t _single_sec_size{0};
    uint8_t *_mem_ptr{nullptr};
    int _share_mem_fd{-1};
};

#endif

