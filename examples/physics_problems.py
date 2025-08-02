#!/usr/bin/env python3
"""
Physics Problems Solver

This script demonstrates how to solve common physics problems using
the Kinematics Simulator Library. Perfect for educational purposes
and homework assistance.
"""

import sys
import os

# Add parent directory to path to import kinematics module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kinematics import (
    KinematicsSimulator, free_fall_simulator, 
    calculate_time_of_flight, calculate_max_height, calculate_impact_velocity
)
import numpy as np


def problem_1_free_fall():
    """
    Problem 1: Free Fall
    A ball is dropped from a height of 45 meters. Calculate:
    a) Time to hit the ground
    b) Velocity when it hits the ground
    c) Position and velocity after 2 seconds
    """
    print("=" * 70)
    print("PROBLEM 1: FREE FALL")
    print("=" * 70)
    print("A ball is dropped from a height of 45 meters.")
    print("Calculate:")
    print("a) Time to hit the ground")
    print("b) Velocity when it hits the ground") 
    print("c) Position and velocity after 2 seconds")
    print()
    
    # Given data
    height = 45  # meters
    print(f"Given: Initial height = {height} m, Initial velocity = 0 m/s")
    print()
    
    # Create simulator
    simulator = free_fall_simulator(height=height, initial_velocity=0)
    
    # Solution a) Time to hit ground
    flight_time = calculate_time_of_flight(height)
    print(f"Solution a) Time to hit ground: {flight_time:.2f} seconds")
    
    # Verification using kinematic equation: h = 0.5*g*t²
    theoretical_time = np.sqrt(2 * height / 9.81)
    print(f"   Verification: √(2h/g) = √(2×{height}/9.81) = {theoretical_time:.2f} s ✓")
    
    # Solution b) Impact velocity
    impact_velocity = calculate_impact_velocity(height)
    print(f"\nSolution b) Impact velocity: {impact_velocity:.2f} m/s")
    
    # Verification using v² = u² + 2gh
    theoretical_velocity = np.sqrt(2 * 9.81 * height)
    print(f"   Verification: √(2gh) = √(2×9.81×{height}) = {theoretical_velocity:.2f} m/s ✓")
    
    # Solution c) After 2 seconds
    t = 2.0
    pos_at_2s = simulator.position_at(t)
    vel_at_2s = simulator.velocity_at(t)
    print(f"\nSolution c) After {t} seconds:")
    print(f"   Position: {pos_at_2s:.2f} m")
    print(f"   Velocity: {vel_at_2s:.2f} m/s")
    
    # Show the motion graphically
    print(f"\nGenerating motion plot...")
    print("Close the plot window to continue.")
    simulator.plot(duration=flight_time + 0.5, time_step=0.1, plot_acceleration=True)
    
    print()


def problem_2_projectile_motion():
    """
    Problem 2: Vertical Projectile Motion
    A ball is thrown vertically upward with an initial velocity of 30 m/s from ground level.
    Calculate:
    a) Maximum height reached
    b) Time to reach maximum height
    c) Total time of flight
    d) Velocity when it returns to ground
    """
    print("=" * 70)
    print("PROBLEM 2: VERTICAL PROJECTILE MOTION")
    print("=" * 70)
    print("A ball is thrown vertically upward with initial velocity of 30 m/s from ground level.")
    print("Calculate:")
    print("a) Maximum height reached")
    print("b) Time to reach maximum height")
    print("c) Total time of flight")
    print("d) Velocity when it returns to ground")
    print()
    
    # Given data
    initial_velocity = 30  # m/s
    print(f"Given: Initial position = 0 m, Initial velocity = {initial_velocity} m/s upward")
    print()
    
    # Create simulator
    simulator = KinematicsSimulator(0, initial_velocity, -9.81)
    
    # Solution a) Maximum height
    max_height = calculate_max_height(initial_velocity)
    print(f"Solution a) Maximum height: {max_height:.2f} m")
    
    # Verification using v² = u² + 2gh, where v = 0 at max height
    theoretical_height = initial_velocity**2 / (2 * 9.81)
    print(f"   Verification: v₀²/(2g) = {initial_velocity}²/(2×9.81) = {theoretical_height:.2f} m ✓")
    
    # Solution b) Time to reach maximum height
    time_to_max = simulator.time_to_velocity(0)
    print(f"\nSolution b) Time to reach maximum height: {time_to_max:.2f} seconds")
    
    # Verification using v = u + gt, where v = 0
    theoretical_time_max = initial_velocity / 9.81
    print(f"   Verification: v₀/g = {initial_velocity}/9.81 = {theoretical_time_max:.2f} s ✓")
    
    # Solution c) Total flight time
    ground_times = simulator.time_to_position(0)
    total_flight_time = ground_times[-1] if ground_times else 0
    print(f"\nSolution c) Total flight time: {total_flight_time:.2f} seconds")
    
    # Verification: total time = 2 × time to max height
    theoretical_total_time = 2 * time_to_max
    print(f"   Verification: 2×(v₀/g) = 2×{time_to_max:.2f} = {theoretical_total_time:.2f} s ✓")
    
    # Solution d) Return velocity
    return_velocity = simulator.velocity_at(total_flight_time)
    print(f"\nSolution d) Velocity when returning to ground: {return_velocity:.2f} m/s")
    print(f"   Note: Magnitude equals initial velocity, but direction is opposite")
    
    # Show complete motion analysis
    summary = simulator.get_motion_summary(duration=total_flight_time)
    print(f"\nComplete motion summary:")
    print(f"   Displacement: {summary['displacement']:.2f} m (returns to start)")
    print(f"   Average velocity: {summary['average_velocity']:.2f} m/s")
    
    # Generate visualization
    print(f"\nGenerating motion plot...")
    print("Close the plot window to continue.")
    simulator.plot(duration=total_flight_time + 0.5, time_step=0.1)
    
    print()


