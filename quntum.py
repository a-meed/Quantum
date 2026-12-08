import numpy as np
import math
from pylatexenc.latex2text import LatexNodes2Text as latex
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


class Qubit:
    @staticmethod
    def is_unitary(m):
        return np.allclose(m.conj().T @ m, np.eye(m.shape[0]))

    @staticmethod
    def is_hermitian_conjugate(m):
        return np.allclose(m, m.conj().T)

    @staticmethod
    def is_density_matrix(m):

        m = np.asarray(m, dtype=complex)

        if m.ndim != 2 or m.shape[0] != m.shape[1]:
            return False


        if not np.allclose(m, m.conj().T):
            return False


        if not np.isclose(np.trace(m), 1):
            return False


        eigenvalues = np.linalg.eigvalsh(m)

        return np.all(eigenvalues >= -1e-10)


class Math:
    @staticmethod
    def inner_product(a, b):
        return np.vdot(a, b)

    @staticmethod
    def outer_product(a, b):
        return np.outer(np.asarray(a).reshape(-1), np.asarray(b).reshape(-1).conj())

    @staticmethod
    def tensor_product(a, b):
        return np.kron(a, b)

    @staticmethod
    def matrix_product(a, b):
        return np.matmul(a, b)

    @staticmethod
    def density_matrix(state):

        state = np.asarray(state, dtype=complex)

        if state.ndim == 2 and 1 in state.shape:
            state = state.reshape(-1)

        if state.ndim != 1:
            raise ValueError("State must be a one-dimensional vector.")

        norm = np.linalg.norm(state)

        if not np.isclose(norm, 1):
            raise ValueError("State must be normalized.")

        return np.outer(state, state.conj())

    @staticmethod
    def mixed_density_matrix(states, probabilities):

        states = [np.asarray(state, dtype=complex).reshape(-1) for state in states]

        probabilities = np.asarray(probabilities, dtype=float)

        if len(states) == 0:
            raise ValueError("At least one state is required.")

        if probabilities.ndim != 1 or len(states) != len(probabilities):
            raise ValueError("States and probabilities must have the same length.")

        if np.any(probabilities < 0):
            raise ValueError("Probabilities cannot be negative.")

        if not np.isclose(np.sum(probabilities), 1):
            raise ValueError("Probabilities must sum to 1.")

        dimension = len(states[0])

        rho = np.zeros((dimension, dimension), dtype=complex)

        for state, probability in zip(states, probabilities):

            if len(state) != dimension:
                raise ValueError("All states must have the same dimension.")

            if not np.isclose(np.linalg.norm(state), 1):
                raise ValueError("All states must be normalized.")

            rho += probability * np.outer(state, state.conj())

        return rho


class Gates:
    @staticmethod
    def pauli_x():
        return np.array([[0, 1], [1, 0]], dtype=complex)

    @staticmethod
    def pauli_y():
        return np.array([[0, -1j], [1j, 0]], dtype=complex)

    @staticmethod
    def pauli_z():
        return np.array([[1, 0], [0, -1]], dtype=complex)

    @staticmethod
    def hadamard():
        return (1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]], dtype=complex)

    @staticmethod
    def cnot():
        return np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], dtype=complex)

    @staticmethod
    def c_phase(theta=np.pi):
        return np.diag([1, 1, 1, np.exp(1j * theta)])

    @staticmethod
    def swap():
        return np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], dtype=complex)

    @staticmethod
    def toffoli():
        return np.eye(8, dtype=complex)[[0, 1, 2, 3, 4, 5, 7, 6]]

    @staticmethod
    def t():
        return np.diag([1, np.exp(1j * np.pi / 4)])

    @staticmethod
    def s():
        return np.diag([1, 1j])

    @staticmethod
    def bell():
        return Gates.cnot(False) @ np.kron(Gates.hadamard(False), np.eye(2))

    @staticmethod
    def t_conj():
        return np.diag([1, np.exp(-1j * np.pi / 4)])

    @staticmethod
    def s_conj():
        return np.diag([1, -1j])


