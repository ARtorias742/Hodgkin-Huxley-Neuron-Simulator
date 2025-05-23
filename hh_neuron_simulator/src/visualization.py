import matplotlib.pyplot as plt
from brian2 import *

def plot_simulation_results(state_monitor, title="Hodgkin-Huxley Neuron Simulation"):
    """
    Plots membrane potential and gating variables from simulation.
    
    Args:
        state_monitor: Brian2 StateMonitor with simulation results
        title: Plot title
    """
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
    
    # Plot membrane potential
    ax1.plot(state_monitor.t/ms, state_monitor.V[0]/mV, label='V_m')
    ax1.set_xlabel('Time (ms)')
    ax1.set_ylabel('Membrane Potential (mV)')
    ax1.set_title(title)
    ax1.grid(True)
    ax1.legend()
    
    # Plot gating variables
    ax2.plot(state_monitor.t/ms, state_monitor.m[0], label='m (Na activation)')
    ax2.plot(state_monitor.t/ms, state_monitor.h[0], label='h (Na inactivation)')
    ax2.plot(state_monitor.t/ms, state_monitor.n[0], label='n (K activation)')
    ax2.set_xlabel('Time (ms)')
    ax2.set_ylabel('Gating Variables')
    ax2.set_title('Ion Channel Gating Variables')
    ax2.grid(True)
    ax2.legend()
    
    plt.tight_layout()
    plt.savefig('simulation_results.png')
    plt.close()