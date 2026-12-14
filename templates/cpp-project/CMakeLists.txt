cmake_minimum_required(VERSION 3.21)
project(starter LANGUAGES NONE)

function(add_starter target source lang standard)
    add_executable(${target} ${source})
    set_target_properties(${target} PROPERTIES
        ${lang}_STANDARD ${standard}
        ${lang}_STANDARD_REQUIRED YES
        ${lang}_EXTENSIONS NO)
    if(MSVC)
        target_compile_options(${target} PRIVATE /W4)
    elseif(CMAKE_${lang}_COMPILER_ID MATCHES "GNU|Clang")
        target_compile_options(${target} PRIVATE -Wall -Wextra -Wpedantic)
    endif()
endfunction()

if(EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/src/main.c")
    enable_language(C)
    add_starter(starter-c src/main.c C 17)
endif()
if(EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/src/main.cpp")
    enable_language(CXX)
    add_starter(starter-cpp src/main.cpp CXX 20)
endif()
if(NOT TARGET starter-c AND NOT TARGET starter-cpp)
    message(FATAL_ERROR "Expected src/main.c or src/main.cpp")
endif()
