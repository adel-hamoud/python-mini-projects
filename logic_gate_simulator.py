from itertools import product

GATES = ("NOT", "AND", "OR", "XOR", "NAND", "NOR")


def validate_inputs(inputs):
    """Make sure every input is a valid binary digit (0 or 1)."""
    bits = []
    for value in inputs:
        if value not in (0, 1):
            raise ValueError(f"Invalid input {value}: only 0 or 1 allowed")
        bits.append(int(value))
    return bits


def evaluate_gate(gate_type, inputs):
    """Evaluate a logic gate for a list of binary inputs and return 0 or 1."""
    g = gate_type.upper()
    if g not in GATES:
        raise ValueError(f"Unknown gate: {gate_type}")
    bits = validate_inputs(inputs)

    if g == "NOT":
        if len(bits) != 1:
            raise ValueError("NOT gate takes exactly 1 input")
        return int(not bits[0])

    if len(bits) < 2:
        raise ValueError(f"{g} gate needs at least 2 inputs")

    if g == "AND":
        return int(all(bits))
    if g == "OR":
        return int(any(bits))
    if g == "XOR":
        return sum(bits) % 2
    if g == "NAND":
        return int(not all(bits))
    return int(not any(bits))


def generate_truth_table(gate_type, num_inputs=None):
    """Print the full truth table (2^n rows) for a gate."""
    g = gate_type.upper()
    n = num_inputs or (1 if g == "NOT" else 2)
    names = "ABCDEFGH"[:n]
    print(f"--- {g} Gate Truth Table ({n} input{'s' if n != 1 else ''}) ---")
    print("| " + " | ".join(names) + " | Output |")
    print("|" + "|".join("---" for _ in range(n + 1)) + "|")
    for bits in product((0, 1), repeat=n):
        out = evaluate_gate(g, bits)
        print("| " + " | ".join(str(b) for b in bits) + f" | {out}      |")


def main():
    print("=== Logic Gate & Truth Table Simulator ===")
    print(f"Gate: XOR | Inputs: [1, 0] | Result: {evaluate_gate('XOR', [1, 0])}")
    print()
    generate_truth_table("AND")
    print()
    generate_truth_table("OR", 3)
    print()
    try:
        evaluate_gate("AND", [1, 2])
    except ValueError as error:
        print(f"Error handled: {error}")


if __name__ == "__main__":
    main()
