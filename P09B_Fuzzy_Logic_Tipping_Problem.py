"""Required packages: numpy, scikit-fuzzy, matplotlib. Install with: python -m pip install numpy scikit-fuzzy matplotlib"""

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

quality = ctrl.Antecedent(np.arange(0, 11, 1), "quality")
service = ctrl.Antecedent(np.arange(0, 11, 1), "service")
tip = ctrl.Consequent(np.arange(0, 26, 1), "tip")

quality.automf(3)
service.automf(3)

tip["low"] = fuzz.trimf(tip.universe, [0, 0, 13])
tip["medium"] = fuzz.trimf(tip.universe, [0, 13, 25])
tip["high"] = fuzz.trimf(tip.universe, [13, 25, 25])

rule1 = ctrl.Rule(quality["poor"] | service["poor"], tip["low"])
rule2 = ctrl.Rule(service["average"], tip["medium"])
rule3 = ctrl.Rule(service["good"] | quality["good"], tip["high"])

controller = ctrl.ControlSystem([rule1, rule2, rule3])
simulation = ctrl.ControlSystemSimulation(controller)

quality_score = float(input("Enter food quality (0-10): "))
service_score = float(input("Enter service rating (0-10): "))
if not 0 <= quality_score <= 10 or not 0 <= service_score <= 10:
    raise ValueError("Food quality and service ratings must be between 0 and 10.")

simulation.input["quality"] = quality_score
simulation.input["service"] = service_score
simulation.compute()

print("Recommended tip:", round(simulation.output["tip"], 4), "%")
tip.view(sim=simulation)
plt.show()

"""Description: Uses fuzzy membership functions and expert rules to calculate a restaurant tip percentage from food quality and service ratings."""
