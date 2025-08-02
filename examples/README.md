# Kinematics Simulator Examples

This directory contains comprehensive examples demonstrating the capabilities of the Kinematics Simulator Library.

## 📁 Example Scripts

### 1. `basic_usage.py`
**Fundamental Features Demo**
- Basic position and velocity calculations
- Time-based calculations (when object reaches certain position/velocity)
- Motion summary analysis
- Basic and advanced plotting examples

**Run with:**
```bash
python examples/basic_usage.py
```

### 2. `multi_object_demo.py`
**Multi-Object Simulation Demo**
- Racing balls with different initial conditions
- Projectile comparison (vertical components)
- Free fall from different heights
- Custom motion scenarios
- Comparative analysis and visualization

**Run with:**
```bash
python examples/multi_object_demo.py
```

### 3. `physics_problems.py`
**Educational Physics Problem Solver**
- Problem 1: Free fall calculations
- Problem 2: Vertical projectile motion
- Problem 3: Complex motion analysis
- Problem 4: Scenario comparison
- Step-by-step solutions with verifications

**Run with:**
```bash
python examples/physics_problems.py
```

## 🎯 Learning Objectives

### Basic Usage Examples
- Understanding the `KinematicsSimulator` class
- Learning method signatures and return types
- Exploring visualization options
- Getting familiar with the API

### Multi-Object Examples
- Working with `MultiObjectSimulator`
- Comparing different motion scenarios
- Understanding relative motion
- Creating complex visualizations

### Physics Problems
- Applying kinematics to real problems
- Verification of analytical solutions
- Understanding physics concepts through code
- Educational applications

## 🚀 Quick Start

1. **Ensure the library is installed:**
   ```bash
   cd .. && pip install -e .
   ```

2. **Run any example:**
   ```bash
   python examples/basic_usage.py
   ```

3. **Interactive exploration:**
   ```python
   # In Python interpreter
   import sys
   sys.path.append('..')
   from kinematics import KinematicsSimulator
   
   sim = KinematicsSimulator(0, 20, -9.81)
   sim.plot(duration=5)
   ```

## 📊 Expected Outputs

### Calculations
Each example script provides:
- Numerical results with proper units
- Step-by-step calculations
- Verification using analytical methods
- Motion summaries and statistics

### Visualizations
You'll see various types of plots:
- Position vs time graphs
- Velocity vs time graphs
- Acceleration vs time graphs (when enabled)
- Multi-object comparison plots
- Custom styled visualizations

### Educational Content
- Physics concept explanations
- Mathematical derivations
- Real-world applications
- Problem-solving strategies

## 🔧 Customization

### Modifying Examples
Feel free to modify the examples:

```python
# Change initial conditions
simulator = KinematicsSimulator(
    initial_position=10,    # Start 10m high
    initial_velocity=15,    # 15 m/s upward
    acceleration=-9.81      # Earth gravity
)

# Adjust simulation parameters
simulator.plot(
    duration=8,             # 8 seconds
    time_step=0.05,         # Higher resolution
    figsize=(20, 8),        # Larger plot
    plot_acceleration=True  # Show acceleration
)
```

### Creating New Examples
Use these examples as templates for your own scenarios:

```python
# Custom scenario template
from kinematics import KinematicsSimulator

def my_custom_scenario():
    # Your custom initial conditions
    sim = KinematicsSimulator(initial_position=?, 
                            initial_velocity=?, 
                            acceleration=?)
    
    # Your analysis
    result = sim.get_motion_summary(duration=?)
    
    # Your visualization
    sim.plot(duration=?, ...)
    
    return result
```

## 📚 Educational Applications

### Classroom Use
- **Physics Teachers**: Use examples to demonstrate kinematics concepts
- **Students**: Work through problems step-by-step
- **Homework**: Modify parameters to create new problems
- **Labs**: Compare theoretical and simulated results

### Self-Study
- Run examples in order of increasing complexity
- Experiment with different parameters
- Try to predict results before running code
- Verify understanding with physics principles

### Research
- Use as foundation for more complex simulations
- Extend for specific research applications
- Validate experimental data
- Create custom analysis tools

## 🛠️ Troubleshooting

### Common Issues

1. **Import Errors:**
   ```bash
   # Make sure you're in the examples directory
   cd examples
   python basic_usage.py
   ```

2. **Plot Display Issues:**
   - Ensure matplotlib backend is properly configured
   - On remote systems, consider saving plots instead of displaying

3. **Missing Dependencies:**
   ```bash
   pip install numpy matplotlib
   ```

### Getting Help
- Check the main README.md for API documentation
- Review the docstrings in kinematics.py
- Create issues on GitHub for specific problems

## 🎓 Next Steps

After working through these examples:

1. **Explore the API**: Read the full documentation in the main README
2. **Create Custom Scenarios**: Apply the library to your specific needs
3. **Extend Functionality**: Consider contributing new features
4. **Share Examples**: Create and share your own example scripts

## 📝 Notes

- All examples include interactive elements (plots, user input)
- Examples are designed to be educational and self-contained
- Code is well-commented for learning purposes
- Examples demonstrate both basic and advanced features

**Happy Learning! 🚀**