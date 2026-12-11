import sys

for line in sys.stdin:
    line = line.strip('\n')
    if line == 'end':
        break
    print(line)
