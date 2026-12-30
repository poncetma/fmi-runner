# Build instruction

These sources are based on the Modelica Reference FMUs [1]. The FMI interface code (`include/`, `src/`), the CMake build and `set_tool_version.py` are taken from the Reference FMUs. The model `Dummy` (`Dummy/`) replaces their example models: it has the parameters `read_data`, `write_data` and `increment`, and computes `write_data = read_data + increment` in every time step.

To build the Dummy FMU you need [CMake](https://cmake.org/) &GreaterEqual; 3.16 and a supported [build tool](https://cmake.org/cmake/help/latest/manual/cmake-generators.7.html) e.g. Visual Studio &GreaterEqual; 2013 , Xcode or make.

Generate the build files with the following commands:

```bash
mkdir build
cd build
cmake -DFMI_TYPE=CS -DFMI_VERSION=3 ..
make
cp ./Dummy.fmu ../..
```

Instead of `make`, you can also use your preferred build tool to create the FMU.

## License

The FMU model `Dummy.fmu` used for this test is based on the [Reference-FMUs](https://github.com/modelica/Reference-FMUs) from the Modelica Association Project "FMI", which are released under the [2-Clause BSD License](https://github.com/precice/fmi-runner/blob/main/thirdparty/LICENSE.txt). 

## References

[1] Modelica Association Project "FMI", *Reference FMUs*, https://github.com/modelica/Reference-FMUs, released under the 2-Clause BSD License. These sources were taken from a development version of the Reference FMUs (added to this repository in April 2023).
