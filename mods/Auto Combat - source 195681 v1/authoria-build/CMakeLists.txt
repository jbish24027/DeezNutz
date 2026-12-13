cmake_minimum_required(VERSION 3.25)

# Authoria rebuild of Auto Combat - SKSE (Nexus 195681 v1, by kuroishitam) with one crash fix in
# src/Manager.cpp (search "Authoria fix"). Lean build: the plugin only needs CommonLibSSE-NG, spdlog
# and the bundled SKSEMenuFramework.h, so the author's custom vcpkg ports are not used.
project(AutoCombat VERSION 0.1.0.0 LANGUAGES CXX)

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

set(AC_SRC "${CMAKE_CURRENT_SOURCE_DIR}/../Source")
set(SOURCES
	${AC_SRC}/src/Events.cpp
	${AC_SRC}/src/Manager.cpp
	${AC_SRC}/src/MCP.cpp
	${AC_SRC}/src/Pilot.cpp
	${AC_SRC}/src/plugin.cpp
	${AC_SRC}/src/Settings.cpp
)

add_commonlibsse_plugin(
	${PROJECT_NAME}
	AUTHOR "kuroishitam"
	SOURCES ${SOURCES}
)

target_include_directories(${PROJECT_NAME} PRIVATE "${AC_SRC}/include")
target_precompile_headers(${PROJECT_NAME} PRIVATE "${AC_SRC}/include/PCH.h")
target_compile_definitions(${PROJECT_NAME} PRIVATE IS_HOST_PLUGIN NOMINMAX WIN32_LEAN_AND_MEAN)

if(MSVC)
	target_compile_options(${PROJECT_NAME} PRIVATE /utf-8 /Zi /permissive-)
	target_link_options(${PROJECT_NAME} PRIVATE /DEBUG:FULL /OPT:REF /OPT:ICF)
endif()
