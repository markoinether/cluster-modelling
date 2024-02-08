import matplotlib.pyplot as plt
import numpy as np

# Number of operators
num_operators = 20

# Generate random values for each operator
operator_values = np.random.randint(1, 51, size=num_operators)

# Generate operator labels
operator_labels = [f"Operator {i+1}" for i in range(num_operators)]

# Plot pie chart
fig, ax = plt.subplots()
ax.pie(operator_values, labels=operator_labels, autopct="%1.1f%%", startangle=90)

# Equal aspect ratio ensures that pie is drawn as a circle.
ax.axis("equal")

# Adjust layout to make room for the legend
plt.tight_layout()

# Save the figure
plt.savefig("operators_pie_chart.png")

# Display the plot
plt.show()

# # Plot pie chart without individual labels for clarity
# fig, ax = plt.subplots()
# ax.pie(operator_values, startangle=90)

# # Equal aspect ratio ensures that pie is drawn as a circle.
# ax.axis("equal")

# # Adjust layout
# plt.tight_layout()


# # Display the plot
# plt.show()
