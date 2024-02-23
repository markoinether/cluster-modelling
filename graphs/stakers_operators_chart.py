import matplotlib.pyplot as plt

# import numpy as np

# Pie chart sizes
sizes = [90, 10]

# Labels for each section
labels = ["$R_{s}$ - Staker Rewards", "$R_{o}$ - Operator Rewards"]

# Color for each section
# colors = ["#ff9999", "#66b3ff"]

# Explode the 1st slice (i.e., 'Subset 1')
explode = (0.1, 0)

plt.pie(
    sizes,
    explode=explode,
    labels=labels,
    # colors=colors,
    autopct="%1.1f%%",
    shadow=False,
    startangle=90,
)

# Draw circle for a more aesthetic pie chart
plt.axis("equal")
plt.tight_layout()


# Save the figure to the current directory
plt.savefig("stakers_operators_chart.png")

# Display the plot
plt.show()
