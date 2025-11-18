import sys

if len(sys.argv) == 4:
    script_name = sys.argv[0]
    principal = float(sys.argv[1])
    rate = float(sys.argv[2])
    time = float(sys.argv[3])
    simple_interest = (principal * rate * time) / 100
    print("User provided input values:")
    print("Script name:", script_name)
    print("Principal:", principal)
    print("Rate:", rate)
    print("Time:", time)
    print("Simple Interest:", simple_interest)
else:
    script_name = sys.argv[0]
    principal = 1000
    rate = 5
    time = 2
    print("No input given:")
    print("Script name:", script_name)
    print("Principal:", principal)
    print("Rate:", rate)
    print("Time:", time)
    simple_interest = (principal * rate * time) / 100
    print("Simple Interest:", simple_interest)