#!/usr/bin/env python3
"""
Multi-Object Simulation Demo

This script demonstrates the MultiObjectSimulator class for simulating
multiple objects with different kinematic parameters simultaneously.
"""

import sys
import os

# Add parent directory to path to import kinematics module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kinematics import MultiObjectSimulator, KinematicsSimulator


def racing_balls_demo():
    """Demonstrate racing balls with different initial conditions."""
    print("=" * 60)
    print("RACING BALLS DEMONSTRATION")
    print("=" * 60)
    
    # Create multi-object simulator
    multi_sim = MultiObjectSimulator()
    
    # Add three balls with different initial conditions
    multi_sim.add_object("Ball A", initial_position=0, initial_velocity=20, acceleration=-9.81)
    multi_sim.add_object("Ball B", initial_position=5, initial_velocity=15, acceleration=-9.81)
    multi_sim.add_object("Ball C", initial_position=0, initial_velocity=30, acceleration=-9.81)
    
    print("Added objects:")
    for name, simulator in multi_sim.objects:
        print(f"  {name}: x₀={simulator.x0}m, v₀={simulator.v0}m/s, a={simulator.a}m/s²")
    
    # Simulate all objects
    duration = 7
    results = multi_sim.simulate_all(duration=duration, time_step=0.1)
    
    print(f"\nSimulation results after {duration} seconds:")
    for name, (t, x, v) in results.items():
        final_position = x[-1]
        final_velocity = v[-1]
        print(f"  {name}: position={final_position:.2f}m, velocity={final_velocity:.2f}m/s")
    
    print("\nGenerating comparison plot...")
    print("Close the plot window to continue.")
    multi_sim.plot_all(duration=duration, figsize=(16, 8))
    
    print()


def projectile_comparison():
    """Compare projectiles with different launch angles (vertical component only)."""
    print("=" * 60)
    print("PROJECTILE COMPARISON (VERTICAL COMPONENT)")
    print("=" * 60)
    
    multi_sim = MultiObjectSimulator()
    
    # Different launch angles for same initial speed
    initial_speed = 30  # m/s
    angles = [90, 75, 60, 45]  # degrees
    
    import numpy as np
    
    for angle in angles:
        # Calculate vertical component of velocity
        v_vertical = initial_speed * np.sin(np.radians(angle))
        name = f"Angle {angle}°"
        multi_sim.add_object(name, 0, v_vertical, -9.81)
        print(f"Added {name}: vertical velocity = {v_vertical:.2f} m/s")
    
    duration = 8
    print(f"\nSimulating projectile motion for {duration} seconds...")
    
    # Generate plot
    print("Generating projectile comparison plot...")
    print("Close the plot window to continue.")
    multi_sim.plot_all(duration=duration, figsize=(16, 8))
    
    # Analyze results
    results = multi_sim.simulate_all(duration, 0.01)
    print("\nProjectile analysis:")
    for name, (t, x, v) in results.items():
        max_height = np.max(x)
        # Find time when object returns to ground (first time after peak)
        peak_time_idx = np.argmax(x)
        ground_times = np.where((x[peak_time_idx:] <= 0.01) & (x[peak_time_idx:] >= -0.01))[0]
        if len(ground_times) > 0:
            flight_time = t[peak_time_idx + ground_times[0]]
        else:
            flight_time = "N/A"
        
        print(f"  {name}: max height = {max_height:.2f}m, flight time ≈ {flight_time}s")
    
    print()


def falling_objects_demo():
    """Demonstrate objects falling from different heights."""
    print("=" * 60)
    print("FALLING OBJECTS FROM DIFFERENT HEIGHTS")
    print("=" * 60)
    
    multi_sim = MultiObjectSimulator()
    
    # Objects dropped from different heights
    heights = [10, 25, 50, 100]
    
    for height in heights:
        name = f"Drop {height}m"
        multi_sim.add_object(name, height, 0, -9.81)
        print(f"Added {name}: dropped from {height}m")
    
    duration = 6
    print(f"\nSimulating free fall for {duration} seconds...")
    
    # Calculate theoretical impact times and velocities
    print("\nTheoretical calculations:")
    for height in heights:
        # Using h = 0.5*g*t² for free fall
        impact_time = np.sqrt(2 * height / 9.81)
        impact_velocity = 9.81 * impact_time
        print(f"  {height}m: impact time = {impact_time:.2f}s, impact velocity = {impact_velocity:.2f}m/s")
    
    # Generate plot
    print("\nGenerating free fall comparison plot...")
    print("Close the plot window to continue.")
    multi_sim.plot_all(duration=duration, figsize=(16, 8))
    
    print()


def custom_scenarios():
    """Demonstrate custom motion scenarios."""
    print("=" * 60)
    print("CUSTOM MOTION SCENARIOS")
    print("=" * 60)
    
    multi_sim = MultiObjectSimulator()
    
    # Scenario 1: Ball thrown upward from a building
    multi_sim.add_object("Building throw", 30, 15, -9.81)
    print("Added: Ball thrown upward from 30m building at 15 m/s")
    
    # Scenario 2: Ball thrown downward from same building
    multi_sim.add_object("Building drop", 30, -10, -9.81)
    print("Added: Ball thrown downward from 30m building at -10 m/s")
    
    # Scenario 3: Rocket with less acceleration
    multi_sim.add_object("Rocket", 0, 40, -5.0)
    print("Added: Rocket starting from ground with 40 m/s, acceleration = -5 m/s²")
    
    # Scenario 4: Object in low gravity (moon-like)
    multi_sim.add_object("Moon gravity", 0, 20, -1.62)
    print("Added: Object with moon gravity (-1.62 m/s²)")
    
    duration = 12
    print(f"\nSimulating custom scenarios for {duration} seconds...")
    
    # Generate plot
    print("Generating custom scenarios plot...")
    print("Close the plot window to continue.")
    multi_sim.plot_all(duration=duration, figsize=(16, 8))
    
    # Individual analysis
    print("\nIndividual object analysis:")
    for name, simulator in multi_sim.objects:
        summary = simulator.get_motion_summary(duration)
        print(f"\n{name}:")
        print(f"  Max position: {summary['max_position']:.2f}m")
        print(f"  Min position: {summary['min_position']:.2f}m")
        print(f"  Final velocity: {summary['final_velocity']:.2f}m/s")
        print(f"  Total displacement: {summary['displacement']:.2f}m")
    
    print()


def main():
    """Run all multi-object demonstration examples."""
    print("KINEMATICS SIMULATOR - MULTI-OBJECT DEMONSTRATIONS")
    print("=" * 60)
    print("This script demonstrates the MultiObjectSimulator class.")
    print("You will see various scenarios with multiple objects.")
    print()
    
    try:
        racing_balls_demo()
        
        input("Press Enter to continue to projectile comparison...")
        projectile_comparison()
        
        input("Press Enter to continue to falling objects demo...")
        falling_objects_demo()
        
        input("Press Enter to continue to custom scenarios...")
        custom_scenarios()
        
        print("=" * 60)
        print("MULTI-OBJECT DEMONSTRATIONS COMPLETED!")
        print("=" * 60)
        print("Key features demonstrated:")
        print("- Adding multiple objects with different parameters")
        print("- Simultaneous simulation of all objects")
        print("- Comparative visualization")
        print("- Individual object analysis")
        print("- Various physics scenarios")
        print()
        
    except KeyboardInterrupt:
        print("\nDemonstrations interrupted by user.")
    except Exception as e:
        print(f"Error running demonstrations: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())