import math
from methods import dichotomy, fixed_point, newton
from plot import plot_errors

def get_valid_function():
    """Demande à l'utilisateur d'entrer une fonction valide"""
    while True:
        func_input = input("Entrez f(x) (utilisez math si nécessaire, ex: x**3 - x - 2): ")
        try:
            # Tester si la fonction est valide en l'évaluant avec une valeur test
            f = lambda x: eval(func_input)
            # Tester avec quelques valeurs
            test_values = [0, 1, -1]
            for val in test_values:
                result = f(val)
                # Vérifier que le résultat est un nombre
                if not isinstance(result, (int, float, complex)):
                    raise ValueError("La fonction doit retourner un nombre")
            
            print("✓ Fonction valide acceptée")
            return f
        
        except (SyntaxError, NameError, TypeError, ValueError) as e:
            print(f"✗ Erreur: La fonction entrée n'est pas valide.")
            print(f"  Détail: {type(e).__name__}")
            print("  Veuillez entrer une fonction mathématique valide (ex: x**2 - 4, math.sin(x), etc.)\n")
        except Exception as e:
            print(f"✗ Erreur inattendue: {e}")
            print("  Veuillez réessayer.\n")

# Obtenir une fonction valide
f = get_valid_function()

eps = 1e-6

print("\nChoisissez une méthode numérique:")
print("1 - Dichotomie")
print("2 - Point Fixe")
print("3 - Newton-Raphson")

choice = int(input("Votre choix: "))

if choice == 1:
    a = float(input("Entrez a: "))
    b = float(input("Entrez b: "))
    root, it, errors, order = dichotomy(f, a, b, eps)
    print("Racine =", root)
    print("Itérations =", it)
    print("Ordre de convergence ≈", order)
    plot_errors(errors, "Convergence Dichotomie")

elif choice == 2:
    x0 = float(input("Entrez x0: "))
    g = lambda x: x - 0.1 * f(x)
    root, it, errors, order = fixed_point(g, x0, eps)
    print("Racine =", root)
    print("Itérations =", it)
    print("Ordre de convergence ≈", order)
    plot_errors(errors, "Convergence Point Fixe")

elif choice == 3:
    x0 = float(input("Entrez x0: "))
    df = lambda x: (f(x + 1e-6) - f(x - 1e-6)) / (2e-6)
    root, it, errors, order = newton(f, df, x0, eps)
    print("Racine =", root)
    print("Itérations =", it)
    print("Ordre de convergence ≈", order)
    plot_errors(errors, "Convergence Newton-Raphson")
