cmake_minimum_required(VERSION 3.0.2)
project(uORB_Topic_Monitor LANGUAGES C CXX)

set(CMAKE_BUILD_TYPE Debug)
set(CMAKE_CXX_FLAGS_DEBUG "-g -O0")

option(CROSS_COMPILE "Use ARM cross compiler arm-none-linux-gnueabihf" OFF)

if (CROSS_COMPILE)
    message(STATUS "===== Enable ARM cross compile =====")
    set(CMAKE_C_COMPILER arm-none-linux-gnueabihf-gcc)
    set(CMAKE_CXX_COMPILER arm-none-linux-gnueabihf-g++)
else ()
   message(STATUS "===== Use host native compiler (x86 SITL) =====")
   set(CMAKE_C_COMPILER gcc)
   set(CMAKE_CXX_COMPILER g++)
endif ()

set(CMAKE_CXX_STANDARD 11)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

include_directories(./inc)

file(GLOB SOURCES *.cpp src/*.cpp src/*.c)

add_executable(uORB_Topic_Monitor ${SOURCES})

target_link_libraries(uORB_Topic_Monitor rt pthread)

