# Quantum Computing – Mathematical Reference

# 1. Unitary Matrix

A matrix \(U\) is Unitary if:

$$
U^\dagger U = UU^\dagger = I
$$

### Hermitian Adjoint

$$
U^\dagger = (U^*)^T
$$

### Inverse

$$
U^{-1} = U^\dagger
$$

### Determinant Property

$$
|\det(U)|=1
$$

---

# 2. Hermitian

### Hermitian Conjugate

$$
A^\dagger = (A^*)^T
$$

### Hermitian Matrix

$$
A^\dagger = A
$$

### Eigenvalues

$$
\lambda_i \in \mathbb{R}
$$

All eigenvalues of a Hermitian matrix are real.

---

# 3. Density Matrix

A Density Matrix represents the quantum state of a system.

### Attributes

**1. Hermitian**

$$
\rho = \rho^\dagger
$$

**2. Positive Semidefinite**

$$
\rho \succeq 0
$$

$$
\lambda_i(\rho)\geq 0 \quad \forall i
$$

$$
\langle v|\rho|v\rangle\geq 0
$$

**3. Trace = 1**

$$
\operatorname{Tr}(\rho)=1
$$

### Pure State

$$
\rho=|\psi\rangle\langle\psi|
$$

$$
\rho=|\psi\rangle(|\psi\rangle)^\dagger
$$

**Purity:**

$$
\operatorname{Tr}(\rho^2)=1
$$

### Mixed State

$$
\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|
$$

**Attributes:**

$$
p_i\geq 0
$$

$$
\sum_i p_i=1
$$

**Purity:**

$$
\operatorname{Tr}(\rho^2)<1
$$

### General Purity Condition

$$
\operatorname{Tr}(\rho^2)\leq 1
$$

---

# 4. Matrix Product

$$
C=A\times B
$$

For:

$$
A_{m\times n},\quad B_{n\times p}
$$

The result is:

$$
C_{m\times p}
$$

Matrix multiplication is generally non-commutative:

$$
AB\neq BA
$$

---

# 5. Inner Product

$$
\langle a|b\rangle
$$

For complex vectors:

$$
\langle a|b\rangle=\sum_i a_i^*b_i
$$

The result is a Scalar.

---

# 6. Outer Product

$$
|a\rangle\langle b|
$$

The result is a Matrix.

---

# 7. Tensor Product

$$
|A\rangle\otimes|B\rangle
$$

For two qubits:

$$
|0\rangle=
\begin{bmatrix}
1\\0
\end{bmatrix}
$$

$$
|1\rangle=
\begin{bmatrix}
0\\1
\end{bmatrix}
$$

Example:

$$
|0\rangle\otimes|1\rangle=
\begin{bmatrix}
0\\1\\0\\0
\end{bmatrix}
=|01\rangle
$$

---

# 8. Quantum Gates

## Pauli X

$$
\sigma_x=
\begin{bmatrix}
0&1\\
1&0
\end{bmatrix}
$$

## Pauli Y

$$
\sigma_y=
\begin{bmatrix}
0&-i\\
i&0
\end{bmatrix}
$$

## Pauli Z

$$
\sigma_z=
\begin{bmatrix}
1&0\\
0&-1
\end{bmatrix}
$$

## Hadamard

$$
H=\frac{1}{\sqrt{2}}
\begin{bmatrix}
1&1\\
1&-1
\end{bmatrix}
$$

## CNOT

