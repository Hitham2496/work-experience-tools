# Genome Analysis Tools

This repository is created to host some simple genome analysis tools, and is currently incomplete.

The language used throughout the project is Python, the end goal is to create a small Python library that performs basic genome analysis on sequence data.

The aim of the project is to develop the code required, in keeping with good practices i.e. using **version control** with GitLab and developing in a **test-driven** way.

We will also introduce you to the concept of **continuous integration** (**CI**) and **continuous deployment** (**CD**), to automate critical parts of the development process.

## Genome analysis: crash course

Genomic sequences are composed from **strings** of arbitrary length, referred to as **reads**.

Reads and genomes are constructed from the alphabet: {*A*, *T*, *C*, *G*}.

Each character from the alphabet is referred to as a **base**, and the number of bases in a sequence or read is its **length**.

For DNA, each base has a **complement**, *A* is the complement of *T* (and vice versa), and *C* is the complement of *G* (and vice versa).

The **complement** of a read or sequence is the read formed by taking the complement of each base (i.e. swapping *A* with *T*, *C* with *G*, and vice versa).

DNA is constructed by a sequence paired with its **reverse complement** i.e. the complement of the sequence, reversed.

E.g. for the short read *ATCG*, the **complement** is *TAGC*, and the reverse complement is *CGAT*

### Pairwise alignment

**Alignment** is the process of composing **reads** into genome **sequences**.

There are many complex methods of aligning reads, but this project focuses on a simple method of analysing two reads for how well-aligned they are - **pairwise alignment**

This method of alignment can be expressed as a **dot matrix** - a plot with two axes showing how similar the genome reads are to each other at each base location. If the bases are equal at a position, the value of the matrix at that location is 1, otherwise the value is 0.

As an example, below is the dot matrix comparing the read *TAAG* with *ATAG*:

|       | **A** | **T** | **A** | **G** |
|-------|-------|-------|-------|-------|
| **T** | 0     | 1     | 0     | 0     |
| **A** | 1     | 0     | 1     | 0     |
| **A** | 1     | 0     | 1     | 0     |
| **G** | 0     | 0     | 0     | 1     |

A dot matrix can equally be produced to compare a read with itself, such as the dot matrix below aligning *ATAG* with *ATAG*:

|       | **A** | **T** | **A** | **G** |
|-------|-------|-------|-------|-------|
| **A** | 1     | 0     | 1     | 0     |
| **T** | 0     | 1     | 0     | 0     |
| **A** | 1     | 0     | 1     | 0     |
| **G** | 0     | 0     | 0     | 1     |

For the purposes of the project, we will require reads of equal lengths to be compared.

## Basic Git

Git is a powerful tool for **version control** - making sure that previous versions of code are documented and accessible while developing, and coordinating the development of projects within teams.

Code is split into **branches** that diverge and **merge** as features are developed. The default branch is referred to as **master** (or **main**)

The repository you are looking at online is referred to as the **remote** (or **origin**), you will need to have your own copy to develop on. Your own copy is referred to as the **local** repository. This is done by **cloning**, in your terminal run the command:

```
git clone https://gitlab.internal.sanger.ac.uk/work-experience-2025/genome-analysis-tools.git
cd genome-analysis-tools
```

When you have your local copy, you can **checkout** a new **branch** by running:

```
git checkout -b feat/some-descriptive-name
```

We follow the [GitFlow](https://ssg-confluence.internal.sanger.ac.uk/display/ISG/GitLab+process+flow) convention for assigning branch names - **feature** branch names start with `feat/`, bug fixes start with `fix/`, etc. 

You can make the changes required to the files you are working on and then add them to your branch by **committing**, this requires you to write a short message describing the changes:

```
git add /path/to/file/you/have/edited
git commit -m "A short, descriptive message for the change, preferrably starting with a verb"
```

It is best to make **atomic commits**, i.e. small changes at a time with well-described commit messages, so that changes are easier to track.

You can then **push** the changes from the branch on your **local** repostitory to the **remote** with:

```
git push
```

Then, when you are developing locally, you should run:

```
git pull
```

to make sure you have any modifications made to the **remote** by you or your collaborators before starting to make more changes.

When you are happy with the changes, you should make a **merge request** on the **remote** repository, requesting to merge the **feature branch** into the **master** branch. The changes will be reviewed by a colleague who will make comments for anything that needs to be reviewed and then accept the request.

This will merge the changes from the **feature branch** into **master**.

**NOTE**: This will be difficult the frst few times! However, learning version control gives you a powerful skill set this early in your career since it is a crucial aspect of modern software development.

## The task:

Complete the required for the library, following a **test-driven** approach and making use of **version control** with Git.

You should write tests **before** writing the code, and learn to make **small changes** to the code at a time.

The functionality you are required to add is:

1. A function to calculate the **complement** and **reverse complement** of a read:
    - this should be one function, which by default calculates the **reverse complement** unless told not to - in which case it should return the **complement**
    - the function should raise an **appropriate**, **comprehensible** error if the input is incorrect
    - tests should be written to guide the development and verify that the function behaves as expected

2. A function to calculate **pairwise align** sequence reads:
    - if given **one** sequence only as input, this function should return the dot matrix for that sequence compared against itself.
    - if given **two** sequences as input, the function should return the dot matrix for the first (vertical axis) compared with the second (horizontal axis)
    - appropriate, comprehensible errors should be raised for sequences that are of **differing lengths** or do not draw from the alphabet (as for 1.)
    - the development should be guided by tests to incur the required behaviour

You should then read about **continuous integration** and **development**, and construct a pipeline in GitLab to automate the building and testing of the library.

## Venvs

Here's a quick how-to of how to set up a venv, which may be useful for working with **pytest**

1. Make your venv (give it a own name of your own choice, you don't have to call it your-venv-name)
```
python3 -m venv your-venv-name
```

2. Activate the venv
```
source  your-venv-name/bin/activate
```

3. Install pytest
```
pip install pytest
```

4. Try using it
```
pytest
```

If it's not installed, you'll get e.g. `pytest not found` error. 

 
