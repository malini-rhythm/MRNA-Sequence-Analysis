
with open(r"D:\BIO INFORMATICS\DATASET\ACTB (Beta-actin).fasta", "r") as file:
    header = ""
    sequence = ""
    for line in file:
        lines = line.strip()
        if lines.startswith(">"):
            header = header + lines
        else:
            sequence = sequence + lines
a = sequence.count("A")
t = sequence.count("T")
g = sequence.count("G")
c = sequence.count("C")
gc = ((g + c) / len(sequence)) * 100
rna = sequence.replace("T","U")
complement = ""
for base in sequence:
	if base == "A":
		complement += "T"
	elif base == "T":
		complement += "A"
	elif base == "G":
		complement += "C"
	elif base == "C":
		complement += "G"
reverse_complement = complement[::-1]

report = f"""
=================================A BASIC MRNA SEQUENCE ANALYSIS REPORT=================================

HEADER : {header}
HEADER LENGTH : {len(header)}
SEQUENCE LENGTH : {len(sequence)}

NUCLEOTIDE COMPOSITION : 
A : {a}
T : {t}
G : {g}
C : {c}

GC CONTENT : {round(gc,2)} %

RNA SEQUENCE : {rna}

REVERSE COMPLEMENT : {reverse_complement}

=============================================END OF MY REPORT=============================================
"""
print(report)

with open ("A basic mRNA sequence analysis report.txt","w")as output:
	output.write(report)
print("Report successfully generated")

