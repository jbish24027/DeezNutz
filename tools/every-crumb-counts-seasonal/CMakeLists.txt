cmake_minimum_required(VERSION 3.25)

project(
	EveryCrumbCounts
	VERSION 1.1.2
	LANGUAGES CXX
)

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

if("${PROJECT_SOURCE_DIR}" STREQUAL "${PROJECT_BINARY_DIR}")
	message(FATAL_ERROR "Building inside the source folder is not allowed.")
endif()

# ---------------------------------------------------------------------------
# Optional deployment to an MO2 mod folder after each build. Off by default. The French
# development copy (Disette.dll in Disette_dev) does the same thing: never enable both mods.
# ---------------------------------------------------------------------------
set(DISETTE_DEPLOY_DIR "G:/Skyrim/Instance MO2/mods/EveryCrumbCounts_dev" CACHE PATH
	"Root of the MO2 development mod (the DLL goes to SKSE/Plugins)")
option(DISETTE_DEPLOY "Copy the DLL to the MO2 mod after building" OFF)

# ---------------------------------------------------------------------------
# CommonLibSSE-NG (maintained fork alandtse/CommonLibVR, ng branch), pinned version.
# SE + AE only: no VR.
# ---------------------------------------------------------------------------
set(ENABLE_SKYRIM_SE ON CACHE BOOL "" FORCE)
set(ENABLE_SKYRIM_AE ON CACHE BOOL "" FORCE)
set(ENABLE_SKYRIM_VR OFF CACHE BOOL "" FORCE)
set(BUILD_TESTS OFF CACHE BOOL "" FORCE)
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

# ---------------------------------------------------------------------------
# Plugin
# ---------------------------------------------------------------------------
set(SOURCES
	src/PCH.h
	src/main.cpp
	src/Config.h
	src/Config.cpp
	src/FoodFilter.h
	src/FoodFilter.cpp
	src/LeveledLists.h
	src/LeveledLists.cpp
	src/LocationRules.h
	src/LocationRules.cpp
	src/WorldFood.h
	src/WorldFood.cpp
	src/Season.h
	src/Season.cpp
)
source_group(TREE "${CMAKE_CURRENT_SOURCE_DIR}" FILES ${SOURCES})

add_commonlibsse_plugin(
	${PROJECT_NAME}
	AUTHOR "Every Crumb Counts"
	USE_ADDRESS_LIBRARY
	SOURCES ${SOURCES}
)

