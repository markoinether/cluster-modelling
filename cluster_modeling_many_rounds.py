import random

# 1 set amount of attacker controlled and all free shares
# 2 build a validator out of these shares, adjust free shares
# 3 repeat


def assign_validators(
    num_to_assign, attacker_val_shares, all_shares, cluster_size, cluster_threshold
):
    # creates
    attacker_val_count = 0

    print("attacker_val_shares: ", attacker_val_shares)
    print("all_shares: ", all_shares)
    print("------------------------------------------------")

    # assigns a validator to available shares
    for _ in range(num_to_assign):
        attacker_controls_val, attacker_val_shares_to_remove = check_validator_control(
            pick_random_shares(attacker_val_shares, all_shares),
            cluster_size,
            cluster_threshold,
        )

        # lowers the amounts of attacker available shares after validator assignment
        attacker_val_shares -= attacker_val_shares_to_remove
        print("attacker_val_shares_to_remove: ", attacker_val_shares_to_remove)
        print("attacker_val_shares: ", attacker_val_shares)

        # lowers the amounts of overall available shares after validator assignment
        all_shares -= cluster_size
        print("all_shares: ", all_shares)

        if attacker_controls_val:
            attacker_val_count += 1

        print("attacker_val_count: ", attacker_val_count)

    return attacker_val_count, attacker_val_shares


def pick_random_shares(val_shares_sample, val_shares_all):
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


# def attacker_controls_val(attacker_val_shares):

#             if random.randint(attacker_val_shares, active_validator_set) <= num_of_my_validators:
#                 block_proposals += 1

# def validators_attacker_controls(val_shares_attacker, val_shares_all):


def check_validator_control(list, cluster_size, cluster_threshold):
    """
    Check if the ordered list, when cut above 16, contains more than 10 elements.

    :param lst: List of integers
    :return: True if the modified list has more than 10 elements, False otherwise
    """
    # Order the list
    ordered_list = sorted(list)

    # Cut the list above cluster size
    cut_list = [x for x in ordered_list if x <= cluster_size]

    # print("cut_list: ", cut_list)

    # Check the length of the cut list
    attacker_validator_shares_num = len(cut_list)
    attacker_controls_validator = attacker_validator_shares_num >= cluster_threshold

    # print("attacker_controls_validator: ", attacker_controls_validator)
    # print("attacker_validator_shares_num: ", attacker_validator_shares_num)

    return attacker_controls_validator, attacker_validator_shares_num


# Example usage check_validator_control()
example_list = [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    16,
    17,
    18,
    19,
    20,
    153,
]
cluster_s = 16
cluster_t = 11
result = check_validator_control(example_list, cluster_s, cluster_t)


# # Example usage
# m = 50  # Number of numbers to pick
# n = 200  # Range of numbers
# attacker_val_shares = pick_random_shares(m, n)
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


# # Example usage
# # --------------------------------


cluster_size = 16
threshold_size = 11

TVL_in_eth = 1000
validators = int(TVL_in_eth / 32)

val_shares_all = int(cluster_size * validators)  # Range of numbers
attacker_controlled_ratio = 0.4

val_shares_sample = int(
    val_shares_all * attacker_controlled_ratio
)  # Number of numbers to pick

num_val_to_assign = 10

attacker_val_count, attacker_val_shares_left = assign_validators(
    num_val_to_assign, val_shares_sample, val_shares_all, cluster_size, threshold_size
)


# print("------------------------------------------------")
# print("Picked Shares at random:", attacker_val_shares)
print("------------------------------------------------")
print("unallocated TVL in ETH: ", TVL_in_eth)


print("------------------------------------------------")
print("cluster_size", cluster_size)
print("threshold_size:", threshold_size)
print("Number of potential validators:", validators)
print("Attacker controls share ratio:", attacker_controlled_ratio)


print("------------------------------------------------")
print("val_shares_all: ", val_shares_all)
print("attacker_val_shares: ", val_shares_sample)


print("------------------------------------------------")
print("------------------------------------------------")
print("------------------------------------------------")

print("all assigned validators: ", num_val_to_assign)
print("attacker_val_count: ", attacker_val_count)
print("------------------------------------------------")

print(
    "NO RANDOMNESS - Number of attacker controlled single validators:",
    attacker_controlled_ratio * validators,
)
print("------------------------------------------------")


print(
    "FULL RANDOMNESS - Number of attacker controlled validator clusters:",
    attacker_val_count,
)
print("------------------------------------------------")

print(
    "attacker_val_shares_left:",
    attacker_val_shares_left,
)
print("------------------------------------------------")
print("------------------------------------------------")

print(
    "Number of attacker controlled validator clusters %:",
    attacker_val_count / num_val_to_assign,
)


print("------------------------------------------------")
print(
    "Implied Collateral Multiplier:",
    attacker_controlled_ratio / (attacker_val_count / num_val_to_assign),
)
print("------------------------------------------------")
