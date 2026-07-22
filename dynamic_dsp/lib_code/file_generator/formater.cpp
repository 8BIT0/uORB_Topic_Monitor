#include "formater.h"
#include <sys/stat.h>
#include <cstring>
#include <fstream>
#include <sstream>

formater::formater(std::string path) {
    _path = path;
}

formater::~formater() {
}

bool formater::format(const char *class_name, const std::vector<field_t> &fields) {
    if ((class_name == nullptr) || (std::string(class_name).empty()) || (fields.size() == 0)) {
        printf("[ def file format ] create python c_type structure definition failed\n");
        return false;
    }

    if (!formater::create_dir(_path)) {
        printf("[ def file format ] create %s directory failed\n", _path.c_str());
        return false;
    }
    
    std::string file = _path + std::string("/") + std::string(class_name) + std::string(".py");
    std::ofstream out(file);
    std::string import_list[] = PY_IMPORT;

    /* step 1: create file */
    if (!out.is_open()) {
        printf("[ def file format ] can not open file %s\n", file.c_str());
        return false;
    }

    /* step 2: generate import header */
    for (auto import_line : import_list) {
        out << import_line << "\n";
    }
    out << "\n" << "\n";

    /* step 3: generate class */
    std::string w_class_str = format_class_name(class_name);
    if (w_class_str.empty()) {
        out.close();
        return false;
    }
    out << w_class_str << "\n";

    /* step 4: generate fields */
    format_field(out, fields);
    
    out << EXPORT_LINE << std::string(class_name);

    out.flush();
    out.close();

    return true;
}

std::string formater::format_class_name(std::string class_name) {
    std::ostringstream oss;
    
    oss << "class " << class_name << "(Structure):\n";
    return oss.str();
}

std::string formater::format_ctype_str(std::string c_type) {
    if (strcmp(c_type.c_str(), "uint8_t") == 0)
        return std::string("c_uint8");

    if (strcmp(c_type.c_str(), "uint16_t") == 0)
        return std::string("c_uint16");

    if (strcmp(c_type.c_str(), "uint32_t") == 0)
        return std::string("c_uint32");

    if (strcmp(c_type.c_str(), "uint64_t") == 0)
        return std::string("c_uint64");

    if (strcmp(c_type.c_str(), "int8_t") == 0)
        return std::string("c_int8");

    if (strcmp(c_type.c_str(), "int16_t") == 0)
        return std::string("c_int16");

    if (strcmp(c_type.c_str(), "int32_t") == 0)
        return std::string("c_int32");

    if (strcmp(c_type.c_str(), "int64_t") == 0)
        return std::string("c_int64");

    if (strcmp(c_type.c_str(), "bool") == 0)
        return std::string("c_bool");

    if (strcmp(c_type.c_str(), "float") == 0)
        return std::string("c_float");

    if (strcmp(c_type.c_str(), "double") == 0)
        return std::string("c_double");

    if (strcmp(c_type.c_str(), "char") == 0)
        return std::string("c_char");

    return std::string("");
}

void formater::format_field(std::ofstream &stream, const std::vector<field_t> &fields) {
    /* set pack size */
    stream << "\t" << PACK_SIZE << "\n";
    stream << "\n";

    stream << "\t" << "_fields_ = [" << "\n";
    for (uint8_t i = 0; i < fields.size(); i ++) {
        std::string format_str;
        std::string type_str;
        std::string line;
        size_t len;

        const std::string end_format_str = "\t\t(\"%s\", %s)";
        const std::string nor_format_str = end_format_str + std::string(",");

        type_str = format_ctype_str(fields[i].type);

        if (type_str.size() == 0) {
            printf("[ def file format ] error type str input\n");
            continue;
        }

        std::ostringstream oss;
        oss << "\t\t(\"" << fields[i].name << "\", " << type_str;
        if (fields[i].array_size > 1) {
            oss << " * " << std::to_string(fields[i].array_size);
        }
        
        oss << ")";
        if (i != fields.size() - 1) {
            oss << ",";
        }
        oss << "\n";

        stream << oss.str();
    }
    stream << "\t]" << "\n";
}

bool formater::check_dir(std::string dir) {
    if (dir.length() == 0)
        return false;

    struct stat st; 
    
    if (stat(dir.c_str(), &st) != 0)
        return false;
    
    return S_ISDIR(st.st_mode);
}

bool formater::create_dir(std::string path) {
    size_t pos = 0;
    std::string full_path = path;
    std::string check_path;

    if (full_path.empty())
        return false;

    if (check_dir(full_path))
        return true;

    /* check all directory exist */
    while ((pos = full_path.find('/', (pos + 1))) != std::string::npos) {
        check_path = full_path.substr(0, pos);

        if (check_path.empty())
            continue;

        if (!check_dir(check_path)) {
            /* create sub directory */
            if ((mkdir(check_path.c_str(), 0755) !=0) && (errno != EEXIST))
                return false;
        }
    }

    /* last directory */
    if (!check_dir(full_path)) {
        if ((mkdir(full_path.c_str(), 0755) !=0) && (errno != EEXIST))
            return false; 
    }

    return true;
}

