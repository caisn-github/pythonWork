import sys


def ifsame():
    

s = []
line = []

for line in sys.stdin:
    line = line.strip('\n')
    if line == 'EOF':
        break
    print(line)
    s.append(line)

print(s)

