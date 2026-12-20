import gc
import sys

PREDICTIONS = {
    "dynamic_typing_type_after_reassign": "str",
    "alias_mutation_a_equals_b": True,
    "alias_mutation_a_is_b": True,
    "equal_lists_value_eq": True,
    "equal_lists_identity_is": False,
    "none_check_is": True,
    "float_add_eq_0_3": False,
    "small_int_cache_256_is": True,
}


def main() -> None:
    x = 42
    x = "hi"
    print("1. Dynamic typing:", type(x).__name__, "| predicted:", PREDICTIONS["dynamic_typing_type_after_reassign"])

    a = [1, 2, 3]
    b = a
    b.append(4)
    print("2. a == b:", a == b, "| pred:", PREDICTIONS["alias_mutation_a_equals_b"])
    print("   a is b:", a is b, "| pred:", PREDICTIONS["alias_mutation_a_is_b"])

    c = [1, 2, 3, 4]
    print("3. a == c:", a == c, "| pred:", PREDICTIONS["equal_lists_value_eq"])
    print("   a is c:", a is c, "| pred:", PREDICTIONS["equal_lists_identity_is"])

    nothing = None
    print("4. nothing is None:", nothing is None, "| pred:", PREDICTIONS["none_check_is"])

    probe = [1, 2, 3]
    print("5. refcount(probe):", sys.getrefcount(probe))
    cycle_a = []
    cycle_b = [cycle_a]
    cycle_a.append(cycle_b)
    del cycle_a, cycle_b
    collected = gc.collect()
    print("   gc.collect() freed:", collected)

    print("6. 0.1 + 0.2 =", 0.1 + 0.2, "| == 0.3:", (0.1 + 0.2) == 0.3, "| pred:", PREDICTIONS["float_add_eq_0_3"])
    n1 = 256
    n2 = 256
    print("   256 is 256:", n1 is n2, "| pred:", PREDICTIONS["small_int_cache_256_is"])


if __name__ == "__main__":
    main()
