def print_multiplication_table(size=10):
    """Print a formatted multiplication table."""
    
    print("=" * (size * 5 + 6))
    print(" MULTIPLICATION TABLE ".center(size * 5 + 6, "="))
    print("=" * (size * 5 + 6))
    
    # Print header row
    print(f"{'×':>4}", end=" |")
    for i in range(1, size + 1):
        print(f"{i:>4}", end=" ")
    print()
    print("-" * (size * 5 + 6))
    
    # Print each row
    for i in range(1, size + 1):
        print(f"{i:>4}", end=" |")
        for j in range(1, size + 1):
            print(f"{i * j:>4}", end=" ")
        print()
    
    print("=" * (size * 5 + 6))


if __name__ == "__main__":
    print_multiplication_table(10)
