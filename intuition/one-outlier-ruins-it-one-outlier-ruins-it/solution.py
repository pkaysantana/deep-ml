def quantize(weights, group_size):
    # Store the reconstructed weights here
    result = []

    # Split weights into neighbouring groups
    for i in range(0, len(weights), group_size):
        group = weights[i:i + group_size]

        # Calculate one shared scale per group
        # abs() removes the sign so we can compare magnitudes
        scale = max(abs(w) for w in group) / 127

        # Avoid division by zero if every weight is zero
        if scale == 0:
            result.extend(group)
            continue

        for weight in group:
            # Convert the weight to its nearest integer
            stored = round(weight / scale)

            # Keep the integer within [-127, 127]
            stored = max(-127, min(127, stored))

            # Reconstruct the approximate original weight
            result.append(stored * scale)

    # Return reconstructed weights in their original order
    return result