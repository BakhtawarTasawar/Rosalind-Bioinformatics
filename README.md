# Rosalind Bioinformatics

35 Python solutions to [Rosalind](https://rosalind.info/) problems, organised by topic. Each entry links to the original problem and its implementation.

[Problem index](#problem-index) · [Worked examples](#worked-examples) · [Run a solution](#run-a-solution)

## Where to start

- **Motif search** - Compare [SUBS](string_algorithms/SUBS.py) and [SSEQ](string_algorithms/SSEQ.py) to see how allowing gaps changes the search.
- **RNA pairing** - [PMCH](combinatorics/PMCH.py) counts all perfect matchings. [CAT](dynamic_programming/CAT.py) adds a constraint that paired bases cannot form crossing arcs.
- **Read overlaps** - [GRPH](graph_algorithms/GRPH.py) reports connections between reads. [LONG](graph_algorithms/LONG.py) uses longer overlaps to reconstruct a sequence under the problem's assumptions.

## Problem index

[Sequence analysis (12)](#sequence-analysis) · [String algorithms (3)](#string-algorithms) · [Dynamic programming (3)](#dynamic-programming) · [Graph algorithms (4)](#graph-algorithms) · [Probability (4)](#probability) · [Proteomics (2)](#proteomics) · [Combinatorics (6)](#combinatorics) · [Recurrence relations (1)](#recurrence-relations)

### Sequence analysis

| Solution | Rosalind problem | Approach |
| --- | --- | --- |
| [DNA.py](sequence_analysis/DNA.py) | [Counting DNA Nucleotides](https://rosalind.info/problems/dna/) | Count A, C, G and T in a DNA string. |
| [RNA.py](sequence_analysis/RNA.py) | [Transcribing DNA into RNA](https://rosalind.info/problems/rna/) | Replace thymine with uracil. |
| [REVC.py](sequence_analysis/REVC.py) | [Complementing a Strand of DNA](https://rosalind.info/problems/revc/) | Complement each base and reverse the sequence. |
| [GC.py](sequence_analysis/GC.py) | [Computing GC Content](https://rosalind.info/problems/gc/) | Find the FASTA record with the highest GC percentage. |
| [HAMM.py](sequence_analysis/HAMM.py) | [Counting Point Mutations](https://rosalind.info/problems/hamm/) | Count mismatches between aligned strings. |
| [PROT.py](sequence_analysis/PROT.py) | [Translating RNA into Protein](https://rosalind.info/problems/prot/) | Translate codons until the first stop signal. |
| [CONS.py](sequence_analysis/CONS.py) | [Consensus and Profile](https://rosalind.info/problems/cons/) | Count bases by column and select the most frequent base. |
| [ORF.py](sequence_analysis/ORF.py) | [Open Reading Frames](https://rosalind.info/problems/orf/) | Scan six reading frames for distinct proteins. |
| [REVP.py](sequence_analysis/REVP.py) | [Locating Restriction Sites](https://rosalind.info/problems/revp/) | Compare short windows with their reverse complements. |
| [SPLC.py](sequence_analysis/SPLC.py) | [RNA Splicing](https://rosalind.info/problems/splc/) | Remove introns and translate the joined exons. |
| [TRAN.py](sequence_analysis/TRAN.py) | [Transitions and Transversions](https://rosalind.info/problems/tran/) | Classify substitutions and calculate their ratio. |
| [CORR.py](sequence_analysis/CORR.py) | [Error Correction in Reads](https://rosalind.info/problems/corr/) | Group reverse complements and find single-base corrections. |

### String algorithms

| Solution | Rosalind problem | Approach |
| --- | --- | --- |
| [SUBS.py](string_algorithms/SUBS.py) | [Finding a Motif in DNA](https://rosalind.info/problems/subs/) | Find contiguous matches, including overlaps. |
| [SSEQ.py](string_algorithms/SSEQ.py) | [Finding a Spliced Motif](https://rosalind.info/problems/sseq/) | Match successive bases in order, allowing gaps. |
| [LCSM.py](string_algorithms/LCSM.py) | [Finding a Shared Motif](https://rosalind.info/problems/lcsm/) | Extend substrings of the shortest sequence while all reads contain them. |

### Dynamic programming

| Solution | Rosalind problem | Approach |
| --- | --- | --- |
| [FIBD.py](dynamic_programming/FIBD.py) | [Mortal Fibonacci Rabbits](https://rosalind.info/problems/fibd/) | Track the number of pairs in each age group. |
| [LGIS.py](dynamic_programming/LGIS.py) | [Longest Increasing Subsequence](https://rosalind.info/problems/lgis/) | Use binary search and predecessor links to reconstruct increasing and decreasing subsequences. |
| [CAT.py](dynamic_programming/CAT.py) | [Catalan Numbers and RNA Secondary Structures](https://rosalind.info/problems/cat/) | Cache interval counts for noncrossing perfect matchings. |

### Graph algorithms

| Solution | Rosalind problem | Approach |
| --- | --- | --- |
| [GRPH.py](graph_algorithms/GRPH.py) | [Overlap Graphs](https://rosalind.info/problems/grph/) | Index three-base prefixes to find directed overlaps. |
| [LONG.py](graph_algorithms/LONG.py) | [Genome Assembly as Shortest Superstring](https://rosalind.info/problems/long/) | Join reads using the overlap guarantee in the problem. |
| [TREE.py](graph_algorithms/TREE.py) | [Completing a Tree](https://rosalind.info/problems/tree/) | Count the edges needed to connect a forest. |
| [INOD.py](graph_algorithms/INOD.py) | [Counting Phylogenetic Ancestors](https://rosalind.info/problems/inod/) | Derive the internal node count from the number of leaves. |

### Probability

| Solution | Rosalind problem | Approach |
| --- | --- | --- |
| [IPRB.py](probability/IPRB.py) | [Mendel's First Law](https://rosalind.info/problems/iprb/) | Calculate the probability of a dominant phenotype by complement. |
| [IEV.py](probability/IEV.py) | [Calculating Expected Offspring](https://rosalind.info/problems/iev/) | Weight each parental cross by its expected number of dominant offspring. |
| [LIA.py](probability/LIA.py) | [Independent Alleles](https://rosalind.info/problems/lia/) | Sum binomial probabilities at or above the threshold. |
| [PROB.py](probability/PROB.py) | [Introduction to Random Strings](https://rosalind.info/problems/prob/) | Compute log probabilities across different GC fractions. |

### Proteomics

| Solution | Rosalind problem | Approach |
| --- | --- | --- |
| [MPRT.py](proteomics/MPRT.py) | [Finding a Protein Motif](https://rosalind.info/problems/mprt/) | Retrieve UniProt sequences and locate overlapping motif matches. |
| [PRTM.py](proteomics/PRTM.py) | [Calculating Protein Mass](https://rosalind.info/problems/prtm/) | Sum monoisotopic residue masses. |

### Combinatorics

| Solution | Rosalind problem | Approach |
| --- | --- | --- |
| [MRNA.py](combinatorics/MRNA.py) | [Inferring mRNA from Protein](https://rosalind.info/problems/mrna/) | Multiply codon counts, including the stop codon choices. |
| [PERM.py](combinatorics/PERM.py) | [Enumerating Gene Orders](https://rosalind.info/problems/perm/) | Generate permutations one at a time. |
| [LEXF.py](combinatorics/LEXF.py) | [Enumerating k-mers Lexicographically](https://rosalind.info/problems/lexf/) | Generate fixed-length strings using a Cartesian product. |
| [PMCH.py](combinatorics/PMCH.py) | [Perfect Matchings and RNA Secondary Structures](https://rosalind.info/problems/pmch/) | Count all complementary pairings using factorials. |
| [PPER.py](combinatorics/PPER.py) | [Partial Permutations](https://rosalind.info/problems/pper/) | Multiply descending factors modulo 1,000,000. |
| [SIGN.py](combinatorics/SIGN.py) | [Enumerating Oriented Gene Orderings](https://rosalind.info/problems/sign/) | Combine each permutation with every sign pattern. |

### Recurrence relations

| Solution | Rosalind problem | Approach |
| --- | --- | --- |
| [FIB.py](recurrence_relations/FIB.py) | [Rabbits and Recurrence Relations](https://rosalind.info/problems/fib/) | Update the population using the previous two monthly totals. |

## Worked examples

### Counting rabbit pairs by age

[FIBD](dynamic_programming/FIBD.py) tracks pairs in three age groups for the [sample problem](https://rosalind.info/problems/fibd/). The two mature pairs in month five produce two newborn pairs in month six. The oldest pair dies, leaving four pairs.

![Living rabbit pairs by month, with totals of 1, 1, 2, 2, 3 and 4](assets/fibd_population.png)

### Building a consensus sequence

[CONS](sequence_analysis/CONS.py) selects the most frequent base at each position in the [sample alignment](https://rosalind.info/problems/cons/). At position four, C wins by one count over G.

![Profile matrix for seven DNA sequences with consensus ATGCAACT](assets/cons_profile.png)

### Connecting overlapping reads

[GRPH](graph_algorithms/GRPH.py) indexes reads by their first three bases. In the [sample graph](https://rosalind.info/problems/grph/), the AAA suffix of read 0498 matches two prefixes, so that read has two outgoing edges.

![Read 0498 connects to 2391 and 0442. Read 2391 connects to 2323. Read 5013 is isolated.](assets/grph_overlap.png)

## Run a solution

Use **Python 3.9 or later** from the repository root. All scripts use the Python standard library. Input formats vary by problem, so check the linked problem statement before running a script.

### Quick check in PowerShell

```powershell
"AACGT" | py .\sequence_analysis\DNA.py
```

Expected output in A, C, G, T order is `2 1 1 1`.

### Read a FASTA file

Save a local dataset as `inputs/rosalind_cons.txt`. The repository ignores the `inputs/` directory.

**PowerShell**

```powershell
Get-Content .\inputs\rosalind_cons.txt | py .\sequence_analysis\CONS.py
```

**Linux or macOS**

```bash
python3 sequence_analysis/CONS.py < inputs/rosalind_cons.txt
```

### Script requirements

- [SPLC.py](sequence_analysis/SPLC.py) imports the translation function from [PROT.py](sequence_analysis/PROT.py). Keep both files in the same directory.
- [MPRT.py](proteomics/MPRT.py) requires internet access to retrieve protein sequences from [UniProt](https://www.uniprot.org/). Results depend on the records available at run time.
