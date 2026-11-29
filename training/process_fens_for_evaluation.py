import sys


PATH_TO_FILE = sys.argv[1]
OUTPUT_FILE = sys.argv[2]


fens = open(PATH_TO_FILE, "r")
output_file = open(OUTPUT_FILE, "a")


unique_fens = set()

last_relevant_space_index = -1
while True:
	fen = fens.readline()
	if not fen:
		break
	number_of_spaces = 0
	for i in range(len(fen)):
		if fen[i] == " ":
			number_of_spaces += 1
		if number_of_spaces == 4:
			last_relevant_space_index = i
			break
	fen = fen[0:last_relevant_space_index:1]#fen without halfclock and fullmove number. fullmove number is fully irrelevant for evaluation, halfmove can be relevant but current NNUE won't use halfmove counter so static halfmove count should be assumed
	if fen in unique_fens:
		continue

	unique_fens.add(fen)
	output_file.write(f"{fen}\n")
	
