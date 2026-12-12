from goldbach import find_primes, goldbach_pairs, preprocess
import matplotlib.pyplot as plt
import mplcursors

# n = 50,000
points = preprocess(50000)

# colors and labels for different remainder groups
color = {0: "tab:red", 1: "tab:green", 2: "tab:blue"}
label = {0: "n mod 3 = 0", 1: "n mod 3 = 1", 2: "n mod 3 = 2"}

# scatter the points remainder groups one by one with corresponding color and label, dot_size =1 and 0.5 transparency
for remainder, (x, y) in points.items():
    plt.scatter (x, y, s=1, alpha=0.5,color=color[remainder], label=label[remainder])


# graph details
plt.xlabel("Even number n greater than 2")
plt.ylabel("# of two prime number combinations that sum up to n")
plt.legend(markerscale=5)
plt.title("Goldbach's Comet")
plt.tight_layout()

# save it in folder
plt.savefig("output/goldbach's_comet.png", dpi=300)
# hover over dots? Toggle on and off
mplcursors.cursor(hover=True)

plt.show()