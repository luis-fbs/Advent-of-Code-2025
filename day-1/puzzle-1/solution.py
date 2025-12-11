zeros = 0
dial = 50

with open("input", "r") as input:
	lines = input.readlines()
	for line in lines:
		turn, number = line[0], int(line[1:])
		dial = (dial+number)%100 if turn == "R" else (dial-number)%100
		zeros += 1 if dial == 0 else 0

print(zeros)
