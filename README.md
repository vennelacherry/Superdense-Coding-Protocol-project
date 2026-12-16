# Project 7: Superdense Coding Protocol

## Project level
Intermediate (independent implementation and testing of a two-qubit quantum communication protocol).

## Objective
Show that Alice can communicate one of four two-bit classical messages (00, 01, 10, 11) to Bob by transmitting only her one qubit, provided they already share an entangled Bell pair.

## Requirements
- Python 3.10 or later
- Qiskit
- Qiskit Aer simulator
- Matplotlib

## Installation
Open a terminal (or a Google Colab cell) and run:

```bash
python -m pip install "qiskit[visualization]>=1.0" qiskit-aer matplotlib
```

## Run locally
Keep `superdense_coding.py` in a folder, open that folder in VS Code, then run:

```bash
python superdense_coding.py
```

The program tests all four messages with 1,024 shots each. It prints the measurement counts and saves circuit diagrams and histograms as PNG files.

## Run in Google Colab
1. Create a new notebook at Google Colab.
2. Run `!pip install "qiskit[visualization]>=1.0" qiskit-aer matplotlib`.
3. Upload `superdense_coding.py`, or copy its contents into a code cell.
4. Run the code.
5. Download the generated PNG evidence and capture screenshots for the project PPT.

## Protocol and gate mapping
The mapping used here follows the project brief:

| Alice's message | Alice's gate on q0 |
|---|---|
| 00 | I (identity / no operation) |
| 01 | X |
| 10 | Z |
| 11 | ZX (implemented as Z followed by X) |

The shared Bell pair is prepared as |Phi+> = (|00> + |11>)/sqrt(2), using H on q0 followed by CX(q0,q1). Bob applies CX(q0,q1), then H(q0), and measures both qubits.

**Bit-order note:** Qiskit displays a two-bit classical result as c1c0. The program measures q0 into c1 and q1 into c0 so that the displayed result follows the message mapping in the project brief.

## Expected ideal results
With an ideal simulator, each message should produce only its matching output:
- 00 -> {'00': 1024}
- 01 -> {'01': 1024}
- 10 -> {'10': 1024}
- 11 -> {'11': 1024}

These are expected results, not pre-recorded experimental results. Run the code and replace them with your actual output if the simulator version or execution environment produces different counts.

## Testing and validation
The program:
- runs all four possible messages;
- uses 1,024 measurement shots for each;
- checks that the most frequent decoded result matches the sent message;
- calculates the success percentage;
- saves circuit diagrams and output histograms.

## Important interpretation / limitation
The protocol does not create two classical bits from nothing. Alice and Bob must first share an entangled pair, and Alice must physically send her qubit to Bob. The resource accounting is one transmitted qubit plus one previously shared entangled pair. This is demonstrated on a simulator; it is not a demonstration of a long-distance physical quantum network.

## Suggested evidence to include in the submission
1. Screenshot of the Bell-pair circuit.
2. Screenshot of the four-message encoding/decoding circuit (or one circuit per message).
3. Terminal/Colab output showing all four measurement-count dictionaries.
4. Four output histograms.
5. Screenshot showing the validation assertion passed.

## Challenges and solutions
- **Qubit/classical-bit ordering:** Qiskit displays c1c0; explicit measurement mapping is used to make the printed result match the handbook's message labels.
- **Gate order for ZX:** The code applies Z and then X. The resulting operator differs from ZX only by a global phase, which does not change measurement probabilities.
- **Simulator dependency:** Install `qiskit-aer` separately; it supplies the Aer simulator used by the code.

## References
- IBM Quantum Learning, “Superdense coding implementation”: https://qiskit.qotlabs.org/learning/courses/basics-of-quantum-information/entanglement-in-action/qiskit-implementation
- Qiskit Aer getting started: https://qiskit.github.io/qiskit-aer/getting_started.html
- Project 7 handbook material supplied with the internship instructions.

## Academic integrity / acknowledgement
Understand and be able to explain each circuit operation. Acknowledge the handbook and IBM/Qiskit learning resources. If AI assistance was used to help prepare or debug the project, disclose it according to the internship's rules and verify the code independently before submission.
