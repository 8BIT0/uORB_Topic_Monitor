#include "transmit.h"
#include <unistd.h>

transmit::transmit(port *port_ptr) {
    if (port_ptr != nullptr) {
        _port_ins = port_ptr;

        _init = _port_ins->init();
        if (!_init)
            printf("[ Transmit ] port init failed\n");
    }

    if (pthread_create(&_recv_thread, nullptr, transmit::entry, this) < 0) {
        printf("[ transmit ] create receive thread failed\n");
    } else
        _running = true;

    memset(_rec_buf, 0, REC_BUF_SIZE);
}

transmit::~transmit() {
    _port_ins = nullptr;

    /* kill receive thread */
    if (_running) {
        pthread_join(_recv_thread, nullptr);
        _recv_thread = 0;
    }
}

void transmit::send(uint8_t *data, size_t size) {
    if ((data == nullptr) || (size == 0) || (_port_ins == nullptr) || !_init)
        return;

    if (_port_ins->send(data, size) <= 0)
        printf("[ Transmit ] failed\n");
}

ssize_t transmit::recv(uint8_t *data, size_t size) {
    if ((data == nullptr) || (size == 0) || (_port_ins == nullptr) || !_init)
        return 0;

    return _port_ins->recv(data, size);
}

/* developing */
transmit::parse_state transmit::parse(uint8_t *data, size_t size, void *arg) {
    (void)arg;
    frame_t rec_frame{};

    if ((data == nullptr) || (size == 0) || (_port_ins == nullptr) || !_init || (size != frame_t::len()))
        return transmit::parse_state::Parse_None;

    memset(&rec_frame, 0, sizeof(frame_t));
    memcpy(&rec_frame, data, frame_t::len());

    if ((!rec_frame.is_valid()) || \
        (static_cast<transmit::parse_state>(rec_frame.func_id) > transmit::parse_state::Request_HeatShrink_Wait_Ack) || \
        (static_cast<transmit::parse_state>(rec_frame.func_id) < transmit::parse_state::Parse_Failed))
        return transmit::parse_state::Parse_Failed;

    return static_cast<transmit::parse_state>(rec_frame.func_id);
}

void* transmit::entry(void *arg) {
    transmit *ins = reinterpret_cast<transmit *>(arg);

    printf("[ transmit ] create receive thread\n");
    while (ins != nullptr) {
        ssize_t rec_size = ins->recv(ins->_rec_buf, REC_BUF_SIZE);

        if (rec_size > 0) {
            ins->_req_state = ins->parse(ins->_rec_buf, rec_size, nullptr);
            ins->_rec_update = true;
        }

        usleep(1000);
    }
    
    return arg;
}
