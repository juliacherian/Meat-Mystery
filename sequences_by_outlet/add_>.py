import sys
data_file = sys.argv[1]
with open (data_file) as f:seq = f.read()

lines = seq.split("\n")
headers = [i for i in lines if i.startswith("o")]

print(headers)
print(len(headers))

updated_headers = [">"+i for i in headers]
print(updated_headers)

for line in lines:
    if line == 
