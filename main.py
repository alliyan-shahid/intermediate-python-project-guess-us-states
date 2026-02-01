import turtle
import pandas
import pandas as pd

# Read the CSV file with state names and coordinates
states_data = pandas.read_csv("50_states.csv")

# Setup the game screen
screen = turtle.Screen()
screen.title("U.S States Game")  # Window title

# Load the blank US map image
screen.addshape("blank_states_img.gif")
turtle.shape("blank_states_img.gif")  # Set as background

# Create turtle for writing state names on map
t = turtle.Turtle()
t.hideturtle()  # Hide the turtle cursor
t.penup()  # Don't draw lines when moving

# Lists to track game progress
guessed_states = []  # States user has guessed correctly


# Main game loop - keep asking until all 50 guessed
while len(guessed_states) < 50:
    # Ask user for a state name
    # Show progress in title (e.g., "15/50 States Correct")
    answer_state = screen.textinput(
        title=f"{len(guessed_states)}/50 States Correct",
        prompt="What's another state name?"
    ).title()  # Convert to Title Case (first letter capital)

    # If user types "Exit", end game and save missed states
    if answer_state == "Exit":
        # Find which states weren't guessed
        missing_states = [state for state in states_data["state"] if state not in guessed_states]

        # Save missed states to CSV file for learning
        df = pd.DataFrame(missing_states)
        df.to_csv("states_to_learn.csv")
        print(f"Missing states saved to states_to_learn.csv")
        break  # Exit game loop

    # Check if answer is a real US state
    if answer_state in states_data["state"].values:
        # Check if state wasn't already guessed
        if answer_state not in guessed_states:
            # Get the x,y coordinates for this state
            state_row = states_data[states_data["state"] == answer_state]
            x = state_row["x"].values[0]
            y = state_row["y"].values[0]

            # Move turtle to state location and write name
            t.goto(x, y)
            t.write(answer_state, align="center", font=("Arial", 8, "normal"))

            # Add to guessed list
            guessed_states.append(answer_state)

# If user guessed all 50 states (no "Exit" typed)
if len(guessed_states) == 50:
    # Show win message in center of screen
    t.goto(0, 0)
    t.write("YOU WIN! All 50 states guessed!", align="center", font=("Arial", 20, "bold"))

# Keep window open
screen.mainloop()