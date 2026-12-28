"""Run all neuroevolution tests without requiring pytest."""

from .test_neural_network import test_neural_network
from .test_neural_network_parameters import test_parameter_management
from .test_population import test_population
from .test_crossover import test_crossover
from .test_mutation import test_mutation
from .test_evolution import test_evolution
from .test_evaluator import test_evaluator


def main():
    tests = [
        ("Neural network", test_neural_network),
        ("Neural network parameters", test_parameter_management),
        ("Population", test_population),
        ("Crossover", test_crossover),
        ("Mutation", test_mutation),
        ("Evolution", test_evolution),
        ("Environment evaluator", test_evaluator),
    ]

    print("========== NEUROEVOLUTION TEST SUITE ==========")

    for name, test in tests:
        print(f"\n--- {name} ---")
        test()

    print("\n========== ALL TESTS PASSED ==========")


if __name__ == "__main__":
    main()
