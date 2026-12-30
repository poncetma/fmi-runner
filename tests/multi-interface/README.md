# Regression test with multiple coupling interfaces

## Setup

This test couples three participants in a chain, SolverOne - SolverTwo - SolverThree. All of them are run by the preCICE-FMI Runner with the FMU model `Dummy.fmu`, which adds an increment of 1 to the read data during every time step. `Dummy.fmu` is based on the Modelica Reference FMUs [1]; see `../fmu/README.md`.

- SolverOne uses the original (single-interface) settings format and exchanges data with SolverTwo, as in the two-participant test.
- SolverTwo has two coupling interfaces, each on its own mesh. Through the first, it exchanges data with SolverOne. Through the second, it only writes its result, which SolverThree reads.
- SolverThree has one interface, on which it only reads.

## Usage

Open three terminals and run

```bash
cd SolverOne
bash ./run.sh
```

```bash
cd SolverTwo
bash ./run.sh
```

```bash
cd SolverThree
bash ./run.sh
```

Each participant creates an output directory with a `.csv` file that stores the results.

## Testing

Run the test file

```bash
python3 test.py
```

## License

The FMU model `Dummy.fmu` used for this test is based on the [Reference-FMUs](https://github.com/modelica/Reference-FMUs) from the Modelica Association Project "FMI", which are released under the [2-Clause BSD License](https://github.com/precice/fmi-runner/blob/main/thirdparty/LICENSE.txt).

## References

[1] Modelica Association Project "FMI", *Reference FMUs*, https://github.com/modelica/Reference-FMUs, released under the 2-Clause BSD License. The sources in `../fmu/` were taken from a development version of the Reference FMUs (added to this repository in April 2023).
