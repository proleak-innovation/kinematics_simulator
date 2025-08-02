# Kinematics Simulator Library

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PyPI version](https://badge.fury.io/py/kinematics-simulator.svg)](https://badge.fury.io/py/kinematics-simulator)

A comprehensive physics simulation library for 1D kinematics with constant acceleration. Designed for educational purposes, physics simulations, and scientific computing applications.

## Features

### Core Functionality
- **Position & Velocity Calculations** - Calculate position and velocity at any given time
- **Time-based Queries** - Find when objects reach specific positions or velocities
- **Motion Analysis** - Get comprehensive motion statistics and summaries
- **Error Handling** - Robust input validation and meaningful error messages

### Advanced Features
- **Multi-Object Simulation** - Simulate multiple objects simultaneously
- **Rich Visualizations** - Customizable plots with multiple display options
- **Specialized Simulators** - Pre-configured simulators for common scenarios
- **Utility Functions** - Helper functions for common physics calculations

### Technical Excellence
- **Type Hints** - Full type annotations for better IDE support
- **Comprehensive Documentation** - Detailed docstrings and examples
- **Input Validation** - Robust error checking and validation
- **Flexible API** - Easy to use yet powerful customization options

## Quick Start

### Installation

#### From PyPI (Recommended)
```bash
pip install kinematics-simulator
```

#### From Source
```bash
git clone https://github.com/proleak-innovation/kinematics_simulator.git
cd kinematics_simulator
pip install -e .
```

### Basic Usage

```python
from kinematics import KinematicsSimulator

# Create a simulator (ball thrown upward)
simulator = KinematicsSimulator(
    initial_position=0,      # Start at ground level
    initial_velocity=20,     # 20 m/s upward
    acceleration=-9.81       # Gravity
)

# Calculate position and velocity at any time
position_at_2s = simulator.position_at(2.0)
velocity_at_2s = simulator.velocity_at(2.0)

print(f"At t=2s: position = {position_at_2s:.2f}m, velocity = {velocity_at_2s:.2f}m/s")

# Find when the ball hits the ground
times_at_ground = simulator.time_to_position(0)
print(f"Ball hits ground at t = {times_at_ground[-1]:.2f}s")

# Create visualization
simulator.plot(duration=5, time_step=0.1)
```

## Detailed Examples

### 1. Free Fall Simulation

```python
from kinematics import free_fall_simulator, calculate_time_of_flight, calculate_impact_velocity

# Drop a ball from 50 meters
simulator = free_fall_simulator(height=50, initial_velocity=0)

# Calculate key metrics
flight_time = calculate_time_of_flight(50)
impact_velocity = calculate_impact_velocity(50)

print(f"Flight time: {flight_time:.2f} seconds")
print(f"Impact velocity: {impact_velocity:.2f} m/s")

# Visualize the motion
simulator.plot(duration=flight_time, plot_acceleration=True)
```

### 2. Multi-Object Simulation

```python
from kinematics import MultiObjectSimulator

# Create multi-object simulation
multi_sim = MultiObjectSimulator()

# Add different objects
multi_sim.add_object("Ball A", initial_position=0, initial_velocity=15, acceleration=-9.81)
multi_sim.add_object("Ball B", initial_position=10, initial_velocity=0, acceleration=-9.81)
multi_sim.add_object("Rocket", initial_position=0, initial_velocity=25, acceleration=-5.0)

# Simulate all objects
results = multi_sim.simulate_all(duration=6)

# Plot all objects together
multi_sim.plot_all(duration=6, figsize=(15, 8))

# Access individual object data
ball_a = multi_sim.get_object("Ball A")
print(f"Ball A max height: {calculate_max_height(15):.2f}m")
```

### 3. Advanced Analysis

```python
from kinematics import KinematicsSimulator

# Complex motion example
simulator = KinematicsSimulator(
    initial_position=100,    # Start 100m high
    initial_velocity=-10,    # Thrown downward at 10 m/s
    acceleration=-9.81       # Gravity
)

# Get comprehensive motion analysis
summary = simulator.get_motion_summary(duration=5)

print("Motion Summary:")
for key, value in summary.items():
    print(f"  {key}: {value:.2f}")

# Find specific events
ground_times = simulator.time_to_position(0)
max_velocity_time = simulator.time_to_velocity(-30)

if ground_times:
    print(f"Hits ground at: {ground_times[0]:.2f}s")
if max_velocity_time:
    print(f"Reaches -30 m/s at: {max_velocity_time:.2f}s")
```

### 4. Custom Visualization

```python
# Create custom plots with advanced options
simulator.plot(
    duration=10,
    time_step=0.05,
    figsize=(16, 6),
    save_path="motion_analysis.png",
    show_grid=True,
    plot_acceleration=True
)
```

## API Reference

### Core Classes

#### `KinematicsSimulator`
The main simulator class for single-object motion.

```python
KinematicsSimulator(initial_position=0.0, initial_velocity=0.0, acceleration=0.0)
```

**Key Methods:**
- `position_at(t)` - Calculate position at time t
- `velocity_at(t)` - Calculate velocity at time t  
- `acceleration_at(t)` - Get acceleration (constant)
- `time_to_position(target)` - Find time(s) to reach position
- `time_to_velocity(target)` - Find time to reach velocity
- `simulate(duration, time_step)` - Generate time series data
- `plot(...)` - Create visualizations
- `get_motion_summary(duration)` - Get motion statistics

#### `MultiObjectSimulator`
Simulator for multiple objects with different parameters.

```python
multi_sim = MultiObjectSimulator()
multi_sim.add_object(name, initial_position, initial_velocity, acceleration)
```

**Key Methods:**
- `add_object(name, ...)` - Add object to simulation
- `remove_object(name)` - Remove object
- `get_object(name)` - Get individual simulator
- `simulate_all(duration, time_step)` - Simulate all objects
- `plot_all(...)` - Plot all objects together

### Utility Functions

```python
# Pre-configured simulators
free_fall_simulator(height, initial_velocity=0)
projectile_motion_1d(initial_velocity, angle_degrees=90)
constant_acceleration_motion(pos, vel, acc)

# Physics calculations
calculate_time_of_flight(height, initial_velocity=0)
calculate_max_height(initial_velocity)
calculate_impact_velocity(height, initial_velocity=0)
```

## Advanced Usage

### Error Handling

The library includes robust error handling:

```python
try:
    simulator = KinematicsSimulator("invalid", 10, -9.81)
except TypeError as e:
    print(f"Error: {e}")

try:
    position = simulator.position_at(-5)  # Negative time
except ValueError as e:
    print(f"Error: {e}")
```

### Type Hints

Full type annotation support for better IDE experience:

```python
from typing import List, Optional
import numpy as np

def analyze_motion(simulator: KinematicsSimulator, 
                  duration: float) -> Dict[str, float]:
    return simulator.get_motion_summary(duration)
```

### Batch Processing

Process multiple scenarios efficiently:

```python
scenarios = [
    (0, 10, -9.81),    # Thrown upward
    (0, 0, -9.81),     # Dropped
    (0, -5, -9.81),    # Thrown downward
]

results = []
for pos, vel, acc in scenarios:
    sim = KinematicsSimulator(pos, vel, acc)
    summary = sim.get_motion_summary(duration=3)
    results.append(summary)
```

## Educational Applications

### Physics Education
- **Kinematic Equations** - Visualize the classic equations of motion
- **Free Fall** - Understand gravity and terminal velocity concepts
- **Projectile Motion** - Analyze vertical component of projectile motion
- **Relative Motion** - Compare multiple objects in the same reference frame

### Classroom Examples
```python

fall_sim = free_fall_simulator(100)
time = calculate_time_of_flight(100)
print(f"Answer: {time:.2f} seconds")

max_h = calculate_max_height(25)
print(f"Answer: {max_h:.2f} meters")

multi_sim = MultiObjectSimulator()
multi_sim.add_object("Ball 1", 0, 20, -9.81)
multi_sim.add_object("Ball 2", 0, 15, -9.81)
multi_sim.plot_all(duration=5)
```

## Contributing

We welcome contributions! Here's how to get started:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Make your changes** with tests
4. **Run tests**: `python -m pytest`
5. **Submit a pull request**

### Development Setup

```bash
git clone https://github.com/proleak-innovation/kinematics_simulator.git
cd kinematics_simulator

pip install -e ".[dev]"

pytest

flake8 kinematics.py
black kinematics.py
mypy kinematics.py
```

## Support

### Documentation
- **Examples**: Check the `examples/` directory

### FAQ

**Q: Can this simulate 2D or 3D motion?**
A: Currently, this library focuses on 1D motion with constant acceleration. For 2D/3D motion, consider using specialized physics engines.

**Q: How accurate are the calculations?**
A: The library uses double-precision floating-point arithmetic. For educational and most practical purposes, this provides excellent accuracy.

**Q: Can I use this in commercial projects?**
A: Yes! The MIT license allows commercial use.

## Acknowledgments

- **Physics Equations**: Based on classical Newtonian mechanics
- **Inspiration**: Created for physics education and scientific computing
- **Community**: Thanks to all contributors and users

**Developed by [Proleak Innovation](https://proleakinnovation.com)**