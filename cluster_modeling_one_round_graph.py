import random
import matplotlib.pyplot as plt


def pick_random_numbers(val_shares_sample, val_shares_all):
    """
    Pick m unique numbers randomly from a range of n numbers and return them in sorted order.

    :param m: Number of unique numbers to pick
    :param n: Range of numbers to pick from (1 to n inclusive)
    :return: Sorted list of m picked numbers
    """
    if val_shares_sample > val_shares_all:
        raise ValueError("m must be less than or equal to n")

    attacker_val_shares = random.sample(range(1, val_shares_all + 1), val_shares_sample)
    return sorted(attacker_val_shares)


# # Example usage
# m = 50  # Number of numbers to pick
# n = 200  # Range of numbers
# attacker_val_shares = pick_random_numbers(m, n)
# print("Picked Numbers:", attacker_val_shares)


def count_controlled_clusters(attacker_val_shares, cluster_size, threshold_size):
    """
    Count the number of clusters which have at least threshold_size numbers present in them.

    :param attacker_val_shares: A sorted list of numbers
    :param cluster_size: Size of each cluster
    :param threshold_size: Minimum number of numbers required in a cluster to consider it controlled
    :return: Number of controlled clusters
    """
    controlled_clusters = 0
    current_cluster = 1

    while current_cluster * cluster_size <= max(attacker_val_shares):
        # Calculate the range for the current cluster
        cluster_start = (current_cluster - 1) * cluster_size + 1
        cluster_end = current_cluster * cluster_size

        # Count how many numbers fall into the current cluster
        count = sum(cluster_start <= num <= cluster_end for num in attacker_val_shares)

        # Increment the controlled_clusters if the count meets or exceeds the threshold
        if count >= threshold_size:
            controlled_clusters += 1

        current_cluster += 1

    return controlled_clusters


def run_simulation():
    cluster_size = 16
    threshold_size = 11
    TVL_in_eth = 150000
    validators = int(TVL_in_eth / 32)
    val_shares_all = int(cluster_size * validators)

    ratios = []
    single_vals = []
    val_clusters = []

    # Adjust loop for attacker_controlled_ratio from 0.01 to 1 inclusive
    for attacker_controlled_ratio in [i / 100 for i in range(1, 101)]:
        val_shares_sample = int(val_shares_all * attacker_controlled_ratio)
        attacker_val_shares = pick_random_numbers(val_shares_sample, val_shares_all)
        controlled_clusters = count_controlled_clusters(
            attacker_val_shares, cluster_size, threshold_size
        )
        num_of_validators = val_shares_all / cluster_size

        single_val_attacker_relative = val_shares_sample / val_shares_all
        val_clusters_attacker_relative = controlled_clusters / num_of_validators

        ratios.append(attacker_controlled_ratio)
        single_vals.append(single_val_attacker_relative)
        val_clusters.append(val_clusters_attacker_relative)

    return ratios, single_vals, val_clusters


# Run simulation
ratios, single_vals, val_clusters = run_simulation()

# Plotting
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(ratios, single_vals, label="Single Validator Ratio", marker="o")
ax.plot(ratios, val_clusters, label="Validator Clusters Ratio", marker="x")

plt.xlabel("Attacker Controlled Ratio")
plt.ylabel("Ratios")
plt.title("Ratios by Attacker Controlled Ratio")
plt.legend()

plt.tight_layout()
plt.savefig("Attacker_Controlled_Ratio_chart.png")
plt.show()