$$
CNOT=
\begin{bmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&0&1\\
0&0&1&0
\end{bmatrix}
$$

## Controlled Phase

$$
CP(\theta)=
\begin{bmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&1&0\\
0&0&0&e^{i\theta}
\end{bmatrix}
$$

## SWAP

$$
SWAP=
\begin{bmatrix}
1&0&0&0\\
0&0&1&0\\
0&1&0&0\\
0&0&0&1
\end{bmatrix}
$$

## Toffoli (CCNOT)

$$
CCNOT=
\begin{bmatrix}
1&0&0&0&0&0&0&0\\
0&1&0&0&0&0&0&0\\
0&0&1&0&0&0&0&0\\
0&0&0&1&0&0&0&0\\
0&0&0&0&1&0&0&0\\
0&0&0&0&0&1&0&0\\
0&0&0&0&0&0&0&1\\
0&0&0&0&0&0&1&0
\end{bmatrix}
$$

## T Gate

$$
T=
\begin{bmatrix}
1&0\\
0&e^{i\pi/4}
\end{bmatrix}
$$

### T Adjoint

$$
T^\dagger=
\begin{bmatrix}
1&0\\
0&e^{-i\pi/4}
\end{bmatrix}
$$

## S Gate

$$
S=
\begin{bmatrix}
1&0\\
0&i
\end{bmatrix}
$$

### S Adjoint

$$
S^\dagger=
\begin{bmatrix}
1&0\\
0&-i
\end{bmatrix}
$$

---

# 9. Bell States

### Bell Circuit

$$
U_{\text{Bell}}=CNOT(H\otimes I)
$$

### Four Bell States

**1. Phi Plus**

$$
|\Phi^+\rangle=
\frac{1}{\sqrt{2}}(|00\rangle+|11\rangle)
$$

**2. Phi Minus**

$$
|\Phi^-\rangle=
\frac{1}{\sqrt{2}}(|00\rangle-|11\rangle)
$$

**3. Psi Plus**

$$
|\Psi^+\rangle=
\frac{1}{\sqrt{2}}(|01\rangle+|10\rangle)
$$

**4. Psi Minus**

$$
|\Psi^-\rangle=
\frac{1}{\sqrt{2}}(|01\rangle-|10\rangle)
$$

### Orthogonality

$$
\langle B_i|B_j\rangle=\delta_{ij}
$$

The four Bell states form an orthonormal basis for a two-qubit Hilbert space.

---

# 10. Quantum Fourier Transform (QFT)

$$
QFT|x\rangle=
\frac{1}{\sqrt{N}}
\sum_{y=0}^{N-1}
e^{2\pi ixy/N}|y\rangle
$$

### Inverse QFT

$$
QFT^\dagger|x\rangle=
\frac{1}{\sqrt{N}}
\sum_{y=0}^{N-1}
e^{-2\pi ixy/N}|y\rangle
$$

### Parameters

$$
N=2^n
$$

$$
\omega=e^{2\pi i/N}
$$

### Matrix Representation

$$
QFT_N=
\frac{1}{\sqrt N}
\begin{bmatrix}
1&1&1&\cdots&1\\
1&\omega&\omega^2&\cdots&\omega^{N-1}\\
1&\omega^2&\omega^4&\cdots&\omega^{2(N-1)}\\
\vdots&\vdots&\vdots&\ddots&\vdots\\
1&\omega^{N-1}&\omega^{2(N-1)}&\cdots&\omega^{(N-1)^2}
\end{bmatrix}
$$

---

# 11. Grover's Algorithm

### Grover Operator

$$
G=(2|s\rangle\langle s|-I)O_f
$$

Where:

- \(|s\rangle\): Uniform initial state (Uniform Superposition).
- \(O_f\): Oracle, which applies a phase flip to marked states.
- \(2|s\rangle\langle s|-I\): Diffusion operator.

### State After k Iterations

$$
|\psi_k\rangle=G^k|s\rangle
$$

### Probability of Finding a Marked State

$$
P(\text{marked})=\sin^2((2k+1)\theta)
$$

$$
\sin^2(\theta)=\frac{M}{N}
$$

Where:

- \(N\): Total number of states.
- \(M\): Number of marked states.
- \(k\): Number of Grover iterations.

### Optimal Iteration Count

$$
k_{\text{opt}}\approx
\frac{\pi}{4\theta}-\frac{1}{2}
$$

---

# 12. Shor's Algorithm

Shor's Algorithm is used for integer factorization.

### Step 1: Select a

$$
1<a<N
$$

### Step 2: Calculate GCD

$$
\gcd(a,N)
$$

If:

$$
\gcd(a,N)>1
$$

A non-trivial factor of \(N\) has already been found.

Otherwise:

$$
\gcd(a,N)=1
$$

### Step 3: Find the Order

Find the smallest positive integer \(r\) satisfying:

$$
a^r\equiv1\pmod N
$$

### Step 4: Check Evenness

$$
r\equiv0\pmod 2
$$

If \(r\) is odd, select another value of \(a\).

### Step 5: Calculate x

$$
x=a^{r/2}\pmod N
$$

### Step 6: Check Non-Triviality

$$
x\not\equiv\pm1\pmod N
$$

If this condition fails, select another value of \(a\).

### Step 7: Calculate Factors

$$
p=\gcd(x-1,N)
$$

$$
q=\gcd(x+1,N)
$$

### Final Result

$$
N=p\times q
$$

---

# 13. Deutsch-Jozsa Algorithm

### Oracle

$$
U_f|x\rangle|y\rangle=
|x\rangle|y\oplus f(x)\rangle
$$

### Constant Function

$$
f(x)=c\qquad \forall x
$$

The output is identical for every input.

### Balanced Function

$$
|\{x:f(x)=0\}|=
|\{x:f(x)=1\}|=2^{n-1}
$$

Exactly half of the inputs produce 0, and the other half produce 1.

### Promise

The function is guaranteed to be either Constant or Balanced.

---

# 14. Bernstein-Vazirani Algorithm

### Hidden Function

$$
f(x)=s\cdot x\oplus b
$$

### Secret String

$$
s=(s_1,s_2,\ldots,s_n)
$$

### Binary Inner Product

$$
s\cdot x=
\bigoplus_{i=1}^{n}s_ix_i
$$

### Domain

$$
x,s\in\{0,1\}^n
$$

$$
b\in\{0,1\}
$$

The inner product is performed over the binary field \(GF(2)\), meaning additions are calculated using XOR.

### Objective

Find the hidden bit string \(s\).

---

# 15. Simon's Algorithm

### Hidden Period Property

$$
f(x)=f(y)
\iff
y=x\quad\text{or}\quad y=x\oplus s
$$

### Equivalent Condition

$$
x\oplus y\in\{0^n,s\}
$$

### Secret String

$$
s\in\{0,1\}^n
$$

$$
s\neq0^n
$$

### Measurement Equation

$$
z\cdot s=0\pmod 2
$$

### Binary Inner Product

$$
z\cdot s=
\bigoplus_{i=1}^{n}z_is_i
$$

Where:

- \(s\): Hidden bit string.
- \(z\): Measured bit string.
- \(n\): Number of input qubits.

By collecting enough independent measurement results, the hidden string \(s\) can be recovered by solving a system of linear equations over \(GF(2)\).
