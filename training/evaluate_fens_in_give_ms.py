import chess
import chess.engine
import sys
import time



ENGINE_PATH = sys.argv[1]
TIME_TO_EVALUATE_IM_MS = int(sys.argv[2])
OUTPUT_FILE = sys.argv[3]
PATH_TO_FENS = sys.argv[4]#stored "fens" should be fens without halfmove and fullmove number, e.g. "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq -"
if len(sys.argv) > 5:
	FIRST_FEN = int(sys.argv[5])#fen to start from (inclusive) (usful when some fens have already been evaluated))
else:
	FIRST_FEN = 0
if len(sys.argv) > 6:
	LAST_FEN = int(sys.argv[6])#last fen to evaluate (inclusive)
else:
	LAST_FEN = -1#-1 indicates to evaluate all fens



fens = open(PATH_TO_FENS, "r")
output_file = open(OUTPUT_FILE, "a")

engine = chess.engine.SimpleEngine.popen_uci(ENGINE_PATH)
engine.configure({"Hash": 1})#very small hash to avoid some positions being evaluated deeply by pure lack, getting a lot leaf nodes in TT. Some positions being evaluated deeper would lead to noise
limit = chess.engine.Limit(time=TIME_TO_EVALUATE_IM_MS/1000.0)

start_time = time.monotonic()
i = 0#fen index
while True:
	fen = fens.readline()
	if not fen: continue
	if i < int(FIRST_FEN):
		i += 1
		continue
	if i > int(LAST_FEN) and int(LAST_FEN) != -1:
		break
	#the fen is supposed to be processed
	fen = fen.strip()
	fen_for_uci_input = fen + " 0 1"#fens in the file don't have haflmove and fullmove number stored
	info = engine.analyse(chess.Board(fen_for_uci_input), limit)

	if "score" not in info:
		print(f"Error: engine did not return a score for fen {fen} of index {i}.")
		i += 1
		continue
	output_file.write(f"{fen} {info['score'].white().score()}\n")
	if i%1000 == 0:
		output_file.flush()
		if i==0:
			print(f"Elapsed time: 0s, processed 0 fens, last precessed fen: None, average time per fen: None, approximate time left: {int((LAST_FEN - FIRST_FEN + 1)*TIME_TO_EVALUATE_IM_MS/1000)}s", end="\x1b[K\r")
			print(f"Elapsed time: 0s", end="")
			print(f", processed 0 fens", end="")
			print(f", last precessed fen: None", end="")
			print(f", average time per fen: None ms", end="")
			if LAST_FEN!=-1:
				print(f", approximate time left: {int((LAST_FEN - FIRST_FEN + 1)*TIME_TO_EVALUATE_IM_MS/1000)}s", end="")
			print("\x1b[K\r", end="", flush=True)

		else:
			#print spend time, approximate progress (if possible) and time left
			#print average time per fen
			fen_processed = i - FIRST_FEN + 1
			avg_time_per_fen_in_ms = (time.monotonic() - start_time)/(fen_processed)*1000

			print(f"Elapsed time: {int((time.monotonic() - start_time))}s", end="")
			print(f", processed {fen_processed} fens", end="")
			print(f", last precessed fen: {i}", end="")
			print(f", average time per fen: {avg_time_per_fen_in_ms:.1f}ms", end="")
			if LAST_FEN!=-1:
				print(f", approximate time left: {int((LAST_FEN - i)*avg_time_per_fen_in_ms/1000.0)}s", end="")
			print("\x1b[K\r", end="", flush=True)
	i += 1

engine.quit()
fens.close()
output_file.flush()
output_file.close()

print("\nall fens evaluated")
