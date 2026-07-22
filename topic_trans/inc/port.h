#pragma once

#ifndef __PORT_H
#define __PORT_H

#include <stdbool.h>
#include <stdint.h>
#include <string.h>
#include <cstring>

class port {
public:
    port() = default;
    ~port() = default;

    virtual bool init()   { return false; }
    virtual bool open()   { return false; }
    virtual bool close()  { return false; }
    virtual ssize_t send(uint8_t *data, size_t size) { return 0; }
    virtual ssize_t recv(uint8_t *data, size_t size) { return 0; }
};

#endif
