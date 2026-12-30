rm -rfv ./precice-run
for solver in SolverOne SolverTwo SolverThree; do
    rm -rfv $solver/precice-profiling
    rm -rfv $solver/output
    rm -rfv $solver/*.log
done
