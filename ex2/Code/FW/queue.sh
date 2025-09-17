terations=10

# Delay between updates (in seconds)
delay=1

# Command to run
command="showq"

# Loop for the specified number of iterations
for ((i=1; i<=iterations; i++)); do
# Clear the current line
    tput cr  # Move the cursor to the beginning of the line
    tput el  # Clear to the end of the line

    # Run the command and capture the output
    output=$($command)

    # Display the output
    echo -n "Iteration $i/$iterations: $output"

    # Wait for the specified delay before the next iteration
    sleep $delay
done

# Ensure the final output stays on the terminal
echo

