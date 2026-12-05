#  Project 1: Favorite Movie List
# Practice lists, input, and string basics.

# Ask the user for 3 favorite movies.

# Save them in a list.

# Print:

# Full list
# First movie
# Last movie
# Number of movies
# 👉 Hint: Use len(), list[index].

movies=[]
for i in range(3):
    addMovies= input("Enter your top 3 movies:")
    movies.append(addMovies)

print(movies)
print(f"your firs movies is {movies[0]}")
print(f"your last movies is {movies[-1]}")
print("your movies:")
for j in range(len(movies)):
    print(f"{j+1}.{movies[j]}")
    
