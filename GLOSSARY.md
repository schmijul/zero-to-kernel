# Glossary

One entry per term, in plain words first. Added the moment a lesson introduces a term.

| Term | Plain words | Introduced in |
| --- | --- | --- |
| Token | The smallest piece of text that means something: a number, a name, a `+`. | H0 |
| Tree (syntax tree) | Shows what belongs together; every operation points to its inputs. | H0 |
| IR (intermediate representation) | The program as a list of tiny steps, one operation per line. | H0 |
| Constant folding | Computing something at compile time because all its inputs are known. | H0 |
| Register | A tiny storage slot inside the CPU; instructions work on these. | H0 |
| Bytecode | Python's own IR, run by its virtual machine. | H0 |
| Stack | A pile of values: new ones go on top, the top one comes off first (Last In, First Out). Python's bytecode works on one. | H0 |
| Tensor | A table of numbers with any number of dimensions. | H0 |
| UIR | The IR used in this course (from 10-411). | H0 |
| UOp | One micro-operation in UIR: an operation plus its inputs. | B1 |
| Hash-consing | Keeping each distinct UOp only once, by looking it up before creating it. | B1 |
| Graph | Like a tree, but one node may have several parents. | B1 |
| Rewrite rule | A pattern and its replacement, used to simplify the graph. | B1 |
| Fixpoint | The state where applying all rules changes nothing anymore. | B1 |
| Address | The number of a slot in memory. | H1 |
| Value | The data stored in a slot. | H1 |
| Shape | How many rows, columns, … a tensor has, e.g. (2, 3). | H3 |
| Stride | How many slots you skip in memory to move one step along an axis. | H3 |
| View | A way of reading memory as a grid without copying it. | H3 |
