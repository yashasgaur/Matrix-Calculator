import numpy as np

def read_matrix(name):
    print(f"\nEnter Matrix {name}")
    r = int(input(f"Rows for {name}: "))
    c = int(input(f"Cols for {name}: "))
    print(f"Enter {r} rows with {c} numbers each, space-separated")
    data = []
    for i in range(r):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        if len(row) != c:
            print("Wrong number of values; try again.")
            return read_matrix(name)
        data.append(row)
    return np.array(data, dtype=float)


def menu():
    print("=== Matrix Calculator (NumPy) ===")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Transpose")
    print("5. Determinant")
    print("6. Inverse")
    print("7. Exit")


def main():
    while True:
        menu()
        try:
            ch = int(input("\nEnter choice (1-7): "))
        except ValueError:
            print("Enter a number 1-7.")
            continue

        if ch == 1:
            A = read_matrix("A")
            B = read_matrix("B")
            if A.shape == B.shape:
                print("\nA + B =\n", A + B)
            else:
                print("Shapes must match for addition.")

        elif ch == 2:
            A = read_matrix("A")
            B = read_matrix("B")
            if A.shape == B.shape:
                print("\nA - B =\n", A - B)
            else:
                print("Shapes must match for subtraction.")

        elif ch == 3:
            A = read_matrix("A")
            B = read_matrix("B")
            if A.shape[1] == B.shape[0]:
                print("\nA @ B =\n", A @ B)
            else:
                print("Cols of A must equal rows of B.")

        elif ch == 4:
            A = read_matrix("A")
            print("\nA^T =\n", A.T)

        elif ch == 5:
            A = read_matrix("A")
            if A.shape[0] == A.shape[1]:
                print("\nDet(A) =", float(np.linalg.det(A)))
            else:
                print("Determinant only for square matrices.")

        elif ch == 6:
            A = read_matrix("A")
            if A.shape[0] == A.shape[1]:
                try:
                    print("\nA^{-1} =\n", np.linalg.inv(A))
                except np.linalg.LinAlgError:
                    print("Matrix is singular (no inverse).")
            else:
                print("Inverse only for square matrices.")

        elif ch == 7:
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
