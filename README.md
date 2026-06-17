# HPSC Coursework: Scientific Computing on Anvil

Four homework projects for a High Performance Scientific Computing course, progressing from basic serial programming and automation up through OpenMP parallelization and formal scaling analysis on the Anvil supercomputer.

---

## Homework 1: Compound Interest Growth & π Approximation

Two independent C programs, each paired with shell automation and a Python plot of the results.

**Compound interest growth.** `money.c` takes a number of years as input and computes the accumulated value of an initial investment using the standard compound interest formula (via `pow()` from `math.h`), printing the result to two decimal places. A shell script compiles the program, runs it for every year from 1 to 10, and writes the year and resulting amount to `money.txt`. A Python script (matplotlib and NumPy) then reads that file and plots accumulated amount against number of years.

**π approximation via the Leibniz series.** `pi.c` takes N (the number of terms to sum) as a command-line argument and approximates π using the Leibniz formula, comparing the result against the true value of π from `math.h` and reporting the error. A shell script compiles it and runs it for every N from 1 to 100, saving N, the approximation, and the error to `pi.txt`. The accompanying plot shows two views of the same run: the error shrinking steadily as N grows, and the approximation itself oscillating with decreasing amplitude as it converges toward π.

### Files
```
HW1/
├── money.c
├── pi.c
├── money.txt          # year, accumulated amount (N = 1-10)
└── pi.txt              # N, pi(N), Err(N) (N = 1-100)
```

---

## Homework 2: Serial Monte Carlo Integration

A first implementation of Monte Carlo integration in C. `monte.c` estimates a 10-dimensional integral via random sampling given a sample size N, validated against a case where the exact answer is already known so the estimate's error can be measured directly against ground truth. A shell script handles compiling and running the program, and a Python script plots relative error against number of samples, showing the estimate tightening up as N grows.

### Files
```
HW2/
├── monte.c              # serial Monte Carlo integration
├── monte.py / monte.sh  # automation and plotting
└── monte_results.dat
```

---

## Homework 3: Parallelizing Monte Carlo with OpenMP

Taking the serial Monte Carlo code from Homework 2 and parallelizing it with OpenMP (`monte_carlo.c`): each thread draws independent random samples, evaluates the function, and contributes to a shared sum via a reduction, with a thread-safe random number generator to avoid correlated draws across threads. A separate timing variant (`monte_timing.c`) measures wall-clock time with OpenMP's `omp_get_wtime()`, compared against Unix's `time` command. At 2 threads the run lands at an integral estimate of ≈1024.03 with a relative error of ≈2.81e-05; at 4 threads, ≈1023.99 with a relative error of ≈5.39e-06, with `omp_get_wtime()` clocking the run at roughly 3.21 seconds, a noticeably more precise measurement than Unix's `time`.

### Files
```
HW3/
├── monte_carlo.c                         # OpenMP-parallelized version
├── monte_timing.c                        # wall-time benchmarking variant
├── plt.py / monte_carlo.sh               # automation and plotting
└── output_2_threads.dat / output_4_threads.dat
```

---

## Homework 4: Scaling Tests on the Rastrigin Function

Applying the same Monte Carlo approach to the more complex Rastrigin function, then formally testing scalability on Anvil two ways: a strong scaling test (problem size fixed at 10⁸, thread count varied, measuring speedup) and a weak scaling test (problem size and thread count scaled together, measuring efficiency), each submitted as a SLURM job script.

### Files
```
HW4/
├── monte_rastrigin.c                # Monte Carlo applied to the Rastrigin function
├── strong.py / weak.py               # plotting for each scaling test
├── strong.job / weak.job             # SLURM job scripts
└── strong_scale.dat / weak_scale.dat
```

---

## Tech Stack

C, OpenMP, SLURM, Bash, Python (Matplotlib, NumPy)

## Repository Structure

```
.
├── HW1/
├── HW2/
├── HW3/
├── HW4/
└── README.md
```
