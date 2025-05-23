from brian2 import *
from hh_model import get_hh_equations, get_default_parameters

def run_hh_simulation(duration=100*ms, params=None):
    """
    Runs a Hodgkin-Huxley simulation with given parameters.
    
    Args:
        duration: Simulation duration (Brian2 quantity, e.g., 100*ms)
        params: Dictionary of model parameters (overrides defaults)
    
    Returns:
        state_monitor: Brian2 StateMonitor with simulation results
    """
    # Set Brian2 to standalone mode for performance
    set_device('runtime')
    
    # Get default parameters and update with provided ones
    default_params = get_default_parameters()
    if params is not None:
        default_params.update(params)
    
    # Create neuron group
    eqs = get_hh_equations()
    neuron = NeuronGroup(1, eqs, method='exponential_euler', namespace=default_params)
    
    # Set initial conditions
    neuron.V = default_params['V_init']
    neuron.m = default_params['m_init']
    neuron.h = default_params['h_init']
    neuron.n = default_params['n_init']
    
    # Record variables
    state_monitor = StateMonitor(neuron, ['V', 'm', 'h', 'n'], record=True)
    
    # Run simulation
    run(duration)
    
    return state_monitor