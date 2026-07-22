#pragma once

#ifndef __UDP_PORT_H
#define __UDP_PORT_H

#include <sys/socket.h>
#include <netinet/in.h>   // sockaddr_in、htons、INADDR_ANY
#include <arpa/inet.h>    // inet_addr / inet_pton
#include <unistd.h>       // close
#include <string>
#include "port.h"

class udp_port : public port {
public:
    udp_port(int send_port, int recv_port, std::string dst_ip);
    ~udp_port() = default;

    bool init() override;

    bool open() override { return true; }

    bool close() override {
        if (_recv_fd >= 0) {
            ::close(_recv_fd);
            _recv_fd = -1;
        }

        if (_send_fd >= 0) {
            ::close(_send_fd);
            _send_fd = -1;
        }

        return true;
    }

    ssize_t send(uint8_t *data, size_t size) override;
    
    ssize_t recv(uint8_t *data, size_t size) override;

private:
    bool is_net_ip_valid() {
        if (_net_ip == INADDR_NONE)
            return false;

        return true;
    }

    int _send_fd{-1};

    int _recv_fd{-1};

    int _send_port{-1};
    
    int _recv_port{-1};

    std::string _ip_addr_str;

    in_addr_t _net_ip{INADDR_NONE};

    struct sockaddr_in _dst_addr{};

    struct sockaddr_in _rec_addr{};
};

#endif
