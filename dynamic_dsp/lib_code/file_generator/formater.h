#pragma once

#ifndef __FORMATER_H
#define __FORMATER_H

#include <vector>
#include <string>
#include "gen_def.h"

#define PY_IMPORT {"from ctypes import *", \
                   "import ctypes"}

#define CLASS_FORMAT "class %s(Structure):"

#define PACK_SIZE "_pack_ = 1"

#define EXPORT_LINE "TopicStruct = "

class formater {
public:
    formater(std::string path);
    ~formater();

    bool format(const char *class_name, const std::vector<field_t> &fields);

private:
    std::string _path;

    std::string format_class_name(std::string class_name);

    std::string format_ctype_str(std::string c_type);

    void format_field(std::ofstream &stream, const std::vector<field_t> &fields);

    static bool check_dir(std::string dir);

    static bool create_dir(std::string path);
};

#endif