class Bloch:
    @staticmethod
    def validate_state(state):

        state = np.asarray(state, dtype=complex).flatten()

        if state.shape != (2,):
            raise ValueError("State must contain exactly 2 amplitudes.")

        norm = np.linalg.norm(state)

        if not np.isclose(norm, 1):
            raise ValueError("State must be normalized.")

        return state

    @staticmethod
    def calculate_coordinates(state):

        alpha, beta = state

        x = 2 * np.real(np.conj(alpha) * beta)
        y = 2 * np.imag(np.conj(alpha) * beta)
        z = abs(alpha) ** 2 - abs(beta) ** 2

        return x, y, z

    @staticmethod
    def calculate_phase(state):

        alpha, beta = state

        if abs(alpha) > 1e-12 and abs(beta) > 1e-12:
            return np.angle(np.conj(alpha) * beta)

        return None

    @staticmethod
    def create_sphere():

        u = np.linspace(0, 2 * np.pi, 80)
        v = np.linspace(0, np.pi, 80)

        X = np.outer(np.cos(u), np.sin(v))
        Y = np.outer(np.sin(u), np.sin(v))
        Z = np.outer(np.ones_like(u), np.cos(v))

        return X, Y, Z

    @staticmethod
    def create_figure():

        fig = plt.figure(figsize=(20, 5))

        axes = [
            fig.add_subplot(141, projection="3d"),
            fig.add_subplot(142, projection="3d"),
            fig.add_subplot(143, projection="3d"),
            fig.add_subplot(144, projection="3d"),
        ]

        titles = [
            "Full Sphere",
            "Green - State Vector",
            "Red - Relative Phase",
            "Blue - Direction",
        ]

        return fig, axes, titles

    @staticmethod
    def configure_axes(axes, titles, X, Y, Z):

        for ax, title in zip(axes, titles):

            ax.plot_surface(X, Y, Z, color="lightgray", alpha=0.12, edgecolor="gray", linewidth=0.2)

            ax.set_xlim([-1.3, 1.3])
            ax.set_ylim([-1.3, 1.3])
            ax.set_zlim([-1.3, 1.3])

            ax.set_box_aspect([1, 1, 1])
            ax.set_title(title)

            ax.set_xlabel("X")
            ax.set_ylabel("Y")
            ax.set_zlabel("Z")

    @staticmethod
    def draw_state_vector(ax, x, y, z):

        ax.quiver(0, 0, 0, x, y, z, color="green", linewidth=3)

        ax.scatter(x, y, z, color="green", s=60)

    @staticmethod
    def draw_phase(ax, x, y, phi):

        if phi is None:

            ax.text2D(0.1, 0.9, "Relative phase undefined at pole", transform=ax.transAxes)
            return

        angles = np.linspace(0, phi, 100)

        radius = np.sqrt(x**2 + y**2)

        arc_x = radius * np.cos(angles)
        arc_y = radius * np.sin(angles)

        ax.plot(arc_x, arc_y, np.zeros_like(angles), color="red", linewidth=3)

        ax.quiver(0, 0, 0, x, y, 0, color="red", linewidth=2)

    @staticmethod
    def draw_direction(ax, x, y, z):

        ax.quiver(0, 0, 0, x, y, z, color="blue", linewidth=3)

        ax.plot([0, x], [0, y], [0, 0], color="blue", linestyle="--")

        ax.plot([x, x], [y, y], [0, z], color="blue", linestyle="--")

    @staticmethod
    def bloch_sphere(state):

        state = Bloch.validate_state(state)

        x, y, z = Bloch.calculate_coordinates(state)

        phi = Bloch.calculate_phase(state)

        X, Y, Z = Bloch.create_sphere()

        fig, axes, titles = Bloch.create_figure()

        Bloch.configure_axes(axes, titles, X, Y, Z)

        Bloch.draw_state_vector(axes[0], x, y, z)

        Bloch.draw_state_vector(axes[1], x, y, z)

        Bloch.draw_phase(axes[2], x, y, phi)

        Bloch.draw_direction(axes[3], x, y, z)

        plt.tight_layout()
        plt.show()


