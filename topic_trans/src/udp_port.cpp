#include "udp_port.h"

udp_port::udp_port(int send_port, int recv_port, std::string dst_ip) {
    if (!dst_ip.empty()) {
        _net_ip = inet_addr(dst_ip.c_str());
        _ip_addr_str = dst_ip;
    }

    memset(&_dst_addr, 0, sizeof(struct sockaddr_in));
    _send_port = send_port;
    _recv_port = recv_port;
}

bool udp_port::init() {
    if ((_send_port < 0) || (_recv_port < 0)) {
        printf("[ UDP port ] port error: tx: %d / rx: %d\n", _send_port, _recv_port);
        return false;
    }

    if (_ip_addr_str.empty() || (_net_ip == INADDR_NONE)) {
        printf("[ UDP port ] ip addr error\n");
        return false;
    }

    printf("[ UDP port ] send %s : %d\n", _ip_addr_str.c_str(), _send_port);
    printf("[ UDP port ] recv %s : %d\n", _ip_addr_str.c_str(), _recv_port);

    _send_fd = socket(AF_INET, SOCK_DGRAM, 0);
    if (_send_fd < 0) {
        printf("[ UDP port ] send socket failed\n");
        return false;
    }

    _dst_addr.sin_family = AF_INET;
    _dst_addr.sin_port = htons(_send_port);
    _dst_addr.sin_addr.s_addr = _net_ip;

    _recv_fd = socket(AF_INET, SOCK_DGRAM, 0);
    if (_recv_fd < 0) {
        printf("[ UDP port ] send socket failed\n");
        return false;
    }

    _rec_addr.sin_family = AF_INET;
    _rec_addr.sin_port = htons(_recv_port);
    _rec_addr.sin_addr.s_addr = _net_ip;
    if (::bind(_recv_fd, (sockaddr *)&_rec_addr, sizeof(_rec_addr)) < 0) {
        printf("[ UDP port ] bind recv port failed \n");
        close();
        return false;
    }

    return true;
}

ssize_t udp_port::send(uint8_t *data, size_t size) {
    if ((data == nullptr) || (size == 0) || (_send_port < 0) || !is_net_ip_valid())
        return -1;

    return sendto(_send_fd, data, size, 0, \
                  (struct sockaddr*)&_dst_addr, \
                  sizeof(struct sockaddr_in));
}

ssize_t udp_port::recv(uint8_t *data, size_t size) {
    struct sockaddr_in client_addr{};
    socklen_t client_len = sizeof(client_addr);

    if ((data == nullptr) || (size == 0) || (_recv_port < 0) || !is_net_ip_valid())
        return -1;

    ssize_t rec_len = recvfrom(_recv_fd, data, (size - 1), MSG_DONTWAIT, \
                               (struct sockaddr*)&client_addr,
                               &client_len);
    
    /* compare client addr with _dst_addr */
    if ((rec_len > 0) && (memcmp(&client_addr.sin_addr, &_dst_addr.sin_addr, sizeof(in_addr)) != 0)) {

        char client_ip[INET_ADDRSTRLEN];
        char dst_ip[INET_ADDRSTRLEN];
        
        inet_ntop(AF_INET, &client_addr.sin_addr, client_ip, INET_ADDRSTRLEN);
        inet_ntop(AF_INET, &_dst_addr.sin_addr, dst_ip, INET_ADDRSTRLEN);
        
        printf("[ UDP port ] ip unmatch client: %s ---- destination: %s\n", client_ip, dst_ip);
        return -1;
    }

    return rec_len;
}


