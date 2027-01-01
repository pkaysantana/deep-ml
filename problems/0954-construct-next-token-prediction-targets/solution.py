def make_input_target(token_ids, context_size):
    """Build input and target sequences for next-token prediction."""

    # An empty context produces two empty sequences
    if context_size == 0:
        return [[], []]

    # We need one extra token for the final prediction
    if len(token_ids) < context_size + 1:
        raise ValueError("Not enough tokens")

    # Take the first context_size tokens as inputs
    x = token_ids[:context_size]

    # Shift the starting position by one to obtain targets
    y = token_ids[1:context_size + 1]

    # Return both sequences as a list
    return [x, y]