target_include_directories(${PROJECT_NAME} PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/src")
target_link_libraries(${PROJECT_NAME} PRIVATE nlohmann_json::nlohmann_json)
target_precompile_headers(${PROJECT_NAME} PRIVATE src/PCH.h)

if(MSVC)
	target_compile_options(${PROJECT_NAME} PRIVATE /W4 /utf-8 /Zi /permissive-)
	target_link_options(${PROJECT_NAME} PRIVATE /DEBUG:FULL /OPT:REF /OPT:ICF)
endif()

# ---------------------------------------------------------------------------
# Optional deployment to MO2
# ---------------------------------------------------------------------------
if(DISETTE_DEPLOY)
	set(_plugins_dir "${DISETTE_DEPLOY_DIR}/SKSE/Plugins")
	add_custom_command(
		TARGET ${PROJECT_NAME} POST_BUILD
		COMMAND "${CMAKE_COMMAND}" -E make_directory "${_plugins_dir}"
		COMMAND "${CMAKE_COMMAND}" -E copy_if_different "$<TARGET_FILE:${PROJECT_NAME}>" "${_plugins_dir}/"
		COMMAND "${CMAKE_COMMAND}" -E copy_if_different "$<TARGET_PDB_FILE:${PROJECT_NAME}>" "${_plugins_dir}/"
		# The config is only copied if it does not exist yet (your settings are not overwritten).
		COMMAND "${CMAKE_COMMAND}"
			"-DSRC_DIR=${CMAKE_CURRENT_SOURCE_DIR}/config"
			"-DDST_DIR=${_plugins_dir}/${PROJECT_NAME}"
			-P "${CMAKE_CURRENT_SOURCE_DIR}/cmake/CopyIfMissing.cmake"
		COMMENT "Deploying ${PROJECT_NAME}.dll to ${_plugins_dir}"
		VERBATIM
	)
endif()

# ---------------------------------------------------------------------------
# Release archive for Nexus: cmake --build --preset release --target package_mod
# Produces <build>/EveryCrumbCounts-<version>.zip, a FOMOD installer that asks for a preset:
#   fomod/info.xml, fomod/ModuleConfig.xml
#   Core/SKSE/Plugins/EveryCrumbCounts.dll                          (always installed)
#   Core/SKSE/Plugins/EveryCrumbCounts/COPYING.txt                  (GPL-3.0)
#   Core/SKSE/Plugins/EveryCrumbCounts/THIRD_PARTY_LICENSES.txt
#   Presets/<Light|Default|Harsh>/SKSE/Plugins/EveryCrumbCounts/EveryCrumbCounts.json  (one chosen)
# ---------------------------------------------------------------------------
configure_file("${CMAKE_CURRENT_SOURCE_DIR}/fomod/info.xml.in" "${CMAKE_BINARY_DIR}/fomod/info.xml" @ONLY)
set(_stage "${CMAKE_BINARY_DIR}/package")
set(_zip "${CMAKE_BINARY_DIR}/${PROJECT_NAME}-${PROJECT_VERSION}.zip")
set(_core "${_stage}/Core/SKSE/Plugins")
set(_preset_commands)
foreach(_preset Light Default Harsh)
	if(_preset STREQUAL "Default")
		set(_src "${CMAKE_CURRENT_SOURCE_DIR}/config/${PROJECT_NAME}.json")
	else()
		set(_src "${CMAKE_CURRENT_SOURCE_DIR}/config/presets/${_preset}.json")
	endif()
	set(_pdir "${_stage}/Presets/${_preset}/SKSE/Plugins/${PROJECT_NAME}")
	list(APPEND _preset_commands
		COMMAND "${CMAKE_COMMAND}" -E make_directory "${_pdir}"
		COMMAND "${CMAKE_COMMAND}" -E copy "${_src}" "${_pdir}/${PROJECT_NAME}.json"
	)
endforeach()
add_custom_target(package_mod
	COMMAND "${CMAKE_COMMAND}" -E rm -rf "${_stage}"
	COMMAND "${CMAKE_COMMAND}" -E make_directory "${_stage}/fomod" "${_core}/${PROJECT_NAME}"
	COMMAND "${CMAKE_COMMAND}" -E copy "${CMAKE_BINARY_DIR}/fomod/info.xml" "${_stage}/fomod/"
	COMMAND "${CMAKE_COMMAND}" -E copy "${CMAKE_CURRENT_SOURCE_DIR}/fomod/ModuleConfig.xml" "${_stage}/fomod/"
	COMMAND "${CMAKE_COMMAND}" -E copy "$<TARGET_FILE:${PROJECT_NAME}>" "${_core}/"
	COMMAND "${CMAKE_COMMAND}" -E copy "${CMAKE_CURRENT_SOURCE_DIR}/COPYING" "${_core}/${PROJECT_NAME}/COPYING.txt"
	COMMAND "${CMAKE_COMMAND}" -E copy "${CMAKE_CURRENT_SOURCE_DIR}/THIRD_PARTY_LICENSES.txt" "${_core}/${PROJECT_NAME}/"
	${_preset_commands}
	COMMAND "${CMAKE_COMMAND}" -E rm -f "${_zip}"
	COMMAND "${CMAKE_COMMAND}" -E chdir "${_stage}" "${CMAKE_COMMAND}" -E tar cf "${_zip}" --format=zip fomod Core Presets
	DEPENDS ${PROJECT_NAME}
	COMMENT "Packaging ${_zip}"
	VERBATIM
)

# ---------------------------------------------------------------------------
# Source archive (GPL Corresponding Source): cmake --build --preset release --target package_source
# Produces <build>/EveryCrumbCounts-<version>-source.zip from the last git commit (commit first).
# ---------------------------------------------------------------------------
find_package(Git QUIET)
if(GIT_FOUND)
	set(_srczip "${CMAKE_BINARY_DIR}/${PROJECT_NAME}-${PROJECT_VERSION}-source.zip")
	add_custom_target(package_source
		COMMAND "${GIT_EXECUTABLE}" -C "${CMAKE_CURRENT_SOURCE_DIR}" archive --format=zip
			"--prefix=${PROJECT_NAME}-${PROJECT_VERSION}-source/" -o "${_srczip}" HEAD
		COMMENT "Packaging ${_srczip}"
		VERBATIM
	)
endif()