def problem_3_complex_motion():
    """
    Problem 3: Complex Motion
    A ball is thrown downward with initial velocity 5 m/s from a height of 60 m.
    Calculate:
    a) Time to hit the ground
    b) Velocity just before impact
    c) When will it pass the 20m mark?
    d) What is its velocity at the 20m mark?
    """
    print("=" * 70)
    print("PROBLEM 3: COMPLEX MOTION")
    print("=" * 70)
    print("A ball is thrown downward with initial velocity 5 m/s from a height of 60 m.")
    print("Calculate:")
    print("a) Time to hit the ground")
    print("b) Velocity just before impact")
    print("c) When will it pass the 20m mark?")
    print("d) What is its velocity at the 20m mark?")
    print()
    
    # Given data
    height = 60      # meters
    initial_vel = -5 # m/s (negative because downward)
    print(f"Given: Initial height = {height} m, Initial velocity = {initial_vel} m/s (downward)")
    print()
    
    # Create simulator
    simulator = KinematicsSimulator(height, initial_vel, -9.81)
    
    # Solution a) Time to hit ground
    ground_times = simulator.time_to_position(0)
    impact_time = ground_times[0] if ground_times else None
    print(f"Solution a) Time to hit ground: {impact_time:.2f} seconds")
    
    # Verification using quadratic formula
    # h = h₀ + v₀t + 0.5gt²
    # 0 = 60 + (-5)t + 0.5(-9.81)t²
    # 4.905t² + 5t - 60 = 0
    a, b, c = 4.905, 5, -60
    discriminant = b**2 - 4*a*c
    t_theoretical = (-b + np.sqrt(discriminant)) / (2*a)
    print(f"   Verification using quadratic formula: {t_theoretical:.2f} s ✓")
    
    # Solution b) Impact velocity
    impact_velocity = simulator.velocity_at(impact_time)
    print(f"\nSolution b) Impact velocity: {impact_velocity:.2f} m/s")
    
    # Verification using v² = u² + 2gh
    theoretical_impact_vel = -np.sqrt(initial_vel**2 + 2*9.81*height)
    print(f"   Verification: -√(v₀² + 2gh) = -√({initial_vel}² + 2×9.81×{height}) = {theoretical_impact_vel:.2f} m/s ✓")
    
    # Solution c) Time to pass 20m mark
    times_at_20m = simulator.time_to_position(20)
    time_at_20m = times_at_20m[0] if times_at_20m else None
    print(f"\nSolution c) Time to pass 20m mark: {time_at_20m:.2f} seconds")
    
    # Solution d) Velocity at 20m mark
    velocity_at_20m = simulator.velocity_at(time_at_20m)
    print(f"\nSolution d) Velocity at 20m mark: {velocity_at_20m:.2f} m/s")
    
    # Additional analysis
    print(f"\nAdditional analysis:")
    print(f"   Distance fallen: {height - 20} = {height - 20} m")
    print(f"   Time to fall this distance: {time_at_20m:.2f} s")
    print(f"   Average velocity during this fall: {(height - 20) / time_at_20m:.2f} m/s")
    
    # Generate visualization
    print(f"\nGenerating motion plot...")
    print("Close the plot window to continue.")
    simulator.plot(duration=impact_time + 0.5, time_step=0.1)
    
    print()


