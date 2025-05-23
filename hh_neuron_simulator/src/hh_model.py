
from brian2 import *

def get_hh_equations():
    """
    Returns the Hodgkin-Huxley model equations as a string for Brian2.
    """
    equations = """
    dV/dt = (I_ext - I_Na - I_K - I_L) / C : volt
    I_Na = gNa * m**3 * h * (V - E_Na) : amp/cm**2
    I_K = gK * n**4 * (V - E_K) : amp/cm**2
    I_L = gL * (V - E_L) : amp/cm**2
    
    dm/dt = (alpha_m * (1 - m) - beta_m * m) : 1
    dh/dt = (alpha_h * (1 - h) - beta_h * h) : 1
    dn/dt = (alpha_n * (1 - n) - beta_n * n) : 1
    
    alpha_m = 0.1 * (V + 40 * mV) / (1 - exp(-(V + 40 * mV) / (10 * mV))) / ms : 1/second
    beta_m = 4 * exp(-(V + 65 * mV) / (18 * mV)) / ms : 1/second
    alpha_h = 0.07 * exp(-(V + 65 * mV) / (20 * mV)) / ms : 1/second
    beta_h = 1 / (1 + exp(-(V + 35 * mV) / (10 * mV))) / ms : 1/second
    alpha_n = 0.01 * (V + 55 * mV) / (1 - exp(-(V + 55 * mV) / (10 * mV))) / ms : 1/second
    beta_n = 0.125 * exp(-(V + 65 * mV) / (80 * mV)) / ms : 1/second
    """
    return equations

def get_default_parameters():
    """
    Returns default parameters for the Hodgkin-Huxley model.
    """
    return {
        'C': 1 * ufarad / cm**2,  # Membrane capacitance
        'gNa': 120 * msiemens / cm**2,  # Sodium conductance
        'gK': 36 * msiemens / cm**2,  # Potassium conductance
        'gL': 0.3 * msiemens / cm**2,  # Leak conductance
        'E_Na': 50 * mV,  # Sodium reversal potential
        'E_K': -77 * mV,  # Potassium reversal potential
        'E_L': -54.4 * mV,  # Leak reversal potential
        'I_ext': 10 * uA / cm**2,  # External current
        'V_init': -65 * mV,  # Initial membrane potential
        'm_init': 0.05,  # Initial sodium activation
        'h_init': 0.6,  # Initial sodium inactivation
        'n_init': 0.32,  # Initial potassium activation
        'area': 1 * cm**2  # Membrane area (not used in equations but kept for compatibility)
    }