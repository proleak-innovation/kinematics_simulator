"""
Kinematics Simulator Library

A comprehensive physics simulation library for 1D kinematics with constant acceleration.
Provides tools for calculating position, velocity, and creating visualizations.
"""

from typing import Union, Tuple, List, Optional, Dict, Any
import matplotlib.pyplot as plt
import numpy as np


class KinematicsSimulator:
    """
    A physics simulator for 1D kinematics with constant acceleration.
    
    This class provides methods to calculate position and velocity at any time,
    simulate motion over time periods, and create visualizations.
    
    Attributes:
        x0 (float): Initial position in meters
        v0 (float): Initial velocity in m/s
        a (float): Constant acceleration in m/s²
    """
    
    def __init__(self, initial_position: float = 0.0, initial_velocity: float = 0.0, 
                 acceleration: float = 0.0) -> None:
        """
        Initialize the kinematics simulator.
        
        Args:
            initial_position: Initial position in meters (default: 0.0)
            initial_velocity: Initial velocity in m/s (default: 0.0)
            acceleration: Constant acceleration in m/s² (default: 0.0)
        
        Raises:
            TypeError: If any parameter is not a number
        """
        self._validate_numeric_input(initial_position, "initial_position")
        self._validate_numeric_input(initial_velocity, "initial_velocity")
        self._validate_numeric_input(acceleration, "acceleration")
        
        self.x0 = float(initial_position)
        self.v0 = float(initial_velocity)
        self.a = float(acceleration)

    def _validate_numeric_input(self, value: Any, param_name: str) -> None:
        """Validate that input is numeric."""
        if not isinstance(value, (int, float, np.number)):
            raise TypeError(f"{param_name} must be a number, got {type(value)}")

    def _validate_time_input(self, t: Union[float, np.ndarray]) -> Union[float, np.ndarray]:
        """Validate and convert time input."""
        if isinstance(t, (list, tuple)):
            t = np.array(t)
        
        if isinstance(t, np.ndarray):
            if np.any(t < 0):
                raise ValueError("Time values cannot be negative")
        elif isinstance(t, (int, float, np.number)):
            if t < 0:
                raise ValueError("Time cannot be negative")
            t = float(t)
        else:
            raise TypeError(f"Time must be a number or array, got {type(t)}")
        
        return t

    def position_at(self, t: Union[float, np.ndarray]) -> Union[float, np.ndarray]:
        """
        Calculate position at given time(s) using kinematic equation.
        
        Uses the equation: x(t) = x₀ + v₀t + ½at²
        
        Args:
            t: Time(s) in seconds (can be single value or array)
        
        Returns:
            Position(s) in meters corresponding to input time(s)
        
        Raises:
            ValueError: If time is negative
            TypeError: If time is not numeric
        """
        t = self._validate_time_input(t)
        return self.x0 + self.v0 * t + 0.5 * self.a * t**2

    def velocity_at(self, t: Union[float, np.ndarray]) -> Union[float, np.ndarray]:
        """
        Calculate velocity at given time(s) using kinematic equation.
        
        Uses the equation: v(t) = v₀ + at
        
        Args:
            t: Time(s) in seconds (can be single value or array)
        
        Returns:
            Velocity(ies) in m/s corresponding to input time(s)
        
        Raises:
            ValueError: If time is negative
            TypeError: If time is not numeric
        """
        t = self._validate_time_input(t)
        return self.v0 + self.a * t

    def acceleration_at(self, t: Union[float, np.ndarray]) -> Union[float, np.ndarray]:
        """
        Get acceleration at given time(s). Since acceleration is constant, 
        this always returns the same value.
        
        Args:
            t: Time(s) in seconds (can be single value or array)
        
        Returns:
            Acceleration in m/s² (constant for all times)
        """
        t = self._validate_time_input(t)
        if isinstance(t, np.ndarray):
            return np.full_like(t, self.a)
        return self.a

    def time_to_position(self, target_position: float) -> List[float]:
        """
        Calculate time(s) when object reaches a specific position.
        
        Solves the quadratic equation: ½at² + v₀t + (x₀ - target_position) = 0
        
        Args:
            target_position: Target position in meters
        
        Returns:
            List of time values (can be 0, 1, or 2 solutions)
        
        Raises:
            TypeError: If target_position is not numeric
        """
        self._validate_numeric_input(target_position, "target_position")
        
        # Quadratic equation: 0.5*a*t² + v0*t + (x0 - target_position) = 0
        a_coeff = 0.5 * self.a
        b_coeff = self.v0
        c_coeff = self.x0 - target_position
        
        if abs(a_coeff) < 1e-10:  # Linear motion (a ≈ 0)
            if abs(b_coeff) < 1e-10:  # No motion
                return [0.0] if abs(c_coeff) < 1e-10 else []
            t = -c_coeff / b_coeff
            return [t] if t >= 0 else []
        
        # Quadratic motion
        discriminant = b_coeff**2 - 4*a_coeff*c_coeff
        
        if discriminant < 0:
            return []  # No real solutions
        elif discriminant == 0:
            t = -b_coeff / (2*a_coeff)
            return [t] if t >= 0 else []
        else:
            sqrt_discriminant = np.sqrt(discriminant)
            t1 = (-b_coeff + sqrt_discriminant) / (2*a_coeff)
            t2 = (-b_coeff - sqrt_discriminant) / (2*a_coeff)
            return [t for t in [t1, t2] if t >= 0]

    def time_to_velocity(self, target_velocity: float) -> Optional[float]:
        """
        Calculate time when object reaches a specific velocity.
        
        Solves: v₀ + at = target_velocity
        
        Args:
            target_velocity: Target velocity in m/s
        
        Returns:
            Time in seconds, or None if impossible (when a = 0 and v₀ ≠ target)
        
        Raises:
            TypeError: If target_velocity is not numeric
        """
        self._validate_numeric_input(target_velocity, "target_velocity")
        
        if abs(self.a) < 1e-10:  # No acceleration
            return 0.0 if abs(self.v0 - target_velocity) < 1e-10 else None
        
        t = (target_velocity - self.v0) / self.a
        return t if t >= 0 else None

    def simulate(self, duration: float = 10.0, time_step: float = 0.1) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Simulate motion over a specified duration.
        
        Args:
            duration: Total simulation time in seconds (default: 10.0)
            time_step: Time step for simulation in seconds (default: 0.1)
        
        Returns:
            Tuple of (time_array, position_array, velocity_array)
        
        Raises:
            ValueError: If duration or time_step is not positive
            TypeError: If duration or time_step is not numeric
        """
        self._validate_numeric_input(duration, "duration")
        self._validate_numeric_input(time_step, "time_step")
        
        if duration <= 0:
            raise ValueError("Duration must be positive")
        if time_step <= 0:
            raise ValueError("Time step must be positive")
        
        t_values = np.arange(0, duration + time_step, time_step)
        x_values = self.position_at(t_values)
        v_values = self.velocity_at(t_values)

        return t_values, x_values, v_values

    def get_motion_summary(self, duration: float = 10.0) -> Dict[str, float]:
        """
        Get a summary of motion characteristics over the specified duration.
        
        Args:
            duration: Duration to analyze in seconds
        
        Returns:
            Dictionary containing motion statistics
        """
        t_values, x_values, v_values = self.simulate(duration, 0.01)
        
        return {
            'initial_position': self.x0,
            'initial_velocity': self.v0,
            'acceleration': self.a,
            'final_position': x_values[-1],
            'final_velocity': v_values[-1],
            'max_position': np.max(x_values),
            'min_position': np.min(x_values),
            'max_velocity': np.max(v_values),
            'min_velocity': np.min(v_values),
            'displacement': x_values[-1] - x_values[0],
            'average_velocity': (x_values[-1] - x_values[0]) / duration
        }

    def plot(self, duration: float = 10.0, time_step: float = 0.1, 
             figsize: Tuple[float, float] = (12, 5), save_path: Optional[str] = None,
             show_grid: bool = True, plot_acceleration: bool = False) -> plt.Figure:
        """
        Create plots showing position and velocity vs time.
        
        Args:
            duration: Total time to plot in seconds (default: 10.0)
            time_step: Time step for plotting in seconds (default: 0.1)
            figsize: Figure size as (width, height) in inches (default: (12, 5))
            save_path: Path to save the plot (optional)
            show_grid: Whether to show grid lines (default: True)
            plot_acceleration: Whether to include acceleration plot (default: False)
        
        Returns:
            matplotlib Figure object
        
        Raises:
            ValueError: If duration or time_step is not positive
        """
        t, x, v = self.simulate(duration, time_step)
        
        num_plots = 3 if plot_acceleration else 2
        fig, axes = plt.subplots(1, num_plots, figsize=figsize)
        
        if num_plots == 2:
            ax1, ax2 = axes
        else:
            ax1, ax2, ax3 = axes

        # Position plot
        ax1.plot(t, x, label="Position (x)", color='blue', linewidth=2)
        ax1.set_xlabel("Time (s)")
        ax1.set_ylabel("Position (m)")
        ax1.set_title("Position vs Time")
        if show_grid:
            ax1.grid(True, alpha=0.3)
        ax1.legend()

        # Velocity plot
        ax2.plot(t, v, label="Velocity (v)", color="orange", linewidth=2)
        ax2.set_xlabel("Time (s)")
        ax2.set_ylabel("Velocity (m/s)")
        ax2.set_title("Velocity vs Time")
        if show_grid:
            ax2.grid(True, alpha=0.3)
        ax2.legend()
        
        # Acceleration plot (if requested)
        if plot_acceleration:
            a_values = self.acceleration_at(t)
            ax3.plot(t, a_values, label="Acceleration (a)", color="red", linewidth=2)
            ax3.set_xlabel("Time (s)")
            ax3.set_ylabel("Acceleration (m/s²)")
            ax3.set_title("Acceleration vs Time")
            if show_grid:
                ax3.grid(True, alpha=0.3)
            ax3.legend()

        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
        return fig

# Example usage
if __name__ == "__main__":
    simulator = KinematicsSimulator(initial_position=0, initial_velocity=10, acceleration=-9.8)
    simulator.plot(duration=2)