import numpy as np
import vpi_tc_pde as pde

'''
Nested 2D Parameter Sweep

Outer loop (depth=1): ScalingFactor of PulseArbitrSeqEl_vtms2
                      from 0.0 to 0.4 in X steps
Inner loop (depth=2): Amplitude of DC_Source_vtms2
                      from 0.0 to 3.0 in Y steps

Total simulation runs: X x Y 
'''

sweep_name = 'sweep_nested'

# --- Outer sweep: ScalingFactor ---
outer_rule_name = 'rule_scalingfactor'
outer_param     = 'PulseArbitrSeqEl_vtms2.ScalingFactor'
outer_start     = 0.0
outer_end       = 0.4
outer_n_steps   = 10
outer_step      = (outer_end - outer_start) / (outer_n_steps - 1)

# --- Inner sweep: Amplitude ---
inner_rule_name = 'rule_amplitude'
inner_param     = 'DC_Source_vtms2.Amplitude'
inner_start     = 0.0
inner_end       = 3.0
inner_n_steps   = 100
inner_step      = (inner_end - inner_start) / (inner_n_steps - 1)

'''
Creating Sweep Rules
'''

# Outer rule - depth=1 means this is the outermost loop
# (ScalingFactor changes slowest; for each of its values,
# the full inner Amplitude sweep is executed)
pde.sweeprule("continuous", outer_rule_name)
pde.sweeprulemodify(outer_rule_name, depth=1)
pde.sweeprulemodify(outer_rule_name, datatype="float")
pde.sweeprulemodify(outer_rule_name,
                    startvalue=outer_start,
                    endvalue=outer_end,
                    stepsize=outer_step)

# Inner rule - depth=2 means this is the innermost loop
# (Amplitude sweeps 0.0 -> 3.0 at every ScalingFactor point)
pde.sweeprule("continuous", inner_rule_name)
pde.sweeprulemodify(inner_rule_name, depth=2)
pde.sweeprulemodify(inner_rule_name, datatype="float")
pde.sweeprulemodify(inner_rule_name,
                    startvalue=inner_start,
                    endvalue=inner_end,
                    stepsize=inner_step)

'''
Creating Sweep Control
'''

pde.sweep(sweep_name)
pde.sweepsetoption(sweep_name, "interactive", False)
pde.sweepsetoption(sweep_name, "parallel", False)

# Register both rules with the sweep
pde.sweepaddrule(sweep_name, outer_rule_name)
pde.sweepaddrule(sweep_name, inner_rule_name)

# Assign each rule to its component parameter.
# VPI targets component-level parameters using the format:
# "InstanceName.ParameterName". 
pde.sweepassign(sweep_name, outer_param, outer_rule_name)
pde.sweepassign(sweep_name, inner_param, inner_rule_name)

pde.run(1, sweep=sweep_name)