class Algorithms:
    @staticmethod
    def qft(num_qubits: int, inverse: bool):
        if not isinstance(num_qubits, (int, np.integer)) or isinstance(num_qubits, bool):
            raise TypeError("Number of qubits must be an integer.")

        if num_qubits < 1:
            raise ValueError("Number of qubits must be at least 1.")

        N = 2**num_qubits

        indices = np.arange(N)

        sign = -1 if inverse else 1

        matrix = np.exp(sign * 2j * np.pi * np.outer(indices, indices) / N) / np.sqrt(N)

        return matrix



    @staticmethod
    def grover(num_qubits: int, marked_states, iterations: int = None, return_probabilities: bool = False):

        if not isinstance(num_qubits, (int, np.integer)) or isinstance(num_qubits, bool):
            raise TypeError("Number of qubits must be an integer.")

        if num_qubits < 1:
            raise ValueError("Number of qubits must be at least 1.")

        N = 2**num_qubits

        if np.isscalar(marked_states):
            marked_states = [marked_states]
        else:
            marked_states = list(marked_states)

        if not marked_states:
            raise ValueError("At least one marked state is required.")

        if any(isinstance(state, bool) or not isinstance(state, (int, np.integer)) for state in marked_states):
            raise TypeError("Marked states must be integers.")

        marked_states = sorted(set(int(state) for state in marked_states))

        if any(state < 0 or state >= N for state in marked_states):
            raise ValueError("Marked state is outside the search space.")

        M = len(marked_states)

        if iterations is None:

            if M == N:
                iterations = 0

            else:
                theta = np.arcsin(np.sqrt(M / N))

                iterations = max(0, int(round(np.pi / (4 * theta) - 0.5)))

        if not isinstance(iterations, (int, np.integer)) or isinstance(
            iterations, bool
        ):
            raise TypeError("Iterations must be an integer.")

        if iterations < 0:
            raise ValueError("Iterations cannot be negative.")

        state = np.full(N, 1 / np.sqrt(N), dtype=complex)

        oracle = np.ones(N, dtype=complex)

        oracle[marked_states] = -1

        for _ in range(iterations):

            state *= oracle

            state = 2 * np.mean(state) - state

        if return_probabilities:

            return {
                "state": state,
                "probabilities": np.abs(state) ** 2,
                "iterations": iterations,
            }

        return state

    @staticmethod
    def _is_prime(n):

        if n < 2:
            return False

        if n == 2:
            return True

        if n % 2 == 0:
            return False

        for i in range(3, math.isqrt(n) + 1, 2):

            if n % i == 0:
                return False

        return True

    @staticmethod
    def _find_order(a, N):

        value = 1

        for r in range(1, N + 1):

            value = (value * a) % N

            if value == 1:
                return r

        return None

    @staticmethod
    def shor(N: int, a: int = None):

        if not isinstance(N, (int, np.integer)) or isinstance(N, bool):
            raise TypeError("N must be an integer.")

        N = int(N)

        if N < 2:
            raise ValueError("N must be at least 2.")

        if a is not None:

            if not isinstance(a, (int, np.integer)) or isinstance(a, bool):
                raise TypeError("a must be an integer.")

            a = int(a)

            if not 2 <= a < N:
                raise ValueError("a must satisfy 2 <= a < N.")

        if Algorithms._is_prime(N):
            return None

        if N % 2 == 0:
            return (2, N // 2)

        bases = [a] if a is not None else range(2, N)

        for base in bases:

            g = math.gcd(base, N)

            if 1 < g < N:
                return tuple(sorted((g, N // g)))

            r = Algorithms._find_order(base, N)

            if r is None or r % 2 != 0:
                continue

            x = pow(base, r // 2, N)

            if x == 1 or x == N - 1:
                continue

            p = math.gcd(x - 1, N)
            q = math.gcd(x + 1, N)

            if 1 < p < N:
                return tuple(sorted((p, N // p)))

            if 1 < q < N:
                return tuple(sorted((q, N // q)))

        return None

    @staticmethod
    def _validate_bits(bits, name="bits"):

        if not isinstance(bits, str):
            raise TypeError(f"{name} must be a binary string.")

        if not bits or any(bit not in "01" for bit in bits):
            raise ValueError(f"{name} must contain only 0 and 1.")

        return bits

    @staticmethod
    def _simulate(circuit, shots=1024, seed_simulator=None):

        if not isinstance(shots, int) or isinstance(shots, bool) or shots < 1:
            raise ValueError("Shots must be a positive integer.")

        simulator = AerSimulator()

        compiled = transpile(circuit, simulator)

        options = {"shots": shots}

        if seed_simulator is not None:
            options["seed_simulator"] = seed_simulator

        job = simulator.run(compiled, **options)

        result = job.result()

        return result.get_counts(compiled)

    @staticmethod
    def deutsch_jozsa(
        num_qubits: int,
        oracle_type="balanced",
        secret=None,
        constant_value=0,
        shots=1024,
        seed_simulator=None
    ):

        if (
            not isinstance(num_qubits, int)
            or isinstance(num_qubits, bool)
            or num_qubits < 1
        ):
            raise ValueError("num_qubits must be a positive integer.")

        oracle_type = oracle_type.lower()

        if oracle_type not in ("constant", "balanced"):
            raise ValueError("oracle_type must be constant or balanced.")

        if oracle_type == "constant":

            if constant_value not in (0, 1):
                raise ValueError("constant_value must be 0 or 1.")

        else:

            if secret is None:
                secret = "1" + "0" * (num_qubits - 1)

            secret = Algorithms._validate_bits(secret, "secret")

            if len(secret) != num_qubits:
                raise ValueError("Secret length must match num_qubits.")

            if "1" not in secret:
                raise ValueError("Balanced oracle requires a non-zero secret.")

        qc = QuantumCircuit(num_qubits + 1, num_qubits, name="Deutsch-Jozsa")

        ancilla = num_qubits

        qc.x(ancilla)

        qc.h(range(num_qubits + 1))

        qc.barrier()

        if oracle_type == "constant":

            if constant_value == 1:
                qc.x(ancilla)

        else:

            for i, bit in enumerate(reversed(secret)):

                if bit == "1":
                    qc.cx(i, ancilla)

        qc.barrier()

        qc.h(range(num_qubits))

        for i in range(num_qubits):
            qc.measure(i, i)

        counts = Algorithms._simulate(qc, shots, seed_simulator)

        zero_state = "0" * num_qubits

        classification = "constant" if set(counts) == {zero_state} else "balanced"

        return {
            "algorithm": "Deutsch-Jozsa",
            "classification": classification,
            "counts": counts,
            "circuit": qc,
            "shots": shots,
        }

    @staticmethod
    def bernstein_vazirani(
        secret: str, offset=0, shots=1024, seed_simulator=None
    ):

        secret = Algorithms._validate_bits(secret, "secret")

        if offset not in (0, 1):
            raise ValueError("offset must be 0 or 1.")

        num_qubits = len(secret)

        qc = QuantumCircuit(num_qubits + 1, num_qubits, name="Bernstein-Vazirani")

        ancilla = num_qubits

        qc.x(ancilla)

        qc.h(range(num_qubits + 1))

        qc.barrier()

        for i, bit in enumerate(reversed(secret)):

            if bit == "1":
                qc.cx(i, ancilla)

        if offset == 1:
            qc.x(ancilla)

        qc.barrier()

        qc.h(range(num_qubits))

        for i in range(num_qubits):
            qc.measure(i, i)

        counts = Algorithms._simulate(qc, shots, seed_simulator)

        recovered_secret = max(counts, key=counts.get)

        return {
            "algorithm": "Bernstein-Vazirani",
            "secret": recovered_secret,
            "success": recovered_secret == secret,
            "counts": counts,
            "circuit": qc,
            "shots": shots,
        }

    @staticmethod
    def _gf2_nullspace(rows, num_qubits):

        matrix = [list(row) for row in set(tuple(row) for row in rows) if any(row)]

        pivot_columns = []
        pivot_row = 0

        for col in range(num_qubits):

            pivot = next(
                (r for r in range(pivot_row, len(matrix)) if matrix[r][col] == 1), None
            )

            if pivot is None:
                continue

            matrix[pivot_row], matrix[pivot] = (matrix[pivot], matrix[pivot_row])
            for r in range(len(matrix)):

                if r != pivot_row and matrix[r][col] == 1:

                    matrix[r] = [a ^ b for a, b in zip(matrix[r], matrix[pivot_row])]

            pivot_columns.append(col)

            pivot_row += 1

            if pivot_row == len(matrix):
                break

        rank = pivot_row

        if rank != num_qubits - 1:
            return None, rank

        free_columns = [col for col in range(num_qubits) if col not in pivot_columns]

        solution = [0] * num_qubits

        solution[free_columns[0]] = 1

        for r, pivot_col in reversed(list(enumerate(pivot_columns))):

            value = 0

            for col in range(num_qubits):

                if col != pivot_col:
                    value ^= matrix[r][col] & solution[col]

            solution[pivot_col] = value

        return solution, rank

    @staticmethod
    def simon(secret: str, shots=2048, seed_simulator=None):

        secret = Algorithms._validate_bits(secret, "secret")

        if "1" not in secret:
            raise ValueError("Simon secret must be non-zero.")

        num_qubits = len(secret)

        qc = QuantumCircuit(2 * num_qubits, num_qubits, name="Simon")

        qc.h(range(num_qubits))

        qc.barrier()

        secret_lsb = secret[::-1]

        pivot = secret_lsb.index("1")

        for i in range(num_qubits):

            if i == pivot:
                continue

            qc.cx(i, num_qubits + i)

            if secret_lsb[i] == "1":
                qc.cx(pivot, num_qubits + i)

        qc.barrier()

        qc.h(range(num_qubits))

        for i in range(num_qubits):
            qc.measure(i, i)

        counts = Algorithms._simulate(qc, shots, seed_simulator)

        equations = []

        for bitstring in counts:

            bitstring = bitstring.replace(" ", "")

            row = [int(bit) for bit in bitstring[::-1]]

            if any(row):
                equations.append(row)

        solution, rank = Algorithms._gf2_nullspace(equations, num_qubits)

        recovered_secret = None

        if solution is not None:

            recovered_secret = "".join(str(bit) for bit in solution[::-1])

        return {
            "algorithm": "Simon",
            "secret": recovered_secret,
            "rank": rank,
            "required_rank": num_qubits - 1,
            "equations": len(set(tuple(row) for row in equations)),
            "counts": counts,
            "circuit": qc,
            "shots": shots,
        }
