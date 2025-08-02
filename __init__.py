"""
Kinematics Simulator Library

A comprehensive physics simulation library for 1D kinematics with constant acceleration.
Provides tools for calculating position, velocity, and creating visualizations.
"""

from .kinematics import (
    KinematicsSimulator,
    MultiObjectSimulator,
    free_fall_simulator,
    projectile_motion_1d,
    constant_acceleration_motion,
    calculate_time_of_flight,
    calculate_max_height,
    calculate_impact_velocity,
)

__version__ = "1.7.2"
__author__ = "Proleak Innovation"
__email__ = "center@proleakinnovation.com"

__all__ = [
    "KinematicsSimulator",
    "MultiObjectSimulator",
    "free_fall_simulator",
    "projectile_motion_1d", 
    "constant_acceleration_motion",
    "calculate_time_of_flight",
    "calculate_max_height",
    "calculate_impact_velocity",
]