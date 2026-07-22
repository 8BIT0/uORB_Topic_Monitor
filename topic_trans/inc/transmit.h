#pragma once

#ifndef __TRANSMIT_H
#define __TRANSMIT_H

#include <stdbool.h>
#include <string.h>
#include "udp_port.h"
#include <pthread.h>
#include "gen_def.h"

class transmit {
    #define FRAME_HEADER    0xAA
    #define REC_BUF_SIZE    (5 Kb)

public:
    enum class parse_state : int8_t {
        Parse_Failed                = -1,
        Parse_None                  = 0,
        Request_HeatShrink_Info     = 1,
        Ack_HeatShrink_Info         = 2,
        Request_Upload_HeatShrink   = 3,
        Request_HeatShrink_Ack      = 4,
        Request_HeatShrink_Wait_Ack = 5
    };

    typedef struct __attribute__((aligned(1))) _frame_t {
        public:
        uint8_t h_magic;
        uint8_t func_id;
        uint8_t param[64];
        uint16_t chk_sum;

        void fill(uint8_t id, uint8_t *p_param, uint8_t param_len) {
            uint8_t fill_size = sizeof(param);
            h_magic = FRAME_HEADER;
            func_id = id;
            memset(param, 0, fill_size);

            if ((p_param != nullptr) && (param_len != 0)) {
                fill_size = (fill_size < param_len) ? fill_size : param_len;
                memcpy(param, p_param, fill_size);
            }

            chk_sum = check_sum();
        }

        bool is_valid() {
            if ((h_magic != FRAME_HEADER) || (chk_sum != check_sum()))
                return false;

            return true;
        }
        
        static size_t len() { return sizeof(_frame_t); }

        private:
        uint16_t check_sum() {
            uint16_t chk = 0;

            chk = func_id;
            for (uint8_t i = 0; i < sizeof(param); i ++)
                chk += param[i];
            
            return chk;
        }

    } frame_t;

    transmit(port *port_ptr);
    ~transmit();

    void send(uint8_t *data, size_t size);

    bool updated() { return _rec_update; }

    parse_state get_req() { return _req_state; }

    void clear_req() {
        _req_state = parse_state::Parse_None;
        _rec_update = false;
    }

private:
    static void* entry(void *arg);
    
    ssize_t recv(uint8_t *data, size_t size);
    
    parse_state parse(uint8_t *data, size_t size, void *arg);

    pthread_t _recv_thread;

    port *_port_ins{nullptr};
    
    bool _running{false};

    bool _init{false};

    uint8_t _rec_buf[REC_BUF_SIZE];

    parse_state _req_state{parse_state::Parse_None};

    bool _rec_update{false};
};

#endif

