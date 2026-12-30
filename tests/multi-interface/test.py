from numpy import genfromtxt

# Columns of the output files: time, read_data, write_data

# Calculated results
data_solver_one = genfromtxt('./SolverOne/output/test-SolverOne.csv', delimiter=',', skip_header=1)
data_solver_two = genfromtxt('./SolverTwo/output/test-SolverTwo.csv', delimiter=',', skip_header=1)
data_solver_three = genfromtxt('./SolverThree/output/test-SolverThree.csv', delimiter=',', skip_header=1)

# SolverOne and SolverTwo are coupled as in the two-participant test, so they give the same results
assert data_solver_one[-1, 2] == 9, "Results of SolverOne are wrong"
assert data_solver_two[-1, 2] == 10, "Results of SolverTwo are wrong"

# SolverThree reads the write data of SolverTwo through the second interface of SolverTwo
assert (data_solver_three[1:, 1] == data_solver_two[1:, 2]).all(), "SolverThree did not receive the data of SolverTwo"

print("Test finished successfully")