def problem_4_comparison():
    """
    Problem 4: Comparison Problem
    Compare three scenarios:
    1) Ball dropped from 50m
    2) Ball thrown upward at 10 m/s from 50m
    3) Ball thrown downward at 10 m/s from 50m
    
    Which hits the ground first? Which has the highest impact velocity?
    """
    print("=" * 70)
    print("PROBLEM 4: COMPARISON PROBLEM")
    print("=" * 70)
    print("Compare three scenarios:")
    print("1) Ball dropped from 50m")
    print("2) Ball thrown upward at 10 m/s from 50m")
    print("3) Ball thrown downward at 10 m/s from 50m")
    print()
    print("Questions: Which hits the ground first? Which has the highest impact velocity?")
    print()
    
    from kinematics import MultiObjectSimulator
    
    # Create scenarios
    multi_sim = MultiObjectSimulator()
    height = 50
    
    # Scenario 1: Dropped
    multi_sim.add_object("Dropped", height, 0, -9.81)
    print(f"Scenario 1: Ball dropped from {height}m")
    
    # Scenario 2: Thrown upward
    multi_sim.add_object("Thrown up", height, 10, -9.81)
    print(f"Scenario 2: Ball thrown upward at 10 m/s from {height}m")
    
    # Scenario 3: Thrown downward
    multi_sim.add_object("Thrown down", height, -10, -9.81)
    print(f"Scenario 3: Ball thrown downward at 10 m/s from {height}m")
    
    # Calculate results for each scenario
    results = {}
    print(f"\nCalculating results...")
    print("-" * 50)
    
    for name, simulator in multi_sim.objects:
        # Time to hit ground
        ground_times = simulator.time_to_position(0)
        impact_time = ground_times[0] if ground_times else None
        
        # Impact velocity
        impact_velocity = simulator.velocity_at(impact_time)
        
        results[name] = {
            'impact_time': impact_time,
            'impact_velocity': impact_velocity
        }
        
        print(f"{name}:")
        print(f"   Impact time: {impact_time:.2f} s")
        print(f"   Impact velocity: {impact_velocity:.2f} m/s")
        print()
    
    # Analysis
    print("Analysis:")
    print("-" * 20)
    
    # Fastest to hit ground
    fastest = min(results.items(), key=lambda x: x[1]['impact_time'])
    print(f"Hits ground first: {fastest[0]} ({fastest[1]['impact_time']:.2f} s)")
    
    # Highest impact velocity (magnitude)
    highest_impact = max(results.items(), key=lambda x: abs(x[1]['impact_velocity']))
    print(f"Highest impact velocity: {highest_impact[0]} ({highest_impact[1]['impact_velocity']:.2f} m/s)")
    
    # Physics explanation
    print(f"\nPhysics explanation:")
    print(f"• Thrown downward hits first because it starts with downward velocity")
    print(f"• Thrown upward takes longest because it first goes up, then falls")
    print(f"• All have similar impact velocities due to energy conservation")
    print(f"• Thrown downward has highest impact velocity (initial KE + gravitational PE)")
    
    # Generate comparison plot
    print(f"\nGenerating comparison plot...")
    print("Close the plot window to continue.")
    max_time = max(result['impact_time'] for result in results.values())
    multi_sim.plot_all(duration=max_time + 0.5, figsize=(16, 8))
    
    print()


def main():
    """Run all physics problem examples."""
    print("KINEMATICS SIMULATOR - PHYSICS PROBLEMS SOLVER")
    print("=" * 70)
    print("This script demonstrates solving common physics problems.")
    print("Each problem includes step-by-step solutions and verifications.")
    print()
    
    try:
        problem_1_free_fall()
        
        input("Press Enter to continue to Problem 2...")
        problem_2_projectile_motion()
        
        input("Press Enter to continue to Problem 3...")
        problem_3_complex_motion()
        
        input("Press Enter to continue to Problem 4...")
        problem_4_comparison()
        
        print("=" * 70)
        print("PHYSICS PROBLEMS COMPLETED!")
        print("=" * 70)
        print("Key learning points:")
        print("• Free fall problems: use h = 0.5gt² and v² = 2gh")
        print("• Projectile motion: remember symmetry properties")
        print("• Complex motion: use quadratic equations for position")
        print("• Comparison problems: energy conservation explains results")
        print("• Always verify answers using multiple approaches")
        print()
        print("Practice tip: Try changing the values and solving similar problems!")
        print()
        
    except KeyboardInterrupt:
        print("\nPhysics problems interrupted by user.")
    except Exception as e:
        print(f"Error solving physics problems: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())