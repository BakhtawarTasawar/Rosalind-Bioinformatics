# Rosalind Bioinformatics

Python solutions to [Rosalind](https://rosalind.info/) problems in sequence analysis, recurrence relations and dynamic programming. Each script runs independently using the Python 3 standard library.

## Problem index

| Problem | Python solution | Approach |
| --- | --- | --- |
| [Counting DNA Nucleotides](https://rosalind.info/problems/dna/) | [DNA.py](sequence_analysis/DNA.py) | Count each base in A, C, G, T order. |
| [Transcribing DNA into RNA](https://rosalind.info/problems/rna/) | [RNA.py](sequence_analysis/RNA.py) | Replace thymine with uracil. |
| [Complementing a Strand of DNA](https://rosalind.info/problems/revc/) | [REVC.py](sequence_analysis/REVC.py) | Complement each base and reverse the sequence. |
| [Rabbits and Recurrence Relations](https://rosalind.info/problems/fib/) | [FIB.py](recurrence_relations/FIB.py) | Keep only the previous two monthly totals. |
| [Mortal Fibonacci Rabbits](https://rosalind.info/problems/fibd/) | [FIBD.py](dynamic_programming/FIBD.py) | Track surviving pairs by age each month. |

## Run a solution

From the repository root, run a script and enter one line of input. For example, in PowerShell you can supply the input directly.

```powershell
"AACGT" | python sequence_analysis/DNA.py
```

The output is `2 1 1 1` because the sequence contains two A bases and one each of C, G and T.

| Script | Input | Example | Output |
| --- | --- | --- | --- |
| DNA | DNA sequence | `AACGT` | `2 1 1 1` |
| RNA | DNA sequence | `ACTT` | `ACUU` |
| REVC | DNA sequence | `AAGC` | `GCTT` |
| FIB | Months and offspring pairs per mature pair | `5 3` | `19` |
| FIBD | Months and lifespan in months | `6 3` | `4` |

To use a local dataset, save it in the ignored `inputs/` directory and pipe its contents to the script.

```powershell
Get-Content inputs/rosalind_fib.txt | python recurrence_relations/FIB.py
```
