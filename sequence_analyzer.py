def gc_content(sequence):
    """"Calculate GC content of DNA sequence."""
    sequence = sequence.upper()
    gc_count = sequence.count('G') + sequence.count('C')
    return gc_count / len(sequence) * 100
if __name__=="__main__":
    test_seq = "ATGCATGCATGC"
    print(f"GC content: {gc_content(test_seq):.1f}%")

git status