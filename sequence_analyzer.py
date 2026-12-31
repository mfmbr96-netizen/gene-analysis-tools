def gc_content(sequence):
    """"Calculate GC content of DNA sequence.
    Returns value between 0 and 100.
    """
    if len(sequence) == 0:
        return 0
    
    sequence = sequence.upper()
    g_count = sequence.count('G')
    c_count = sequence.count('C')
    total = len(sequence)
    return (g_count + c_count) / total * 100
    

def reverse_complement(sequence):
    """"Return the reverse complement of a DNA sequence"""
    complement = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
    sequence = sequence.upper()
    rev_comp = ''.join([complement[base] for base in sequence[::-1]])
    return rev_comp

if __name__=="__main__":
    test_seq = "ATGCATGCATGC"
    print(f"Original: {test_seq}")
    print(f"GC content: {gc_content(test_seq):.1f}%")
    print(f"Reverse complement: {reverse_complement(test_seq)}")

def translate(sequence):
    """"Translate DNA sequence to protein."""
    codon_table = {
        'ATG': 'M', 'TGG': 'W',
        'TTT': 'F', 'TTC': 'F',
        'TAA': '*', 'TAG': '*', 'TGA': '*',
        #Add more codons as needed
    }

    protein = []
    for i in range(0, len(sequence) - 2, 3):
        codon = sequence[i:i+3].upper()
        aa = codon_table.get(codon, 'X') #X for unknown
        protein.append(aa)
        if aa == '*': #stop codon
            break
    return ''.join(protein)

if __name__== "__main__":
    test_seq = "ATGTTTTAA"
    print(f"Original: {test_seq}")
    print(f"GC content: {gc_content(test_seq):.1f}%")
    print(f"AT/GC ratio: {at_gc_ratio(test_seq):.2f}")
    print(f"Reverse complement: {reverse_complement(test_seq)}") 
    print(f"Translation: {translate(test_seq)}")


def at_gc_ratio(sequence):
    """Calculate ratio of AT content to GC content.
    """
    sequence = sequence.upper()
    at_count = sequence.count('A') + sequence.count('T')
    gc_count = sequence.count('G') + sequence.count('C')
    if gc_count == 0:
        return float('inf') if at_count > 0 else 0
    return at_count / gc_count