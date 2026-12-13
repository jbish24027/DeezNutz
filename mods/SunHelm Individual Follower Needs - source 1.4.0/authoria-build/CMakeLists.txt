cmake_minimum_required(VERSION 3.25)

# Authoria rebuild of SunHelm - Individual Follower Needs (Nexus 192664, by Wollecss, MIT) from the
# public 1.4.0 source, plus an on-screen follower overlay (src/Hud.cpp, search "Authoria addition").
# Release build only: the earlier "Hans Edit" was a Debug build and froze the game.
project(SunHelmFollowerNeeds VERSION 1.4.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

set(ENABLE_SKYRIM_SE ON CACHE BOOL "" FORCE)
set(ENABLE_SKYRIM_AE ON CACHE BOOL "" FORCE)
set(ENABLE_SKYRIM_VR OFF CACHE BOOL "" FORCE)
set(BUILD_TESTS OFF CACHE BOOL "" FORCE)
# LTCG crashes cl.exe on this machine: keep IPO off.
set(COMMONLIB_ENABLE_IPO OFF CACHE BOOL "" FORCE)

include(FetchContent)
FetchContent_Declare(
	CommonLibSSE
	GIT_REPOSITORY https://github.com/alandtse/CommonLibVR.git
	GIT_TAG bf27825961c932c940304317156c412cda8300a7 # v13.0.0
	GIT_SUBMODULES ""
	EXCLUDE_FROM_ALL
)
FetchContent_MakeAvailable(CommonLibSSE)
include("${commonlibsse_SOURCE_DIR}/cmake/CommonLibSSE.cmake")

find_package(nlohmann_json CONFIG REQUIRED)

set(SHFN_SRC "${CMAKE_CURRENT_SOURCE_DIR}/../Source")
file(GLOB_RECURSE SOURCES CONFIGURE_DEPENDS "${SHFN_SRC}/src/*.cpp")

add_commonlibsse_plugin(
	${PROJECT_NAME}
	AUTHOR "Wollecss"
	SOURCES ${SOURCES}
)

target_include_directories(${PROJECT_NAME} PRIVATE "${SHFN_SRC}/src")
target_include_directories(${PROJECT_NAME} SYSTEM PRIVATE "${SHFN_SRC}/include")
target_precompile_headers(${PROJECT_NAME} PRIVATE "${SHFN_SRC}/PCH.h")
target_compile_definitions(${PROJECT_NAME} PRIVATE NOMINMAX WIN32_LEAN_AND_MEAN UNICODE _UNICODE)
target_link_libraries(${PROJECT_NAME} PRIVATE nlohmann_json::nlohmann_json)

if(MSVC)
	target_compile_options(${PROJECT_NAME} PRIVATE /utf-8 /Zi /permissive- /Zc:preprocessor /EHsc /external:W0)
	target_link_options(${PROJECT_NAME} PRIVATE /DEBUG:FULL /OPT:REF /OPT:ICF)
endif()
