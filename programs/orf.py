from Bio import SeqIO
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord

import sys
data_file = sys.argv[1]



# Reading the sequence file with SeqIO.parse()
sequences = SeqIO.parse(data_file, "fasta")

for record in sequences:
    dna_seq = record.seq
    best_orf = ""
    best_frame = None

    for frame in range(3):
        trimmed_seq = dna_seq[frame:frame + ((len(dna_seq) - frame) //3) *3]
        protein_seq = trimmed_seq[frame:].translate(to_stop = False)
        fragments = str(protein_seq).split("*")
        longest_in_frame = max(fragments, key = len)

        if len(longest_in_frame) > len(best_orf):
            best_orf = longest_in_frame
            best_frame = frame

print(best_orf)
