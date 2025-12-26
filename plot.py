import matplotlib.pyplot as plt

def plot_errors(errors, title):
    plt.figure()
    plt.plot(errors, marker='o')
    plt.yscale('log')
    plt.xlabel("Iteration")
    plt.ylabel("Error")
    plt.title(title)
    plt.grid(True)
    plt.show()
