
# The base units are SI units, i.e. meters, seconds, kilograms

G = 6.674e-11          # Gravitational constant (N*m^2*kg^-2)

kg = 1                      # Kilogram (base unit)
M_sol = 1.998e30            # Mass of the Sun

second = 1                  # Second (base unit)
minute = 60                 # Minute
hour = 60*minute            # Hour
day = 24*hour               # Day
year = 365*day              # Year

m = 1                       # Meter (base unit)
km = 1e3                    # Kilometer
au = 1.496e11               # Astronomical unit


# A note on conventions:
# 3D vectors like position, velocity, and force are (3,)-arrays
# A collection of vectors, one for each celestial body, like positions, velocities, and forces are (N, 3)-arrays
# A trajectory, a vector for each time step, like position_trajectory, velocity_trajectory are (t_n, 3)-arrays
# A collection of trajectories, one for each celestial body, like position_trajectories, velocity_trajectories are (t_n, N, 3)-arrays