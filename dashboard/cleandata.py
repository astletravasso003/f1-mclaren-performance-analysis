import pandas as pd

# Load datasets
results = pd.read_csv('results.csv')
drivers = pd.read_csv('drivers.csv')
constructors = pd.read_csv('constructors.csv')
races = pd.read_csv('races.csv')

# Merge data (focus on McLaren)
merged = (
    results
    .merge(drivers, on='driverId')
    .merge(constructors, on='constructorId')
    .merge(races, on='raceId')
)

# Filter only McLaren
mclaren_data = merged[merged['name_y'] == 'McLaren']

# Select useful columns
mclaren_data = mclaren_data[[
    'raceId', 'year', 'round', 'name_x', 'positionOrder', 
    'points', 'milliseconds', 'fastestLapTime', 'driverRef', 
    'forename', 'surname', 'date', 'circuitId'
]]

mclaren_data.to_csv('mclaren_cleaned.csv', index=False)
