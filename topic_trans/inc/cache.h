#pragma once

#ifndef __CACHE_H
#define __CACHE_H

#include <stdint.h>
#include <stdbool.h>
#include <cstring>
#include <string.h>
#include "gen_def.h"

namespace cache {
class monitor_obj {
public:
    monitor_obj() = default;
    ~monitor_obj() = default;

    bool init(uint8_t *addr, size_t capacity) {
        if ((addr == nullptr) || (capacity == 0))
            return false;
        
        _p_s_addr = addr;
        _p_e_addr = addr + capacity;
        _available_addr = addr;
        
        _cache_capacity = capacity;
        _available_size = capacity;

        return true;
    }

    void reset() {
        memset(_p_s_addr, 0, _cache_capacity);
        _available_addr = _p_s_addr;
        _available_size = _cache_capacity; 
        _dumping = false;
    }

    bool update(uint8_t *p_data, size_t update_size) {
        if ((p_data == nullptr) || (update_size == 0) || _dumping || (update_size > _available_size))
            return false;

        _available_size -= update_size;
        memcpy(_available_addr, p_data, update_size);
        _available_addr += update_size;

        return true;
    }

    size_t size() {
        return (_cache_capacity - _available_size);
    }

    size_t dump_all(uint8_t *buf, size_t buf_size) {
        size_t chache_size = size();
        
        if ((chache_size == 0) || (buf == nullptr) || (buf_size < chache_size)) {
            reset();
            return 0;
        }

        _dumping = true;

        memcpy(buf, _p_s_addr, buf_size);

        reset();
    
        return chache_size;
    }

private:
    uint8_t *_p_s_addr;
    uint8_t *_p_e_addr;
    size_t _cache_capacity;
    uint8_t *_available_addr;
    size_t _available_size;
    bool _dumping;
};

class monitor {
public:
    monitor(uint8_t page_num, size_t page_size);
    ~monitor();

    void write(uint8_t *p_data, size_t size);

    monitor_obj* can_dump() { return _dump_obj; }

    size_t dump_to(uint8_t *p_buf, size_t buf_size);

private:

    uint8_t *_cache_mem{nullptr};

    uint8_t _page_num{0};

    size_t _page_size{0};

    bool _init{false};

    monitor_obj *_monitor_obj{nullptr};

    uint8_t _inuse_obj{0};

    monitor_obj *_dump_obj{nullptr};
};
};

#endif

