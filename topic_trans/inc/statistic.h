#pragma once

#ifndef __STATISTIC_H
#define __STATISTIC_H

#include <cstring>
#include <string>
#include <stdint.h>
#include "gen_def.h"

class statistic {
public:
    statistic(uint64_t ts, std::string name, uint16_t id) : 
        _first_pub_ts(ts),
        _name(name),
        _id(id) {
            _update_cnt ++;
        };
    ~statistic() = default;

    void update(const share_data_header_t *p_header) {
        float interval = 0;

        if ((p_header->id != _id) || (strcmp(p_header->o_name, _name.c_str()) != 0))
            return;

        _latest_pub_ts = p_header->ts;

        if (_last_pub_ts) {
            interval = (_latest_pub_ts - _last_pub_ts) / 1000000.0f;
            float freq = 1000 / interval;
            _pub_rate = static_cast<uint16_t>(freq);
        }

        _update_cnt ++;

        /* get average update frequence */
        interval = (_latest_pub_ts - _first_pub_ts) / 1000000.0f;
        if (static_cast<uint16_t>(interval)) {
            _avg_pub_rate = static_cast<uint16_t>(_update_cnt / interval);
        }

        _last_pub_ts = _latest_pub_ts;
    }

    uint16_t get_avg_pub_rate() { return _avg_pub_rate; }

    uint16_t get_pub_rate() { return _pub_rate; }

    size_t get_update_cnt() { return _update_cnt; }

private:
    std::string _name;
    uint16_t _id;

    uint64_t _first_pub_ts{0};

    uint64_t _latest_pub_ts{0};

    uint64_t _last_pub_ts{0};

    uint16_t _pub_rate{0};

    uint16_t _avg_pub_rate{0};

    size_t _update_cnt{0};
};

#endif

