import sys
data_file = sys.argv[1]
with open(data_file) as f:seq = f.read()

data_file = sys.argv[2]
with open(data_file) as f:block = f.read()

list_of_seqs = seq.split(">")

name = []
sequence = []

for seq in list_of_seqs:
    if len(seq) > 1:
         name.append(seq.split("\n", 1)[0])
         sequence.append(seq.split("\n", 1)[1])

dictionary = dict(zip(name, sequence))

for name in block.split("\n"):
    print(">"+name)
    print(dictionary[name])
