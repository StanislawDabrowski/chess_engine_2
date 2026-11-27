#!/bin/bash
set -e

path_to_executable="$1"
tc="$2"
hash="$3"
number_of_games="$4"
openings_file="$5"
positions_file="$6"


fastchess \
	-engine name="v1" \
	-engine name="v2" \
	-each cmd="$path_to_executable" tc="$tc" option.Hash="$hash" option.EvaluatedPositionsOutputFileForDatagen="$positions_file" \
	-openings file="$openings_file" format=epd order=sequential \
	-rounds "$number_of_games" \
	-games 1 \
	-concurrency 1 #concurrency need to be 1 because all program instances save data to the same file and it's ossible one instace would save onyl the beginning of line in 1 buffer and the netx inscance would continue that line with new fen leading to corrupted data


