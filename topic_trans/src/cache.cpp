#include "cache.h"

using namespace cache;

monitor::monitor(uint8_t page_num, size_t page_size) :
    _page_num(page_num), 
    _page_size(page_size) {
    _init = true;

    if (page_num * page_size == 0) {
        _init = false;
        return;
    }

    _cache_mem = new uint8_t [page_num * page_size];
    
    if (_cache_mem == nullptr) {
        _init = false;
        return;
    }

    /* create monitor object */
    _monitor_obj = new monitor_obj[page_num];
    if (_monitor_obj == nullptr) {
        _init = false;
        delete [] _cache_mem;
        _cache_mem = nullptr;
        return;
    }

    for (uint8_t i = 0; i < page_num; i ++) {
        uint8_t *buf_addr = (i * page_size) + _cache_mem;
        
        if (!_monitor_obj[i].init(buf_addr, page_size)) {
            _init = false;
            delete [] _cache_mem;
            delete [] _monitor_obj;

            _cache_mem = nullptr;
            _monitor_obj = nullptr;

            break;
        }
    }
}

monitor::~monitor() {
    if (_cache_mem != nullptr) {
        delete [] _cache_mem;
        _cache_mem = nullptr;
    }

    if (_monitor_obj != nullptr) {
        delete [] _monitor_obj;
        _monitor_obj = nullptr;
    }
}

void monitor::write(uint8_t *p_data, size_t size) {
    if (!_init || (p_data == nullptr) || (size == 0))
        return;

    uint8_t lst_index = 0;

    while (true) {
        if (!_monitor_obj[_inuse_obj].update(p_data, size)) {
            /* check current cache dumpable */
            if ((_monitor_obj[_inuse_obj].size() > 0) && (_dump_obj == nullptr))
                _dump_obj = &_monitor_obj[_inuse_obj];

            lst_index = _inuse_obj;

            /* current monitor object full or update failed */
            /* update monitor object index */
            _inuse_obj ++;
            _inuse_obj %= _page_num;
        } else
            break;
    }
}

/* optimize: need spin lock */
size_t monitor::dump_to(uint8_t *p_buf, size_t buf_size) {
    size_t dump_size = 0;

    if (!_init || (_dump_obj == nullptr) || (p_buf == nullptr) ||(buf_size == 0))
        return 0;

    dump_size = _dump_obj->dump_all(p_buf, buf_size);
    _dump_obj = nullptr;

    return dump_size;
}
