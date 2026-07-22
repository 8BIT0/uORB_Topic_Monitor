cmake_minimum_required(VERSION 3.10)
project(heatshrink_uncompress_lib)

set(CMAKE_CXX_STANDARD 11)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

set(SRC_LIST
    file_generator/data_container.cpp
    file_generator/formater.cpp
    file_generator/lib_main.cpp
    heatshrink/heatshrink_decoder.c
)

add_library(_heatshrink_uncompress SHARED ${SRC_LIST})

target_include_directories(_heatshrink_uncompress
    PUBLIC
        ${PROJECT_SOURCE_DIR}/file_generator
        $(PROJECT_SOURCE_DIR)/heatshrink
)

set(LIBRARY_OUTPUT_PATH ${PROJECT_SOURCE_DIR}/so)
