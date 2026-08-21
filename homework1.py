def sign_function(x):
    """
    Returns the sign of a number.
    
    Args:
        x: A number (int or float)
    
    Returns:
        -1 if x < 0
        0 if x == 0
        1 if x > 0
    """
    if x < 0:
        return -1
    elif x == 0:
        return 0
    else:
        return 1


# Test cases
if __name__ == "__main__":
    print(f"sign_function(-5) = {sign_function(-5)}")  # Expected: -1
    print(f"sign_function(0) = {sign_function(0)}")    # Expected: 0
    print(f"sign_function(5) = {sign_function(5)}")    # Expected: 1
    print(f"sign_function(-0.5) = {sign_function(-0.5)}")  # Expected: -1
    print(f"sign_function(3.7) = {sign_function(3.7)}")  # Expected: 1
