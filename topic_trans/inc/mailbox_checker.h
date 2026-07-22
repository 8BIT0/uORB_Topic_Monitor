#pragma once

#ifndef __MAILBOX_CHECKER_H
#define __MAILBOX_CHECKER_H

#include <map>
#include <pthread.h>
#include "gen_def.h"
#include <unistd.h>
#include "statistic.h"
#include "cache.h"

class mailbox_checker {
public:
    mailbox_checker(uint16_t topic_sum, uint8_t sec_sum, uint8_t *s_sec_addr, size_t sec_size);
    ~mailbox_checker();

    void set_cache_ins(cache::monitor *ins) {
        if (ins == nullptr)
            return;

        _monitor_ins = ins;
    }

    bool create_thread();

    bool destroy_thread();

private:
    static void* entry(void *arg);

    void run();

    void check_update();

    void update_map(share_data_header_t *header);

    pthread_t _thread;

    uint8_t _update_reg_list_size{0};

    uint8_t *_update_reg_list{nullptr};

    static uint8_t _sec_sum;
    
    static size_t _sec_size;
    
    uint8_t *_p_sec{nullptr};

    bool _running{false};

    std::map<uint16_t, statistic*> _statistic_map;

    cache::monitor *_monitor_ins{nullptr};
};


#endif

