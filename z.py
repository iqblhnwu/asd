import os

output = open("frames.txt", "w", encoding="utf-8")

for i in range(1, 3001):
    with open(f"frame/{i}.html", "r", encoding="utf-8") as f:
        output.write("===FRAME===\n")
        output.write(f.read())
        output.write("\n")

output.close()
print("Selesai!")

# i = 3001
# while i <= 3000:
#     # Construct the filename using the loop variable
#     filename = f"{i}.html"
    
#     # Open the file in write mode ('w') using a with statement
#     # The 'w' mode creates the file if it does not exist
#     with open(filename, 'w') as file:
#         # Write content to the file
#         file.write(f"This is the content for file number {i}.\n")
        
#     print(f"Created file: {filename}")
#     i += 1